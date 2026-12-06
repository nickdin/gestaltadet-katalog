"""Prov för ärende #293, kartan Ta fram statistik karta, kört från lagrets rot.

    python3 docs/acceptance-shots/issue-293-karta.py [--fil KARTA]

KARTA är kartan över Ta fram statistik, som standard `layout/Exempel/Ta fram statistik karta.drawio.svg`. Växeln finns för
att provet ska kunna köras på felaktiga kopior av kartan.

Provet är issue-256-marken.py med två ändringar: det jämför kartan med begreppen i `concepts/`, och det väntar sig kartan
som beslut 100 ger, med Utbetalningar per kommun som rapport och Riskindikator per förening som något funktionen skapar.
Det faller (slutkod 1) om något av detta inte stämmer:

1. Bilden är den som den inbäddade ritningen ger. Provet exporterar den inbäddade ritningen med draw.io (under xvfb-run)
   och jämför med filen tecken för tecken.
2. Märkena. Varje märke är det som ärendet #256 och interlingua #1478 ber om, och typmärket på varje ruta är termen i
   begreppet som rutans typrad pekar på. Rutan Utbetalningar per kommun har typraden Representation (C-085) och märket
   Representation, inte Informationsobjekt (C-060).
3. Begreppen. Utbetalningar per kommun är Sammanställning (C-162), och begreppet har Representation (C-085) som överordnat.
   Varje pil "ger form åt" går från en representation till ett informationsobjekt, och Representation (C-085) har den
   relationen i `concepts/`. Rutan ger form åt Utbetalning och Förening och har ingen pil "aggregerar". Funktionen skapar (C-223)
   Riskindikator per förening och har ingen pil "skriver" dit, och en pil "skapar" bär inget åtkomstläge.
   Rutan står i raden för representationer.
4. Inläsningen. `interlingua import drawio` läser kartan in i en föreslagen beskrivning på en kopia av lagret: 15 nya
   element, 21 relationer och ingen utan typ, och en kö utan frågor om en okänd relation.

Del 4 kräver interlingua; sökvägen kan sättas med miljövariabeln INTERLINGUA. Den arbetar i en tillfällig kopia och ändrar
ingenting i lagret.
"""
import html
import os
import re
import shutil
import subprocess
import sys
import tempfile
import xml.etree.ElementTree as ET
from collections import Counter
from pathlib import Path

DEFAULT_MAP = Path('layout/Exempel/Ta fram statistik karta.drawio.svg')
MAP = DEFAULT_MAP
MARKED = True
MAP_FINDINGS = Path('layout/Exempel/Ta fram statistik karta med fynd.drawio.svg')
HEADER = 'style="background: #f5f5f5; background-color: #f5f5f5; color-scheme: light;"'
INTERLINGUA = os.environ.get('INTERLINGUA', str(Path.home() / 'Devbox/interlingua/.venv/bin/interlingua'))

# Rutorna: grupp -> (namn, typ utan begreppsnummer).
BOXES = {
    'f-analys': ('Ta fram statistik', 'Verksamhetsfunktion'),
    'o-ansokan': ('Ansökan', 'Informationsobjekt'),
    'o-beslut': ('Beslut', 'Informationsobjekt'),
    'o-foretradare': ('Företrädare', 'Informationsobjekt'),
    'o-forening': ('Förening', 'Informationsobjekt'),
    'o-utbetalning': ('Utbetalning', 'Informationsobjekt'),
    'o-per-kommun': ('Utbetalningar per kommun', 'Representation'),
    'o-risk': ('Riskindikator per förening', 'Informationsobjekt'),
    'r-kopior': ('Tabellerna i datalagret', 'Representation'),
    'r-excel': ('Excelfil', 'Representation'),
    's-datalager': ('Datalagret', 'Lagringsyta'),
    's-grupprum': ('Grupprummet', 'Lagringsyta'),
    'a-plattform': ('Myndighetens analysplattform', 'Applikation'),
    'a-arende': ('Ärendesystemet', 'Applikation'),
    'a-register': ('Föreningsregistret', 'Applikation'),
}
LEGEND_TEXTS = ['legend-title', 'legend-t0', 'legend-t1', 'legend-t2', 'legend-t3', 'legend-t6']
# Pilens ord -> (typ, åtkomstläge). Typ None: pilen får inget typmärke, ordet räcker.
WORDS = {
    'läser': ('har åtkomst till', 'read'),
    'skriver': ('har åtkomst till', 'write'),
    'ger form åt': ('associeras med', None),
    'tillhandahåller': ('associeras med', None),
    'aggregerar': (None, None),
    'skapar': ('skapar', None),
    'använder': (None, None),
}
MARK_NAMES = {'label', 'type', 'decoration', 'access', 'id'}

