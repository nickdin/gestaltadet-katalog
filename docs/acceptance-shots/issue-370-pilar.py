"""issue-370-pilar.py: prov för ärende #370, kört från lagrets rot.

    python3 docs/acceptance-shots/issue-370-pilar.py [--karta FIL] [--fynd FIL]
    python3 docs/acceptance-shots/issue-370-pilar.py --felkopior MAPP

Ärendet ger pilarna "ger form åt" i de två kartorna över Ta fram statistik relationstypen ger form åt (C-232). Förut hade
de typen associeras med (C-099). Provet bär sin egen tabell över vilken pil som har vilken typ: ARROWS och TYPE_OF nedan.

Provet har tre delar och faller (slutkod 1) om någon av dem faller:

1. Bilden. Varje karta är en bild och en inbäddad ritning i samma fil. Provet exporterar den inbäddade ritningen med
   draw.io (under xvfb-run) och kräver att filen blir densamma. Då säger bilden och ritningen samma sak.
2. Pilarna och teckenförklaringen, i båda kartorna. Kartan har exakt pilarna i ARROWS, med samma ord och åt samma håll.
   Varje pils typ är den som TYPE_OF säger. Typen läses på två ställen:
   - i det dolda märket, attributet `type` på pilens `<object>` i den inbäddade ritningen. Märket bär relationstypens
     term utan begreppsnummer, `type="ger form åt"`. Kartan med fynd har inga märken, och där läses bara teckenförklaringen.
   - i teckenförklaringen, på raden som räknar upp pilens ord. Raden läses både i den inbäddade ritningen och i bilden.
   Varje pil "ger form åt" går från en Representation (C-085) till ett Informationsobjekt (C-060).
3. Inläsningen. `interlingua import drawio` läser kartan utan fynd in i en kopia av lagret. Provet räknar relationerna
   per typ: 8 ger form åt (C-232) och 1 associeras med (C-099), pilen "tillhandahåller".

Med `--felkopior MAPP` skriver provet i stället tre felaktiga kopior i MAPP, som provet sedan körs på med `--karta`
eller `--fynd`. Varje kopia är exporterad med draw.io, så att bilden följer ritningen och del 1 håller:

- `karta-en-pil-associeras.drawio.svg`: pilen från Tabellerna i datalagret till Förening har märket "associeras med".
- `karta-pil-vand.drawio.svg`: pilen mellan Excelfil och Riskindikator per förening är vänd.
- `fynd-gammal-rad.drawio.svg`: teckenförklaringen i kartan med fynd säger att ger form åt är associeras med (C-099).

Del 1 och `--felkopior` kräver draw.io, del 3 interlingua. Sökvägen till interlingua kan sättas med miljövariabeln
INTERLINGUA. Provet arbetar i tillfälliga kopior och ändrar ingenting i lagret.
"""
import html
import os
import re
import subprocess
import sys
import tempfile
import xml.etree.ElementTree as ET
from collections import Counter
from pathlib import Path

MAP = Path('layout/Exempel/Ta fram statistik karta.drawio.svg')
MAP_FINDINGS = Path('layout/Exempel/Ta fram statistik karta med fynd.drawio.svg')
INTERLINGUA = os.environ.get('INTERLINGUA', str(Path.home() / 'Devbox/interlingua/.venv/bin/interlingua'))
HEADER = 'style="background: #f5f5f5; background-color: #f5f5f5; color-scheme: light;"'

