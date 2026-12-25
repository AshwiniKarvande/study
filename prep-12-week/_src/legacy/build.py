#!/usr/bin/env python3
"""Build interview-answers .docx from the markdown-like content files (stdlib only)."""
import re
import sys
import zipfile
import datetime
from pathlib import Path
from xml.sax.saxutils import escape

CONTENT = Path('/tmp/ia/content')
OUT = Path(sys.argv[1]) if len(sys.argv) > 1 else Path('/tmp/ia/out.docx')

W_NS = 'http://schemas.openxmlformats.org/wordprocessingml/2006/main'
R_NS = 'http://schemas.openxmlformats.org/officeDocument/2006/relationships'

BODY, SHORT, CODE = 'Calibri', 'Georgia', 'Consolas'
NAVY, BLUE, GRAY = '1F3864', '1F4E79', '7F7F7F'
CONTENT_W = 9746  # A4 width 11906 minus 2 x 1080 margins

CALLOUT = {
    'EXAMPLE': ('Example. ', 'E8F1FA', '2E75B6', '1F4E79'),
    'WATCH': ('Watch out. ', 'FDECEA', 'C0392B', '8E2A1F'),
    'SAY': ('Sample wording. ', 'EAF6EC', '3C8D40', '2A6B2F'),
}

# Shared by the .docx and .md builders so the two cannot drift apart.
ACCURACY_NOTES = [
    'The technical answers are written for the versions in your plan (Java 25, Spring Boot 4.x, '
    'Kubernetes with the Gateway API). Where a point depends on a version and I could not check it '
    'against current documentation, the answer says so.',
    'Questions about you (your stories, your service, your numbers) are model answers with '
    '[square brackets]. Fill in true details and delete any sentence you cannot support. '
    'Examples marked "illustrative" are not your history.',
    'Prices, GPU throughput and similar figures are rough, to show the method. Look up or measure '
    'the real values.',
    'Facts quoted from the plan itself (visa threshold, salary ranges, the Veracode and USENIX '
    'figures, EU AI Act dates) are repeated as the plan states them. Check the sources before you '
    'quote them to an interviewer.',
]

warnings = []


def esc(s):
    return escape(s)


# ---------------------------------------------------------------- runs
def rpr(d):
    """Run properties in schema order."""
    x = ''
    if d.get('font'):
        f = d['font']
        x += f'<w:rFonts w:ascii="{f}" w:hAnsi="{f}" w:eastAsia="{f}" w:cs="{f}"/>'
    if d.get('b'):
        x += '<w:b/><w:bCs/>'
    if d.get('i'):
        x += '<w:i/><w:iCs/>'
    if d.get('caps'):
        x += '<w:caps/>'
    if d.get('color'):
        x += f'<w:color w:val="{d["color"]}"/>'
    if d.get('spacing'):
        x += f'<w:spacing w:val="{d["spacing"]}"/>'
    if d.get('sz'):
        x += f'<w:sz w:val="{d["sz"]}"/><w:szCs w:val="{d["sz"]}"/>'
    if d.get('u'):
        x += '<w:u w:val="single"/>'
    if d.get('shd'):
        x += f'<w:shd w:val="clear" w:color="auto" w:fill="{d["shd"]}"/>'
    return f'<w:rPr>{x}</w:rPr>' if x else ''


def run(text, **fmt):
    if text == '':
        return ''
    return f'<w:r>{rpr(fmt)}<w:t xml:space="preserve">{esc(text)}</w:t></w:r>'


def inline(text, **base):
    """Parse **bold**, *italic* and `code` into runs."""
    out = []
    buf = ''
    i = 0
    n = len(text)

    def flush():
        nonlocal buf
        if buf:
            out.append(run(buf, **base))
            buf = ''

    while i < n:
        ch = text[i]
        if ch == '`':
            j = text.find('`', i + 1)
            if j > i:
                flush()
                size = max((base.get('sz') or 21) - 2, 14)
                fmt = dict(base)
                fmt.update({'font': CODE, 'sz': size, 'shd': 'ECECEC'})
                out.append(run(text[i + 1:j], **fmt))
                i = j + 1
                continue
        if text.startswith('**', i):
            j = text.find('**', i + 2)
            if j > i:
                flush()
                fmt = dict(base)
                fmt['b'] = True
                out.append(inline(text[i + 2:j], **fmt))
                i = j + 2
                continue
        if ch == '*' and i + 1 < n and text[i + 1] not in ' *':
            j = text.find('*', i + 1)
            if j > i + 1 and text[j - 1] != ' ':
                flush()
                fmt = dict(base)
                fmt['i'] = True
                out.append(inline(text[i + 1:j], **fmt))
                i = j + 1
                continue
        buf += ch
        i += 1
    flush()
    return ''.join(out)


def plain(text):
    return re.sub(r'[`*]', '', text)


