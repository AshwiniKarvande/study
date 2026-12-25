#!/usr/bin/env python3
"""Build everything into the programme folder (stdlib only).

Usage:  python3 _src/build/build_all.py [--run] [--links] [--validate] [--pdf] [--no-check]
    --pdf        also render the revision pack to PDF with headless Chrome (run with /tmp/rp/venv/bin/python3 for PDF metadata)
    --run        compile and run every code block marked `run` first (writes data/run-report.json)
    --links      check every external link first
    --validate   validate the .docx files with the docx skill's validate.py (needs markdown-it-py's venv python)
Outputs go next to _src: V01-java.docx/.md ..., 00-start-here, 01-master-plan, 03-keyword-index, 04-old-answers-map, 02-tracker.md
"""
import json
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import check as C           # noqa: E402
import docs_gen as G        # noqa: E402
import docx_build as D      # noqa: E402
import html_build as H      # noqa: E402
import layout as L          # noqa: E402
import md_build as MD       # noqa: E402
import model as M           # noqa: E402
import revision_gen as R    # noqa: E402

OUT = M.ROOT
SRC = M.SRC
VALIDATE = ('/Users/pk015704/.claude/skills/synced/aba237c4-173b-4576-af1c-e4925f374dde_85a01756-5877-492f-8dd1-9e60818c2ce5/'
            'docx/scripts/office/validate.py')
VENV_PY = '/tmp/ia/venv/bin/python3'


def content_files(vols):
    files = []
    for v in vols:
        for t in v.all_topics():
            files.append(str(t.path))
    return files


def main(argv):
    do_run, do_links, do_validate = '--run' in argv, '--links' in argv, '--validate' in argv
    cat, vols = M.load_all()
    files = content_files(vols)

    errors = 0
    if '--no-check' not in argv:
        for v in vols:
            if not (v.topics or v.quiz):
                continue
            issues = C.check_volume(v)
            for t in v.all_topics():
                ti, _ = C.check_topic(t, t.spec, v.spec.get('technical', True))
                issues += [i for i in ti if i not in v.issues]
            e, w = C.print_issues(issues, only_errors=True)
            print(f'{v.id} {v.title}: {len(v.all_topics())} topics, {e} errors, {w} warnings')
            errors += e
        if errors:
            print(f'{errors} errors: fix them (python3 _src/build/check.py --volume V01) before building.')
            return 1

    if do_run and files:
        rc = subprocess.run([sys.executable, str(SRC / 'tools' / 'run_code.py')] + files).returncode
        if rc:
            print('code blocks failed: fix them before building')
            return 1
    if do_links and files:
        rc = subprocess.run([sys.executable, str(SRC / 'tools' / 'check_links.py')] + files).returncode
        if rc:
            print('bad links found: fix them before building')
            return 1

    rp = SRC / 'data' / 'run-report.json'
    report = json.loads(rp.read_text()) if rp.exists() else {}

    built = []
    for v in vols:
        if not (v.topics or v.quiz):
            continue
        D.render_volume(v, cat, OUT / f'{v.file}.docx', report)
        MD.render_volume(v, cat, OUT / f'{v.file}.md', report)
        built += [f'{v.file}.docx', f'{v.file}.md']

    idx = G.Index(vols)
    docs = [
        ('01-master-plan', G.master_plan_md(idx, cat), 'Master plan'),
        ('00-start-here', G.start_here_md(idx, cat, None), 'Start here'),
    ]
    kw_text, n_kw = G.keyword_index_md(idx)
    docs.append(('03-keyword-index', kw_text, 'Keyword index'))
    rows, found, total = G.old_answers_map(idx)
    docs.append(('04-old-answers-map', G.old_answers_md(rows, found, total), 'Old answers map'))
    parsed_docs = [(name, L.parse_doc(text), header) for name, text, header in docs]
    parsed_docs.append((R.PACK_NAME, R.pack_parsed(idx, cat), 'Revision pack'))
    for name, parsed, header in parsed_docs:
        if parsed['issues']:
            print(f'{name}: parse issues {parsed["issues"]}')
        MD.render_doc(parsed, OUT / f'{name}.md')
        D.render_doc(parsed, f'{L.PROGRAMME} · {header}', OUT / f'{name}.docx')
        built += [f'{name}.docx', f'{name}.md']
    if '--pdf' in argv:
        pack = [p_ for n_, p_, _ in parsed_docs if n_ == R.PACK_NAME][0]
        pages = H.make_pdf(pack, OUT / f'{R.PACK_NAME}.pdf')
        built.append(f'{R.PACK_NAME}.pdf')
        print(f'revision pack PDF: {pages} pages')
    anki, n_cards = R.anki_tsv(idx)
    (OUT / R.ANKI_NAME).write_text(anki, encoding='utf-8')
    built.append(R.ANKI_NAME)
    print(f'revision pack: {n_cards} flashcards')
    (OUT / '02-tracker.md').write_text(G.tracker_md(cat, vols), encoding='utf-8')
    built.append('02-tracker.md')
    print(f'built {len(built)} files; keyword index has {n_kw} keywords; {found} of {total} old answers mapped')

    if do_validate:
        bad = 0
        for f in built:
            if f.endswith('.docx'):
                p = subprocess.run([VENV_PY, VALIDATE, str(OUT / f)], capture_output=True, text=True)
                ok = 'All validations PASSED' in p.stdout
                print(('PASS ' if ok else 'FAIL ') + f)
                if not ok:
                    bad += 1
                    print(p.stdout[-800:], p.stderr[-400:])
        if bad:
            return 1
    return 0


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
