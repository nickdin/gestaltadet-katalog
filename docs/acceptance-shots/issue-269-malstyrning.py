"""Prov för ärende #269: ritningen Målstyrning begreppsmodell följer lagret om Effekt (C-024).

Körs från lagrets rot:

    python3 docs/acceptance-shots/issue-269-malstyrning.py

Provet läser ritningen layout/Styrning/Målstyrning begreppsmodell.drawio.svg i båda former: den inbyggda
draw.io-modellen (attributet content, det Nicklas redigerar) och bilden (det SVG:n ritar, det sajten visar). Det
jämför med begreppens filer i concepts/ och slutar med slutkod 1 och raden FALLER om något stämmer inte. Varje villkor
prövas på modellen och på bilden, om inte annat sägs:

1. Pilen från Verksamhetsförändring (C-172) till Effekt (C-024) finns en gång, är ritad som "Är en typ av", alltså med
   en ihålig triangel vid Effekt (C-024) och ingenting vid Verksamhetsförändring (C-172), som teckenförklaringen visar,
   och bär ingen etikett "är en".
2. Rutan Effekt (C-024) visar definitionen ur begreppets fil, ord för ord, och inte den gamla.
3. Det finns en pil "härleds ur" från Mål (C-017) till Ändamål (C-022).
4. Initiativ (C-012) har en pil för varje av sina relationer i lagret som ritningen visar, med lagrets ord:
   "utvecklar" till Verksamhetsförmåga (C-069) och "prövas mot" till Mål (C-017).
5. Ingen pil är borttagen: varje pil som ritningen hade före ärendet finns kvar med samma id, samma ände och samma
   riktning, utom att pilen mellan Verksamhetsförändring (C-172) och Effekt (C-024) får ändra form. I bilden är en
   pils ändar de rutor som linjens ändpunkter ligger vid.
6. Läsriktningen: triangeln i varje pils text pekar åt det håll linjen går från sin källa till sitt mål, där texten
   sitter (teckenförklaringen säger att en association läses åt triangelns håll).
7. Pilens form: varje pil har de pilspetsar och romber vid sina två ändar som den hade före ärendet (FORMS), och den nya
   pilen "härleds ur" har inga.
8. Modellen och bilden är samma ritning: varje text i en cell är densamma i båda.

Rutan och pilarna läses genom omslaget <object> när en cell ligger i ett, eftersom draw.io lägger id och text där.
"""
import glob
import html
import math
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

# Pilens form vid början och slutet, som basen 627f4cc ritade den; en pil som inte står här har ingen pilspets och ingen
# romb. Pilen e13 är den enda som ändrar form i ärendet: den var en association och är nu "Är en typ av".
FORMS = {
    'e1': 'triangel ihålig vid slutet', 'e4': 'triangel ihålig vid slutet', 'e5': 'triangel ihålig vid slutet',
    'e8': 'romb ihålig vid början', 'e13': 'triangel ihålig vid slutet',
}
GENERALISATION = ('C-172', 'C-024')
SVG = '{http://www.w3.org/2000/svg}'
TRIANGLES = '◀▶▲▼'
TOLERANCE = 14  # a line stops this far from its box when an arrowhead or diamond sits at that end

faults = []


def fault(text):
    faults.append(text)
    print(f'  FEL: {text}')


def raw(markup):
    """A cell's text without markup, with the reading triangles, and with single spaces."""
    return ' '.join(html.unescape(re.sub(r'<[^>]+>', ' ', markup or '')).split())


def plain(markup):
    """A cell's text without markup, without the reading triangles, and with single spaces."""
    return ' '.join(re.sub(f'[{TRIANGLES}]', ' ', raw(markup)).split())


def triangle_of(text):
    return ''.join(re.findall(f'[{TRIANGLES}]', text))


def read_model(path):
    svg = open(path, encoding='utf-8').read()
    content = re.search(r'content="([^"]+)"', svg)
    if not content:
        fault(f'{path} har ingen inbyggd draw.io-modell')
        return None, None
    model = ET.fromstring(html.unescape(content.group(1)))
    picture = ET.fromstring(svg.replace(content.group(0), ''))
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


