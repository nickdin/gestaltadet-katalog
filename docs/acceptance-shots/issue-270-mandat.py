"""Prov för ärende #270: ritningen Mandat och ansvar begreppsmodell följer beslut 93 (relationen utövas genom går till Styrmedel).

Körs från lagrets rot, eller från roten av en kopia av lagret:

    python3 docs/acceptance-shots/issue-270-mandat.py

Provet läser ritningen layout/Styrning/Mandat och ansvar begreppsmodell.drawio.svg under den rot det körs i, i båda
former: den inbyggda draw.io-modellen (attributet content, det Nicklas redigerar) och bilden (det SVG:n ritar, det
sajten visar). Det slutar med slutkod 1 och raden FALLER om något av fem villkor brister:

1. Pilen "utövas genom" går från Mandat (C-189) till Styrmedel (C-015), och ingen pil med den texten går från Mandat
   till Styrbeslut (C-019). Villkoret prövas på pilarna i modellen och på pilarna i bilden. En pils ändar i bilden är de
   rutor som linjens ändpunkter ligger vid.
2. Varje definitionstext i ritningen är ordagrant begreppsfilens definition (concepts/C-nnn *.md), i modellen och i bilden.
3. Listan över pilar är densamma som basens, utom den flyttade pilen. En pil är sex fält: från, till, text, läsriktning
   (triangeln i texten), form (pilspetsar och romber vid vardera änden) och antal. Samma pil två gånger är två pilar. Den
   flyttade pilen jämförs i alla fält utom sitt mål och sin läsriktning. Basens lista står i
   docs/acceptance-shots/issue-270-pilar.golden.txt och är läst ur basen 627f4cc (och ur commit 41b18ba, där ritningen
   är densamma). Filen måste finnas; saknas den slutar provet med ett fel.
4. Läsriktningen: triangeln i varje pils text pekar åt det håll linjen går från sin källa till sitt mål, där texten sitter
   (teckenförklaringen säger att en association läses åt triangelns håll).
5. Modellen och bilden är samma ritning: varje text, varje pils form och varje pils ändpunkter är desamma i båda, och ingen
   pil i modellen saknar källa eller mål.

Läs-hjälpen läser även celler som ligger i ett <object>-omslag, där id och text sitter på omslaget.

    python3 docs/acceptance-shots/issue-270-mandat.py --golden    skriver pillistan för det träd provet körs i, till
                                                                   standard ut; körd i en kopia av basen ger den basens lista
"""
import collections
import glob
import html
import math
import re
import sys
import xml.etree.ElementTree as ET

DRAWING = 'layout/Styrning/Mandat och ansvar begreppsmodell.drawio.svg'
MOVED = ('Mandat', 'utövas genom')
FROM_TERM, TO_TERM, OLD_TERM = 'Mandat', 'Styrmedel', 'Styrbeslut'
GOLDEN = 'docs/acceptance-shots/issue-270-pilar.golden.txt'
SVG = '{http://www.w3.org/2000/svg}'
TRIANGLES = '◀▶▲▼'
TOLERANCE = 14  # a line stops this far from its box when an arrowhead or diamond sits at that end

faults = []


def fault(text):
    faults.append(text)
    print(f'  FEL: {text}')


def plain(markup):
    return ' '.join(html.unescape(re.sub(r'<[^>]+>', ' ', markup or '')).split())


def split_triangle(text):
    """(text without the reading triangle, the triangle or '')."""
    found = ''.join(re.findall(f'[{TRIANGLES}]', text))
    return ' '.join(re.sub(f'[{TRIANGLES}]', ' ', text).split()).lower(), found


# ---- the embedded model ----------------------------------------------------------------------------------------------

def read_files(path):
    svg = open(path, encoding='utf-8').read()
    content = re.search(r'content="([^"]+)"', svg)
    return ET.fromstring(html.unescape(content.group(1))), ET.fromstring(svg.replace(content.group(0), ''))


