"""Prov för ärende #160: ritningarna Styrobjekt begreppsmodell och Styrning flöde visar en sorts
verksamhetsdomän, och portföljen sitter i Verksamhetsdomän (C-008) och i Verksamhet (C-007).

Körs från katalogens rot: python3 docs/acceptance-shots/issue-160-domaner.py [rot]
Utan argument provas katalogen där kommandot körs. Med argument provas en kopia i mappen rot.

Provet svarar på sex frågor och slutar med slutkod 0 bara om alla håller.

1. Finns varje ruta i Styrobjekt begreppsmodell som begrepp i lagret? En ruta med ett id som
   står i retired-ids.yaml, som Utvecklingsdomän (C-009) och Produktionsdomän (C-010), faller.
2. Har varje pil mellan två rutor en relation i lagret, och varje relation i lagret mellan två
   rutor en pil? Varje ruta ska också ha minst en pil. Produkt (C-014) faller här: lagret har
   ingen relation mellan Produkt och Portfölj (C-011) längre.
3. Är de två pilarna till Portfölj (C-011) ritade som består av? Romben ska vara fylld och sitta
   vid helheten, Verksamhetsdomän (C-008) respektive Verksamhet (C-007). Antalet vid Portfölj
   ska vara 1, och pilens text BESTÅR AV.
4. Säger rutan Utvecklingsstyrning (C-043) i Styrning flöde det definitionen säger? Raden ska
   vara "styrobjekt: verksamhetsdomänen, sedd från utformningen". Lagret ska avgränsa
   Utvecklingsstyrning med Verksamhetsdomän (C-008), och definitionen ska bära orden.
5. Är resten av de två ritningarna orört? Varje cell jämförs hel med samma cell på basen BASE.
   Bara de celler ärendet räknar upp får vara borta, ändrade eller nya.
6. Visar bilden det den inbäddade ritningen säger? draw.io exporterar den inbäddade ritningen
   på nytt, och filen ska bli lika med den incheckade byte för byte.
"""
import html
import re
import subprocess
import sys
import tempfile
import xml.etree.ElementTree as ET
from pathlib import Path

HOME = Path('.')
ROOT = Path(sys.argv[1]) if len(sys.argv) > 1 else HOME
BASE = '979f7a8'
MODEL = 'layout/Styrning/Styrobjekt begreppsmodell.drawio.svg'
FLOW = 'layout/Styrning/Styrning flöde.drawio.svg'
PORTFOLIO, DOMAIN, ENTERPRISE, DEVELOPMENT = 'C-011', 'C-008', 'C-007', 'C-043'
FLOW_LINE = 'styrobjekt: verksamhetsdomänen, sedd från utformningen'

# Cellerna ärendet får röra. Allt annat ska vara lika med basen.
MODEL_GONE = {'7', '8', '34', '56', '7-id', '7-def',      # rutan Utvecklingsdomän (C-009)
              '9', '10', '37', '57', '9-id', '9-def',     # rutan Produktionsdomän (C-010)
              '15', '16', '44', '60', '15-id', '15-def',  # rutan Produkt (C-014)
              '69', '20', '70', '21',                     # de två pilarna är en typ av
              '73', '29', '24'}                           # pilen Portfölj består av Produkt
MODEL_CHANGED = {'71', '27'}                              # pilens början och antalet
MODEL_NEW = {'e-verk-port', 'n-e-verk-port', 'n-e-verk-port-1'}
FLOW_CHANGED = {'5', '6', '33'}                           # rutans höjd och raden i den

errors = []


def fail(message):
    errors.append(message)
    print('  FEL: ' + message)


def plain(value):
    """Cellens text utan märkning, läsriktningens triangel och extra blanksteg."""
    text = html.unescape(re.sub(r'<[^>]+>', ' ', value or ''))
    return ' '.join(re.sub('[▶◀▲▼]', ' ', text).split())


