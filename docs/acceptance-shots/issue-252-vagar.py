"""issue-252-vagar.py: prov för ärende #252, kört från lagrets rot.

Läser ritningen med de två vägarna från Produkt (C-014) till Verksamhetsförmåga (C-069), både den inbäddade
modellen (det draw.io redigerar) och bilden i samma fil (det gestaltadet.se visar), och skriver ut varje pil som
'från --[text]--> till', med relationen i begreppets front matter som bär den. Provet bygger också sajten med
interlingua publish in i en egen tillfällig mapp och läser ritningssidan och artikelsidan där.
Valfritt argument: en annan ritning att pröva i stället (en trasig kopia). Raderna om sajten och om settings.yaml
gäller ändå alltid lagrets egen ritning.
Provet faller (slutkod 1) om

- ritningens mapp inte står under drawings: i settings.yaml (en rad i en kommentar eller under documents: räknas inte),
  eller ritningen inte går att läsa,
- en av de sex rutorna saknas eller har fel id eller term,
- Strategiperspektivet (C-108) inte innehåller förmågan, värdeströmmen, värdeerbjudandet och värdet,
  Verksamhetsperspektivet (C-109) inte innehåller produkten, eller lösningen ligger i något perspektiv,
- någon pil i modellen, i vilket lager eller vilken grupp som helst, och också i ett <object> eller <UserObject>,
  saknar text, har mer än en text (pilens egen räknas), har lös ände, eller saknar relation i begreppets front matter
  (relation, text och mål ska stämma). En kant utan källa och mål hoppas över bara när den saknar text och dessutom
  är en skiljelinje inne i en ruta eller en av linjerna i teckenförklaringen, sådan den ser ut i Produkt
  begreppsmodell,
- väg 1 (produkt -> lösning -> förmåga) eller väg 2 (värdeerbjudande -> produkt, värdeström -> värdeerbjudande,
  värdeström -> förmåga) inte är ritad med exakt de pilarna, eller en pil ritas utöver dem; den sjätte pilen,
  värdeström -> värde, hör till ingen väg och prövas som en pil för sig,
- en pil är ritad som något annat än en association: en pilspets i någon ände (den ofyllda triangeln betyder
  Är en typ av, specialiserar (C-063)), eller en text som saknar lästriangeln. Triangeln ◀ står före ordet,
  ▶ ▲ ▼ står efter ordet,
- lästriangeln pekar åt ett annat håll än pilen går. Provet räknar ut hållet ur rutornas lägen: från källans
  fästpunkt till målets längs linjen, och det stycke av linjen som texten sitter på. Där ska triangeln peka,
- ett av de sex strecken har strokeColor=none och därför inte syns,
- teckenförklaringen inte är den i ritningen Produkt begreppsmodell: samma rader i samma ordning, var och en med
  samma glyf på samma plats vid texten,
- bilden i filen inte är den som draw.io ger när det exporterar den inbäddade ritningen (som issue-293-karta.py),
  eller inte visar samma text som modellen, eller visar en pilspets på någon av de sex pilarna,
- ritningssidan på den byggda sajten inte visar ritningen, eller artikelsidan inte visar just denna ritning i
  avsnittet Förmågan och värdeströmmen.
"""
import glob
import html
import os
import re
import subprocess
import sys
import tempfile
import urllib.parse
import xml.etree.ElementTree as ET

DRAWING = 'layout/Arkitektur/Arkitektur två vägar från produkt till förmåga.drawio.svg'
FOLDER = 'layout/Arkitektur'
ARTICLE = 'docs/verksamhetsformagan-och-dess-grannar.md'
SECTION = '## Förmågan och värdeströmmen'
INTERLINGUA = os.environ.get('INTERLINGUA', os.path.expanduser('~/Devbox/interlingua/.venv/bin/interlingua'))
TRIANGLES = '▶◀▲▼'
HEADER = 'style="background: #f5f5f5; background-color: #f5f5f5; color-scheme: light;"'

BOXES = {'C-069': 'Verksamhetsförmåga', 'C-190': 'Värdeström', 'C-148': 'Värdeerbjudande',
         'C-195': 'Värde', 'C-055': 'Lösning', 'C-014': 'Produkt'}
FRAMES = {'STRATEGIPERSPEKTIV (C-108)': {'C-069', 'C-190', 'C-148', 'C-195'},
          'VERKSAMHETSPERSPEKTIV (C-109)': {'C-014'}}
