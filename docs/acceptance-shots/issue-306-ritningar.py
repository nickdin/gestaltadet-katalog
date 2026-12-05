"""Prov för ärende #306: de tre ritningarna i ärende #293 har rätt text i rutorna, rätt synligt namn, rätt läsriktning och
rätt multiplicitet, kört från lagrets rot.

    python3 docs/acceptance-shots/issue-306-ritningar.py [--karta FIL] [--fynd FIL] [--modell FIL]

De tre ritningarna är, som standard,

- KARTA   `layout/Exempel/Ta fram statistik karta.drawio.svg`,
- FYND    `layout/Exempel/Ta fram statistik karta med fynd.drawio.svg`,
- MODELL  `layout/Information/Verksamhetsinformation begreppsmodell.drawio.svg`.

Växlarna finns för att provet ska kunna köras på felaktiga kopior av en ritning. Provet kompletterar issue-293-karta.py,
issue-293-karta-med-fynd.py och issue-293-begreppsmodell.py, som släpper igenom sex felaktiga kopior (ärende #306). Det
faller (slutkod 1) om något av detta inte stämmer:

1. Texten under linjen i varje ruta på de två kartorna, cellen `<grupp>-def`, är den text som kartan ska ha. Rutan
   Utbetalningar per kommun är en Sammanställning (C-162) med Linjechef (C-207) som ansvarig, och rutan Riskindikator per
   förening är ett Informationsobjekt (C-060) med Informationsägare (C-167). Varje roll i texten, "Term (C-nnn)", har den
   term som begreppet har i `concepts/`. Texten står också i bilden.
2. Det synliga namnet, cellen `t-<grupp>`, är rutans namn, och på kartan med dolda märken är det samma namn som märket
   på rutans ram, cellen `b-<grupp>`. Namnet står också i bilden.
3. På modellen är läsriktningen den triangel som står vid pilens ord, ▲ ▼ ◀ eller ▶. Provet läser ordet från rutan triangeln
   pekar bort ifrån till rutan den pekar mot, mätt på rutornas plats i ritningen, och begreppet vid den första rutan har
   relationen med det ordet till begreppet vid den andra. En pil "består av" läses från helheten till delen. Varje pil har
   en ruta i båda ändar.
4. På modellen har pilen "består av" från Informationsområde (C-198) till Informationsobjekt (C-060) multipliciteten 1 vid
   området och 0..* vid objektet. Regeln står i begreppet Informationsområde (C-198): varje informationsobjekt ligger i exakt
   ett område, och ett område får stå utan informationsobjekt.
"""
import html
import re
import sys
import xml.etree.ElementTree as ET
from pathlib import Path

KARTA = Path('layout/Exempel/Ta fram statistik karta.drawio.svg')
FYND = Path('layout/Exempel/Ta fram statistik karta med fynd.drawio.svg')
MODELL = Path('layout/Information/Verksamhetsinformation begreppsmodell.drawio.svg')
SVG = '{http://www.w3.org/2000/svg}'
TRIANGLES = '▲▼◀▶'

# Rutorna på kartorna: grupp -> (synligt namn, texten under linjen).
BOXES = {
    'f-analys': ('Ta fram statistik', 'Processägare (C-206): chefen för Analysenheten.'),
    'o-ansokan': ('Ansökan', 'Intern tills beslut. Informationsägare (C-167): chefen för Bidragsenheten.'),
    'o-beslut': ('Beslut', 'Öppen när det är fattat. Informationsägare (C-167): chefen för Bidragsenheten.'),
    'o-foretradare': ('Företrädare', 'Känslig. Informationsägare (C-167): chefen för Register- och tillsynsenheten.'),
    'o-forening': ('Förening', 'Öppen. Informationsägare (C-167): chefen för Register- och tillsynsenheten.'),
    'o-utbetalning': ('Utbetalning', 'Intern. Informationsägare (C-167): chefen för Bidragsenheten.'),
    'o-per-kommun': ('Utbetalningar per kommun', 'Sammanställning (C-162). Öppen. Linjechef (C-207): chefen för Analysenheten.'),
    'o-risk': ('Riskindikator per förening', 'Känslig. Informationsägare (C-167): chefen för Analysenheten.'),
    'r-kopior': ('Tabellerna i datalagret', 'Tabeller med Ansökan, Beslut, Utbetalning, Förening och Företrädare.'),
    'r-excel': ('Excelfil', 'Exporterad av en analytiker.'),
    's-datalager': ('Datalagret', 'En lagringsyta i myndighetens analysplattform.'),
    's-grupprum': ('Grupprummet', 'Hela myndigheten kan öppna det.'),
    'a-plattform': ('Myndighetens analysplattform', 'Hämtar Förening ur Ärendesystemet.'),
    'a-arende': ('Ärendesystemet', 'Handläggarens arbetsyta och myndighetens diarium.'),
    'a-register': ('Föreningsregistret', 'Källan för Förening.'),
}

failures = []


def fail(message):
    failures.append(message)


def plain(value):
    return ' '.join(html.unescape(re.sub('<[^>]+>', ' ', value or '')).split())


