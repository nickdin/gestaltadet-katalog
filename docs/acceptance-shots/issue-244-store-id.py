"""issue-244-store-id.py: prov för ärende #244, kört från lagrets rot.

Ritningen Bidragsprövning förmåga och lösning i layout/Exempel ska nås från Verksamhetsförmåga (C-069) och Lösning
(C-055): varje ruta för en förmåga eller en del bär store_id C-069, varje ruta för en lösning eller en mindre lösning
bär store_id C-055, i båda lägena, och bilden sajten visar är densamma som förut.

    python3 docs/acceptance-shots/issue-244-store-id.py                      provet på ritningen i lagret
    python3 docs/acceptance-shots/issue-244-store-id.py --ritning FIL        provet på en annan fil, till exempel en felaktig kopia
    python3 docs/acceptance-shots/issue-244-store-id.py --publicera          provar också en publicering, vilket tar några minuter

Provet faller (slutkod 1) om

- interlinguas läsning av visade id (`shown_ids` i intake/drawio.py) inte ger exakt C-055 och C-069 för ritningen,
- en ruta saknar store_id, eller bär ett annat än rutans slag kräver. Slaget läses ur rutans egen rubrik (FÖRMÅGA och DEL
  är Verksamhetsförmåga C-069, LÖSNING och MINDRE LÖSNING är Lösning C-055) och ur dess id-rad. Tabellen KIND_OF_CAPTION säger vilket begrepp varje rubrik ger, men ingen tabell säger vilket slag en enskild ruta har,
- ett läge har fler eller färre rutor än rubrikerna säger (fyra i läge a, fem i läge b),
- filen, när den inbäddade ritningen (svg-rotens content-attribut) tagits bort, inte är byte för byte lika med basens
  fil, så att bilden på sajten har ändrats,
- den inbäddade ritningen, när varje <object> packats upp till sin cell igen, inte är lika med basens: en text, en pil
  eller en form har ändrats,
- med --publicera: sidan för Verksamhetsförmåga (C-069) eller Lösning (C-055) inte listar ritningen under
  "Visas i ritningarna".

Basen är commit 241bce5, läst med git show.
"""
import argparse
import html
import os
import re
import shutil
import subprocess
import sys
import tempfile
import xml.etree.ElementTree as ET

DRAWING = 'layout/Exempel/Bidragsprövning förmåga och lösning.drawio.svg'
BASE = '241bce5'
INTERLINGUA = '/home/nickdin/Devbox/interlingua'
# Rubriken över en ruta -> begreppet rutan visar.
KIND_OF_CAPTION = {'FÖRMÅGA': 'C-069', 'DEL': 'C-069', 'LÖSNING': 'C-055', 'MINDRE LÖSNING': 'C-055'}
BOXES_PER_STATE = {'a': 4, 'b': 5}
PAGE_OF = {'C-069': 'Verksamhetsförmåga (C-069)', 'C-055': 'Lösning (C-055)'}
DRAWING_TITLE = 'Bidragsprövning förmåga och lösning'

failures = []


def fail(message):
    failures.append(message)


def plain(value):
    return ' '.join(html.unescape(re.sub('<[^>]+>', ' ', value or '')).split())


def content_of(text):
    return html.unescape(re.search(r'content="([^"]*)"', text).group(1))


def without_content(text):
    return re.sub(r'content="[^"]*"', '', text, count=1)


def unwrapped(text):
    """Den inbäddade ritningens celler i kanonisk form, med varje <object> uppackat till sin cell. En tom label blir
    ingen value: gruppens cell hade ingen i basen."""
    root = ET.fromstring(content_of(text))
    for parent in root.iter():
        for index, child in enumerate(list(parent)):
            if child.tag == 'object':
                cell = child.find('mxCell')
                cell.set('id', child.get('id'))
                if child.get('label'):
                    cell.set('value', child.get('label'))
                parent[index] = cell
    return ET.canonicalize(ET.tostring(root, encoding='unicode'), strip_text=True)


def base_text():
    return subprocess.run(['git', 'show', f'{BASE}:{DRAWING}'], capture_output=True, text=True, check=True).stdout


def shown_ids(path):
    code = ('import sys; from pathlib import Path; from interlingua.intake.drawio import shown_ids\n'
            'p = Path(sys.argv[1]); print(sorted(shown_ids(p, p.read_text(encoding="utf-8"))))')
    # Läsaren kräver ändelsen .drawio.svg på filen.
    with tempfile.TemporaryDirectory() as folder:
        copy = os.path.join(folder, 'ritning.drawio.svg')
        shutil.copy(path, copy)
        result = subprocess.run([f'{INTERLINGUA}/.venv/bin/python', '-c', code, copy], capture_output=True, text=True,
                                env={**os.environ, 'PYTHONPATH': f'{INTERLINGUA}/src'})
    return result.stdout.strip() if result.returncode == 0 else f'läsningen föll: {result.stderr.strip().splitlines()[-1:]}'


