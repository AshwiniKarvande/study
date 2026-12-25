#!/usr/bin/env python3
"""Check topic files against the content rules (stdlib only).

Usage:
    python3 check.py FILE.md [FILE.md ...]     check topic files (what authors run)
    python3 check.py --volume V01              check every topic file of a volume + cross references
    python3 check.py --all                     check everything that exists

Exit status 1 if there is any error. Warnings never fail the run.
"""
import collections
import re
import sys
from pathlib import Path

import model as M

FORBIDDEN = re.compile(r'\b(TODO|TBD|FIXME|XXX)\b|lorem ipsum', re.I)
SELF_REF = re.compile(r'\b(see above|see below|as above|as mentioned (above|earlier)|'
                      r'see the (other|previous) (document|volume))\b', re.I)
PRIVATE = re.compile(r'Pravin|Karvande|@gmail|@broadcom|Broadcom|VMware|Symantec|TomTom|Incedo|Tripwire', re.I)
RUNNABLE = {'java', 'python', 'bash', 'sh', 'sql'}
FLAGS = {'run', 'linux', 'slow', 'nocompile'}
LEVELS = {'easy', 'medium', 'hard'}


def add(issues, level, where, msg):
    issues.append(M.Issue(level, where, msg))


def check_urls(issues, where, urls):
    seen = set()
    for u in urls:
        if not u.startswith('https://'):
            add(issues, 'E', where, f'link must be https: {u}')
        if re.search(r'\s|utm_|[()]', u):
            add(issues, 'E', where, f'link has spaces, tracking parameters or parentheses: {u}')
        if u in seen:
            add(issues, 'W', where, f'duplicate link in the same list: {u}')
        seen.add(u)


def check_code_blocks(issues, where, blocks):
    for b in blocks:
        if b['t'] != 'code':
            continue
        if not b['lang']:
            add(issues, 'E', where, 'code fence without a language (use ```java, ```text, ...)')
        for f in b['flags']:
            if f not in FLAGS:
                add(issues, 'E', where, f'unknown code flag "{f}" (allowed: {", ".join(sorted(FLAGS))})')
        if b['flags'] and b['lang'] not in RUNNABLE:
            add(issues, 'E', where, f'flags on a non-runnable language: {b["lang"]}')
        for line in b['lines']:
            if len(line) > 110:
                add(issues, 'W', where, f'code line longer than 110 characters: {line[:50]}...')
                break


def check_topic(t, spec, technical=True):
    issues = list(t.issues)
    tid = t.id
    kind = (spec or {}).get('kind', 'qa')
    min_q = (spec or {}).get('min_q', 3)

    if t.path.stem != tid:
        add(issues, 'E', tid, f'file name {t.path.name} does not match the topic ID {tid}')
    if t.rating not in (1, 2, 3):
        add(issues, 'E', tid, 'RATING must be 1, 2 or 3')
    elif spec and spec.get('rating') and spec['rating'] != t.rating:
        add(issues, 'E', tid, f'RATING {t.rating} differs from the catalogue rating {spec["rating"]}')
    if M.count_words(t.depth) < 8:
        add(issues, 'E', tid, 'DEPTH line missing or shorter than 8 words (say how deep to prepare and why)')

    notes_words = M.count_words(M.blocks_text([b for b in t.notes if b['t'] != 'cheat']))
    if notes_words < 60:
        add(issues, 'E', tid, f'Notes section has {notes_words} words of prose (minimum 60)')
    cheat = t.cheat
    if len(cheat) < 5:
        add(issues, 'E', tid, f'CHEAT block has {len(cheat)} items (minimum 5)')
    check_code_blocks(issues, tid + ' notes', t.notes)
    check_code_blocks(issues, tid + ' practice', t.practice)
    if not t.practice and kind != 'quiz':
        add(issues, 'W', tid, 'no Practice section')

    if len(t.reading) < 2:
        add(issues, 'E', tid, f'Further reading has {len(t.reading)} links (minimum 2, aim for 4 to 8)')
    elif len(t.reading) < 4:
        add(issues, 'W', tid, f'Further reading has only {len(t.reading)} links (aim for 4 to 8)')
    check_urls(issues, tid + ' reading', [r['url'] for r in t.reading])

    if len(t.questions) < min_q:
        add(issues, 'E', tid, f'{len(t.questions)} questions, the catalogue asks for at least {min_q}')

    ratings = collections.Counter()
    texts = set()
    for q in t.questions:
        w = q.id
        if q.rating is None:
            add(issues, 'E', w, 'missing rating stars (★★★ must have, ★★ should have, ★ good to have)')
        else:
            ratings[q.rating] += 1
        if not q.text or len(q.text) > 260:
            add(issues, 'E', w, 'question text empty or longer than 260 characters')
        key = re.sub(r'\W+', ' ', q.text.lower()).strip()
        if key in texts:
            add(issues, 'E', w, 'duplicate question text in this topic')
        texts.add(key)
        if len(q.keywords) < 3:
            add(issues, 'E', w, 'KEYWORDS needs at least 3 comma-separated terms (they build the index)')
        elif len(q.keywords) > 8:
            add(issues, 'W', w, 'more than 8 keywords')
        sw = sum(M.count_words(s) for s in q.short)
        if not q.short:
            add(issues, 'E', w, 'no short answer (lines starting with "> ")')
        elif len(q.short) > 8 or sw > 120:
            add(issues, 'E', w, f'short answer too long: {len(q.short)} lines, {sw} words (max 8 lines, 120 words)')
        elif sw > 90:
            add(issues, 'W', w, f'short answer is {sw} words; a short answer should be sayable in about 30 seconds')
        dtext = M.blocks_text(q.detail)
        dw = M.count_words(dtext)
        need = 25 if kind == 'quiz' else 50
        if dw < need:
            add(issues, 'E', w, f'detailed answer has {dw} words of prose (minimum {need})')
        elif dw > 700:
            add(issues, 'W', w, f'detailed answer is {dw} words; consider trimming')
        for b in q.detail:
            if b['t'] == 'h':
                add(issues, 'E', w, f'heading inside an answer ("{b["text"][:40]}"); use a **bold label** line instead')
            if b['t'] == 'cheat':
                add(issues, 'E', w, 'CHEAT: block inside a question')
        check_code_blocks(issues, w, q.detail)
        if SELF_REF.search(dtext) or any(SELF_REF.search(s) for s in q.short):
            add(issues, 'W', w, 'answer points elsewhere ("see above/below"); answers must stand alone')
        if kind == 'problems':
            p = q.problem
            for k in ('pattern', 'level', 'target'):
                if not p.get(k):
                    add(issues, 'E', w, f'PROBLEM: line needs {k}= (pattern=..; level=easy|medium|hard; target=NN min; practice=..)')
            if p.get('level') and p['level'] not in LEVELS:
                add(issues, 'E', w, f'PROBLEM level must be easy, medium or hard, not {p["level"]}')
            langs = [b['lang'] for b in q.detail if b['t'] == 'code' and 'run' in b['flags']]
            if 'java' not in langs:
                add(issues, 'E', w, 'a problem needs a runnable Java solution (```java run)')
            if q.rating == 3 and 'python' not in langs and not tid.startswith('JV'):   # JV8 katas are Java-API drills
                add(issues, 'W', w, 'a must-have problem should also have a runnable Python solution (```python run)')
        check_urls(issues, w, [r['url'] for r in q.read])

    if len(t.questions) >= 6 and len(ratings) == 1:
        add(issues, 'W', tid, 'every question has the same rating; spread them so depth guidance means something')

    alltext = [t.depth, M.blocks_text(t.notes), M.blocks_text(t.practice)]
    for q in t.questions:
        alltext += [q.text, ' '.join(q.short), M.blocks_text(q.detail)]
    joined = '\n'.join(alltext)
    m = FORBIDDEN.search(joined)
    if m:
        add(issues, 'E', tid, f'placeholder text left in the file: {m.group(0)}')
    if technical:
        m = PRIVATE.search(joined)
        if m:
            add(issues, 'E', tid, f'personal or employer detail in a technical volume: {m.group(0)}')

    stats = {'questions': len(t.questions), 'ratings': dict(sorted(ratings.items(), reverse=True)),
             'cheat': len(cheat), 'links': len(t.reading), 'notes_words': notes_words}
    return issues, stats


