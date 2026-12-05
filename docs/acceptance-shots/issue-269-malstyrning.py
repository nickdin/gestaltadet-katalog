"""Prov för ärende #269: ritningen Målstyrning begreppsmodell följer lagret om Effekt (C-024).

Körs från lagrets rot:

    python3 docs/acceptance-shots/issue-269-malstyrning.py

Provet läser ritningen layout/Styrning/Målstyrning begreppsmodell.drawio.svg i båda former: den inbyggda
draw.io-modellen (attributet content, det Nicklas redigerar) och bilden (texten som SVG:n visar utan content).
Det jämför med begreppens filer i concepts/ och slutar med slutkod 1 och raden FALLER om något stämmer inte:

1. Pilen från Verksamhetsförändring (C-172) till Effekt (C-024) är ritad som "Är en typ av", alltså med den ihåliga
   triangeln som teckenförklaringen visar, och bär ingen etikett "är en".
2. Rutan Effekt (C-024) visar definitionen ur begreppets fil, ord för ord, i modellen och i bilden, och inte den gamla.
3. Det finns en pil "härleds ur" från Mål (C-017) till Ändamål (C-022).
4. Initiativ (C-012) har en pil för varje av sina relationer i lagret som ritningen visar, med lagrets ord:
   "utvecklar" till Verksamhetsförmåga (C-069) och "prövas mot" till Mål (C-017).
5. Ingen pil är borttagen: varje pil som ritningen hade före ärendet finns kvar med samma id, samma ände och samma
   riktning, utom att pilen mellan Verksamhetsförändring (C-172) och Effekt (C-024) får ändra form.

Rutan och pilarna läses genom omslaget <object> när en cell ligger i ett, eftersom draw.io lägger id och text där.
"""
import html
import glob
import re
import sys
import xml.etree.ElementTree as ET

DRAWING = 'layout/Styrning/Målstyrning begreppsmodell.drawio.svg'
OLD_DEFINITION = 'konsekvens i form av en verkan hos verksamheten eller styrobjektet som följer av valet'

# De femton pilar som ritningen hade före ärendet, med deras ände (källa, mål) som rutornas begrepp.
ARROWS_BEFORE = {
    'e1': ('C-017', 'C-015'), 'e2': ('C-017', 'C-022'), 'e4': ('C-169', 'C-017'),
    'e5': ('C-170', 'C-017'), 'e6': ('C-170', 'C-169'), 'e7': ('C-012', 'C-017'),
    'e8': ('C-011', 'C-012'), 'e9': ('C-012', 'C-069'), 'e10': ('C-171', 'C-012'),
    'e11': ('C-012', 'C-172'), 'e12': ('C-172', 'C-170'), 'e13': ('C-172', 'C-024'),
    'e14': ('C-016', 'C-022'), 'e15': ('C-016', 'C-015'), 'e16': ('C-022', 'C-022'),
}

faults = []


def fault(text):
    faults.append(text)
    print(f'  FEL: {text}')


def plain(markup):
    """A cell's text without markup, without the reading triangles, and with single spaces."""
    text = html.unescape(re.sub(r'<[^>]+>', ' ', markup or ''))
    return ' '.join(re.sub('[▲▼◀▶]', ' ', text).split())


def read_model(path):
    svg = open(path, encoding='utf-8').read()
    content = re.search(r'content="([^"]+)"', svg)
    if not content:
        fault(f'{path} har ingen inbyggd draw.io-modell')
        return None, svg
    model = ET.fromstring(html.unescape(content.group(1)))
    picture = svg.replace(content.group(0), '')
    return model, picture


def cells(model):
    """Every cell as a dict, whether it is an <mxCell> or sits inside an <object> wrapper."""
    found = {}
    for node in model.iter():
        if node.tag == 'object':
            inner = node.find('mxCell')
            if inner is None:
                continue
            attrs = dict(inner.attrib)
            attrs['id'] = node.get('id')
            attrs['value'] = node.get('label', inner.get('value', ''))
            found[attrs['id']] = attrs
        elif node.tag == 'mxCell':
            found[node.get('id')] = dict(node.attrib)
    return found


def concept_of_boxes(all_cells):
    """Map each box's rectangle id to its concept id, read from the small ID text inside the box's group."""
    boxes = {}
    for cid, cell in all_cells.items():
        value = plain(cell.get('value'))
        if re.fullmatch(r'C-\d+', value) and cell.get('parent') in all_cells:
            group = cell['parent']
            boxes['b-' + group] = value
            boxes[group] = value
    return boxes


def definition_of(concept):
    paths = glob.glob(f'concepts/{concept} *.md')
    if len(paths) != 1:
        fault(f'väntade en fil concepts/{concept} *.md, fann {len(paths)}')
        return None, None
    front = open(paths[0], encoding='utf-8').read().split('\n---\n', 1)[0]
    line = re.search(r'^definition:\s*(.*)$', front, re.M).group(1).strip().strip('\'"')
    return line, front


