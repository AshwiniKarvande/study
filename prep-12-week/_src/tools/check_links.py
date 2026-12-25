#!/usr/bin/env python3
"""Check that every external link in the given files opens (stdlib only, uses curl).

Usage:
    python3 check_links.py FILE.md [FILE.md ...] [--refresh]

Results are cached in _src/data/links.json so a link is only fetched once a day.
OK       final status 200-299 after redirects
BLOCKED  403, 429 or 999: the site refuses automated checks, open it in a browser to confirm
BAD      404, 410, other 4xx/5xx, or no answer at all (000)
Exit status 1 if any link is BAD.
"""
import concurrent.futures
import datetime
import json
import os
import re
import subprocess
import sys
from pathlib import Path

CACHE = Path(__file__).resolve().parents[1] / 'data' / 'links.json'
URL_RE = re.compile(r'https?://[^\s)\]>"\'`]+')
UA = 'Mozilla/5.0 (compatible; study-notes-link-check/1.0)'


def urls_in(path):
    text = Path(path).read_text(encoding='utf-8')
    out = []
    for m in URL_RE.finditer(text):
        u = m.group(0).rstrip('.,;:')
        out.append(u)
    return out


def fetch(url):
    try:
        p = subprocess.run(['curl', '-s', '-o', '/dev/null', '-L', '--max-time', '25', '-A', UA,
                            '-w', '%{http_code} %{url_effective}', url],
                           capture_output=True, text=True, timeout=40)
        code, _, final = p.stdout.partition(' ')
        return int(code or 0), final.strip()
    except Exception:
        return 0, ''


def classify(code):
    if 200 <= code < 300:
        return 'OK'
    if code in (403, 429, 999):
        return 'BLOCKED'
    return 'BAD'


def main(argv):
    refresh = '--refresh' in argv
    files = [a for a in argv if not a.startswith('--')]
    if not files:
        print(__doc__)
        return 2
    try:
        cache = json.loads(CACHE.read_text()) if CACHE.exists() else {}
    except ValueError:
        cache = {}
    today = datetime.date.today().isoformat()
    urls = {}
    for f in files:
        for u in urls_in(f):
            urls.setdefault(u, set()).add(Path(f).name)
    todo = [u for u in urls if refresh or cache.get(u, {}).get('checked') != today]
    with concurrent.futures.ThreadPoolExecutor(8) as ex:
        for u, (code, final) in zip(todo, ex.map(fetch, todo)):
            cache[u] = {'code': code, 'final': final, 'checked': today}
    CACHE.parent.mkdir(parents=True, exist_ok=True)
    tmp = CACHE.with_name(f'links.{os.getpid()}.tmp')   # several writers may run at once: replace atomically
    tmp.write_text(json.dumps(cache, indent=1, sort_keys=True))
    os.replace(tmp, CACHE)
    bad = blocked = 0
    for u in sorted(urls):
        c = cache[u]
        status = classify(c['code'])
        if status == 'OK':
            continue
        bad += status == 'BAD'
        blocked += status == 'BLOCKED'
        print(f'{status:8} {c["code"]:>3} {u}   ({", ".join(sorted(urls[u]))})')
    print(f'{len(urls)} links, {len(urls) - bad - blocked} ok, {blocked} blocked (check in a browser), {bad} bad')
    return 1 if bad else 0


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
