"""Felaktiga kopior av de tre ritningarna i ärende #293, och vad proven säger om dem. Kört från lagrets rot.

    python3 docs/acceptance-shots/issue-293-felkopior.py

Varje kopia är en av ritningarna på grenen med ett fel som en slarvig läsning av ärendet ger. Kopian ritas om med draw.io
så att bilden stämmer med den inbäddade ritningen; bara kopian "bilden-ej-omritad" har en bild som inte stämmer. Provet
för ritningen körs på kopian med `--fil`. Varje kopia ska fälla provet: slutkoden ska vara 1. Skriptet skriver kopians namn,
slutkoden och provets första rad efter FALLER, och slutar med slutkod 1 om någon kopia inte fälldes.
"""
import html
import re
import subprocess
import sys
import tempfile
import xml.etree.ElementTree as ET
from pathlib import Path

SHOTS = Path('docs/acceptance-shots')
MODELL = Path('layout/Information/Verksamhetsinformation begreppsmodell.drawio.svg')
KARTA = Path('layout/Exempel/Ta fram statistik karta.drawio.svg')
FYND = Path('layout/Exempel/Ta fram statistik karta med fynd.drawio.svg')
HEADER = 'style="background: #f5f5f5; background-color: #f5f5f5; color-scheme: light;"'
OLD_DEFINITION = 'informationsobjekt som satts samman av uppgifter ur ett eller flera andra informationsobjekt för ett bestämt ändamål'


def embedded(path):
    svg = Path(path).read_text(encoding='utf-8')
    found = re.findall(r' content="([^"]*)"', svg)
    return svg, html.unescape(found[0])


def find(root, cell_id):
    for element in root:
        if element.get('id') == cell_id:
            return element
    raise KeyError(cell_id)


def set_text(root, cell_id, text):
    element = find(root, cell_id)
    element.set('value' if element.tag == 'mxCell' else 'label', text)


def redraw(drawing, target):
    """Skriver ritningen som en fil med bilden ritad av draw.io, som vid en vanlig export."""
    with tempfile.TemporaryDirectory(prefix='issue-293-') as scratch:
        source = Path(scratch) / 'ritning.drawio'
        out = Path(scratch) / 'ritning.svg'
        source.write_text(drawing + '\n', encoding='utf-8')
        subprocess.run(['xvfb-run', '-a', 'timeout', '180', 'drawio', '--no-sandbox', '--disable-gpu', '--password-store=basic', '--export', '--format',
                        'svg', '--embed-diagram', '--svg-theme', 'light', '--output', str(out), str(source)],
                       capture_output=True, text=True, check=True)
        text = re.sub(r'(<svg [^>]*)style="[^"]*"', lambda m: m.group(1) + HEADER, out.read_text(encoding='utf-8'), count=1)
    target.write_text(text, encoding='utf-8')


# Modellens kopior.
def sammanstallning_kvar_som_informationsobjekt(root):
    find(root, 'e3').set('target', 'b-g1')


def omradet_som_typ_av_informationsobjekt(root):
    cell = find(root, 'e19')
    cell.set('style', cell.get('style').replace('startArrow=diamondThin;startFill=1;startSize=12;endArrow=none;',
                                                'endArrow=block;endFill=0;endSize=10;'))


def omradet_utan_pil(root):
    for cell_id in ('e19', 'l19', 'm19a', 'm19b'):
        root.remove(find(root, cell_id))


def gammal_definition(root):
    set_text(root, 'g3-def', OLD_DEFINITION)


# Kartornas kopior.
def markeringen_kvar(root):
    find(root, 'b-o-per-kommun').set('type', 'Informationsobjekt')


def typraden_kvar(root):
    set_text(root, 'o-per-kommun-id', 'Informationsobjekt (C-060)')


def aggregerar_kvar(root):
    set_text(root, 'e-form-5-l', 'aggregerar')
    del find(root, 'e-form-5').attrib['type']


def aggregerar_kvar_utan_markning(root):
    set_text(root, 'e-form-5-l', 'aggregerar')