# ---------------------------------------------------------- paragraphs
def ppr(style=None, keepNext=False, keepLines=False, pageBreakBefore=False,
        numId=None, ilvl=0, spacing=None, ind=None, jc=None, shd=None, pBdr=None, mark_sz=None):
    x = ''
    if style:
        x += f'<w:pStyle w:val="{style}"/>'
    if keepNext:
        x += '<w:keepNext/>'
    if keepLines:
        x += '<w:keepLines/>'
    if pageBreakBefore:
        x += '<w:pageBreakBefore/>'
    if numId is not None:
        x += f'<w:numPr><w:ilvl w:val="{ilvl}"/><w:numId w:val="{numId}"/></w:numPr>'
    if pBdr:
        x += f'<w:pBdr>{pBdr}</w:pBdr>'
    if shd:
        x += f'<w:shd w:val="clear" w:color="auto" w:fill="{shd}"/>'
    if spacing:
        x += '<w:spacing ' + ' '.join(f'w:{k}="{v}"' for k, v in spacing.items()) + '/>'
    if ind:
        x += '<w:ind ' + ' '.join(f'w:{k}="{v}"' for k, v in ind.items()) + '/>'
    if jc:
        x += f'<w:jc w:val="{jc}"/>'
    if mark_sz:
        x += f'<w:rPr><w:sz w:val="{mark_sz}"/><w:szCs w:val="{mark_sz}"/></w:rPr>'
    return f'<w:pPr>{x}</w:pPr>' if x else ''


def para(content='', **kw):
    return f'<w:p>{ppr(**kw)}{content}</w:p>'


def spacer(height=120):
    """A thin empty paragraph, needed between adjacent tables and used as a gap after boxes."""
    return para('', spacing={'before': 0, 'after': 0, 'line': height, 'lineRule': 'exact'}, mark_sz=8)


def box_table(inner_xml, fill, left_color=None, left_sz=24, pad=(90, 170, 90, 130), cant_split=True):
    """A one-cell shaded table: renders identically in Word, Pages and LibreOffice."""
    top, left, bottom, right = pad
    left_b = (f'<w:left w:val="single" w:sz="{left_sz}" w:space="0" w:color="{left_color}"/>'
              if left_color else '<w:left w:val="nil"/>')
    return ('<w:tbl><w:tblPr>'
            f'<w:tblW w:w="{CONTENT_W}" w:type="dxa"/>'
            f'<w:tblBorders><w:top w:val="nil"/>{left_b}<w:bottom w:val="nil"/><w:right w:val="nil"/>'
            '<w:insideH w:val="nil"/><w:insideV w:val="nil"/></w:tblBorders>'
            '<w:tblLayout w:type="fixed"/>'
            f'<w:tblCellMar><w:top w:w="{top}" w:type="dxa"/><w:left w:w="{left}" w:type="dxa"/>'
            f'<w:bottom w:w="{bottom}" w:type="dxa"/><w:right w:w="{right}" w:type="dxa"/></w:tblCellMar>'
            '<w:tblLook w:val="0000" w:firstRow="0" w:lastRow="0" w:firstColumn="0" w:lastColumn="0" '
            'w:noHBand="1" w:noVBand="1"/></w:tblPr>'
            f'<w:tblGrid><w:gridCol w:w="{CONTENT_W}"/></w:tblGrid>'
            '<w:tr>' + ('<w:trPr><w:cantSplit/></w:trPr>' if cant_split else '') +
            f'<w:tc><w:tcPr><w:tcW w:w="{CONTENT_W}" w:type="dxa"/>'
            f'<w:shd w:val="clear" w:color="auto" w:fill="{fill}"/></w:tcPr>{inner_xml}</w:tc></w:tr></w:tbl>')


SHORT_FILL, SHORT_BORDER = 'FFF3C4', 'E0A100'


def short_box(lines_xml_list):
    """The short-answer box: label plus one paragraph per line, inside a shaded one-cell table."""
    inner = para(run('Short answer', b=True, font=SHORT, sz=17, caps=True, color='7A5200', spacing=20),
                 style='ShortLabel')
    for idx, x in enumerate(lines_xml_list):
        last = idx == len(lines_xml_list) - 1
        inner += para(x, style='ShortAnswer', spacing={'before': 0, 'after': 0 if last else 70})
    return box_table(inner, SHORT_FILL, SHORT_BORDER, 30) + spacer(160)


_bm_id = [100]


def bookmark(name, inner):
    _bm_id[0] += 1
    i = _bm_id[0]
    return f'<w:bookmarkStart w:id="{i}" w:name="{name}"/>{inner}<w:bookmarkEnd w:id="{i}"/>'


def link(anchor, inner_runs):
    return f'<w:hyperlink w:anchor="{anchor}" w:history="1">{inner_runs}</w:hyperlink>'


# ------------------------------------------------------------- parsing
LIST_RE = re.compile(r'^(\s*)(-|\d+\.) (.*)$')
CALLOUT_RE = re.compile(r'^(EXAMPLE|WATCH|SAY):\s*(.*)$')


def is_special(line):
    s = line.strip()
    return (s.startswith('```') or s.startswith('|') or bool(CALLOUT_RE.match(line))
            or bool(LIST_RE.match(line)))


