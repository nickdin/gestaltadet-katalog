"""Prov för ärendena #190 och #302: Lösningsstyrning (C-047) ses inte längre från Produkt (C-014).

Provet är issue-190-relation.py med en rättelse: det läser också celler som ligger i ett omslag. draw.io lägger en cell i
ett <object> när cellen har egna egenskaper, och då sitter cellens id och text på omslaget. Det gamla provet såg inte
en sådan pil och räknade 678 pilar där ritningarna har 694. Det gamla provet är ett daterat prov och står kvar.

Körs från lagrets rot:

    python3 docs/acceptance-shots/issue-302-ses-fran.py

Provet letar efter relationen på två ställen och slutar med slutkod 1 och raden FALLER om den finns kvar:

1. Begreppet Lösningsstyrning (C-047) har ingen relation med etiketten "ses från" och ingen
   relation alls till Produkt (C-014), varken med eller utan etikett.
2. Ingen ritning under layout/ har en pil med texten "ses från", och ingen pil mellan en ruta
   Lösningsstyrning och en ruta Produkt.

Provet visar också tre saker som ärendet säger ska stå kvar, och faller om någon av dem saknas:
relationen "avgränsas av" Lösning (C-055), definitionen, och anmärkningens länk till Produkt (C-014).
"""
import glob
import html
import re
import sys
import xml.etree.ElementTree as ET

CONCEPT = 'C-047'
PRODUCT = 'C-014'
LABEL = 'ses från'
DEFINITION = 'objektbaserad styrning där styrobjektet är en lösning'

faults = []


def fault(text):
    faults.append(text)
    print(f'  FEL: {text}')


def plain(markup):
    """A cell's text without markup and with single spaces."""
    return ' '.join(html.unescape(re.sub(r'<[^>]+>', ' ', markup or '')).split())


def relations_of(front):
    """Every relation in a concept's front matter as (kind, concept id, term, label)."""
    found = []
    kind = None
    for line in front.split('\n'):
        key = re.match(r'^(generic|partitive|associative):', line)
        if key:
            kind = key.group(1)
        elif re.match(r'^\S', line):
            kind = None
        link = re.search(r"\[\[(C-\d+) ([^\]|]+)", line)
        if kind and link:
            found.append([kind, link.group(1), link.group(2), None])
        label = re.match(r'^\s+label:\s*(.*)$', line)
        if kind and label and found:
            found[-1][3] = label.group(1).strip().strip('\'"')
    return found


def concept():
    paths = glob.glob(f'concepts/{CONCEPT} *.md')
    if len(paths) != 1:
        fault(f'väntade en fil concepts/{CONCEPT} *.md, fann {len(paths)}')
        return
    path = paths[0]
    text = open(path, encoding='utf-8').read()
    front, body = text.split('\n---\n', 1)
    relations = relations_of(front)
    print(f'{path}: {len(relations)} relationer')
    for kind, cid, term, label in relations:
        print(f'  {kind}: {term} ({cid})' + (f', etikett "{label}"' if label else ''))
    for kind, cid, term, label in relations:
        if label == LABEL:
            fault(f'relationen "{LABEL}" {term} ({cid}) står kvar')
        elif cid == PRODUCT:
            fault(f'en relation till {term} ({cid}) står kvar' + (f' med etiketten "{label}"' if label else ' utan etikett'))
    if not any(cid == 'C-055' and label == 'avgränsas av' for _, cid, _, label in relations):
        fault('relationen "avgränsas av" Lösning (C-055) saknas')
    if f'\ndefinition: {DEFINITION}\n' not in front + '\n':
        fault('definitionen i front matter är ändrad')
    if f'**Definition:** {DEFINITION}\n' not in body:
        fault('raden **Definition:** är ändrad')
    remark = body.split('## Anmärkning', 1)[-1].split('\n## ', 1)[0]
    if f'Produkten ([[{PRODUCT} Produkt]]) är inget styrobjekt' not in remark:
        fault(f'anmärkningens text om Produkt ({PRODUCT}) saknas')
    else:
        print(f'  anmärkningen länkar till Produkt ({PRODUCT}) i texten')


def cells_of(model):
    """Ritningens celler, id -> (cell, cellens egen text). Ett omslag ger sitt id och sin etikett åt cellen i det."""
    cells = {}
    for wrapper in model.iter('object'):
        for cell in wrapper.findall('mxCell'):
            cells[wrapper.get('id')] = (cell, plain(wrapper.get('label')))
    for cell in model.iter('mxCell'):
        if not any(cell is own[0] for own in cells.values()):
            cells[cell.get('id')] = (cell, plain(cell.get('value')))
    return cells


def box_text(cells, cell_id):
    """The text of the box an arrow ends in: the cell's own, its children's and its group's."""
    if cell_id not in cells:
        return ''
    cell, own = cells[cell_id]
    group = cell.get('parent')
    texts = [own]
    texts += [text for c, text in cells.values() if c.get('parent') == cell_id]
    if group in cells and cells[group][0].find('mxGeometry') is not None:
        texts += [text for c, text in cells.values() if c.get('parent') == group and c.get('edge') != '1']
    return ' '.join(t for t in texts if t)


def drawings():
    paths = sorted(glob.glob('layout/**/*.drawio.svg', recursive=True))
    if not paths:
        fault('inga ritningar under layout/')
    arrows = 0
    hits = 0
    for path in paths:
        try:
            model = ET.fromstring(ET.fromstring(open(path, encoding='utf-8').read()).attrib['content'])
        except (ET.ParseError, KeyError) as error:
            fault(f'{path}: går inte att läsa som redigerbar ritning ({type(error).__name__})')
            continue
        cells = cells_of(model)
        for cell_id, (cell, own) in cells.items():
            if cell.get('edge') != '1':
                continue
            arrows += 1
            words = ' '.join([own] + [text for c, text in cells.values() if c.get('parent') == cell_id])
            ends = [box_text(cells, cell.get('source')), box_text(cells, cell.get('target'))]
            between = any('Lösningsstyrning' in a and 'Produkt' in b and 'Produktion' not in b for a, b in (ends, ends[::-1]))
            if LABEL in words.lower() or between:
                hits += 1
                fault(f'{path}: pilen {cell_id} "{words.strip()}" mellan "{ends[0]}" och "{ends[1]}" visar relationen')
    print(f'layout/: {len(paths)} ritningar, {arrows} pilar, {hits} som visar relationen')


def main():
    concept()
    drawings()
    if faults:
        print(f'FALLER: {len(faults)} fel.')
        return 1
    print(f'HÅLLER: Lösningsstyrning ({CONCEPT}) har ingen relation "{LABEL}" Produkt ({PRODUCT}), och ingen ritning visar den.')
    return 0


if __name__ == '__main__':
    sys.exit(main())
