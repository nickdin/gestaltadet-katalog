"""issue-273-ritning.py: prov för ärende #273, kört från lagrets rot.

Läser begreppsmodellen över Produkt (C-014) i layout/Arkitektur och skriver ut varje ruta och varje pil.
Varje pil skrivs som 'Från (id) --[text]--> Till (id)' följt av raden i lagret som pilen är en förekomst av.
Pilens slag läses ur dess stil, och slaget avgör var i lagret relationen ska stå:

- association: raden under associative: i från-begreppets fil, med pilens text,
- har (romb utan fyllning vid helheten): raden under associative: i helhetens fil, med pilens text,
- består av (fylld romb vid helheten): partitive: i delens fil pekar på helheten,
- är en typ av (ofylld triangel vid det allmänna): generic: i det specifika begreppets fil pekar på det allmänna.

Provet faller (slutkod 1) om

- ritningen saknas, eller dess mapp inte står under drawings: i settings.yaml,
- en ruta bär ett id och en term som inte hör ihop i concepts/,
- en pil har en lös ände eller saknar sin relation i lagret,
- en pil utan pilspets saknar triangeln för läsriktningen, eller triangeln pekar bort från rutan pilen går till,
- ritningen har andra rutor eller andra pilar än ärendet säger, tabellerna BOXES och ARROWS,
- teckenförklaringen saknar ett av de fyra slagen, eller en rads exempelpil ritar ett annat slag än raden säger,
- en ruta eller en pil är ritad två gånger,
- ingen cell har texten C-014, som publiceringen läser för att länka ritningen från begreppets sida.
"""
import glob
import html
import re
import sys
import xml.etree.ElementTree as ET

FOLDER = 'layout/Arkitektur'
DRAWING = f'{FOLDER}/Produkt begreppsmodell.drawio.svg'

# Rutorna ärendet räknar upp: id -> term.
BOXES = {
    'C-014': 'Produkt', 'C-055': 'Lösning', 'C-069': 'Verksamhetsförmåga', 'C-073': 'Aktör',
    'C-084': 'Överenskommelse', 'C-159': 'Verksamhetsobjekt', 'C-191': 'Vara', 'C-148': 'Värdeerbjudande',
    'C-145': 'Målgrupp', 'C-146': 'Behov', 'C-195': 'Värde', 'C-190': 'Värdeström',
    'C-173': 'Verksamhetsprodukt', 'C-174': 'Leveransprodukt', 'C-221': 'Bedömningsunderlag',
    'C-118': 'Intern produkt', 'C-119': 'Extern produkt',
    'C-127': 'Verksamhetstjänst', 'C-075': 'Tjänst',  # tillagda i ärende #274
    'C-157': 'Verksamhetsbeteende',  # tillagd i ärende #275
}

# Pilarna ärendet räknar upp: (slag, från, text, till). För 'har' och 'består av' är från helheten och till delen;
# för 'är en typ av' är från det specifika och till det allmänna.
ARROWS = {
    ('association', 'C-014', 'erbjuds av', 'C-055'),
    ('association', 'C-055', 'realiserar', 'C-069'),
    ('association', 'C-014', 'levereras till', 'C-073'),
    ('association', 'C-014', 'regleras av', 'C-084'),
    ('association', 'C-084', 'ingås med', 'C-073'),
    ('har', 'C-014', 'aggregerar', 'C-159'),
    ('är en typ av', 'C-191', '', 'C-159'),
    ('har', 'C-014', 'aggregerar', 'C-127'),  # ärende #274; pilen Vara ingår i Produkt togs bort där
    ('är en typ av', 'C-127', '', 'C-075'),  # ärende #274
    ('association', 'C-127', 'realiseras av', 'C-157'),  # ärende #275
    ('association', 'C-157', 'skapar', 'C-159'),  # ärende #277
    ('association', 'C-014', 'kan bestå av', 'C-014'),
    ('association', 'C-148', 'bygger på', 'C-014'),
    ('association', 'C-148', 'riktas till', 'C-145'),
    ('association', 'C-148', 'riktas till', 'C-073'),
    ('association', 'C-148', 'möter', 'C-146'),
    ('association', 'C-145', 'har', 'C-146'),
    ('består av', 'C-148', 'består av', 'C-195'),
    ('association', 'C-195', 'realiseras av', 'C-190'),
    ('association', 'C-190', 'realiserar', 'C-148'),
    ('association', 'C-190', 'använder', 'C-069'),
    ('är en typ av', 'C-173', '', 'C-014'),
    ('är en typ av', 'C-174', '', 'C-014'),
    ('är en typ av', 'C-221', '', 'C-014'),
    ('är en typ av', 'C-118', '', 'C-014'),
    ('är en typ av', 'C-119', '', 'C-014'),
}

