#!/usr/bin/env python3
"""GitHub-flavoured Markdown renderer for volumes and free-form documents (stdlib only)."""
import re
from pathlib import Path

import inline as I
import layout as L
import model as M

CALLOUT_LABEL = {'EXAMPLE': 'Example', 'WATCH': 'Watch out', 'SAY': 'Sample wording'}


# ---------------------------------------------------------------- inline
def esc_text(s, cell=False):
    """Escape literal text so no Markdown renderer reads it as markup."""
    s = s.replace('\\', '\\\\')
    for ch in '`*<~$':
        s = s.replace(ch, '\\' + ch)
    s = re.sub(r'&(?=[A-Za-z0-9#]+;)', r'\\&', s)
    s = re.sub(r'(?<![A-Za-z0-9])_|_(?![A-Za-z0-9])', r'\\_', s)
    s = re.sub(r'\](?=[(\[])', r'\\]', s)
    if cell:
        s = s.replace('|', '\\|')
    return s


def code_span(c, cell=False):
    if cell:
        c = c.replace('|', '\\|')
    if not c:
        return ''
    if '`' in c:
        return '`` ' + c + ' ``'
    if c.startswith(' ') and c.endswith(' ') and c.strip():
        c = ' ' + c + ' '
    return f'`{c}`'


def md_inline(text, cell=False):
    return _tok(I.tokenize(text), cell)


def _tok(toks, cell):
    out = []
    for tk in toks:
        k = tk[0]
        if k == 't':
            out.append(esc_text(tk[1], cell))
        elif k == 'c':
            out.append(code_span(tk[1], cell))
        elif k == 'b':
            out.append('**' + _tok(tk[1], cell) + '**')
        elif k == 'i':
            out.append('*' + _tok(tk[1], cell) + '*')
        elif k == 'a':
            out.append('[' + _tok(I.tokenize(tk[1]), cell) + '](' + I.md_target(tk[2]) + ')')
    return ''.join(out)


_BLOCK_START = re.compile(r'^(#{1,6}(?:\s|$)|[-+](?:\s|$)|\d{1,9}[.)](?:\s|$)|>|\||~~~|\[[^\]]*\]:)')


def esc_block_start(s):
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
        lvl = min(it['level'], prev + 1)
        prev = lvl
        if lvl == 0:
            counters[1] = 0
        if it.get('check') is not None:
            marker = '- [x]' if it['check'] == 'x' else '- [ ]'
        elif it['kind'] == 'num':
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
    out = f"{fence}{block.get('lang', '')}\n{body}\n{fence}"
    if block.get('tested'):
        out += '\n*tested: compiled and run*'
    return out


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
        return f'**{label}**'
    return f'**{label}.** ' + md_inline(text)


def md_short(lines):
    out = ['> **SHORT ANSWER**']
    for s in lines:
        if s.strip():
            out += ['>', '> ' + esc_block_start(md_inline(s))]
    return '\n'.join(out)


def md_blocks(blocks, hbase=4):
    """hbase: Markdown heading level used for source '###' headings."""
    out = []
    for b in blocks:
        t = b['t']
        if t == 'p':
            txt = md_inline(b['text'])
            out.append(esc_block_start(txt))
        elif t == 'h':
            level = min(6, hbase + (b['level'] - 3))
            out.append('#' * level + ' ' + md_inline(b['text']))
        elif t == 'list':
            out.append(md_list(b))
        elif t == 'code':
            out.append(md_code(b))
        elif t == 'table':
            out.append(md_table(b))
        elif t == 'callout':
            out.append(md_callout(b))
        elif t == 'cheat':
            out.append('**Cheat sheet**\n\n' + '\n'.join('- ' + esc_block_start(md_inline(i)) for i in b['items']))
        elif t == 'short':
            out.append(md_short(b['lines']))
    return out


