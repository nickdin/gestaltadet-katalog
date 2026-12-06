"""Prov för ärende #293, kartan Ta fram statistik karta med fynd, kört från lagrets rot.

    python3 docs/acceptance-shots/issue-293-karta-med-fynd.py [--fil KARTA]

KARTA är `layout/Exempel/Ta fram statistik karta med fynd.drawio.svg` som standard. Växeln finns för att provet ska kunna
köras på felaktiga kopior av kartan.

Kartan med fynd har inga dolda märken och ska inte få några. Provet läser det som syns och jämför med begreppen i
`concepts/`, och faller (slutkod 1) om något av detta inte stämmer:

1. Bilden är den som den inbäddade ritningen ger. Provet exporterar den inbäddade ritningen med draw.io (under xvfb-run)
   och jämför med filen tecken för tecken.
2. Kartan har inga märken: inget `<object>`-omslag och inget `decoration`.
3. Typraden i varje ruta är ett begrepp i `concepts/`, och termen stämmer. Utbetalningar per kommun har typraden
   Representation (C-085), och begreppet Sammanställning (C-162) har Representation (C-085) som överordnat.
4. Utbetalningar per kommun står i raden för representationer, och fyndmärket 4 sitter kvar på rutans övre högra hörn.
5. Pilarna. Varje pil "ger form åt" går från en representation till ett informationsobjekt, och Representation (C-085) har den
   relationen i `concepts/`. Rutan ger form åt Utbetalning och Förening och har ingen pil "aggregerar". Funktionen skapar (C-223)
   Riskindikator per förening och har ingen pil "skriver" dit.
6. Teckenförklaringen har raden "skapar (C-223)", och raden om aggregerar säger inte längre "satt samman av".
"""
import html
import re
import subprocess
import sys
import tempfile
import xml.etree.ElementTree as ET
from pathlib import Path

MAP = Path('layout/Exempel/Ta fram statistik karta med fynd.drawio.svg')
HEADER = 'style="background: #f5f5f5; background-color: #f5f5f5; color-scheme: light;"'
BOXES = ['f-analys', 'o-ansokan', 'o-beslut', 'o-foretradare', 'o-forening', 'o-utbetalning', 'o-per-kommun', 'o-risk',
         'r-kopior', 'r-excel', 's-datalager', 's-grupprum', 'a-plattform', 'a-arende', 'a-register']

failures = []


def fail(message):
    failures.append(message)


def plain(value):
    return ' '.join(html.unescape(re.sub('<[^>]+>', ' ', value or '')).split())


def concepts():
    """Alla begrepp i concepts/: id -> term, överordnade, relationer och hela texten."""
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


def related(store, source, target, kind, label=None):
    return any(k == kind and other == target and (label is None or text == label)
               for k, other, text in store[source]['relations'])


def check_picture(svg, drawing):
    """Bilden är den som den inbäddade ritningen ger: draw.io exporterar ritningen och filen blir densamma."""
    with tempfile.TemporaryDirectory(prefix='issue-293-') as scratch:
        source = Path(scratch) / 'ritning.drawio'
        target = Path(scratch) / 'ritning.svg'
        source.write_text(drawing + '\n', encoding='utf-8')
        done = subprocess.run(['xvfb-run', '-a', 'timeout', '180', 'drawio', '--no-sandbox', '--disable-gpu', '--password-store=basic', '--export',
                               '--format', 'svg', '--embed-diagram', '--svg-theme', 'light', '--output', str(target),
                               str(source)], capture_output=True, text=True)
        if done.returncode or not target.is_file():
            fail(f'draw.io kunde inte exportera ritningen: {done.stderr.strip() or done.stdout.strip()}')
            return
        exported = re.sub(r'(<svg [^>]*)style="[^"]*"', lambda m: m.group(1) + HEADER,
                          target.read_text(encoding='utf-8'), count=1)
    same = exported == svg
    print(f'1. Bilden: filen är {len(svg)} tecken, exporten av den inbäddade ritningen {len(exported)}, '
          f'{"lika" if same else "OLIKA"}')
    if not same:
        at = next((i for i, (a, b) in enumerate(zip(exported, svg)) if a != b), min(len(exported), len(svg)))
        fail(f'bilden är inte den som den inbäddade ritningen ger (första skillnaden vid tecken {at})')


