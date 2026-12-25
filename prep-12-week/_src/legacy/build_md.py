#!/usr/bin/env python3
"""Render the interview answers as GitHub-flavoured Markdown (stdlib only).

Uses the parser in build.py, so the .md and the .docx come from the same content files.
Usage: python3 build_md.py [output.md]
"""
import datetime
import importlib.util
import re
import sys
from pathlib import Path

_spec = importlib.util.spec_from_file_location('ia_build', '/tmp/ia/build.py')
B = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(B)  # build.py only builds when run as __main__

OUT = Path(sys.argv[1]) if len(sys.argv) > 1 else Path('/tmp/ia/out.md')
PLAN = 'interview-prep-plan-netherlands.md'
DOCX = 'interview-answers-netherlands.docx'
TODAY = datetime.date(2026, 12, 21).strftime('%-d %B %Y')
CALLOUT_LABEL = {'EXAMPLE': 'Example', 'WATCH': 'Watch out', 'SAY': 'Sample wording'}


# ---------------------------------------------------------------- inline
def esc_text(s, cell=False):
    """Escape literal text so no Markdown renderer reads it as markup."""
    s = s.replace('\\', '\\\\')
    for ch in '`*<~$':
        s = s.replace(ch, '\\' + ch)
    s = re.sub(r'&(?=[A-Za-z0-9#]+;)', r'\\&', s)                # looks like an entity
    s = re.sub(r'(?<![A-Za-z0-9])_|_(?![A-Za-z0-9])', r'\\_', s)  # emphasis at a word edge
    s = re.sub(r'\](?=[(\[])', r'\\]', s)                         # would start a link
    if cell:
        s = s.replace('|', '\\|')
    return s


def code_span(c, cell=False):
    if cell:
        c = c.replace('|', '\\|')
    if not c:
        return ''
    if c.startswith(' ') and c.endswith(' ') and c.strip():
        c = ' ' + c + ' '  # CommonMark strips one space from each side
    return f'`{c}`'


def md_inline(text, cell=False):
    """Same tokenising as build.inline(): `code`, **bold**, *italic*; anything else is literal."""
    out = []
    buf = ''
    i = 0
    n = len(text)

    def flush():
        nonlocal buf
        if buf:
            out.append(esc_text(buf, cell))
            buf = ''

    while i < n:
        ch = text[i]
        if ch == '`':
            j = text.find('`', i + 1)
            if j > i:
                flush()
                out.append(code_span(text[i + 1:j], cell))
                i = j + 1
                continue
        if text.startswith('**', i):
            j = text.find('**', i + 2)
            if j > i:
                flush()
                out.append('**' + md_inline(text[i + 2:j], cell) + '**')
                i = j + 2
                continue
        if ch == '*' and i + 1 < n and text[i + 1] not in ' *':
            j = text.find('*', i + 1)
            if j > i + 1 and text[j - 1] != ' ':
                flush()
                out.append('*' + md_inline(text[i + 1:j], cell) + '*')
                i = j + 1
                continue
        buf += ch
        i += 1
    flush()
    return ''.join(out)


_BLOCK_START = re.compile(r'^(#{1,6}(?:\s|$)|[-+](?:\s|$)|\d{1,9}[.)](?:\s|$)|>|\||~~~|\[[^\]]*\]:)')


def esc_block_start(s):
    """A paragraph must not begin with something that is block syntax (heading, list, quote...)."""
    if not _BLOCK_START.match(s):
        return s
    if s[0].isdigit():
        k = re.match(r'\d+', s).end()
        return s[:k] + '\\' + s[k:]
    return '\\' + s


# ---------------------------------------------------------------- blocks
def md_list(block):
    lines = []
    counters = [0, 0]
    prev = -1
    for it in block['items']:
        lvl = min(it['level'], prev + 1)  # an indented first item would become a code block
        prev = lvl
        if lvl == 0:
            counters[1] = 0
        if it['kind'] == 'num':
            if lvl == 0:
                counters[0] += 1
                marker = f'{counters[0]}.'
            else:
                counters[1] += 1
                marker = f'{counters[1]}.'
        else:
            marker = '-'
        lines.append('    ' * lvl + f'{marker} ' + esc_block_start(md_inline(it['text'])))
    return '\n'.join(lines)


def md_code(block):
    body = '\n'.join(block['lines'])
    fence = '```'
    while fence in body:
        fence += '`'
    return f"{fence}{block.get('lang', '')}\n{body}\n{fence}"


def md_table(block):
    rows = block['rows']
    ncol = len(rows[0])

    def row(cells):
        return '| ' + ' | '.join(md_inline(c, cell=True) for c in cells) + ' |'

    lines = [row(rows[0]), '|' + '|'.join(['---'] * ncol) + '|']
    lines += [row(r) for r in rows[1:]]
    return '\n'.join(lines)