def skriver_kvar(root):
    set_text(root, 'e-create-risk-l', 'skriver')
    cell = find(root, 'e-create-risk')
    cell.set('type', 'har åtkomst till')
    cell.set('access', 'write')


def skriver_kvar_utan_markning(root):
    set_text(root, 'e-create-risk-l', 'skriver')


def rutan_kvar_bland_informationsobjekten(root):
    inner = find(root, 'o-per-kommun')
    inner.find('mxGeometry').set('y', '280')


def fyndmarket_kvar(root):
    find(root, 'marker-5').find('mxGeometry').set('y', '268')


# (ritningens namn, fil, prov, texten som byter ord bara i den inbäddade ritningen, [(kopians namn, ändring eller None)])
CASES = [
    ('begreppsmodell', MODELL, 'issue-293-begreppsmodell.py', ('&quot;Uppgift&quot;', '&quot;Uppgiften&quot;'), [
        ('sammanstallning-kvar-som-informationsobjekt', sammanstallning_kvar_som_informationsobjekt),
        ('omradet-som-typ-av-informationsobjekt', omradet_som_typ_av_informationsobjekt),
        ('omradet-utan-pil', omradet_utan_pil),
        ('gammal-definition', gammal_definition),
        ('bilden-ej-omritad', None)]),
    ('karta', KARTA, 'issue-293-karta.py', ('Exporterad av en analytiker.', 'Exporterad av en tekniker.'), [
        ('markeringen-kvar', markeringen_kvar),
        ('typraden-kvar', typraden_kvar),
        ('aggregerar-kvar', aggregerar_kvar),
        ('skriver-kvar', skriver_kvar),
        ('rutan-kvar-bland-informationsobjekten', rutan_kvar_bland_informationsobjekten),
        ('bilden-ej-omritad', None)]),
    ('karta-med-fynd', FYND, 'issue-293-karta-med-fynd.py', ('Exporterad av en analytiker.', 'Exporterad av en tekniker.'), [
        ('typraden-kvar', typraden_kvar),
        ('aggregerar-kvar', aggregerar_kvar_utan_markning),
        ('skriver-kvar', skriver_kvar_utan_markning),
        ('rutan-kvar-bland-informationsobjekten', rutan_kvar_bland_informationsobjekten),
        ('fyndmarket-kvar', fyndmarket_kvar),
        ('bilden-ej-omritad', None)]),
]


def main():
    not_caught = []
    with tempfile.TemporaryDirectory(prefix='issue-293-kopior-') as scratch:
        for drawing_name, path, proof, (old, new), copies in CASES:
            print(f'\n{drawing_name}: provet {proof}')
            svg, drawing = embedded(path)
            for name, mutate in copies:
                copy = Path(scratch) / f'{drawing_name}-{name}.drawio.svg'
                if mutate is None:
                    # Den inbäddade ritningen ändras, bilden inte: en text byter ord bara i ritningen.
                    changed = svg.replace(old, new, 1)
                    assert changed != svg, 'kopian ändrade inget'
                    copy.write_text(changed, encoding='utf-8')
                else:
                    tree = ET.fromstring(drawing)
                    mutate(tree.find('.//root'))
                    redraw(ET.tostring(tree, encoding='unicode'), copy)
                result = subprocess.run([sys.executable, str(SHOTS / proof), '--fil', str(copy)], capture_output=True, text=True)
                lines = result.stdout.splitlines()
                first = next((lines[i + 1] for i, line in enumerate(lines) if line.startswith('FALLER')), '(ingen rad efter FALLER)')
                print(f'  {name}: slutkod {result.returncode}; {first.strip()[:230]}')
                if result.returncode != 1:
                    not_caught.append(f'{drawing_name}/{name}')
    if not_caught:
        print(f'\nINTE FÄLLDA: {not_caught}')
        sys.exit(1)
    print('\nALLA FELAKTIGA KOPIOR FÄLLDES.')


main()
