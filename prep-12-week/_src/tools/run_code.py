#!/usr/bin/env python3
"""Compile and run the code blocks marked `run` in topic files (stdlib only).

Usage:
    python3 run_code.py FILE.md [FILE.md ...] [--only JV3.2]

Fence flags (second word after the language):
    ```java run      complete program (one public class, or class Main); compiled with javac, run with java -ea
    ```python run    run with python3
    ```bash run      run with /bin/bash (macOS bash 3.2 here: no associative arrays, no mapfile)
    ```bash linux    only syntax-checked with bash -n (needs bash 4+ or GNU tools)
    ```sql run       run with sqlite3 :memory:
    add `slow` to allow 120 seconds instead of 30.
Every block runs in its own temporary directory. Exit status 1 if any block fails.
"""
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile
import time
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'build'))
import model as M  # noqa: E402

REPORT = Path(__file__).resolve().parents[1] / 'data' / 'run-report.json'

CLASS_RE = re.compile(r'public\s+(?:(?:final|abstract|sealed|non-sealed|static|strictfp)\s+)*'
                      r'(?:class|interface|record|enum)\s+(\w+)')


def run(cmd, cwd, timeout, env=None):
    t0 = time.time()
    try:
        p = subprocess.run(cmd, cwd=cwd, capture_output=True, text=True, timeout=timeout, env=env)
        return p.returncode, (p.stdout + p.stderr), time.time() - t0
    except subprocess.TimeoutExpired as e:
        out = (e.stdout or b'')
        out = out.decode() if isinstance(out, bytes) else out
        return 124, 'TIMEOUT after %ss\n%s' % (timeout, out), time.time() - t0


def run_block(block):
    lang, flags = block['lang'], block['flags']
    src = '\n'.join(block['lines']) + '\n'
    timeout = 120 if 'slow' in flags else 30
    with tempfile.TemporaryDirectory(prefix='prep-run-') as tmp:
        tmp = Path(tmp)
        if lang == 'java':
            m = CLASS_RE.search(src)
            name = m.group(1) if m else 'Main'
            (tmp / f'{name}.java').write_text(src, encoding='utf-8')
            rc, out, _ = run(['javac', '-Xlint:-options', '-d', str(tmp / 'out'), str(tmp / f'{name}.java')], tmp, 60)
            if rc != 0:
                return False, 'javac failed\n' + out
            rc, out, dt = run(['java', '-ea', '-cp', str(tmp / 'out'), name], tmp, timeout)
            return rc == 0, out
        if lang == 'python':
            (tmp / 'snippet.py').write_text(src, encoding='utf-8')
            rc, out, dt = run([shutil.which('python3') or 'python3', 'snippet.py'], tmp, timeout)
            return rc == 0, out
        if lang in ('bash', 'sh'):
            (tmp / 'snippet.sh').write_text(src, encoding='utf-8')
            if 'linux' in flags:
                rc, out, dt = run(['/bin/bash', '-n', 'snippet.sh'], tmp, 15)
                return rc == 0, 'syntax check only (bash -n)\n' + out
            env = {'PATH': '/usr/bin:/bin:/usr/sbin:/sbin', 'HOME': str(tmp), 'TMPDIR': str(tmp), 'LANG': 'en_US.UTF-8'}
            rc, out, dt = run(['/bin/bash', 'snippet.sh'], tmp, timeout, env)
            return rc == 0, out
        if lang == 'sql':
            (tmp / 'snippet.sql').write_text(src, encoding='utf-8')
            rc, out, dt = run(['sqlite3', ':memory:', '.read snippet.sql'], tmp, timeout)
            return rc == 0 and 'Error' not in out, out
    return False, f'no runner for language {lang}'


def iter_blocks(topic):
    for b in topic.notes:
        if b['t'] == 'code' and b['flags']:
            yield f'{topic.id} notes', b
    for b in topic.practice:
        if b['t'] == 'code' and b['flags']:
            yield f'{topic.id} practice', b
    for q in topic.questions:
        for b in q.detail:
            if b['t'] == 'code' and b['flags']:
                yield q.id, b


def main(argv):
    only = None
    files = []
    it = iter(argv)
    for a in it:
        if a == '--only':
            only = next(it)
        else:
            files.append(a)
    if not files:
        print(__doc__)
        return 2
    failures = total = 0
    try:
        report = json.loads(REPORT.read_text()) if REPORT.exists() else {}
    except ValueError:
        report = {}
    for f in files:
        topic, issues = M.parse_topic(f)
        if topic is None:
            print(f'{f}: cannot parse: {issues}')
            failures += 1
            continue
        if not only:      # a full run of a file replaces what was recorded for that topic
            for k in [k for k in report if k == topic.id or k.startswith(topic.id + '.') or k.startswith(topic.id + ' ')]:
                del report[k]
        counter = {}
        for where, b in iter_blocks(topic):
            counter[where] = counter.get(where, 0) + 1
            if only and not where.startswith(only):
                continue
            total += 1
            t0 = time.time()
            ok, out = run_block(b)
            tag = 'OK  ' if ok else 'FAIL'
            print(f'{tag} {where} block {counter[where]} ({b["lang"]} {" ".join(b["flags"])}) {time.time() - t0:.1f}s')
            report.setdefault(where, {})[str(counter[where])] = bool(ok)
            if not ok:
                failures += 1
                print('\n'.join('      ' + line for line in out.strip().split('\n')[:25]))
    tmp = REPORT.with_name(f'run-report.{os.getpid()}.tmp')   # several runners may write at once
    REPORT.parent.mkdir(parents=True, exist_ok=True)
    tmp.write_text(json.dumps(report, indent=1, sort_keys=True))
    os.replace(tmp, REPORT)
    print(f'{total} blocks run, {failures} failed')
    return 1 if failures else 0


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