failures = []


def fail(message):
    failures.append(message)


def plain(value):
    return ' '.join(html.unescape(re.sub('<[^>]+>', ' ', value or '')).split())


def split_content(path):
    """(filen utan `content`, den inbäddade ritningen som text)."""
    svg = Path(path).read_text(encoding='utf-8')
    found = list(re.finditer(r' content="([^"]*)"', svg))
    if len(found) != 1:
        sys.exit(f'{path}: {len(found)} attribut content, inte ett')
    return svg[:found[0].start()] + svg[found[0].end():], html.unescape(found[0].group(1))


def cells_of(content):
    """Ritningens celler: id -> (märkena på omslaget som en ordlista, tomt om cellen saknar omslag, cellen)."""
    root = ET.fromstring(content).find('.//root')
    cells = {}
    for child in root:
        if child.tag == 'object':
            inner = child.find('mxCell')
            cells[child.get('id')] = (dict(child.attrib), inner)
        elif child.tag == 'mxCell':
            cells[child.get('id')] = ({}, child)
    return cells


def check_image():
    """Bilden är den som den inbäddade ritningen ger: draw.io exporterar ritningen och filen blir densamma."""
    svg = MAP.read_text(encoding='utf-8')
    _, drawing = split_content(MAP)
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
        position = next((i for i, (a, b) in enumerate(zip(exported, svg)) if a != b), min(len(exported), len(svg)))
        fail(f'bilden är inte den som den inbäddade ritningen ger (första skillnaden vid tecken {position})')


def check_marks():
    _, content = split_content(MAP)
    cells = cells_of(content)
    wanted = {}
    for group, (name, kind) in BOXES.items():
        wanted[f'b-{group}'] = {'label': name, 'type': kind}
        for cell in (f't-{group}', f'{group}-id', f'{group}-def'):
            wanted[cell] = {'decoration': 'true'}
    wanted['frame'] = {'decoration': 'true'}
    for cell in LEGEND_TEXTS:
        wanted[cell] = {'decoration': 'true'}
    # Pilens ord är värdet i barncellen <pil>-l.
    arrows = [i for i, (_, cell) in cells.items() if cell.get('edge') == '1' and cell.get('source')]
    for arrow in arrows:
        # Ordbiten kan vara ett omslag, då ligger texten i omslagets label.
        piece = cells[f'{arrow}-l']
        word = plain(piece[0].get('label', piece[1].get('value')))
        if word not in WORDS:
            fail(f'pilen {arrow} har ordet "{word}", som provet inte känner')
            continue
        kind, access = WORDS[word]
        marks = {}
        if kind:
            marks['type'] = kind
        if access:
            marks['access'] = access
        if marks:
            wanted[arrow] = marks

    wrong = 0
    for cell_id, (attributes, cell) in sorted(cells.items()):
        if cell_id in ('0', '1'):
            continue
        marks = {k: v for k, v in attributes.items() if k not in ('label', 'id')}
        if cell_id.startswith('b-'):
            marks['label'] = attributes.get('label')
        if set(attributes) - MARK_NAMES:
            fail(f'{cell_id}: omslaget har attribut provet inte känner: {sorted(set(attributes) - MARK_NAMES)}')
        expected = wanted.get(cell_id, {})
        if marks != expected:
            wrong += 1
            fail(f'{cell_id}: märkena är {marks or "inga"}, ska vara {expected or "inga"}')
    missing = sorted(set(wanted) - set(cells))
    for cell_id in missing:
        fail(f'{cell_id}: cellen finns inte i ritningen')
    counts = Counter(('ram med namn och typ' if 'type' in v and 'label' in v else
                      'utsmyckning' if 'decoration' in v else
                      'pil med typ och åtkomst' if 'access' in v else 'pil med typ') for v in wanted.values())
    print(f'2. Märkena: {len(wanted)} märkta celler väntas, {wrong} med fel märken, {len(missing)} saknas; '
          + ', '.join(f'{n} {name}' for name, n in sorted(counts.items())))
    # Ordbitarna och linjerna är inte märkta (de fångas ovan). Ärende #293 har ändrat kartan med fynd; provet läser bara att den inte har några dolda märken.
    _, findings = split_content(MAP_FINDINGS)
    marked_findings = len(re.findall(r'<object|decoration=', findings))
    print(f'2. Kartan med fynd: {marked_findings} märken')
    if marked_findings:
        fail('kartan med fynd har märken')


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


