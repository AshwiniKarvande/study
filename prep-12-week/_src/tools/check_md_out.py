#!/usr/bin/env python3
"""Verify the generated Markdown with a CommonMark parser (needs markdown-it-py: use /tmp/ia/venv/bin/python3).

Checks, per volume: every question heading and one SHORT ANSWER block per question; code fences match the source;
every source string renders to exactly the text the .docx shows; every internal link has an anchor; every link to
another document of the programme points at a file and an anchor that exist.

Usage: /tmp/ia/venv/bin/python3 check_md_out.py [V01 ...]      (no argument: every volume that has an output)
"""
import collections
import html
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'build'))
import inline as I          # noqa: E402
import md_build as MD       # noqa: E402
import model as M           # noqa: E402
from markdown_it import MarkdownIt  # noqa: E402

md = MarkdownIt('commonmark', {'html': True}).enable(['table', 'strikethrough'])
OUT = M.ROOT
ANCHOR_RE = re.compile(r'<a id="([^"]+)"></a>')
problems = []


def bad(msg):
    problems.append(msg)


def rendered_text(src):
    return html.unescape(re.sub(r'<[^>]+>', '', md.renderInline(src)))


def fid(kind, where, s, cell=False):
    exp = I.plain(s)
    got = rendered_text(MD.md_inline(s, cell) if cell else MD.esc_block_start(MD.md_inline(s)))
    if exp != got:
        bad(f'TEXT [{kind}] {where}\n     expected: {exp[:140]!r}\n          got: {got[:140]!r}')
    return 1


def source_strings(vol):
    """(kind, where, text, is_cell) for every piece of running text of the volume."""
    for t in vol.all_topics():
        yield 'depth', t.id, t.depth, False
        groups = [(t.id + ' notes', t.notes), (t.id + ' practice', t.practice)]
        for q in t.questions:
            yield 'question', q.id, q.text, False
            for s in q.short:
                yield 'short', q.id, s, False
            groups.append((q.id, q.detail))
        for where, blocks in groups:
            for b in blocks:
                k = b['t']
                if k == 'p':
                    yield 'paragraph', where, b['text'], False
                elif k == 'callout' and b['text'].strip():
                    yield 'callout', where, b['text'], False
                elif k in ('list', 'cheat'):
                    for it in b['items']:
                        yield 'list item', where, it['text'] if isinstance(it, dict) else it, False
                elif k == 'table':
                    for r in b['rows']:
                        for c in r:
                            yield 'table cell', where, c, True
        for r_ in t.reading:
            yield 'reading', t.id, r_['title'], False


def count_code(vol):
    n = 0
    for t in vol.all_topics():
        n += sum(1 for b in t.notes + t.practice if b['t'] == 'code')
        for q in t.questions:
            n += sum(1 for b in q.detail if b['t'] == 'code')
    return n


def anchors_of(path):
    return set(ANCHOR_RE.findall(path.read_text(encoding='utf-8')))


def check_volume(vol):
    path = OUT / f'{vol.file}.md'
    if not path.exists():
        return
    text = path.read_text(encoding='utf-8')
    toks = md.parse(text)
    nq = sum(len(t.questions) for t in vol.all_topics())
    anchors = set(ANCHOR_RE.findall(text))

    qheads = [t_ for t_, nxt in zip(toks, toks[1:]) if t_.type == 'heading_open' and t_.tag == 'h4'
              and re.match(r'^[A-Z]{1,4}\d{0,2}Q?\.\d+ · ', nxt.content or '')]
    if len(qheads) != nq:
        bad(f'{vol.id}: {len(qheads)} question headings in the md, {nq} questions in the source')
    quotes = [t_ for t_ in toks if t_.type == 'blockquote_open']
    if len(quotes) != nq:
        bad(f'{vol.id}: {len(quotes)} block quotes, expected one SHORT ANSWER per question ({nq})')
    labels = text.count('> **SHORT ANSWER**')
    if labels != nq:
        bad(f'{vol.id}: {labels} SHORT ANSWER labels, expected {nq}')
    fences = [t_ for t_ in toks if t_.type == 'fence']
    if len(fences) != count_code(vol):
        bad(f'{vol.id}: {len(fences)} code fences in the md, {count_code(vol)} in the source')
    html_blocks = [t_ for t_ in toks if t_.type == 'html_block' and not ANCHOR_RE.fullmatch(t_.content.strip())]
    if html_blocks:
        bad(f'{vol.id}: unexpected raw HTML: {html_blocks[0].content[:60]!r}')

    n_text = 0
    for kind, where, s, cell in source_strings(vol):
        n_text += fid(kind, f'{vol.id} {where}', s, cell)

    n_links = 0
    cache = {}
    for t_ in toks:
        if t_.type != 'inline' or not t_.children:
            continue
        for c in t_.children:
            if c.type != 'link_open':
                continue
            href = c.attrs.get('href', '')
            n_links += 1
            if href.startswith('#'):
                if href[1:] not in anchors:
                    bad(f'{vol.id}: link to missing anchor {href}')
            elif href.startswith('http'):
                pass
            else:
                f, _, a = href.partition('#')
                p = (OUT / f).resolve()
                if not p.exists():
                    bad(f'{vol.id}: link to missing file {href}')
                elif a and p.suffix == '.md':
                    if p not in cache:
                        cache[p] = anchors_of(p)
                    if a not in cache[p]:
                        bad(f'{vol.id}: link to missing anchor {href}')
    print(f'{vol.id}: {nq} questions, {len(fences)} code fences, {n_text} text strings, {n_links} links checked')


def check_doc(name):
    path = OUT / f'{name}.md'
    if not path.exists():
        return
    toks = md.parse(path.read_text(encoding='utf-8'))
    anchors = anchors_of(path)
    n = 0
    for t_ in toks:
        if t_.type == 'inline' and t_.children:
            for c in t_.children:
                if c.type == 'link_open':
                    href = c.attrs.get('href', '')
                    n += 1
                    if href.startswith('#') and href[1:] not in anchors:
                        bad(f'{name}: link to missing anchor {href}')
                    elif not href.startswith(('http', '#')):
                        f, _, a = href.partition('#')
                        p = (OUT / f).resolve()
                        if not p.exists():
                            bad(f'{name}: link to missing file {href}')
                        elif a and p.suffix == '.md' and a not in anchors_of(p):
                            bad(f'{name}: link to missing anchor {href}')
    print(f'{name}: {n} links checked')


def main(argv):
    cat, vols = M.load_all()
    for v in vols:
        if argv and v.id not in argv:
            continue
        if v.topics or v.quiz:
            check_volume(v)
    if not argv:
        for name in ('00-start-here', '01-master-plan', '03-keyword-index', '04-old-answers-map'):
            check_doc(name)
    if problems:
        print(f'\n{len(problems)} problems:')
        for p in problems[:60]:
            print(' -', p)
        return 1
    print('ALL MARKDOWN CHECKS PASSED')
    return 0


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