def cells_of(svg_text):
    """Den inbäddade draw.io-ritningens celler: id -> cell."""
    content = ET.fromstring(svg_text).attrib['content']
    return {c.attrib['id']: c for c in ET.fromstring(content).iter('mxCell')}


def whole(cell):
    """Cellen som en rad text, för jämförelse med basen."""
    return ET.tostring(cell, encoding='unicode').strip()


def style(cell):
    return dict(p.split('=', 1) for p in cell.attrib.get('style', '').split(';') if '=' in p)


def boxes(cells):
    """Rutorna: id på rutans form -> begreppets id, läst ur textcellen med C-nnn i samma grupp."""
    found = {}
    for cell in cells.values():
        concept = plain(cell.attrib.get('value'))
        if not re.fullmatch(r'C-\d+', concept):
            continue
        group = cell.attrib['parent']
        shape = next(i for i, c in cells.items()
                     if c.attrib.get('parent') == group and c.attrib.get('vertex') == '1'
                     and 'rounded=1' in c.attrib.get('style', ''))
        found[shape] = concept
    return found


def arrows(cells, shapes):
    """Pilarna mellan två rutor: (id, begrepp vid början, begrepp vid slutet, cell)."""
    return [(i, shapes[c.attrib['source']], shapes[c.attrib['target']], c)
            for i, c in cells.items()
            if c.attrib.get('edge') == '1' and c.attrib.get('source') in shapes and c.attrib.get('target') in shapes]


def labels(cells, arrow_id):
    """Pilens texter: (text, läge), där läget är -1 vid början, 1 vid slutet och 0 på mitten."""
    out = []
    for c in cells.values():
        if c.attrib.get('parent') != arrow_id:
            continue
        geometry = c.find('mxGeometry')
        out.append((plain(c.attrib.get('value')), float(geometry.attrib.get('x', '0'))))
    return out


def front_matter(concept_id):
    paths = list((ROOT / 'concepts').glob(concept_id + ' *.md'))
    if not paths:
        return None, []
    return paths[0], paths[0].read_text(encoding='utf-8').split('---')[1].splitlines()


def relations_in_store(concepts):
    """Lagrets relationer mellan begreppen: (från, till, sort, ord, plats). Från är delen,
    det snävare begreppet eller det begrepp en associerad relation utgår från."""
    found = []
    for concept in sorted(concepts):
        path, lines = front_matter(concept)
        key = None
        for number, line in enumerate(lines, start=1):
            top = re.match(r'^([a-z_]+):', line)
            if top:
                key = top.group(1)
            link = re.search(r'\[\[(C-\d+) ', line)
            if not link or link.group(1) not in concepts or key not in ('partitive', 'generic', 'associative'):
                continue
            word = ''
            if key == 'associative' and number < len(lines):
                word = lines[number].split('label:')[-1].strip()
            found.append((concept, link.group(1), key, word, f'{path.relative_to(ROOT).as_posix()}:{number + 1}'))
    return found


def base_cells(path):
    text = subprocess.run(['git', 'show', f'{BASE}:{path}'], capture_output=True, text=True, check=True).stdout
    return cells_of(text)


def compare_with_base(path, cells, gone, changed, new):
    base = base_cells(path)
    untouched = 0
    for cell_id, cell in base.items():
        if cell_id in gone:
            if cell_id in cells:
                fail(f'cell {cell_id} skulle vara borta men finns kvar')
        elif cell_id not in cells:
            fail(f'cell {cell_id} fanns på basen och är borta')
        elif cell_id in changed:
            if whole(cells[cell_id]) == whole(cell):
                fail(f'cell {cell_id} skulle vara ändrad men är som på basen')
        elif whole(cells[cell_id]) != whole(cell):
            fail(f'cell {cell_id} är ändrad och hör inte till ärendet')
        else:
            untouched += 1
    for cell_id in cells:
        if cell_id not in base and cell_id not in new:
            fail(f'cell {cell_id} är ny och hör inte till ärendet')
    for cell_id in new:
        if cell_id not in cells:
            fail(f'cell {cell_id} skulle vara ny men saknas')
    print(f'  celler på basen {BASE}: {len(base)}, celler nu: {len(cells)}, orörda: {untouched}')