def read(path):
    """(den inbäddade ritningens celler: id -> cell, med omslagets text som `text`, och bildens texter)."""
    svg = Path(path).read_text(encoding='utf-8')
    found = re.findall(r' content="([^"]*)"', svg)
    if len(found) != 1:
        sys.exit(f'{path}: {len(found)} attribut content, inte ett')
    root = ET.fromstring(html.unescape(found[0])).find('.//root')
    cells = {}
    for child in root:
        cell = child.find('mxCell') if child.tag == 'object' else child
        cell.set('text', plain(child.get('label') if child.tag == 'object' else child.get('value')))
        if child.tag == 'object':
            cell.set('id', child.get('id'))
            cell.set('label', plain(child.get('label')))
        cells[child.get('id')] = cell
    picture = ET.fromstring(svg.replace(found[0], '', 1))
    texts = {plain(' '.join(node.itertext())) for node in picture.iter(f'{SVG}foreignObject')}
    return cells, texts


def store():
    """Alla begrepp i concepts/: id -> term, relationer och hela texten."""
    found = {}
    for path in sorted(Path('concepts').glob('C-*.md')):
        text = path.read_text(encoding='utf-8')
        head = text.split('---')[1]
        cid = re.search(r'^id: (C-\d+)', head, re.M).group(1)
        term = re.search(r'^term: (.+)$', head, re.M).group(1).strip().strip('\'"')
        relations = []
        kind = None
        for line in head.split('\n'):
            key = re.match(r'^(generic|partitive|associative):', line)
            if key:
                kind = key.group(1)
            elif re.match(r'^\S', line):
                kind = None
            link = re.search(r'\[\[(C-\d+) ', line)
            if kind and link:
                relations.append([kind, link.group(1), None])
            label = re.match(r'^\s+label:\s*(.*)$', line)
            if kind and label and relations:
                relations[-1][2] = label.group(1).strip().strip('\'"')
        found[cid] = {'term': term, 'relations': relations, 'text': text}
    return found


def check_boxes(name, path, concepts, marked):
    cells, picture = read(path)
    wrong = 0
    for group, (box_name, definition) in BOXES.items():
        visible = cells.get(f't-{group}')
        if visible is None or visible.get('text') != box_name:
            wrong += 1
            fail(f'{name}: rutans synliga namn, cellen t-{group}, är "{visible.get("text") if visible is not None else None}", ska vara "{box_name}"')
        elif box_name not in picture:
            wrong += 1
            fail(f'{name}: namnet "{box_name}" står inte i bilden')
        if marked:
            frame = cells.get(f'b-{group}')
            if frame is None or frame.get('label') != box_name:
                wrong += 1
                fail(f'{name}: märket på ramen, cellen b-{group}, är "{frame.get("label") if frame is not None else None}", ska vara "{box_name}"')
        text = cells.get(f'{group}-def')
        if text is None or text.get('text') != definition:
            wrong += 1
            fail(f'{name}: texten under linjen i rutan {box_name}, cellen {group}-def, är "{text.get("text") if text is not None else None}", ska vara "{definition}"')
        elif definition not in picture:
            wrong += 1
            fail(f'{name}: texten "{definition}" i rutan {box_name} står inte i bilden')
        for term, cid in re.findall(r'(\w+) \((C-\d+)\)', definition):
            if concepts.get(cid, {}).get('term') != term:
                wrong += 1
                fail(f'{name}: rutan {box_name} säger {term} ({cid}), och begreppet {cid} heter {concepts.get(cid, {}).get("term")}')
    print(f'{name}: {len(BOXES)} rutor, {wrong} fel i det synliga namnet, märket eller texten under linjen')


def related(concepts, whole, part, word):
    return any(other == part and text == word for _, other, text in concepts[whole]['relations'])


def composed_of(concepts, whole, part):
    """Helheten består av delen: delen har `partitive` till helheten, eller helheten har "består av" till delen."""
    return (any(kind == 'partitive' and other == whole for kind, other, _ in concepts[part]['relations'])
            or related(concepts, whole, part, 'består av'))


