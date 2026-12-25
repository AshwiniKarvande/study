#!/usr/bin/env python3
"""Renderer-neutral document layout: front matter, contents, rating lists, keyword index (stdlib only).

Everything here is returned as 'blocks' (the same structures the parser produces) so that the .docx and
the .md renderers show exactly the same text.
"""
import collections
import datetime
import re

import inline as I
import model as M

TODAY = datetime.date(2026, 12, 23)
PROGRAMME = 'Interview preparation programme'


def stars(r):
    return M.STARS[r]


def plural(n, word):
    return f'{n} {word}' + ('' if n == 1 else 's')


def label(cat, r):
    return cat['rating_legend'][str(r)]['label']


def p(text, **kw):
    b = {'t': 'p', 'text': text}
    b.update(kw)
    return b


def lst(items, kind='bul'):
    return {'t': 'list', 'items': [{'kind': kind, 'level': 0, 'text': t, 'check': None} for t in items]}


def table(rows):
    return {'t': 'table', 'rows': rows}


def h(level, text):
    return {'t': 'h', 'level': level, 'text': text}


def legend_table(cat):
    rows = [['Rating', 'Label', 'How deep to prepare']]
    for r in (3, 2, 1):
        leg = cat['rating_legend'][str(r)]
        rows.append([leg['stars'], leg['label'], leg['depth']])
    return table(rows)


def how_to_use(cat):
    return [
        p('Every topic has four parts. **Notes** give the mental model and the facts a question assumes, and end in a '
          'cheat sheet. **Questions** each have a short answer to say aloud and a detailed answer with the reasoning. '
          '**Practice** has hands-on exercises. **Further reading** lists external sources.'),
        p('Every topic and every question carries a rating that tells you how deep to prepare:'),
        legend_table(cat),
        p('**Study paths.** Must have only: read the ★★★ questions (listed below). Standard: ★★★ and ★★. Everything: '
          'all questions in order. When time is short, drop the ★ items first.'),
        p('**Short and detailed answers.** The short answer is the version to say first. It stands alone and is what you '
          'revise from. In the Word file it is a serif font in an amber box; in the Markdown file it is the only block '
          'quote labelled SHORT ANSWER. The detailed answer follows with the reasoning, trade-offs and examples. '
          'Callouts mark a worked **Example**, a **Watch out** (a trap or common mistake) and **Sample wording** '
          '(words to say aloud).'),
        p('**Code.** Blocks marked *tested* were compiled and run before this document was built, so they work as '
          'printed. Fragments are not marked.'),
        p('**Links.** External links were opened when the document was written. A site that blocks automated checks is '
          'marked in the build report; if one fails later, search for the page title.'),
    ]


def contents_blocks(vol, cat):
    rows = [['Topic', 'Title', 'Rating', 'Questions']]
    for t in vol.all_topics():
        rows.append([f'[{t.id}](#{t.anchor})', t.title, f'{stars(t.rating)} {label(cat, t.rating)}', str(len(t.questions))])
    blocks = [table(rows)]
    if vol.planned:
        names = ', '.join(f"{t['id']} {t['title']}" for t in vol.planned)
        blocks.append(p(f'**Still to come in this volume:** {names}.'))
    return blocks


def rating_lists(vol, cat):
    blocks = []
    by = collections.defaultdict(list)
    for t, q in vol.questions():
        by[q.rating or 0].append(q)
    for r in (3, 2, 1):
        qs = by.get(r, [])
        if not qs:
            continue
        blocks.append(h(4, f'{stars(r)} {label(cat, r)}: {plural(len(qs), "question")}'))
        blocks.append({'t': 'list', 'items': [
            {'kind': 'bul', 'level': 0, 'text': f'[{q.id}](#{q.anchor}) {_short_title(q.text)}', 'check': None}
            for q in qs], 'style': 'IndexList'})
    return blocks


def _short_title(text, limit=110):
    t = I.plain(text)
    return t if len(t) <= limit else t[:limit - 1].rstrip() + '…'


def keyword_index(vol):
    idx = collections.defaultdict(list)
    for t, q in vol.questions():
        seen = set()
        for k in q.keywords:
            key = k.strip().lower()
            if key and key not in seen:
                seen.add(key)
                idx[key].append(q)
    blocks = []
    letter = None
    for key in sorted(idx, key=lambda s: (not s[0].isalpha(), s)):
        first = key[0].upper() if key[0].isalpha() else '#'
        if first != letter:
            letter = first
            blocks.append(h(4, letter))
        links = ' · '.join(f'[{q.id}](#{q.anchor})' for q in idx[key])
        blocks.append(p(f'**{key}** — {links}', style='IndexText'))
    return blocks, idx


def front_sections(vol, cat):
    """(title, blocks) pairs shown before the topics."""
    out = [('How to use this volume', how_to_use(cat))]
    out += [(s['title'], s['blocks']) for s in vol.front if s['title']]
    out.append(('Contents', contents_blocks(vol, cat)))
    out.append(('Questions by rating', rating_lists(vol, cat)))
    return out


def subtitle(vol):
    return f'{vol.subtitle}'


def stats_line(vol):
    n = sum(len(t.questions) for t in vol.all_topics())
    return (f'{PROGRAMME} · {vol.id} · prepared {TODAY.day} {TODAY.strftime("%B %Y")} · '
            f'{plural(len(vol.all_topics()), "topic")} · {plural(n, "question")}')


# ---------------------------------------------------------------- free-form documents
def parse_doc(text):
    """# Title, optional 'SUBTITLE:' line, then '## ' sections whose bodies are ordinary blocks."""
    lines = text.split('\n')
    title, subtitle_, sections = '', '', []
    cur = None
    in_fence = False
    issues = []
    for line in lines:
        if line.strip().startswith('```'):
            in_fence = not in_fence
        if not in_fence:
            if line.startswith('# ') and not title:
                title = line[2:].strip()
                continue
            if line.startswith('SUBTITLE:') and not sections and cur is None:
                subtitle_ = line.split(':', 1)[1].strip()
                continue
            if line.startswith('## '):
                cur = {'title': line[3:].strip(), 'lines': []}
                sections.append(cur)
                continue
        if cur is None:
            cur = {'title': None, 'lines': []}
            sections.append(cur)
        cur['lines'].append(line)
    out = []
    for s in sections:
        blocks = M.parse_blocks(s['lines'], issues, s['title'] or 'intro')
        if s['title'] or blocks:
            out.append({'title': s['title'], 'blocks': blocks})
    return {'title': title, 'subtitle': subtitle_, 'sections': out, 'issues': issues}
