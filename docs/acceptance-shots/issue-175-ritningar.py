"""issue-175-ritningar.py: prov för ärende #175, kört från lagrets rot.

Rutan: "De tre diagrammen visas på sidan."
Sidan säger också: "Länken under varje ritning leder till samma ritning på sidan Ritningar."

Provet publicerar lagret till en tom mapp utanför lagret och läser den publicerade sidan Informationskartläggning.
Det räknar de ritningar som sidan visar som bild. En ritning räknas när fyra saker stämmer:

- sidan har en bild (<figure class="picture"> med <img>) vars adress leder till en fil i den publicerade mappen,
- den filen är byte för byte ritningen i layout/Exempel med det väntade namnet,
- direkt under bilden står en länk som leder till sidan Ritningar och har ett ankare, delen efter #,
- sidan Ritningar har exakt ett element med det ankaret som id, och under det elementet, fram till nästa rubrik,
  står en bild vars fil är byte för byte samma ritning.

Provet faller (slutkod 1) om färre än tre ritningar räknas. En ritning som bara nämns vid namn, eller som står som länk
i en mening eller en punktlista, räknas inte. En länk utan ankare, en länk till ett ankare som inte finns och en länk
till en annan ritnings ankare räknas inte heller. Byter två länkar plats faller provet.

Kör: python3 docs/acceptance-shots/issue-175-ritningar.py [tom mapp att publicera till]
Utan mapp publicerar provet till en tillfällig mapp som det själv skapar, och tar bort den när det är klart.

Kör mot en mapp som redan är publicerad: python3 docs/acceptance-shots/issue-175-ritningar.py --byggd <mapp>
Då publicerar provet ingenting och läser mappen som den står.

Programmet hittas i miljövariabeln INTERLINGUA, annars i ~/Devbox/interlingua/.venv/bin/interlingua.
"""
import html
import os
import re
import shutil
import subprocess
import sys
import tempfile
import urllib.parse
from pathlib import Path

INTERLINGUA = os.environ.get('INTERLINGUA') or str(Path.home() / 'Devbox/interlingua/.venv/bin/interlingua')
PAGE = 'document/docs/informationskartlaggning.md/index.html'
DRAWINGS_PAGE = os.path.join('drawings', 'index.html')
DRAWINGS = ['Ta fram statistik karta', 'Ta fram statistik karta med fynd', 'Informationskartläggning steg']

# En bild som programmet ritar, och stycket direkt under den.
FIGURE = re.compile(r'<figure class="picture">\s*<img src="([^"]*)"[^>]*>\s*</figure>\s*(<p>.*?</p>)?', re.S)
LINK = re.compile(r'<a href="([^"]*)"')
ELEMENT_WITH_ID = re.compile(r'<[a-zA-Z][^>]*\sid="([^"]*)"[^>]*>')
NEXT_HEADING = re.compile(r'<h[1-6][\s>]|</main>')
IMAGE = re.compile(r'<img src="([^"]*)"')


def read(path):
    with open(path, 'rb') as handle:
        return handle.read()


def target_file(page_folder, address):
    """Filen som en adress på sidan leder till, utan ankare och frågedel."""
    path = urllib.parse.unquote(html.unescape(address).split('#')[0].split('?')[0])
    return os.path.normpath(os.path.join(page_folder, path))


def anchor_of(address):
    """Ankaret i en adress, delen efter #, eller en tom sträng när adressen saknar ankare."""
    parts = html.unescape(address).split('#', 1)
    return urllib.parse.unquote(parts[1]) if len(parts) > 1 else ''


def entries_with_id(drawings_page, anchor):
    """Varje stycke av sidan Ritningar som börjar vid ett element med ankaret som id och slutar före nästa rubrik."""
    entries = []
    for element in ELEMENT_WITH_ID.finditer(drawings_page):
        if html.unescape(element.group(1)) != anchor:
            continue
        end = NEXT_HEADING.search(drawings_page, element.end())
        entries.append(drawings_page[element.end():end.start() if end else len(drawings_page)])
    return entries


def link_answer(folder, page_folder, paragraph, source):
    """Säger om länken under en bild leder till samma ritning på sidan Ritningar: (True, '') eller (False, skälet)."""
    link = LINK.search(paragraph or '')
    if not link:
        return False, 'länken till sidan Ritningar saknas under den'
    entry = target_file(page_folder, link.group(1))
    if os.path.isdir(entry):
        entry = os.path.join(entry, 'index.html')
    if os.path.relpath(entry, folder) != DRAWINGS_PAGE:
        return False, f'länken under den leder till {os.path.relpath(entry, folder)}'
    anchor = anchor_of(link.group(1))
    if not anchor:
        return False, 'länken under den saknar ankare och leder bara till sidan Ritningar'
    if not os.path.isfile(entry):
        return False, f'den publicerade sidan Ritningar saknas: {DRAWINGS_PAGE}'
    entries = entries_with_id(read(entry).decode('utf-8'), anchor)
    if len(entries) != 1:
        return False, f'sidan Ritningar har {len(entries)} element med id {anchor}, inte ett'
    shown_there = [target_file(os.path.dirname(entry), address) for address in IMAGE.findall(entries[0])]
    if not any(os.path.isfile(picture) and read(picture) == source for picture in shown_there):
        names = ', '.join(os.path.basename(picture) for picture in shown_there) or 'ingen bild'
        return False, f'ankaret {anchor} på sidan Ritningar hör till en annan ritning: {names}'
    return True, ''


def count_shown(folder):
    """Skriver ut svaret för varje ritning och ger slutkoden."""
    page_path = os.path.join(folder, PAGE)
    if not os.path.exists(page_path):
        print(f'FALLER: den publicerade sidan saknas: {PAGE}')
        return 1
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
            leads_right, reason = link_answer(folder, page_folder, paragraph, source)
            if not leads_right:
                answer = f'visas som bild, men {reason}'
                continue
            answer = 'visas som bild, med länk till samma ritning på sidan Ritningar'
            shown += 1
            break
        print(f'{name}: {answer}')

    print(f'Ritningar som sidan visar som bild, med länk till samma ritning: {shown} av {len(DRAWINGS)}')
    if shown != len(DRAWINGS):
        print('FALLER: sidan visar inte de tre ritningarna med länk till samma ritning.')
        return 1
    print('HÅLLER: sidan visar de tre ritningarna, och länken under var och en leder till samma ritning.')
    return 0


def main():
    arguments = sys.argv[1:]
    if arguments[:1] == ['--byggd']:
        if len(arguments) != 2:
            print('FALLER: --byggd behöver en mapp som redan är publicerad.')
            return 1
        print('publish: inte kört, provet läser en mapp som redan är publicerad')
        return count_shown(arguments[1])

    own_folder = None if arguments else tempfile.mkdtemp(prefix='issue-175-')
    folder = arguments[0] if arguments else os.path.join(own_folder, 'site')
    try:
        published = subprocess.run([INTERLINGUA, 'publish', '.', folder], capture_output=True, text=True)
        last = published.stdout.strip().splitlines()[-1] if published.stdout.strip() else published.stderr.strip()
        print(f'publish: slutkod {published.returncode}, {last}')
        if published.returncode != 0:
            return 1
        return count_shown(folder)
    finally:
        # Provet tar bara bort den mapp det själv skapade, aldrig en mapp som den som kör provet har namngett.
        if own_folder:
            shutil.rmtree(own_folder)


if __name__ == '__main__':
    sys.exit(main())