def associations_of(front):
    """The (concept id, label) pairs under 'associative:' in a concept's front matter."""
    pairs = []
    in_block = False
    for line in front.split('\n'):
        if re.match(r'^associative:', line):
            in_block = True
        elif re.match(r'^\S', line):
            in_block = False
        link = re.search(r'\[\[(C-\d+) ', line)
        if in_block and link:
            pairs.append([link.group(1), None])
        label = re.match(r'^\s+label:\s*(.*)$', line)
        if in_block and label and pairs:
            pairs[-1][1] = label.group(1).strip().strip('\'"')
    return pairs


def main():
    model, picture = read_model(DRAWING)
    if model is None:
        return
    all_cells = cells(model)
    boxes = concept_of_boxes(all_cells)
    arrows = {i: c for i, c in all_cells.items()
              if c.get('edge') == '1' and not i.startswith(('r-', 'leg-'))}

    def ends(arrow):
        return boxes.get(arrow.get('source')), boxes.get(arrow.get('target'))

    def label_of(arrow_id):
        texts = [plain(c.get('value')) for c in all_cells.values()
                 if c.get('parent') == arrow_id and plain(c.get('value'))]
        return texts[0] if texts else ''

    print(f'{DRAWING}: {len(boxes) // 2} rutor, {len(arrows)} pilar')

    # 1. Verksamhetsförändring (C-172) -> Effekt (C-024) är "Är en typ av"
    generalisations = [a for a in arrows.values() if ends(a) == ('C-172', 'C-024')]
    if len(generalisations) != 1:
        fault(f'väntade en pil från Verksamhetsförändring (C-172) till Effekt (C-024), fann {len(generalisations)}')
    for arrow in generalisations:
        style = arrow.get('style', '')
        hollow = 'endArrow=block' in style and 'endFill=0' in style
        print(f'  {arrow["id"]}: C-172 -> C-024, etikett "{label_of(arrow["id"])}", '
              f'ihålig triangel {"ja" if hollow else "nej"}')
        if not hollow:
            fault('pilen mellan Verksamhetsförändring (C-172) och Effekt (C-024) har inte den ihåliga triangeln '
                  'som "Är en typ av" har i teckenförklaringen')
        if label_of(arrow['id']).lower() == 'är en':
            fault('pilen mellan Verksamhetsförändring (C-172) och Effekt (C-024) bär fortfarande etiketten "är en"')

    # 2. Effekts ruta visar begreppets definition
    definition, _ = definition_of('C-024')
    if definition:
        in_model = [plain(c.get('value')) for c in all_cells.values()
                    if c.get('parent') in ('g11', 'b-g11') and plain(c.get('value')) == definition]
        print(f'  definition ur begreppets fil: "{definition}"')
        print(f'  i modellen: {"finns" if in_model else "saknas"}; '
              f'i bilden: {"finns" if definition in plain(picture) else "saknas"}')
        if not in_model:
            fault('rutan Effekt (C-024) visar inte begreppets definition i modellen')
        if definition not in plain(picture):
            fault('bilden visar inte begreppets definition i rutan Effekt (C-024)')
        if OLD_DEFINITION in plain(picture):
            fault('bilden visar den gamla definitionen av Effekt (C-024)')
        if any(OLD_DEFINITION in plain(c.get('value')) for c in all_cells.values()):
            fault('modellen visar den gamla definitionen av Effekt (C-024)')

    # 3. Mål (C-017) härleds ur Ändamål (C-022)
    derived = [a for a in arrows.values()
               if ends(a) == ('C-017', 'C-022') and label_of(a['id']) == 'härleds ur']
    print(f'  pilar "härleds ur" från Mål (C-017) till Ändamål (C-022): {len(derived)}')
    if not derived:
        fault('ingen pil "härleds ur" går från Mål (C-017) till Ändamål (C-022)')

    # 4. Initiativs pilar bär lagrets ord
    _, front = definition_of('C-012')
    if front:
        for target, label in associations_of(front):
            if target not in boxes.values():
                continue
            found = [a for a in arrows.values()
                     if ends(a) == ('C-012', target) and label_of(a['id']) == label]
            print(f'  Initiativ (C-012) "{label}" {target}: {len(found)} pil')
            if not found:
                fault(f'ingen pil från Initiativ (C-012) till {target} bär lagrets ord "{label}"')

    # 5. Ingen pil är borttagen
    for arrow_id, (source, target) in sorted(ARROWS_BEFORE.items()):
        arrow = arrows.get(arrow_id)
        if arrow is None:
            fault(f'pilen {arrow_id} ({source} -> {target}) är borttagen')
        elif ends(arrow) != (source, target):
            fault(f'pilen {arrow_id} går inte längre från {source} till {target}, utan {ends(arrow)}')
    print(f'  pilar kvar av de {len(ARROWS_BEFORE)} som fanns: '
          f'{sum(1 for i in ARROWS_BEFORE if i in arrows)}')


main()
if faults:
    print(f'FALLER: {len(faults)} fel')
    sys.exit(1)
print('HÅLLER: ritningen stämmer med lagret på alla fem punkter')