def parse_blocks(lines):
    blocks = []
    i = 0
    n = len(lines)
    while i < n:
        line = lines[i]
        if not line.strip():
            i += 1
            continue
        if line.strip().startswith('```'):
            lang = line.strip()[3:].strip()
            i += 1
            code = []
            while i < n and not lines[i].strip().startswith('```'):
                code.append(lines[i].replace('\t', '    '))
                i += 1
            i += 1
            for c in code:
                if len(c) > 108:
                    warnings.append(f'long code line ({len(c)}): {c[:60]}')
            blocks.append({'t': 'code', 'lines': code, 'lang': lang})
            continue
        if line.strip().startswith('|'):
            rows = []
            while i < n and lines[i].strip().startswith('|'):
                cells = [c.strip() for c in lines[i].strip().strip('|').split('|')]
                if not all(re.fullmatch(r':?-{2,}:?', c) for c in cells):
                    rows.append(cells)
                i += 1
            width = len(rows[0])
            for r_ in rows:
                if len(r_) != width:
                    warnings.append(f'table row width mismatch: {r_[:2]}')
                    r_.extend([''] * (width - len(r_)))
                    del r_[width:]
            blocks.append({'t': 'table', 'rows': rows})
            continue
        m = CALLOUT_RE.match(line)
        if m:
            kind, first = m.group(1), m.group(2)
            text = [first]
            i += 1
            while i < n and lines[i].strip() and not is_special(lines[i]):
                text.append(lines[i].strip())
                i += 1
            blocks.append({'t': 'callout', 'kind': kind, 'text': ' '.join(text)})
            continue
        if LIST_RE.match(line):
            items = []
            while i < n:
                lm = LIST_RE.match(lines[i])
                if lm:
                    indent = len(lm.group(1))
                    kind = 'bul' if lm.group(2) == '-' else 'num'
                    items.append({'kind': kind, 'level': 1 if indent >= 2 else 0,
                                  'text': lm.group(3).strip()})
                    i += 1
                elif (lines[i].strip() and lines[i].startswith('  ')
                      and not is_special(lines[i]) and items):
                    items[-1]['text'] += ' ' + lines[i].strip()
                    i += 1
                else:
                    break
            blocks.append({'t': 'list', 'items': items})
            continue
        text = [line.strip()]
        i += 1
        while i < n and lines[i].strip() and not is_special(lines[i]):
            text.append(lines[i].strip())
            i += 1
        blocks.append({'t': 'p', 'text': ' '.join(text)})
    return blocks


def parse_all():
    sections = []
    for path in sorted(CONTENT.glob('*.md')):
        lines = path.read_text(encoding='utf-8').split('\n')
        cur_sec = None
        cur_q = None
        intro_lines = []
        q_lines = []

        def close_q():
            nonlocal cur_q, q_lines
            if cur_q is not None:
                cur_q['blocks'] = parse_blocks(q_lines)
                cur_sec['questions'].append(cur_q)
            cur_q = None
            q_lines = []

        def close_sec():
            nonlocal cur_sec, intro_lines
            if cur_sec is not None:
                close_q()
                if not cur_sec['questions'] and not cur_sec['intro']:
                    pass
                sections.append(cur_sec)
            cur_sec = None

        in_fence = False
        for line in lines:
            if line.strip().startswith('```'):
                in_fence = not in_fence
            elif in_fence:
                # inside a code fence nothing is a heading or a short-answer line
                (intro_lines if cur_q is None else q_lines).append(line)
                continue
            if line.startswith('# '):
                if cur_sec is not None:
                    if cur_q is None:
                        cur_sec['intro'] = parse_blocks(intro_lines)
                    close_sec()
                title = line[2:].strip()
                cur_sec = {'title': title, 'num': title.split()[0], 'intro': [], 'questions': []}
                intro_lines = []
                continue
            if line.startswith('## '):
                if cur_q is None:
                    cur_sec['intro'] = parse_blocks(intro_lines)
                close_q()
                m = re.match(r'##\s+(\d+)\.\s+(.*)$', line)
                if not m:
                    raise SystemExit(f'bad question heading in {path.name}: {line}')
                cur_q = {'n': int(m.group(1)), 'text': m.group(2).strip(), 'short': [], 'blocks': []}
                continue
            if cur_q is None:
                intro_lines.append(line)
            elif line.startswith('>'):
                cur_q['short'].append(line[1:].strip())
            else:
                q_lines.append(line)
        if cur_sec is not None:
            if cur_q is None:
                cur_sec['intro'] = parse_blocks(intro_lines)
            close_sec()
    return sections


# ------------------------------------------------------------ rendering
class Numbering:
    def __init__(self):
        self.next_num = 10
        self.nums = []

    def new_decimal(self):
        nid = self.next_num
        self.next_num += 1
        self.nums.append(nid)
        return nid


NUM = Numbering()
BULLET_ID = 1


