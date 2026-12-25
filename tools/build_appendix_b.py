#!/usr/bin/env python3
"""Write the principal-series table of the paper (Appendix B) from data.json.

The table sits between <!-- appendix-b:start --> and <!-- appendix-b:end --> in
paper/paper.md. Before this script it was typed by hand, and its 2026 inflation
figure stayed stale for two releases with nothing failing. Run it before
tools/build_paper.py. --check fails if the paper differs from what data.json
would write.
"""
import json
import os
import re
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PAPER = os.path.join(ROOT, 'paper', 'paper.md')
START, END = '<!-- appendix-b:start -->', '<!-- appendix-b:end -->'
MINUS = '\u2212'


def one(v):
    if v is None:
        return 'n/a'
    s = f'{abs(v):.1f}'
    return (MINUS + s) if v < 0 and float(s) != 0 else s


def two(v):
    return f'{v:.2f}'


def table(data):
    era, eco = data['eraHistory'], data['economic']
    rows = []
    for blk in (era, eco):
        for i, y in enumerate(blk['years']):
            g = lambda k: blk[k][i]  # noqa: E731
            press = g('pressFreedom')
            rows.append(f"| {y} | {one(g('gdpGrowth'))} | {one(g('cpiInflation'))} | "
                        f"{one(g('top1Share'))} | {one(g('bottom50Share'))} | "
                        f"{'n/a' if press is None else int(press)} | "
                        f"{two(g('ssi'))} | {two(g('fci'))} | {two(g('dqi'))} |")
    head = ('| Year | GDP growth | CPI inflation | Top 1% | Bottom 50% | Press rank | SSI | FCI | DQI |\n'
            '|---|---|---|---|---|---|---|---|---|')
    return head + '\n' + '\n'.join(rows)


def render(text, data):
    if START not in text or END not in text:
        raise SystemExit('paper/paper.md has no appendix-b markers')
    a, rest = text.split(START, 1)
    _, b = rest.split(END, 1)
    out = f'{a}{START}\n{table(data)}\n{END}{b}'
    # The sentence above the table names the months behind the 2026 figure.
    months = json.load(open(os.path.join(ROOT, 'data', 'monthly-2026.json'), encoding='utf-8'))['months']
    span = 'the calendar-year average' if len(months) == 12 else f'the January to {months[-1]} average'
    out, n = re.subn(r'(?:the calendar-year average|the January to \w+ average) on base 2024=100 for 2026',
                     f'{span} on base 2024=100 for 2026', out)
    if n != 1:
        raise SystemExit('Appendix B intro: expected one 2026 CPI sentence, found %d' % n)
    return out


def main():
    data = json.load(open(os.path.join(ROOT, 'data.json'), encoding='utf-8'))
    text = open(PAPER, encoding='utf-8').read()
    new = render(text, data)
    if '--check' in sys.argv:
        if new != text:
            print('STALE: paper Appendix B differs from data.json; run tools/build_appendix_b.py')
            sys.exit(1)
        print('Appendix B up to date')
        return
    if new != text:
        open(PAPER, 'w', encoding='utf-8').write(new)
        print('Appendix B rewritten')
    else:
        print('Appendix B unchanged')


if __name__ == '__main__':
    main()
