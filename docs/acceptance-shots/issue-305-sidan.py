"""Prov för ärende #305: sidan Informationskartläggning säger det kartan med fynd säger, kört från lagrets rot.

    python3 docs/acceptance-shots/issue-305-sidan.py [--fil KARTA] [--sida SIDA]

KARTA är `layout/Exempel/Ta fram statistik karta med fynd.drawio.svg` och SIDA är `docs/informationskartlaggning.md` som
standard. Växlarna finns för att provet ska kunna köras på felaktiga kopior.

Sidan upprepar fyndraderna i kartan med fynd, och sidan står på sajten. Provet läser raderna ur kartan, fem rader under
tabellen, och jämför dem med meningarna i avsnittet "Steg 5" på sidan. Det faller (slutkod 1) om något av detta inte stämmer:

1. Varje mening i en fyndrad står ordagrant i avsnittet på sidan. Raden läses ur den inbäddade ritningen och ur bilden, och
   de två ska vara lika. Rubriken i raderna 1, 2, 3 och 5, den fetstilta inledningen, står också i avsnittet.
2. Varje klassord som avsnittet ger en ruta, "Riskindikator per förening är känslig", är rutans klassord i kartan.
3. Meningen "En summering får klassas lägre än sina delar" står inte kvar. Rapporten Utbetalningar per kommun är en
   Representation (C-085) av slaget Sammanställning (C-162) och har inga delar. I stället står meningen "En sammanställning
   som visar mindre än sina informationsobjekt får en lägre rad." i rad 5 i kartan, i bilden och i avsnittet.

Provet bär också de tre kontrollerna ur issue-256-proven-224.py som inte har någon annan ersättare:

4. Ordet "analysfunktion", med stor eller liten bokstav, står inte i docs/exempel/, på sidan eller i layout/Exempel/: inte i
   ett filnamn, en inbäddad ritning eller en bild.
5. Varje mening efter rubriken i dataskyddsfyndet, rad 2 i kartan, står ordagrant i exemplet om myndigheten.
6. Ingen fil utanför besluten och de sparade proven nämner ett av de gamla ritningsnamnen.
"""
import html
import re
import subprocess
import sys
import xml.etree.ElementTree as ET
from pathlib import Path

MAP = Path('layout/Exempel/Ta fram statistik karta med fynd.drawio.svg')
PAGE = Path('docs/informationskartlaggning.md')
EXAMPLE_FOLDER = Path('docs/exempel')
EXAMPLE = EXAMPLE_FOLDER / 'myndigheten-for-foreningsstod.md'
FOLDER = Path('layout/Exempel')
SECTION = '## Steg 5:'
NEXT_SECTION = '## Steg 6:'
ROWS = ['row-1', 'row-2', 'row-3', 'row-4', 'row-5']
# Raderna vars fetstilta inledning också står i avsnittet. Rad 4 har rubriken "Arkitektens bedömning." och avsnittet berättar
# det med andra ord ("Den som har arkitekturansvaret bedömer ..."), så bara dess meningar jämförs.
HEADING_ON_PAGE = {'row-1', 'row-2', 'row-3', 'row-5'}
OLD_SENTENCE = 'En summering får klassas lägre än sina delar.'
NEW_SENTENCE = 'En sammanställning som visar mindre än sina informationsobjekt får en lägre rad.'
FINDING_CELL = 'row-2'
FINDING_HEADING = 'Dataskydd: en bedömning.'
OLD_WORD = 'analysfunktion'
OLD_DRAWINGS = ['Analysfunktionen karta', 'Analysfunktionen karta med fynd']
RECORDS = ('docs/adr/', 'docs/acceptance-shots/')
CLASS_WORDS = ('känslig', 'öppen', 'intern')
SVG = '{http://www.w3.org/2000/svg}'

failures = []


def fail(message):
    failures.append(message)