def render_list(block):
    out = []
    dec_id = None
    for it in block['items']:
        txt = inline(it['text'])
        if it['kind'] == 'num':
            if dec_id is None:
                dec_id = NUM.new_decimal()
            out.append(para(txt, numId=dec_id, ilvl=it['level'], spacing={'after': 40}))
        else:
            lvl = it['level']
            out.append(para(txt, numId=BULLET_ID, ilvl=lvl, spacing={'after': 40}))
    out[-1] = out[-1].replace('<w:spacing w:after="40"/>', '<w:spacing w:after="100"/>', 1)
    return ''.join(out)


def render_code(block):
    lines = block['lines'] or ['']
    inner = ''.join(para(run(line if line else ' ', font=CODE, sz=16), style='CodeBlock') for line in lines)
    # code may be long, so the box is allowed to break across pages
    return box_table(inner, 'F2F2F2', None, pad=(70, 130, 70, 100), cant_split=False) + spacer(140)


def render_callout(block):
    label, fill, border, lab_color = CALLOUT[block['kind']]
    if not block['text'].strip():
        # label only (the example is the code block that follows): no empty box
        return para(run(label.strip().rstrip('.'), b=True, color=lab_color), keepNext=True,
                    spacing={'before': 60, 'after': 50})
    content = run(label, b=True, color=lab_color) + inline(block['text'])
    return box_table(para(content, style='CalloutText'), fill, border, 24, pad=(80, 150, 80, 120)) + spacer(140)


def col_widths(rows):
    ncol = len(rows[0])
    weights = []
    for c in range(ncol):
        lens = [len(plain(r_[c])) for r_ in rows]
        avg = sum(lens) / len(lens)
        mx = max(lens)
        weights.append(max(9.0, min(48.0, avg * 0.7 + mx * 0.3)))
    total = sum(weights)
    min_w = 900
    widths = [max(min_w, int(CONTENT_W * w / total)) for w in weights]
    # fix rounding so the sum equals CONTENT_W
    diff = CONTENT_W - sum(widths)
    widths[widths.index(max(widths))] += diff
    return widths


def render_table(block):
    rows = block['rows']
    widths = col_widths(rows)
    grid = ''.join(f'<w:gridCol w:w="{w}"/>' for w in widths)
    border = 'w:val="single" w:sz="4" w:space="0" w:color="BFBFBF"'
    tbl = ('<w:tbl><w:tblPr><w:tblW w:w="%d" w:type="dxa"/>'
           '<w:tblBorders><w:top %s/><w:left %s/><w:bottom %s/><w:right %s/>'
           '<w:insideH %s/><w:insideV %s/></w:tblBorders>'
           '<w:tblLayout w:type="fixed"/>'
           '<w:tblCellMar><w:top w:w="40" w:type="dxa"/><w:left w:w="90" w:type="dxa"/>'
           '<w:bottom w:w="40" w:type="dxa"/><w:right w:w="90" w:type="dxa"/></w:tblCellMar>'
           '<w:tblLook w:val="04A0" w:firstRow="1" w:lastRow="0" w:firstColumn="0" w:lastColumn="0" '
           'w:noHBand="0" w:noVBand="1"/></w:tblPr><w:tblGrid>%s</w:tblGrid>'
           % (CONTENT_W, border, border, border, border, border, border, grid))
    for ri, row in enumerate(rows):
        header = ri == 0
        tr = '<w:tr><w:trPr><w:cantSplit/>' + ('<w:tblHeader/>' if header else '') + '</w:trPr>'
        for ci, cell in enumerate(row):
            shd = '<w:shd w:val="clear" w:color="auto" w:fill="DCE6F1"/>' if header else ''
            fmt = {'b': True} if header else {}
            fmt['sz'] = 19
            para_x = para(inline(cell, **fmt), style='TableText')
            tr += (f'<w:tc><w:tcPr><w:tcW w:w="{widths[ci]}" w:type="dxa"/>{shd}</w:tcPr>'
                   f'{para_x}</w:tc>')
        tbl += tr + '</w:tr>'
    tbl += '</w:tbl>'
    # a thin spacer paragraph after each table (also keeps adjacent tables apart)
    return tbl + spacer(140)


def render_blocks(blocks):
    out = []
    for b in blocks:
        t = b['t']
        if t == 'p':
            if re.fullmatch(r'\*\*[^*]+\*\*', b['text']):
                # a bold-only line is a sub-heading inside the answer
                out.append(para(inline(b['text'][2:-2], b=True, color=NAVY), style='SubLabel'))
            else:
                out.append(para(inline(b['text'])))
        elif t == 'list':
            out.append(render_list(b))
        elif t == 'code':
            out.append(render_code(b))
        elif t == 'table':
            out.append(render_table(b))
        elif t == 'callout':
            out.append(render_callout(b))
    return ''.join(out)


