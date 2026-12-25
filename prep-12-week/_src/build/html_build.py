#!/usr/bin/env python3
"""HTML and PDF (headless Chrome) rendering of free-form documents such as the revision pack (stdlib only;
pypdf is used for the PDF metadata when it is importable).

Links to other documents of the programme (doc:, file:, up:) are shown as plain bold text in the PDF, because the
PDF has no sibling files to open; https links and links inside the document stay live.
"""
import html
import re
import subprocess
import tempfile
from pathlib import Path

import inline as I

CHROME = '/Applications/Google Chrome.app/Contents/MacOS/Google Chrome'

CSS = """
@page { size: A4; margin: 16mm 15mm 18mm;
  @bottom-center { content: "Page " counter(page) " of " counter(pages); font: 8pt Helvetica, Arial, sans-serif; color: #777; } }
* { box-sizing: border-box; }
body { font: 9.6pt/1.42 "Avenir Next", "Helvetica Neue", Arial, sans-serif; color: #1a1a1a; margin: 0; }
h1 { font-size: 23pt; color: #1F3864; margin: 0 0 3pt; }
.sub { color: #555; font-size: 11pt; margin: 0 0 12pt; }
h2 { font-size: 14.5pt; color: #1F3864; border-bottom: 1.5pt solid #1F3864; padding-bottom: 2pt; margin: 18pt 0 7pt; break-after: avoid; }
h3 { font-size: 12.5pt; color: #1F4E79; margin: 14pt 0 4pt; break-after: avoid; }
h4 { font-size: 10.8pt; color: #1F3864; margin: 11pt 0 3pt; break-after: avoid; }
h5 { font-size: 9.8pt; color: #1F3864; margin: 8pt 0 2pt; break-after: avoid; }
p { margin: 0 0 5pt; }
p.packq { font-weight: bold; color: #1F4E79; margin: 9pt 0 2pt; break-after: avoid; }
ul, ol { margin: 0 0 6pt; padding-left: 15pt; } li { margin: 0 0 1.5pt; }
li.chk { list-style: none; margin-left: -12pt; }
a { color: #0563C1; text-decoration: none; }
.short { background: #FFF3C4; border-left: 3pt solid #E0A100; padding: 4pt 8pt; margin: 2pt 0 7pt; font-family: Georgia, serif; font-size: 9.5pt; break-inside: avoid; }
.short .lab { font: bold 6.8pt Helvetica, Arial, sans-serif; letter-spacing: .09em; text-transform: uppercase; color: #7A5200; margin-bottom: 2pt; }
.short p { margin: 0 0 3pt; color: #2B2200; }
.callout { padding: 3pt 8pt; margin: 3pt 0 7pt; border-left: 3pt solid; break-inside: avoid; }
.callout.watch { background: #FDECEA; border-color: #C0392B; } .callout.watch b.l { color: #8E2A1F; }
.callout.example { background: #E8F1FA; border-color: #2E75B6; } .callout.example b.l { color: #1F4E79; }
.callout.say { background: #EAF6EC; border-color: #3C8D40; } .callout.say b.l { color: #2A6B2F; }
.cheat { background: #EEF3FA; border-left: 3pt solid #1F3864; padding: 3pt 8pt 2pt; margin: 3pt 0 8pt; }
.cheat .lab { font: bold 6.8pt Helvetica, Arial, sans-serif; letter-spacing: .09em; text-transform: uppercase; color: #1F3864; margin-bottom: 2pt; }
.cheat ul { margin: 0 0 2pt; }
table { border-collapse: collapse; width: 100%; margin: 3pt 0 8pt; font-size: 8.5pt; }
th, td { border: .5pt solid #bbb; padding: 2pt 4pt; vertical-align: top; text-align: left; }
th { background: #DCE6F1; }
tr { break-inside: avoid; }
pre { background: #f2f2f2; padding: 4pt 6pt; margin: 2pt 0 7pt; font: 7.7pt/1.3 Menlo, Consolas, monospace; white-space: pre-wrap; word-break: break-word; }
code { font: .9em Menlo, Consolas, monospace; background: #ececec; padding: 0 1.5pt; }
pre code { background: none; padding: 0; font-size: inherit; }
"""


def inline_html(text):
    return _tok(I.tokenize(text))


def _tok(toks):
    out = []
    for tk in toks:
        k = tk[0]
        if k == 't':
            out.append(html.escape(tk[1]))
        elif k == 'c':
            out.append(f'<code>{html.escape(tk[1])}</code>')
        elif k == 'b':
            out.append(f'<b>{_tok(tk[1])}</b>')
        elif k == 'i':
            out.append(f'<i>{_tok(tk[1])}</i>')
        elif k == 'a':
            url = tk[2]
            inner = _tok(I.tokenize(tk[1]))
            if url.startswith(('http://', 'https://', '#')):
                out.append(f'<a href="{html.escape(url, quote=True)}">{inner}</a>')
            else:
                out.append(f'<b>{inner}</b>')
    return ''.join(out)


