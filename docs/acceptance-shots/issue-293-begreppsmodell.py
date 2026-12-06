"""Prov för ärende #293, ritningen Verksamhetsinformation begreppsmodell, kört från lagrets rot.

    python3 docs/acceptance-shots/issue-293-begreppsmodell.py [--fil RITNING]

RITNING är `layout/Information/Verksamhetsinformation begreppsmodell.drawio.svg` som standard. Växeln finns för att provet
ska kunna köras på felaktiga kopior av ritningen.

Provet jämför ritningen med begreppen i `concepts/` och faller (slutkod 1) om något av detta inte stämmer:

1. Bilden är den som den inbäddade ritningen ger. Provet exporterar den inbäddade ritningen med draw.io (under xvfb-run)
   och jämför med filen tecken för tecken. En ritning som ändrats utan att bilden ritats om, eller tvärtom, faller här.
2. Rutorna för Sammanställning (C-162) och Informationsområde (C-198) måste finnas och bära begreppets nummer, termen och
   definitionen som begreppet har i `concepts/`. En avvikelse i en annan ruta skrivs ut som en ärvd avvikelse och fäller inte.
3. Varje pil med en ofylld triangel, "är en typ av", är en relation `generic` i `concepts/`, från det smalare begreppet till
   det vidare. Sammanställning (C-162) har pilen till Representation (C-085) och ingen pil till Informationsobjekt (C-060).
   Informationsområde (C-198) har ingen sådan pil alls.
4. Varje pil med en fylld romb, "består av", går från helheten till delen, och begreppet för helheten har relationen i
   `concepts/`, som `partitive` eller som `associative` med etiketten "består av". Informationsområde (C-198) har pilen till
   Informationsobjekt (C-060).
5. Varje annan pil har ett ord, och begreppet vid ena änden har en relation med det ordet till begreppet vid den andra.
   Pilen mellan Sammanställning (C-162) och Uppgift (C-161) heter "sätter samman".
"""
import html
import re
import subprocess
import sys
import tempfile
import xml.etree.ElementTree as ET
from pathlib import Path

DRAWING = Path('layout/Information/Verksamhetsinformation begreppsmodell.drawio.svg')
HEADER = 'style="background: #f5f5f5; background-color: #f5f5f5; color-scheme: light;"'
TRIANGLES = '▶◀▲▼'

# Begreppen som ärendet gäller. En avvikelse mellan ritningen och begreppen utanför dem är inte ärendets: provet skriver ut den
# som en ärvd avvikelse och faller inte för den.
SCOPE = {'C-162', 'C-198'}

failures = []
inherited = []


def fail(message):
    failures.append(message)


def deviation(concepts_involved, message):
    """En avvikelse mellan ritning och begrepp: ett fel om den rör ärendets begrepp, annars en ärvd avvikelse."""
    if SCOPE & set(concepts_involved):
        fail(message)
    else:
        inherited.append(message)


def plain(value):
    return ' '.join(html.unescape(re.sub('<[^>]+>', ' ', value or '')).split())


def concepts():
    """Alla begrepp i concepts/: id -> term, definition och relationer ur front matter."""
    found = {}
    for path in sorted(Path('concepts').glob('C-*.md')):
        head = path.read_text(encoding='utf-8').split('---')[1]
        cid = re.search(r'^id: (C-\d+)', head, re.M).group(1)
        term = re.search(r'^term: (.+)$', head, re.M).group(1).strip().strip('\'"')
        definition = re.search(r'^definition: (.+)$', head, re.M)
        relations = []
        kind = None
        for line in head.split('\n'):
            key = re.match(r'^(generic|partitive|associative):', line)
            if key:
                kind = key.group(1)
            elif re.match(r'^\S', line):
                kind = None
            link = re.search(r'\[\[(C-\d+) ', line)
            if kind and link:
                relations.append([kind, link.group(1), None])
            label = re.match(r'^\s+label:\s*(.*)$', line)
            if kind and label and relations:
                relations[-1][2] = label.group(1).strip().strip('\'"')
        found[cid] = {'term': term, 'definition': definition.group(1).strip().strip('\'"') if definition else None,
                      'relations': relations}
    return found


def embedded(path):
    svg = Path(path).read_text(encoding='utf-8')
    found = re.findall(r' content="([^"]*)"', svg)
    if len(found) != 1:
        sys.exit(f'{path}: {len(found)} attribut content, inte ett')
    return svg, html.unescape(found[0])


