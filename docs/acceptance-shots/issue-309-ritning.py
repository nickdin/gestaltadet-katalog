"""issue-309-ritning.py: vakt för ritningen Bidragsprövning förmåga och lösning, över de tre daterade proven (ärende #309).

Ärende #244 lägger ett <object> med store_id runt varje ruta i ritningen. Då flyttar draw.io cellens id och text från
<mxCell> till <object>, och de tre daterade proven som läser ritningen hittar inga celler längre:

- docs/acceptance-shots/issue-215-ritning.py, pilarna och lägena,
- docs/acceptance-shots/issue-240-ritning.py, pilarnas form,
- docs/acceptance-shots/issue-300-ritning.py, pilarnas form i bilden, med skillnaden mellan en fylld romb och en fylld pilspets.

De är daterade utfall och ändras inte. Det här provet kör alla tre oförändrade på en kopia av lagret där varje <object> är
uppackat igen, så att cellen har sitt id och sin text som förr, och faller om något av dem faller. Det är en vakt som
kompletterar issue-244-ritning-215.py, som bara kör de två första, och dess kontroller står kvar som de är.

    python3 docs/acceptance-shots/issue-309-ritning.py [--fil RITNING]

Kör från lagrets rot. RITNING är `layout/Exempel/Bidragsprövning förmåga och lösning.drawio.svg` som standard; växeln finns
för att vakten ska kunna köras på en trasig kopia av ritningen. Vakten skriver kopian av lagret i en tillfällig mapp och
tar bort den efteråt. Den mäter ingenting själv: vad som gäller är de tre gamla provens egna villkor, på ritningens celler
som de ser ut efter uppackningen. Den är en vakt över att något fortfarande håller, inte ett bevis på en ändring.
"""
import html
import os
import re
import shutil
import subprocess
import sys
import tempfile
import xml.etree.ElementTree as ET

DRAWING = 'layout/Exempel/Bidragsprövning förmåga och lösning.drawio.svg'
OLD_PROOFS = ['docs/acceptance-shots/issue-215-ritning.py', 'docs/acceptance-shots/issue-240-ritning.py',
              'docs/acceptance-shots/issue-300-ritning.py']
HERE = os.getcwd()


def unwrap(text):
    """Ritningens text med varje <object id label …><mxCell …> ersatt av <mxCell id value …>."""
    match = re.search(r'content="([^"]*)"', text)
    root = ET.fromstring(html.unescape(match.group(1)))
    for parent in root.iter():
        for index, child in enumerate(list(parent)):
            if child.tag != 'object':
                continue
            cell = child.find('mxCell')
            cell.set('id', child.get('id'))
            cell.set('value', child.get('label', ''))
            parent[index] = cell
    content = ET.tostring(root, encoding='unicode')
    return text[:match.start()] + 'content="' + html.escape(content, quote=True) + '"' + text[match.end():]


def main():
    source = os.path.join(HERE, DRAWING)
    if sys.argv[1:2] == ['--fil'] and len(sys.argv) == 3:
        source = os.path.abspath(sys.argv[2])
    elif sys.argv[1:]:
        sys.exit('Användning: issue-309-ritning.py [--fil RITNING]')
    failed = 0
    with tempfile.TemporaryDirectory() as folder:
        copy = os.path.join(folder, 'lager')
        shutil.copytree(HERE, copy, ignore=shutil.ignore_patterns('.git'))
        with open(source, encoding='utf-8') as file:
            text = file.read()
        with open(os.path.join(copy, DRAWING), 'w', encoding='utf-8') as file:
            file.write(unwrap(text))
        for proof in OLD_PROOFS:
            result = subprocess.run([sys.executable, os.path.join(HERE, proof)], cwd=copy, capture_output=True, text=True)
            last = (result.stdout.strip().splitlines() or [''])[-1]
            error = (result.stderr.strip().splitlines() or [''])[-1]
            print(f'{proof}: slutkod {result.returncode}; sista raden: {last or error}')
            if result.returncode != 0:
                failed += 1
    if failed:
        print(f'FALLER: {failed} av {len(OLD_PROOFS)} gamla prov faller på den uppackade kopian')
        sys.exit(1)
    print(f'HÅLLER: alla {len(OLD_PROOFS)} gamla proven håller på den uppackade kopian')


main()
