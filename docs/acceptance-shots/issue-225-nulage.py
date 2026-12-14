"""issue-225-nulage.py: prov för ärende #225, kört från lagrets rot.

    python3 docs/acceptance-shots/issue-225-nulage.py
    python3 docs/acceptance-shots/issue-225-nulage.py --felkopior

Ärendet läser in kartan över funktionens information, `layout/Exempel/Ta fram statistik karta.drawio.svg`, som ritningen
Informationen i Ta fram statistik i beskrivningen "Statistikframställningen, nuläge". Provet läser kartan och lagret var
för sig och jämför dem. Det faller (slutkod 1) om någon del faller:

1. Antalen. Provet räknar elementen och relationerna i lagret, och rutorna och pilarna i kartan.
2. Rutorna. Varje ruta i kartan har ett element med rutans namn och rutans typ. Elementet har fysisk abstraktionsgrad
   och är ingen kandidat.
3. Pilarna. Varje pil i kartan har en relation mellan samma två element, åt samma håll, med pilens typ och åtkomstläge.
4. Det som inte är en ruta eller en pil. Det enda elementet utöver rutorna är beskrivningens objekt, en Lösning (C-055).
   Varje relation utöver pilarna går från den lösningen.
5. Kön. Ingen fråga från inläsningen är öppen.
6. Beskrivningen. Den heter "Statistikframställningen, nuläge", är ett nuläge med fysisk abstraktionsgrad och handlar om
   lösningen. Den har minst en vy. Ritningen hör till beskrivningen, och ritningens fil är densamma som kartan, byte för
   byte. Varje element som beskrivningen visar är fysiskt.
7. Sajten. Provet bygger sajten med `interlingua publish` i en tillfällig mapp. Sidan för beskrivningen länkar till varje
   element. Sidan för Ta fram statistik har en länk med texten Riskindikator per förening, och länken leder till sidan
   för det elementet.

Med `--felkopior` gör provet två felaktiga kopior av lagret i en tillfällig mapp och kör sig självt på var och en:

- `en-pil-utan-relation`: relationen för pilen "skapar" från Ta fram statistik till Riskindikator per förening är borta.
- `konceptuell-beskrivning`: beskrivningen har konceptuell abstraktionsgrad.

Sökvägen till interlingua kan sättas med miljövariabeln INTERLINGUA. Provet ändrar ingenting i lagret.
"""
import html
import os
import re
import shutil
import subprocess
import sys
import tempfile
import xml.etree.ElementTree as ET
from pathlib import Path

MAP = Path('layout/Exempel/Ta fram statistik karta.drawio.svg')
TITLE = 'Statistikframställningen, nuläge'
FUNCTION = 'Ta fram statistik'
LINKED = 'Riskindikator per förening'
INTERLINGUA = os.environ.get('INTERLINGUA', str(Path.home() / 'Devbox/interlingua/.venv/bin/interlingua'))
# Ordet på en pil utan dolt märke -> relationstypens term.
TERM_OF_WORD = {'aggregerar': 'aggregerar', 'använder': 'använder'}

failures = []


def fail(message):
    failures.append(message)


def plain(value):
    return ' '.join(html.unescape(re.sub('<[^>]+>', ' ', value or '')).split())


def read_map():
    """(rutorna: cellens id -> (namn, typens term); pilarna: (från, typens term, åtkomstläge eller '', till))."""
    svg = MAP.read_text(encoding='utf-8')
    content = html.unescape(re.search(r' content="([^"]*)"', svg).group(1))
    root = ET.fromstring(content).find('.//root')
    boxes, edges, words = {}, [], {}
    for child in root:
        cell = child.find('mxCell') if child.tag == 'object' else child
        marks = child.attrib if child.tag == 'object' else {}
        if cell.get('edge') == '1':
            edges.append((child.get('id'), marks.get('type'), marks.get('access', ''), cell.get('source'), cell.get('target')))
        elif cell.get('vertex') == '1' and marks.get('type'):
            boxes[child.get('id')] = (plain(marks.get('label')), marks['type'])
        elif child.tag == 'mxCell' and plain(child.get('value')):
            words[child.get('parent')] = plain(child.get('value'))
    arrows = []
    for edge_id, term, access, source, target in edges:
        if source not in boxes or target not in boxes:
            continue  # ingen pil mellan två rutor: strecket under namnet i en ruta eller en linje i teckenförklaringen
        term = term or TERM_OF_WORD.get(words.get(edge_id, ''))
        if term is None:
            fail(f'pilen {edge_id} i kartan har varken märke eller ett ord som provet känner: {words.get(edge_id)!r}')
            continue
        arrows.append((boxes[source][0], term, access, boxes[target][0]))
    return boxes, arrows