# Väg 1 (de två första pilarna), väg 2 (de tre följande) och sist pilen Värdeström (C-190) använder Värde (C-195),
# som hör till ingen väg.
ARROWS = [
    ('C-014', 'C-055', 'erbjuds av'), ('C-055', 'C-069', 'realiserar'),
    ('C-148', 'C-014', 'bygger på'), ('C-190', 'C-148', 'realiserar'),
    ('C-190', 'C-069', 'använder'), ('C-190', 'C-195', 'använder'),
]
LEGEND_SOURCE = 'layout/Arkitektur/Produkt begreppsmodell.drawio.svg'

failures = []


def fail(message):
    failures.append(message)


def plain(value):
    return ' '.join(html.unescape(re.sub('<[^>]+>', ' ', value or '')).split())


def style_of(cell):
    return dict(part.split('=', 1) for part in (cell.get('style') or '').split(';') if '=' in part)


def has_head(style):
    """En pilspets i någon ände: draw.io ritar spets på slutänden om endArrow saknas."""
    return style.get('endArrow', 'classic') != 'none' or style.get('startArrow', 'none') != 'none'


def associative(concept_id):
    """[(målets id, text)] ur begreppets associative: i front matter."""
    files = glob.glob(f'concepts/{concept_id} *.md')
    if not files:
        return []
    text = open(files[0], encoding='utf-8').read().split('\n---\n')[0]
    pairs = re.findall(r"concept: [\"']?\[\[(C-\d+)[^\n]*\n\s+label: ([^\n]+)", text)
    return [(c, label.strip()) for c, label in pairs]


def reading(label):
    """(namnet, lästriangeln) ur en pils text. ◀ står före ordet, ▶ ▲ ▼ efter. Triangeln är None när den saknas
    eller står på fel sida."""
    if len(label) > 2 and label.startswith('◀ '):
        return label[2:], '◀'
    if len(label) > 2 and label[-2] == ' ' and label[-1] in '▶▲▼':
        return label[:-2], label[-1]
    return label.strip(TRIANGLES + ' '), None


def model_cells(raw):
    """{id: cell} för varje cell i den inbäddade modellen. draw.io lägger en cell med länk, tips eller egen egenskap
    i ett <object> eller <UserObject>: då står id och text där, och de flyttas till cellen."""
    root = ET.fromstring(html.unescape(re.search(r'content="([^"]+)"', raw).group(1)))
    for wrapper in [e for e in root.iter() if e.tag in ('object', 'UserObject')]:
        cell = wrapper.find('mxCell')
        cell.set('id', wrapper.get('id'))
        cell.set('value', wrapper.get('label', ''))
    return {c.get('id'): c for c in root.iter('mxCell')}


def position(element):
    return float(element.get('x', '0')), float(element.get('y', '0'))


def line_of(edge, origin):
    """Linjens stil och punkter, räknade från origin, så att två ritningars teckenförklaringar går att jämföra."""
    points = tuple((p.get('as'), round(position(p)[0] - origin[0], 1), round(position(p)[1] - origin[1], 1))
                   for p in edge.iter('mxPoint') if p.get('as') != 'offset')
    return tuple(sorted(style_of(edge).items())), points


def legend_rows(cells):
    """[(radens text, glyfens linje räknad från texten)] uppifrån och ned. Glyfen är None när den saknas."""
    texts = [(position(c.find('mxGeometry')), i, c) for i, c in cells.items() if i.startswith('leg-x')]
    rows = []
    for origin, cid, cell in sorted(texts, key=lambda t: t[0][1]):
        glyph = cells.get(cid.replace('leg-x', 'leg-g'))
        rows.append((plain(cell.get('value')), None if glyph is None else line_of(glyph, origin)))
    return rows


def legend_lines(cells):
    """Varje lös linje i teckenförklaringen (glyferna och skiljestrecket), räknad från rubriken leg-t."""
    if 'leg-t' not in cells:
        return set()
    origin = position(cells['leg-t'].find('mxGeometry'))
    return {line_of(c, origin) for c in cells.values()
            if c.get('edge') == '1' and c.get('source') is None and c.get('target') is None}