def plain(text):
    """Texten en läsare ser: märkning och länkar borta, ord för ord."""
    text = re.sub(r'\[\[[^\]|]*\|([^\]]*)\]\]', r'\1', text)
    text = re.sub(r'\[\[([^\]]*)\]\]', r'\1', text)
    text = re.sub(r'<[^>]+>', ' ', text).replace('**', '')
    return ' '.join(html.unescape(text).split())


def sentences(text):
    return [s.strip() for s in re.findall(r'[^.]+\.', text)]


def read_map(path):
    """(den inbäddade ritningens celler: id -> värde, bildens texter som en lista)."""
    svg = Path(path).read_text(encoding='utf-8')
    found = re.findall(r' content="([^"]*)"', svg)
    if len(found) != 1:
        sys.exit(f'{path}: {len(found)} attribut content, inte ett')
    root = ET.fromstring(html.unescape(found[0])).find('.//root')
    cells = {}
    for child in root:
        cell = child.find('mxCell') if child.tag == 'object' else child
        cells[child.get('id')] = child.get('label', cell.get('value')) if child.tag == 'object' else cell.get('value')
    picture = ET.fromstring(svg.replace(found[0], '', 1))
    texts = [plain(' '.join(node.itertext())) for node in picture.iter(f'{SVG}foreignObject')]
    return cells, texts


def page_section(path):
    text = Path(path).read_text(encoding='utf-8')
    start = text.index(SECTION)
    return plain(text[start:text.index(NEXT_SECTION, start)]), text


def check_rows(cells, picture, section):
    wrong = 0
    for row in ROWS:
        drawn = plain(cells.get(row, ''))
        if not drawn:
            fail(f'{row}: raden finns inte i kartan')
            wrong += 1
            continue
        if drawn not in picture:
            fail(f'{row}: bilden har inte raden som den inbäddade ritningen har den: "{drawn[:90]}"')
            wrong += 1
        heading = re.match(r'<b>(.*?)</b>', cells[row])
        body = plain(re.sub(r'^<b>.*?</b>', '', cells[row]))
        if row in HEADING_ON_PAGE and (not heading or plain(heading.group(1)) not in section):
            fail(f'{row}: rubriken "{plain(heading.group(1)) if heading else ""}" står inte i avsnittet på sidan')
            wrong += 1
        for sentence in sentences(body):
            if sentence not in section:
                fail(f'{row}: meningen står inte ordagrant på sidan: "{sentence}"')
                wrong += 1
    print(f'1. Fyndraderna: {len(ROWS)} rader i kartan, {wrong} fel mot sidan och bilden')


def check_class_words(cells, section):
    boxes = {plain(cells[f't-{box[:-4]}']): plain(cells[box]) for box in cells if box and box.endswith('-def')
             and f't-{box[:-4]}' in cells}
    stated = 0
    wrong = 0
    for name, definition in sorted(boxes.items()):
        said = re.search(rf'{re.escape(name)} är ({"|".join(CLASS_WORDS)})\b', section)
        if not said:
            continue
        stated += 1
        drawn = re.search(r'\b(Känslig|Öppen|Intern)\b', definition)
        if not drawn or drawn.group(1).lower() != said.group(1):
            wrong += 1
            fail(f'sidan säger att {name} är {said.group(1)}, och rutan säger {drawn.group(1) if drawn else "inget klassord"}')
    print(f'2. Klassorden: sidan ger {stated} rutor ett klassord, {wrong} som rutan säger emot')
    if not stated:
        fail('sidan ger ingen ruta ett klassord, så ingen jämförelse gjordes')


