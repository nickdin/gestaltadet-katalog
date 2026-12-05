"""issue-260-hanvisningar.py: prov för ärende #260, kört från lagrets rot.

Ingen text på sajten hänvisar till ett beslut. Provet läser varje fil i concepts/
och mapping/ och de dokument som settings.yaml räknar upp under documents:.
Listan läses ur settings.yaml och står inte i provet, så ett dokument som läggs
till där läses utan att provet ändras.

Mappen docs/adr läses inte. Den håller besluten själva, och dess inledning är
sidan om dem. Provet skriver ut att det hoppar över den. En annan mapp under
documents: läses med varje .md-fil och med sin inledning.

Provet räknar fem slags fynd:

- en wikilänk till ett beslut. Länken räknas på sitt mål: målet börjar med fyra
  siffror och ett bindestreck, [[0042-...]], eller har en sökväg genom adr/,
  [[docs/adr/0042-...]]. Den visade texten spelar ingen roll,
- en markdownlänk till ett beslut, där målet ligger i adr/ eller filnamnet
  börjar med fyra siffror och ett bindestreck,
- en annan adress genom adr/: en bar webbadress eller ett href i en HTML-länk,
- ordet beslut, beslutet, besluten eller ADR följt av ett nummer. Mellan ordet
  och numret får stå nr, nr., nummer, ett bindestreck, ett kolon eller ett #,
  och raden får brytas där, som i en kommentar i en mappningstabell,
- en kommentarrad i en mappningstabell som börjar med ett skiljetecken. Det är
  resten efter en struken hänvisning: "# (beslut 24). The ..." blev "#. The ...".

Provet faller (slutkod 1) om ett enda fynd står kvar, och skriver då ut varje
fil med antal och den första raden. Det faller också om en mapp är tom, om ett
dokument saknas eller om documents: i settings.yaml inte går att läsa, så att
ett tomt svar aldrig betyder att inget lästes.
"""
import re
import sys
from pathlib import Path

DECISIONS = 'docs/adr'

WIKILINK = re.compile(r'\[\[([^\]\n]*)\]\]')
MARKDOWN_LINK = re.compile(r'\[[^\]\n]*\]\(([^)\n]*)\)')
DECISION_TARGET = re.compile(r'(?:^|/)(?:adr/|\d{4}-)', re.IGNORECASE)
ADDRESS = re.compile(r'(?<![\w-])adr/', re.IGNORECASE)
WORD = re.compile(
    r'\b(?:beslut(?:et|en)?|adr)(?=[\s#:-])'
    r'(?:\s|#|-|:|nr\.?(?=[\s#\d])|nummer(?=[\s#\d]))*\d+\b',
    re.IGNORECASE)
REMNANT = re.compile(r'^[ \t]*#[ \t]*[.;,:)]', re.MULTILINE)

KINDS = ['wikilänk till ett beslut', 'markdownlänk till ett beslut',
         'annan adress genom adr/', 'ordet beslut eller ADR med nummer',
         'kommentarrad som börjar med skiljetecken']


class Unreadable(Exception):
    """settings.yaml has a documents: block this proof cannot read."""


def documents():
    """The files and folders settings.yaml lists under documents:.

    Returns (files, folders): the plain entries, and for each folder entry a
    (folder, introduction) pair where introduction may be None.
    """
    lines = Path('settings.yaml').read_text(encoding='utf-8').splitlines()
    try:
        start = lines.index('documents:')
    except ValueError:
        raise Unreadable('settings.yaml har ingen rad documents:')
    plain, folders = [], []
    for line in lines[start + 1:]:
        if not line.strip():
            continue
        if not line.startswith(' '):
            break
        item = re.fullmatch(r'\s+-\s+(.+)', line)
        extra = re.fullmatch(r'\s+introduction:\s+(.+)', line)
        if item and item.group(1).startswith('folder:'):
            folders.append([item.group(1)[len('folder:'):].strip(), None])
        elif item and ':' not in item.group(1):
            plain.append(item.group(1).strip().strip('"\''))
        elif extra and folders and folders[-1][1] is None:
            folders[-1][1] = extra.group(1).strip()
        else:
            raise Unreadable(f'settings.yaml: raden under documents: går inte att läsa: {line!r}')
    if not plain and not folders:
        raise Unreadable('settings.yaml: documents: är tom')
    return plain, [tuple(f) for f in folders]


