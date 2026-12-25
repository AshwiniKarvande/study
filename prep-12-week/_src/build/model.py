#!/usr/bin/env python3
"""Parser and data model for the interview-prep content dialect (stdlib only).

A topic file looks like this (see _src/STYLE.md for the full guide):

    # JV3 · Concurrency
    RATING: 3
    DEPTH: One line saying how deep to prepare.

    ## Notes
    ...blocks, `### sub-headings`, a CHEAT: list...

    ## Questions
    ### 1. ★★★ The question text?
    KEYWORDS: volatile, jmm, happens-before
    > Short answer, one paragraph per line.
    Detailed answer blocks (paragraphs, lists, tables, code, EXAMPLE:/WATCH:/SAY: callouts).
    READ: [Title](https://example.org) · [Title](https://example.org)

    ## Practice
    ...blocks...

    ## Further reading
    - [Title](https://example.org) - one-line description
"""
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]          # .../prep-12-week
SRC = ROOT / '_src'
CONTENT = SRC / 'content'
CATALOGUE = SRC / 'data' / 'catalogue.json'

STARS = {3: '★★★', 2: '★★', 1: '★'}
STAR_TO_N = {v: k for k, v in STARS.items()}

LIST_RE = re.compile(r'^(\s*)(-|\d+\.) (.*)$')
CALLOUT_RE = re.compile(r'^(EXAMPLE|WATCH|SAY):\s*(.*)$')
META_RE = re.compile(r'^(KEYWORDS|PROBLEM|SCRIPT|SEE|READ):\s*(.*)$')
LINK_RE = re.compile(r'\[([^\]]+)\]\((https?://[^)\s]+)\)')
HEAD_RE = re.compile(r'^(#{1,6})\s+(.*)$')
TOPIC_HEAD_RE = re.compile(r'^#\s+([A-Z]{1,4}\d{1,2}|[A-Z]{2,4}Q)\s+[·\-–—]\s+(.+)$')
QUESTION_HEAD_RE = re.compile(r'^###\s+(\d+)\.\s+(?:(★{1,3})\s+)?(.*)$')
ID_RE = re.compile(r'^[A-Z]{1,4}\d{1,2}$|^[A-Z]{2,4}Q$')


class Issue:
    def __init__(self, level, where, msg):
        self.level, self.where, self.msg = level, where, msg

    def __repr__(self):
        return f'{self.level} {self.where}: {self.msg}'


# ---------------------------------------------------------------- text helpers
def strip_markup(s):
    s = LINK_RE.sub(r'\1', s)
    s = re.sub(r'`([^`]*)`', r'\1', s)
    s = re.sub(r'\*\*([^*]+)\*\*', r'\1', s)
    s = re.sub(r'(?<!\*)\*([^*\s][^*]*)\*(?!\*)', r'\1', s)
    return s


def count_words(s):
    return len(strip_markup(s).split())


def blocks_text(blocks):
    """All visible text in a list of blocks, one string."""
    out = []
    for b in blocks:
        t = b['t']
        if t in ('p', 'h'):
            out.append(b['text'])
        elif t == 'callout':
            out.append(b['text'])
        elif t == 'list' or t == 'cheat':
            out += [it['text'] if isinstance(it, dict) else it for it in b['items']]
        elif t == 'table':
            for r in b['rows']:
                out += r
    return '\n'.join(out)


# ---------------------------------------------------------------- block parsing
def is_special(line):
    s = line.strip()
    return (s.startswith('```') or s.startswith('|') or bool(CALLOUT_RE.match(line))
            or bool(LIST_RE.match(line)) or bool(HEAD_RE.match(line)) or s == 'CHEAT:')


