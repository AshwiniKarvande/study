#!/usr/bin/env python3
"""Word (.docx) renderer for volumes and free-form documents (raw OOXML, stdlib only)."""
import datetime
import re
import zipfile
from pathlib import Path
from xml.sax.saxutils import escape

import inline as I
import layout as L
import model as M

W_NS = 'http://schemas.openxmlformats.org/wordprocessingml/2006/main'
R_NS = 'http://schemas.openxmlformats.org/officeDocument/2006/relationships'

BODY, SHORT, CODE = 'Calibri', 'Georgia', 'Consolas'
NAVY, BLUE, GRAY, LINK = '1F3864', '1F4E79', '7F7F7F', '0563C1'
CONTENT_W = 9746  # A4 width 11906 minus 2 x 1080 margins

RATING_COLOR = {3: 'C0392B', 2: '2E75B6', 1: '7F7F7F'}
RATING_FILL = {3: 'FDECEA', 2: 'E8F1FA', 1: 'F2F2F2'}
CALLOUT = {
    'EXAMPLE': ('Example. ', 'E8F1FA', '2E75B6', '1F4E79'),
    'WATCH': ('Watch out. ', 'FDECEA', 'C0392B', '8E2A1F'),
    'SAY': ('Sample wording. ', 'EAF6EC', '3C8D40', '2A6B2F'),
}
SHORT_FILL, SHORT_BORDER = 'FFF3C4', 'E0A100'
BULLET_ID = 1
_CTRL = re.compile(r'[\x00-\x08\x0b\x0c\x0e-\x1f]')


# ---------------------------------------------------------------- low-level XML
def esc(s):
    return escape(_CTRL.sub('', s))


def rpr(d):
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


def tab_run():
    return '<w:r><w:tab/></w:r>'


def ppr(style=None, keepNext=False, keepLines=False, pageBreakBefore=False, numId=None, ilvl=0,
        spacing=None, ind=None, jc=None, shd=None, pBdr=None, mark_sz=None, tabs=None):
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
    if tabs:
        x += '<w:tabs>' + ''.join(f'<w:tab w:val="left" w:pos="{p}"/>' for p in tabs) + '</w:tabs>'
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
    return para('', spacing={'before': 0, 'after': 0, 'line': height, 'lineRule': 'exact'}, mark_sz=8)


def box_table(inner_xml, fill, left_color=None, left_sz=24, pad=(90, 170, 90, 130), cant_split=True):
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


