"""Prov för ärende #243: pilen mellan Portfölj (C-011) och Initiativ (C-012) i ritningen
Styrobjekt begreppsmodell är ritad som lagret säger, också i rombens fyllning.

Provet ersätter inte issue-194-pil.py, som står kvar som #194:s daterade utfall. Det här
provet gör det som #194:s prov inte gjorde: det läser sorten ur lagret och låter den
bestämma vilken fyllning romben ska ha.

Körs från katalogens rot utan argument: python3 docs/acceptance-shots/issue-243-pil.py

Provet svarar på fyra frågor och slutar med slutkod 0 bara om alla fyra håller.

1. Vad säger lagret? Delrelationen (partitive) i Initiativ (C-012) kräver en pil med romb
   vid helheten, men skiljer inte aggregerar (C-100) från består av (C-062). Sorten läses
   därför ur meningen "Portföljen (C-011) aggregerar sina initiativ" i anmärkningen på
   Initiativ (C-012). Ordet i meningen avgör väntad fyllning: aggregerar ger ofylld romb
   och texten AGGREGERAR, består av ger fylld romb och texten BESTÅR AV. Saknas meningen,
   eller säger den något annat, faller provet.
2. Är pilen i den inbäddade draw.io-ritningen av den sorten? Provet läser pilens stil:
   romben ska sitta i den ände som är fäst vid helhetens ruta, bara där, och ha den
   väntade fyllningen. Pilens text ska vara den väntade.
3. Visar bilden som sajten ser samma sak? Provet läser pilens former i bilden: romben är
   en sluten form med fyra hörn, den ligger närmast helhetens ruta och har den väntade
   fyllningen. Pilens text i bilden ska vara den väntade.
4. Är pilen och dess text orörda utom fyllningen och ordet? Provet jämför dem med
   issue-194-golden.txt, som håller ritningens celler på #194:s bas b1f6fb9. De andra
   cellerna jämförs inte: ärende #160 har ändrat dem sedan dess, och det provet frågar
   om är sorten, inte resten av ritningen.
"""
import html
import json
import re
import sys
import xml.etree.ElementTree as ET
from pathlib import Path

ROOT = Path('.')
DRAWING = 'layout/Styrning/Styrobjekt begreppsmodell.drawio.svg'
GOLDEN = 'docs/acceptance-shots/issue-194-golden.txt'
GOLDEN_PREFIX = 'cell '
PORTFOLIO, INITIATIVE = 'C-011', 'C-012'
OLD_LABEL = 'BESTÅR AV'
# Sorten som meningen i anmärkningen kan säga: ordet -> (väntad fyllning, väntad text, termen med id).
KINDS = {'aggregerar': ('0', 'AGGREGERAR', 'aggregerar (C-100)'),
         'består av': ('1', 'BESTÅR AV', 'består av (C-062)')}
NAMES = {'C-011': 'Portfölj (C-011)', 'C-012': 'Initiativ (C-012)',
         'C-062': 'består av (C-062)', 'C-100': 'aggregerar (C-100)'}
CONCEPT_FILE = 'concepts/C-012 Initiativ.md'
FILL = LABEL = KIND = None  # sätts i steg 1
DIAMONDS = ('diamond', 'diamondThin')

errors = []


def fail(message):
    errors.append(message)
    print('  FEL: ' + message)


def plain(value):
    """Cellens text utan märkning, läsriktningens triangel och extra blanksteg."""
    text = html.unescape(re.sub(r'<[^>]+>', ' ', value or ''))
    return ' '.join(re.sub('[▶◀▲▼]', ' ', text).split())


def named(concept_id):
    """Begreppets id med dess term: "Portfölj (C-011)"."""
    return NAMES.get(concept_id, concept_id)


def kind_in_remark():
    """Sorten som meningen om portföljen säger, med meningens plats: (ord eller None, plats).

    Bara anmärkningen på Initiativ (C-012) läses, från rubriken Anmärkning till nästa rubrik.
    """
    lines = (ROOT / CONCEPT_FILE).read_text(encoding='utf-8').splitlines()
    inside, found = False, []
    for number, line in enumerate(lines, start=1):
        if line.startswith('## '):
            inside = line.strip() == '## Anmärkning'
        if inside:
            found += [(word, f'{CONCEPT_FILE}:{number}') for word in re.findall(
                r'Portföljen \(\[\[C-011 Portfölj\]\]\) (\S+(?: av)?) sina initiativ', line)]
    if len(found) != 1:
        return None, f'{len(found)} meningar om portföljen i anmärkningen'
    return found[0]