# ---------------------------------------------------------------- volume
def md_question(q):
    r = q.rating or 1
    out = [f'<a id="{q.anchor}"></a>',
           f'#### {q.id} · {M.STARS.get(q.rating, "")} · {md_inline(q.text)}']
    if q.problem:
        p_ = q.problem
        bits = [f'Pattern: {p_.get("pattern", "")}', p_.get('level', '').capitalize(), f'Target {p_.get("target", "")}']
        if p_.get('practice') and p_['practice'].lower() != 'none':
            bits.append(f'Practise: {p_["practice"]}')
        if p_.get('4w'):
            bits.append(f'[4W-{p_["4w"]}]')
        out.append('*' + esc_text(' · '.join(b for b in bits if b)) + '*')
    out.append(md_short(q.short))
    out.append('**DETAILED ANSWER**')
    out += md_blocks(q.detail, hbase=5)
    if q.see:
        out.append('**See also:** ' + ' · '.join(f'[{s}](#{s.lower().replace(".", "-")})' for s in q.see))
    if q.read:
        out.append('**Read more:** ' + ' · '.join(f'[{esc_text(r_["title"])}]({r_["url"]})' for r_ in q.read))
    return out


def md_topic(t, cat):
    r = t.rating
    leg = cat['rating_legend'][str(r)]
    out = ['---', f'<a id="{t.anchor}"></a>', f'## {t.id} · {md_inline(t.title)}', '[↑ Contents](#contents)',
           f'**{leg["stars"]} {leg["label"]}.** **How deep to prepare.** ' + md_inline(t.depth)]
    if t.notes:
        out += [f'<a id="{t.anchor}-notes"></a>', '### Notes']
        out += md_blocks(t.notes)
    if t.questions:
        out += [f'<a id="{t.anchor}-questions"></a>', '### Questions']
        out += md_blocks(t.questions_intro)
        out.append('\n'.join(
            f'- [{q.id}](#{q.anchor}) {M.STARS.get(q.rating, "")} {md_inline(L._short_title(q.text))}' for q in t.questions))
        for q in t.questions:
            out.append('---')
            out += md_question(q)
    if t.practice:
        out += [f'<a id="{t.anchor}-practice"></a>', '### Practice']
        out += md_blocks(t.practice)
    if t.reading:
        out += [f'<a id="{t.anchor}-reading"></a>', '### Further reading']
        items = []
        for r_ in t.reading:
            line = f'- [{esc_text(r_["title"])}]({r_["url"]})'
            if r_['desc']:
                line += ' - ' + md_inline(r_['desc'])
            items.append(line)
        out.append('\n'.join(items))
    return out


def render_volume(vol, cat, path, report=None):
    from docx_build import mark_tested
    parts = [f'# {vol.id} · {md_inline(vol.title)}', f'**{md_inline(vol.subtitle)}**', esc_text(L.stats_line(vol))]
    for title, blocks in L.front_sections(vol, cat):
        if title == 'Contents':
            parts.append('<a id="contents"></a>')
        parts.append(f'## {md_inline(title)}')
        parts += md_blocks(blocks, hbase=3)
    for t in vol.all_topics():
        if report is not None:
            mark_tested(t, report)
        parts += md_topic(t, cat)
    kw_blocks, _ = L.keyword_index(vol)
    parts += ['---', '<a id="keyword-index"></a>', '## Keyword index', '[↑ Contents](#contents)']
    parts += md_blocks(kw_blocks, hbase=3)
    text = '\n\n'.join(parts) + '\n'
    Path(path).parent.mkdir(parents=True, exist_ok=True)
    Path(path).write_text(text, encoding='utf-8')
    return text


def render_doc(parsed, path, contents=True):
    parts = [f'# {md_inline(parsed["title"])}']
    if parsed['subtitle']:
        parts.append(f'**{md_inline(parsed["subtitle"])}**')
    secs = [s for s in parsed['sections'] if s['title']]
    for s in parsed['sections']:
        if s['title'] is None:
            parts += md_blocks(s['blocks'], hbase=3)
    if contents and len(secs) > 3:
        parts.append('<a id="contents"></a>')
        parts.append('## Contents')
        parts.append('\n'.join(f'- [{md_inline(s["title"])}](#{I.slug(s["title"])})' for s in secs))
    for s in secs:
        parts.append(f'<a id="{I.slug(s["title"])}"></a>')
        parts.append(f'## {md_inline(s["title"])}')
        parts += md_blocks(s['blocks'], hbase=3)
    text = '\n\n'.join(parts) + '\n'
    Path(path).parent.mkdir(parents=True, exist_ok=True)
    Path(path).write_text(text, encoding='utf-8')
    return text