# ---------------------------------------------------------------- the document
class Doc:
    def __init__(self, title, header_text, subject=''):
        self.title, self.header_text, self.subject = title, header_text, subject
        self.body = []
        self.rels = {}          # target -> rId
        self._rid = 20
        self._bm = 100
        self.bookmarks = {}
        self.nums = []
        self._num = 10
        self.warnings = []

    # ---- relationships, bookmarks, links
    def rel(self, target):
        if target not in self.rels:
            self.rels[target] = f'rId{self._rid}'
            self._rid += 1
        return self.rels[target]

    def bookmark(self, anchor, inner):
        name = I.bookmark_name(anchor)
        if name in self.bookmarks:
            self.warnings.append(f'duplicate bookmark {name}')
        self._bm += 1
        self.bookmarks[name] = self._bm
        return f'<w:bookmarkStart w:id="{self._bm}" w:name="{name}"/>{inner}<w:bookmarkEnd w:id="{self._bm}"/>'

    def hyperlink(self, url, inner):
        if url.startswith('#'):
            return f'<w:hyperlink w:anchor="{I.bookmark_name(url[1:])}" w:history="1">{inner}</w:hyperlink>'
        if url.startswith('doc:'):
            file, _, anchor = url[4:].partition('#')
            rid = self.rel(f'{file}.docx')
            a = f' w:anchor="{I.bookmark_name(anchor)}"' if anchor else ''
            return f'<w:hyperlink r:id="{rid}"{a} w:history="1">{inner}</w:hyperlink>'
        if url.startswith('file:') or url.startswith('up:'):
            target = url[5:] if url.startswith('file:') else '../' + url[3:]
            rid = self.rel(target.split('#')[0])
            return f'<w:hyperlink r:id="{rid}" w:history="1">{inner}</w:hyperlink>'
        rid = self.rel(url)
        return f'<w:hyperlink r:id="{rid}" w:history="1">{inner}</w:hyperlink>'

    # ---- inline text
    def inline(self, text, **base):
        return self._tok(I.tokenize(text), base)

    def _tok(self, toks, base):
        out = []
        for tk in toks:
            k = tk[0]
            if k == 't':
                out.append(run(tk[1], **base))
            elif k == 'c':
                fmt = dict(base)
                fmt.update({'font': CODE, 'sz': max((base.get('sz') or 21) - 2, 14), 'shd': 'ECECEC'})
                out.append(run(tk[1], **fmt))
            elif k == 'b':
                fmt = dict(base)
                fmt['b'] = True
                out.append(self._tok(tk[1], fmt))
            elif k == 'i':
                fmt = dict(base)
                fmt['i'] = True
                out.append(self._tok(tk[1], fmt))
            elif k == 'a':
                fmt = dict(base)
                fmt.update({'color': LINK, 'u': True})
                out.append(self.hyperlink(tk[2], self._tok(I.tokenize(tk[1]), fmt)))
        return ''.join(out)

    def new_decimal(self):
        nid = self._num
        self._num += 1
        self.nums.append(nid)
        return nid

    # ---- blocks
    def short_box(self, lines):
        inner = para(run('Short answer', b=True, font=SHORT, sz=17, caps=True, color='7A5200', spacing=20),
                     style='ShortLabel')
        for idx, s in enumerate(lines):
            last = idx == len(lines) - 1
            inner += para(self.inline(s, font=SHORT, sz=21, color='2B2200'), style='ShortAnswer',
                          spacing={'before': 0, 'after': 0 if last else 70})
        return box_table(inner, SHORT_FILL, SHORT_BORDER, 30) + spacer(160)

    def cheat_box(self, items):
        inner = para(run('Cheat sheet', b=True, sz=17, caps=True, color=NAVY, spacing=20), style='CheatLabel')
        for it in items:
            inner += para(self.inline(it), numId=BULLET_ID, ilvl=0, spacing={'before': 0, 'after': 30})
        return box_table(inner, 'EEF3FA', NAVY, 24, pad=(80, 170, 70, 130), cant_split=False) + spacer(140)

    def list_xml(self, block):
        out = []
        dec_id = None
        style = block.get('style')
        for it in block['items']:
            txt = self.inline(it['text'])
            if it.get('check') is not None:
                mark = '☑ ' if it['check'] == 'x' else '☐ '
                out.append(para(run(mark, sz=22) + txt, style=style, spacing={'after': 40},
                                ind={'left': 360 + 360 * it['level'], 'hanging': 300}))
                continue
            if it['kind'] == 'num':
                if dec_id is None:
                    dec_id = self.new_decimal()
                out.append(para(txt, style=style, numId=dec_id, ilvl=it['level'], spacing={'after': 40}))
            else:
                out.append(para(txt, style=style, numId=BULLET_ID, ilvl=it['level'], spacing={'after': 40}))
        out[-1] = out[-1].replace('<w:spacing w:after="40"/>', '<w:spacing w:after="100"/>', 1)
        return ''.join(out)

    def code_xml(self, block):
        lines = block['lines'] or ['']
        inner = ''.join(para(run(line if line else ' ', font=CODE, sz=16), style='CodeBlock') for line in lines)
        tag = ''
        if block.get('tested'):
            tag = para(run('tested: compiled and run', i=True, color='3C8D40', sz=15), style='Caption')
        return box_table(inner, 'F2F2F2', None, pad=(70, 130, 70, 100), cant_split=False) + tag + spacer(140)

    def callout_xml(self, block):
        label, fill, border, lab_color = CALLOUT[block['kind']]
        if not block['text'].strip():
            return para(run(label.strip().rstrip('.'), b=True, color=lab_color), keepNext=True,
                        spacing={'before': 60, 'after': 50})
        content = run(label, b=True, color=lab_color) + self.inline(block['text'])
        return box_table(para(content, style='CalloutText'), fill, border, 24, pad=(80, 150, 80, 120)) + spacer(140)

    @staticmethod
    def col_widths(rows):
        ncol = len(rows[0])
        weights = []
        for c in range(ncol):
            lens = [len(I.plain(r[c])) for r in rows]
            weights.append(max(9.0, min(48.0, sum(lens) / len(lens) * 0.7 + max(lens) * 0.3)))
        total = sum(weights)
        widths = [max(900, int(CONTENT_W * w / total)) for w in weights]
        widths[widths.index(max(widths))] += CONTENT_W - sum(widths)
        return widths

    def table_xml(self, block):
        rows = block['rows']
        widths = self.col_widths(rows)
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
                tr += (f'<w:tc><w:tcPr><w:tcW w:w="{widths[ci]}" w:type="dxa"/>{shd}</w:tcPr>'
                       f'{para(self.inline(cell, **fmt), style="TableText")}</w:tc>')
            tbl += tr + '</w:tr>'
        return tbl + '</w:tbl>' + spacer(140)

    def blocks(self, blocks, hmap=None):
        hmap = hmap or {3: 'Heading3', 4: 'SubLabel'}
        out = []
        for b in blocks:
            t = b['t']
            if t == 'p':
                txt = b['text']
                if b.get('style'):
                    out.append(para(self.inline(txt), style=b['style']))
                elif re.fullmatch(r'\*\*[^*]+\*\*', txt):
                    out.append(para(self.inline(txt[2:-2], b=True, color=NAVY), style='SubLabel'))
                else:
                    out.append(para(self.inline(txt)))
            elif t == 'h':
                style = hmap.get(b['level'], 'SubLabel')
                out.append(para(self.inline(b['text']), style=style))
            elif t == 'list':
                out.append(self.list_xml(b))
            elif t == 'code':
                out.append(self.code_xml(b))
            elif t == 'table':
                out.append(self.table_xml(b))
            elif t == 'callout':
                out.append(self.callout_xml(b))
            elif t == 'cheat':
                out.append(self.cheat_box(b['items']))
            elif t == 'short':
                out.append(self.short_box(b['lines']))
        return ''.join(out)

    # ---- volume structure
    def topic(self, t, cat):
        r = t.rating
        stars = M.STARS[r]
        leg = cat['rating_legend'][str(r)]
        out = [para(self.bookmark(t.anchor, run(f'{t.id} · {t.title}')), style='Heading1')]
        out.append(para(run(stars, b=True, color=RATING_COLOR[r], sz=26) + run('   ' + leg['label'], b=True,
                                                                                color=RATING_COLOR[r]),
                        spacing={'before': 0, 'after': 80}, keepNext=True))
        out.append(box_table(para(run('How deep to prepare. ', b=True, color=RATING_COLOR[r]) + self.inline(t.depth),
                                  style='CalloutText'), RATING_FILL[r], RATING_COLOR[r], 24, pad=(80, 150, 80, 120))
                   + spacer(140))
        if t.notes:
            out.append(para(self.bookmark(t.anchor + '-notes', run('Notes')), style='Heading2'))
            out.append(self.blocks(t.notes))
        if t.questions:
            out.append(para(self.bookmark(t.anchor + '-questions', run('Questions')), style='Heading2'))
            out.append(self.blocks(t.questions_intro))
            for q in t.questions:
                inner = (run(q.id, b=True, color=BLUE, u=True, sz=18) + tab_run() +
                         run(M.STARS.get(q.rating, ''), color=RATING_COLOR.get(q.rating, GRAY), sz=18) +
                         run('  ') + run(L._short_title(q.text), color=BLUE, u=True, sz=18))
                out.append(para(self.hyperlink('#' + q.anchor, inner), style='IndexLink'))
            for q in t.questions:
                out.append(self.question(q))
        if t.practice:
            out.append(para(self.bookmark(t.anchor + '-practice', run('Practice')), style='Heading2'))
            out.append(self.blocks(t.practice))
        if t.reading:
            out.append(para(self.bookmark(t.anchor + '-reading', run('Further reading')), style='Heading2'))
            for r_ in t.reading:
                runs = self.hyperlink(r_['url'], run(r_['title'], color=LINK, u=True))
                if r_['desc']:
                    runs += run(' - ' + r_['desc'], color='404040')
                out.append(para(runs, numId=BULLET_ID, ilvl=0, spacing={'after': 40}))
        return ''.join(out)

    def question(self, q):
        r = q.rating or 1
        head = (run(q.id, b=True, color=GRAY, sz=18) + run('   ') +
                run(M.STARS.get(q.rating, ''), b=True, color=RATING_COLOR[r], sz=20) + run('   ') +
                self.inline(q.text, b=True, color=BLUE, sz=24))
        out = [para(self.bookmark(q.anchor, head), style='Heading3')]
        if q.problem:
            p_ = q.problem
            bits = [f'Pattern: {p_.get("pattern", "")}', p_.get('level', '').capitalize(),
                    f'Target {p_.get("target", "")}']
            if p_.get('practice') and p_['practice'].lower() != 'none':
                bits.append(f'Practise: {p_["practice"]}')
            if p_.get('4w'):
                bits.append(f'[4W-{p_["4w"]}]')
            out.append(para(run(' · '.join(b for b in bits if b), color='595959', sz=18), style='Meta'))
        out.append(self.short_box(q.short))
        out.append(para(run('Detailed answer', b=True, sz=17, caps=True, color=GRAY, spacing=20), style='DetailLabel'))
        out.append(self.blocks(q.detail))
        tail = []
        if q.see:
            links = run('See also: ', b=True, color='595959', sz=18)
            links += run('  ').join(self.hyperlink('#' + s.lower().replace('.', '-'), run(s, color=LINK, u=True, sz=18))
                                     for s in q.see)
            tail.append(para(links, style='Meta'))
        if q.read:
            links = run('Read more: ', b=True, color='595959', sz=18)
            links += run('  ·  ', color='595959', sz=18).join(
                self.hyperlink(r_['url'], run(r_['title'], color=LINK, u=True, sz=18)) for r_ in q.read)
            tail.append(para(links, style='Meta'))
        out += tail
        return ''.join(out)

    # ---- assemble
    def add(self, xml):
        self.body.append(xml)

    def save(self, path):
        body = ''.join(self.body)
        sect = ('<w:sectPr><w:headerReference w:type="default" r:id="rId4"/><w:footerReference w:type="default" r:id="rId5"/>'
                '<w:pgSz w:w="11906" w:h="16838"/>'
                '<w:pgMar w:top="1134" w:right="1080" w:bottom="1134" w:left="1080" w:header="567" w:footer="567" w:gutter="0"/>'
                '</w:sectPr>')
        document = (f'<?xml version="1.0" encoding="UTF-8" standalone="yes"?>'
                    f'<w:document xmlns:w="{W_NS}" xmlns:r="{R_NS}"><w:body>{body}{sect}</w:body></w:document>')
        ct = ('<?xml version="1.0" encoding="UTF-8" standalone="yes"?>'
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
        base = 'http://schemas.openxmlformats.org/officeDocument/2006/relationships'
        doc_rels = ('<?xml version="1.0" encoding="UTF-8" standalone="yes"?>'
                    '<Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships">'
                    f'<Relationship Id="rId1" Type="{base}/styles" Target="styles.xml"/>'
                    f'<Relationship Id="rId2" Type="{base}/numbering" Target="numbering.xml"/>'
                    f'<Relationship Id="rId3" Type="{base}/settings" Target="settings.xml"/>'
                    f'<Relationship Id="rId4" Type="{base}/header" Target="header1.xml"/>'
                    f'<Relationship Id="rId5" Type="{base}/footer" Target="footer1.xml"/>')
        for target, rid in self.rels.items():
            doc_rels += (f'<Relationship Id="{rid}" Type="{base}/hyperlink" Target="{escape(target, {chr(34): "&quot;"})}" '
                         'TargetMode="External"/>')
        doc_rels += '</Relationships>'
        stamp = datetime.date(2026, 12, 23).isoformat() + 'T00:00:00Z'
        core = ('<?xml version="1.0" encoding="UTF-8" standalone="yes"?>'
                '<cp:coreProperties xmlns:cp="http://schemas.openxmlformats.org/package/2006/metadata/core-properties" '
                'xmlns:dc="http://purl.org/dc/elements/1.1/" xmlns:dcterms="http://purl.org/dc/terms/" '
                'xmlns:xsi="http://www.w3.org/2001/XMLSchema-instance">'
                f'<dc:title>{esc(self.title)}</dc:title><dc:subject>{esc(self.subject)}</dc:subject>'
                '<dc:creator>Claude Code</dc:creator>'
                f'<dcterms:created xsi:type="dcterms:W3CDTF">{stamp}</dcterms:created>'
                '</cp:coreProperties>')
        path = Path(path)
        path.parent.mkdir(parents=True, exist_ok=True)
        if path.exists():
            path.unlink()
        with zipfile.ZipFile(path, 'w', zipfile.ZIP_DEFLATED) as z:
            z.writestr('[Content_Types].xml', ct)
            z.writestr('_rels/.rels', rels)
            z.writestr('word/document.xml', document)
            z.writestr('word/_rels/document.xml.rels', doc_rels)
            z.writestr('word/styles.xml', styles_xml())
            z.writestr('word/numbering.xml', numbering_xml(self.nums))
            z.writestr('word/settings.xml', settings_xml())
            z.writestr('word/header1.xml', self.header_xml())
            z.writestr('word/footer1.xml', footer_xml())
            z.writestr('docProps/core.xml', core)

    def header_xml(self):
        return (f'<?xml version="1.0" encoding="UTF-8" standalone="yes"?><w:hdr xmlns:w="{W_NS}" xmlns:r="{R_NS}">'
                + para(run(self.header_text, color=GRAY, sz=16), jc='right', spacing={'after': 0}) + '</w:hdr>')


# ---------------------------------------------------------------- package parts
def styles_xml():
    def pstyle(sid, name, ppr_x='', rpr_x='', based='Normal', nxt=None, q=True):
        return (f'<w:style w:type="paragraph" w:styleId="{sid}"><w:name w:val="{name}"/>'
                + (f'<w:basedOn w:val="{based}"/>' if based else '')
                + (f'<w:next w:val="{nxt}"/>' if nxt else '')
                + ('<w:qFormat/>' if q else '')
                + (f'<w:pPr>{ppr_x}</w:pPr>' if ppr_x else '')
                + (f'<w:rPr>{rpr_x}</w:rPr>' if rpr_x else '')
                + '</w:style>')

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
                '<w:keepNext/><w:spacing w:before="320" w:after="100"/><w:outlineLvl w:val="0"/>',
                f'<w:b/><w:bCs/><w:color w:val="{NAVY}"/><w:sz w:val="30"/><w:szCs w:val="30"/>', nxt='Normal')
    s += pstyle('Heading1', 'heading 1',
                f'<w:keepNext/><w:pageBreakBefore/><w:pBdr><w:bottom w:val="single" w:sz="8" w:space="4" '
                f'w:color="{NAVY}"/></w:pBdr><w:spacing w:before="0" w:after="140"/><w:outlineLvl w:val="0"/>',
                f'<w:b/><w:bCs/><w:color w:val="{NAVY}"/><w:sz w:val="40"/><w:szCs w:val="40"/>', nxt='Normal')
    s += pstyle('Heading2', 'heading 2', '<w:keepNext/><w:spacing w:before="320" w:after="100"/><w:outlineLvl w:val="1"/>',
                f'<w:b/><w:bCs/><w:color w:val="{NAVY}"/><w:sz w:val="30"/><w:szCs w:val="30"/>', nxt='Normal')
    s += pstyle('Heading3', 'heading 3',
                '<w:keepNext/><w:pBdr><w:top w:val="single" w:sz="4" w:space="8" w:color="BFBFBF"/></w:pBdr>'
                '<w:spacing w:before="320" w:after="100"/><w:outlineLvl w:val="2"/>',
                f'<w:b/><w:bCs/><w:color w:val="{BLUE}"/><w:sz w:val="24"/><w:szCs w:val="24"/>', nxt='Normal')
    s += pstyle('DocH1', 'Doc Heading 1', '<w:keepNext/><w:spacing w:before="360" w:after="120"/><w:outlineLvl w:val="0"/>',
                f'<w:b/><w:bCs/><w:color w:val="{NAVY}"/><w:sz w:val="34"/><w:szCs w:val="34"/>', nxt='Normal')
    s += pstyle('DocH2', 'Doc Heading 2', '<w:keepNext/><w:spacing w:before="280" w:after="80"/><w:outlineLvl w:val="1"/>',
                f'<w:b/><w:bCs/><w:color w:val="{BLUE}"/><w:sz w:val="26"/><w:szCs w:val="26"/>', nxt='Normal')
    s += pstyle('DocH3', 'Doc Heading 3', '<w:keepNext/><w:spacing w:before="200" w:after="60"/><w:outlineLvl w:val="2"/>',
                f'<w:b/><w:bCs/><w:color w:val="{NAVY}"/><w:sz w:val="22"/><w:szCs w:val="22"/>', nxt='Normal')
    s += pstyle('ShortLabel', 'Short Answer Label', '<w:spacing w:before="0" w:after="50"/>',
                f'<w:rFonts w:ascii="{SHORT}" w:hAnsi="{SHORT}" w:cs="{SHORT}"/><w:b/><w:color w:val="7A5200"/>'
                '<w:sz w:val="17"/><w:szCs w:val="17"/>')
    s += pstyle('ShortAnswer', 'Short Answer',
                '<w:spacing w:before="0" w:after="70" w:line="276" w:lineRule="auto"/>',
                f'<w:rFonts w:ascii="{SHORT}" w:hAnsi="{SHORT}" w:cs="{SHORT}"/><w:color w:val="2B2200"/>'
                '<w:sz w:val="21"/><w:szCs w:val="21"/>')
    s += pstyle('CheatLabel', 'Cheat Label', '<w:keepNext/><w:spacing w:before="0" w:after="50"/>',
                f'<w:b/><w:caps/><w:color w:val="{NAVY}"/><w:sz w:val="17"/><w:szCs w:val="17"/>')
    s += pstyle('DetailLabel', 'Detail Label', '<w:keepNext/><w:spacing w:before="40" w:after="60"/>',
                f'<w:b/><w:caps/><w:color w:val="{GRAY}"/><w:sz w:val="17"/><w:szCs w:val="17"/>')
    s += pstyle('SubLabel', 'Sub Label', '<w:keepNext/><w:spacing w:before="140" w:after="50"/>',
                f'<w:b/><w:bCs/><w:color w:val="{NAVY}"/>')
    s += pstyle('Meta', 'Meta', '<w:spacing w:before="0" w:after="60"/>', '<w:color w:val="595959"/><w:sz w:val="18"/><w:szCs w:val="18"/>')
    s += pstyle('Caption', 'Caption Small', '<w:spacing w:before="0" w:after="40"/>', '<w:sz w:val="15"/><w:szCs w:val="15"/>')
    s += pstyle('CalloutText', 'Callout Text', '<w:spacing w:before="0" w:after="0" w:line="264" w:lineRule="auto"/>')
    s += pstyle('CodeBlock', 'Code Block', '<w:spacing w:before="0" w:after="0" w:line="240" w:lineRule="auto"/>',
                f'<w:rFonts w:ascii="{CODE}" w:hAnsi="{CODE}" w:cs="{CODE}"/><w:sz w:val="16"/><w:szCs w:val="16"/>')
    s += pstyle('TableText', 'Table Text', '<w:spacing w:before="0" w:after="0" w:line="252" w:lineRule="auto"/>',
                '<w:sz w:val="19"/><w:szCs w:val="19"/>')
    s += pstyle('PackQ', 'Pack Question', '<w:keepNext/><w:spacing w:before="160" w:after="50"/>',
                f'<w:b/><w:bCs/><w:color w:val="{BLUE}"/>')
    s += pstyle('IndexLink', 'Index Link',
                '<w:tabs><w:tab w:val="left" w:pos="760"/></w:tabs><w:spacing w:before="0" w:after="20" w:line="240" w:lineRule="auto"/>'
                '<w:ind w:left="760" w:hanging="760"/>', '<w:sz w:val="18"/><w:szCs w:val="18"/>')
    s += pstyle('IndexList', 'Index List', '<w:spacing w:before="0" w:after="10" w:line="240" w:lineRule="auto"/>',
                '<w:sz w:val="18"/><w:szCs w:val="18"/>')
    s += pstyle('IndexText', 'Index Text', '<w:spacing w:before="0" w:after="10" w:line="240" w:lineRule="auto"/>',
                '<w:sz w:val="17"/><w:szCs w:val="17"/>')
    s += '</w:styles>'
    return s