def check_model(path, concepts):
    cells, picture = read(path)

    def box_concept(box_id):
        row = cells.get(f'{cells[box_id].get("parent")}-id') if box_id in cells else None
        return row.get('text') if row is not None else None

    def centre(box_id):
        group = cells[cells[box_id].get('parent')].find('mxGeometry')
        return float(group.get('x')) + float(group.get('width')) / 2, float(group.get('y')) + float(group.get('height')) / 2

    arrows = [c for c in cells.values() if c.get('edge') == '1' and c.get('id', '').startswith('e')]
    wrong = 0
    read_count = 0
    for arrow in arrows:
        arrow_id = arrow.get('id')
        source, target = arrow.get('source'), arrow.get('target')
        if source not in cells or target not in cells:
            wrong += 1
            fail(f'modellen: pilen {arrow_id} har en ände som inte sitter på en ruta')
            continue
        who, whom = box_concept(source), box_concept(target)
        labels = [c for c in cells.values() if c.get('parent') == arrow_id and c.get('text') and 'fontStyle=1' not in c.get('style', '')]
        for label in labels:
            if label.get('text') not in picture:
                wrong += 1
                fail(f'modellen: pilens ord "{label.get("text")}" står inte i bilden')
        triangle_labels = [l for l in labels if any(t in l.get('text') for t in TRIANGLES)]
        if len(triangle_labels) != 1:
            if labels:
                wrong += 1
                fail(f'modellen: pilen {arrow_id} har {len(triangle_labels)} ord med triangel, ska ha ett')
            continue
        text = triangle_labels[0].get('text')
        triangle = next(t for t in TRIANGLES if t in text)
        word = text.strip(TRIANGLES + ' ')
        (sx, sy), (tx, ty) = centre(source), centre(target)
        # Triangeln pekar åt det håll ordet läses. Pekar den från källan mot målet läses ordet från begreppet vid källan till
        # begreppet vid målet, och pekar den åt andra hållet läses det från målet till källan.
        forward = {'▲': ty < sy, '▼': ty > sy, '◀': tx < sx, '▶': tx > sx}[triangle]
        backward = {'▲': ty > sy, '▼': ty < sy, '◀': tx > sx, '▶': tx < sx}[triangle]
        if not (forward or backward):
            wrong += 1
            fail(f'modellen: pilen {arrow_id} "{text}" har triangeln {triangle}, och rutorna {who} och {whom} ligger inte över eller bredvid varandra åt det hållet')
            continue
        subject, other = (who, whom) if forward else (whom, who)
        read_count += 1
        if word == 'består av':
            ok = composed_of(concepts, subject, other)
        else:
            ok = related(concepts, subject, other, word)
        if not ok:
            wrong += 1
            fail(f'modellen: pilen {arrow_id} läses "{concepts[subject]["term"]} ({subject}) {word} {concepts[other]["term"]} ({other})", '
                 f'och begreppet {concepts[subject]["term"]} ({subject}) har ingen sådan relation')
    print(f'modellen: {len(arrows)} pilar, {read_count} med läsriktning läst mot ritningens rutor och begreppen, {wrong} fel')

    # Multipliciteten på pilen "består av" från Informationsområde (C-198) till Informationsobjekt (C-060).
    area = concepts['C-198']['text']
    for sentence in ('Varje informationsobjekt ligger direkt i exakt ett område', 'ett område får stå utan informationsobjekt'):
        if sentence not in area:
            fail(f'begreppet Informationsområde (C-198) säger inte längre "{sentence}", så multipliciteten har ingen regel att läsas mot')
    composition = [a for a in arrows if 'startArrow=diamondThin' in a.get('style', '') and 'startFill=1' in a.get('style', '')
                   and (box_concept(a.get('source')), box_concept(a.get('target'))) == ('C-198', 'C-060')]
    marks = {}
    for cell in cells.values():
        if cell.get('edge') != '1' and cell.get('parent') in {a.get('id') for a in arrows} and 'fontStyle=1' in cell.get('style', ''):
            marks.setdefault(cell.get('parent'), []).append((float(cell.find('mxGeometry').get('x', '0')), cell.get('text')))
    if len(composition) != 1:
        fail(f'modellen: {len(composition)} pilar "består av" från Informationsområde (C-198) till Informationsobjekt (C-060), ska vara en')
        return
    own = composition[0].get('id')
    at = {}
    for x, mark in marks.get(own, []):
        at['helheten' if x < 0 else 'delen'] = mark
    print(f'modellen: multipliciteten på pilen {own}: {at.get("helheten")} vid Informationsområde (C-198), {at.get("delen")} vid Informationsobjekt (C-060)')
    if at != {'helheten': '1', 'delen': '0..*'} or len(marks.get(own, [])) != 2:
        fail(f'modellen: multipliciteten på pilen {own} är {at.get("helheten")} vid Informationsområde (C-198) och {at.get("delen")} vid '
             f'Informationsobjekt (C-060), ska vara 1 vid området och 0..* vid objektet')
    for mark in sum(marks.values(), []):
        if mark[1] not in picture:
            fail(f'modellen: multipliciteten {mark[1]} står inte i bilden')


def main():
    paths = {'--karta': KARTA, '--fynd': FYND, '--modell': MODELL}
    args = sys.argv[1:]
    while args:
        if len(args) >= 2 and args[0] in paths:
            paths[args[0]] = Path(args[1])
        else:
            sys.exit('Användning: issue-306-ritningar.py [--karta FIL] [--fynd FIL] [--modell FIL]')
        args = args[2:]
    concepts = store()
    check_boxes('karta', paths['--karta'], concepts, marked=True)
    check_boxes('karta med fynd', paths['--fynd'], concepts, marked=False)
    check_model(paths['--modell'], concepts)
    if failures:
        print('\nFALLER:')
        print('\n'.join(f'- {f}' for f in failures))
        sys.exit(1)
    print('\nHÅLLER: rutornas text och synliga namn stämmer på de två kartorna, och på modellen stämmer läsriktningarna mot begreppen och multipliciteten mot Informationsområde (C-198).')


main()