def render_question(sec_idx, sec, q):
    anchor = f'q_{sec_idx}_{q["n"]}'
    label = f'{sec["num"]} \u00b7 Q{q["n"]}'
    head_runs = (run(label, b=True, color=GRAY, sz=18) + run('   ') +
                 inline(q['text'], b=True, color=BLUE, sz=24))
    out = [para(bookmark(anchor, head_runs), style='Heading2')]
    if not q['short']:
        warnings.append(f'no short answer: {sec["num"]} Q{q["n"]}')
    out.append(short_box([inline(s, font=SHORT, sz=21, color='2B2200') for s in q['short']]))
    if q['blocks']:
        out.append(para(run('Detailed answer', b=True, sz=17, caps=True, color=GRAY, spacing=20),
                        style='DetailLabel'))
        out.append(render_blocks(q['blocks']))
    return ''.join(out)


def render_section(idx, sec):
    out = []
    out.append(para(bookmark(f'sec_{idx}', run(sec['title'])), style='Heading1', pageBreakBefore=True))
    out.append(render_blocks(sec['intro']))
    if sec['questions']:
        out.append(para(run('Questions in this section', b=True, sz=18, color=GRAY, caps=True, spacing=20),
                        spacing={'before': 120, 'after': 60}))
        for q in sec['questions']:
            anchor = f'q_{idx}_{q["n"]}'
            inner = run(f'Q{q["n"]}', b=True, color=BLUE, u=True, sz=18) + \
                '<w:r><w:tab/></w:r>' + run(plain(q['text']), color=BLUE, u=True, sz=18)
            out.append(para(link(anchor, inner), style='IndexLink'))
    for q in sec['questions']:
        out.append(render_question(idx, sec, q))
    return ''.join(out)


def front_matter(sections):
    total_q = sum(len(s['questions']) for s in sections)
    today = datetime.date(2026, 12, 21).strftime('%-d %B %Y')
    out = []
    out.append(para(run('Interview answers', b=True), style='Title', spacing={'before': 600, 'after': 80}))
    out.append(para(run('Senior and staff backend roles in the Netherlands'), style='Subtitle'))
    out.append(para(run(f'Companion to interview-prep-plan-netherlands.md \u00b7 prepared {today} \u00b7 '
                        f'{total_q} questions answered', color=GRAY, sz=19),
                    spacing={'after': 240}))
    out.append(para(run('How to use this document'), style='FrontHeading'))
    out.append(para(inline('Every question from the plan is repeated in full, followed by two answers. '
                           'Read the **short answers** when you are revising, and the **detailed answers** '
                           'when you want the reasoning, trade-offs and examples.')))
    out.append(short_box([inline('This box, in a serif font, is the version to say first. It is the part '
                                 'to revise from, and it stands alone.', font=SHORT, sz=21, color='2B2200')]))
    out.append(para(run('Detailed answer', b=True, sz=17, caps=True, color=GRAY, spacing=20),
                    style='DetailLabel'))
    out.append(para(inline('Normal text in the body font: the explanation, with lists, tables and `code` '
                           'where they help.')))
    for kind, text in (('EXAMPLE', 'A worked example or a code sample.'),
                       ('WATCH', 'A common mistake, or something to check before you say it in an interview.'),
                       ('SAY', 'A line you could say aloud. Square brackets, like [N tenants], are facts '
                               'only you know.')):
        out.append(render_callout({'kind': kind, 'text': text}))
    out.append(para(run('Notes on accuracy'), style='FrontHeading'))
    for t in ACCURACY_NOTES:
        out.append(para(inline(t), numId=BULLET_ID, ilvl=0, spacing={'after': 60}))
    out.append(para(run('Contents'), style='FrontHeading'))
    for idx, sec in enumerate(sections):
        nq = len(sec['questions'])
        inner = run(sec['title'], color=BLUE, u=True) + run(f'   {nq} question' + ('s' if nq != 1 else ''),
                                                           color=GRAY, sz=18)
        out.append(para(link(f'sec_{idx}', inner), spacing={'after': 40}, ind={'left': 200}))
    return ''.join(out)


