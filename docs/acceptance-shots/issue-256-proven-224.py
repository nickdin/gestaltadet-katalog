"""issue-256-proven-224.py: provet issue-224-namnet.py, men det läser cellens id och text också när ett märke (#256) har lagt
ett <object> runt cellen. Det prövar samma sak som det gamla provet och rör inte det.

Ett märke flyttar cellens id och text till omslaget. Provet lägger därför ihop varje omslag med sin cell innan det jämför:
cellen får omslagets id och text, och märkena (typ, åtkomstläge, utsmyckning) hör inte till det som jämförs. Ramen för en ruta
har fått `noLabel=1` i sin stil och sin text i omslaget; texten i ramen är tom i basen, så den jämförs inte, och `noLabel=1`
räknas bort ur stilen.

Ursprunget:
issue-224-namnet.py: prov för ärende #224, kört från lagrets rot.

    python3 docs/acceptance-shots/issue-256-proven-224.py

Beslut 74 säger att funktionen hos Myndigheten för föreningsstöd heter Ta fram statistik. Före ärendet
hette den Analysfunktionen i två ritningar, i exemplet om myndigheten och i texten om
informationskartläggning. Efter ärendet bär ritningarna, deras filnamn och texterna det nya namnet.

En ritning har texten på två ställen: i den inbäddade ritningen, som draw.io öppnar, och i bilden,
som sajten visar. Provet läser båda. Det faller (slutkod 1) om

- ordet analysfunktion, med stor eller liten bokstav, står kvar i docs/exempel/, i
  docs/informationskartlaggning.md eller i layout/Exempel/: i ett filnamn, i en inbäddad ritning
  eller i en bild,
- någon av de två ritningarna saknas under sitt nya filnamn,
- rutan för funktionen inte heter Ta fram statistik, i den inbäddade ritningen eller i bilden,
- någon cell i en ritning skiljer sig från samma cell i basen, commit 729621e, eller om antalet rutor
  eller pilar är ett annat än i basen; i de celler som bär namnet får bara texten vara en annan,
- någon mening i cellen med dataskyddsfyndet, efter rubriken, inte står ordagrant i exemplet om
  myndigheten,
- en fil utanför besluten och de sparade proven nämner en ritnings gamla namn.

Provet jämför inte bilden med basens bild, bara den inbäddade ritningen. draw.io ritar bilden ur den.

Besluten i docs/adr/ och de sparade proven läses inte: de berättar vad som gällde när de skrevs.
De tre prov som gick igenom före ärendet och läser ritningarna, för #198 och #213, följer de nya
filnamnen. Proven för #174, #175 och #185 föll redan före ärendet och är lämnade som de var.
"""
import html
import re
import subprocess
import sys
import xml.etree.ElementTree as ET
from pathlib import Path

BASE = '729621e'
FOLDER = Path('layout/Exempel')
EXAMPLE = Path('docs/exempel/myndigheten-for-foreningsstod.md')
METHOD = Path('docs/informationskartlaggning.md')
OLD_WORD = 'analysfunktion'
NEW_NAME = 'Ta fram statistik'
# Cellen med rutans namn och cellen med dataskyddsfyndet.
NAME_CELL, FINDING_CELL = 't-f-analys', 'row-2'
# Per ritning: dess nya namn, dess namn i basen och de celler vars text får vara en annan än i basen.
DRAWINGS = (
    ('Ta fram statistik karta', 'Analysfunktionen karta', {NAME_CELL}),
    ('Ta fram statistik karta med fynd', 'Analysfunktionen karta med fynd', {NAME_CELL, FINDING_CELL}),
)
FINDING_HEADING = 'Dataskydd: en bedömning.'
# Mappar som berättar om läget när de skrevs, och därför får nämna de gamla filnamnen.
RECORDS = ('docs/adr/', 'docs/acceptance-shots/')
SVG = '{http://www.w3.org/2000/svg}'
TAG = re.compile(r'<[^>]+>')
SPACE = re.compile(r'\s+')


