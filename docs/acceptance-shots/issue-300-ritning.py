"""issue-300-ritning.py: prov för ärendena #240, #241, #300 och #301, kört från lagrets rot.

Bygger på issue-240-ritning.py, som står kvar som det daterade provet för #240 och #241.

Läser ritningen över Bidragsprövning i layout/Exempel och skriver ut varje ruta och varje pil.
Varje pil skrivs som 'från --[text]--> till', följd av pilens form i den inbäddade ritningen,
pilens form i bilden som sajten visar, och relationen i lagret som pilen är en förekomst av.

Provet faller (slutkod 1) om

- ritningen saknas, inte är giltig XML eller saknar cellen head-a eller head-b,
- en pil har en lös ände, saknar text eller har en text som tabellen RELATION_OF inte känner,
- en pil går mellan andra slags rutor eller åt annat håll än relationen i lagret,
- pilens form i den inbäddade ritningen inte är den som relationen kräver: fylld romb vid
  helheten (startArrow, startFill=1) för består av (C-062), annars öppen pilspets vid målet,
- pilens form i bilden inte är densamma: rombens fyllning, rombens ände och pilspetsens ände
  läses ur bildens former, inte ur den inbäddade ritningen, och en sluten form med fyra hörn är
  en romb bara när hörnen bildar ett parallellogram (en fylld pilspets är ingen romb),
- relationen inte står under associative: i begreppets fil,
- en relationstyp inte har en läst källa: för består av (C-062) meningen i anmärkningen i
  Verksamhetsförmåga (C-069), för realiseras av (C-094) beslut 27, som står på en egen rad
  "i beslut 27:" och inte på raden "i lagret:",
- teckenförklaringen inte nämner en pils text eller dess relationstyp,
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
DIAMONDS = ('diamond', 'diamondThin')
PARALLELOGRAM = 0.5  # största skillnad i bildens enheter mellan de två diagonalernas mittpunkter hos en romb
NEAR = 25  # största avstånd i bildens enheter mellan en pilspets och rutan den sitter vid

# Pilens text -> slaget pilen går från och till, begreppet som bär relationen i lagret (från, text, till),
# relationstypen när det finns en (id, term), och pilens form: sorten och änden den sitter i.
RELATION_OF = {
    'består av': (CAPABILITY, CAPABILITY, ('C-069', 'kan bestå av', 'C-069'), ('C-062', 'består av'),
                  ('fylld romb', 'källan')),
    'realiserar': (SOLUTION, CAPABILITY, ('C-055', 'realiserar', 'C-069'), ('C-094', 'realiseras av'),
                   ('öppen pilspets', 'målet')),
    'ingår i': (SOLUTION, SOLUTION, ('C-055', 'kan ingå i', 'C-055'), None,
                ('öppen pilspets', 'målet')),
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
    found = re.search(r'^term: (.+)$', text, re.M) if text else None
    return found.group(1).strip() if found else None


def named(concept_id):
    """Begreppet som 'term (id)', så att inget id står utan sin term."""
    return f'{term_of(concept_id) or "okänt begrepp"} ({concept_id})'


def store_relation(source_id, label, target_id):
    """Raden i lagret, 'Från (id) text Till (id)', om begreppets fil har relationen under associative:, annars None."""
    text = concept_file(source_id)
    if text is None:
        return None
    pattern = r"- concept: ['\"]\[\[" + target_id + r" [^\]]+\]\]['\"]\n\s+label: " + re.escape(label) + r'\n'
    if not re.search(pattern, front_matter(text) + '\n'):
        return None
    return f'{named(source_id)} {label} {named(target_id)}'


def relation_type_exists(type_id, term):
    text = concept_file(type_id)
    return bool(text) and bool(re.search(r'^kind: relation-type$', text, re.M)) and term_of(type_id) == term


def sentences(text):
    return [' '.join(s.split()) for s in re.split(r'(?<=[.!?])\s+', text) if s.strip()]


def with_terms(sentence):
    """Meningen utan märkning, med termen vid varje id: '[[C-062 består av]]' och '`C-094`' blir 'består av (C-062)'."""
    sentence = re.sub(r'\[\[(C-\d+) ([^\]|]+)\]\]', r'\2 (\1)', sentence)
    def one(found):
        concept_id = found.group(1)
        # '… realiseras av (`C-094`)' säger termen redan; där räcker id:t.
        return f'({concept_id})' if sentence[:found.start()].endswith(f'{term_of(concept_id)} ') else named(concept_id)
    return re.sub(r'\(?`(C-\d+)`\)?', one, sentence)


def type_source(type_id):
    """Där provet läser relationstypen: (källans namn, den lästa meningen), eller (källans namn, None) om den inte säger det.

    Typen får stå på en rad bara när provet har läst den här. Lagrets begreppsfiler binder
    Lösning (C-055) 'realiserar' inte till någon typ, så för realiseras av (C-094) är källan beslut 27.
    """
    if type_id == 'C-062':
        source = f'anmärkningen i {named("C-069")}'
        text = concept_file('C-069') or ''
        remark = re.search(r'^## Anmärkning\n(.*?)(?=^## |\Z)', text, re.M | re.S)
        for sentence in sentences(remark.group(1) if remark else ''):
            if f'[[C-062 {term_of("C-062")}]]' in sentence and 'bestå av' in sentence:
                return source, sentence
        return source, None
    if type_id == 'C-094':
        files = glob.glob('docs/adr/0027-*.md')
        source = 'beslut 27'
        text = open(files[0], encoding='utf-8').read() if len(files) == 1 else ''
        for line in text.splitlines():
            if 'CapabilityImplementation är Lösning (`C-055`)' in line:
                for sentence in sentences(line):
                    if 'implements är realiseras av (`C-094`)' in sentence:
                        return source, sentence
        return source, None
    return None, None


def texts(cells, parent, size):
    return ' '.join(plain(c.get('value')) for c in cells.values()
                    if c.get('parent') == parent and f'fontSize={size};' in (c.get('style') or ''))


def group_of(cells, box_id):
    return box_id if cells[box_id].get('style') == 'group' else cells[box_id].get('parent')


def style_of(cell):
    pairs = [part.split('=', 1) for part in (cell.get('style') or '').split(';') if '=' in part]
    return dict(pairs)


def shapes_of(picture, cell_id):
    """Formerna som bilden ritar för en cell: texten mellan cellens <g> och nästa cells."""
    start = picture.find(f'data-cell-id="{cell_id}"')
    if start < 0:
        return None
    end = picture.find('data-cell-id="', start + 1)
    return picture[start:end if end > 0 else len(picture)]


def numbers(text):
    return [float(n) for n in re.findall(r'-?\d+(?:\.\d+)?', text)]


def distance_to_box(picture, cell_id, x, y):
    """Avståndet från punkten till rutan som bilden ritar för cellen, eller None om bilden inte har rutan."""
    rect = re.search(r'<rect[^>]*>', shapes_of(picture, cell_id) or '')
    if not rect:
        return None
    get = lambda name: float(re.search(rf'\b{name}="([-\d.]+)"', rect.group(0)).group(1))
    left, top, width, height = get('x'), get('y'), get('width'), get('height')
    dx = max(left - x, 0, x - (left + width))
    dy = max(top - y, 0, y - (top + height))
    return (dx ** 2 + dy ** 2) ** 0.5


def heads_in_picture(picture, cell_id):
    """Pilspetsarna som bilden ritar för pilen: (sort, fylld, mitt) per form som markören ritar.

    Linjen har pointer-events="stroke" och markörerna "all". En sluten form med fyra hörn är en romb
    bara när den är ett parallellogram: mitten av de två hörnen på linjen är också mitten av de två
    hörnen vid sidan. En fylld pilspets av sorten classic har också fyra hörn, men dess inskärning
    ligger mellan spetsen och de bakre hörnen, så hörnen bildar inget parallellogram och formen blir
    en fylld pilspets. En öppen form med tre punkter är en öppen pilspets, och dess spets är den
    mittersta punkten. Rombens mitt är medelvärdet av hörnen; pilspetsens spets är dess mittpunkt.
    """
    heads = []
    for d, rest in re.findall(r'<path d="([^"]+)"([^>]*)>', shapes_of(picture, cell_id) or ''):
        if 'pointer-events="all"' not in rest:
            continue
        points = numbers(d)
        fill = re.search(r'\bfill="([^"]*)"', rest)
        stroke = re.search(r'\bstroke="([^"]*)"', rest)
        fill, stroke = (fill.group(1) if fill else 'saknas'), (stroke.group(1) if stroke else 'saknas')
        if d.strip().endswith('Z') and len(points) == 8:
            centre = (sum(points[0::2]) / 4, sum(points[1::2]) / 4)
            across = (points[0] + points[4] - points[2] - points[6], points[1] + points[5] - points[3] - points[7])
            is_diamond = abs(across[0]) < PARALLELOGRAM and abs(across[1]) < PARALLELOGRAM
            heads.append(('romb' if is_diamond else 'fylld pilspets', fill == stroke, centre))
        elif not d.strip().endswith('Z') and len(points) == 6 and fill == 'none':
            heads.append(('öppen pilspets', False, (points[2], points[3])))
        else:
            heads.append(('annan form', False, (points[0], points[1]) if points else (0.0, 0.0)))
    return heads


def check_embedded_form(line, style, form):
    """Pilens form i den inbäddade ritningen: stilen läses, inte rutorna eller texten. Ger en rad till utskriften."""
    start, end = style.get('startArrow', 'none'), style.get('endArrow', 'saknas')
    fill = style.get('startFill', 'saknas')
    described = f'startArrow={start}, startFill={fill}, endArrow={end}'
    if form[0] == 'fylld romb':
        if start not in DIAMONDS:
            fail(f'pilen {line}: stilen har ingen romb vid källan ({described})')
        elif fill != '1':
            fail(f'pilen {line}: rombens fyllning är startFill={fill}, och en ofylld romb betyder aggregerar (C-100), inte består av (C-062) ({described})')
        if end != 'none':
            fail(f'pilen {line}: pilen ska sakna pilspets vid målet men har endArrow={end} ({described})')
    else:
        if end != 'open':
            fail(f'pilen {line}: stilen har ingen öppen pilspets vid målet ({described})')
        if start != 'none':
            fail(f'pilen {line}: pilen ska sakna form vid källan men har startArrow={start} ({described})')
    return f'ritningen: {described}'


def check_picture_form(line, picture, cell, form, ends):
    """Pilens form i bilden: sorten, fyllningen och änden läses ur bildens former. Ger en rad till utskriften."""
    heads = heads_in_picture(picture, cell.get('id'))
    if len(heads) != 1:
        fail(f'pilen {line}: bilden har {len(heads)} pilspetsar vid pilen, inte en')
        return f'bilden: {len(heads)} pilspetsar'
    kind, filled, (x, y) = heads[0]
    distances = {name: distance_to_box(picture, cell_id, x, y)
                 for name, cell_id in (('källan', cell.get('source')), ('målet', cell.get('target')))}
    if None in distances.values():
        fail(f'pilen {line}: bilden har inte rutan vid pilens ände')
        return f'bilden: {kind}'
    nearest = min(distances, key=distances.get)
    described = f'{"fylld " if kind == "romb" and filled else "ofylld " if kind == "romb" else ""}{kind} vid {ends[nearest]}'
    wanted_kind = 'romb' if form[0] == 'fylld romb' else 'öppen pilspets'
    if kind != wanted_kind:
        fail(f'pilen {line}: bilden har en {kind}, men relationen kräver en {form[0]}')
    elif kind == 'romb' and not filled:
        fail(f'pilen {line}: rombens fyllning i bilden är inte fylld, och en ofylld romb betyder aggregerar (C-100), inte består av (C-062)')
    if nearest != form[1] or distances[nearest] > NEAR:
        fail(f'pilen {line}: bilden har en {kind} vid {ends[nearest]} ({distances[nearest]:.0f} från rutan), '
             f'men den ska sitta vid {ends[form[1]]}')
    return f'bilden: {described}'


def main():
    settings = open('settings.yaml', encoding='utf-8').read()
    drawings = re.search(r'^drawings:\n((?:\s+- .+\n)+)', settings, re.M)
    if not drawings or f'- {FOLDER}\n' not in drawings.group(1):
        fail(f'settings.yaml: {FOLDER} står inte under drawings:')
    try:
        text = open(DRAWING, encoding='utf-8').read()
        content = ET.fromstring(text).attrib['content']
        cells = {c.get('id'): c for c in ET.fromstring(content).iter('mxCell')}
    except (OSError, KeyError, ET.ParseError, UnicodeDecodeError) as error:
        fail(f'{DRAWING}: går inte att läsa som redigerbar ritning ({error.__class__.__name__})')
        return
    for state in EXPECTED:
        if f'head-{state}' not in cells:
            fail(f'{DRAWING}: saknar cellen head-{state}, rubriken för läge {state}')
    if any(f'head-{state}' not in cells for state in EXPECTED):
        return
    picture = re.sub(r'content="[^"]*"', '', text, count=1)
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
        from_kind, to_kind, carrier, rel_type, form = RELATION_OF[label]
        if kinds != (from_kind, to_kind):
            fail(f'pilen {line} går från {kinds[0]} till {kinds[1]}, inte från {from_kind} till {to_kind}')
        details = [check_embedded_form(line, style_of(cell), form),
                   check_picture_form(line, picture, cell, form, {'källan': names[0], 'målet': names[1]})]
        shown_label = plain(''.join(re.findall(r'<foreignObject.*?</foreignObject>',
                                               shapes_of(picture, next(i for i, c in cells.items() if c.get('parent') == cell_id)) or '', re.S)))
        if shown_label != label:
            fail(f'pilen {line}: pilens text i bilden är "{shown_label}", inte "{label}"')
        relation = store_relation(*carrier)
        if relation is None:
            fail(f'pilen {line}: concepts/ har inte relationen {named(carrier[0])} {carrier[1]} {named(carrier[2])} under associative:')
            continue
        of_type, from_decision = '', None
        if rel_type:
            type_name = f'{rel_type[1]} ({rel_type[0]})'
            if not relation_type_exists(*rel_type):
                fail(f'pilen {line}: relationstypen {type_name} finns inte i concepts/')
                continue
            where, sentence = type_source(rel_type[0])
            if sentence is None:
                fail(f'pilen {line}: {where} säger inte att relationstypen är {type_name}, så provet påstår ingen typ')
                continue
            if label not in legend or type_name not in legend:
                fail(f'pilen {line}: teckenförklaringen nämner inte pilens text eller dess relationstyp')
            if where.startswith('beslut'):
                # Typen är inte läst i ett begrepps fil, så raden "i lagret" skriver den inte.
                from_decision = f'i {where}: relationstyp {type_name}: "{with_terms(sentence)}"'
            else:
                of_type = f'; relationstyp {type_name}, läst i {where}: "{with_terms(sentence)}"'
        elif label not in legend:
            fail(f'pilen {line}: teckenförklaringen nämner inte pilens text')
        shown[state].append((line, details + [f'i lagret: {relation}{of_type}'] + ([from_decision] if from_decision else [])))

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
        for line, details in sorted(shown[state]):
            print(f'  {line}')
            for detail in details:
                print(f'    {detail}')


main()
if failures:
    print('FALLER:')
    for failure in failures:
        print(f'- {failure}')
    sys.exit(1)
print('HÅLLER: varje pil har rätt form i ritningen och i bilden, en relation i lagret och bara de relationstyper provet har läst, '
      'och båda lägena har rutorna och pilarna ärendet säger.')