def cells_of(root):
    """Every cell as {id: (kind, parent, source, target, text, style)}, reading through <object> wrappers."""
    wrapped = {id(c) for o in root.iter('object') for c in o}
    cells = {}
    for el in root.iter():
        if el.tag == 'object':
            cell, cid, text = el.find('mxCell'), el.get('id'), el.get('label') or ''
        elif el.tag == 'mxCell' and id(el) not in wrapped:
            cell, cid, text = el, el.get('id'), el.get('value') or ''
        else:
            continue
        kind = 'edge' if cell.get('edge') == '1' else 'vertex'
        cells[cid] = (kind, cell.get('parent'), cell.get('source'), cell.get('target'), plain(text), cell.get('style') or '')
    return cells


def boxes_of(cells):
    """{group id: {id, term, definition, and the cell id of each of the three texts}}: a box is a group holding a -id
    text, a bold 12 pt title and a 9 pt definition."""
    boxes = {}
    for cid, (kind, parent, _s, _t, text, style) in cells.items():
        if kind == 'vertex' and re.fullmatch(r'C-\d+', text) and 'Courier' in style:
            group = parent
            find = lambda size: next((i, t) for i, (k, p, _a, _b, t, st) in cells.items()
                                     if k == 'vertex' and p == group and f'fontSize={size}' in st)
            term, definition = find(12), find(9)
            boxes[group] = {'id': text, 'term': term[1], 'definition': definition[1],
                            'cells': {cid: text, term[0]: term[1], definition[0]: definition[1]}}
    return boxes


def group_of(cells, cid):
    parent = cells[cid][1]
    return parent if parent != '1' else cid


def style_of(style):
    return dict(part.split('=', 1) for part in style.split(';') if '=' in part)


SHAPE_POINTS = {'block': 3, 'classic': 4, 'diamond': 4, 'diamondThin': 4}
SHAPE_NAME = {3: 'triangel', 4: 'romb'}


def form_text(markers):
    """markers: [(end, points, hollow)] to the words stored in the golden file; no marker is 'ingen'."""
    words = [f'{SHAPE_NAME.get(points, f"{points}-hörning")} {"ihålig" if hollow else "fylld"} vid {end}'
             for end, points, hollow in sorted(markers)]
    return ', '.join(words) or 'ingen'


def markers_of_style(style):
    kv = style_of(style)
    markers = []
    for end, default in (('start', 'none'), ('end', 'classic')):
        shape = kv.get(f'{end}Arrow', default)
        if shape != 'none':
            markers.append(('början' if end == 'start' else 'slutet', SHAPE_POINTS.get(shape, 0),
                            kv.get(f'{end}Fill', '1') == '0'))
    return markers


def model_arrows(cells, boxes):
    """Every relation arrow in the model as a dict. An edge on the page without a source or a target is a fault."""
    arrows = []
    for cid, (kind, parent, source, target, _text, style) in cells.items():
        if kind != 'edge' or parent != '1' or cid.startswith('leg-'):
            continue
        if not source or not target:
            fault(f'pilen {cid} i modellen har en lös ände (källa {source}, mål {target})')
            continue
        labels = [t for (k, p, _a, _b, t, _st) in cells.values() if k == 'vertex' and p == cid]
        text, triangle = split_triangle(' '.join(labels))
        arrows.append({'id': cid, 'from': boxes[group_of(cells, source)]['term'], 'to': boxes[group_of(cells, target)]['term'],
                       'text': text, 'triangle': triangle, 'form': form_text(markers_of_style(style)),
                       'source': source, 'target': target,
                       'label_cells': [i for i, (k, p, *_r) in cells.items() if k == 'vertex' and p == cid]})
    return arrows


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
    return plain(' '.join(e.text for e in own(group) if e.text))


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
    dx = max(rect[0] - x, 0, x - rect[2])
    dy = max(rect[1] - y, 0, y - rect[3])
    return math.hypot(dx, dy)


def direction_of(a, b):
    dx, dy = b[0] - a[0], b[1] - a[1]
    if abs(dx) >= abs(dy):
        return '▶' if dx > 0 else '◀'
    return '▼' if dy > 0 else '▲'


def picture_arrow(group, label_groups):
    """(line points, [(end, points, hollow)], label text, label centre) of one arrow as the picture draws it."""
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