def numbering_xml(nums):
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
    for nid in nums:
        x += (f'<w:num w:numId="{nid}"><w:abstractNumId w:val="1"/>'
              '<w:lvlOverride w:ilvl="0"><w:startOverride w:val="1"/></w:lvlOverride></w:num>')
    x += '</w:numbering>'
    return x


def footer_xml():
    def fld(instr):
        rp = f'<w:rPr><w:color w:val="{GRAY}"/><w:sz w:val="16"/></w:rPr>'
        return (f'<w:r>{rp}<w:fldChar w:fldCharType="begin"/></w:r>'
                f'<w:r>{rp}<w:instrText xml:space="preserve"> {instr} </w:instrText></w:r>'
                f'<w:r>{rp}<w:fldChar w:fldCharType="separate"/></w:r>'
                f'<w:r>{rp}<w:t>1</w:t></w:r>'
                f'<w:r>{rp}<w:fldChar w:fldCharType="end"/></w:r>')
    body = run('Page ', color=GRAY, sz=16) + fld('PAGE') + run(' of ', color=GRAY, sz=16) + fld('NUMPAGES')
    return (f'<?xml version="1.0" encoding="UTF-8" standalone="yes"?><w:ftr xmlns:w="{W_NS}" xmlns:r="{R_NS}">'
            + para(body, jc='center', spacing={'after': 0}) + '</w:ftr>')