def divider(edge, box):
    """Sant när linjen ligger inne i sin ruta: båda ändarna inom rutans bredd och höjd."""
    width, height = float(box.get('width')), float(box.get('height'))
    return all(0 <= x <= width and 0 <= y <= height for x, y in (position(p) for p in edge.iter('mxPoint')))


def check_legend(cells):
    """Teckenförklaringen ska vara den i Produkt begreppsmodell, rad för rad med glyf."""
    expected = legend_rows(model_cells(open(LEGEND_SOURCE, encoding='utf-8').read()))
    if not expected:
        fail(f'teckenförklaringen kan inte prövas: {LEGEND_SOURCE} har inga rader')
        return
    shown = legend_rows(cells)
    glyphs = dict(shown)
    for text, glyph in expected:
        if glyphs.get(text) is None:
            fail(f'teckenförklaringen saknar raden "{text}" med sin glyf')
        elif glyphs[text] != glyph:
            fail(f'teckenförklaringen: glyfen vid "{text}" är inte den i Produkt begreppsmodell')
    if [t for t, _ in shown] != [t for t, _ in expected]:
        fail(f'teckenförklaringens rader är {[t for t, _ in shown]}, i Produkt begreppsmodell {[t for t, _ in expected]}')


def listed_drawings():
    """Mapparna under drawings: i settings.yaml; kommentarer och andra listor räknas inte."""
    lines = open('settings.yaml', encoding='utf-8').read().splitlines()
    folders, inside = [], False
    for line in lines:
        if re.match(r'drawings:\s*(#.*)?$', line):
            inside = True
        elif inside and re.match(r'\s+-\s+\S', line):
            folders.append(line.split('-', 1)[1].split(' #')[0].strip())
        elif inside and re.match(r'\S', line):
            break
    return folders


def image_texts(raw):
    """{cellens id: texten bilden visar för cellen} ur SVG-delen av filen."""
    root = ET.fromstring(raw)
    texts = {}

    def walk(element, current):
        tag = element.tag.rsplit('}', 1)[-1]
        if tag == 'title':  # draw.io:s tips för en cell: syns bara när läsaren håller pekaren över den
            return
        if tag == 'g' and element.get('data-cell-id'):
            current = element.get('data-cell-id')
            texts.setdefault(current, [])
        if current is not None and element.text and element.text.strip():
            texts[current].append(element.text)
        for child in element:
            walk(child, current)
            if current is not None and child.tail and child.tail.strip():
                texts[current].append(child.tail)

    walk(root, None)
    return {cell: ' '.join(' '.join(parts).split()) for cell, parts in texts.items()}, root


def check_image(raw, cells):
    """Bilden ska visa modellens texter och inga pilspetsar på de sex pilarna."""
    try:
        shown, root = image_texts(raw)
    except ET.ParseError as error:
        fail(f'bilden i filen går inte att läsa som SVG ({error})')
        return
    if not shown:
        fail('bilden i filen är tom: den innehåller ingen cell')
        return
    for cell_id, cell in cells.items():
        expected = plain(cell.get('value'))
        if expected and shown.get(cell_id) != expected:
            fail(f'bilden: cellen {cell_id} visar {shown.get(cell_id)!r}, modellen säger {expected!r}')
    arrows = {i for i, c in cells.items() if c.get('edge') == '1' and (c.get('source') or c.get('target'))}
    for element in root.iter():
        cell_id = element.get('data-cell-id')
        if cell_id in arrows:
            # ritas en pilspets är den en sluten bana (…Z) i pilens egen cell
            heads = [p.get('d') for p in element.iter() if p.tag.endswith('path') and (p.get('d') or '').rstrip().endswith('Z')]
            if heads:
                fail(f'bilden: pilen {cell_id} visar en pilspets')