# ------------------------------------------------------------ package parts
def styles_xml():
    def pstyle(sid, name, ppr_x='', rpr_x='', based='Normal', nxt=None, q=True):
        return (f'<w:style w:type="paragraph" w:styleId="{sid}"><w:name w:val="{name}"/>'
                + (f'<w:basedOn w:val="{based}"/>' if based else '')
                + (f'<w:next w:val="{nxt}"/>' if nxt else '')
                + ('<w:qFormat/>' if q else '')
                + (f'<w:pPr>{ppr_x}</w:pPr>' if ppr_x else '')
                + (f'<w:rPr>{rpr_x}</w:rPr>' if rpr_x else '')
                + '</w:style>')

    def left_border(color, sz=24):
        return f'<w:left w:val="single" w:sz="{sz}" w:space="6" w:color="{color}"/>'

    s = (f'<?xml version="1.0" encoding="UTF-8" standalone="yes"?>'
         f'<w:styles xmlns:w="{W_NS}">'
         '<w:docDefaults><w:rPrDefault><w:rPr>'
         f'<w:rFonts w:ascii="{BODY}" w:hAnsi="{BODY}" w:eastAsia="{BODY}" w:cs="{BODY}"/>'
         '<w:sz w:val="21"/><w:szCs w:val="21"/><w:lang w:val="en-GB" w:eastAsia="en-US" w:bidi="ar-SA"/>'
         '</w:rPr></w:rPrDefault><w:pPrDefault><w:pPr>'
         '<w:spacing w:after="100" w:line="264" w:lineRule="auto"/></w:pPr></w:pPrDefault></w:docDefaults>'
         '<w:style w:type="paragraph" w:default="1" w:styleId="Normal"><w:name w:val="Normal"/><w:qFormat/></w:style>'
         '<w:style w:type="character" w:default="1" w:styleId="DefaultParagraphFont">'
         '<w:name w:val="Default Paragraph Font"/><w:uiPriority w:val="1"/><w:semiHidden/><w:unhideWhenUsed/></w:style>'
         '<w:style w:type="table" w:default="1" w:styleId="TableNormal"><w:name w:val="Normal Table"/>'
         '<w:uiPriority w:val="99"/><w:semiHidden/><w:unhideWhenUsed/><w:tblPr><w:tblInd w:w="0" w:type="dxa"/>'
         '<w:tblCellMar><w:top w:w="0" w:type="dxa"/><w:left w:w="108" w:type="dxa"/>'
         '<w:bottom w:w="0" w:type="dxa"/><w:right w:w="108" w:type="dxa"/></w:tblCellMar></w:tblPr></w:style>'
         '<w:style w:type="numbering" w:default="1" w:styleId="NoList"><w:name w:val="No List"/>'
         '<w:uiPriority w:val="99"/><w:semiHidden/><w:unhideWhenUsed/></w:style>')
    s += pstyle('Title', 'Title', '<w:spacing w:before="0" w:after="80"/>',
                f'<w:b/><w:bCs/><w:color w:val="{NAVY}"/><w:sz w:val="64"/><w:szCs w:val="64"/>', nxt='Normal')
    s += pstyle('Subtitle', 'Subtitle', '<w:spacing w:before="0" w:after="80"/>',
                '<w:color w:val="595959"/><w:sz w:val="30"/><w:szCs w:val="30"/>', nxt='Normal')
    s += pstyle('FrontHeading', 'Front Heading',
                '<w:keepNext/><w:spacing w:before="280" w:after="100"/>',
                f'<w:b/><w:bCs/><w:color w:val="{NAVY}"/><w:sz w:val="28"/><w:szCs w:val="28"/>', nxt='Normal')
    s += pstyle('Heading1', 'heading 1',
                f'<w:keepNext/><w:pageBreakBefore/><w:pBdr><w:bottom w:val="single" w:sz="8" w:space="4" '
                f'w:color="{NAVY}"/></w:pBdr><w:spacing w:before="0" w:after="160"/><w:outlineLvl w:val="0"/>',
                f'<w:b/><w:bCs/><w:color w:val="{NAVY}"/><w:sz w:val="40"/><w:szCs w:val="40"/>', nxt='Normal')
    s += pstyle('Heading2', 'heading 2',
                '<w:keepNext/><w:pBdr><w:top w:val="single" w:sz="4" w:space="8" w:color="BFBFBF"/></w:pBdr>'
                '<w:spacing w:before="360" w:after="100"/><w:outlineLvl w:val="1"/>',
                f'<w:b/><w:bCs/><w:color w:val="{BLUE}"/><w:sz w:val="24"/><w:szCs w:val="24"/>', nxt='Normal')
    s += pstyle('ShortLabel', 'Short Answer Label', '<w:spacing w:before="0" w:after="50"/>',
                f'<w:rFonts w:ascii="{SHORT}" w:hAnsi="{SHORT}" w:cs="{SHORT}"/><w:b/><w:color w:val="7A5200"/>'
                '<w:sz w:val="17"/><w:szCs w:val="17"/>')
    s += pstyle('ShortAnswer', 'Short Answer',
                '<w:spacing w:before="0" w:after="70" w:line="276" w:lineRule="auto"/>',
                f'<w:rFonts w:ascii="{SHORT}" w:hAnsi="{SHORT}" w:cs="{SHORT}"/><w:color w:val="2B2200"/>'
                '<w:sz w:val="21"/><w:szCs w:val="21"/>')
    s += pstyle('DetailLabel', 'Detail Label', '<w:keepNext/><w:spacing w:before="40" w:after="60"/>',
                f'<w:b/><w:caps/><w:color w:val="{GRAY}"/><w:sz w:val="17"/><w:szCs w:val="17"/>')
    s += pstyle('SubLabel', 'Sub Label', '<w:keepNext/><w:spacing w:before="140" w:after="50"/>',
                f'<w:b/><w:bCs/><w:color w:val="{NAVY}"/>')
    s += pstyle('CalloutText', 'Callout Text', '<w:spacing w:before="0" w:after="0" w:line="264" w:lineRule="auto"/>')
    s += pstyle('CodeBlock', 'Code Block',
                '<w:spacing w:before="0" w:after="0" w:line="240" w:lineRule="auto"/>',
                f'<w:rFonts w:ascii="{CODE}" w:hAnsi="{CODE}" w:cs="{CODE}"/><w:sz w:val="16"/><w:szCs w:val="16"/>')
    s += pstyle('TableText', 'Table Text', '<w:spacing w:before="0" w:after="0" w:line="252" w:lineRule="auto"/>',
                '<w:sz w:val="19"/><w:szCs w:val="19"/>')
    s += pstyle('IndexLink', 'Index Link',
                '<w:tabs><w:tab w:val="left" w:pos="560"/></w:tabs><w:spacing w:before="0" w:after="20" w:line="240" w:lineRule="auto"/>'
                '<w:ind w:left="560" w:hanging="560"/>',
                '<w:sz w:val="18"/><w:szCs w:val="18"/>')
    s += '</w:styles>'
    return s