# ---- the picture -----------------------------------------------------------------------------------------------------

def own(element):
    """The element and everything under it, except what belongs to another cell (a nested g with its own data-cell-id)."""
    yield element
    for child in element:
        if child.tag == SVG + 'g' and child.get('data-cell-id'):
            continue
        yield from own(child)


def picture_cells(picture):
    return {g.get('data-cell-id'): g for g in picture.iter(SVG + 'g') if g.get('data-cell-id')}


def picture_text(group):
    if group is None:
        return None
    return raw(' '.join(e.text for e in own(group) if e.text))


def picture_rect(group):
    for e in own(group):
        if e.tag == SVG + 'rect' and e.get('fill') != 'none':
            x, y, w, h = (float(e.get(k)) for k in ('x', 'y', 'width', 'height'))
            return x, y, x + w, y + h
    return None


def points_of(d):
    return [(float(a), float(b)) for a, b in re.findall(r'(-?[\d.]+) (-?[\d.]+)', d)]


def distance_to_rect(point, rect):
    x, y = point
    return math.hypot(max(rect[0] - x, 0, x - rect[2]), max(rect[1] - y, 0, y - rect[3]))


def distance_to_segment(p, a, b):
    ax, ay, bx, by = *a, *b
    length2 = (bx - ax) ** 2 + (by - ay) ** 2
    t = 0 if length2 == 0 else max(0, min(1, ((p[0] - ax) * (bx - ax) + (p[1] - ay) * (by - ay)) / length2))
    return math.hypot(p[0] - (ax + t * (bx - ax)), p[1] - (ay + t * (by - ay)))


def direction_of(a, b):
    dx, dy = b[0] - a[0], b[1] - a[1]
    if abs(dx) >= abs(dy):
        return '▶' if dx > 0 else '◀'
    return '▼' if dy > 0 else '▲'


SHAPE_POINTS = {'block': 3, 'classic': 4, 'diamond': 4, 'diamondThin': 4}
SHAPE_NAME = {3: 'triangel', 4: 'romb'}


def form_text(markers):
    """markers: [(end, points, hollow)] as words, for example 'triangel ihålig vid slutet'; no marker is 'ingen'."""
    words = [f'{SHAPE_NAME.get(points, f"{points}-hörning")} {"ihålig" if hollow else "fylld"} vid {end}'
             for end, points, hollow in sorted(markers)]
    return ', '.join(words) or 'ingen'


def model_markers(style):
    kv = dict(part.split('=', 1) for part in style.split(';') if '=' in part)
    markers = []
    for end, default in (('start', 'none'), ('end', 'classic')):
        shape = kv.get(f'{end}Arrow', default)
        if shape != 'none':
            markers.append(('början' if end == 'start' else 'slutet', SHAPE_POINTS.get(shape, 0), kv.get(f'{end}Fill', '1') == '0'))
    return markers


def picture_arrow(group, label_groups):
    """(line points, markers, label text with its triangle, label centre) of one arrow as the picture draws it."""
    paths = [e for e in own(group) if e.tag == SVG + 'path']
    if not paths:
        return None
    line = points_of(paths[0].get('d'))
    markers = []
    for path in paths[1:]:
        pts = points_of(path.get('d'))
        near_start = math.dist(pts[0], line[0]) <= math.dist(pts[0], line[-1])
        markers.append(('början' if near_start else 'slutet', len(pts), path.get('fill') == 'none'))
    label, centre = '', None
    for lg in label_groups:
        text = picture_text(lg)
        if text:
            label = (label + ' ' + text).strip()
            for e in own(lg):
                style = e.get('style') or ''
                left, top = re.search(r'margin-left: ([\d.]+)px', style), re.search(r'padding-top: ([\d.]+)px', style)
                if left and top:
                    centre = (float(left.group(1)), float(top.group(1)))
    return line, markers, label, centre