def check_site(name):
    """Bygger sajten till en tillfällig mapp och läser ritningssidan och artikelsidan."""
    if not os.path.exists(INTERLINGUA):
        fail(f'{INTERLINGUA}: finns inte, sajten kan inte byggas')
        return
    encoded = urllib.parse.quote(name)
    with tempfile.TemporaryDirectory(prefix='issue-252-site-') as scratch:
        site = os.path.join(scratch, 'site')
        done = subprocess.run([INTERLINGUA, 'publish', '.', site], capture_output=True, text=True)
        if done.returncode != 0:
            fail(f'interlingua publish föll med slutkod {done.returncode}: {done.stderr.strip()[-200:]}')
            return
        page = open(os.path.join(site, 'drawings', 'index.html'), encoding='utf-8').read()
        on_page = f'/drawing/{FOLDER}/{encoded}' in page
        print(f'Ritningssidan drawings/index.html visar ritningen: {"ja" if on_page else "nej"}')
        if not on_page:
            fail(f'drawings/index.html på den byggda sajten visar inte {name}')
        article_page = os.path.join(site, 'document', ARTICLE, 'index.html')
        if not os.path.exists(article_page):
            fail(f'artikelsidan {ARTICLE} finns inte på den byggda sajten')
            return
        article = open(article_page, encoding='utf-8').read()
        heading = re.search(r'<h2[^>]*>\s*' + re.escape(SECTION[3:]) + r'\s*</h2>(.*?)(?=<h2|\Z)', article, re.S)
        shown = bool(heading) and f'/drawing/{FOLDER}/{encoded}' in heading.group(1)
        print(f'Artikelsidan visar ritningen i "{SECTION[3:]}": {"ja" if shown else "nej"}')
        if not shown:
            fail(f'artikelsidan visar inte {name} i avsnittet {SECTION[3:]}')


def route(cell, abs_pos, src, dst):
    """Linjens punkter från källans fästpunkt till målets, för en ortogonal pil: [(x, y), ...]."""
    style = style_of(cell)
    needed = ('exitX', 'exitY', 'entryX', 'entryY')
    if any(k not in style for k in needed):
        return None
    points = []
    for concept, kx, ky in ((src, 'exitX', 'exitY'), (dst, 'entryX', 'entryY')):
        x, y, w, h = abs_pos[concept]
        points.append((x + float(style[kx]) * w, y + float(style[ky]) * h))
    start, end = points
    bends = [(float(p.get('x')), float(p.get('y'))) for p in cell.iter('mxPoint') if p.get('as') is None and p.get('x')]
    side = lambda fx, fy: 'v' if float(fy) in (0.0, 1.0) else 'h'
    leaves = side(style['exitX'], style['exitY'])
    arrives = side(style['entryX'], style['entryY'])
    if start[0] == end[0] or start[1] == end[1]:
        return [start, end]
    if leaves != arrives:
        corner = (start[0], end[1]) if leaves == 'v' else (end[0], start[1])
        return [start, corner, end]
    # samma axel i båda ändar men sidled emellan: en vägpunkt, annars mitt emellan
    if leaves == 'v':
        y = bends[0][1] if bends else (start[1] + end[1]) / 2
        return [start, (start[0], y), (end[0], y), end]
    x = bends[0][0] if bends else (start[0] + end[0]) / 2
    return [start, (x, start[1]), (x, end[1]), end]


def direction_at(points, fraction):
    """Hållet (▶ ◀ ▲ ▼) på det stycke av linjen som ligger på fraction (0 vid källan, 1 vid målet) av längden."""
    lengths = [abs(b[0] - a[0]) + abs(b[1] - a[1]) for a, b in zip(points, points[1:])]
    at = fraction * sum(lengths)
    for (a, b), length in zip(zip(points, points[1:]), lengths):
        if at <= length or (a, b) == (points[-2], points[-1]):
            dx, dy = b[0] - a[0], b[1] - a[1]
            if dx:
                return '▶' if dx > 0 else '◀'
            return '▼' if dy > 0 else '▲'
        at -= length
    return None


def label_fraction(label_cell):
    """Var på linjen texten sitter: draw.io:s x för en kantetikett går från -1 vid källan till 1 vid målet."""
    geometry = label_cell.find('mxGeometry')
    return (float(geometry.get('x', '0')) + 1) / 2