def settings_xml():
    return (f'<?xml version="1.0" encoding="UTF-8" standalone="yes"?><w:settings xmlns:w="{W_NS}">'
            '<w:defaultTabStop w:val="720"/><w:characterSpacingControl w:val="doNotCompress"/>'
            '<w:compat><w:compatSetting w:name="compatibilityMode" '
            'w:uri="http://schemas.microsoft.com/office/word" w:val="15"/></w:compat></w:settings>')


# ---------------------------------------------------------------- top-level renderers
def render_volume(vol, cat, path, report=None):
    """report: {where: {block number: passed}} written by tools/run_code.py (None = no 'tested' labels)."""
    d = Doc(f'{vol.id} {vol.title}', f'{L.PROGRAMME} · {vol.id} {vol.title}', vol.subtitle)
    d.add(para(run(f'{vol.id} · {vol.title}', b=True), style='Title', spacing={'before': 480, 'after': 80}))
    d.add(para(run(vol.subtitle), style='Subtitle'))
    d.add(para(run(L.stats_line(vol), color=GRAY, sz=19), spacing={'after': 200}))
    for title, blocks in L.front_sections(vol, cat):
        d.add(para(run(title), style='FrontHeading'))
        d.add(d.blocks(blocks, hmap={3: 'SubLabel', 4: 'SubLabel'}))
    for t in vol.all_topics():
        if report is not None:
            mark_tested(t, report)
        d.add(d.topic(t, cat))
    kw_blocks, _ = L.keyword_index(vol)
    d.add(para(d.bookmark('keyword-index', run('Keyword index')), style='Heading1'))
    d.add(para(run('Look a term up here, then follow the link to the question.', color=GRAY, sz=18)))
    d.add(d.blocks(kw_blocks, hmap={4: 'SubLabel'}))
    d.save(path)
    return d