def parse_blocks(lines, issues=None, where=''):
    blocks = []
    i, n = 0, len(lines)

    def warn(msg):
        if issues is not None:
            issues.append(Issue('E', where, msg))

    while i < n:
        line = lines[i]
        s = line.strip()
        if not s:
            i += 1
            continue
        if s.startswith('```'):
            info = s[3:].strip().split()
            lang = info[0] if info else ''
            flags = info[1:]
            i += 1
            code = []
            closed = False
            while i < n:
                if lines[i].strip().startswith('```'):
                    closed = True
                    break
                code.append(lines[i].replace('\t', '    '))
                i += 1
            i += 1
            if not closed:
                warn('unterminated code fence')
            blocks.append({'t': 'code', 'lines': code, 'lang': lang, 'flags': flags})
            continue
        if s.startswith('|'):
            rows = []
            while i < n and lines[i].strip().startswith('|'):
                cells = [c.strip() for c in lines[i].strip().strip('|').split('|')]
                if not all(re.fullmatch(r':?-{2,}:?', c) for c in cells):
                    rows.append(cells)
                i += 1
            width = len(rows[0])
            for r in rows:
                if len(r) != width:
                    warn(f'table row has {len(r)} cells, header has {width}: {r[:2]}')
                    r.extend([''] * (width - len(r)))
                    del r[width:]
            blocks.append({'t': 'table', 'rows': rows})
            continue
        m = HEAD_RE.match(line)
        if m:
            blocks.append({'t': 'h', 'level': len(m.group(1)), 'text': m.group(2).strip()})
            i += 1
            continue
        if s == 'CHEAT:':
            i += 1
            while i < n and not lines[i].strip():
                i += 1
            items = []
            while i < n:
                lm = LIST_RE.match(lines[i])
                if lm and lm.group(2) == '-':
                    items.append(lm.group(3).strip())
                    i += 1
                elif lines[i].strip() and lines[i].startswith('  ') and items and not is_special(lines[i]):
                    items[-1] += ' ' + lines[i].strip()
                    i += 1
                else:
                    break
            blocks.append({'t': 'cheat', 'items': items})
            continue
        m = CALLOUT_RE.match(line)
        if m:
            kind, first = m.group(1), m.group(2)
            text = [first]
            i += 1
            while i < n and lines[i].strip() and not is_special(lines[i]):
                text.append(lines[i].strip())
                i += 1
            blocks.append({'t': 'callout', 'kind': kind, 'text': ' '.join(text).strip()})
            continue
        if LIST_RE.match(line):
            items = []
            while i < n:
                lm = LIST_RE.match(lines[i])
                if lm:
                    indent = len(lm.group(1))
                    kind = 'bul' if lm.group(2) == '-' else 'num'
                    text = lm.group(3).strip()
                    check = None
                    cm = re.match(r'^\[( |x|X)\]\s+(.*)$', text)
                    if cm:
                        check = cm.group(1).lower()
                        text = cm.group(2)
                    items.append({'kind': kind, 'level': 1 if indent >= 2 else 0, 'text': text, 'check': check})
                    i += 1
                elif lines[i].strip() and lines[i].startswith('  ') and not is_special(lines[i]) and items:
                    items[-1]['text'] += ' ' + lines[i].strip()
                    i += 1
                else:
                    break
            blocks.append({'t': 'list', 'items': items})
            continue
        text = [s]
        i += 1
        while i < n and lines[i].strip() and not is_special(lines[i]):
            text.append(lines[i].strip())
            i += 1
        blocks.append({'t': 'p', 'text': ' '.join(text)})
    return blocks


# ---------------------------------------------------------------- model
class Question:
    def __init__(self, topic_id, n):
        self.topic_id, self.n = topic_id, n
        self.id = f'{topic_id}.{n}'
        self.rating = None
        self.text = ''
        self.keywords = []
        self.short = []
        self.detail = []
        self.see = []
        self.read = []
        self.problem = {}
        self.script = {}

    @property
    def anchor(self):
        return self.id.lower().replace('.', '-')


class Topic:
    def __init__(self, tid, title, path):
        self.id, self.title, self.path = tid, title, path
        self.rating = None
        self.depth = ''
        self.notes = []
        self.questions = []
        self.questions_intro = []
        self.practice = []
        self.reading = []
        self.issues = []
        self.spec = {}

    @property
    def anchor(self):
        return self.id.lower()

    @property
    def cheat(self):
        out = []
        for b in self.notes:
            if b['t'] == 'cheat':
                out += b['items']
        return out