def check_export(path, raw):
    """Bilden är den som draw.io ger när det exporterar den inbäddade ritningen (som issue-293-karta.py)."""
    content = html.unescape(re.search(r'content="([^"]+)"', raw).group(1))
    with tempfile.TemporaryDirectory(prefix='issue-252-export-') as scratch:
        source, target = os.path.join(scratch, 'ritning.drawio'), os.path.join(scratch, 'ritning.svg')
        open(source, 'w', encoding='utf-8').write(content + '\n')
        done = subprocess.run(['xvfb-run', '-a', 'timeout', '180', 'drawio', '--no-sandbox', '--disable-gpu',
                               '--password-store=basic', '--export', '--format', 'svg', '--embed-diagram',
                               '--svg-theme', 'light', '--output', target, source], capture_output=True, text=True)
        if done.returncode or not os.path.isfile(target):
            fail(f'draw.io kunde inte exportera ritningen: {(done.stderr or done.stdout).strip()[-200:]}')
            return None
        exported = re.sub(r'(<svg [^>]*)style="[^"]*"', lambda m: m.group(1) + HEADER,
                          open(target, encoding='utf-8').read(), count=1)
    same = exported == raw
    if not same:
        position = next((i for i, (a, b) in enumerate(zip(exported, raw)) if a != b), min(len(exported), len(raw)))
        fail(f'bilden är inte den som draw.io ger för den inbäddade ritningen (första skillnaden vid tecken {position})')
    return same


