"""Prov för ärende #270: ritningen Mandat och ansvar begreppsmodell följer beslut 93 (relationen utövas genom går till Styrmedel).

Körs från lagrets rot, eller från roten av en kopia av lagret:

    python3 docs/acceptance-shots/issue-270-mandat.py

Provet läser ritningen layout/Styrning/Mandat och ansvar begreppsmodell.drawio.svg under den rot det körs i, och
slutar med slutkod 1 och raden FALLER om något av tre villkor brister:

1. Pilen "utövas genom" går från Mandat (C-189) till Styrmedel (C-015), och ingen pil med den texten går från Mandat
   till Styrbeslut (C-019).
2. Varje definitionstext i ritningen är ordagrant begreppsfilens definition (concepts/C-nnn *.md).
3. Listan över pilar (från, till, text) är densamma som basens, utom den flyttade pilen, som tas bort ur båda listorna.
   Basens lista står i docs/acceptance-shots/issue-270-pilar.golden.txt och är läst ur commit 41b18ba.

Läs-hjälpen läser även celler som ligger i ett <object>-omslag, där id och text sitter på omslaget.

    python3 docs/acceptance-shots/issue-270-mandat.py --golden    skriver basens pillista till standard ut
"""
import glob
import html
import os
import re
import sys
import xml.etree.ElementTree as ET

DRAWING = 'layout/Styrning/Mandat och ansvar begreppsmodell.drawio.svg'
MOVED = ('Mandat', 'utövas genom')
FROM_TERM, TO_TERM, OLD_TERM = 'Mandat', 'Styrmedel', 'Styrbeslut'
GOLDEN = 'docs/acceptance-shots/issue-270-pilar.golden.txt'

faults = []


def fault(text):
    faults.append(text)
    print(f'  FEL: {text}')


def plain(markup):
    return ' '.join(html.unescape(re.sub(r'<[^>]+>', ' ', markup or '')).split())


def cells_of(path):
    """Every cell as {id: (kind, parent, source, target, text)}, reading through <object> wrappers."""
    svg = open(path, encoding='utf-8').read()
    content = re.search(r'content="([^"]+)"', svg).group(1)
    root = ET.fromstring(html.unescape(content))
    cells = {}
    for el in root.iter():
        if el.tag == 'object':
            cell = el.find('mxCell')
            cid, text = el.get('id'), el.get('label') or ''
        elif el.tag == 'mxCell' and el not in [c for o in root.iter('object') for c in o]:
            cell, cid, text = el, el.get('id'), el.get('value') or ''
        else:
            continue
        kind = 'edge' if cell.get('edge') == '1' else 'vertex'
        cells[cid] = (kind, cell.get('parent'), cell.get('source'), cell.get('target'), plain(text), cell.get('style') or '')
    return cells


def boxes_of(cells):
    """{group id: (concept id, term, definition)}: a box is a group holding a -id text and a bold 12 pt title."""
    boxes = {}
    for cid, (kind, parent, _s, _t, text, style) in cells.items():
        if kind == 'vertex' and re.fullmatch(r'C-\d+', text) and 'Courier' in style:
            group = parent
            term = next(t for (k, p, _a, _b, t, st) in cells.values() if k == 'vertex' and p == group and 'fontSize=12' in st)
            definition = next(t for (k, p, _a, _b, t, st) in cells.values() if k == 'vertex' and p == group and 'fontSize=9' in st)
            boxes[group] = (text, term, definition)
    return boxes


def group_of(cells, cid):
    kind, parent = cells[cid][0], cells[cid][1]
    return parent if parent != '1' else cid


def arrows_of(cells, boxes):
    """Every relation arrow as (from term, to term, text without the reading triangle)."""
    arrows = []
    for cid, (kind, parent, source, target, _text, _style) in cells.items():
        if kind != 'edge' or not source or not target or parent != '1':
            continue
        labels = [t for (k, p, _a, _b, t, _st) in cells.values() if k == 'vertex' and p == cid]
        label = re.sub(r'[◀▶▲▼]', '', ' '.join(labels)).strip().lower()
        arrows.append((boxes[group_of(cells, source)][1], boxes[group_of(cells, target)][1], label))
    return sorted(arrows)


def definition_of(concept_id):
    path = glob.glob(f'concepts/{concept_id} *.md')[0]
    line = re.search(r'^definition: (.*)$', open(path, encoding='utf-8').read(), re.M).group(1).strip()
    return line[1:-1] if line[:1] in '"\'' and line[-1:] == line[:1] else line


def golden_path():
    for candidate in (GOLDEN, os.path.join(os.path.dirname(os.path.abspath(__file__)), os.path.basename(GOLDEN))):
        if os.path.exists(candidate):
            return candidate
    sys.exit(f'{GOLDEN} finns inte')


def main():
    cells = cells_of(DRAWING)
    boxes = boxes_of(cells)
    arrows = arrows_of(cells, boxes)
    if '--golden' in sys.argv:
        for a in arrows:
            print(' | '.join(a))
        return
    print(f'Ritningen har {len(boxes)} rutor och {len(arrows)} pilar.')

    print('Villkor 1: pilen utövas genom')
    moved = [a for a in arrows if a[2] == MOVED[1]]
    if (FROM_TERM, TO_TERM, MOVED[1]) in arrows:
        print(f'  {FROM_TERM} ({"C-189"}) -> {TO_TERM} (C-015): "{MOVED[1]}" finns')
    else:
        fault(f'ingen pil "{MOVED[1]}" från {FROM_TERM} (C-189) till {TO_TERM} (C-015); pilarna med den texten: {moved}')
    if (FROM_TERM, OLD_TERM, MOVED[1]) in arrows:
        fault(f'pilen "{MOVED[1]}" går kvar från {FROM_TERM} (C-189) till {OLD_TERM} (C-019)')

    print('Villkor 2: definitionerna')
    for group, (cid, term, definition) in sorted(boxes.items(), key=lambda b: b[1][0]):
        want = definition_of(cid)
        if definition == want:
            print(f'  {cid} {term}: ordagrant')
        else:
            fault(f'{cid} {term}: ritningen säger "{definition}", filen säger "{want}"')

    print('Villkor 3: inga andra pilar')
    golden = [tuple(part.strip() for part in line.split(' | ')) for line in open(golden_path(), encoding='utf-8').read().splitlines() if line.strip()]
    keep = lambda lst: sorted(a for a in lst if not (a[0] == FROM_TERM and a[2] == MOVED[1]))
    have, base = keep(arrows), keep(golden)
    print(f'  basen har {len(golden)} pilar, grenen {len(arrows)}; utan den flyttade pilen {len(base)} och {len(have)}')
    for a in base:
        if a not in have:
            fault(f'pilen {a} finns på basen men inte på grenen')
    for a in have:
        if a not in base:
            fault(f'pilen {a} finns på grenen men inte på basen')

    print()
    if faults:
        print(f'FALLER: {len(faults)} fel.')
        sys.exit(1)
    print('HÅLLER: pilen går till Styrmedel, varje definition är begreppets, och inga andra pilar har ändrats.')


main()
