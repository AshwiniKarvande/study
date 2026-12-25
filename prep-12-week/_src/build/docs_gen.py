#!/usr/bin/env python3
"""Generators for the documents around the volumes (stdlib only): master plan, start-here, keyword index,
old-answers map and tracker. They return Markdown text in the content dialect; build_all.py renders it to
.md and .docx.
"""
import collections
import datetime
import difflib
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'schedule'))
import inline as I          # noqa: E402
import layout as L          # noqa: E402
import model as M           # noqa: E402
import plan_data as P       # noqa: E402

TOKEN_RE = re.compile(r'\{(T|L|Q|N):([A-Z0-9.]+)(?::(all|[123]+))?(?:\[(\d*):(\d*)\])?\}')


class Index:
    def __init__(self, vols):
        self.vols = vols
        self.topics = {}
        self.questions = {}
        for v in vols:
            for t in v.all_topics():
                self.topics[t.id] = (v, t)
                for q in t.questions:
                    self.questions[q.id] = (v, t, q)

    def expand(self, text):
        def sub(m):
            kind, ident, rating, a, b = m.groups()
            if kind == 'T':
                if ident in self.topics:
                    v, t = self.topics[ident]
                    return f'[{t.id} · {t.title}](doc:{v.file}#{t.anchor})'
                return f'{ident} (not written yet)'
            if kind == 'L':
                if ident in self.questions:
                    v, t, q = self.questions[ident]
                    return f'[{q.id}](doc:{v.file}#{q.anchor})'
                return f'{ident} (not written yet)'
            if ident not in self.topics:
                return '0' if kind == 'N' else f'{ident} questions (not written yet)'
            v, t = self.topics[ident]
            if rating in (None, 'all'):
                qs = list(t.questions)
            else:
                qs = [q for q in t.questions if str(q.rating) in rating]
            if kind == 'N':
                return str(len(qs))
            if a is not None or b is not None:
                qs = qs[int(a or 0):int(b) if b else None]
            if not qs:
                return f'{ident} (no questions at that rating)'
            return ', '.join(f'[{q.id}](doc:{v.file}#{q.anchor})' for q in qs)
        return TOKEN_RE.sub(sub, text)


def d_fmt(d):
    return d.strftime('%a %-d %b')


def week_range(n):
    s = P.START + datetime.timedelta(days=7 * (n - 1))
    return s, s + datetime.timedelta(days=6)