def plain(text: str) -> str:
    """The text a reader sees: markup removed, entities resolved, whitespace collapsed."""
    return SPACE.sub(' ', html.unescape(TAG.sub(' ', text))).strip()


def file_name(name: str) -> str:
    """The file a drawing with this name is saved as."""
    return f'{name}.drawio.svg'


def flatten(drawing: ET.Element) -> ET.Element:
    """The drawing with every <object> wrapper merged into its cell.

    The cell gets the wrapper's id and label (as its value). A wrapper with a `type` is a box frame: its label is the box's
    name, and the frame's text is empty in the base, so its value is emptied, and `noLabel=1` is taken out of its style.
    """
    for wrapper in list(drawing.iter('object')):
        cell = wrapper.find('mxCell')
        cell.set('id', wrapper.get('id'))
        cell.set('value', wrapper.get('label', ''))
        if wrapper.get('type') is not None:
            cell.set('value', '')
            cell.set('style', cell.get('style', '').replace('noLabel=1;', ''))
        parent = next(node for node in drawing.iter() if wrapper in list(node))
        parent.insert(list(parent).index(wrapper), cell)
        parent.remove(wrapper)
    return drawing


def embedded(svg_text: str) -> ET.Element:
    """The drawing that draw.io opens, read out of the picture file's content attribute, wrappers merged into cells."""
    return flatten(ET.fromstring(ET.fromstring(svg_text).attrib['content']))


def picture(svg_text: str) -> str:
    """Every text in the picture the site shows, as one plain text."""
    root = ET.fromstring(svg_text)
    return ' | '.join(plain(' '.join(node.itertext())) for node in root.iter(f'{SVG}foreignObject'))


def cells(drawing: ET.Element, text_may_differ: set[str]) -> dict[str, str]:
    """Every cell of a drawing by id, as its whole markup: style, place, size and text.

    A cell in text_may_differ is compared without its text, so its style, place and size still count.
    """
    found = {}
    for cell in drawing.iter('mxCell'):
        if cell.get('id') in text_may_differ:
            cell = ET.fromstring(ET.tostring(cell))
            cell.attrib.pop('value', None)
        # Attributes sorted, so that a merged cell, whose id was added last, compares equal to a cell that had its id first.
        for node in cell.iter():
            node.attrib = dict(sorted(node.attrib.items()))
            node.text = node.tail = None  # indentation differs when a wrapper moved the cell one level in
        found[cell.get('id')] = ET.tostring(cell, encoding='unicode').strip()
    return found


def count(drawing: ET.Element, kind: str) -> int:
    """How many cells of one kind a drawing has: 'vertex' for boxes and texts, 'edge' for arrows."""
    return sum(cell.get(kind) == '1' for cell in drawing.iter('mxCell'))


def label(drawing: ET.Element, cell_id: str) -> str:
    """The plain text of one cell, or '' when the cell is missing."""
    return next((plain(cell.get('value', '')) for cell in drawing.iter('mxCell') if cell.get('id') == cell_id), '')


def at_base(path: Path) -> str:
    """A file as it was in the base commit."""
    return subprocess.run(['git', 'show', f'{BASE}:{path.as_posix()}'], capture_output=True, text=True,
                          check=True).stdout


def old_word_left() -> list[str]:
    """The old word in the two texts and in the drawings' file names, embedded drawings and pictures."""
    failures = []
    for path in sorted(EXAMPLE.parent.glob('*.md')) + [METHOD]:
        for number, line in enumerate(path.read_text(encoding='utf-8').splitlines(), start=1):
            if OLD_WORD in line.lower():
                failures.append(f'{path}:{number}: ordet står kvar: "{line[:90]}"')
    for path in sorted(FOLDER.iterdir()):
        if OLD_WORD in path.name.lower():
            failures.append(f'{path}: filnamnet bär det gamla namnet')
        if path.suffix != '.svg':
            continue
        text = path.read_text(encoding='utf-8')
        drawing = embedded(text)
        labels = ' | '.join(plain(cell.get('value', '')) for cell in drawing.iter('mxCell'))
        names = ' | '.join(diagram.get('name', '') for diagram in drawing.iter('diagram'))
        for place, found in (('den inbäddade ritningen', labels), ('ritningens namn', names), ('bilden', picture(text))):
            if OLD_WORD in found.lower():
                failures.append(f'{path}: {place} har kvar det gamla namnet')
    return failures