def check_sentence(cells, picture, section, page_text):
    row5 = plain(cells.get('row-5', ''))
    print(f'3. Meningen om en lägre rad: i rad 5 {"ja" if NEW_SENTENCE in row5 else "nej"}, i bilden '
          f'{"ja" if any(NEW_SENTENCE in text for text in picture) else "nej"}, i avsnittet {"ja" if NEW_SENTENCE in section else "nej"}')
    if OLD_SENTENCE in row5 or any(OLD_SENTENCE in text for text in picture) or OLD_SENTENCE in page_text:
        fail(f'meningen "{OLD_SENTENCE}" står kvar, i rad 5, i bilden eller på sidan')
    if NEW_SENTENCE not in row5:
        fail(f'rad 5 i kartan har inte meningen "{NEW_SENTENCE}"')
    if not any(NEW_SENTENCE in text for text in picture):
        fail(f'bilden har inte meningen "{NEW_SENTENCE}"')
    if NEW_SENTENCE not in section:
        fail(f'sidan har inte meningen "{NEW_SENTENCE}"')


def check_old_word(page):
    found = []
    for path in sorted(EXAMPLE_FOLDER.glob('*.md')) + [page]:
        for number, line in enumerate(path.read_text(encoding='utf-8').splitlines(), start=1):
            if OLD_WORD in line.lower():
                found.append(f'{path}:{number}: ordet står kvar: "{line[:90]}"')
    for path in sorted(FOLDER.iterdir()):
        if OLD_WORD in path.name.lower():
            found.append(f'{path}: filnamnet bär det gamla namnet')
        if path.suffix == '.svg' and OLD_WORD in path.read_text(encoding='utf-8').lower():
            found.append(f'{path}: den inbäddade ritningen eller bilden har ordet kvar')
    print(f'4. Ordet "{OLD_WORD}": {len(found)} ställen där det står kvar')
    for message in found:
        fail(message)


def check_finding_in_example(cells):
    text = plain(cells.get(FINDING_CELL, ''))
    if FINDING_HEADING not in text:
        fail(f'cellen {FINDING_CELL} saknar rubriken "{FINDING_HEADING}"')
        return
    example = plain(EXAMPLE.read_text(encoding='utf-8'))
    missing = [s for s in sentences(text.split(FINDING_HEADING, 1)[1]) if s not in example]
    print(f'5. Dataskyddsfyndet: {len(sentences(text.split(FINDING_HEADING, 1)[1]))} meningar, {len(missing)} som inte står i exemplet')
    for sentence in missing:
        fail(f'meningen i cellen {FINDING_CELL} står inte i exemplet: "{sentence}"')


def check_old_names():
    tracked = subprocess.run(['git', 'ls-files', '-z'], capture_output=True, text=True, check=True).stdout.split('\0')
    found = []
    for name in filter(None, tracked):
        if name.startswith(RECORDS) or not Path(name).is_file():
            continue
        content = Path(name).read_bytes()
        found += [f'{name}: nämner det gamla namnet "{old}"' for old in OLD_DRAWINGS if old.encode('utf-8') in content]
    print(f'6. De gamla ritningsnamnen: {len(found)} ställen där de står kvar')
    for message in found:
        fail(message)


def main():
    path, page = MAP, PAGE
    args = sys.argv[1:]
    while args:
        if len(args) >= 2 and args[0] == '--fil':
            path = Path(args[1])
        elif len(args) >= 2 and args[0] == '--sida':
            page = Path(args[1])
        else:
            sys.exit('Användning: issue-305-sidan.py [--fil KARTA] [--sida SIDA]')
        args = args[2:]
    print(f'Kartan läses ur {path}, sidan ur {page}.\n')
    cells, picture = read_map(path)
    section, page_text = page_section(page)
    check_rows(cells, picture, section)
    check_class_words(cells, section)
    check_sentence(cells, picture, section, page_text)
    check_old_word(page)
    check_finding_in_example(cells)
    check_old_names()
    if failures:
        print('\nFALLER:')
        print('\n'.join(f'- {f}' for f in failures))
        sys.exit(1)
    print('\nHÅLLER: sidan säger det kartan med fynd säger, klassorden är rutornas, meningen om en lägre rad står i kartan, i bilden och på sidan, '
          'och de tre kontrollerna ur issue-256-proven-224.py håller.')


main()