def label_direction(line, centre):
    """The way the line runs, source to target, at the segment nearest the label centre."""
    best = min(zip(line, line[1:]), key=lambda seg: distance_to_segment(centre, *seg))
    return direction_of(*best)


def distance_to_segment(p, a, b):
    ax, ay, bx, by = *a, *b
    length2 = (bx - ax) ** 2 + (by - ay) ** 2
    t = 0 if length2 == 0 else max(0, min(1, ((p[0] - ax) * (bx - ax) + (p[1] - ay) * (by - ay)) / length2))
    return math.hypot(p[0] - (ax + t * (bx - ax)), p[1] - (ay + t * (by - ay)))


def picture_arrows(arrows, pic, boxes, cells):
    """The model's arrows as the picture draws them: ends from where the line meets a box, text, triangle, form."""
    rects = {}
    for a in arrows:
        for end in ('source', 'target'):
            if a[end] not in pic:
                fault(f'rutan {a[end]}, som pilen {a["id"]} ({a["from"]} -> {a["to"]}) är fäst i, finns inte i bilden')
            else:
                rects[group_of(cells, a[end])] = picture_rect(pic[a[end]])
    found = []
    for a in arrows:
        group = pic.get(a['id'])
        if group is None:
            fault(f'pilen {a["id"]} ({a["from"]} -> {a["to"]}) finns inte i bilden')
            continue
        drawn = picture_arrow(group, [pic[i] for i in a['label_cells'] if i in pic])
        if drawn is None:
            fault(f'pilen {a["id"]} har ingen linje i bilden')
            continue
        line, markers, label, centre = drawn

        def term_at(point):
            near = [(distance_to_rect(point, r), g) for g, r in rects.items() if r]
            dist, g = min(near)
            return boxes[g]['term'] if dist <= TOLERANCE else f'ingen ruta vid {point}'

        text, triangle = split_triangle(label)
        found.append({'id': a['id'], 'from': term_at(line[0]), 'to': term_at(line[-1]), 'text': text, 'triangle': triangle,
                      'form': form_text(markers), 'line': line, 'centre': centre})
    return found


# ---- the concepts and the golden file ---------------------------------------------------------------------------------

def definition_of(concept_id):
    path = glob.glob(f'concepts/{concept_id} *.md')[0]
    line = re.search(r'^definition: (.*)$', open(path, encoding='utf-8').read(), re.M).group(1).strip()
    return line[1:-1] if line[:1] in '"\'' and line[-1:] == line[:1] else line


def golden_rows():
    try:
        lines = open(GOLDEN, encoding='utf-8').read().splitlines()
    except FileNotFoundError:
        sys.exit(f'FEL: {GOLDEN} finns inte; provet jämför med basens pillista och kan inte köras utan den')
    rows = collections.Counter()
    for line in lines:
        if line.strip():
            frm, to, text, triangle, form, count = (part.strip() for part in line.split(' | '))
            rows[(frm, to, text, triangle, form)] += int(count)
    return rows


def key(a):
    return (a['from'], a['to'], a['text'], a['triangle'], a['form'])


def is_moved(a):
    return a['from'] == FROM_TERM and a['text'] == MOVED[1]