def numbering_xml():
    def lvl(i, fmt, text, left, hanging, font=None):
        rp = f'<w:rPr><w:rFonts w:ascii="{font}" w:hAnsi="{font}" w:cs="{font}" w:hint="default"/></w:rPr>' if font else ''
        return (f'<w:lvl w:ilvl="{i}"><w:start w:val="1"/><w:numFmt w:val="{fmt}"/><w:lvlText w:val="{text}"/>'
                f'<w:lvlJc w:val="left"/><w:pPr><w:ind w:left="{left}" w:hanging="{hanging}"/></w:pPr>{rp}</w:lvl>')
    x = f'<?xml version="1.0" encoding="UTF-8" standalone="yes"?><w:numbering xmlns:w="{W_NS}">'
    x += ('<w:abstractNum w:abstractNumId="0"><w:multiLevelType w:val="hybridMultilevel"/>'
          + lvl(0, 'bullet', '\u2022', 360, 240, 'Calibri')
          + lvl(1, 'bullet', '\u2013', 720, 240, 'Calibri')
          + '</w:abstractNum>')
    x += ('<w:abstractNum w:abstractNumId="1"><w:multiLevelType w:val="hybridMultilevel"/>'
          + lvl(0, 'decimal', '%1.', 400, 320)
          + lvl(1, 'lowerLetter', '%2)', 800, 320)
          + '</w:abstractNum>')
    x += '<w:num w:numId="1"><w:abstractNumId w:val="0"/></w:num>'
    for nid in NUM.nums:
        x += (f'<w:num w:numId="{nid}"><w:abstractNumId w:val="1"/>'
              '<w:lvlOverride w:ilvl="0"><w:startOverride w:val="1"/></w:lvlOverride></w:num>')
    x += '</w:numbering>'
    return x


def header_xml():
    return (f'<?xml version="1.0" encoding="UTF-8" standalone="yes"?><w:hdr xmlns:w="{W_NS}" xmlns:r="{R_NS}">'
            + para(run('Interview answers \u00b7 senior and staff backend roles, Netherlands', color=GRAY, sz=16),
                   jc='right', spacing={'after': 0}) + '</w:hdr>')


def footer_xml():
    def fld(instr):
        return (f'<w:r><w:rPr><w:color w:val="{GRAY}"/><w:sz w:val="16"/></w:rPr><w:fldChar w:fldCharType="begin"/></w:r>'
                f'<w:r><w:rPr><w:color w:val="{GRAY}"/><w:sz w:val="16"/></w:rPr><w:instrText xml:space="preserve"> {instr} </w:instrText></w:r>'
                f'<w:r><w:rPr><w:color w:val="{GRAY}"/><w:sz w:val="16"/></w:rPr><w:fldChar w:fldCharType="separate"/></w:r>'
                f'<w:r><w:rPr><w:color w:val="{GRAY}"/><w:sz w:val="16"/></w:rPr><w:t>1</w:t></w:r>'
                f'<w:r><w:rPr><w:color w:val="{GRAY}"/><w:sz w:val="16"/></w:rPr><w:fldChar w:fldCharType="end"/></w:r>')
    body = run('Page ', color=GRAY, sz=16) + fld('PAGE') + run(' of ', color=GRAY, sz=16) + fld('NUMPAGES')
    return (f'<?xml version="1.0" encoding="UTF-8" standalone="yes"?><w:ftr xmlns:w="{W_NS}" xmlns:r="{R_NS}">'
            + para(body, jc='center', spacing={'after': 0}) + '</w:ftr>')


def settings_xml():
    return (f'<?xml version="1.0" encoding="UTF-8" standalone="yes"?><w:settings xmlns:w="{W_NS}">'
            '<w:defaultTabStop w:val="720"/><w:characterSpacingControl w:val="doNotCompress"/>'
            '<w:compat><w:compatSetting w:name="compatibilityMode" '
            'w:uri="http://schemas.microsoft.com/office/word" w:val="15"/></w:compat></w:settings>')


