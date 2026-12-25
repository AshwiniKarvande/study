#!/usr/bin/env python3
"""The one-week revision pack, generated from the volumes (stdlib only).

Nothing here is written by hand twice: the cheat sheets are the CHEAT lists of the topics, the must-know section is
the short answers of every 3-star question, the gotchas are the 'Watch out' callouts of 3-star questions, and the
Anki file has one card per 3-star question.
"""
import re

import inline as I
import layout as L
import model as M

PACK_NAME = '05-revision-pack'
ANKI_NAME = '05-anki-must-know.tsv'


def p(text, **kw):
    b = {'t': 'p', 'text': text}
    b.update(kw)
    return b


def h(level, text):
    return {'t': 'h', 'level': level, 'text': text}


def seven_day_blocks(idx):
    def has(tid):
        return tid in idx.topics

    rows = [['Day', 'Focus', 'Cheat sheets (75 min)', 'Short answers aloud (60 min)', 'Coding (45 min)', 'Cards (30 min)'],
            ['1', 'Java', 'JV1 to JV5', '3-star questions of V01', '2 problems from AL2 and AL3, timed', 'V01 misses'],
            ['2', 'Spring and Hibernate', 'V02, V03', '3-star questions of V02 and V03', 'Shell one-liners (SH1, SH2)', 'V02, V03 misses'],
            ['3', 'SQL and REST/OpenAPI', 'V04, V05', '3-star questions of V04 and V05', '3 problems: stacks, binary search, linked lists', 'V04, V05 misses'],
            ['4', 'Security and software engineering', 'V06, V07, V08', '3-star questions of V06, V07, V08', '3 problems: trees, heaps, graphs', 'V06 to V08 misses'],
            ['5', 'System design and AI', 'V09, V10', '3-star questions of V09 and V10, plus two designs on paper', 'SQL: 3 window-function queries', 'V09, V10 misses'],
            ['6', 'Python, stories, coding refresh', 'V11, V12, V14', '3-star questions of V11 and V12; say 5 stories aloud', 'Re-solve the 15 problems on your redo list', 'V11, V12 misses'],
            ['7', 'Mock day', 'Weak topics only', 'Everything you missed on days 1 to 6', 'One live-coding simulation, 45 minutes', 'Last pass over all cards']]
    ready = ', '.join(sorted(idx.topics))
    return [
        p('Seven days of about 3.5 hours: 75 minutes of cheat sheets, 60 minutes of short answers aloud, 45 minutes of coding and 30 minutes of flashcards. '
          'Take the days in order; each day is the pack sections below for that volume. Say every short answer aloud before you read it.'),
        {'t': 'table', 'rows': rows},
        p('Volumes not yet written are simply empty in this pack. Written so far: ' + (ready or 'none') + '.'),
    ]


def last_24h_blocks():
    items = [
        'Re-say the ten short answers you missed most often, aloud.',
        'Re-read the cheat sheets of the two topics the job posting names most.',
        'Prepare three stories (a hard problem, a disagreement, a failure) in 90 seconds each.',
        'Write down five questions to ask the interviewer.',
        'Test your setup: camera, microphone, editor with no autocomplete, a working JDK and Python.',
        'Stop studying 2 hours before bed. Sleep matters more than one more question.',
        'On the day: clarify before you code, think aloud, state complexity, test with an example.',
    ]
    return [{'t': 'list', 'items': [{'kind': 'bul', 'level': 0, 'text': t, 'check': None} for t in items]}]


def pack_parsed(idx, cat):
    secs = []
    secs.append({'title': 'How to use this pack', 'blocks': [
        p('This pack is generated from the volumes, so it can never disagree with them. It has four parts: the **seven-day plan**, the **cheat sheets** '
          '(the key facts of every topic), the **must-know questions** (the short answer of every ★★★ question) and the **top gotchas** (the traps of the ★★★ questions).'),
        p('Use it in the last week. If an answer in the pack is not enough, follow the link to the full detailed answer in the volume.'),
    ]})
    secs.append({'title': 'The seven days', 'blocks': seven_day_blocks(idx)})

    cheat, must, gotchas = [], [], []
    for v in idx.vols:
        if not (v.topics or v.quiz):
            continue
        cheat.append(h(3, f'{v.id} · {v.title}'))
        must.append(h(3, f'{v.id} · {v.title}'))
        gotchas.append(h(3, f'{v.id} · {v.title}'))
        for t in v.topics:
            link = f'[{t.id} · {t.title}](doc:{v.file}#{t.anchor})'
            if t.cheat:
                cheat.append(h(4, link))
                cheat.append({'t': 'cheat', 'items': t.cheat})
            q3 = [q for q in t.questions if q.rating == 3]
            if q3:
                must.append(h(4, f'{link} ({len(q3)})'))
                for q in q3:
                    must.append(p(f'**[{q.id}](doc:{v.file}#{q.anchor})** {q.text}', style='PackQ'))
                    must.append({'t': 'short', 'lines': q.short})
            g = []
            for q in q3:
                for b in q.detail:
                    if b['t'] == 'callout' and b['kind'] == 'WATCH' and b['text'].strip():
                        g.append((q, b))
            if g:
                gotchas.append(h(4, link))
                for q, b in g:
                    gotchas.append(p(f'[{q.id}](doc:{v.file}#{q.anchor})', style='PackQ'))
                    gotchas.append({'t': 'callout', 'kind': 'WATCH', 'text': b['text']})
    secs.append({'title': 'Cheat sheets', 'blocks': cheat})
    secs.append({'title': 'Must-know questions (3-star short answers)', 'blocks': must})
    secs.append({'title': 'Top gotchas', 'blocks': gotchas})
    secs.append({'title': 'Last 24 hours', 'blocks': last_24h_blocks()})
    return {'title': 'Revision pack', 'subtitle': 'One week before the interviews: the key facts, the must-know short answers and the traps',
            'sections': secs, 'issues': []}


def anki_tsv(idx):
    """One card per 3-star question: front = ID and question, back = short answer. Import as tab-separated text, allow HTML."""
    rows = []
    for v in idx.vols:
        for t, q in v.questions():
            if q.rating != 3:
                continue
            front = f'{q.id} · {I.plain(q.text)}'
            back = '<br><br>'.join(I.plain(s) for s in q.short)
            clean = lambda s: s.replace('\t', ' ').replace('\n', ' ')
            tags = f'{v.id} {t.id}'
            rows.append('\t'.join([clean(front), clean(back), tags]))
    return '\n'.join(rows) + '\n', len(rows)
