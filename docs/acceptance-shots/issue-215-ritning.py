"""issue-215-ritning.py: prov för ärende #215, kört från lagrets rot.

Läser ritningen över Bidragsprövning i layout/Exempel och skriver ut varje ruta och varje pil.
Varje pil skrivs som 'från --[text]--> till' följt av relationen i lagret som pilen är en förekomst av:
raden under associative: i begreppets fil i concepts/, och relationstypen när lagret har en.
Provet faller (slutkod 1) om

- ritningen saknas, eller dess mapp inte står under drawings: i settings.yaml,
- en pil har en lös ände, saknar text eller har en text som tabellen RELATION_OF inte känner,
- en pil går mellan andra slags rutor eller åt annat håll än relationen i lagret,
- relationen inte står under associative: i begreppets fil, eller relationstypen inte finns i concepts/,
- teckenförklaringen inte nämner en pils text,
- ett läge har andra rutor eller andra pilar än ärendet säger, tabellen EXPECTED,
- en rutas namn inte står i exemplet docs/exempel/myndigheten-for-foreningsstod.md.
"""
import glob
import html
import re
import sys
import xml.etree.ElementTree as ET

FOLDER = 'layout/Exempel'
DRAWING = f'{FOLDER}/Bidragsprövning förmåga och lösning.drawio.svg'
EXAMPLE = 'docs/exempel/myndigheten-for-foreningsstod.md'
CAPABILITY = 'Verksamhetsförmåga (C-069)'
SOLUTION = 'Lösning (C-055)'

# Pilens text -> slaget pilen går från och till, begreppet som bär relationen i lagret (från, text, till),
# och relationstypen när lagret har en: (id, term).
RELATION_OF = {
    'består av': (CAPABILITY, CAPABILITY, ('C-069', 'kan bestå av', 'C-069'), ('C-062', 'består av')),
    'realiserar': (SOLUTION, CAPABILITY, ('C-055', 'realiserar', 'C-069'), ('C-094', 'realiseras av')),
    'ingår i': (SOLUTION, SOLUTION, ('C-055', 'kan ingå i', 'C-055'), None),
}

# Läget -> rutorna och pilarna ärendet säger att det ska visa.
WHOLE = [
    'Bidragsprövning --[består av]--> Bedömning av rätt till bidrag',
    'Bidragsprövning --[består av]--> Beräkning av bidrag',
    'Ansökningshandläggningen --[realiserar]--> Bidragsprövning',
]
BOXES = [
    ('FÖRMÅGA', CAPABILITY, 'Bidragsprövning'),
    ('DEL', CAPABILITY, 'Bedömning av rätt till bidrag'),
    ('DEL', CAPABILITY, 'Beräkning av bidrag'),
    ('LÖSNING', SOLUTION, 'Ansökningshandläggningen'),
]
EXPECTED = {
    'a': (BOXES, WHOLE),
    'b': (BOXES + [('MINDRE LÖSNING', SOLUTION, 'Beräkningstjänsten')],
          WHOLE + ['Beräkningstjänsten --[ingår i]--> Ansökningshandläggningen',
                   'Beräkningstjänsten --[realiserar]--> Beräkning av bidrag']),
}

failures = []


def fail(message):
    failures.append(message)


def plain(value):
    return re.sub(r'\s+', ' ', html.unescape(re.sub(r'<[^>]+>', ' ', value or ''))).strip()


def concept_file(concept_id):
    files = glob.glob(f'concepts/{concept_id} *.md')
    return open(files[0], encoding='utf-8').read() if len(files) == 1 else None


def front_matter(text):
    return text.split('\n---\n', 1)[0]


def term_of(concept_id):
    text = concept_file(concept_id)
    return re.search(r'^term: (.+)$', text, re.M).group(1).strip() if text else None


def store_relation(source_id, label, target_id):
    """Raden i lagret, 'Från (id) text Till (id)', om begreppets fil har relationen under associative:, annars None."""
    text = concept_file(source_id)
    if text is None:
        return None
    pattern = r"- concept: ['\"]\[\[" + target_id + r" [^\]]+\]\]['\"]\n\s+label: " + re.escape(label) + r'\n'
    if not re.search(pattern, front_matter(text) + '\n'):
        return None
    return f'{term_of(source_id)} ({source_id}) {label} {term_of(target_id)} ({target_id})'


def relation_type(type_id, term):
    text = concept_file(type_id)
    return bool(text) and bool(re.search(r'^kind: relation-type$', text, re.M)) and term_of(type_id) == term


def texts(cells, parent, size):
    return ' '.join(plain(c.get('value')) for c in cells.values()
                    if c.get('parent') == parent and f'fontSize={size};' in (c.get('style') or ''))


def group_of(cells, box_id):
    return box_id if cells[box_id].get('style') == 'group' else cells[box_id].get('parent')