# ---------------------------------------------------------------- master plan
def master_plan_md(idx, cat):
    leg = L.legend_table(cat)['rows']
    out = []
    w = out.append
    w('# Master plan: 12 weeks, with an 8-week cut')
    w(f'SUBTITLE: {d_fmt(P.START)} 2026 to {d_fmt(week_range(12)[1])} 2027 · about 16 hours a week · every day linked to the questions to study')
    w('')
    w('## The plan on one page')
    w('This plan tells you what to study each day, in what order and how deep. The material is in 14 volumes (V01 Java, V02 Spring, V03 Hibernate, '
      'V04 SQL, V05 REST and OpenAPI, V06 Security, V07 design and architecture, V08 distributed systems and platform, V09 system design, V10 AI and agents, '
      'V11 Python, V12 behavioural, V13 algorithms, V14 shell). Each volume has notes, questions with short and detailed answers, practice and links.')
    w('')
    w('Weeks 1 and 2 are written day by day. The later weeks are shown at week level, and get day-by-day pages as their volumes are finished. '
      'Every day is built from the same blocks, so the pattern below repeats.')
    w('')
    w('**Three ways to use the volumes.** Must have only: the ★★★ questions (fastest). Standard: ★★★ and ★★. Everything: all questions in order. '
      'The plan below assumes Standard, with the ★ items in the flex slots and the last week.')
    w('')
    w('## How the ratings set your depth')
    w('')
    w('\n'.join(['| ' + ' | '.join(r) + ' |' for r in leg[:1]]))
    w('|---|---|---|')
    w('\n'.join('| ' + ' | '.join(r) + ' |' for r in leg[1:]))
    w('')
    w('**In hours.** For a ★★★ topic read the notes, read every detailed answer of its ★★★ questions and say every short answer aloud. For ★★ questions say the short answer '
      'aloud and skim the detail. ★ questions: read the short answer once. A ★ topic gets one 30-minute pass in a flex slot.')
    w('')
    w('## Weekly rhythm')
    w('| Day | Time | What |')
    w('|---|---|---|')
    w('| Mon, Wed, Fri | 2 h | 45 min CODE (V13 algorithms) and 75 min topic study |')
    w('| Tue, Thu | 2 h | 75 min notes and detailed answers, 30 min short answers aloud, 15 min flashcards |')
    w('| Sat | 4 h | 2 h lab or practice, 45 min weekly quiz, 15 min error log, 60 min flex; every second Saturday a timed coding simulation replaces part of the lab |')
    w('| Sun | 2 h | 45 min spaced review, 30 min shell, 45 min mock interview or planning |')
    w('')
    w('That is 16 hours. If you can only study 12 hours a week, keep CODE, the weekly quiz and the ★★★ questions, and stretch the programme to 16 weeks. '
      'If you have 8 weeks, use the 8-week version below at about 19 hours a week.')
    w('')
    w('## 12-week overview')
    w('| Week | Dates | Focus | Volumes and topics | Algorithms (3 sessions) | Shell (Sunday) | Checkpoint |')
    w('|---|---|---|---|---|---|---|')
    for i, (focus, vols, algo, shell, check) in enumerate(P.WEEKS, 1):
        s, e = week_range(i)
        w(f'| {i} | {s.strftime("%-d %b")} to {e.strftime("%-d %b")} | {focus} | {vols} | {algo} | {shell} | {check or "-"} |')
    w('')
    w('## 8-week version')
    w('Drop nothing that is ★★★. Skim the ★ items in two flex slots, do the labs at half length, and run four 40-minute algorithm sessions a week. '
      'Simulations in weeks 3, 5, 7 and 8. About 150 hours, or 19 hours a week.')
    w('| Week | Focus | Contents |')
    w('|---|---|---|')
    for i, (focus, what) in enumerate(P.WEEKS8, 1):
        w(f'| {i} | {focus} | {what} |')
    w('')
    w('**10 weeks:** use the 12-week plan, make weeks 1 and 2 one week shorter each, and drop two flex slots.')
    w('')
    # ---- day by day
    for n in sorted(P.DAYS):
        s, e = week_range(n)
        focus = P.WEEKS[n - 1][0]
        w(f'## Week {n} day by day: {focus}')
        w(f'{d_fmt(s)} to {d_fmt(e)}. Volumes: {P.WEEKS[n - 1][1]}. Algorithms: {P.WEEKS[n - 1][2]}. Shell: {P.WEEKS[n - 1][3]}.')
        w('')
        total_week = 0
        for k, (wd, blocks) in enumerate(P.DAYS[n]):
            day = s + datetime.timedelta(days=k)
            mins = sum(b[0] for b in blocks)
            total_week += mins
            want = 240 if wd == 'Sat' else 120
            flag = '' if mins == want else f' (check: {mins} minutes, expected {want})'
            w(f'### {d_fmt(day)} · {mins // 60} h{flag}')
            for minutes, tag, text in blocks:
                w(f'- [ ] **{minutes} min · {tag}.** {idx.expand(text)}')
            w('')
        w(f'*Week {n} total: {total_week // 60} h {total_week % 60:02d} min.*')
        w('')
    # ---- checkpoints, prompts, rules
    w('## Checkpoints, mocks and coding simulations')
    w('- **Weekly quiz (Saturday).** Say the short answers of the ★★★ questions you studied that week against the clock. Score 2 for correct without notes, 1 for partly, 0 for a miss. '
      'Target 80% of the maximum. Below 60%: repeat the week before moving on.')
    w('- **Topic quiz.** Each volume ends in a self-check quiz of 20 questions. Take it cold at the end of the volume, then again a week later.')
    w('- **Coding simulations (every second Saturday, six in 12 weeks).** Plain editor, no autocomplete. Week 2: live round, 45 minutes. Week 4: 60-minute online assessment. '
      'Week 6: live round with a follow-up. Week 8: 90-minute assessment with a SQL query. Week 10: practical task (log report). Week 12: skeleton project plus a concurrency task. '
      'Score each 1 to 5 on correctness, complexity, code quality, testing and communication, and log it.')
    w('- **Mocks (Sundays).** A: Java (week 2). B: SQL and JPA (week 6). C: API and security (week 8). D: system design (week 10). E: AI (week 11). '
      'F: the full loop with a live coding round (week 12). Use the prompts below with an AI assistant, or a friend with the question list.')
    w('')
    w('## Mock interview prompt')
    w('Paste this into an AI assistant, replace the topic, and answer aloud or in writing:')
    w('```text')
    w('You are a senior engineer interviewing me for a senior backend role at a Dutch company. The topic is: <TOPIC>.')
    w('Ask one question at a time. Start at medium difficulty and adapt to my answers. After each answer give a grade from 0 to 3')
    w('(0 wrong, 1 partly right, 2 good, 3 excellent), one line on what was missing, and then ask the next question.')
    w('Do not give hints unless I ask. After 10 questions, list my scores and my three weakest sub-topics.')
    w('```')
    w('For a coding simulation use this instead:')
    w('```text')
    w('Act as the interviewer in a 45-minute live coding round. Give me one medium problem, answer my clarifying questions, and let me think aloud.')
    w('Give a small hint only if I am stuck for three minutes. Ask for the complexity and for test cases. At the end score me from 1 to 5 on')
    w('correctness, complexity, code quality, testing and communication, and tell me the one thing to improve.')
    w('```')
    w('')
    w('## Coding-round ramp and targets')
    w('These targets are mine, chosen to be demanding but realistic; they are not industry figures.')
    w('- Weeks 1 to 4: learn each pattern untimed. Easy problems in 15 minutes or less, medium in 40 minutes or less (hints allowed).')
    w('- Weeks 5 to 8: medium problems on a known pattern in 30 minutes or less, unaided. Re-solve every failure blind after 2, 7 and 21 days.')
    w('- Weeks 9 to 12: plain editor. Two mediums in 60 minutes; at least 70% pass on unseen mediums; communication score of 4 or more in the last two simulations.')
    w('')
    w('## Rules for the whole programme')
    w('- **Say it before you read it.** For every question, say the short answer aloud first. Mark the misses.')
    w('- **One error log.** Every miss gets a cause and a flashcard with the short answer.')
    w('- **Spaced review.** Say the ★★★ short answers again 1, 3, 7 and 21 days after you first learn them.')
    w('- **An interview replaces study.** If a recruiter call or interview lands in your study time, it replaces that day\'s topic block first. Protect CODE and the labs. '
      'Dutch office hours (09:00 to 17:00 CET) are 13:30 to 21:30 in India, so this will happen.')
    w('- **Never carry more than one day of backlog.** Drop it instead. Cut ★ items first, then the detailed answers of ★★ questions. Never cut ★★★ short answers or CODE sessions.')
    w('- **Use only your own work for stories**: no employer code, names or data.')
    w('')
    w('## Job-search overlay')
    w('The job-search playbook, recruiter-screen answers and visa facts stay in the 4-week plan: [interview-prep-plan-netherlands.md](up:interview-prep-plan-netherlands.md), '
      'section 10, and the earlier [interview answers](up:interview-answers-netherlands.md). Suggested timing for this longer programme: start applying in week 4, take the first interviews as practice '
      'from week 6, and keep your top-choice employers for weeks 9 to 12. Loops at some employers take four to six weeks, so applying early keeps the end of the programme free for interviews.')
    w('')
    w('## Where everything lives')
    w('- [00-start-here](doc:00-start-here): the map, the master topic index and how to use the documents.')
    w('- [02-tracker.md](file:02-tracker.md): checklist, self-ratings, spaced-review calendar, coding log and error log.')
    w('- [03-keyword-index](doc:03-keyword-index): every keyword with links to the questions.')
    w('- [05-revision-pack](doc:05-revision-pack): the one-week pack (seven-day plan, cheat sheets, must-know short answers, gotchas) and [05-anki-must-know.tsv](file:05-anki-must-know.tsv) for flashcards.')
    w('- The volumes: ' + ', '.join(f'[{v.id}](doc:{v.file})' for v in idx.vols if v.topics or v.quiz) + '.')
    return '\n'.join(out)