# Pilens ord -> relationstypen: begreppets id och term.
TYPE_OF = {
    'läser': ('C-101', 'har åtkomst till'),
    'skriver': ('C-101', 'har åtkomst till'),
    'skapar': ('C-223', 'skapar'),
    'aggregerar': ('C-100', 'aggregerar'),
    'använder': ('C-095', 'använder'),
    'ger form åt': ('C-232', 'ger form åt'),
    'tillhandahåller': ('C-099', 'associeras med'),
}
# Pilarna i båda kartorna: från, ordet på pilen, till.
ARROWS = [
    ('Ta fram statistik', 'läser', 'Ansökan'),
    ('Ta fram statistik', 'läser', 'Beslut'),
    ('Ta fram statistik', 'läser', 'Företrädare'),
    ('Ta fram statistik', 'läser', 'Förening'),
    ('Ta fram statistik', 'läser', 'Utbetalning'),
    ('Ta fram statistik', 'läser', 'Datalagret'),
    ('Ta fram statistik', 'skriver', 'Utbetalningar per kommun'),
    ('Ta fram statistik', 'skriver', 'Grupprummet'),
    ('Ta fram statistik', 'skapar', 'Riskindikator per förening'),
    ('Tabellerna i datalagret', 'ger form åt', 'Ansökan'),
    ('Tabellerna i datalagret', 'ger form åt', 'Beslut'),
    ('Tabellerna i datalagret', 'ger form åt', 'Företrädare'),
    ('Tabellerna i datalagret', 'ger form åt', 'Förening'),
    ('Tabellerna i datalagret', 'ger form åt', 'Utbetalning'),
    ('Excelfil', 'ger form åt', 'Riskindikator per förening'),
    ('Utbetalningar per kommun', 'ger form åt', 'Utbetalning'),
    ('Utbetalningar per kommun', 'ger form åt', 'Förening'),
    ('Datalagret', 'aggregerar', 'Tabellerna i datalagret'),
    ('Grupprummet', 'aggregerar', 'Excelfil'),
    ('Myndighetens analysplattform', 'tillhandahåller', 'Datalagret'),
    ('Myndighetens analysplattform', 'använder', 'Ärendesystemet'),
]
# Slagen som en pil "ger form åt" går mellan: från, till.
FORM_KINDS = ('Representation (C-085)', 'Informationsobjekt (C-060)')
# Relationerna per typ när kartan utan fynd är inläst. Åtkomstläget står efter kommat.
IMPORTED = {
    'C-095 använder': 1,
    'C-099 associeras med': 1,
    'C-100 aggregerar': 2,
    'C-101 har åtkomst till, read': 6,
    'C-101 har åtkomst till, write': 2,
    'C-223 skapar': 1,
    'C-232 ger form åt': 8,
}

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
    """Ritningens celler: id -> (märkena på omslaget, tomt om cellen saknar omslag; cellens text; cellen)."""
    root = ET.fromstring(content).find('.//root')
    cells = {}
    for child in root:
        if child.tag == 'object':
            inner = child.find('mxCell')
            marks = {k: v for k, v in child.attrib.items() if k not in ('id', 'label')}
            cells[child.get('id')] = (marks, plain(child.get('label')), inner)
        elif child.tag == 'mxCell':
            cells[child.get('id')] = ({}, plain(child.get('value')), child)
    return cells


def export(drawing):
    """Filen som draw.io skriver av ritningen: bilden med ritningen inbäddad, eller None om exporten faller."""
    with tempfile.TemporaryDirectory(prefix='issue-370-') as scratch:
        source = Path(scratch) / 'ritning.drawio'
        target = Path(scratch) / 'ritning.svg'
        source.write_text(drawing, encoding='utf-8')
        done = subprocess.run(['xvfb-run', '-a', 'timeout', '180', 'drawio', '--no-sandbox', '--disable-gpu',
                               '--password-store=basic', '--export', '--format', 'svg', '--embed-diagram',
                               '--svg-theme', 'light', '--output', str(target), str(source)],
                              capture_output=True, text=True)
        if done.returncode or not target.is_file():
            fail(f'draw.io kunde inte exportera ritningen: {done.stderr.strip() or done.stdout.strip()}')
            return None
        return re.sub(r'(<svg [^>]*)style="[^"]*"', lambda m: m.group(1) + HEADER,
                      target.read_text(encoding='utf-8'), count=1)