def check_volume(vol, cat_ids=None):
    issues = list(vol.issues)
    ids = collections.Counter()
    qids = set()
    for t in vol.all_topics():
        ids[t.id] += 1
        for q in t.questions:
            qids.add(q.id)
    for k, v in ids.items():
        if v > 1:
            add(issues, 'E', vol.id, f'topic {k} appears twice')
    for t in vol.all_topics():
        for q in t.questions:
            for s in q.see:
                if s not in qids:
                    add(issues, 'E', q.id, f'SEE: {s} does not exist in this volume')
    return issues


def print_issues(issues, only_errors=False):
    n_e = n_w = 0
    for i in issues:
        if i.level == 'E':
            n_e += 1
        else:
            n_w += 1
            if only_errors:
                continue
        print(f'  {i.level}  {i.where}: {i.msg}')
    return n_e, n_w


def main(argv):
    if not argv:
        print(__doc__)
        return 2
    cat = M.load_catalogue()
    errors = 0
    if argv[0] in ('--volume', '--all'):
        vols = [v for v in cat['volumes'] if argv[0] == '--all' or v['id'] == argv[1]]
        if not vols:
            print('no such volume')
            return 2
        for spec in vols:
            vol = M.load_volume(spec)
            if not vol.topics and not vol.quiz:
                continue
            print(f'== {vol.id} {vol.title}: {len(vol.topics)} topics ready, {len(vol.planned)} planned')
            issues = check_volume(vol)
            for t in vol.all_topics():
                ti, stats = check_topic(t, t.spec, spec.get('technical', True))
                print(f'-- {t.id} {t.title}: {stats}')
                issues += [i for i in ti if i not in vol.issues]
            e, w = print_issues(issues)
            errors += e
            print(f'   {e} errors, {w} warnings')
        return 1 if errors else 0
    for f in argv:
        t, iss = M.parse_topic(f)
        if t is None:
            print(f'{f}: cannot parse')
            print_issues(iss)
            errors += 1
            continue
        vspec, tspec = M.find_spec(cat, t.id)
        if tspec is None:
            print(f'{f}: topic ID {t.id} is not in the catalogue')
            errors += 1
            continue
        issues, stats = check_topic(t, tspec, (vspec or {}).get('technical', True))
        print(f'{Path(f).name}: {t.id} {t.title}: {stats}')
        e, w = print_issues(issues)
        print(f'  {e} errors, {w} warnings')
        errors += e
    return 1 if errors else 0


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