# ---------------------------------------------------------------- start-here
def start_here_md(idx, cat, old_rows):
    out = []
    w = out.append
    ready = [v for v in idx.vols if v.topics or v.quiz]
    nq = sum(len(t.questions) for v in idx.vols for t in v.all_topics())
    ntopics = sum(len(v.topics) + (1 if v.quiz else 0) for v in idx.vols)
    total_topics = sum(len(v.spec['topics']) + (1 if v.spec.get('quiz') else 0) for v in idx.vols)
    w('# Start here')
    w('SUBTITLE: Interview preparation programme · senior and staff backend roles in the Netherlands')
    w('')
    w('## What this is')
    w(f'A study programme of 14 volumes plus extras, with notes, questions with short and detailed answers, practice and links. Written so that each document stands on its own: '
      f'the answers are inside, and external links lead to the official sources. Built {L.TODAY.day} {L.TODAY.strftime("%B %Y")}. '
      f'Written so far: {ntopics} of {total_topics} topics and {nq} questions. Volumes not written yet are marked **planned** below.')
    w('')
    w('## How to use it')
    w('1. Open [01-master-plan](doc:01-master-plan) and follow the days. It tells you which topic and which questions to study, in what order.')
    w('2. In a volume, jump straight to what you need: the contents table, the lists of questions by rating, or the keyword index at the end. Every ID (for example JV3.5) is a link.')
    w('3. Use the ratings to decide how deep to go:')
    w('| Rating | Label | How deep to prepare |')
    w('|---|---|---|')
    for r in (3, 2, 1):
        leg = cat['rating_legend'][str(r)]
        w(f'| {leg["stars"]} | {leg["label"]} | {leg["depth"]} |')
    w('')
    w('4. Every question has a **short answer** (say it aloud first) and a **detailed answer** (the reasoning, trade-offs and an example). Code marked *tested* was compiled and run.')
    w('5. In the last week before interviews use the [revision pack](doc:05-revision-pack). It is generated from the ★★★ short answers and the cheat sheets of every topic, '
      'so it always agrees with the volumes. [05-anki-must-know.tsv](file:05-anki-must-know.tsv) holds the same short answers as flashcards (import as tab-separated text).')
    w('')
    w('## The volumes')
    w('| Volume | Title | Topics written | Questions | Files |')
    w('|---|---|---|---|---|')
    for v in idx.vols:
        done = len(v.topics) + (1 if v.quiz else 0)
        tot = len(v.spec['topics']) + (1 if v.spec.get('quiz') else 0)
        q = sum(len(t.questions) for t in v.all_topics())
        if done:
            w(f'| [{v.id}](doc:{v.file}) | {v.title} | {done} of {tot} | {q} | [docx](file:{v.file}.docx) · [md](file:{v.file}.md) |')
        else:
            w(f'| {v.id} | {v.title} | planned | - | - |')
    w('')
    w('## Master topic index')
    w('Every topic, with its rating. Written topics link straight to the topic in the volume.')
    for v in idx.vols:
        w(f'### {v.id} · {v.title}')
        w('| Topic | Title | Rating | Questions | Status |')
        w('|---|---|---|---|---|')
        written = {t.id: t for t in v.all_topics()}
        specs = list(v.spec['topics']) + ([dict(v.spec['quiz'])] if v.spec.get('quiz') else [])
        for ts in specs:
            r = ts['rating']
            if ts['id'] in written:
                t = written[ts['id']]
                w(f'| [{t.id}](doc:{v.file}#{t.anchor}) | {t.title} | {L.stars(r)} {L.label(cat, r)} | {len(t.questions)} | written |')
            else:
                w(f'| {ts["id"]} | {ts["title"]} | {L.stars(r)} {L.label(cat, r)} | - | planned |')
        w('')
    w('## Study rules')
    w('- Say the short answer aloud before you read it. Mark every miss, write its cause in the error log and make a flashcard.')
    w('- Revisit the ★★★ short answers 1, 3, 7 and 21 days after you first learn them.')
    w('- Drop ★ items first when time is short. Never drop ★★★ short answers or the coding sessions.')
    w('- Never put employer code, names or data into practice answers or stories.')
    w('')
    w('## Accuracy and versions')
    w('Technical answers target Java 25 LTS (JDK 27 is out but not LTS), Spring Boot 4.x on Spring Framework 7, PostgreSQL and Kubernetes as they were in December 2026. '
      'Each volume lists the versions it checked and the sources, with the date. Where a point depends on a version that could not be checked, the text says so. '
      'Prices, salaries and regulation dates are indicative: check the source before you quote them to an interviewer.')
    w('')
    w('## Also in this folder')
    w('- [03-keyword-index](doc:03-keyword-index): all keywords with links to the questions.')
    w('- [04-old-answers-map](doc:04-old-answers-map): where each of the 117 earlier answers went.')
    w('- [05-revision-pack](doc:05-revision-pack): the one-week pack, and [05-anki-must-know.tsv](file:05-anki-must-know.tsv) for flashcards.')
    w('- [02-tracker.md](file:02-tracker.md): checklist, self-ratings, review calendar, coding log, error log.')
    w('- The earlier four-week plan and answers: [plan](up:interview-prep-plan-netherlands.md), [answers](up:interview-answers-netherlands.md).')
    return '\n'.join(out)