def build():
    import os
    sections = parse_all()
    preview = os.environ.get('IA_PREVIEW')  # e.g. "5:0:3" = section index 5, questions 0..3
    if preview:
        si, q0, q1 = (int(v) for v in preview.split(':'))
        sections = [sections[si]]
        sections[0]['questions'] = sections[0]['questions'][q0:q1]
        body = ''
    else:
        body = front_matter(sections)
    for idx, sec in enumerate(sections):
        body += render_section(idx, sec)
    sect = ('<w:sectPr><w:headerReference w:type="default" r:id="rId4"/><w:footerReference w:type="default" r:id="rId5"/>'
            '<w:pgSz w:w="11906" w:h="16838"/>'
            '<w:pgMar w:top="1134" w:right="1080" w:bottom="1134" w:left="1080" w:header="567" w:footer="567" w:gutter="0"/>'
            '</w:sectPr>')
    document = (f'<?xml version="1.0" encoding="UTF-8" standalone="yes"?>'
                f'<w:document xmlns:w="{W_NS}" xmlns:r="{R_NS}"><w:body>{body}{sect}</w:body></w:document>')
    content_types = ('<?xml version="1.0" encoding="UTF-8" standalone="yes"?>'
                     '<Types xmlns="http://schemas.openxmlformats.org/package/2006/content-types">'
                     '<Default Extension="rels" ContentType="application/vnd.openxmlformats-package.relationships+xml"/>'
                     '<Default Extension="xml" ContentType="application/xml"/>'
                     '<Override PartName="/word/document.xml" ContentType="application/vnd.openxmlformats-officedocument.wordprocessingml.document.main+xml"/>'
                     '<Override PartName="/word/styles.xml" ContentType="application/vnd.openxmlformats-officedocument.wordprocessingml.styles+xml"/>'
                     '<Override PartName="/word/numbering.xml" ContentType="application/vnd.openxmlformats-officedocument.wordprocessingml.numbering+xml"/>'
                     '<Override PartName="/word/settings.xml" ContentType="application/vnd.openxmlformats-officedocument.wordprocessingml.settings+xml"/>'
                     '<Override PartName="/word/header1.xml" ContentType="application/vnd.openxmlformats-officedocument.wordprocessingml.header+xml"/>'
                     '<Override PartName="/word/footer1.xml" ContentType="application/vnd.openxmlformats-officedocument.wordprocessingml.footer+xml"/>'
                     '<Override PartName="/docProps/core.xml" ContentType="application/vnd.openxmlformats-package.core-properties+xml"/>'
                     '</Types>')
    rels = ('<?xml version="1.0" encoding="UTF-8" standalone="yes"?>'
            '<Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships">'
            '<Relationship Id="rId1" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/officeDocument" Target="word/document.xml"/>'
            '<Relationship Id="rId2" Type="http://schemas.openxmlformats.org/package/2006/relationships/metadata/core-properties" Target="docProps/core.xml"/>'
            '</Relationships>')
    doc_rels = ('<?xml version="1.0" encoding="UTF-8" standalone="yes"?>'
                '<Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships">'
                '<Relationship Id="rId1" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/styles" Target="styles.xml"/>'
                '<Relationship Id="rId2" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/numbering" Target="numbering.xml"/>'
                '<Relationship Id="rId3" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/settings" Target="settings.xml"/>'
                '<Relationship Id="rId4" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/header" Target="header1.xml"/>'
                '<Relationship Id="rId5" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/footer" Target="footer1.xml"/>'
                '</Relationships>')
    core = ('<?xml version="1.0" encoding="UTF-8" standalone="yes"?>'
            '<cp:coreProperties xmlns:cp="http://schemas.openxmlformats.org/package/2006/metadata/core-properties" '
            'xmlns:dc="http://purl.org/dc/elements/1.1/" xmlns:dcterms="http://purl.org/dc/terms/" '
            'xmlns:xsi="http://www.w3.org/2001/XMLSchema-instance">'
            '<dc:title>Interview answers: senior and staff backend roles, Netherlands</dc:title>'
            '<dc:creator>Claude Code</dc:creator>'
            '<dcterms:created xsi:type="dcterms:W3CDTF">2026-12-21T00:00:00Z</dcterms:created>'
            '</cp:coreProperties>')
    OUT.parent.mkdir(parents=True, exist_ok=True)
    if OUT.exists():
        OUT.unlink()
    with zipfile.ZipFile(OUT, 'w', zipfile.ZIP_DEFLATED) as z:
        z.writestr('[Content_Types].xml', content_types)
        z.writestr('_rels/.rels', rels)
        z.writestr('word/document.xml', document)
        z.writestr('word/_rels/document.xml.rels', doc_rels)
        z.writestr('word/styles.xml', styles_xml())
        z.writestr('word/numbering.xml', numbering_xml())
        z.writestr('word/settings.xml', settings_xml())
        z.writestr('word/header1.xml', header_xml())
        z.writestr('word/footer1.xml', footer_xml())
        z.writestr('docProps/core.xml', core)
    total_q = 0
    for sec in sections:
        total_q += len(sec['questions'])
        print(f'{sec["title"]:<48} {len(sec["questions"]):>3} questions')
    print(f'TOTAL {total_q} questions -> {OUT}')
    for w in warnings:
        print('WARN', w)


if __name__ == '__main__':
    build()
