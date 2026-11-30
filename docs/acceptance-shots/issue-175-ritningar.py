"""issue-175-ritningar.py: prov för ärende #175, kört från lagrets rot.

Rutan: "De tre diagrammen visas på sidan."

Provet publicerar lagret till en tom mapp utanför lagret och läser den publicerade sidan Informationskartläggning.
Det räknar de ritningar som sidan visar som bild. En ritning räknas när tre saker stämmer:

- sidan har en bild (<figure class="picture"> med <img>) vars adress leder till en fil i den publicerade mappen,
- den filen är byte för byte ritningen i layout/Exempel med det väntade namnet,
- direkt under bilden står en länk som leder till ritningssidan.

Provet faller (slutkod 1) om färre än tre ritningar räknas. En ritning som bara nämns vid namn, eller som står som länk
i en mening eller en punktlista, räknas inte.

Kör: python3 docs/acceptance-shots/issue-175-ritningar.py [tom mapp att publicera till]
Utan mapp publicerar provet till en tillfällig mapp som det själv skapar.
"""
import html
import os
import re
import subprocess
import sys
import tempfile
import urllib.parse

INTERLINGUA = '/home/nickdin/Devbox/interlingua/.venv/bin/interlingua'
PAGE = 'document/docs/informationskartlaggning.md/index.html'
DRAWINGS = ['Ta fram statistik karta', 'Ta fram statistik karta med fynd', 'Informationskartläggning steg']

# En bild som programmet ritar, och stycket direkt under den.
FIGURE = re.compile(r'<figure class="picture">\s*<img src="([^"]*)"[^>]*>\s*</figure>\s*(<p>.*?</p>)?', re.S)
LINK = re.compile(r'<a href="([^"]*)"')


def read(path):
    with open(path, 'rb') as handle:
        return handle.read()


def target_file(page_folder, address):
    """Filen som en adress på sidan leder till, utan ankare och frågedel."""
    path = urllib.parse.unquote(html.unescape(address).split('#')[0].split('?')[0])
    return os.path.normpath(os.path.join(page_folder, path))


folder = sys.argv[1] if len(sys.argv) > 1 else os.path.join(tempfile.mkdtemp(prefix='issue-175-'), 'site')
published = subprocess.run([INTERLINGUA, 'publish', '.', folder], capture_output=True, text=True)
print(f'publish: slutkod {published.returncode}, {published.stdout.strip().splitlines()[-1] if published.stdout.strip() else published.stderr.strip()}')
if published.returncode != 0:
    sys.exit(1)

page_path = os.path.join(folder, PAGE)
if not os.path.exists(page_path):
    print(f'FALLER: den publicerade sidan saknas: {PAGE}')
    sys.exit(1)
page = read(page_path).decode('utf-8')
page_folder = os.path.dirname(page_path)

figures = FIGURE.findall(page)
print(f'Bilder på sidan: {len(figures)}')

shown = 0
for name in DRAWINGS:
    source = read(os.path.join('layout', 'Exempel', name + '.drawio.svg'))
    answer = 'visas inte som bild'
    for address, paragraph in figures:
        picture = target_file(page_folder, address)
        if not os.path.isfile(picture) or read(picture) != source:
            continue
        link = LINK.search(paragraph or '')
        if not link:
            answer = 'visas som bild, men länken till ritningssidan saknas under den'
            continue
        entry = target_file(page_folder, link.group(1))
        if os.path.isdir(entry):
            entry = os.path.join(entry, 'index.html')
        if os.path.relpath(entry, folder) != os.path.join('drawings', 'index.html'):
            answer = f'visas som bild, men länken under den leder till {os.path.relpath(entry, folder)}'
            continue
        answer = 'visas som bild, med länk till ritningssidan'
        shown += 1
        break
    print(f'{name}: {answer}')

print(f'Ritningar som sidan visar som bild: {shown} av {len(DRAWINGS)}')
if shown != len(DRAWINGS):
    print('FALLER: sidan visar inte de tre ritningarna.')
    sys.exit(1)
print('HÅLLER: sidan visar de tre ritningarna.')