def main():
    global MAP
    if sys.argv[1:2] == ['--fil'] and len(sys.argv) == 3:
        MAP = Path(sys.argv[2])
    elif sys.argv[1:]:
        sys.exit('Användning: issue-293-karta-med-fynd.py [--fil KARTA]')
    print(f'Kartan läses ur {MAP}.\n')
    svg = MAP.read_text(encoding='utf-8')
    found = re.findall(r' content="([^"]*)"', svg)
    if len(found) != 1:
        sys.exit(f'{MAP}: {len(found)} attribut content, inte ett')
    drawing = html.unescape(found[0])
    check_picture(svg, drawing)

    marks = len(re.findall(r'<object|decoration=', drawing))
    print(f'2. Märken: {marks}')
    if marks:
        fail(f'kartan har {marks} märken, ska ha inga')

    store = concepts()
    root = ET.fromstring(drawing).find('.//root')
    cells = {c.get('id'): c for c in root.iter('mxCell') if c.get('id')}

    def text(cell_id):
        return plain(cells[cell_id].get('value')) if cell_id in cells else ''

    concept_of = {}
    for group in BOXES:
        row = re.fullmatch(r'(.+) \((C-\d+)\)', text(f'{group}-id'))
        if not row:
            fail(f'{group}: typraden "{text(group + "-id")}" har inte formen "Term (C-nnn)"')
            continue
        term, cid = row.groups()
        concept_of[f'b-{group}'] = cid
        if cid not in store or store[cid]['term'] != term:
            fail(f'{group}: typraden säger {term} ({cid}), och begreppet {cid} heter {store.get(cid, {}).get("term")}')
    box = concept_of.get('b-o-per-kommun')
    print(f'3. Utbetalningar per kommun: typraden säger {store[box]["term"] if box in store else "inget"} ({box}); '
          f'Sammanställning (C-162) har Representation (C-085) som överordnat: '
          f'{"ja" if related(store, "C-162", "C-085", "generic") else "nej"}')
    if box != 'C-085':
        fail(f'Utbetalningar per kommun har typraden {box}, ska vara C-085 Representation')
    if not related(store, 'C-162', 'C-085', 'generic'):
        fail('begreppet Sammanställning (C-162) har inte Representation (C-085) som överordnat')

    group_y = lambda group: cells[group].find('mxGeometry').get('y')
    group_x = lambda group: cells[group].find('mxGeometry').get('x')
    marker = cells['marker-5'].find('mxGeometry')
    corner = (float(group_x('o-per-kommun')) + 198, float(group_y('o-per-kommun')) - 12)
    placed = (float(marker.get('x')), float(marker.get('y')))
    print(f'4. Rutan står {group_y("o-per-kommun")} i höjdled, raden för representationer {group_y("r-kopior")}; '
          f'fyndmärket 4 står {placed}, hörnet {corner}')
    if group_y('o-per-kommun') != group_y('r-kopior'):
        fail(f'Utbetalningar per kommun står i höjd {group_y("o-per-kommun")}, raden för representationer i {group_y("r-kopior")}')
    if placed != corner:
        fail(f'fyndmärket 4 står {placed}, ska stå på rutans hörn {corner}')

    arrows = []
    for cell_id, cell in cells.items():
        if cell.get('edge') == '1' and cell.get('source'):
            arrows.append({'id': cell_id, 'source': cell.get('source'), 'target': cell.get('target'),
                           'word': text(f'{cell_id}-l')})
    wrong = 0
    for a in arrows:
        source, target = concept_of.get(a['source']), concept_of.get(a['target'])
        if a['word'] == 'ger form åt' and not (source and target and related(store, source, target, 'associative', 'ger form åt')):
            wrong += 1
            fail(f'pilen {a["id"]} "ger form åt" går från {source} till {target}, och begreppet har ingen sådan relation')
        if a['word'] == 'skapar':
            ok = (source == 'C-158' and target == 'C-060' and related(store, 'C-157', 'C-060', 'associative', 'skapar')
                  and 'verksamhetsbeteende ([[C-157' in store['C-158']['text'])
            if not ok:
                wrong += 1
                fail(f'pilen {a["id"]} "skapar" går från {source} till {target}, och begreppen ger ingen sådan relation')
    print(f'5. Pilarna: {len(arrows)} pilar, {wrong} som begreppen inte har')
    out_of_box = sorted((a['target'], a['word']) for a in arrows if a['source'] == 'b-o-per-kommun')
    print(f'5. Pilar ut ur Utbetalningar per kommun: {out_of_box}')
    if out_of_box != [('b-o-forening', 'ger form åt'), ('b-o-utbetalning', 'ger form åt')]:
        fail(f'pilarna ut ur Utbetalningar per kommun är {out_of_box}, ska vara "ger form åt" till Utbetalning och Förening')
    to_risk = sorted(a['word'] for a in arrows if a['target'] == 'b-o-risk' and a['source'] == 'b-f-analys')
    print(f'5. Pilar från Ta fram statistik till Riskindikator per förening: {to_risk}')
    if to_risk != ['skapar']:
        fail(f'pilarna från funktionen till Riskindikator per förening är {to_risk}, ska vara en pil "skapar"')

    legend = [text(i) for i in cells if i.startswith('legend-t')]
    print(f'6. Teckenförklaringen: "skapar (C-223)" {"finns" if "skapar (C-223)" in legend else "saknas"}; '
          f'"satt samman av" {"finns kvar" if any("satt samman av" in t for t in legend) else "finns inte"}')
    if 'skapar (C-223)' not in legend:
        fail('teckenförklaringen har ingen rad "skapar (C-223)"')
    if any('satt samman av' in t for t in legend):
        fail('teckenförklaringen säger fortfarande "satt samman av"')

    if failures:
        print('\nFALLER:')
        print('\n'.join(f'- {f}' for f in failures[:12]) + (f'\n- ... och {len(failures) - 12} till' if len(failures) > 12 else ''))
        sys.exit(1)
    print('\nHÅLLER: bilden är den inbäddade ritningens, kartan har inga märken, Utbetalningar per kommun är en Representation '
          '(C-085) i raden för representationer som ger form åt Utbetalning och Förening, och funktionen skapar Riskindikator per förening.')


main()
