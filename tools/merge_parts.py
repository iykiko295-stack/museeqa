#!/usr/bin/env python3
"""Merge one part's regions of index.html from a working copy into the app.

index.html has marked regions, each owned by one part of the app (see the README):
    /* @part:4-js Hide and Seek by Ear */  ...  /* @end:4-js */          (script and styles)
    <!-- @part:4-html -->                  ...  <!-- @end:4-html -->      (markup)
Each marker is on a line of its own. A part may own several regions; their names start with its number.

    python3 tools/merge_parts.py index.html copy/index.html 4             # copy part 4's regions into index.html
    python3 tools/merge_parts.py index.html copy/index.html 4 -o out.html # ... into out.html instead
    python3 tools/merge_parts.py index.html copy/index.html 4 --ref first.html
                                       # the copy was made from first.html, and other parts were merged since
    python3 tools/merge_parts.py --list index.html                        # list the regions and their sizes

Before merging it checks that the copy differs from index.html (or from --ref, the file the copy was
made from) only inside that part's regions, and stops (showing where) if it does not, unless --force
is given.
"""
import argparse
import difflib
import re
import sys

MARK = re.compile(r'^[ \t]*(?:/\*|<!--)[ \t]*@(part|end):(\d+-[A-Za-z0-9-]+)[^\n]*$', re.M)


def regions(text):
    """name -> (start, end) of the text between the region's two marker lines."""
    out, open_ = {}, None
    for m in MARK.finditer(text):
        kind, name = m.group(1), m.group(2)
        if kind == 'part':
            if open_:
                raise SystemExit(f'region {open_[0]} is not closed before {name} starts')
            if name in out:
                raise SystemExit(f'region {name} appears twice')
            nl = text.find('\n', m.end())
            open_ = (name, len(text) if nl < 0 else nl + 1)
        else:
            if not open_ or open_[0] != name:
                raise SystemExit(f'@end:{name} without its @part:{name}')
            out[name] = (open_[1], m.start())
            open_ = None
    if open_:
        raise SystemExit(f'region {open_[0]} is never closed')
    return out


def owned(regs, part):
    return sorted((n for n in regs if n.split('-', 1)[0] == str(part)), key=lambda n: regs[n][0])


def blank(text, part):
    """the text with the part's regions emptied."""
    regs = regions(text)
    for n in sorted(owned(regs, part), key=lambda n: -regs[n][0]):
        a, b = regs[n]
        text = text[:a] + text[b:]
    return text


def short(line, n=160):
    return line if len(line) <= n else line[:n] + f' ... ({len(line)} characters)'


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument('base')
    ap.add_argument('copy', nargs='?')
    ap.add_argument('part', nargs='?')
    ap.add_argument('-o', '--out')
    ap.add_argument('--force', action='store_true', help='merge even if the copy changed something outside its regions')
    ap.add_argument('--ref', help='the file the copy was made from, when other parts were merged into the base since')
    ap.add_argument('--list', action='store_true')
    a = ap.parse_args()
    base = open(a.base, encoding='utf-8').read()
    if a.list:
        for n, (s, e) in sorted(regions(base).items(), key=lambda kv: kv[1][0]):
            print(f'{n:22} line {base.count(chr(10), 0, s) + 1:5}  {e - s:8} characters')
        return
    if not a.copy or not a.part:
        ap.error('give the base file, the copy and the part number')
    copy = open(a.copy, encoding='utf-8').read()
    rb, rc = regions(base), regions(copy)
    mine = owned(rc, a.part)
    if not mine:
        raise SystemExit(f'the copy has no regions of part {a.part}')
    missing = [n for n in mine if n not in rb]
    if missing:
        raise SystemExit(f'index.html has no region {", ".join(missing)}: add the empty markers there first')
    gone = [n for n in owned(rb, a.part) if n not in rc]
    if gone:
        raise SystemExit(f'the copy lost the region(s) {", ".join(gone)}')
    ref = open(a.ref, encoding='utf-8').read() if a.ref else base
    if blank(ref, a.part) != blank(copy, a.part):
        d = list(difflib.unified_diff(blank(ref, a.part).splitlines(), blank(copy, a.part).splitlines(), a.ref or 'index.html', 'copy', n=1, lineterm=''))
        print(f'The copy changed {sum(1 for l in d if l[:1] in "+-" and l[:3] not in ("+++", "---"))} line(s) outside the regions of part {a.part}:', file=sys.stderr)
        for l in d[:60]:
            print(short(l), file=sys.stderr)
        if not a.force:
            raise SystemExit('not merged (use --force to merge anyway)')
    out = base
    for n in sorted(mine, key=lambda n: -rb[n][0]):
        s, e = rb[n]
        cs, ce = rc[n]
        out = out[:s] + copy[cs:ce] + out[e:]
    open(a.out or a.base, 'w', encoding='utf-8').write(out)
    for n in mine:
        print(f'merged {n}: {rc[n][1] - rc[n][0]} characters')


if __name__ == '__main__':
    main()