def check_boxes(text):
    """Varje ruta i varje läge bär store_id för sitt slag. Skriver ut en rad per ruta."""
    root = ET.fromstring(content_of(text))
    cells = {}
    store_ids = {}
    for element in root.iter():
        if element.tag == 'object':
            store_ids[element.get('id')] = element.get('store_id')
            cells[element.get('id')] = element.find('mxCell')
        elif element.tag == 'mxCell' and element.get('id') and element.get('id') not in cells:
            cells[element.get('id')] = element
    groups = [i for i, c in cells.items() if c.get('style') == 'group']
    for state, expected in BOXES_PER_STATE.items():
        found = [g for g in groups if g.startswith(f'{state}-')]
        if len(found) != expected:
            fail(f'läge {state}: {len(found)} rutor, ska vara {expected}')
    for group in groups:
        caption_cell = cells.get(f'cap-{group}')
        caption = plain((caption_cell.get('value') if caption_cell is not None else '') or '')
        shown = [plain(c.get('value')) for c in cells.values() if c.get('parent') == group and plain(c.get('value')).endswith(')')
                 and re.search(r'\(C-\d{3}\)$', plain(c.get('value')))]
        wanted = KIND_OF_CAPTION.get(caption)
        if wanted is None:
            fail(f'rutan {group}: rubriken "{caption}" är inget av {sorted(KIND_OF_CAPTION)}')
            continue
        line = shown[0] if len(shown) == 1 else None
        if line is None or not line.endswith(f'({wanted})'):
            fail(f'rutan {group}: id-raden är {shown}, men rubriken {caption} kräver {wanted}')
        stated = store_ids.get(group)
        print(f'  {group}: rubrik {caption}, id-rad {line}, store_id {stated}')
        if stated is None:
            fail(f'rutan {group} ({caption}) saknar store_id, ska vara {wanted}')
        elif stated != wanted:
            fail(f'rutan {group} ({caption}) har store_id {stated}, ska vara {wanted}')


def check_publication(path):
    """Publicerar en kopia av lagret med ritningen `path` och läser sidorna för C-069 och C-055."""
    with tempfile.TemporaryDirectory() as folder:
        copy = os.path.join(folder, 'lager')
        shutil.copytree(os.getcwd(), copy, ignore=shutil.ignore_patterns('.git'))
        shutil.copy(path, os.path.join(copy, DRAWING))
        subprocess.run(['git', 'init', '-q'], cwd=copy, check=True)
        subprocess.run(['git', 'add', '-A'], cwd=copy, check=True)
        subprocess.run(['git', '-c', 'user.name=prov', '-c', 'user.email=prov@example.org', 'commit', '-q', '-m', 'prov'],
                       cwd=copy, check=True)
        out = os.path.join(folder, 'sajt')
        result = subprocess.run([f'{INTERLINGUA}/.venv/bin/interlingua', 'publish', copy, out], capture_output=True, text=True)
        if result.returncode != 0:
            fail(f'publiceringen föll: {result.stderr.strip().splitlines()[-1:]}')
            return
        for concept, name in PAGE_OF.items():
            page = open(os.path.join(out, 'file', concept, 'index.html'), encoding='utf-8').read()
            section = page.split('Visas i ritningarna', 1)[1].split('<h2>', 1)[0] if 'Visas i ritningarna' in page else ''
            listed = DRAWING_TITLE in section
            print(f'  sidan för {name}: "Visas i ritningarna" {"listar" if listed else "listar inte"} {DRAWING_TITLE}')
            if not listed:
                fail(f'sidan för {name} listar inte ritningen {DRAWING_TITLE} under "Visas i ritningarna"')


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--ritning', default=DRAWING)
    parser.add_argument('--publicera', action='store_true')
    args = parser.parse_args()
    text = open(args.ritning, encoding='utf-8').read()
    base = base_text()

    print(f'interlinguas läsning av visade id: bas {BASE} ger ', end='')
    with tempfile.TemporaryDirectory() as folder:
        base_copy = os.path.join(folder, 'bas.drawio.svg')
        open(base_copy, 'w', encoding='utf-8').write(base)
        print(shown_ids(base_copy), end='')
    ids = shown_ids(args.ritning)
    print(f', filen ger {ids}')
    if ids != "['C-055', 'C-069']":
        fail(f'visade id är {ids}, ska vara [\'C-055\', \'C-069\']')

    print('rutorna:')
    check_boxes(text)

    same_picture = without_content(text) == without_content(base)
    print(f'bilden (filen utan den inbäddade ritningen) är {"lika med" if same_picture else "annan än"} basens')
    if not same_picture:
        fail('filen utan den inbäddade ritningen skiljer sig från basens: bilden på sajten har ändrats')

    same_drawing = unwrapped(text) == unwrapped(base)
    print(f'den inbäddade ritningen, uppackad, är {"lika med" if same_drawing else "annan än"} basens')
    if not same_drawing:
        fail('den inbäddade ritningen skiljer sig från basens efter uppackningen: en text, en pil eller en form har ändrats')

    if args.publicera:
        print('publicering:')
        check_publication(args.ritning)

    if failures:
        for message in failures:
            print(f'FALLER: {message}')
        sys.exit(1)
    print('HÅLLER: varje ruta bär store_id för sitt slag i båda lägena, bilden är oförändrad'
          + (', och sidorna för C-069 och C-055 listar ritningen.' if args.publicera else '.'))


main()