def main():
    path = sys.argv[1] if len(sys.argv) > 1 else DRAWING
    if FOLDER not in listed_drawings():
        fail(f'settings.yaml: {FOLDER} står inte under drawings:')
    try:
        raw = open(path, encoding='utf-8').read()
        cells = model_cells(raw)
    except (OSError, AttributeError, ET.ParseError) as error:
        print(f'FALLER:\n- {path}: går inte att läsa som redigerbar ritning ({type(error).__name__})')
        return 1
    geom = lambda c: c.find('mxGeometry')

    # rutor: gruppens id-cell och termcell
    group_of, abs_pos = {}, {}
    for cid, cell in cells.items():
        if cell.get('style') == 'group':
            kids = [k for k in cells.values() if k.get('parent') == cid]
            texts = [plain(k.get('value')) for k in kids if k.get('vertex') == '1' and k.get('value')]
            concept = next((t for t in texts if re.fullmatch(r'C-\d+', t)), None)
            if concept:
                group_of[cid] = concept
                g = geom(cell)
                abs_pos[concept] = (float(g.get('x')), float(g.get('y')), float(g.get('width')), float(g.get('height')))
                term = next((t for t in texts if t != concept and not t.startswith(('vad ', 'det ', 'upp', 'nyt', 'kom', 'var'))), None)
                if BOXES.get(concept) != term:
                    fail(f'{concept}: rutans term är {term!r}, ska vara {BOXES.get(concept)!r}')
    for concept in BOXES:
        if concept not in abs_pos:
            fail(f'{concept} ({BOXES[concept]}): rutan saknas')

    # perspektiven
    for cid, cell in cells.items():
        label = plain(cell.get('value'))
        if label in FRAMES:
            g = geom(cell)
            x, y, w, h = (float(g.get(k)) for k in ('x', 'y', 'width', 'height'))
            inside = {c for c, (bx, by, bw, bh) in abs_pos.items() if x <= bx and bx + bw <= x + w and y <= by and by + bh <= y + h}
            if inside != FRAMES[label]:
                fail(f'{label}: innehåller {sorted(inside)}, ska innehålla {sorted(FRAMES[label])}')
    for frame in FRAMES:
        if not any(plain(c.get('value')) == frame for c in cells.values()):
            fail(f'{frame}: ramen saknas')

    def box_of(cell_id):
        """Rutans begrepp för en pils ände: gruppen själv eller en cell i gruppen."""
        if cell_id in group_of:
            return group_of[cell_id]
        return group_of.get(cells[cell_id].get('parent')) if cell_id in cells else None

    # pilar: varje kant i modellen, i vilket lager eller vilken grupp som helst. En kant utan källa och mål är
    # bara tillåten utan text, som skiljelinje inne i en ruta eller som en linje i teckenförklaringen.
    source_cells = model_cells(open(LEGEND_SOURCE, encoding='utf-8').read())
    reference_lines = legend_lines(source_cells)
    legend_origin = position(geom(cells['leg-t'])) if 'leg-t' in cells else None
    found, unseen = [], []
    for cid, cell in cells.items():
        if cell.get('edge') != '1':
            continue
        # pilens texter: i celler under pilen och i pilen själv
        labels = [k for k in [c for c in cells.values() if c.get('parent') == cid] + [cell] if plain(k.get('value'))]
        if cell.get('source') is None and cell.get('target') is None:
            in_box = cell.get('parent') in group_of and divider(cell, geom(cells[cell.get('parent')]))
            in_legend = legend_origin is not None and line_of(cell, legend_origin) in reference_lines
            if labels or not (in_box or in_legend):
                fail(f'pilen {cid}: har en lös ände')
            continue
        src, dst = box_of(cell.get('source')), box_of(cell.get('target'))
        label = plain(labels[0].get('value')) if labels else ''
        if src is None or dst is None:
            fail(f'pilen {cid}: har en lös ände')
            continue
        if not label:
            fail(f'pilen {cid} ({src} -> {dst}): saknar text')
        if len(labels) > 1:
            fail(f'pilen {cid} ({src} -> {dst}): har {len(labels)} texter ({", ".join(repr(plain(k.get("value"))) for k in labels)}), ska ha en')
        style = style_of(cell)
        if has_head(style):
            hollow = style.get('endArrow') == 'block' and style.get('endFill') == '0'
            fail(f'pilen {cid} ({src} -> {dst}): har en pilspets' +
                 (' med ofylld triangel, som betyder Är en typ av, specialiserar (C-063)' if hollow else '') +
                 '; en association ritas utan spets')
        unseen_line = style.get('strokeColor') == 'none'
        if unseen_line:
            fail(f'pilen {cid} ({src} -> {dst}): strecket syns inte (strokeColor=none)')
        name, triangle = reading(label)
        if label and triangle is None:
            fail(f'pilen {cid} ({src} -> {dst}): texten {label!r} saknar lästriangeln på rätt sida (◀ före ordet, ▶ ▲ ▼ efter)')
        if triangle:
            points = route(cell, abs_pos, src, dst)
            if points is None:
                fail(f'pilen {cid} ({src} -> {dst}): saknar exitX/exitY/entryX/entryY, så hållet för lästriangeln kan inte räknas ut')
            else:
                expected = direction_at(points, label_fraction(labels[0]))
                if triangle != expected:
                    fail(f'pilen {cid} ({src} -> {dst}): lästriangeln {triangle} pekar åt fel håll; på det stycke av linjen '
                         f'där texten sitter går linjen från källan mot målet åt {expected}')
        found.append((src, dst, name.lower()))
        if unseen_line:
            unseen.append(found[-1])
    print(f'Pilar i {path}: {len(found)}')
    for src, dst, label in found:
        carried = (dst, label) in associative(src)
        print(f'{BOXES.get(src)} ({src}) --[{label}]--> {BOXES.get(dst)} ({dst})   bärs av concepts/{src}: associative {label} -> {dst}: {"ja" if carried else "NEJ"}')
        if not carried:
            fail(f'pilen {src} --[{label}]--> {dst}: ingen relation med den texten och det målet i concepts/{src}')
    for arrow in ARROWS:
        if found.count(arrow) != 1:
            fail(f'pilen {arrow[0]} --[{arrow[2]}]--> {arrow[1]} finns {found.count(arrow)} gånger, ska finnas en')
    for arrow in found:
        if arrow not in ARROWS:
            fail(f'pilen {arrow[0]} --[{arrow[2]}]--> {arrow[1]} ska inte finnas')
    seen = [a for a in found if a not in unseen]
    print('Väg 1: Produkt (C-014) -> Lösning (C-055) -> Verksamhetsförmåga (C-069):',
          'ritad' if all(a in seen for a in ARROWS[:2]) else 'SAKNAS')
    print('Väg 2: Värdeerbjudande (C-148) -> Produkt (C-014); Värdeström (C-190) -> Värdeerbjudande (C-148), -> Verksamhetsförmåga (C-069):',
          'ritad' if all(a in seen for a in ARROWS[2:5]) else 'SAKNAS')

    # teckenförklaringen
    check_legend(cells)
    print('Teckenförklaringen är den i Produkt begreppsmodell:', 'ja' if not any('teckenförklaringen' in f for f in failures) else 'nej')

    # bilden i filen
    check_image(raw, cells)
    print('Bilden i filen visar modellens texter och inga pilspetsar:', 'ja' if not any(f.startswith('bilden') for f in failures) else 'nej')
    same = check_export(path, raw)
    print('Bilden i filen är den som draw.io ger för den inbäddade ritningen:', 'ja' if same else 'nej')

    # sajten
    check_site(DRAWING.split('/')[-1])

    if failures:
        print('FALLER:')
        for f in failures:
            print(f'- {f}')
        return 1
    print('Provet håller.')
    return 0


sys.exit(main())