def exported_again(path, text):
    """Exporterar den inbäddade ritningen med draw.io och jämför med filen byte för byte."""
    content = ET.fromstring(text).attrib['content']
    with tempfile.TemporaryDirectory() as folder:
        source, target = Path(folder) / 'ritning.drawio', Path(folder) / 'ritning.svg'
        source.write_text(content, encoding='utf-8')
        subprocess.run(['xvfb-run', '-a', 'drawio', '--no-sandbox', '--disable-gpu', '--password-store=basic', '--export', '--format', 'svg',
                        '--embed-diagram', '--svg-theme', 'light', '--output', str(target), str(source)],
                       capture_output=True, timeout=300)
        if not target.exists():
            fail(f'draw.io exporterade ingen bild ur {path}')
            return
        again = re.sub(r'(<svg xmlns="http://www.w3.org/2000/svg" style=")[^"]*(")',
                       r'\1background: #f5f5f5; background-color: #f5f5f5; color-scheme: light;\2',
                       target.read_text(encoding='utf-8'), count=1)
    if again == text:
        print(f'  {path}: bilden är lika med en ny export, {len(text)} tecken')
    else:
        fail(f'{path}: bilden skiljer sig från en ny export av den inbäddade ritningen')


model_text = (ROOT / MODEL).read_text(encoding='utf-8')
flow_text = (ROOT / FLOW).read_text(encoding='utf-8')
model = cells_of(model_text)
flow = cells_of(flow_text)
shapes = boxes(model)
shown = set(shapes.values())
retired = {line.split(':')[0] for line in (ROOT / 'retired-ids.yaml').read_text(encoding='utf-8').splitlines()}

print('1. Rutorna i Styrobjekt begreppsmodell mot lagret')
print('  rutor: ' + ', '.join(sorted(shown)))
for concept in sorted(shown):
    if concept in retired:
        fail(f'rutan {concept} visar ett begrepp som har utgått (retired-ids.yaml)')
    elif front_matter(concept)[0] is None:
        fail(f'rutan {concept} har inget begrepp i concepts/')

print('2. Pilarna mot lagrets relationer')
drawn = arrows(model, shapes)
stored = relations_in_store(shown - retired)
pairs_drawn = {frozenset((a, b)) for _, a, b, _ in drawn}
pairs_stored = {frozenset((a, b)) for a, b, _, _, _ in stored}
for a, b, kind, word, place in stored:
    print(f'  lagret: {a} -> {b}, {kind} {word}'.rstrip() + f': {place}')
for arrow_id, a, b, _ in drawn:
    texts = ' / '.join(t for t, _ in labels(model, arrow_id))
    print(f'  pil {arrow_id}: {a} - {b}, {texts}')
    if frozenset((a, b)) not in pairs_stored:
        fail(f'pilen {arrow_id} mellan {a} och {b} har ingen relation i lagret')
for a, b, kind, word, place in stored:
    if frozenset((a, b)) not in pairs_drawn:
        fail(f'relationen {a} -> {b} ({kind} {word}) i lagret har ingen pil'.replace(' )', ')'))
for concept in sorted(shown):
    if not any(concept in (a, b) for _, a, b, _ in drawn):
        fail(f'rutan {concept} har ingen pil')