def parse_links(s):
    return [{'title': m.group(1), 'url': m.group(2)} for m in LINK_RE.finditer(s)]


def parse_kv(s):
    out = {}
    for part in s.split(';'):
        if '=' in part:
            k, v = part.split('=', 1)
            out[k.strip().lower()] = v.strip()
    return out


def split_question(lines, q, issues):
    """Separate short answer lines, metadata lines and the detailed answer."""
    in_fence = False
    detail = []
    for line in lines:
        st = line.strip()
        if st.startswith('```'):
            in_fence = not in_fence
            detail.append(line)
            continue
        if in_fence:
            detail.append(line)
            continue
        if line.startswith('>'):
            t = line[1:].strip()
            if t:
                q.short.append(t)
            continue
        m = META_RE.match(line)
        if m:
            key, val = m.group(1), m.group(2).strip()
            if key == 'KEYWORDS':
                q.keywords = [k.strip() for k in val.split(',') if k.strip()]
            elif key == 'SEE':
                q.see += [k.strip() for k in val.split(',') if k.strip()]
            elif key == 'READ':
                q.read += parse_links(val)
                if not parse_links(val):
                    issues.append(Issue('E', q.id, 'READ: line has no [title](https://...) link'))
            elif key == 'PROBLEM':
                q.problem = parse_kv(val)
            elif key == 'SCRIPT':
                q.script = parse_kv(val)
            continue
        detail.append(line)
    q.detail = parse_blocks(detail, issues, q.id)


def parse_topic(path):
    path = Path(path)
    lines = path.read_text(encoding='utf-8').split('\n')
    topic = None
    section = 'head'
    bufs = {'head': [], 'notes': [], 'questions': [], 'practice': [], 'reading': []}
    qs = []          # (match, lines)
    cur_q = None
    in_fence = False
    issues = []
    for idx, line in enumerate(lines, 1):
        st = line.strip()
        if st.startswith('```'):
            in_fence = not in_fence
        if not in_fence and not st.startswith('```'):
            if topic is None and line.startswith('# '):
                m = TOPIC_HEAD_RE.match(line)
                if not m:
                    issues.append(Issue('E', path.name, f'line {idx}: heading must look like "# JV3 · Title": {line[:60]}'))
                    return None, issues
                topic = Topic(m.group(1), m.group(2).strip(), path)
                continue
            if topic is None:
                if st:
                    issues.append(Issue('E', path.name, f'line {idx}: text before the topic heading'))
                continue
            if line.startswith('## '):
                name = line[3:].strip().lower()
                if name in ('notes', 'questions', 'practice', 'further reading'):
                    section = {'further reading': 'reading'}.get(name, name)
                    cur_q = None
                    continue
                issues.append(Issue('E', topic.id, f'line {idx}: unknown section "{line[3:].strip()}" '
                                    '(use Notes, Questions, Practice, Further reading)'))
                continue
            if section == 'questions' and line.startswith('### '):
                m = QUESTION_HEAD_RE.match(line)
                if not m:
                    issues.append(Issue('E', topic.id, f'line {idx}: question heading must be "### N. ★★★ text": {line[:70]}'))
                    cur_q = None
                    continue
                cur_q = (m, [])
                qs.append(cur_q)
                continue
        # ordinary line (or anything inside a fence)
        if topic is None:
            continue
        if section == 'questions' and cur_q is not None:
            cur_q[1].append(line)
        else:
            bufs[section].append(line)
    if topic is None:
        issues.append(Issue('E', path.name, 'no topic heading found'))
        return None, issues

    # ---- header metadata
    for line in bufs['head']:
        st = line.strip()
        if not st:
            continue
        if st.startswith('RATING:'):
            try:
                topic.rating = int(st.split(':', 1)[1].strip())
            except ValueError:
                issues.append(Issue('E', topic.id, f'bad RATING line: {st}'))
        elif st.startswith('DEPTH:'):
            topic.depth = st.split(':', 1)[1].strip()
        else:
            issues.append(Issue('W', topic.id, f'unexpected text in the topic header: {st[:60]}'))
    topic.notes = parse_blocks(bufs['notes'], issues, topic.id + ' notes')
    topic.practice = parse_blocks(bufs['practice'], issues, topic.id + ' practice')
    for line in bufs['reading']:
        if not line.strip():
            continue
        lm = LIST_RE.match(line)
        links = parse_links(line)
        if not lm or not links:
            issues.append(Issue('E', topic.id, f'Further reading line must be "- [Title](https://url) - description": {line[:70]}'))
            continue
        rest = LINK_RE.sub('', lm.group(3), count=1).strip(' \t-–—:')
        topic.reading.append({'title': links[0]['title'], 'url': links[0]['url'], 'desc': rest})
    # ---- questions
    expected = 1
    for m, qlines in qs:
        n = int(m.group(1))
        q = Question(topic.id, n)
        if n != expected:
            issues.append(Issue('E', topic.id, f'question numbers must run 1,2,3...: found {n} where {expected} was expected'))
        expected = n + 1
        q.rating = STAR_TO_N.get(m.group(2)) if m.group(2) else None
        q.text = m.group(3).strip()
        split_question(qlines, q, issues)
        topic.questions.append(q)
    topic.issues = issues
    return topic, issues