# ---------------------------------------------------------------- keyword index (all volumes)
def keyword_index_md(idx):
    kw = collections.defaultdict(list)
    for v in idx.vols:
        for t, q in v.questions():
            seen = set()
            for k in q.keywords:
                key = k.strip().lower()
                if key and key not in seen:
                    seen.add(key)
                    kw[key].append((v, q))
    out = ['# Keyword index', 'SUBTITLE: Every keyword in every written volume, with links to the questions', '']
    out.append('## How to use')
    out.append('Find a term, then follow a link to the question. The prefix of an ID tells you the volume: JV is Java, SP Spring, HB Hibernate, SQ SQL, RE REST, SC security, '
               'SE software engineering, AI AI, PY Python, BH behavioural, AL algorithms, SH shell.')
    out.append('')
    letter = None
    n = 0
    for key in sorted(kw, key=lambda s: (not s[0].isalpha(), s)):
        first = key[0].upper() if key[0].isalpha() else '#'
        if first != letter:
            letter = first
            out.append('')
            out.append(f'## {letter}')
            out.append('')
        links = ' · '.join(f'[{q.id}](doc:{v.file}#{q.anchor})' for v, q in kw[key])
        out.append(f'**{key}** — {links}')
        out.append('')
        n += 1
    return '\n'.join(out), n