def main():
    settings = open('settings.yaml', encoding='utf-8').read()
    drawings = re.search(r'^drawings:\n((?:\s+- .+\n)+)', settings, re.M)
    if not drawings or f'- {FOLDER}\n' not in drawings.group(1):
        fail(f'settings.yaml: {FOLDER} står inte under drawings:')
    try:
        content = ET.parse(DRAWING).getroot().attrib['content']
    except (OSError, KeyError) as error:
        fail(f'{DRAWING}: går inte att läsa som redigerbar ritning ({error.__class__.__name__})')
        return
    cells = {c.get('id'): c for c in ET.fromstring(content).iter('mxCell')}
    example = open(EXAMPLE, encoding='utf-8').read()
    legend = ' '.join(plain(c.get('value')) for i, c in cells.items() if i.startswith('legend-'))

    boxes = {state: [] for state in EXPECTED}
    arrows = {state: [] for state in EXPECTED}
    shown = {state: [] for state in EXPECTED}
    for cell_id, cell in cells.items():
        if cell.get('style') != 'group':
            continue
        state = cell_id.split('-')[0]
        caption = plain(cells[f'cap-{cell_id}'].get('value')) if f'cap-{cell_id}' in cells else ''
        box = (caption, texts(cells, cell_id, 7), texts(cells, cell_id, 12))
        if state not in boxes:
            fail(f'rutan "{box[2]}" hör inte till något läge')
            continue
        boxes[state].append(box)
        if box[2] not in example:
            fail(f'rutan "{box[2]}" står inte i exemplet')

    for cell_id, cell in cells.items():
        if not cell.get('edge') or cell_id.startswith('legend-'):
            continue  # ingen pil, eller teckenförklaringens exempelpil
        if cells.get(cell.get('parent'), cell).get('style') == 'group':
            continue  # linjen under namnet i en ruta
        if not (cell.get('source') and cell.get('target')):
            fail(f'pilen "{cell_id}" har en lös ände')
            continue
        source, target = group_of(cells, cell.get('source')), group_of(cells, cell.get('target'))
        state = source.split('-')[0]
        names = texts(cells, source, 12), texts(cells, target, 12)
        kinds = texts(cells, source, 7), texts(cells, target, 7)
        label = ' '.join(plain(c.get('value')) for c in cells.values() if c.get('parent') == cell_id)
        line = f'{names[0]} --[{label}]--> {names[1]}'
        if state not in arrows or target.split('-')[0] != state:
            fail(f'pilen {line} går mellan två lägen')
            continue
        arrows[state].append(line)
        if label not in RELATION_OF:
            fail(f'pilen {line} har en text som inte hör till en relation i lagret')
            continue
        from_kind, to_kind, carrier, rel_type = RELATION_OF[label]
        if kinds != (from_kind, to_kind):
            fail(f'pilen {line} går från {kinds[0]} till {kinds[1]}, inte från {from_kind} till {to_kind}')
        relation = store_relation(*carrier)
        if relation is None:
            fail(f'pilen {line}: concepts/ har inte relationen {carrier[0]} {carrier[1]} {carrier[2]} under associative:')
            continue
        if rel_type and not relation_type(*rel_type):
            fail(f'pilen {line}: relationstypen {rel_type[1]} ({rel_type[0]}) finns inte i concepts/')
            continue
        if label not in legend or (rel_type and f'{rel_type[1]} ({rel_type[0]})' not in legend):
            fail(f'pilen {line}: teckenförklaringen nämner inte pilens text eller dess relationstyp')
        of_type = f', relationstyp {rel_type[1]} ({rel_type[0]})' if rel_type else ''
        shown[state].append(f'{line}   i lagret: {relation}{of_type}')

    for state, (expected_boxes, expected_arrows) in EXPECTED.items():
        if sorted(boxes[state]) != sorted(expected_boxes):
            fail(f'läge {state}: rutorna är {sorted(boxes[state])}, inte {sorted(expected_boxes)}')
        if sorted(arrows[state]) != sorted(expected_arrows):
            fail(f'läge {state}: pilarna är {sorted(arrows[state])}, inte {sorted(expected_arrows)}')
        print(f'Läge {state}: {plain(cells[f"head-{state}"].get("value"))}')
        print(f'Rutor: {len(boxes[state])}')
        for caption, kind, name in sorted(boxes[state], key=lambda b: (b[1], b[0], b[2])):
            print(f'  {caption}: {name}, {kind}')
        print(f'Pilar: {len(shown[state])}')
        for line in sorted(shown[state]):
            print(f'  {line}')


main()
if failures:
    print('FALLER:')
    for failure in failures:
        print(f'- {failure}')
    sys.exit(1)
print('HÅLLER: varje pil har en relation i lagret, och båda lägena har rutorna och pilarna ärendet säger.')