def front_matter(concept_id):
    path = next((ROOT / 'concepts').glob(concept_id + ' *.md'))
    return path.as_posix(), path.read_text(encoding='utf-8').split('---')[1].splitlines()


def relation_in_store(a, b):
    """Säger hur lagret binder ihop a och b: en lista av (sort, helhet, del, plats).

    Delrelationen står hos delen, under nyckeln partitive. En associerad relation står
    under nyckeln associative hos det begrepp den utgår från.
    """
    found = []
    for part, whole in ((a, b), (b, a)):
        name, lines = front_matter(part)
        key = None
        for number, line in enumerate(lines, start=1):
            top = re.match(r'^([a-z_]+):', line)
            if top:
                key = top.group(1)
            if f'[[{whole} ' not in line:
                continue
            if key == 'partitive':
                found.append(('delrelation', whole, part, f'{name}:{number}'))
            elif key == 'associative':
                found.append(('associerad relation', None, None, f'{name}:{number}'))
    return found


def model_of(text):
    """Den inbäddade draw.io-ritningens celler: id -> cell."""
    content = ET.fromstring(text).attrib['content']
    return {cell.get('id'): cell for cell in ET.fromstring(content).iter('mxCell')}


def box_of(cells, cell_id):
    """Begreppets id för rutan som cellen är eller ligger i, annars None."""
    groups = {cell.get('parent'): plain(cell.get('value'))
              for cell in cells.values() if re.fullmatch(r'C-\d+', plain(cell.get('value')))}
    cell = cells.get(cell_id)
    return None if cell is None else groups.get(cell_id) or groups.get(cell.get('parent'))


def style_of(cell):
    pairs = [part.split('=', 1) for part in (cell.get('style') or '').split(';') if '=' in part]
    return dict(pairs)


def whole_cell(node):
    """Cellen hel, med attributen i fast ordning, så att två avkodningar går att jämföra."""
    return [node.tag, sorted([key, value] for key, value in node.attrib.items()),
            [whole_cell(child) for child in node]]


def golden_cells():
    """Cellerna på basen: id -> cellen hel. Bara rader som börjar med GOLDEN_PREFIX läses.

    Raderna ovanför första cellen, bland dem If wrong och Read back, hoppas över.
    """
    cells = {}
    for line in (ROOT / GOLDEN).read_text(encoding='utf-8').splitlines():
        if line.startswith(GOLDEN_PREFIX):
            cell_id, whole = line[len(GOLDEN_PREFIX):].split('\t', 1)
            cells[cell_id] = json.loads(whole)
    return cells


def attributes(whole, without=()):
    return [pair for pair in whole[1] if pair[0] not in without]


def numbers(text):
    return [float(n) for n in re.findall(r'-?\d+(?:\.\d+)?', text)]


def group_of(picture, cell_id):
    """Formerna som bilden ritar för en cell: texten mellan cellens <g> och nästa cells."""
    start = picture.find(f'data-cell-id="{cell_id}"')
    if start < 0:
        return None
    end = picture.find('data-cell-id="', start + 1)
    return picture[start:end if end > 0 else len(picture)]


def centre_of_box(picture, cell_id):
    rect = re.search(r'<rect[^>]*>', group_of(picture, cell_id) or '')
    if not rect:
        return None
    get = lambda name: float(re.search(rf'\b{name}="([-\d.]+)"', rect.group(0)).group(1))
    return get('x') + get('width') / 2, get('y') + get('height') / 2