# ---------------------------------------------------------------- old answers map
OLD_VOL = {'8.1': 'V01', '8.2': 'V02 and V03', '8.3': 'V08', '8.4': 'V08', '8.5': 'V09', '8.6': 'V10', '8.7': 'V10',
           '9.1': 'V12', '9.2': 'V12', '10.4': 'V12'}
OLD_NAME = {'8.1': 'Java', '8.2': 'Spring and persistence', '8.3': 'Distributed systems and Kafka', '8.4': 'Kubernetes and cloud',
            '8.5': 'System design prompts', '8.6': 'AI and machine learning', '8.7': 'AI security',
            '9.1': 'Follow-up from the stories table', '9.2': 'Behavioural questions', '10.4': 'Recruiter-screen questions'}


def parse_old():
    rows = []
    d = M.SRC / 'old-answers'
    for f in sorted(d.glob('*.md')):
        sec = None
        fence = False
        for line in f.read_text(encoding='utf-8').split('\n'):
            if line.strip().startswith('```'):
                fence = not fence
            if fence:
                continue
            if line.startswith('# '):
                sec = line[2:].split()[0]
            m = re.match(r'##\s+(\d+)\.\s+(.*)$', line)
            if m and sec:
                rows.append((sec, int(m.group(1)), m.group(2).strip()))
    return rows


def norm(s):
    return re.sub(r'\W+', ' ', I.plain(s).lower()).strip()


def old_answers_map(idx):
    olds = parse_old()
    cand = [(q.id, norm(q.text), v, q) for v in idx.vols for t, q in v.questions()]
    rows = []
    found = 0
    for sec, n, text in olds:
        best, score = None, 0.0
        for qid, nt, v, q in cand:
            r = difflib.SequenceMatcher(None, norm(text), nt).ratio()
            if r > score:
                best, score = (qid, v, q), r
        if best and score >= 0.5:
            found += 1
            rows.append((sec, n, text, f'[{best[0]}](doc:{best[1].file}#{best[2].anchor})', 'moved'))
        else:
            rows.append((sec, n, text, OLD_VOL.get(sec, '?'), 'planned'))
    return rows, found, len(olds)