def front_matter(path):
    """Filens egenskaper som de står, rad för rad: nyckel -> text, och listor som en lista av rader."""
    text = path.read_text(encoding='utf-8')
    block = text.split('---\n')[1] if text.startswith('---\n') else ''
    found, key = {}, None
    for line in block.splitlines():
        top = re.match(r'([a-z_]+):\s*(.*)$', line)
        if top:
            key = top.group(1)
            found[key] = top.group(2).strip().strip('\'"')
            if not top.group(2).strip():
                found[key] = []
        elif key and isinstance(found[key], list):
            found[key].append(line.strip().lstrip('- ').strip('\'"'))
    return found


def link(value):
    """'[[E-0178 Ta fram statistik]]' -> ('E-0178', 'Ta fram statistik')."""
    match = re.match(r'\[\[([A-Z]-\d+) (.*)\]\]$', value or '')
    return (match.group(1), match.group(2)) if match else (None, value)


def entries(folder):
    """id -> (namn, egenskaper) för varje fil i en av lagrets mappar."""
    found = {}
    for path in sorted(Path(folder).glob('?-*.md')):
        match = re.match(r'([A-Z]-\d+) (.*)\.md$', path.name)
        found[match.group(1)] = (match.group(2), front_matter(path))
    return found


def check_store(boxes, arrows):
    elements, relations = entries('elements'), entries('relations')
    print(f'1. Lagret: {len(elements)} element, {len(relations)} relationer. Kartan: {len(boxes)} rutor, {len(arrows)} pilar.')

    by_cell = {}
    for element_id, (name, props) in elements.items():
        for line in props.get('sources') or []:
            if line.startswith('tool_id:'):
                by_cell[line.split(':', 1)[1].strip()] = element_id
    matched_boxes = 0
    for cell, (name, term) in boxes.items():
        element_id = by_cell.get(cell)
        if element_id is None:
            fail(f'rutan {name} ({cell}) har inget element')
            continue
        element_name, props = elements[element_id]
        type_term = link(props.get('type'))[1]
        wrong = []
        if element_name != name:
            wrong.append(f'heter {element_name}')
        if type_term != term:
            wrong.append(f'har typen {type_term}, rutan säger {term}')
        if props.get('level') != 'physical':
            wrong.append(f'har graden {props.get("level")}, ska vara physical')
        if 'candidate' in props:
            wrong.append('är kandidat')
        if wrong:
            fail(f'elementet {element_id} för rutan {name}: ' + ', '.join(wrong))
        else:
            matched_boxes += 1
    print(f'2. Rutor med ett element av rutans namn och typ, fysiskt och inte kandidat: {matched_boxes} av {len(boxes)}')

    stated = {}
    for relation_id, (name, props) in relations.items():
        key = (link(props.get('from'))[1], link(props.get('type'))[1], props.get('access', ''), link(props.get('to'))[1])
        stated.setdefault(key, []).append(relation_id)
    matched_arrows, used = 0, set()
    for arrow in arrows:
        ids = stated.get(arrow, [])
        if len(ids) != 1:
            source, term, access, target = arrow
            fail(f'pilen {source} --[{term}{" " + access if access else ""}]--> {target} har {len(ids)} relationer, ska ha en')
        else:
            matched_arrows += 1
            used.add(ids[0])
    print(f'3. Pilar med en relation av pilens typ, håll och åtkomstläge: {matched_arrows} av {len(arrows)}')

    box_elements = set(by_cell[cell] for cell in boxes if cell in by_cell)
    other_elements = [e for e in elements if e not in box_elements]
    other_relations = [r for r in relations if r not in used]
    for element_id in other_elements:
        name, props = elements[element_id]
        print(f'4. Element som inte är en ruta: {name} ({element_id}), {link(props.get("type"))[1]}, {props.get("level")}')
    for relation_id in other_relations:
        print(f'4. Relation som inte är en pil: {relations[relation_id][0]} ({relation_id})')
    solution = [e for e in other_elements if link(elements[e][1].get('type'))[0] == 'C-055']
    if len(other_elements) != 1 or len(solution) != 1:
        fail(f'elementen utöver rutorna är {len(other_elements)}, ska vara ett: lösningen som beskrivningen handlar om')
    for relation_id in other_relations:
        if not solution or link(relations[relation_id][1].get('from'))[0] != solution[0]:
            fail(f'relationen {relations[relation_id][0]} ({relation_id}) är ingen pil och går inte från lösningen')

    candidates = [e for e, (_, props) in elements.items() if 'candidate' in props]
    queue = Path('queue.yaml').read_text(encoding='utf-8') if Path('queue.yaml').is_file() else ''
    asked, still_open = queue.count('queue_id:'), queue.count('status: open')
    print(f'5. Kandidater: {len(candidates)}. Kön: {asked} frågor, {still_open} öppna.')
    if candidates or still_open:
        fail(f'{len(candidates)} element är kandidater och {still_open} frågor i kön är öppna')
    if not asked:
        fail('kön har ingen fråga: kartan är inte inläst')
    return elements, solution


