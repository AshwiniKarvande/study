#!/usr/bin/env python3
"""Check the generated .md against the parsed sources using a CommonMark parser (markdown-it-py)."""
import collections
import html
import importlib.util
import re
import sys
from pathlib import Path

from markdown_it import MarkdownIt

MD_PATH = Path(sys.argv[1]) if len(sys.argv) > 1 else Path('/Users/pk015704/resume-versions/interview-answers-netherlands.md')


def load(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m


B = load('ia_build', '/tmp/ia/build.py')
M = load('ia_build_md', '/tmp/ia/build_md.py')
md = MarkdownIt('commonmark', {'html': True}).enable(['table', 'strikethrough'])
problems = []


def bad(msg):
    problems.append(msg)


def docx_text(text):
    """The text the .docx shows for a source string (same tokenising as build.inline)."""
    out, buf, i, n = [], '', 0, len(text)
    while i < n:
        ch = text[i]
        if ch == '`':
            j = text.find('`', i + 1)
            if j > i:
                out += [buf, text[i + 1:j]]
                buf = ''
                i = j + 1
                continue
        if text.startswith('**', i):
            j = text.find('**', i + 2)
            if j > i:
                out += [buf, docx_text(text[i + 2:j])]
                buf = ''
                i = j + 2
                continue
        if ch == '*' and i + 1 < n and text[i + 1] not in ' *':
            j = text.find('*', i + 1)
            if j > i + 1 and text[j - 1] != ' ':
                out += [buf, docx_text(text[i + 1:j])]
                buf = ''
                i = j + 1
                continue
        buf += ch
        i += 1
    out.append(buf)
    return ''.join(out)


def rendered_text(src):
    """What a CommonMark renderer displays for inline markdown, tags stripped."""
    return html.unescape(re.sub(r'<[^>]+>', '', md.renderInline(src)))


sections = B.parse_all()

# ---- A. text fidelity: every source string, rendered, must equal what the .docx shows
n_text = 0


def fid(kind, where, s, cell=False):
    global n_text
    n_text += 1
    exp, got = docx_text(s), rendered_text(M.esc_block_start(M.md_inline(s, cell)) if not cell else M.md_inline(s, cell))
    if exp != got:
        bad(f'TEXT [{kind}] {where}\n     docx: {exp[:150]!r}\n       md: {got[:150]!r}')


src_tables, src_codes, src_items = [], [], 0
n_blocks = collections.Counter()
for s in sections:
    fid('section title', s['num'], s['title'])
    allb = list(s['intro'])
    for q in s['questions']:
        w = f'{s["num"]} Q{q["n"]}'
        fid('question', w, q['text'])
        for sl in q['short']:
            fid('short', w, sl)
        allb += q['blocks']
    for b in allb:
        n_blocks[b['t']] += 1
        w = s['num']
        if b['t'] == 'p':
            fid('paragraph', w, b['text'])
        elif b['t'] == 'callout':
            if b['text'].strip():
                fid('callout', w, b['text'])
        elif b['t'] == 'list':
            src_items += len(b['items'])
            for it in b['items']:
                fid('list item', w, it['text'])
        elif b['t'] == 'table':
            src_tables.append((len(b['rows'][0]), len(b['rows'])))
            for r in b['rows']:
                for c in r:
                    fid('table cell', w, c, cell=True)
        elif b['t'] == 'code':
            src_codes.append((b.get('lang', ''), '\n'.join(b['lines']) + '\n'))

# ---- B. whole-document structure
text = MD_PATH.read_text(encoding='utf-8')
toks = md.parse(text)

headings, fences, tables, blockquotes = [], [], [], []
html_inlines = collections.Counter()
links, list_items, html_blocks = [], 0, 0
ordered_restarts, odd_text = [], []
bq_depth, cur_bq, tbl = 0, None, None
for idx, t in enumerate(toks):
    ty = t.type
    if ty == 'heading_open':
        headings.append((int(t.tag[1]), toks[idx + 1].content))
    elif ty == 'fence':
        fences.append((t.info.strip(), t.content))
    elif ty == 'blockquote_open':
        bq_depth += 1
        if bq_depth == 1:
            cur_bq = []
    elif ty == 'blockquote_close':
        bq_depth -= 1
        if bq_depth == 0:
            blockquotes.append(cur_bq)
            cur_bq = None
    elif ty == 'inline':
        if cur_bq is not None:
            cur_bq.append(t.content)
        for c in t.children or []:
            if c.type == 'html_inline':
                html_inlines[c.content] += 1
            elif c.type == 'link_open':
                links.append(c.attrGet('href'))
            elif c.type == 'text' and re.search(r'\*\*|`|\\', c.content):
                odd_text.append(c.content[:80])
    elif ty == 'html_block':
        html_blocks += 1
    elif ty == 'table_open':
        tbl = {'cols': 0, 'rows': 0}
        tables.append(tbl)
    elif ty == 'th_open':
        tbl['cols'] += 1
    elif ty == 'tr_open':
        tbl['rows'] += 1
    elif ty == 'list_item_open':
        list_items += 1
    elif ty == 'ordered_list_open':
        st = t.attrGet('start')
        if st not in (None, 1, '1'):
            ordered_restarts.append(st)

# headings
n_q = sum(len(s['questions']) for s in sections)
exp_h = [(1, 'Interview answers'), (2, 'How to use this document'), (2, 'Notes on accuracy'), (2, 'Contents')]
exp_h += [(2, docx_text(s['title'])) for s in sections]
got_h = [(lv, rendered_text(c)) for lv, c in headings]
exp_q = [(3, f'{s["num"]} \u00b7 Q{q["n"]} \u2014 {docx_text(q["text"])}') for s in sections for q in s['questions']]
got_top = [h for h in got_h if h[0] != 3]
got_q = [h for h in got_h if h[0] == 3]
if got_top != exp_h:
    bad(f'HEADINGS h1/h2 differ:\n  expected {exp_h}\n  got      {got_top}')
if got_q != exp_q:
    for k, (e, g) in enumerate(zip(exp_q, got_q)):
        if e != g:
            bad(f'HEADING h3 #{k} differs:\n  expected {e}\n  got      {g}')
            break
    if len(exp_q) != len(got_q):
        bad(f'HEADINGS h3: expected {len(exp_q)}, got {len(got_q)}')

# short-answer block quotes: the legend sample plus one per question
if len(blockquotes) != n_q + 1:
    bad(f'BLOCKQUOTES: expected {n_q + 1}, got {len(blockquotes)}')
else:
    exp_bq = [['**SHORT ANSWER**', None]] + [['**SHORT ANSWER**'] + [sl for sl in q['short'] if sl.strip()]
                                              for s in sections for q in s['questions']]
    for k, (bq, ex) in enumerate(zip(blockquotes[1:], exp_bq[1:])):
        if bq[0] != ex[0] or len(bq) != len(ex):
            bad(f'BLOCKQUOTE #{k + 1}: paragraphs {len(bq)} vs expected {len(ex)}')
            continue
        for got, src in zip(bq[1:], ex[1:]):
            if rendered_text(got) != docx_text(src):
                bad(f'BLOCKQUOTE #{k + 1} text differs: {got[:80]!r}')

# code, tables, lists
if fences != src_codes:
    bad(f'CODE FENCES differ: source {len(src_codes)}, parsed {len(fences)}')
    for k, (a, b2) in enumerate(zip(src_codes, fences)):
        if a != b2:
            bad(f'  first difference at fence #{k}: lang {a[0]!r}/{b2[0]!r}')
            break
got_tables = [(t['cols'], t['rows']) for t in tables]
if got_tables != src_tables:
    bad(f'TABLES differ: source {len(src_tables)}, parsed {len(got_tables)}')
    for k, (a, b2) in enumerate(zip(src_tables, got_tables)):
        if a != b2:
            bad(f'  first difference at table #{k}: {a} vs {b2}')
            break
exp_items = src_items + len(B.ACCURACY_NOTES) + len(sections) + n_q
if list_items != exp_items:
    bad(f'LIST ITEMS: expected {exp_items}, got {list_items}')
if ordered_restarts:
    bad(f'ORDERED LISTS that restart mid-way: {ordered_restarts}')

# raw HTML: only the anchors
for tag, k in html_inlines.items():
    if not re.fullmatch(r'<a id="[a-z0-9-]+">|</a>', tag):
        bad(f'RAW HTML in text: {tag!r} x{k}')
if html_blocks:
    bad(f'HTML BLOCKS: {html_blocks}')
if odd_text:
    bad(f'LEFTOVER markup characters in rendered text: {odd_text[:5]}')

# anchors and links
ids = re.findall(r'<a id="([^"]+)"></a>', text)
dups = [k for k, v in collections.Counter(ids).items() if v > 1]
if dups:
    bad(f'DUPLICATE anchors: {dups}')
exp_ids = {'contents'} | {f's{i}' for i in range(len(sections))} | \
    {f'q{i}-{q["n"]}' for i, s in enumerate(sections) for q in s['questions']}
if set(ids) != exp_ids:
    bad(f'ANCHOR set differs: missing {sorted(exp_ids - set(ids))[:5]}, extra {sorted(set(ids) - exp_ids)[:5]}')
internal = [h for h in links if h and h.startswith('#')]
missing = sorted({h for h in internal if h[1:] not in ids})
if missing:
    bad(f'BROKEN internal links: {missing[:10]}')
external = [h for h in links if h and not h.startswith('#')]
for h in external:
    if h not in ('interview-prep-plan-netherlands.md', 'interview-answers-netherlands.docx'):
        bad(f'UNEXPECTED link: {h}')
unlinked = sorted(exp_ids - {'contents'} - {h[1:] for h in internal})
if unlinked:
    bad(f'Anchors never linked to: {unlinked[:10]}')

# dialect leaks: callout keywords at the start of a paragraph or list item
for t in toks:
    if t.type == 'inline' and re.match(r'(EXAMPLE|WATCH|SAY):', t.content):
        bad(f'DIALECT LEAK: {t.content[:60]!r}')

# ---- C. text stream: every rendered text node in the file, in order, from the first section on
LABEL = {'EXAMPLE': 'Example', 'WATCH': 'Watch out', 'SAY': 'Sample wording'}
exp_stream = []
for s in sections:
    exp_stream += [docx_text(s['title']), '\u2191 Contents']
    for b in s['intro']:
        if b['t'] == 'p':
            exp_stream.append(docx_text(b['text']))
        elif b['t'] == 'callout':
            exp_stream.append(LABEL[b['kind']] + ('. ' + docx_text(b['text']) if b['text'].strip() else ''))
        elif b['t'] == 'list':
            exp_stream += [docx_text(it['text']) for it in b['items']]
        elif b['t'] == 'table':
            exp_stream += [docx_text(c) for r in b['rows'] for c in r]
    if s['questions']:
        exp_stream.append('Questions in this section')
        exp_stream += [f'Q{q["n"]} \u00b7 {docx_text(q["text"])}' for q in s['questions']]
    for q in s['questions']:
        exp_stream.append(f'{s["num"]} \u00b7 Q{q["n"]} \u2014 {docx_text(q["text"])}')
        exp_stream.append('SHORT ANSWER')
        exp_stream += [docx_text(sl) for sl in q['short'] if sl.strip()]
        if q['blocks']:
            exp_stream.append('DETAILED ANSWER')
        for b in q['blocks']:
            if b['t'] == 'p':
                exp_stream.append(docx_text(b['text']))
            elif b['t'] == 'callout':
                exp_stream.append(LABEL[b['kind']] + ('. ' + docx_text(b['text']) if b['text'].strip() else ''))
            elif b['t'] == 'list':
                exp_stream += [docx_text(it['text']) for it in b['items']]
            elif b['t'] == 'table':
                exp_stream += [docx_text(c) for r in b['rows'] for c in r]
first = next(k for k, t in enumerate(toks) if t.type == 'inline' and t.content == sections[0]['title'])
ANCHOR_ONLY = re.compile(r'<a id="[a-z0-9-]+"></a>')
got_stream = [rendered_text(t.content) for t in toks[first:]
              if t.type == 'inline' and not ANCHOR_ONLY.fullmatch(t.content)]
if got_stream != exp_stream:
    bad(f'TEXT STREAM: expected {len(exp_stream)} text nodes, got {len(got_stream)}')
    for k, (e, g) in enumerate(zip(exp_stream, got_stream)):
        if e != g:
            bad(f'  first difference at node #{k}:\n     expected: {e[:140]!r}\n          got: {g[:140]!r}')
            break

# ---- report
print(f'text stream: {len(exp_stream):,} rendered text nodes compared in order')
nonascii = collections.Counter(ch for ch in text if ord(ch) > 127)
longest = max(len(line) for line in text.split('\n'))
print(f'checked {n_text} source strings for rendered-text fidelity')
print(f'headings  h1={sum(1 for h in headings if h[0]==1)} h2={sum(1 for h in headings if h[0]==2)} '
      f'h3={sum(1 for h in headings if h[0]==3)}   questions in source: {n_q}')
print(f'blockquotes {len(blockquotes)} (1 legend + {n_q})   code fences {len(fences)}   tables {len(tables)}   '
      f'list items {list_items}')
print(f'anchors {len(ids)}   internal links {len(internal)}   external links {len(external)}')
print('non-ASCII characters used:', {k: v for k, v in nonascii.items()})
print(f'lines {len(text.split(chr(10))):,}   longest line {longest} chars   bytes {len(text.encode()):,}')
if problems:
    print(f'\n{len(problems)} PROBLEM(S):')
    for p in problems[:40]:
        print(' -', p)
    sys.exit(1)
print('\nALL CHECKS PASSED')