def check_store():
    """Kartan mot begreppen: typraderna, pilarna och rutans plats."""
    store = concepts()
    _, content = split_content(MAP)
    cells = cells_of(content)

    def plain_text(cell_id):
        attributes, cell = cells[cell_id]
        return plain(attributes.get('label', cell.get('value')))

    # Varje ruta: typraden pekar på ett begrepp, och typmärket är begreppets term.
    concept_of = {}
    for group in BOXES:
        row = re.fullmatch(r'(.+) \((C-\d+)\)', plain_text(f'{group}-id'))
        if not row:
            fail(f'{group}: typraden "{plain_text(group + "-id")}" har inte formen "Term (C-nnn)"')
            continue
        term, cid = row.groups()
        concept_of[f'b-{group}'] = cid
        mark = cells[f'b-{group}'][0].get('type')
        if cid not in store or store[cid]['term'] != term:
            fail(f'{group}: typraden säger {term} ({cid}), och begreppet {cid} heter {store.get(cid, {}).get("term")}')
        elif mark != term:
            fail(f'{group}: typraden säger {term} ({cid}), men det dolda märket säger {mark}')
    box = 'b-o-per-kommun'
    row = concept_of.get(box)
    mark = cells[box][0].get('type')
    print(f'3. Utbetalningar per kommun: typraden säger {store[row]["term"] if row else "inget"} ({row}), märket '
          f'säger {mark}')
    if row != 'C-085' or mark != 'Representation':
        fail(f'Utbetalningar per kommun har typraden {row} och märket {mark}, ska vara C-085 och Representation')
    if not related(store, 'C-162', 'C-085', 'generic'):
        fail('begreppet Sammanställning (C-162) har inte Representation (C-085) som överordnat')
    sammanstallning = 'rapporten är en Sammanställning (C-162), som har Representation (C-085) som överordnat'
    print(f'3. Begreppen: {sammanstallning}: {"ja" if related(store, "C-162", "C-085", "generic") else "nej"}')

    # Pilarna: källa, mål, ord och märken.
    arrows = []
    for cell_id, (attributes, cell) in cells.items():
        if cell.get('edge') == '1' and cell.get('source') and cell_id in cells:
            piece = cells.get(f'{cell_id}-l')
            word = plain(piece[0].get('label', piece[1].get('value'))) if piece else ''
            arrows.append({'id': cell_id, 'source': cell.get('source'), 'target': cell.get('target'), 'word': word,
                           'type': attributes.get('type'), 'access': attributes.get('access')})
    wrong = 0
    for a in arrows:
        source, target = concept_of.get(a['source']), concept_of.get(a['target'])
        if a['word'] == 'ger form åt':
            if not (source and target and related(store, source, target, 'associative', 'ger form åt')):
                wrong += 1
                fail(f'pilen {a["id"]} "ger form åt" går från {source} till {target}, och begreppet har ingen sådan relation')
        elif a['word'] == 'skapar':
            ok = (source == 'C-158' and target == 'C-060' and related(store, 'C-157', 'C-060', 'associative', 'skapar')
                  and 'verksamhetsbeteende ([[C-157' in store['C-158']['text'])
            if not ok:
                wrong += 1
                fail(f'pilen {a["id"]} "skapar" går från {source} till {target}, och begreppen ger ingen sådan relation')
        elif a['word'] in ('läser', 'skriver') and target in ('C-060', 'C-085', 'C-165'):
            names = {'C-060': 'informationsobjekt ([[C-060', 'C-085': 'representation ([[C-085', 'C-165': 'lagringsyta ([[C-165'}
            if names[target] not in store['C-101']['text']:
                wrong += 1
                fail(f'pilen {a["id"]} "{a["word"]}" går till {target}, och har åtkomst till (C-101) nämner inte det målet')
    print(f'3. Pilarna: {len(arrows)} pilar, {wrong} som begreppen inte har')

    out_of_box = sorted((a['target'], a['word']) for a in arrows if a['source'] == box)
    print(f'3. Pilar ut ur Utbetalningar per kommun: {out_of_box}')
    if out_of_box != [('b-o-forening', 'ger form åt'), ('b-o-utbetalning', 'ger form åt')]:
        fail(f'pilarna ut ur Utbetalningar per kommun är {out_of_box}, ska vara "ger form åt" till Utbetalning och Förening')
    risk = sorted((a['source'], a['word'], a['type'], a['access']) for a in arrows if a['target'] == 'b-o-risk'
                  and a['source'] == 'b-f-analys')
    print(f'3. Pilar från Ta fram statistik till Riskindikator per förening: {[(w, t, x) for _, w, t, x in risk]}')
    if [(w, t, x) for _, w, t, x in risk] != [('skapar', 'skapar' if MARKED else None, None)]:
        fail(f'pilarna från funktionen till Riskindikator per förening är {risk}, ska vara en pil "skapar" utan åtkomstläge')
    y_box = cells['o-per-kommun'][1].find('mxGeometry').get('y')
    y_row = cells['r-kopior'][1].find('mxGeometry').get('y')
    print(f'3. Rutan står {y_box} i höjdled, raden för representationer {y_row}')
    if y_box != y_row:
        fail(f'Utbetalningar per kommun står i höjd {y_box}, raden för representationer i {y_row}')


