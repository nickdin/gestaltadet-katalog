"""issue-252-vagar.py: prov för ärende #252, kört från lagrets rot.

Läser ritningen med de två vägarna från Produkt (C-014) till Verksamhetsförmåga (C-069) och skriver ut
varje pil som 'från --[text]--> till', med relationen i begreppets front matter som bär den.
Valfritt argument: en annan ritning att pröva i stället (en trasig kopia).
Provet faller (slutkod 1) om

- ritningens mapp inte står under drawings: i settings.yaml, eller ritningen inte går att läsa,
- en av de sex rutorna saknas eller har fel id eller term,
- Strategiperspektivet (C-108) inte innehåller förmågan, värdeströmmen, värdeerbjudandet och värdet,
  Verksamhetsperspektivet (C-109) inte innehåller produkten, eller lösningen ligger i något perspektiv,
- en pil saknar text, har lös ände, eller saknar relation i begreppets front matter (relation, text och mål ska stämma),
- väg 1 (produkt -> lösning -> förmåga) eller väg 2 (värdeerbjudande -> produkt, värdeström -> värdeerbjudande,
  värdeström -> förmåga) inte är ritad med exakt de pilarna, eller en pil ritas utöver dem,
- artikeln inte bäddar in ritningen i avsnittet Förmågan och värdeströmmen.
"""
import glob
import html
import re
import sys
import xml.etree.ElementTree as ET

DRAWING = 'layout/Arkitektur/Arkitektur två vägar från produkt till förmåga.drawio.svg'
ARTICLE = 'docs/verksamhetsformagan-och-dess-grannar.md'
SECTION = '## Förmågan och värdeströmmen'

BOXES = {'C-069': 'Verksamhetsförmåga', 'C-190': 'Värdeström', 'C-148': 'Värdeerbjudande',
         'C-195': 'Värde', 'C-055': 'Lösning', 'C-014': 'Produkt'}
FRAMES = {'STRATEGIPERSPEKTIV (C-108)': {'C-069', 'C-190', 'C-148', 'C-195'},
          'VERKSAMHETSPERSPEKTIV (C-109)': {'C-014'}}
# De sex pilarna: från, till, text. Väg 1 först, sedan väg 2.
ARROWS = [
    ('C-014', 'C-055', 'erbjuds av'), ('C-055', 'C-069', 'realiserar'),
    ('C-148', 'C-014', 'bygger på'), ('C-190', 'C-148', 'realiserar'),
    ('C-190', 'C-069', 'använder'), ('C-190', 'C-195', 'använder'),
]

failures = []


def fail(message):
    failures.append(message)


def plain(value):
    return ' '.join(html.unescape(re.sub('<[^>]+>', ' ', value or '')).split())


def associative(concept_id):
    """[(målets id, text)] ur begreppets associative: i front matter."""
    files = glob.glob(f'concepts/{concept_id} *.md')
    if not files:
        return []
    text = open(files[0], encoding='utf-8').read().split('\n---\n')[0]
    pairs = re.findall(r"concept: [\"']?\[\[(C-\d+)[^\n]*\n\s+label: ([^\n]+)", text)
    return [(c, label.strip()) for c, label in pairs]


def main():
    path = sys.argv[1] if len(sys.argv) > 1 else DRAWING
    settings = open('settings.yaml', encoding='utf-8').read()
    if 'layout/Arkitektur' not in settings:
        fail('settings.yaml: layout/Arkitektur står inte under drawings:')
    try:
        raw = open(path, encoding='utf-8').read()
        content = re.search(r'content="([^"]+)"', raw).group(1)
        root = ET.fromstring(html.unescape(content))
    except (OSError, AttributeError, ET.ParseError) as error:
        print(f'FALLER:\n- {path}: går inte att läsa som redigerbar ritning ({type(error).__name__})')
        return 1
    cells = {c.get('id'): c for c in root.iter('mxCell')}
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

    # pilar
    found = []
    for cid, cell in cells.items():
        if cell.get('edge') != '1' or cell.get('source') is None and cell.get('target') is None and cell.get('parent') != '1':
            continue
        if cell.get('parent') != '1':
            continue
        src = group_of.get(cells[cell.get('source')].get('parent')) if cell.get('source') in cells else None
        dst = group_of.get(cells[cell.get('target')].get('parent')) if cell.get('target') in cells else None
        label = next((plain(k.get('value')).lower() for k in cells.values() if k.get('parent') == cid and k.get('value')), '')
        if src is None or dst is None:
            fail(f'pilen {cid}: har en lös ände')
            continue
        if not label:
            fail(f'pilen {cid} ({src} -> {dst}): saknar text')
        found.append((src, dst, label))
    print(f'Pilar i {path}: {len(found)}')
    for src, dst, label in found:
        carried = (dst, label) in associative(src)
        print(f'{BOXES.get(src)} ({src}) --[{label}]--> {BOXES.get(dst)} ({dst})   bärs av concepts/{src}: associative {label} -> {dst}: {"ja" if carried else "NEJ"}')
        if not carried:
            fail(f'pilen {src} --[{label}]--> {dst}: ingen relation med den texten och det målet i concepts/{src}')
    for arrow in ARROWS:
        if arrow not in found:
            fail(f'pilen {arrow[0]} --[{arrow[2]}]--> {arrow[1]} saknas')
    for arrow in found:
        if arrow not in ARROWS:
            fail(f'pilen {arrow[0]} --[{arrow[2]}]--> {arrow[1]} ska inte finnas')
    print('Väg 1: Produkt (C-014) -> Lösning (C-055) -> Verksamhetsförmåga (C-069):',
          'ritad' if all(a in found for a in ARROWS[:2]) else 'SAKNAS')
    print('Väg 2: Värdeerbjudande (C-148) -> Produkt (C-014); Värdeström (C-190) -> Värdeerbjudande (C-148), -> Verksamhetsförmåga (C-069):',
          'ritad' if all(a in found for a in ARROWS[2:5]) else 'SAKNAS')

    # artikeln
    article = open(ARTICLE, encoding='utf-8').read()
    section = article.split(SECTION)[1].split('\n## ')[0] if SECTION in article else ''
    name = DRAWING.split('/')[-1]
    embedded = bool(re.search(r'!\[[^\]]*\]\(<\.\./layout/Arkitektur/' + re.escape(name) + r'>\)', section))
    print(f'Artikeln bäddar in ritningen i "{SECTION[3:]}": {"ja" if embedded else "nej"}')
    if not embedded:
        fail(f'{ARTICLE}: avsnittet {SECTION[3:]} bäddar inte in {name}')

    if failures:
        print('FALLER:')
        for f in failures:
            print(f'- {f}')
        return 1
    print('Provet håller.')
    return 0


sys.exit(main())
