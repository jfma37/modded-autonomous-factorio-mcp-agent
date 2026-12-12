#!/usr/bin/env python3
"""Copies v2/README.md into the main README.md, between the v2-readme markers, so that GitHub's repository
home page (which shows only one README) displays both. v2/README.md is the source: edit it, then run
    python v2/tools/sync_readme.py        (from the repo root)
Headings move down one level and relative links are rewritten to be relative to the repo root.
With --check it only reports whether the main README is up to date (exit 1 if not)."""
import posixpath, re, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
START = '<!-- v2-readme:start (generated from v2/README.md by v2/tools/sync_readme.py, do not edit between the markers) -->'
END = '<!-- v2-readme:end -->'
LINK = re.compile(r'\]\(([^)\s]+)\)')


def fix_link(m):
    t = m.group(1)
    if re.match(r'^(https?:|mailto:|#)', t):
        return m.group(0)
    path, _, frag = t.partition('#')
    new = posixpath.normpath(posixpath.join('v2', path))
    if path.endswith('/'): new += '/'
    return '](' + new + ('#' + frag if frag else '') + ')'


def section():
    src = (ROOT / 'v2' / 'README.md').read_text(encoding='utf-8').splitlines()
    title = re.sub(r'^#\s*v2:\s*', '', src[0]).strip()
    out, fence = ['## v2 test world', '', '*' + title[0].upper() + title[1:] + '*'], False
    for line in src[1:]:
        if line.startswith('```'): fence = not fence
        if not fence and line.startswith('<!--'): continue
        if not fence and line.startswith('## '): line = '#' + line
        if not fence: line = LINK.sub(fix_link, line)
        out.append(line)
    return '\n'.join(out).strip('\n')


def main():
    p = ROOT / 'README.md'
    s = p.read_text(encoding='utf-8')
    if START not in s or END not in s: sys.exit('markers not found in README.md')
    a, rest = s.split(START, 1); _, b = rest.split(END, 1)
    new = a + START + '\n' + section() + '\n' + END + b
    if '--check' in sys.argv:
        print('up to date' if new == s else 'README.md is out of date: run v2/tools/sync_readme.py'); sys.exit(0 if new == s else 1)
    p.write_text(new, encoding='utf-8'); print('README.md updated, v2 section', len(section().splitlines()), 'lines')


if __name__ == '__main__':
    main()