def check_description(elements, solution):
    described = [(d, entry) for d, entry in entries('descriptions').items() if entry[0] == TITLE]
    if len(described) != 1:
        fail(f'{len(described)} beskrivningar heter "{TITLE}", ska vara en')
        print(f'6. Beskrivningen "{TITLE}": finns inte')
        return None
    description_id, (_, props) = described[0]
    views = [v for v, (_, p) in entries('views').items() if link(p.get('description'))[0] == description_id]
    drawings = [(g, entry) for g, entry in entries('diagrams').items() if link(entry[1].get('description'))[0] == description_id]
    print(f'6. Beskrivningen {description_id} "{TITLE}": slag {props.get("kind")}, grad {props.get("level")}, läge '
          f'{props.get("status")}, ägare {props.get("owner")}, objekt {link(props.get("object"))[1]}, {len(views)} vyer, '
          f'{len(drawings)} ritningar, {len(props.get("elements") or [])} element, {len(props.get("relations") or [])} relationer')
    if props.get('kind') != 'current-state':
        fail(f'beskrivningen har slaget {props.get("kind")}, ska vara current-state, ett nuläge')
    if props.get('level') != 'physical':
        fail(f'beskrivningen har graden {props.get("level")}, ska vara physical')
    if not solution or link(props.get('object'))[0] != solution[0]:
        fail(f'beskrivningen handlar om {link(props.get("object"))[1]}, ska handla om lösningen')
    if not views:
        fail('beskrivningen har ingen vy')
    if len(drawings) != 1:
        fail(f'beskrivningen har {len(drawings)} ritningar, ska ha en')
    for drawing_id, (name, drawing) in drawings:
        layout = Path(drawing.get('layout') or '')
        same = layout.is_file() and layout.read_bytes() == MAP.read_bytes()
        print(f'6. Ritningen {drawing_id} "{name}": filen {layout} är {"densamma som" if same else "INTE densamma som"} {MAP}')
        if not same:
            fail(f'ritningen {drawing_id} har en fil som inte är kartan byte för byte')
    shown = [link(line)[0] for line in props.get('elements') or []]
    not_physical = [e for e in shown if e in elements and elements[e][1].get('level') != 'physical']
    missing = [e for e in elements if e not in shown]
    print(f'6. Element i beskrivningen som inte är fysiska: {len(not_physical)}. Element i lagret som beskrivningen inte visar: {len(missing)}.')
    if not_physical or missing:
        fail(f'{len(not_physical)} element i beskrivningen är inte fysiska, och {len(missing)} element visas inte')
    return description_id