def run(arguments, cwd):
    return subprocess.run(arguments, cwd=cwd, capture_output=True, text=True)


def front(path):
    return path.read_text(encoding='utf-8').split('---')[1]


def check_queue(store, git):
    """Kön efter `interlingua match`: inga frågor om en okänd relation eller en okänd form eller typ.

    Inläsningen skriver aldrig i kön; bara `match` gör det. Provet kör därför `match` på kopian efter inläsningen. En okänd
    relationstyp eller elementtyp i ett märke avvisar inläsningen med exit 2 (det fångas i check_import). En pil med ett ord
    som inte matchar någon relationstyp kommer in utan typ, och `match` lägger då en fråga `term (unknown relation)`. De nya
    elementen får var sin fråga `term (candidate)`; de väntas och räknas bara.
    """
    run(['git', 'add', '-A'], store)
    run(git + ['commit', '-qm', 'inläsning'], store)
    matched = run([INTERLINGUA, 'match', '.'], store)
    print(f'match: exit {matched.returncode}')
    if matched.returncode:
        fail(f'match slutade med {matched.returncode}: {matched.stderr.strip() or matched.stdout.strip()}')
        return
    kinds = Counter()
    for line in matched.stdout.splitlines():
        found = re.match(r'(Q-\d+) (term|\S+) \(([^)]+)\) (\S+)', line)
        if found:
            kinds[found.group(3)] += 1
            if found.group(3) != 'candidate':
                fail(f'kön har en fråga som inte är en termkandidat: {line.strip()}')
    queue = store / 'queue.yaml'
    text = queue.read_text(encoding='utf-8') if queue.is_file() else ''
    open_questions = text.count('status: open')
    about_relation = len(re.findall(r'^\s+relation: ', text, re.M))
    print(f'4. Kön efter match: {open_questions} öppna frågor, {kinds["candidate"]} termkandidater (väntas, en per nytt element), '
          f'{sum(n for k, n in kinds.items() if k != "candidate")} andra frågor, {about_relation} frågor om en relation')
    if about_relation:
        fail(f'{about_relation} frågor i kön gäller en relation (okänd relation), ska vara 0')
    if open_questions != kinds['candidate']:
        fail(f'{open_questions} öppna frågor i kön men {kinds["candidate"]} termkandidater i utskriften från match')
    if kinds['candidate'] != 15:
        fail(f'{kinds["candidate"]} termkandidater, ska vara 15 (en per nytt element)')


