#!/usr/bin/env python3
"""Merge JV8 part 2 (katas written as 1..15) into content/V01-java/JV8.md as katas 16..30 (stdlib only)."""
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
P1 = ROOT / 'content' / 'V01-java' / 'JV8.md'
P2 = ROOT / 'work' / 'JV8-part2' / 'JV8.md'


def numbers(text):
    in_fence, out = False, []
    for line in text.split('\n'):
        if line.strip().startswith('```'):
            in_fence = not in_fence
        m = None if in_fence else re.match(r'^### (\d+)\. ', line)
        if m:
            out.append(int(m.group(1)))
    return out


def main():
    t1, t2 = P1.read_text(encoding='utf-8'), P2.read_text(encoding='utf-8')
    n1, n2 = numbers(t1), numbers(t2)
    if n1 != list(range(1, len(n1) + 1)) or n2 != list(range(1, len(n2) + 1)):
        raise SystemExit(f'numbering is not 1..N: part1 {n1}, part2 {n2}')
    if len(n1) != 15 or len(n2) != 15:
        raise SystemExit(f'expected 15 katas in each part (already merged?): part1 {len(n1)}, part2 {len(n2)}')
    m = re.search(r'^## Questions[ \t]*\n(.*?)(?=^## Practice)', t2, re.S | re.M)
    if not m:
        raise SystemExit('part 2 has no Questions section followed by Practice')
    q2 = m.group(1)
    offset = len(n1)
    in_fence, lines = False, []
    for line in q2.split('\n'):
        if line.strip().startswith('```'):
            in_fence = not in_fence
        mm = None if in_fence else re.match(r'^### (\d+)\. (.*)$', line)
        lines.append(f'### {int(mm.group(1)) + offset}. {mm.group(2)}' if mm else line)
    q2 = '\n'.join(lines).strip()
    i = t1.index('\n## Practice')
    merged = t1[:i].rstrip() + '\n\n' + q2 + '\n' + t1[i:]
    P1.write_text(merged, encoding='utf-8')
    print(f'merged {len(n2)} katas: now {len(numbers(merged))} questions in JV8')


if __name__ == '__main__':
    main()