def check_image(path):
    svg = Path(path).read_text(encoding='utf-8')
    exported = export(split_content(path)[1])
    if exported is None:
        return
    same = exported == svg
    print(f'1. Bilden i {path}: filen är {len(svg)} tecken, exporten av den inbäddade ritningen {len(exported)}, '
          f'{"lika" if same else "OLIKA"}')
    if not same:
        position = next((i for i, (a, b) in enumerate(zip(exported, svg)) if a != b), min(len(exported), len(svg)))
        fail(f'{path}: bilden är inte den som den inbäddade ritningen ger (första skillnaden vid tecken {position})')


def legend_of(path, picture, cells):
    """Teckenförklaringens rader, ordet på pilen -> 'term (C-nnn)'. Raderna läses i ritningen och i bilden."""
    in_drawing = {i: text for i, (_, text, _) in cells.items() if re.fullmatch(r'legend-t\d+', i)}
    in_picture = {}
    for found in re.finditer(r'<g data-cell-id="(legend-t\d+)">.*?<div style="display: inline-block[^>]*>([^<]*)</div>',
                             picture, re.S):
        in_picture[found.group(1)] = plain(found.group(2))
    if in_drawing != in_picture:
        differing = sorted(i for i in set(in_drawing) | set(in_picture) if in_drawing.get(i) != in_picture.get(i))
        fail(f'{path}: teckenförklaringen i bilden säger annat än ritningen på raderna {differing}')
    rows = {}
    for cell_id, text in sorted(in_drawing.items()):
        parts = text.split(' - ')
        numbered = [part for part in parts if re.search(r'\(C-\d+\)$', part)]
        if len(numbered) != 1:
            continue  # rubriken och raderna om fynd namnger ingen relationstyp
        for word in re.sub(r' \(C-\d+\)$', '', parts[0]).split(', '):
            if word in rows:
                fail(f'{path}: teckenförklaringen har två rader för ordet "{word}"')
            rows[word] = (numbered[0], text)
    return rows


def check_arrows(path):
    picture, content = split_content(path)
    cells = cells_of(content)
    name_of = {i[2:]: text for i, (_, text, _) in cells.items() if i.startswith('t-')}
    kind_of = {i[:-3]: text for i, (_, text, _) in cells.items() if i.endswith('-id')}
    rows = legend_of(path, picture, cells)
    print(f'2. Teckenförklaringen i {path}:')
    for word, (_, text) in rows.items():
        print(f'   {word}: {text}')

    found, lines = [], []
    wrong_marks, wrong_rows = Counter(), Counter()
    for arrow, (marks, _, cell) in cells.items():
        if cell.get('edge') != '1' or not cell.get('source'):
            continue
        source, target = cell.get('source')[2:], cell.get('target')[2:]
        word = cells[f'{arrow}-l'][1]
        found.append((name_of.get(source, source), word, name_of.get(target, target)))
        if word not in TYPE_OF:
            fail(f'{path}: pilen {arrow} har ordet "{word}", som tabellen TYPE_OF inte har')
            continue
        concept_id, term = TYPE_OF[word]
        if not list(Path('concepts').glob(f'{concept_id} {term}.md')):
            fail(f'{path}: relationstypen {term} ({concept_id}) finns inte i concepts/')
        mark = marks.get('type')
        if mark is not None and mark != term:
            wrong_marks[word] += 1
            fail(f'{path}: pilen {arrow} "{word}", {found[-1][0]} -> {found[-1][2]}, har märket type="{mark}", '
                 f'ska vara type="{term}"')
        row = rows.get(word, ('ingen rad', ''))[0]
        if row != f'{term} ({concept_id})':
            wrong_rows[word] += 1
            fail(f'{path}: pilen {arrow} "{word}" är {row} enligt teckenförklaringen, ska vara {term} ({concept_id})')
        if word == 'ger form åt' and (kind_of.get(source), kind_of.get(target)) != FORM_KINDS:
            fail(f'{path}: pilen {arrow} "{word}" går från {kind_of.get(source)} till {kind_of.get(target)}, '
                 f'ska gå från {FORM_KINDS[0]} till {FORM_KINDS[1]}')
        said = f'märke "{mark}"' if mark is not None else 'inget märke'
        lines.append(f'   {found[-1][0]} --[{word}: {row}, {said}]--> {found[-1][2]}')
    print(f'2. Pilar i {path}: {len(found)}')
    print('\n'.join(sorted(lines)))
    for missing in sorted(set(ARROWS) - set(found)):
        fail(f'{path}: pilen {missing[0]} --[{missing[1]}]--> {missing[2]} saknas')
    for extra in sorted(set(found) - set(ARROWS)):
        fail(f'{path}: pilen {extra[0]} --[{extra[1]}]--> {extra[2]} står inte i tabellen ARROWS')
    if len(found) != len(ARROWS):
        fail(f'{path}: {len(found)} pilar, ska vara {len(ARROWS)}')
    form = sum(1 for _, word, _ in found if word == 'ger form åt')
    print(f'2. Pilar "ger form åt" i {path}: {form}, varav {wrong_marks["ger form åt"]} med annat märke än '
          f'"ger form åt" och {wrong_rows["ger form åt"]} som teckenförklaringen ger en annan typ än ger form åt (C-232)')