# ---------------------------------------------------------------- front matter file
def parse_front(path):
    path = Path(path)
    if not path.exists():
        return [], []
    issues = []
    sections = []
    cur = {'title': None, 'lines': []}
    in_fence = False
    for line in path.read_text(encoding='utf-8').split('\n'):
        if line.strip().startswith('```'):
            in_fence = not in_fence
        if not in_fence and line.startswith('## '):
            sections.append(cur)
            cur = {'title': line[3:].strip(), 'lines': []}
            continue
        cur['lines'].append(line)
    sections.append(cur)
    out = []
    for s in sections:
        blocks = parse_blocks(s['lines'], issues, 'front')
        if s['title'] or blocks:
            out.append({'title': s['title'], 'blocks': blocks})
    return out, issues


# ---------------------------------------------------------------- catalogue and volumes
def load_catalogue():
    return json.loads(CATALOGUE.read_text(encoding='utf-8'))


def volume_file(v):
    return f"{v['id']}-{v['slug']}"


class Volume:
    def __init__(self, spec):
        self.spec = spec
        self.id, self.title, self.subtitle = spec['id'], spec['title'], spec['subtitle']
        self.file = volume_file(spec)
        self.dir = CONTENT / self.file
        self.topics = []       # parsed topics (ready)
        self.planned = []      # topic specs without a content file yet
        self.quiz = None
        self.front = []
        self.issues = []

    def all_topics(self):
        return self.topics + ([self.quiz] if self.quiz else [])

    def questions(self):
        for t in self.all_topics():
            for q in t.questions:
                yield t, q


def load_volume(spec):
    vol = Volume(spec)
    for tspec in spec['topics']:
        p = vol.dir / f"{tspec['id']}.md"
        if p.exists():
            t, iss = parse_topic(p)
            vol.issues += iss
            if t is not None:
                t.spec = tspec
                vol.topics.append(t)
        else:
            vol.planned.append(tspec)
    quiz = spec.get('quiz')
    if quiz:
        p = vol.dir / f"{quiz['id']}.md"
        if p.exists():
            t, iss = parse_topic(p)
            vol.issues += iss
            if t is not None:
                t.spec = dict(quiz, kind='quiz')
                vol.quiz = t
    vol.front, iss = parse_front(vol.dir / '00-front.md')
    vol.issues += iss
    return vol


def load_all():
    cat = load_catalogue()
    return cat, [load_volume(v) for v in cat['volumes']]


def find_spec(cat, tid):
    for v in cat['volumes']:
        for t in v['topics']:
            if t['id'] == tid:
                return v, t
        q = v.get('quiz')
        if q and q['id'] == tid:
            return v, dict(q, kind='quiz')
    return None, None
