"""Prov för ärende #308: varje definition i ritningen Verksamhetsinformation begreppsmodell är begreppets, ord för ord.

    python3 docs/acceptance-shots/issue-308-definition.py [--fil RITNING]

Kört från lagrets rot. RITNING är `layout/Information/Verksamhetsinformation begreppsmodell.drawio.svg` som standard.

Provet går igenom varje ruta i ritningen. Rutans nummer står i cellen `<grupp>-id`, och definitionen under linjen står i cellen
`<grupp>-def`. Provet jämför definitionen med raden `definition:` i begreppets fil i `concepts/`, på två ställen:

1. i den inbäddade ritningen, som den som öppnar ritningen i draw.io redigerar, och
2. i bilden, den text som den som läser sajten ser.

Provet faller (slutkod 1) om en definition skiljer sig, i ritningen eller i bilden. Det skiljer sig från
`issue-293-begreppsmodell.py`, som bara fäller för Sammanställning (C-162) och Informationsområde (C-198) och skriver
ut en avvikelse hos de andra som "ärvd".
"""
import html
import re
import sys
import xml.etree.ElementTree as ET
from pathlib import Path

DRAWING = Path('layout/Information/Verksamhetsinformation begreppsmodell.drawio.svg')


def plain(value):
    return ' '.join(html.unescape(re.sub('<[^>]+>', ' ', value or '')).split())


def definitions():
    """Alla begrepp i concepts/: id -> definition ur front matter."""
    found = {}
    for path in sorted(Path('concepts').glob('C-*.md')):
        head = path.read_text(encoding='utf-8').split('---')[1]
        cid = re.search(r'^id: (C-\d+)', head, re.M).group(1)
        definition = re.search(r'^definition: (.+)$', head, re.M)
        found[cid] = definition.group(1).strip().strip('\'"') if definition else None
    return found


def main():
    path = DRAWING
    if sys.argv[1:2] == ['--fil'] and len(sys.argv) == 3:
        path = Path(sys.argv[2])
    elif sys.argv[1:]:
        sys.exit('Användning: issue-308-definition.py [--fil RITNING]')
    svg = path.read_text(encoding='utf-8')
    found = re.findall(r' content="([^"]*)"', svg)
    if len(found) != 1:
        sys.exit(f'{path}: {len(found)} attribut content, inte ett')
    picture = svg.replace(found[0], '', 1)
    texts_in_picture = {plain(m) for m in re.findall(r'<div style="display: inline-block[^>]*>([^<]*)</div>', picture)}

    root = ET.fromstring(html.unescape(found[0])).find('.//root')
    cells = {c.get('id'): c for c in root.iter('mxCell') if c.get('id')}
    store = definitions()
    failures = []
    boxes = 0
    for cell_id, cell in sorted(cells.items()):
        if not (cell_id.endswith('-id') and cell.get('vertex') == '1'):
            continue
        boxes += 1
        concept = plain(cell.get('value'))
        drawn = plain(cells[f'{cell_id[:-3]}-def'].get('value'))
        wanted = store.get(concept)
        if wanted is None:
            failures.append(f'rutan {concept} har inget begrepp med en definition')
            continue
        if drawn != wanted:
            failures.append(f'ritningen: rutan {concept} säger "{drawn}", begreppet säger "{wanted}"')
        if wanted not in texts_in_picture:
            failures.append(f'bilden: definitionen av {concept}, "{wanted}", står inte i bilden')
    print(f'Ritningen läses ur {path}.')
    print(f'{boxes} rutor; {len(failures)} definitioner som inte stämmer med sitt begrepp, i ritningen eller i bilden')
    if not boxes:
        failures.append('ritningen har inga rutor')
    if failures:
        print('\nFALLER:')
        print('\n'.join(f'- {f}' for f in failures))
        sys.exit(1)
    print('\nHÅLLER: varje ruta har definitionen som begreppet har, i den inbäddade ritningen och i bilden.')


main()