def check_picture(path):
    """Bilden är den som den inbäddade ritningen ger: draw.io exporterar ritningen och filen blir densamma."""
    svg, drawing = embedded(path)
    with tempfile.TemporaryDirectory(prefix='issue-293-') as scratch:
        source = Path(scratch) / 'ritning.drawio'
        target = Path(scratch) / 'ritning.svg'
        source.write_text(drawing + '\n', encoding='utf-8')
        done = subprocess.run(['xvfb-run', '-a', 'timeout', '180', 'drawio', '--no-sandbox', '--disable-gpu', '--password-store=basic', '--export',
                               '--format', 'svg', '--embed-diagram', '--svg-theme', 'light', '--output', str(target),
                               str(source)], capture_output=True, text=True)
        if done.returncode or not target.is_file():
            fail(f'draw.io kunde inte exportera ritningen: {done.stderr.strip() or done.stdout.strip()}')
            return
        exported = re.sub(r'(<svg [^>]*)style="[^"]*"', lambda m: m.group(1) + HEADER, target.read_text(encoding='utf-8'), count=1)
    same = exported == svg
    print(f'1. Bilden: filen är {len(svg)} tecken, exporten av den inbäddade ritningen {len(exported)}, '
          f'{"lika" if same else "OLIKA"}')
    if not same:
        at = next((i for i, (a, b) in enumerate(zip(exported, svg)) if a != b), min(len(exported), len(svg)))
        fail(f'bilden är inte den som den inbäddade ritningen ger (första skillnaden vid tecken {at})')
    return drawing


def read_drawing(drawing):
    """Rutor (begrepp -> id, term, definition) och pilar (källa, mål, stil, ord) ur den inbäddade ritningen."""
    root = ET.fromstring(drawing).find('.//root')
    cells = {c.get('id'): c for c in root.iter('mxCell') if c.get('id')}
    boxes = {}
    for cid, cell in cells.items():
        if cid.endswith('-id') and cell.get('vertex') == '1':
            group = cid[:-3]
            term = cells.get(f't-{group}')
            definition = cells.get(f'{group}-def')
            boxes[plain(cell.get('value'))] = {'group': group, 'box': f'b-{group}', 'term': plain(term.get('value')),
                                               'definition': plain(definition.get('value'))}
    by_box = {b['box']: concept for concept, b in boxes.items()}
    arrows = []
    for cid, cell in cells.items():
        if cell.get('edge') == '1' and cell.get('source') and cell.get('target'):
            words = [plain(c.get('value')) for c in cells.values() if c.get('parent') == cid and c.get('value')
                     and 'fontStyle=1' not in c.get('style', '')]
            words = [w.strip(TRIANGLES + ' ') for w in words]
            arrows.append({'id': cid, 'source': by_box.get(cell.get('source')), 'target': by_box.get(cell.get('target')),
                           'style': cell.get('style', ''), 'words': [w for w in words if w]})
    return boxes, arrows


def check_boxes(boxes, store):
    wrong = 0
    for concept, box in sorted(boxes.items()):
        known = store.get(concept)
        if not known:
            wrong += 1
            deviation([concept], f'rutan {concept} {box["term"]} finns inte som begrepp')
        elif box['term'].lower() != known['term'].lower() or box['definition'] != known['definition']:
            wrong += 1
            deviation([concept], f'rutan {concept} {box["term"]} säger "{box["definition"]}", begreppet säger "{known["definition"]}"')
    for concept in ('C-162', 'C-198'):
        if concept not in boxes:
            fail(f'rutan för {concept} {store[concept]["term"]} finns inte i ritningen')
    print(f'2. Rutorna: {len(boxes)} rutor, {wrong} som inte stämmer med sitt begrepp; '
          f'Sammanställning (C-162) {"finns" if "C-162" in boxes else "saknas"}, '
          f'Informationsområde (C-198) {"finns" if "C-198" in boxes else "saknas"}')


def related(store, whole, part, wanted_kind=None, label=None):
    for kind, other, text in store[whole]['relations']:
        if other == part and (wanted_kind is None or kind in wanted_kind) and (label is None or text == label):
            return True
    return False


def composed_of(store, whole, part):
    """Helheten består av delen: delen har `partitive` till helheten, eller helheten har "består av" till delen."""
    return related(store, part, whole, {'partitive'}) or related(store, whole, part, {'associative'}, 'består av')