def run(arguments, cwd):
    return subprocess.run(arguments, cwd=cwd, capture_output=True, text=True)


def check_import(path):
    if not Path(INTERLINGUA).is_file():
        fail(f'interlingua finns inte på {INTERLINGUA}')
        return
    git = ['git', '-c', 'user.name=prov', '-c', 'user.email=prov@example.org']
    with tempfile.TemporaryDirectory(prefix='issue-370-') as scratch:
        store = Path(scratch) / 'lager'
        cloned = run(['git', 'clone', '-q', str(Path.cwd()), str(store)], None)
        if cloned.returncode:
            fail(f'kopian av lagret gick inte att göra: {cloned.stderr.strip()}')
            return
        # Kopian är lagrets senaste commit. Kartan som provas läggs över den och committas, så att --karta läses.
        (store / MAP).write_bytes(Path(path).read_bytes())
        run(['git', 'add', str(MAP)], store)
        run(git + ['commit', '-qm', 'kartan som provas', '--allow-empty'], store)
        made = run([INTERLINGUA, 'element', 'new', '.', '--name', 'Uppföljning', '--type', 'C-008',
                    '--level', 'conceptual', '--description', 'Området som följer upp bidragen.'], store)
        element = re.search(r'wrote (E-\d+)', made.stdout)
        if not element:
            fail(f'provets föremål gick inte att skriva: {made.stdout.strip()} {made.stderr.strip()}')
            return
        run(['git', 'add', 'elements'], store)
        run(git + ['commit', '-qm', 'föremål'], store)
        described = run([INTERLINGUA, 'description', 'new', '.', '--object', element.group(1), '--kind', 'current-state',
                         '--as-of', '2026-12', '--level', 'conceptual', '--owner', 'Chefen för Analysenheten',
                         '--title', 'Informationen i Ta fram statistik, nuläge', '--element', element.group(1)], store)
        description = re.search(r'wrote (D-\d+)', described.stdout)
        if not description:
            fail(f'beskrivningen gick inte att skriva: {described.stdout.strip()} {described.stderr.strip()}')
            return
        run(['git', 'add', 'descriptions'], store)
        run(git + ['commit', '-qm', 'beskrivning'], store)
        imported = run([INTERLINGUA, 'import', 'drawio', '.', str(MAP), '--description', description.group(1)], store)
        last = (imported.stdout.strip().splitlines() or [''])[-1]
        print(f'3. Inläsningen av {path}: exit {imported.returncode}, sista raden: {last}')
        if imported.returncode:
            fail(f'inläsningen slutade med {imported.returncode}: {imported.stderr.strip() or last}')
            return
        kinds, form = Counter(), []
        for relation in sorted((store / 'relations').glob('*.md')):
            head = relation.read_text(encoding='utf-8').split('\n---', 1)[0]
            kind = re.search(r"^type: '\[\[(C-\d+ [^\]]+)\]\]'", head, re.M)
            mode = re.search(r'^access: (\S+)', head, re.M)
            kinds[(kind.group(1) if kind else 'ingen typ') + (f', {mode.group(1)}' if mode else '')] += 1
            if kind and kind.group(1) == 'C-232 ger form åt':
                ends = [re.search(rf"^{end}: '\[\[E-\d+ ([^\]]+)\]\]'", head, re.M).group(1) for end in ('from', 'to')]
                form.append(f'   {ends[0]} ger form åt {ends[1]}')
        print(f'3. Relationerna i lagret efter inläsningen: {sum(kinds.values())}')
        for kind, count in sorted(kinds.items()):
            print(f'   {count} {kind}')
        print('3. Relationerna med typen ger form åt (C-232):' + ('' if form else ' inga'))
        if form:
            print('\n'.join(sorted(form)))
        if dict(kinds) != IMPORTED:
            fail(f'relationerna per typ efter inläsningen är {dict(sorted(kinds.items()))}, ska vara {IMPORTED}')