def main():
    print(f'1. Lagret mellan {named(PORTFOLIO)} och {named(INITIATIVE)}')
    relations = relation_in_store(PORTFOLIO, INITIATIVE)
    for sort, whole, part, where in relations:
        detail = f', helheten är {named(whole)} och delen {named(part)}' if whole else ''
        print(f'  {sort}{detail}: {where}')
    if [relation[0] for relation in relations] != ['delrelation']:
        fail(f'provet väntar sig exakt en delrelation mellan de två begreppen, lagret har {len(relations)} relationer')
        return finish()
    whole = relations[0][1]
    global FILL, LABEL, KIND
    word, where = kind_in_remark()
    if word is None:
        fail(f'meningen "Portföljen (C-011) aggregerar sina initiativ" saknas i anmärkningen på Initiativ (C-012): {where}')
        return finish()
    print(f'  meningen i anmärkningen säger "{word}": {where}')
    if word not in KINDS:
        fail(f'meningen säger "{word}", men provet känner bara {" och ".join(KINDS)}')
        return finish()
    FILL, LABEL, KIND = KINDS[word]
    print(f'  sorten är {KIND}; pilen ska därför ha: {"ofylld" if FILL == "0" else "fylld"} romb '
          f'vid helheten {named(whole)} och texten {LABEL}')

    print('2. Pilen i den inbäddade draw.io-ritningen')
    text = (ROOT / DRAWING).read_text(encoding='utf-8')
    cells = model_of(text)
    arrows = [cell for cell in cells.values()
              if cell.get('edge') and {box_of(cells, cell.get('source')), box_of(cells, cell.get('target'))}
              == {PORTFOLIO, INITIATIVE}]
    print(f'  pilar mellan de två rutorna: {len(arrows)}')
    if len(arrows) != 1:
        fail(f'ritningen har {len(arrows)} pilar mellan de två rutorna, inte en')
        return finish()
    arrow = arrows[0]
    arrow_id = arrow.get('id')
    style = style_of(arrow)
    ends = {'start': box_of(cells, arrow.get('source')), 'end': box_of(cells, arrow.get('target'))}
    diamond_at = [ends[end] for end in ('start', 'end') if style.get(end + 'Arrow', 'none') in DIAMONDS]
    other_heads = [f'{end}Arrow={style[end + "Arrow"]}' for end in ('start', 'end')
                   if style.get(end + 'Arrow', 'none') not in DIAMONDS + ('none',)]
    print(f'  cell {arrow_id}: startArrow={style.get("startArrow", "saknas")} vid {named(ends["start"])}, '
          f'endArrow={style.get("endArrow", "saknas")} vid {named(ends["end"])}')
    print(f'  romb vid: {", ".join(map(named, diamond_at)) if diamond_at else "ingen ände"}')
    if 'endArrow' not in style:
        fail('pilens stil saknar endArrow, och draw.io ritar då en pilspets i målet')
    if other_heads:
        fail(f'pilen har en pilspets som inte hör till sorten: {", ".join(other_heads)}')
    if diamond_at != [whole]:
        fail(f'lagret har en delrelation med helheten {named(whole)}, men den inbäddade ritningen har romb vid: '
             + (', '.join(map(named, diamond_at)) if diamond_at else 'ingen ände'))
    else:
        end = 'start' if ends['start'] == whole else 'end'
        fill, size = style.get(end + 'Fill', 'saknas'), style.get(end + 'Size', 'saknas')
        print(f'  romben vid {named(whole)}: {end}Fill={fill}, {end}Size={size}')
        if fill != FILL:
            fail(f'romben vid {named(whole)} har {end}Fill={fill} i den inbäddade ritningen, '
                 f'men sorten {KIND} ger {end}Fill={FILL}')
        if size != '12':
            fail(f'romben vid {named(whole)} har {end}Size={size}, inte 12')
    label_cells = [cell for cell in cells.values()
                   if cell.get('parent') == arrow_id and re.search('[A-ZÅÄÖ]{2}', plain(cell.get('value')))]
    words = [plain(cell.get('value')) for cell in label_cells]
    print(f'  pilens text: {", ".join(words) if words else "saknas"}')
    if words != [LABEL]:
        fail(f'pilens text i den inbäddade ritningen är inte {LABEL}, som sorten {KIND} ger')

    print('3. Pilen i bilden som sajten visar')
    picture = re.sub(r'content="[^"]*"', '', text, count=1)
    group = group_of(picture, arrow_id)
    if group is None:
        fail(f'bilden har inga former för cell {arrow_id}')
        return finish()
    paths = re.findall(r'<path d="([^"]+)"([^>]*)>', group)
    closed = [(numbers(d), rest) for d, rest in paths if d.strip().endswith('Z') and len(numbers(d)) == 8]
    print(f'  former i pilen: {len(paths)}, varav slutna med fyra hörn (romber): {len(closed)}')
    centres = {concept: centre_of_box(picture, box) for box, concept in
               ((arrow.get('source'), ends['start']), (arrow.get('target'), ends['end']))}
    near = []
    for corners, rest in closed:
        x, y = sum(corners[0::2]) / 4, sum(corners[1::2]) / 4
        distance = {concept: ((x - cx) ** 2 + (y - cy) ** 2) ** 0.5 for concept, (cx, cy) in centres.items()}
        near.append(min(distance, key=distance.get))
        fill = re.search(r'\bfill="([^"]*)"', rest)
        fill = fill.group(1) if fill else 'saknas'
        print(f'  rombens mitt: ({x:.0f}, {y:.0f}), närmast rutan {named(near[-1])}, fill={fill}')
        if (fill == 'none') != (FILL == '0'):
            fail(f'romben i bilden har fill={fill}, men sorten {KIND} ger '
                 f'{"ofylld romb (fill=none)" if FILL == "0" else "fylld romb"}')
    if near != [whole]:
        fail(f'lagret har en delrelation med helheten {named(whole)}, men bilden har romb vid: '
             + (', '.join(map(named, near)) if near else 'ingen ände'))
    shown = [plain(''.join(re.findall(r'<foreignObject.*?</foreignObject>', group_of(picture, cell.get('id')) or '', re.S)))
             for cell in label_cells]
    print(f'  pilens text i bilden: {", ".join(shown) if shown else "saknas"}')
    if shown != [LABEL]:
        fail(f'pilens text i bilden är inte {LABEL}, som sorten {KIND} ger')

    print(f'4. Pilen och dess text mot {GOLDEN}')
    base = golden_cells()
    now = {cell_id: json.loads(json.dumps(whole_cell(cell))) for cell_id, cell in cells.items()}
    own = [arrow_id] + [cell.get('id') for cell in label_cells]
    print(f'  pilen {arrow_id} och dess text {", ".join(own[1:])} jämförs med celler på basen: {len(base)}')
    if any(cell_id not in base for cell_id in own):
        fail('pilen eller dess text finns inte på basen')
        return finish()
    old_arrow, new_arrow = base[arrow_id], now[arrow_id]
    kept = {
        'ändar, väg och allt utom stilen': (attributes(old_arrow, ('style',)), old_arrow[2])
                                         == (attributes(new_arrow, ('style',)), new_arrow[2]),
        'text, allt utom ordet': all((attributes(base[i], ('value',)), base[i][2])
                                     == (attributes(now[i], ('value',)), now[i][2]) for i in own[1:]),
    }
    for what, same in kept.items():
        print(f'  pilens {what}: {"som på basen" if same else "ÄNDRAD"}')
        if not same:
            fail(f'pilens {what} är inte som på basen')
    old_style, differs = dict(part.split('=', 1) for part in dict(old_arrow[1])['style'].split(';') if '=' in part), []
    for key in sorted(set(old_style) | set(style)):
        if old_style.get(key) != style.get(key):
            differs.append(f'{key}: {old_style.get(key, "saknas")} -> {style.get(key, "saknas")}')
    print('  pilens stil mot basen: ' + ('; '.join(differs) if differs else 'samma'))
    other = [d for d in differs if not re.match(r'(start|end)Fill:', d)]
    if other:
        fail(f'pilens stil är ändrad i annat än rombens fyllning: {"; ".join(other)}')
    old_words = [plain(dict(base[i][1]).get('value')) for i in own[1:]]
    print(f'  pilens text mot basen: {", ".join(old_words)} -> {", ".join(words)}')
    if old_words != [OLD_LABEL]:
        fail(f'pilens text på basen är inte {OLD_LABEL}')
    for i in own[1:]:
        if dict(base[i][1]).get('value') != dict(now[i][1]).get('value', '').replace(words[0], OLD_LABEL):
            fail(f'cell {i} har ändrat mer än ordet {OLD_LABEL}, till exempel läsriktningens triangel')
    return finish()


def finish():
    if errors:
        print(f'FALLER: {len(errors)} fel.')
        return 1
    print(f'HÅLLER: anmärkningen på Initiativ (C-012) säger {KIND}, och pilen är ritad så, '
          f'med {"ofylld" if FILL == "0" else "fylld"} romb vid Portfölj (C-011), '
          'i den inbäddade ritningen och i bilden. Pilen är i övrigt som på #194:s bas.')
    return 0


if __name__ == '__main__':
    sys.exit(main())