print('3. De två pilarna till Portfölj (C-011)')
for whole_concept in (DOMAIN, ENTERPRISE):
    found = [(i, a, b, c) for i, a, b, c in drawn if {a, b} == {PORTFOLIO, whole_concept}]
    if len(found) != 1:
        fail(f'pilar mellan {whole_concept} och {PORTFOLIO}: {len(found)}, ska vara 1')
        continue
    arrow_id, a, b, cell = found[0]
    st = style(cell)
    at_start = st.get('startArrow', 'none') in ('diamond', 'diamondThin')
    at_end = st.get('endArrow', 'none') in ('diamond', 'diamondThin')
    print(f'  pil {arrow_id}: startArrow={st.get("startArrow", "none")} vid {a}, endArrow={st.get("endArrow", "none")} vid {b}, '
          f'startFill={st.get("startFill")}, endFill={st.get("endFill")}')
    diamond_at = [concept for concept, has in ((a, at_start), (b, at_end)) if has]
    if diamond_at != [whole_concept]:
        fail(f'pilen {arrow_id}: romben sitter vid {diamond_at or "ingen"}, ska sitta bara vid helheten {whole_concept}')
    fill = st.get('startFill') if a == whole_concept else st.get('endFill')
    if fill != '1':
        fail(f'pilen {arrow_id}: romben vid {whole_concept} är inte fylld, och ofylld romb betyder aggregerar')
    part_end = 1.0 if b == PORTFOLIO else -1.0
    texts = labels(model, arrow_id)
    numbers = [t for t, x in texts if x == part_end]
    words = [t for t, x in texts if x not in (1.0, -1.0)]
    print(f'  pil {arrow_id}: antal vid {PORTFOLIO}: {numbers}, text: {words}')
    if numbers != ['1']:
        fail(f'pilen {arrow_id}: antalet vid {PORTFOLIO} är {numbers}, ska vara 1')
    if words != ['BESTÅR AV']:
        fail(f'pilen {arrow_id}: texten är {words}, ska vara BESTÅR AV')

print('4. Rutan Utvecklingsstyrning (C-043) i Styrning flöde')
group = next(c.attrib['parent'] for c in flow.values() if plain(c.attrib.get('value')) == 'Utvecklingsstyrning')
lines = [plain(c.attrib.get('value')) for c in flow.values()
         if c.attrib.get('parent') == group and plain(c.attrib.get('value')) not in ('', 'Utvecklingsstyrning')]
print(f'  raden i rutan: {lines}')
if lines != [FLOW_LINE]:
    fail(f'raden i rutan Utvecklingsstyrning är {lines}, ska vara "{FLOW_LINE}"')
path, front = front_matter(DEVELOPMENT)
definition = next(line for line in front if line.startswith('definition:'))
print(f'  lagret: {definition}')
if 'verksamhetsdomän, sedd från hur dess lösningar utformas' not in definition:
    fail('definitionen av Utvecklingsstyrning (C-043) bär inte orden raden bygger på')
if not any(a == DEVELOPMENT and b == DOMAIN and word == 'avgränsas av'
           for a, b, _, word, _ in relations_in_store({DEVELOPMENT, DOMAIN})):
    fail('lagret avgränsar inte Utvecklingsstyrning (C-043) med Verksamhetsdomän (C-008)')
for word in ('utvecklingsdomän', 'produktionsdomän'):
    for name, cells in ((MODEL, model), (FLOW, flow)):
        hits = [i for i, c in cells.items() if word in plain(c.attrib.get('value')).lower()]
        if hits:
            fail(f'{name}: ordet {word} står kvar i cell {", ".join(hits)}')

print('5. Resten av ritningarna mot basen')
compare_with_base(MODEL, model, MODEL_GONE, MODEL_CHANGED, MODEL_NEW)
compare_with_base(FLOW, flow, set(), FLOW_CHANGED, set())

print('6. Bilden mot den inbäddade ritningen')
exported_again(MODEL, model_text)
exported_again(FLOW, flow_text)

if errors:
    print(f'FALLER: {len(errors)} fel.')
    sys.exit(1)
print('HÅLLER: alla sex frågorna.')