def mark_tested(topic, report):
    """Flag code blocks that passed the runner, so the document can say so.

    Block numbers follow tools/run_code.py: 1, 2, 3... counting every flagged block of one question (or section).
    """
    def flag(where, blocks):
        n = 0
        for b in blocks:
            if b['t'] == 'code' and b['flags']:
                n += 1
                b['tested'] = 'run' in b['flags'] and report.get(where, {}).get(str(n)) is True

    flag(topic.id + ' notes', topic.notes)
    flag(topic.id + ' practice', topic.practice)
    for q in topic.questions:
        flag(q.id, q.detail)


def render_doc(parsed, header_text, path, contents=True):
    d = Doc(parsed['title'], header_text, parsed['subtitle'])
    d.add(para(run(parsed['title'], b=True), style='Title', spacing={'before': 360, 'after': 80}))
    if parsed['subtitle']:
        d.add(para(run(parsed['subtitle']), style='Subtitle'))
    hmap = {3: 'DocH2', 4: 'DocH3'}
    secs = [s for s in parsed['sections'] if s['title']]
    for s in parsed['sections']:
        if s['title'] is None:
            d.add(d.blocks(s['blocks'], hmap))
    if contents and len(secs) > 3:
        d.add(para(run('Contents'), style='DocH1'))
        d.add(d.blocks([{'t': 'list', 'items': [
            {'kind': 'bul', 'level': 0, 'text': f'[{s["title"]}](#{I.slug(s["title"])})', 'check': None} for s in secs]}], hmap))
    for s in secs:
        d.add(para(d.bookmark(I.slug(s['title']), d.inline(s['title'])), style='DocH1'))
        d.add(d.blocks(s['blocks'], hmap))
    d.save(path)
    return d