def check_site(elements, description_id):
    with tempfile.TemporaryDirectory(prefix='issue-225-') as scratch:
        done = subprocess.run([INTERLINGUA, 'publish', '.', scratch], capture_output=True, text=True)
        if done.returncode:
            last = (done.stderr.strip() or done.stdout.strip()).splitlines()[-1:]
            print(f'7. Sajten: interlingua publish föll: {" ".join(last)}')
            fail('sajten gick inte att bygga')
            return
        site = Path(scratch)
        page = site / 'file' / str(description_id) / 'index.html'
        if description_id is None or not page.is_file():
            print('7. Sajten: sidan för beskrivningen finns inte')
            fail('sajten har ingen sida för beskrivningen')
        else:
            text = page.read_text(encoding='utf-8')
            linked = [e for e in elements if f'../{e}/index.html' in text]
            print(f'7. Sidan file/{description_id}/index.html länkar till {len(linked)} av {len(elements)} element')
            if len(linked) != len(elements) or not elements:
                fail('sidan för beskrivningen länkar inte till varje element')
        function = [e for e, (name, _) in elements.items() if name == FUNCTION]
        target = [e for e, (name, _) in elements.items() if name == LINKED]
        if len(function) != 1 or len(target) != 1:
            print(f'7. Sajten: elementen {FUNCTION} och {LINKED} finns inte båda')
            fail(f'lagret saknar {FUNCTION} eller {LINKED}')
            return
        text = (site / 'file' / function[0] / 'index.html').read_text(encoding='utf-8')
        links = re.findall(r'<a [^>]*href="([^"]+)"[^>]*>(.*?)</a>', text, flags=re.S)
        hits = [href for href, label in links if plain(label).startswith(LINKED) and href == f'../{target[0]}/index.html']
        lands = (site / 'file' / target[0] / 'index.html')
        title = plain(re.search(r'<h1[^>]*>(.*?)</h1>', lands.read_text(encoding='utf-8'), flags=re.S).group(1)) if lands.is_file() else ''
        print(f'7. Sidan file/{function[0]}/index.html ({FUNCTION}) har {len(hits)} länk med texten {LINKED} till '
              f'../{target[0]}/index.html, och den sidans rubrik är "{title}"')
        if len(hits) != 1 or LINKED not in title:
            fail(f'sidan för {FUNCTION} har ingen länk som leder till sidan för {LINKED}')


def main():
    boxes, arrows = read_map()
    elements, solution = check_store(boxes, arrows)
    description_id = check_description(elements, solution)
    check_site(elements, description_id)
    if failures:
        print('FALLER:')
        for message in failures:
            print(f'- {message}')
        return 1
    print(f'HÅLLER: varje ruta i kartan har ett fysiskt element och varje pil en relation, beskrivningen "{TITLE}" '
          f'visar dem, och sidan för {FUNCTION} länkar till {LINKED}.')
    return 0


def broken_copies():
    """Två felaktiga kopior av lagret, och provets utfall på var och en."""
    with tempfile.TemporaryDirectory(prefix='issue-225-fel-') as scratch:
        for name in ('en-pil-utan-relation', 'konceptuell-beskrivning'):
            copy = Path(scratch) / name
            subprocess.run(['git', 'clone', '-q', '.', str(copy)], check=True)
            (description,) = [p for p in (copy / 'descriptions').glob('D-*.md') if p.name.endswith(f'{TITLE}.md')]
            text = description.read_text(encoding='utf-8')
            if name == 'en-pil-utan-relation':
                (relation,) = (copy / 'relations').glob(f'R-* {FUNCTION} skapar {LINKED}.md')
                relation.unlink()
                for path in [description, *(copy / 'diagrams').glob('G-*.md')]:
                    kept = [line for line in path.read_text(encoding='utf-8').splitlines(keepends=True)
                            if relation.stem not in line]
                    path.write_text(''.join(kept), encoding='utf-8')
            else:
                description.write_text(text.replace('\nlevel: physical\n', '\nlevel: conceptual\n', 1), encoding='utf-8')
            done = subprocess.run([sys.executable, str(Path(__file__).resolve())], cwd=copy, capture_output=True, text=True)
            print(f'Kopian {name} (slutkod {done.returncode}):')
            tail = done.stdout.split('FALLER:\n')[-1] if 'FALLER:' in done.stdout else done.stdout
            print(tail.rstrip())
            print()
            shutil.rmtree(copy)


if __name__ == '__main__':
    if sys.argv[1:] == ['--felkopior']:
        broken_copies()
    else:
        sys.exit(main())