def main():
    model, picture = read_model(DRAWING)
    if model is None:
        return
    all_cells = cells(model)
    boxes = concept_of_boxes(all_cells)
    pic = picture_cells(picture)
    arrows = {i: c for i, c in all_cells.items()
              if c.get('edge') == '1' and not i.startswith(('r-', 'leg-'))}
    for i, a in arrows.items():
        if not a.get('source') or not a.get('target'):
            fault(f'pilen {i} i modellen har en lös ände (källa {a.get("source")}, mål {a.get("target")})')

    def ends(arrow):
        return boxes.get(arrow.get('source')), boxes.get(arrow.get('target'))

    def label_cells(arrow_id):
        return [i for i, c in all_cells.items() if c.get('parent') == arrow_id and raw(c.get('value'))]

    # Each arrow as the model has it and as the picture draws it: (from, to, label with triangle, form).
    rects = {}
    for cid, concept in boxes.items():
        if cid.startswith('b-'):
            if cid in pic:
                rects[concept] = picture_rect(pic[cid])
            else:
                fault(f'rutan {cid} ({concept}) finns i modellen men inte i bilden')

    def concept_at(point):
        near = [(distance_to_rect(point, r), c) for c, r in rects.items() if r]
        dist, concept = min(near)
        return concept if dist <= TOLERANCE else f'ingen ruta vid {point}'

    seen = {'modellen': {}, 'bilden': {}}
    drawn = {}
    for i, a in arrows.items():
        texts = [raw(all_cells[c].get('value')) for c in label_cells(i)]
        seen['modellen'][i] = (*ends(a), ' '.join(texts), form_text(model_markers(a.get('style', ''))))
        if i not in pic:
            fault(f'pilen {i} finns i modellen men inte i bilden')
            continue
        got = picture_arrow(pic[i], [pic[c] for c in label_cells(i) if c in pic])
        if got is None:
            fault(f'pilen {i} har ingen linje i bilden')
            continue
        line, markers, label, centre = got
        drawn[i] = got
        seen['bilden'][i] = (concept_at(line[0]), concept_at(line[-1]), label, form_text(markers))
    for name, found in seen.items():
        print(f'  {name}: {len(found)} pilar')
    print(f'{DRAWING}: {len(boxes) // 2} rutor, {len(arrows)} pilar')

    def label_of(name, arrow_id):
        return plain(seen[name][arrow_id][2])

    def arrows_between(name, pair):
        return [i for i, (a, b, _l, _f) in seen[name].items() if (a, b) == pair]

    # 1. Verksamhetsförändring (C-172) -> Effekt (C-024) är "Är en typ av"
    for name in seen:
        found = arrows_between(name, GENERALISATION)
        if len(found) != 1:
            fault(f'i {name}: väntade en pil från Verksamhetsförändring (C-172) till Effekt (C-024), fann {len(found)}')
        for i in found:
            form = seen[name][i][3]
            print(f'  {name}: {i}: C-172 -> C-024, etikett "{label_of(name, i)}", form: {form}')
            if form != 'triangel ihålig vid slutet':
                fault(f'i {name}: pilen mellan Verksamhetsförändring (C-172) och Effekt (C-024) har formen "{form}", inte en '
                      'ihålig triangel vid Effekt (C-024) och ingenting vid Verksamhetsförändring (C-172), som "Är en typ av" har i teckenförklaringen')
            if label_of(name, i).lower() == 'är en':
                fault(f'i {name}: pilen mellan Verksamhetsförändring (C-172) och Effekt (C-024) bär fortfarande etiketten "är en"')

    # 2. Effekts ruta visar begreppets definition
    definition, _ = definition_of('C-024')
    if definition:
        def_cells = [i for i, c in all_cells.items()
                     if c.get('parent') in ('g11', 'b-g11') and plain(c.get('value')) == definition]
        in_picture = [i for i in def_cells if plain(picture_text(pic.get(i))) == definition]
        print(f'  definition ur begreppets fil: "{definition}"')
        print(f'  i modellen: {"finns" if def_cells else "saknas"}; i bilden, i samma cell: {"finns" if in_picture else "saknas"}')
        if not def_cells:
            fault('rutan Effekt (C-024) visar inte begreppets definition i modellen')
        elif not in_picture:
            fault('bilden visar inte begreppets definition i cellen för definitionen i rutan Effekt (C-024)')
        everywhere = plain(' '.join(e.text for e in picture.iter() if e.text))
        if OLD_DEFINITION in everywhere:
            fault('bilden visar den gamla definitionen av Effekt (C-024), någonstans i bilden')
        if any(OLD_DEFINITION in plain(c.get('value')) for c in all_cells.values()):
            fault('modellen visar den gamla definitionen av Effekt (C-024)')

    # 3. Mål (C-017) härleds ur Ändamål (C-022)
    for name in seen:
        derived = [i for i in arrows_between(name, ('C-017', 'C-022')) if label_of(name, i) == 'härleds ur']
        print(f'  {name}: pilar "härleds ur" från Mål (C-017) till Ändamål (C-022): {len(derived)}')
        if not derived:
            fault(f'i {name}: ingen pil "härleds ur" går från Mål (C-017) till Ändamål (C-022)')

    # 4. Initiativs pilar bär lagrets ord
    _, front = definition_of('C-012')
    if front:
        for target, label in associations_of(front):
            if target not in boxes.values():
                continue
            for name in seen:
                found = [i for i in arrows_between(name, ('C-012', target)) if label_of(name, i) == label]
                print(f'  {name}: Initiativ (C-012) "{label}" {target}: {len(found)} pil')
                if not found:
                    fault(f'i {name}: ingen pil från Initiativ (C-012) till {target} bär lagrets ord "{label}"')

    # 5. Ingen pil är borttagen
    for name in seen:
        for arrow_id, (source, target) in sorted(ARROWS_BEFORE.items()):
            got = seen[name].get(arrow_id)
            if got is None:
                fault(f'i {name}: pilen {arrow_id} ({source} -> {target}) är borttagen')
            elif got[:2] != (source, target):
                fault(f'i {name}: pilen {arrow_id} går inte längre från {source} till {target}, utan {got[:2]}')
        print(f'  {name}: pilar kvar av de {len(ARROWS_BEFORE)} som fanns: {sum(1 for i in ARROWS_BEFORE if i in seen[name])}')
    if len(seen['modellen']) != len(seen['bilden']):
        fault(f'modellen har {len(seen["modellen"])} pilar och bilden {len(seen["bilden"])}')

    # 6. Läsriktningen följer linjen
    for i, (line, _markers, label, centre) in drawn.items():
        triangle = triangle_of(label)
        if triangle and centre:
            best = min(zip(line, line[1:]), key=lambda seg: distance_to_segment(centre, *seg))
            way = direction_of(*best)
            if triangle != way:
                fault(f'pilen {i} ({seen["bilden"][i][0]} -> {seen["bilden"][i][1]}) "{plain(label)}" har triangeln {triangle} '
                      f'i bilden, men linjen går {way} där texten sitter')
        model_triangle = triangle_of(seen['modellen'][i][2])
        if model_triangle != triangle:
            fault(f'pilen {i} har triangeln {model_triangle or "ingen"} i modellen och {triangle or "ingen"} i bilden')

    # 7. Pilens form vid båda ändar
    for name in seen:
        for i, (_a, _b, _l, form) in sorted(seen[name].items()):
            want = FORMS.get(i, 'ingen')
            if form != want:
                fault(f'i {name}: pilen {i} har formen "{form}", ska vara "{want}"')

    # 8. Modellen och bilden är samma ritning
    for i, cell in all_cells.items():
        text = raw(cell.get('value'))
        if cell.get('vertex') == '1' and text:
            if i not in pic:
                fault(f'cellen {i} med texten "{text}" finns i modellen men inte i bilden')
            elif picture_text(pic[i]) != text:
                fault(f'cellen {i}: modellen säger "{text}", bilden säger "{picture_text(pic[i])}"')


main()
if faults:
    print(f'FALLER: {len(faults)} fel')
    sys.exit(1)
print('HÅLLER: ritningen stämmer med lagret på alla åtta punkter, i modellen och i bilden')
