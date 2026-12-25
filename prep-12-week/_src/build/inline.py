#!/usr/bin/env python3
"""Inline markup shared by the .docx and .md renderers (stdlib only).

Supported in running text:  `code`   **bold**   *italic*   [text](target)
Link targets:
    https://...        external link
    #name              link inside the same document
    doc:FILE#name      link to another document of the programme (FILE without extension; .md or .docx follows the output)
    file:NAME          a file in the same folder, name used as written (for example file:V01-java.docx)
    up:NAME#name       a file in the parent folder (for example the 4-week plan)
Anything else in square brackets, such as [N tenants], stays literal text.
"""
import re

LINK_ANY_RE = re.compile(r'\[([^\]]+)\]\(((?:https?://|#|doc:|file:|up:)[^)\s]+)\)')


def tokenize(text):
    out, buf, i, n = [], '', 0, len(text)

    def flush():
        nonlocal buf
        if buf:
            out.append(('t', buf))
            buf = ''

    while i < n:
        ch = text[i]
        if ch == '`':
            j = text.find('`', i + 1)
            if j > i:
                flush()
                out.append(('c', text[i + 1:j]))
                i = j + 1
                continue
        if ch == '[':
            m = LINK_ANY_RE.match(text, i)
            if m:
                flush()
                out.append(('a', m.group(1), m.group(2)))
                i = m.end()
                continue
        if text.startswith('**', i):
            j = text.find('**', i + 2)
            if j > i:
                flush()
                out.append(('b', tokenize(text[i + 2:j])))
                i = j + 2
                continue
        if ch == '*' and i + 1 < n and text[i + 1] not in ' *':
            j = text.find('*', i + 1)
            if j > i + 1 and text[j - 1] != ' ':
                flush()
                out.append(('i', tokenize(text[i + 1:j])))
                i = j + 1
                continue
        buf += ch
        i += 1
    flush()
    return out


def plain(text):
    """The visible text of a marked-up string."""
    parts = []
    for tk in tokenize(text):
        k = tk[0]
        if k in ('t', 'c'):
            parts.append(tk[1])
        elif k in ('b', 'i'):
            parts.append(plain_tokens(tk[1]))
        elif k == 'a':
            parts.append(tk[1])
    return ''.join(parts)


def plain_tokens(toks):
    out = []
    for tk in toks:
        k = tk[0]
        if k in ('t', 'c'):
            out.append(tk[1])
        elif k in ('b', 'i'):
            out.append(plain_tokens(tk[1]))
        elif k == 'a':
            out.append(tk[1])
    return ''.join(out)


def slug(s):
    s = re.sub(r'[^A-Za-z0-9]+', '-', plain(s)).strip('-').lower()
    return s or 'x'


def bookmark_name(anchor):
    """Word bookmark names: letters, digits and underscores, starting with a letter, 40 characters at most."""
    n = re.sub(r'[^A-Za-z0-9_]', '_', anchor)
    if not n or not n[0].isalpha():
        n = 'b_' + n
    return n[:40]


def md_target(url):
    if url.startswith('doc:'):
        file, _, anchor = url[4:].partition('#')
        return f'{file}.md' + (f'#{anchor}' if anchor else '')
    if url.startswith('file:'):
        return url[5:]
    if url.startswith('up:'):
        return '../' + url[3:]
    return url