def count(text, is_mapping):
    """Each finding in a text as (kind, offset), every reference counted once."""
    found = []

    def take(kind, rx, source, target=False):
        def blank(m):
            if target:
                goal = re.split(r'[|#]', m.group(1))[0].strip()
                if not DECISION_TARGET.search(goal):
                    return m.group(0)
            found.append((kind, m.start()))
            return ' ' * len(m.group(0))
        return rx.sub(blank, source)

    # A link's own text may say "beslut 42", and its target holds adr/: each
    # counted link is blanked so that one reference is counted once.
    rest = take(KINDS[0], WIKILINK, text, target=True)
    rest = take(KINDS[1], MARKDOWN_LINK, rest, target=True)
    rest = take(KINDS[2], ADDRESS, rest)
    take(KINDS[3], WORD, rest)
    if is_mapping:
        take(KINDS[4], REMNANT, text)
    return found


def main():
    problems, skipped = [], []
    concepts = sorted(Path('concepts').glob('*.md'))
    mappings = sorted(Path('mapping').glob('*.yaml'))
    if not concepts:
        problems.append('concepts/ har inga filer')
    if not mappings:
        problems.append('mapping/ har inga filer')
    docs = []
    try:
        plain, folders = documents()
    except Unreadable as error:
        problems.append(str(error))
        plain, folders = [], []
    for folder, introduction in folders:
        if folder.rstrip('/') == DECISIONS:
            skipped.append((folder, introduction))
            continue
        inside = sorted(Path(folder).glob('*.md'))
        if not inside:
            problems.append(f'{folder}/ har inga filer')
        docs += inside + ([Path(introduction)] if introduction else [])
    docs += [Path(p) for p in plain]
    for d in docs:
        if not d.is_file():
            problems.append(f'{d} saknas')
    if not docs and not problems:
        problems.append('settings.yaml räknar inte upp något dokument utanför docs/adr')
    if problems:
        print('FALLER:')
        for p in problems:
            print(f'- {p}')
        return 1

    read = concepts + mappings + docs
    total = {name: 0 for name in KINDS}
    hits = []
    for path in read:
        text = path.read_text(encoding='utf-8')
        found = count(text, path.suffix == '.yaml')
        for kind, _ in found:
            total[kind] += 1
        if found:
            first = min(text.count('\n', 0, offset) + 1 for _, offset in found)
            hits.append((str(path), len(found), first))

    print(f'Lästa filer: {len(read)} ({len(concepts)} i concepts/, '
          f'{len(mappings)} i mapping/, {len(docs)} dokument ur settings.yaml)')
    print('Dokument: ' + ', '.join(str(d) for d in docs))
    for folder, introduction in skipped:
        print(f'Hoppar över {folder}: mappen håller besluten själva'
              + (f', och {introduction} är sidan om dem' if introduction else ''))
    for name in KINDS:
        print(f'{name}: {total[name]}')
    print(f'Summa: {sum(total.values())} fynd i {len(hits)} filer')
    if hits:
        print('FALLER: sajtens texter hänvisar till beslut, eller en rest står kvar efter en struken hänvisning.')
        for path, number, first in hits:
            print(f'- {path}: {number}, första på rad {first}')
        return 1
    print('HÅLLER: ingen fil i concepts/, mapping/ eller dokumenten hänvisar till ett beslut.')
    return 0


if __name__ == '__main__':
    sys.exit(main())
