"""Prov för #325: artikeln Verksamhetsförmågan och dess grannar länkar
begreppen Arbetssätt (C-196), Målgrupp (C-145), Informationsobjekt (C-060),
Verksamhetsprocess (C-130) och Ansvar (C-209) första gången de nämns.

Provet letar upp ordets första förekomst i artikelns brödtext, rubriken
oräknad, och kräver att just den förekomsten står i en länk till begreppet.
Det faller om en länk saknas, och om länken står först vid ett senare ställe.

Körs från katalogens rot: python3 docs/acceptance-shots/issue-325-lankar.py
"""
import re
import sys

ARTICLE = 'docs/verksamhetsformagan-och-dess-grannar.md'

# Begreppets id och term, och det mönster som känner igen ordet i löptext.
CONCEPTS = [
    ('C-196', 'Arbetssätt', r'arbetssätt\w*'),
    ('C-145', 'Målgrupp', r'målgrupp\w*'),
    ('C-060', 'Informationsobjekt', r'informationsobjekt\w*'),
    ('C-130', 'Verksamhetsprocess', r'process(?:en|er|erna)?\b'),
    ('C-209', 'Ansvar', r'ansvar\w*'),
]

LINK = re.compile(r'\[\[(C-\d{3}) [^]|]*\|([^]]*)\]\]')


def first_mention(text, pattern):
    """Var ordet nämns första gången, och om det är inuti en länk: (läge, id eller None)."""
    word = re.compile(r'(?<![\w-])' + pattern, re.IGNORECASE)
    links = [(m.start(), m.end(), m.group(1)) for m in LINK.finditer(text)]
    for m in word.finditer(text):
        inside = next((cid for start, end, cid in links if start <= m.start() < end), None)
        # Ett ord inuti en annan länks sökväg, [[C-130 Verksamhetsprocess|...]], räknas inte.
        if inside is not None:
            start = next(s for s, e, c in links if s <= m.start() < e)
            shown = text.index('|', start) + 1
            if m.start() < shown:
                continue
        return m.start(), inside
    return None, None


def main():
    text = open(ARTICLE, encoding='utf-8').read()
    body = text.split('\n', 1)[1]
    problems = []
    for cid, term, pattern in CONCEPTS:
        where, linked = first_mention(body, pattern)
        line = body[:where].count('\n') + 2 if where is not None else None
        if where is None:
            problems.append(f'{term} ({cid}) nämns inte')
        elif linked != cid:
            problems.append(f'{term} ({cid}) nämns först på rad {line} utan länk till begreppet')
        else:
            print(f'{term} ({cid}): länkad där den nämns första gången, rad {line}')
    if problems:
        for p in problems:
            print(f'FEL: {p}')
        print(f'FALLER: {len(problems)} av {len(CONCEPTS)} begrepp är inte länkade första gången de nämns.')
        sys.exit(1)
    print(f'HÅLLER: alla {len(CONCEPTS)} begrepp är länkade första gången de nämns.')


main()