def write_copy(folder, name, source, change):
    """Skriver en felaktig kopia: ritningen ändras, och draw.io exporterar den så att bilden följer med."""
    drawing = split_content(source)[1]
    changed = change(drawing)
    if changed == drawing:
        sys.exit(f'{name}: ändringen träffade ingenting i {source}')
    exported = export(changed)
    if exported is None:
        sys.exit('\n'.join(failures))
    (folder / name).write_text(exported, encoding='utf-8')
    print(f'skrev {folder / name}')


def turn_excel_arrow(drawing):
    """Vänder pilen e-form-excel: den går från Riskindikator per förening till Excelfil."""
    start = drawing.index('id="e-form-excel"')
    end = drawing.index('</object>', start)
    cell = drawing[start:end]
    cell = cell.replace('source="b-r-excel"', 'source="b-o-risk"').replace('target="b-o-risk"', 'target="b-r-excel"')
    return drawing[:start] + cell + drawing[end:]


def write_copies(folder):
    folder.mkdir(parents=True, exist_ok=True)
    write_copy(folder, 'karta-en-pil-associeras.drawio.svg', MAP,
               lambda d: d.replace('type="ger form åt" id="e-form-3"', 'type="associeras med" id="e-form-3"'))
    write_copy(folder, 'karta-pil-vand.drawio.svg', MAP, turn_excel_arrow)
    write_copy(folder, 'fynd-gammal-rad.drawio.svg', MAP_FINDINGS,
               lambda d: d.replace('value="ger form åt (C-232)"', 'value="ger form åt - associeras med (C-099)"'))


def main():
    arguments = sys.argv[1:]
    if len(arguments) == 2 and arguments[0] == '--felkopior':
        write_copies(Path(arguments[1]))
        return
    chosen = {'--karta': MAP, '--fynd': MAP_FINDINGS}
    while arguments:
        if len(arguments) < 2 or arguments[0] not in chosen:
            sys.exit('Användning: issue-370-pilar.py [--karta FIL] [--fynd FIL] | --felkopior MAPP')
        chosen[arguments[0]] = Path(arguments[1])
        arguments = arguments[2:]
    for path in chosen.values():
        check_image(path)
    print()
    for path in chosen.values():
        check_arrows(path)
        print()
    check_import(chosen['--karta'])
    print()
    if failures:
        print('FALLER:')
        for failure in failures:
            print(f'- {failure}')
        sys.exit(1)
    print('HÅLLER: varje pil "ger form åt" i de två kartorna har relationstypen ger form åt (C-232), i märket, '
          'i teckenförklaringen och i inläsningen, och pilen "tillhandahåller" är associeras med (C-099).')


if __name__ == '__main__':
    main()
