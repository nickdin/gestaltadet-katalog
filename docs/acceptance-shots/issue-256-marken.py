"""issue-256-marken.py: prov för ärende #256, kört från lagrets rot.

    python3 docs/acceptance-shots/issue-256-marken.py [--fil KARTA]

KARTA är kartan över Ta fram statistik, som standard `layout/Exempel/Ta fram statistik karta.drawio.svg`. Växeln finns för
att provet ska kunna köras på ändrade kopior, som docs/acceptance-shots/issue-256-fel-kopior.py skriver.

Provet har tre delar och faller (slutkod 1) om någon av dem faller:

1. Bilden. Filen utan den inbäddade ritningen, attributet `content` i rot-`<svg>`, är byte för byte
   docs/acceptance-shots/issue-256-bild.golden.svg, bilden som fanns före märkena.
2. Märkena. Ritningen har exakt de märken ärendet ber om: rutans ram har rutans namn och typ utan begreppsnummer,
   bakgrundsramen, teckenförklaringens rubrik och texter och varje rutas namnrad, typrad och text är utsmyckning, och
   varje pil har den typ och det åtkomstläge som dess ord kräver. Inget annat är märkt, och kartan med fynd är omärkt.
3. Inläsningen. En kopia av lagret får ett element och en föreslagen beskrivning, och `interlingua import drawio`
   läser kartan in i den. Provet räknar vad som skrevs: 15 nya element, 21 relationer, ingen utan typ, och en kö utan
   öppna frågor.

Del 3 kräver interlingua; sökvägen kan sättas med miljövariabeln INTERLINGUA. Den arbetar i en tillfällig kopia och
ändrar ingenting i lagret.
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
MAP_FINDINGS = Path('layout/Exempel/Ta fram statistik karta med fynd.drawio.svg')
GOLDEN = Path(__file__).with_name('issue-256-bild.golden.svg')
INTERLINGUA = os.environ.get('INTERLINGUA', str(Path.home() / 'Devbox/interlingua/.venv/bin/interlingua'))

# Rutorna: grupp -> (namn, typ utan begreppsnummer).
BOXES = {
    'f-analys': ('Ta fram statistik', 'Verksamhetsfunktion'),
    'o-ansokan': ('Ansökan', 'Informationsobjekt'),
    'o-beslut': ('Beslut', 'Informationsobjekt'),
    'o-foretradare': ('Företrädare', 'Informationsobjekt'),
    'o-forening': ('Förening', 'Informationsobjekt'),
    'o-utbetalning': ('Utbetalning', 'Informationsobjekt'),
    'o-per-kommun': ('Utbetalningar per kommun', 'Informationsobjekt'),
    'o-risk': ('Riskindikator per förening', 'Informationsobjekt'),
    'r-kopior': ('Tabellerna i datalagret', 'Representation'),
    'r-excel': ('Excelfil', 'Representation'),
    's-datalager': ('Datalagret', 'Lagringsyta'),
    's-grupprum': ('Grupprummet', 'Lagringsyta'),
    'a-plattform': ('Myndighetens analysplattform', 'Applikation'),
    'a-arende': ('Ärendesystemet', 'Applikation'),
    'a-register': ('Föreningsregistret', 'Applikation'),
}
LEGEND_TEXTS = ['legend-title', 'legend-t0', 'legend-t1', 'legend-t2', 'legend-t3']
# Pilens ord -> (typ, åtkomstläge). Typ None: pilen får inget typmärke, ordet räcker.
WORDS = {
    'läser': ('har åtkomst till', 'read'),
    'skriver': ('har åtkomst till', 'write'),
    'ger form åt': ('associeras med', None),
    'tillhandahåller': ('associeras med', None),
    'aggregerar': (None, None),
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
    stripped, _ = split_content(MAP)
    golden = GOLDEN.read_bytes().decode('utf-8')
    same = stripped == golden
    print(f'bilden: filen utan ritning är {len(stripped)} tecken, facit {len(golden)}, '
          f'{"lika" if same else "OLIKA"}')
    if not same:
        position = next((i for i, (a, b) in enumerate(zip(stripped, golden)) if a != b), min(len(stripped), len(golden)))
        fail(f'bilden skiljer sig från facit vid tecken {position}')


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
    print(f'märkena: {len(wanted)} märkta celler väntas, {wrong} med fel märken, {len(missing)} saknas; '
          + ', '.join(f'{n} {name}' for name, n in sorted(counts.items())))
    # Ordbitarna och linjerna är inte märkta (de fångas ovan), och kartan med fynd är orörd.
    _, findings = split_content(MAP_FINDINGS)
    marked_findings = len(re.findall(r'<object|decoration=', findings))
    print(f'kartan med fynd: {marked_findings} märken')
    if marked_findings:
        fail('kartan med fynd har märken')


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
    print(f'kön efter match: {open_questions} öppna frågor, {kinds["candidate"]} termkandidater (väntas, en per nytt element), '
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
    with tempfile.TemporaryDirectory(prefix='issue-256-') as scratch:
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
        print(f'inläsningen: exit {imported.returncode}, sista raden: {last}')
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
        print(f'lagret efter inläsningen: {len(elements)} nya element, {len(relations)} relationer, '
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
        expected = {'C-095 använder': 1, 'C-099 associeras med': 7, 'C-100 aggregerar': 4,
                    'C-101 har åtkomst till, read': 6, 'C-101 har åtkomst till, write': 3}
        if dict(kinds) != expected:
            fail(f'relationerna per typ är {dict(kinds)}, ska vara {expected}')


def main():
    global MAP
    if sys.argv[1:2] == ['--fil'] and len(sys.argv) == 3:
        MAP = Path(sys.argv[2])
    elif sys.argv[1:]:
        sys.exit('Användning: issue-256-marken.py [--fil KARTA]')
    print(f'Kartan läses ur {MAP}.\n')
    check_image()
    check_marks()
    check_import()
    if failures:
        print('\nFALLER:')
        print('\n'.join(f'- {f}' for f in failures[:12]) + (f'\n- ... och {len(failures) - 12} till' if len(failures) > 12 else ''))
        sys.exit(1)
    print('\nHÅLLER: bilden är den förra, märkena är de som ärendet ber om, och kartan läses in som 15 element och 21 relationer.')


main()
