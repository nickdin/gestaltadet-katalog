"""issue-244-ritning-215.py: proven för ärende #215 och #240 när rutorna bär store_id (ärende #244).

Ärende #244 lägger ett <object> med store_id runt varje ruta i ritningen Bidragsprövning förmåga och lösning.
Då flyttar draw.io cellens id och text från <mxCell> till <object>, och de gamla proven
docs/acceptance-shots/issue-215-ritning.py och issue-240-ritning.py hittar inga celler längre. De är daterade
utfall och ändras inte. Det här provet kör dem oförändrade på en kopia av lagret där varje <object> är uppackat igen,
så att cellen har sitt id och sin text som förr, och faller om något av dem faller.

    python3 docs/acceptance-shots/issue-244-ritning-215.py

Kör från lagrets rot. Provet skriver kopian i en tillfällig mapp och tar bort den efteråt. Det mäter ingenting
självt: vad som gäller är de två gamla provens egna villkor, på ritningens celler som de ser ut efter uppackningen.
Provet är en vakt över att något fortfarande håller, inte ett bevis på en ändring.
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
OLD_PROOFS = ['docs/acceptance-shots/issue-215-ritning.py', 'docs/acceptance-shots/issue-240-ritning.py']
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
    failed = 0
    with tempfile.TemporaryDirectory() as folder:
        copy = os.path.join(folder, 'lager')
        shutil.copytree(HERE, copy, ignore=shutil.ignore_patterns('.git'))
        path = os.path.join(copy, DRAWING)
        with open(path, encoding='utf-8') as file:
            text = file.read()
        with open(path, 'w', encoding='utf-8') as file:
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
    print(f'HÅLLER: båda gamla proven håller på den uppackade kopian')


main()