def check_import():
    if not Path(INTERLINGUA).is_file():
        fail(f'interlingua finns inte på {INTERLINGUA}')
        return
    git = ['git', '-c', 'user.name=prov', '-c', 'user.email=prov@example.org']
    with tempfile.TemporaryDirectory(prefix='issue-293-') as scratch:
        store = Path(scratch) / 'lager'
        cloned = run(['git', 'clone', '-q', str(Path.cwd()), str(store)], None)
        if cloned.returncode:
            fail(f'kopian av lagret gick inte att göra: {cloned.stderr.strip()}')
            return
        # Kopian är lagrets senaste commit; kartan som provas läggs över den, så att --fil och ocommittade ändringar läses.
        shutil.copyfile(MAP, store / DEFAULT_MAP)
        object_made = run([INTERLINGUA, 'element', 'new', '.', '--name', 'Uppföljning', '--type', 'C-008',
                           '--level', 'conceptual', '--description', 'Området som följer upp bidragen.'], store)
        object_id = re.search(r'wrote (E-\d+)', object_made.stdout)
        if not object_id:
            fail(f'provets föremål gick inte att skriva: {object_made.stdout.strip()} {object_made.stderr.strip()}')
            return
        run(['git', 'add', 'elements'], store)
        run(git + ['commit', '-qm', 'föremål'], store)
        described = run([INTERLINGUA, 'description', 'new', '.', '--object', object_id.group(1), '--kind', 'current-state',
                         '--as-of', '2026-12', '--level', 'conceptual', '--owner', 'Chefen för Analysenheten',
                         '--title', 'Informationen i Ta fram statistik, nuläge', '--element', object_id.group(1)], store)
        description = re.search(r'wrote (D-\d+)', described.stdout)
        if not description:
            fail(f'beskrivningen gick inte att skriva: {described.stdout.strip()} {described.stderr.strip()}')
            return
        run(['git', 'add', 'descriptions'], store)
        run(git + ['commit', '-qm', 'beskrivning'], store)
        before = {p.name for p in (store / 'elements').glob('*.md')}
        imported = run([INTERLINGUA, 'import', 'drawio', '.', str(DEFAULT_MAP), '--description', description.group(1)], store)
        last = (imported.stdout.strip().splitlines() or [''])[-1]
        print(f'4. Inläsningen: exit {imported.returncode}, sista raden: {last}')
        if imported.returncode:
            print(f'  stderr: {imported.stderr.strip()}')
            fail(f'inläsningen slutade med {imported.returncode}: {imported.stderr.strip() or last}')
            return
        elements = [p for p in (store / 'elements').glob('*.md') if p.name not in before]
        relations = sorted((store / 'relations').glob('*.md'))
        untyped = [p.name for p in relations if not re.search(r"^type: ", front(p), re.M)]
        kinds = Counter()
        for path in relations:
            head = front(path)
            kind = re.search(r"^type: '\[\[(C-\d+ [^\]]+)\]\]'", head, re.M)
            mode = re.search(r'^access: (\S+)', head, re.M)
            kinds[(kind.group(1) if kind else 'ingen typ') + (f', {mode.group(1)}' if mode else '')] += 1
        print(f'4. Lagret efter inläsningen: {len(elements)} nya element, {len(relations)} relationer, '
              f'{len(untyped)} relationer utan typ')
        for kind, count in sorted(kinds.items()):
            print(f'  {count} {kind}')
        if len(elements) != 15:
            fail(f'{len(elements)} nya element, ska vara 15')
        if len(relations) != 21:
            fail(f'{len(relations)} relationer, ska vara 21')
        if untyped:
            fail(f'{len(untyped)} relationer utan typ: {untyped[:3]}')
        check_queue(store, git)
        expected = {'C-095 använder': 1, 'C-099 associeras med': 9, 'C-100 aggregerar': 2,
                    'C-101 har åtkomst till, read': 6, 'C-101 har åtkomst till, write': 2, 'C-223 skapar': 1}
        if dict(kinds) != expected:
            fail(f'relationerna per typ är {dict(kinds)}, ska vara {expected}')


def main():
    global MAP
    if sys.argv[1:2] == ['--fil'] and len(sys.argv) == 3:
        MAP = Path(sys.argv[2])
    elif sys.argv[1:]:
        sys.exit('Användning: issue-293-karta.py [--fil KARTA]')
    print(f'Kartan läses ur {MAP}.\n')
    check_image()
    check_marks()
    check_store()
    check_import()
    if failures:
        print('\nFALLER:')
        print('\n'.join(f'- {f}' for f in failures[:12]) + (f'\n- ... och {len(failures) - 12} till' if len(failures) > 12 else ''))
        sys.exit(1)
    print('\nHÅLLER: bilden är den inbäddade ritningens, märkena stämmer med typraderna och begreppen, Utbetalningar per kommun är en '
          'Representation (C-085) som ger form åt Utbetalning och Förening, funktionen skapar Riskindikator per förening, och '
          'kartan läses in som 15 element och 21 relationer.')


main()
