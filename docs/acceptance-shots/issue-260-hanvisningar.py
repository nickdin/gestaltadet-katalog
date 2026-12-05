"""issue-260-hanvisningar.py: prov för ärende #260, kört från lagrets rot.

Ingen text på sajten hänvisar till ett beslut. Provet läser varje fil i concepts/
och mapping/ och de tre dokumenten docs/lagar.md, docs/informationskartlaggning.md
och docs/formbibliotek.md, och räknar tre slags hänvisningar:

- en wikilänk till en fil i docs/adr/, [[0042-...]] med eller utan visad text.
  Länken räknas på sitt mål, så den hittas också när den visade texten bara är
  ett nummer eller något annat än ordet beslut,
- en markdownlänk vars mål ligger i adr/,
- ordet beslut, beslutet eller besluten följt av ett nummer, också när raden bryts
  mellan ordet och numret, som i en kommentar i en mappningstabell.

Provet faller (slutkod 1) om en enda hänvisning står kvar, och skriver då ut varje
fil med antal och den första raden. Det faller också om en av mapparna eller ett
av dokumenten saknas, så att ett tomt svar aldrig betyder att inget lästes.
"""
import re
import sys
from pathlib import Path

DOCUMENTS = ['docs/lagar.md', 'docs/informationskartlaggning.md', 'docs/formbibliotek.md']

KINDS = [
    ('wikilänk till docs/adr', re.compile(r'\[\[\d{4}-[^\]\n]*\]\]')),
    ('markdownlänk till adr/', re.compile(r'\]\((?:[^)\n]*/)?adr/[^)\n]*\)')),
    ('ordet beslut med nummer', re.compile(r'\b[Bb]eslut(?:et|en)?(?:\s+(?:#\s+)?)\d+\b')),
]


def files():
    found = sorted(Path('concepts').glob('*.md')) + sorted(Path('mapping').glob('*.yaml'))
    return found + [Path(d) for d in DOCUMENTS]


def main():
    problems = []
    if not list(Path('concepts').glob('*.md')):
        problems.append('concepts/ har inga filer')
    if not list(Path('mapping').glob('*.yaml')):
        problems.append('mapping/ har inga filer')
    for d in DOCUMENTS:
        if not Path(d).is_file():
            problems.append(f'{d} saknas')
    if problems:
        print('FALLER:')
        for p in problems:
            print(f'- {p}')
        return 1

    read = files()
    total = {name: 0 for name, _ in KINDS}
    hits = []
    for path in read:
        text = path.read_text(encoding='utf-8')
        # A wiki link's own text may say "beslut 42"; blank the links first so
        # that one reference is counted once, on its target.
        without_links = KINDS[0][1].sub(lambda m: ' ' * len(m.group(0)), text)
        count = 0
        first = None
        for (name, rx), source in zip(KINDS, (text, text, without_links)):
            for m in rx.finditer(source):
                total[name] += 1
                count += 1
                line = text.count('\n', 0, m.start()) + 1
                if first is None or line < first:
                    first = line
        if count:
            hits.append((str(path), count, first))

    print(f'Lästa filer: {len(read)} '
          f'({len(list(Path("concepts").glob("*.md")))} i concepts/, '
          f'{len(list(Path("mapping").glob("*.yaml")))} i mapping/, {len(DOCUMENTS)} dokument)')
    for name, _ in KINDS:
        print(f'{name}: {total[name]}')
    print(f'Summa: {sum(total.values())} hänvisningar i {len(hits)} filer')
    if hits:
        print('FALLER: sajtens texter hänvisar till beslut.')
        for path, count, first in hits:
            print(f'- {path}: {count}, första på rad {first}')
        return 1
    print('HÅLLER: ingen fil i concepts/, mapping/ eller de tre dokumenten hänvisar till ett beslut.')
    return 0


if __name__ == '__main__':
    sys.exit(main())