def check_arrows(arrows, store):
    generalisations = [a for a in arrows if 'endArrow=block' in a['style'] and 'endFill=0' in a['style']]
    compositions = [a for a in arrows if 'startArrow=diamondThin' in a['style'] and 'startFill=1' in a['style']]
    plain_arrows = [a for a in arrows if a not in generalisations and a not in compositions]
    wrong = 0
    for a in generalisations:
        if not (a['source'] and a['target'] and related(store, a['source'], a['target'], {'generic'})):
            wrong += 1
            deviation([a['source'], a['target']], f'pilen {a["id"]} säger att {a["source"]} är en typ av {a["target"]}, och begreppet har ingen sådan relation `generic`')
    for a in compositions:
        ok = a['source'] and a['target'] and composed_of(store, a['source'], a['target'])
        if not ok:
            wrong += 1
            deviation([a['source'], a['target']], f'pilen {a["id"]} säger att {a["source"]} består av {a["target"]}, och begreppet har ingen sådan relation')
    for a in plain_arrows:
        word = a['words'][0] if a['words'] else None
        ok = a['source'] and a['target'] and word and (related(store, a['source'], a['target'], None, word)
                                                       or related(store, a['target'], a['source'], None, word))
        if not ok:
            wrong += 1
            deviation([a['source'], a['target']], f'pilen {a["id"]} "{word}" mellan {a["source"]} och {a["target"]} finns inte som relation i begreppen')
    print(f'3-5. Pilarna: {len(generalisations)} är en typ av, {len(compositions)} består av, {len(plain_arrows)} med ord; '
          f'{wrong} som begreppen inte har')

    up = sorted((a['source'], a['target']) for a in generalisations)
    ok162 = ('C-162', 'C-085') in up
    bad162 = ('C-162', 'C-060') in up
    own198 = [pair for pair in up if 'C-198' in pair]
    print(f'3. Sammanställning (C-162) är en typ av Representation (C-085): {"ja" if ok162 else "nej"}; '
          f'är en typ av Informationsobjekt (C-060): {"ja" if bad162 else "nej"}; '
          f'pilar "är en typ av" vid Informationsområde (C-198): {len(own198)}')
    if not ok162:
        fail('ingen pil "är en typ av" från Sammanställning (C-162) till Representation (C-085)')
    if bad162:
        fail('en pil "är en typ av" går från Sammanställning (C-162) till Informationsobjekt (C-060)')
    if own198:
        fail(f'Informationsområde (C-198) har pilar "är en typ av": {own198}')
    area = [(a['source'], a['target']) for a in compositions if a['source'] == 'C-198']
    print(f'4. Informationsområde (C-198) består av Informationsobjekt (C-060): '
          f'{"ja" if ("C-198", "C-060") in area else "nej"}')
    if ('C-198', 'C-060') not in area:
        fail('ingen pil "består av" från Informationsområde (C-198) till Informationsobjekt (C-060)')
    sammansatt = [a for a in plain_arrows if {a['source'], a['target']} == {'C-162', 'C-161'}]
    print(f'5. Sammanställning (C-162) och Uppgift (C-161): {len(sammansatt)} pil med ordet '
          f'"{sammansatt[0]["words"][0] if sammansatt and sammansatt[0]["words"] else ""}"')
    if len(sammansatt) != 1 or sammansatt[0]['words'][:1] != ['sätter samman']:
        fail('pilen mellan Sammanställning (C-162) och Uppgift (C-161) saknas eller heter inte "sätter samman"')


def main():
    path = DRAWING
    if sys.argv[1:2] == ['--fil'] and len(sys.argv) == 3:
        path = Path(sys.argv[2])
    elif sys.argv[1:]:
        sys.exit('Användning: issue-293-begreppsmodell.py [--fil RITNING]')
    print(f'Ritningen läses ur {path}.\n')
    store = concepts()
    drawing = check_picture(path)
    if drawing is None:
        drawing = embedded(path)[1]
    boxes, arrows = read_drawing(drawing)
    check_boxes(boxes, store)
    check_arrows(arrows, store)
    for message in inherited:
        print(f'ärvd avvikelse, inte ärendets: {message}')
    if failures:
        print('\nFALLER:')
        print('\n'.join(f'- {f}' for f in failures[:12]) + (f'\n- ... och {len(failures) - 12} till' if len(failures) > 12 else ''))
        sys.exit(1)
    print('\nHÅLLER: bilden är den inbäddade ritningens, rutorna för Sammanställning (C-162) och Informationsområde (C-198) stämmer med begreppen och pilarna med deras relationer, '
          'Sammanställning (C-162) är en typ av Representation (C-085) och Informationsområde (C-198) består av Informationsobjekt (C-060).')


main()