def md_callout(block):
    label = CALLOUT_LABEL[block['kind']]
    text = block['text'].strip()
    if not text:
        return f'**{label}**'  # the example is the code block that follows
    return f'**{label}.** ' + md_inline(text)


def md_short(lines):
    out = ['> **SHORT ANSWER**']
    for s in lines:
        if s.strip():
            out += ['>', '> ' + esc_block_start(md_inline(s))]
    return '\n'.join(out)


def md_blocks(blocks):
    out = []
    for b in blocks:
        t = b['t']
        if t == 'p':
            out.append(esc_block_start(md_inline(b['text'])))
        elif t == 'list':
            out.append(md_list(b))
        elif t == 'code':
            out.append(md_code(b))
        elif t == 'table':
            out.append(md_table(b))
        elif t == 'callout':
            out.append(md_callout(b))
    return out


# ------------------------------------------------------------- structure
def md_question(idx, sec, q):
    out = ['---',
           f'<a id="q{idx}-{q["n"]}"></a>',
           f'### {sec["num"]} \u00b7 Q{q["n"]} \u2014 {md_inline(q["text"])}']
    if not q['short']:
        B.warnings.append(f'no short answer: {sec["num"]} Q{q["n"]}')
    out.append(md_short(q['short']))
    if q['blocks']:
        out.append('**DETAILED ANSWER**')
        out += md_blocks(q['blocks'])
    return out


def md_section(idx, sec):
    out = ['---',
           f'<a id="s{idx}"></a>',
           f'## {md_inline(sec["title"])}',
           '[\u2191 Contents](#contents)']
    out += md_blocks(sec['intro'])
    if sec['questions']:
        out.append('**Questions in this section**')
        out.append('\n'.join(
            f'- [Q{q["n"]} \u00b7 {md_inline(q["text"])}](#q{idx}-{q["n"]})' for q in sec['questions']))
    for q in sec['questions']:
        out += md_question(idx, sec, q)
    return out


def front_matter(sections):
    total_q = sum(len(s['questions']) for s in sections)
    out = ['# Interview answers',
           '**Senior and staff backend roles in the Netherlands**',
           f'Companion to [{PLAN}]({PLAN}) \u00b7 prepared {TODAY} \u00b7 {total_q} questions answered \u00b7 '
           f'the same content is also in [{DOCX}]({DOCX})',
           '## How to use this document',
           'Every question from the plan is repeated in full, followed by two answers. Read the '
           '**short answers** when you are revising, and the **detailed answers** when you want the '
           'reasoning, trade-offs and examples.',
           md_short(['This block quote, labelled SHORT ANSWER, is the version to say first. It is the '
                     'part to revise from, and it stands alone.']),
           '**DETAILED ANSWER**',
           'Normal text: the explanation, with lists, tables and `code` where they help.']
    for kind, text in (('EXAMPLE', 'A worked example or a code sample.'),
                       ('WATCH', 'A common mistake, or something to check before you say it in an interview.'),
                       ('SAY', 'A line you could say aloud. Square brackets, like [N tenants], are facts '
                               'only you know.')):
        out.append(md_callout({'kind': kind, 'text': text}))
    out.append('Markdown has no fonts or colours. The Word version sets the short answer in a serif font '
               'in an amber box; here it is the block quote, and it is the only block quote in the '
               'document. Search for `SHORT ANSWER` to jump between them.')
    out.append('## Notes on accuracy')
    out.append('\n'.join('- ' + esc_block_start(md_inline(t)) for t in B.ACCURACY_NOTES))
    out.append('<a id="contents"></a>')
    out.append('## Contents')
    items = []
    for idx, sec in enumerate(sections):
        nq = len(sec['questions'])
        items.append(f'- [{md_inline(sec["title"])}](#s{idx}) \u00b7 {nq} question' + ('s' if nq != 1 else ''))
    out.append('\n'.join(items))
    return out


def build():
    sections = B.parse_all()
    parts = front_matter(sections)
    for idx, sec in enumerate(sections):
        parts += md_section(idx, sec)
    text = '\n\n'.join(parts) + '\n'
    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text(text, encoding='utf-8')
    total = 0
    for sec in sections:
        total += len(sec['questions'])
        print(f'{sec["title"]:<48} {len(sec["questions"]):>3} questions')
    print(f'TOTAL {total} questions, {len(text):,} characters, {text.count(chr(10)) + 1:,} lines -> {OUT}')
    for w in B.warnings:
        print('WARN', w)


if __name__ == '__main__':
    build()