# Teckenförklaringens rader -> slaget som rutans symbol ska rita.
LEGEND = {'Är en typ av': 'är en typ av', 'Består av - delen följer helheten': 'består av',
          'Har - delen är självständig': 'har', 'Association - läses åt triangelns håll': 'association'}

failures = []


def fail(message):
    failures.append(message)


def plain(value):
    return re.sub(r'\s+', ' ', html.unescape(re.sub(r'<[^>]+>', ' ', value or ''))).strip()


def front_matter(concept_id):
    files = glob.glob(f'concepts/{concept_id} *.md')
    if len(files) != 1:
        return None
    return open(files[0], encoding='utf-8').read().split('\n---\n', 1)[0] + '\n'


def term_of(concept_id):
    text = front_matter(concept_id)
    found = text and re.search(r'^term: (.+)$', text, re.M)
    return found.group(1).strip() if found else None


def link(target_id):
    return r"['\"]\[\[" + target_id + r" [^\]]+\]\]['\"]"


def kind_of(style):
    if 'endArrow=block' in style and 'endFill=0' in style:
        return 'är en typ av'
    if 'startArrow=diamondThin' in style:
        return 'består av' if 'startFill=1' in style else 'har'
    return 'association'


def store_line(kind, source, label, target):
    """Raden i lagret som pilen är en förekomst av, eller None när lagret inte har den."""
    source_name, target_name = f'{term_of(source)} ({source})', f'{term_of(target)} ({target})'
    if kind == 'är en typ av':
        if re.search(r'^generic: ' + link(target) + r'$', front_matter(source) or '', re.M):
            return f'{source_name} generic: {target_name}'
        return None
    if kind == 'består av':
        if re.search(r'^partitive: ' + link(source) + r'$', front_matter(target) or '', re.M):
            return f'{target_name} partitive: {source_name}'
        return None
    pattern = r'- concept: ' + link(target) + r'\n\s+label: ' + re.escape(label) + r'\n'
    if re.search(pattern, front_matter(source) or ''):
        return f'{source_name} {label} {target_name}'
    return None


def reading_fault(triangles, source, target):
    """Vad som är fel med triangeln som visar läsriktningen, eller None.

    En pil utan pilspets läses åt triangelns håll. Triangeln ska därför peka från från-rutan mot till-rutan:
    ▶ när till-rutan ligger till höger, ◀ till vänster, ▼ nedanför och ▲ ovanför. Varje pil i ritningen går
    hela vägen åt samma håll, så rutornas mittpunkter räcker för att avgöra det. En pil från en ruta till samma
    ruta har ingen riktning att pröva, men ska ändå ha en triangel.
    """
    if len(triangles) != 1:
        return f'texten har {len(triangles)} trianglar för läsriktningen, inte en'
    if source == target:
        return None
    dx, dy = target[0] - source[0], target[1] - source[1]
    agrees = {'▶': dx > 0, '◀': dx < 0, '▼': dy > 0, '▲': dy < 0}[triangles[0]]
    return None if agrees else f'triangeln {triangles[0]} pekar bort från rutan pilen går till'


def legend_fault(cells, row, kind):
    """Vad som är fel med teckenförklaringens rad, eller None.

    Raden är en text och en kort exempelpil på samma höjd. Exempelpilen ska rita det slag raden namnger.
    """
    texts = [c for i, c in cells.items() if i.startswith('leg') and plain(c.get('value')) == row]
    if len(texts) != 1:
        return f'raden "{row}" finns {len(texts)} gånger, inte en'
    box = texts[0].find('mxGeometry')
    top, bottom = float(box.get('y')), float(box.get('y')) + float(box.get('height'))
    glyphs = [c for i, c in cells.items() if i.startswith('leg') and c.get('edge')
              and any(p.get('as') == 'sourcePoint' and top <= float(p.get('y')) <= bottom
                      for p in c.find('mxGeometry').iter('mxPoint'))]
    if len(glyphs) != 1:
        return f'raden "{row}" har {len(glyphs)} exempelpilar, inte en'
    drawn = kind_of(glyphs[0].get('style') or '')
    return None if drawn == kind else f'raden "{row}" ritar slaget {drawn}, inte {kind}'