def blocks_html(blocks):
    out = []
    for b in blocks:
        t = b['t']
        if t == 'p':
            cls = ' class="packq"' if b.get('style') == 'PackQ' else ''
            out.append(f'<p{cls}>{inline_html(b["text"])}</p>')
        elif t == 'h':
            lvl = min(5, max(3, b['level']))
            out.append(f'<h{lvl}>{inline_html(b["text"])}</h{lvl}>')
        elif t == 'list':
            tag = 'ol' if b['items'] and b['items'][0]['kind'] == 'num' else 'ul'
            items = []
            for it in b['items']:
                mark = ''
                cls = ''
                if it.get('check') is not None:
                    mark = '&#9745; ' if it['check'] == 'x' else '&#9744; '
                    cls = ' class="chk"'
                items.append(f'<li{cls}>{mark}{inline_html(it["text"])}</li>')
            out.append(f'<{tag}>' + ''.join(items) + f'</{tag}>')
        elif t == 'code':
            out.append(f'<pre><code>{html.escape(chr(10).join(b["lines"]))}</code></pre>')
        elif t == 'table':
            rows = b['rows']
            head = ''.join(f'<th>{inline_html(c)}</th>' for c in rows[0])
            body = ''.join('<tr>' + ''.join(f'<td>{inline_html(c)}</td>' for c in r) + '</tr>' for r in rows[1:])
            out.append(f'<table><thead><tr>{head}</tr></thead><tbody>{body}</tbody></table>')
        elif t == 'callout':
            label = {'EXAMPLE': 'Example.', 'WATCH': 'Watch out.', 'SAY': 'Sample wording.'}[b['kind']]
            out.append(f'<div class="callout {b["kind"].lower()}"><b class="l">{label}</b> {inline_html(b["text"])}</div>')
        elif t == 'cheat':
            lis = ''.join(f'<li>{inline_html(i)}</li>' for i in b['items'])
            out.append(f'<div class="cheat"><div class="lab">Cheat sheet</div><ul>{lis}</ul></div>')
        elif t == 'short':
            ps = ''.join(f'<p>{inline_html(s)}</p>' for s in b['lines'])
            out.append(f'<div class="short"><div class="lab">Short answer</div>{ps}</div>')
    return '\n'.join(out)


def doc_html(parsed):
    body = [f'<h1>{inline_html(parsed["title"])}</h1>']
    if parsed['subtitle']:
        body.append(f'<p class="sub">{inline_html(parsed["subtitle"])}</p>')
    for s in parsed['sections']:
        if s['title']:
            body.append(f'<h2 id="{I.slug(s["title"])}">{inline_html(s["title"])}</h2>')
        body.append(blocks_html(s['blocks']))
    return ('<!doctype html><html lang="en-GB"><head><meta charset="utf-8">'
            f'<title>{html.escape(I.plain(parsed["title"]))}</title><style>{CSS}</style></head><body>'
            + '\n'.join(body) + '</body></html>')


def make_pdf(parsed, out_path):
    """Render with headless Chrome; returns the page count (None if pypdf is not importable)."""
    out_path = Path(out_path)
    with tempfile.TemporaryDirectory(prefix='prep-pdf-') as tmp:
        tmp = Path(tmp)
        html_path = tmp / 'doc.html'
        html_path.write_text(doc_html(parsed), encoding='utf-8')
        raw = tmp / 'raw.pdf'
        r = subprocess.run([CHROME, '--headless=new', '--disable-gpu', '--no-pdf-header-footer',
                            f'--user-data-dir={tmp}/profile', '--use-mock-keychain', '--password-store=basic',
                            f'--print-to-pdf={raw}', f'file://{html_path}'],
                           capture_output=True, text=True, timeout=180)
        if not raw.exists():
            raise SystemExit('Chrome produced no PDF:\n' + r.stderr[-1200:])
        out_path.parent.mkdir(parents=True, exist_ok=True)
        try:
            from pypdf import PdfReader, PdfWriter
        except ImportError:
            out_path.write_bytes(raw.read_bytes())
            return None
        reader = PdfReader(str(raw))
        writer = PdfWriter(clone_from=reader)
        writer.add_metadata({'/Title': I.plain(parsed['title']), '/Subject': 'Interview preparation programme',
                             '/Creator': 'HTML rendered with Google Chrome', '/Producer': 'Skia/PDF'})
        with open(out_path, 'wb') as fh:
            writer.write(fh)
        return len(reader.pages)