def main():
    model, picture = read_files(DRAWING)
    cells = cells_of(model)
    boxes = boxes_of(cells)
    arrows = model_arrows(cells, boxes)
    pic = picture_cells(picture)
    drawn = picture_arrows(arrows, pic, boxes, cells)
    if '--golden' in sys.argv:
        for row, count in sorted(collections.Counter(key(a) for a in arrows).items()):
            print(' | '.join(row), '|', count)
        return
    print(f'Ritningen har {len(boxes)} rutor och {len(arrows)} pilar i modellen, {len(drawn)} i bilden.')

    for name, found in (('modellen', arrows), ('bilden', drawn)):
        print(f'Villkor 1 i {name}: pilen utövas genom')
        moved = [(a['from'], a['to'], a['text']) for a in found if a['text'] == MOVED[1]]
        if moved.count((FROM_TERM, TO_TERM, MOVED[1])) == 1:
            print(f'  {FROM_TERM} (C-189) -> {TO_TERM} (C-015): "{MOVED[1]}" finns')
        else:
            fault(f'i {name}: väntade en pil "{MOVED[1]}" från {FROM_TERM} (C-189) till {TO_TERM} (C-015); pilarna med den texten: {moved}')
        if (FROM_TERM, OLD_TERM, MOVED[1]) in moved:
            fault(f'i {name}: pilen "{MOVED[1]}" går kvar från {FROM_TERM} (C-189) till {OLD_TERM} (C-019)')

    print('Villkor 2: definitionerna, i modellen och i bilden')
    for group, box in sorted(boxes.items(), key=lambda b: b[1]['id']):
        want = definition_of(box['id'])
        (def_cell,) = [c for c, t in box['cells'].items() if t == box['definition']]
        in_picture = picture_text(pic.get(def_cell))
        for name, got in (('modellen', box['definition']), ('bilden', in_picture or 'ingen text, cellen saknas i bilden')):
            if got != want:
                fault(f'{box["id"]} {box["term"]} i {name}: ritningen säger "{got}", filen säger "{want}"')
        if box['definition'] == want == in_picture:
            print(f'  {box["id"]} {box["term"]}: ordagrant i båda')

    print('Villkor 3: inga andra pilar, jämfört med basen')
    golden = golden_rows()
    for name, found in (('modellen', arrows), ('bilden', drawn)):
        have = collections.Counter(key(a) for a in found if not is_moved(a))
        base = collections.Counter({k: n for k, n in golden.items() if not (k[0] == FROM_TERM and k[2] == MOVED[1])})
        print(f'  i {name}: basen har {sum(golden.values())} pilar, grenen {len(found)}; utan den flyttade pilen '
              f'{sum(base.values())} och {sum(have.values())}')
        for k in sorted((base - have).elements()):
            fault(f'i {name}: pilen {k} finns på basen men saknas eller har för få på grenen')
        for k in sorted((have - base).elements()):
            fault(f'i {name}: pilen {k} finns på grenen men saknas eller har för många på basen')
        moved_base = [k for k in golden if k[0] == FROM_TERM and k[2] == MOVED[1]]
        moved_now = [a for a in found if is_moved(a)]
        if len(moved_now) == 1 and len(moved_base) == 1 and moved_now[0]['form'] != moved_base[0][4]:
            fault(f'i {name}: den flyttade pilen har formen "{moved_now[0]["form"]}", på basen "{moved_base[0][4]}"')

    print('Villkor 4: läsriktningen följer linjen')
    for a in drawn:
        if a['triangle'] and a['centre']:
            way = label_direction(a['line'], a['centre'])
            if a['triangle'] != way:
                fault(f'pilen {a["from"]} -> {a["to"]} "{a["text"]}" har triangeln {a["triangle"]} i bilden, men linjen går {way} där texten sitter')
    for a in arrows:
        want = next((d['triangle'] for d in drawn if d['id'] == a['id']), None)
        if want is not None and a['triangle'] != want:
            fault(f'pilen {a["from"]} -> {a["to"]} "{a["text"]}" har triangeln {a["triangle"] or "ingen"} i modellen och {want or "ingen"} i bilden')

    print('Villkor 5: modellen och bilden är samma ritning')
    for cid, (kind, _p, _s, _t, text, _st) in cells.items():
        if kind == 'vertex' and text and cid not in pic:
            fault(f'cellen {cid} med texten "{text}" finns i modellen men inte i bilden')
        elif kind == 'vertex' and text and picture_text(pic[cid]) != text:
            fault(f'cellen {cid}: modellen säger "{text}", bilden säger "{picture_text(pic[cid])}"')
    by_id = {d['id']: d for d in drawn}
    for a in arrows:
        d = by_id.get(a['id'])
        if d and (a['from'], a['to'], a['text'], a['form']) != (d['from'], d['to'], d['text'], d['form']):
            fault(f'pilen {a["id"]}: modellen säger {key(a)}, bilden säger {key(d)}')

    print()
    if faults:
        print(f'FALLER: {len(faults)} fel.')
        sys.exit(1)
    print('HÅLLER: pilen går till Styrmedel, varje definition är begreppets, läsriktningen följer linjen, bilden är modellen och inga andra pilar har ändrats.')


main()