def drawing_failures(new: str, old: str, may_differ: set[str]) -> list[str]:
    """One drawing: saved under its new name, the box renamed, and every other cell as in the base."""
    path = FOLDER / file_name(new)
    if not path.exists():
        return [f'{path}: ritningen finns inte under sitt nya filnamn']
    text = path.read_text(encoding='utf-8')
    now, before = embedded(text), embedded(at_base(FOLDER / file_name(old)))
    failures = []
    if label(now, NAME_CELL) != NEW_NAME:
        failures.append(f'{path}: rutan "{NAME_CELL}" heter "{label(now, NAME_CELL)}", inte "{NEW_NAME}"')
    if NEW_NAME not in picture(text).split(' | '):
        failures.append(f'{path}: bilden har ingen ruta som heter "{NEW_NAME}"')
    for kind, word in (('vertex', 'rutor och texter'), ('edge', 'pilar')):
        if count(now, kind) != count(before, kind):
            failures.append(f'{path}: {count(now, kind)} {word}, i basen {count(before, kind)}')
    cells_now, cells_before = cells(now, may_differ), cells(before, may_differ)
    for cell_id in sorted(set(cells_now) | set(cells_before)):
        if cells_now.get(cell_id) != cells_before.get(cell_id):
            failures.append(f'{path}: cellen "{cell_id}" är inte som i basen')
    print(f'{path}: {count(now, "vertex")} rutor och texter, {count(now, "edge")} pilar, '
          f'rutan "{NAME_CELL}" heter "{label(now, NAME_CELL)}"')
    return failures


def finding_stands_in_the_example() -> list[str]:
    """Every sentence after the bold heading in the finding's cell must stand word for word in the example."""
    path = FOLDER / file_name(DRAWINGS[1][0])
    if not path.exists():
        return []
    example = EXAMPLE.read_text(encoding='utf-8')
    text = label(embedded(path.read_text(encoding='utf-8')), FINDING_CELL)
    if FINDING_HEADING not in text:
        return [f'{path}: cellen "{FINDING_CELL}" saknar rubriken "{FINDING_HEADING}"']
    sentences = [s.strip() for s in re.findall(r'[^.]+\.', text.split(FINDING_HEADING, 1)[1])]
    return [f'{path}: meningen i cellen "{FINDING_CELL}" står inte i exemplet: "{sentence}"'
            for sentence in sentences if sentence not in example]


def old_file_names_left() -> list[str]:
    """Every tracked file outside the records that still names one of the old drawings."""
    tracked = subprocess.run(['git', 'ls-files', '-z'], capture_output=True, text=True, check=True).stdout.split('\0')
    failures = []
    for name in filter(None, tracked):
        path = Path(name)
        if name.startswith(RECORDS) or not path.is_file():
            continue
        # Read as bytes, so that a picture or another file that is not text is searched too.
        content = path.read_bytes()
        failures += [f'{name}: nämner det gamla namnet på ritningen "{old}"' for _, old, _ in DRAWINGS
                     if old.encode('utf-8') in content]
    return failures


def main() -> int:
    failures = old_word_left()
    for new, old, may_differ in DRAWINGS:
        failures += drawing_failures(new, old, may_differ)
    failures += finding_stands_in_the_example()
    failures += old_file_names_left()
    for failure in failures:
        print(f'FEL: {failure}')
    print(f'{len(failures)} fel')
    return 1 if failures else 0


if __name__ == '__main__':
    sys.exit(main())