def main():
    settings = open('settings.yaml', encoding='utf-8').read()
    drawings = re.search(r'^drawings:\n((?:\s+- .+\n)+)', settings, re.M)
    if not drawings or f'- {FOLDER}\n' not in drawings.group(1):
        fail(f'settings.yaml: {FOLDER} står inte under drawings:')
    try:
        content = ET.parse(DRAWING).getroot().attrib['content']
    except (OSError, KeyError, ET.ParseError) as error:
        fail(f'{DRAWING}: går inte att läsa som redigerbar ritning ({error.__class__.__name__})')
        return
    cells = {c.get('id'): c for c in ET.fromstring(content).iter('mxCell')}

    def children(parent):
        return [c for c in cells.values() if c.get('parent') == parent]

    def size(cell):
        found = re.search(r'fontSize=([\d.]+);', cell.get('style') or '')
        return found and found.group(1)

    group_id = {}  # rutans grupp -> begreppets id
    boxes = {}
    drawn_boxes = []  # varje ritad ruta, så att en ruta som ritats två gånger syns
    for cell_id, cell in cells.items():
        if cell.get('style') != 'group':
            continue
        ids = [plain(c.get('value')) for c in children(cell_id) if size(c) == '7']
        terms = [plain(c.get('value')) for c in children(cell_id) if size(c) == '12']
        if len(ids) != 1 or len(terms) != 1:
            fail(f'rutan {cell_id} har inte exakt ett id och en term: {ids} {terms}')
            continue
        if term_of(ids[0]) != terms[0]:
            fail(f'rutan {ids[0]} heter "{terms[0]}", men concepts/ säger "{term_of(ids[0])}"')
        group_id[cell_id] = ids[0]
        boxes[ids[0]] = terms[0]
        drawn_boxes.append(ids[0])

    def centre(group):
        geometry = cells[group].find('mxGeometry')
        return (float(geometry.get('x', 0)) + float(geometry.get('width')) / 2,
                float(geometry.get('y', 0)) + float(geometry.get('height')) / 2)

    def group_of(cell_id):
        cell = cells[cell_id]
        return cell_id if cell.get('style') == 'group' else cell.get('parent')

    arrows = []
    shown = []
    for cell_id, cell in cells.items():
        if not cell.get('edge') or cell_id.startswith('leg'):
            continue  # ingen pil, eller teckenförklaringens exempelpil
        if cells.get(cell.get('parent'), cell).get('style') == 'group':
            continue  # linjen under termen i en ruta
        if not (cell.get('source') and cell.get('target')):
            fail(f'pilen {cell_id} har en lös ände')
            continue
        source, target = group_id.get(group_of(cell.get('source'))), group_id.get(group_of(cell.get('target')))
        kind = kind_of(cell.get('style') or '')
        label = ' '.join(plain(c.get('value')) for c in children(cell_id))
        triangles = re.findall(r'[▶◀▲▼]', label)
        label = re.sub(r'[▶◀▲▼]', '', label).strip().lower()
        if kind == 'är en typ av':
            label = ''  # en typ av-pil bär ingen egen relationstext; flera pilar delar en etikett på stammen
        line = f'{boxes.get(source)} ({source}) --[{kind}: {label}]--> {boxes.get(target)} ({target})'
        if kind != 'är en typ av':
            reading = reading_fault(triangles, centre(group_of(cell.get('source'))), centre(group_of(cell.get('target'))))
            if reading:
                fail(f'pilen {line}: {reading}')
        arrows.append((kind, source, label, target))
        relation = store_line(kind, source, label, target)
        if relation is None:
            fail(f'pilen {line} har ingen relation i lagret')
            continue
        shown.append(f'{line}   i lagret: {relation}')

    twice = sorted(i for i in set(drawn_boxes) if drawn_boxes.count(i) > 1)
    if boxes != BOXES or twice:
        fail(f'rutorna skiljer sig från ärendet: saknas {sorted(set(BOXES) - set(boxes))}, '
             f'extra {sorted(set(boxes) - set(BOXES))}, ritade två gånger {twice}')
    twice = sorted(a for a in set(arrows) if arrows.count(a) > 1)
    if set(arrows) != ARROWS or twice:
        fail(f'pilarna skiljer sig från ärendet: saknas {sorted(ARROWS - set(arrows))}, '
             f'extra {sorted(set(arrows) - ARROWS)}, ritade två gånger {twice}')
    for row, kind in LEGEND.items():
        fault = legend_fault(cells, row, kind)
        if fault:
            fail(f'teckenförklaringen: {fault}')
    if not any(plain(c.get('value')) == 'C-014' for c in cells.values()):
        fail('ingen cell har texten C-014, så sidan för Produkt (C-014) länkar inte till ritningen')

    print(f'Rutor: {len(boxes)}')
    for concept_id, term in sorted(boxes.items()):
        print(f'  {term} ({concept_id})')
    print(f'Pilar: {len(shown)}')
    for line in sorted(shown):
        print(f'  {line}')


main()
if failures:
    print('FALLER:')
    for failure in failures:
        print(f'- {failure}')
    sys.exit(1)
print('HÅLLER: varje pil har en relation i lagret, och ritningen har de rutor och pilar ärendet säger.')