def old_answers_md(rows, found, total):
    out = ['# Where the earlier 117 answers went', 'SUBTITLE: Map from the four-week plan answers to the volumes', '']
    out.append('## Status')
    out.append(f'{found} of {total} earlier answers are already in a volume (revised, rated and indexed). The others move when their volume is written; '
               'the volume that will hold them is shown. The original [interview answers](up:interview-answers-netherlands.md) stay untouched.')
    out.append('')
    cur = None
    for sec, n, text, new, status in rows:
        if sec != cur:
            cur = sec
            out.append('')
            out.append(f'## {sec} {OLD_NAME.get(sec, "")}')
            out.append('')
            out.append('| Old | Question | Now |')
            out.append('|---|---|---|')
        short = text if len(text) < 110 else text[:107] + '...'
        where = new if status == 'moved' else f'planned: {new}'
        out.append(f'| Q{n} | {short.replace("|", "/")} | {where} |')
    return '\n'.join(out)


# ---------------------------------------------------------------- tracker (markdown only)
def tracker_md(cat, vols):
    out = ['# Tracker', '',
           'Edit this file as you go. Tick boxes with `x`. Dates are your own. Rate yourself from 1 (never used) to 5 (could teach it).', '',
           '## Weekly check-in', '',
           '| Week | Hours done | Quiz score | Coding sim score | Three weakest topics | What I will cut if behind |',
           '|---|---|---|---|---|---|']
    for i in range(1, 13):
        out.append(f'| {i} |  |  |  |  |  |')
    out += ['', '## Topic self-ratings and spaced review', '',
            'Studied on = the day you first learned it. Then tick each review: 1, 3, 7 and 21 days later. Rate yourself again after the 21-day review.', '']
    for v in vols:
        out += ['', f'### {v.id} · {v.title}', '',
                '| Topic | Title | Rating | Self-rating | Studied on | +1 day | +3 days | +7 days | +21 days |',
                '|---|---|---|---|---|---|---|---|---|']
        specs = list(v.spec['topics']) + ([dict(v.spec['quiz'])] if v.spec.get('quiz') else [])
        for ts in specs:
            out.append(f'| {ts["id"]} | {ts["title"]} | {M.STARS[ts["rating"]]} |  |  | [ ] | [ ] | [ ] | [ ] |')
    out += ['', '## Coding log', '',
            'One row per problem or simulation. Re-solve every failure blind on the redo dates (2, 7 and 21 days later).', '',
            '| Date | Problem | Pattern | Target (min) | Actual (min) | Pass or fail | Cause of a miss | Redo on | Redone |',
            '|---|---|---|---|---|---|---|---|---|']
    for _ in range(8):
        out.append('|  |  |  |  |  |  |  |  | [ ] |')
    out += ['', 'Cause of a miss: **pattern** (did not see the technique), **implementation** (bug in the code), **time** (too slow), **edge case**, **communication**.', '',
            '## Error log', '',
            '| Date | Question ID | What I got wrong | Cause | Card made |',
            '|---|---|---|---|---|']
    for _ in range(8):
        out.append('|  |  |  |  | [ ] |')
    out += ['', '## Coding simulations', '',
            '| Sim | Week | Format | Correctness | Complexity | Code quality | Testing | Communication | Notes |',
            '|---|---|---|---|---|---|---|---|---|',
            '| 1 | 2 | Live, 45 min |  |  |  |  |  |  |',
            '| 2 | 4 | Online assessment, 60 min |  |  |  |  |  |  |',
            '| 3 | 6 | Live with follow-up |  |  |  |  |  |  |',
            '| 4 | 8 | Online assessment, 90 min with SQL |  |  |  |  |  |  |',
            '| 5 | 10 | Practical task: log report |  |  |  |  |  |  |',
            '| 6 | 12 | Skeleton project and concurrency |  |  |  |  |  |  |']
    return '\n'.join(out) + '\n'
