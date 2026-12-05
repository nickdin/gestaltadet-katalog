"""issue-264-namn.py: prov för ärende #264, kört från lagrets rot.

Sex lösningar och fyra produkter i exemplen byter namn efter namnreglerna för Lösning (C-055) och Produkt (C-014).
Bara lösningen och produkten byter namn. Informationsobjektet Felanmälan, modulen Hyra, fastighetssystemet som system
och applikationerna Föreningsregistret och Beräkningstjänsten heter som förut. Provet läser därför varje träff på ett
gammalt ord och kräver att den står i ett facit som säger vilken del meningen gäller.

    python3 docs/acceptance-shots/issue-264-namn.py                provet på lagret
    python3 docs/acceptance-shots/issue-264-namn.py --rot MAPP     provet på en kopia av lagret i MAPP
    python3 docs/acceptance-shots/issue-264-namn.py --kopior       gör tio felaktiga kopior och kör provet på var och en

Provet läser varje .md-fil utanför docs/adr och docs/acceptance-shots, och varje ritning under layout/. Basens filer
läser det med git show ur det lager det körs från, också när --rot pekar på en kopia.

Provet faller (slutkod 1) med en rad per fel. Raden börjar med vilken kontroll som föll:

- [lösning]   Ett gammalt ord (Felanmälan, Hyra, fastighetssystemet, Beräkningstjänsten, registerlösningen) står i en
              mening som facit DELAR inte känner. Då bär en lösning ett gammalt namn, eller så är meningen ny och oläst.
              Samma kontroll faller om meningen "Lösningen i domänen Uppföljning erbjuder" står kvar.
- [del]       En mening i facit DELAR saknas. Då har en del bytt namn: informationsobjektet, modulen, systemet eller
              applikationen.
- [nytt namn] En mening i facit NYA saknas. Facit har varje mening som ärendet ändrade, som den ska lyda.
- [produkt]   En av de fyra produkterna står i bestämd form med stor bokstav utanför facit.
- [ritning]   Ritningen Bidragsprövning förmåga och lösning är inte basens ritning med de fyra texterna bytta, i den
              inbäddade ritningen eller i bilden. En ruta som tappat store_id, en flyttad pil eller en femte ändrad text
              fäller kontrollen.
- [godkänd]   En av de tre texter som var godkända 2 december 2026 är ändrad mot basen eller bär ett av namnen.
              Sidan Besluten bakom katalogen flyttade #262 till docs/adr/README.md utan märkning; där prövas bara
              att den inte bär ett av namnen.
              Den kontrollen håller också på basen. Den är en vakt och inget bevis på en ändring.

Bilden jämförs utan de PNG-bilder draw.io lägger in som reserv för varje text. De visas bara där webbläsaren inte kan
visa texten, och provet läser dem inte.

En fil som inte fanns när provet skrevs och som bär ett gammalt ord står inte i facit. Provet skriver ut den som oläst
och fäller den på de mönster som alltid gäller lösningen: "lösningen Felanmälan", "Felanmälans" och liknande. Den
fälls också på en produkt i bestämd form med stor bokstav, som "Verksamhetsbidraget".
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

BASE = 'f02b5d4'
HERE = os.getcwd()
DRAWING = 'layout/Exempel/Bidragsprövning förmåga och lösning.drawio.svg'
BRINK = 'docs/exempel/brinkstadsbostader.md'
MYND = 'docs/exempel/myndigheten-for-foreningsstod.md'
RESEARCH = 'docs/research/informationsklassning-var-klassen-sitter.md'
APPROVED = ['docs/startsida.md', 'docs/sa-marks-texterna.md', 'docs/besluten-bakom-katalogen.md']
# En godkänd text som ett annat ärende har flyttat, och dess nya plats (#262).
MOVED = {'docs/besluten-bakom-katalogen.md': 'docs/adr/README.md'}

OLD_WORD = re.compile(r'Felanmälan\w*|\bHyra\b|[Ff]astighetssystemet\w*|Beräkningstjänsten\w*|[Rr]egisterlösning\w*')
PRODUCT_WORD = re.compile(r'Verksamhetsbidraget\w*|Felavhjälpningen\w*|Hyresförhållandet\w*|Boendet\w*')
# Mönster som alltid gäller lösningen, för filer som facit inte känner.
ALWAYS_SOLUTION = re.compile(r'[Ll]ösning(en|arna) (Felanmälan|Hyra\b|Beräkningstjänsten)|Felanmälans\b|[Rr]egisterlösning'
                             r'|Lösningen i domänen Uppföljning erbjuder')
NAMES = re.compile(r'Felanmälan|\bHyra\b|[Ff]astighetssystemet|[Rr]egisterlösning|Beräkningstjänsten|Verksamhetsbidrag\b'
                   r'|Verksamhetsbidraget|Felavhjälpning|Hyresförhållande|Boende i en hyrd|Boendet|Felhanteringen'
                   r'|Hyresadministrationen|Systemförvaltningen|Registerförvaltningen|Statistikframställningen'
                   r'|Beloppsuträkningen')

# Facit över delarna: fil, meningens kärna, vad ordet är där. Varje kärna står exakt en gång i filen.
DELAR = [
    ('concepts/C-055 Lösning.md', 'delar fastighetssystemet, och en ändring', 'systemet'),
    ('concepts/C-069 Verksamhetsförmåga.md', 'skär ut Beräkningstjänsten med sina rutiner', 'applikationen'),
    ('concepts/C-071 Applikation.md',
     'Åtgärda en felanmälan fastighetssystemet. Fastighetssystemet använder Ekonomisystemet', 'systemet'),
    ('concepts/C-071 Applikation.md', 'utförs utan fastighetssystemet', 'systemet'),
    ('concepts/C-071 Applikation.md', 'måste fastighetssystemet vara i bruk', 'systemet'),
    ('concepts/C-128 Applikationstjänst.md', 'applikationen Beräkningstjänsten ger', 'applikationen'),
    ('concepts/C-157 Verksamhetsbeteende.md', 'Åtgärda en felanmälan fastighetssystemet, där ingen tjänst', 'systemet'),
    ('concepts/C-166 Informationstillgång.md', 'Anta att fastighetssystemet hos bostadsbolaget kraschar', 'systemet'),
    ('concepts/C-166 Informationstillgång.md', 'I fastighetssystemet uppfylls kravet', 'systemet'),
    ('concepts/C-204 Transaktionsdata.md', 'Hyresfordran, Betalning och Felanmälan hos Brinkstadsbostäder',
     'informationsobjektet'),
    ('concepts/C-209 Ansvar.md', 'fastighetssystemets modul', 'systemet'),
    ('concepts/C-211 Koppling.md', 'Fastighetssystemets moduler delar grunddata och release', 'systemet'),
    (BRINK, '**Hyra ut en lägenhet** löper', 'processen Hyra ut en lägenhet'),
    (BRINK, '- **Felanmälan** och dess **arbetsorder**', 'informationsobjektet'),
    (BRINK, 'chefen för kundcenter för Felanmälan.', 'informationsobjektet'),
    (BRINK, 'skriver Felanmälan, som chefen för kundcenter äger', 'informationsobjektet'),
    (BRINK, 'aldrig om Felanmälan.', 'informationsobjektet'),
    (BRINK, '- **Hyra**: hyresavtal', 'modulen'),
    (BRINK, 'informationsobjekten Felanmälan och Arbetsorder', 'informationsobjektet'),
    (BRINK, 'De två delar fastighetssystemet, som är en komponent i båda', 'systemet'),
    (BRINK, 'varje release av fastighetssystemet är en påverkan', 'systemet'),
    (BRINK, 'och Hyra skickar sina verifikationer dit', 'modulen'),
    (BRINK, 'direkt i fastighetssystemet. Det är granskning.', 'systemet'),
    (BRINK, 'processerna Hyra ut en lägenhet och Åtgärda en felanmälan', 'processen Hyra ut en lägenhet'),
    (BRINK, 'applikation (C-071) med fastighetssystemet', 'systemet'),
    (BRINK, 'genom fastighetssystemets delade release', 'systemet'),
    (MYND, 'Det andra låter Beräkningstjänsten hämta uppgifterna ur registret själv.', 'applikationen'),
    (MYND, 'lösningen som realiserar Beräkningstjänsten ställer kraven', 'applikationen'),
    (MYND, 'Beräkningstjänsten räknar ut 240 000 kronor', 'applikationen'),
    (MYND, '- **Beräkningstjänsten**: räknar ut verksamhetsbidraget', 'applikationen'),
    (MYND, 'Chefen kan skära ut Beräkningstjänsten med sina rutiner som en mindre lösning.', 'applikationen'),
    (MYND, 'hämtar Beräkningstjänsten uppgifterna ur Föreningsregistret', 'applikationen'),
    (MYND, '- **Föreningsregistret**: föreningar, företrädare och kontonummer', 'applikationen Föreningsregistret'),
    (MYND, 'Verksamhetsbidragets storlek beräknas', 'saken i löpande text, först i meningen'),
    ('docs/lagar.md', 'fastighetssystemets moduler Hyra och Teknisk förvaltning', 'systemet och modulen'),
    ('docs/lagar.md', 'modulerna i fastighetssystemet delar grunddata och release', 'systemet'),
    (RESEARCH, 'och fastighetssystemet måste klara timmen', 'systemet'),
    (RESEARCH, 'Fastighetssystemet rymmer både Lägenhetsanpassning', 'systemet'),
    (DRAWING, 'Beräkningstjänsten med sina rutiner. Lösningen håller Beräkningsinformation.', 'applikationen'),
]

# Facit över de nya namnen: varje mening som ärendet ändrade, som den ska lyda. Var och en står exakt en gång i filen.
NYA = [
    (BRINK, 'Boende i en hyrd lägenhet är bolagets produkt mot hyresgästen.'),
    (BRINK, 'Boende i en hyrd lägenhet består av två produkter. Hyresförhållande erbjuds av lösningen '
            'Hyresadministrationen, och uthyrningschefen svarar för vad det lovar. Felavhjälpning erbjuds av lösningen '
            'Felhanteringen, och teknisk chef svarar för vad den lovar. Hyresgästen anmäler själv felet i appen, och '
            'fem arbetsdagar är Felhanteringens eget löfte.'),
    (BRINK, 'För Boende i en hyrd lägenhet som helhet ansvarar vd'),
    (BRINK, 'Hyresgäst skapas i uthyrningschefens lösning, och Felhanteringen får objektet därifrån.'),
    (BRINK, 'Felhanteringen är en lösning: processen'),
    (BRINK, 'Felhanteringen hör hemma hos teknisk chef'),
    (BRINK, 'Tre möter komplexiteten i Felhanteringen.'),
    (BRINK, '- Felhanteringen skärs i tre lösningar'),
    (BRINK, 'Felhanteringen väger tungt.'),
    (BRINK, 'Hyresadministrationen är en annan lösning, uthyrningschefens.'),
    (BRINK, 'en påverkan som Felhanteringen måste svara på'),
    (BRINK, 'nyproduktion och lösningen Felhanteringen.'),
    (BRINK, 'Den rymmer lösningen Hyresadministrationen.'),
    (BRINK, 'Svagheten i Felhanteringen syns i indelningen.'),
    (BRINK, 'ta sig ur svagheten i Felhanteringen.'),
    (BRINK, 'de avvägningar om Felhanteringen som gick till vd'),
    (BRINK, 'och inte lösningen Felhanteringen.'),
    (BRINK, 'Det här är oförändrat: lösningen Felhanteringen,'),
    (BRINK, 'ett steg i Felhanteringen men lyder'),
    (BRINK, 'Ordningen i Felhanteringen drar åt andra hållet.'),
    (BRINK, 'Värdeerbjudandet bygger på Boende i en hyrd lägenhet.'),
    (BRINK, 'De fyra första ligger i Hyresadministrationen. Steget bo tillför värdet Lagat fel och ligger också i '
            'Felhanteringen.'),
    (BRINK, 'lösning (C-055) med Felhanteringen och dess'),
    (BRINK, 'med en svaghet i Felhanteringen och attesträtten'),
    (BRINK, 'med ordningen i Felhanteringen, där'),
    (BRINK, 'ur två lösningar, med Boende i en hyrd lägenhet'),
    (MYND, 'Verksamhetsbidrag är en produkt: myndigheten'),
    (MYND, 'Lösningen Statistikframställningen i domänen Uppföljning erbjuder den, också när'),
    (MYND, 'Chefen kan skära ut Beräkningstjänsten med sina rutiner som en mindre lösning. Den heter då '
           'Beloppsuträkningen och håller Beräkningsinformation.'),
    (MYND, 'Utformningen är lösningen Statistikframställningen, som rymmer Ta fram statistik,'),
    (MYND, 'Statistikframställningen erbjuder den, och chefen för Analysenheten är lösningsägare.'),
    ('docs/lagar.md', 'och lösningarna Hyresadministrationen och Felhanteringen har fått samma gräns'),
    ('docs/lagar.md', 'En ändring i lösningen Hyresadministrationen tvingar fram en ändring i lösningen Felhanteringen.'),
    ('concepts/C-014 Produkt.md', 'ansöker om Verksamhetsbidrag utan'),
    ('concepts/C-014 Produkt.md', 'blandar ofta. Verksamhetsbidrag aggregerar'),
    ('concepts/C-014 Produkt.md', 'Hyresförhållande hos Brinkstadsbostäder aggregerar'),
    ('concepts/C-014 Produkt.md', 'genom innehållet. Verksamhetsbidrag aggregerar'),
    ('concepts/C-014 Produkt.md', 'Produkten Verksamhetsbidrag aggregerar'),
    ('concepts/C-014 Produkt.md', 'Då har Verksamhetsbidrag utvecklats.'),
    ('concepts/C-014 Produkt.md', 'Anta att Felavhjälpning hos Brinkstadsbostäder'),
    ('concepts/C-014 Produkt.md', 'hur lösningen Felhanteringen är utformad'),
    ('concepts/C-014 Produkt.md', 'Verksamhetsbidrag bär ett erbjudande till föreningarna.'),
    ('concepts/C-014 Produkt.md', 'Verksamhetsbidrag lovar en prövning'),
    ('concepts/C-014 Produkt.md', 'Boende i en hyrd lägenhet hos Brinkstadsbostäder består av Hyresförhållande, som '
                                  'lösningen Hyresadministrationen erbjuder, och Felavhjälpning, som lösningen '
                                  'Felhanteringen erbjuder.'),
    ('concepts/C-014 Produkt.md', 'Felhanteringen lagar en droppande kran utan att Hyresadministrationen gör något '
                                  'den dagen'),
    ('concepts/C-014 Produkt.md', 'är Felhanteringens eget löfte. Felavhjälpning är en del av Boende i en hyrd '
                                  'lägenhet.'),
    ('concepts/C-014 Produkt.md', 'Verksamhetsbidrag blandar en prövning'),
    ('concepts/C-055 Lösning.md', 'Teknisk chef äger Felhanteringen, och bovärdarna på områdeskontoren'),
    ('concepts/C-055 Lösning.md', 'Felhanteringen och Hyresadministrationen hos Brinkstadsbostäder delar '
                                  'fastighetssystemet'),
    ('concepts/C-055 Lösning.md', 'bär den som en bedömning på Felhanteringen.'),
    ('concepts/C-069 Verksamhetsförmåga.md', 'skär ut Beräkningstjänsten med sina rutiner. De blir då en mindre '
                                             'lösning, Beloppsuträkningen, som ingår i'),
    ('concepts/C-069 Verksamhetsförmåga.md', 'Anta i stället att hen skär ut Beloppsuträkningen och ger den en egen '
                                             'ägare'),
    ('concepts/C-084 Överenskommelse.md', 'ansöker om Verksamhetsbidrag utan'),
    ('concepts/C-117 Arkitekturansvar.md', 'avvägningar om Felhanteringen som'),
    ('concepts/C-119 Extern produkt.md', 'Verksamhetsbidrag till föreningarna; Boende i en hyrd lägenhet;'),
    ('concepts/C-127 Verksamhetstjänst.md', 'produkten Felavhjälpning verksamhetstjänsten'),
    ('concepts/C-127 Verksamhetstjänst.md', 'ingen tjänst i Verksamhetsbidrag.'),
    ('concepts/C-148 Värdeerbjudande.md', 'och Verksamhetsbidrag bär ett erbjudande till dem'),
    ('concepts/C-148 Värdeerbjudande.md', 'Produkten är densamma, Boende i en hyrd lägenhet,'),
    ('concepts/C-148 Värdeerbjudande.md', 'bygger på Boende i en hyrd lägenhet, som består av en produkt ur lösningen '
                                          'Hyresadministrationen och en ur lösningen Felhanteringen.'),
    ('concepts/C-167 Informationsägare.md', 'Felhanteringen får Hyresgäst från uthyrningschefens lösning'),
    ('concepts/C-173 Verksamhetsprodukt.md', 'och Verksamhetsbidrag är dess verksamhetsprodukt'),
    ('concepts/C-173 Verksamhetsprodukt.md', 'och Boende i en hyrd lägenhet är bolagets.'),
    ('concepts/C-190 Värdeström.md', 'ligger i lösningen Hyresadministrationen, som'),
    ('concepts/C-190 Värdeström.md', 'ligger också i lösningen Felhanteringen, som'),
    ('concepts/C-190 Värdeström.md', 'erbjuder Boende i en hyrd lägenhet också'),
    ('concepts/C-191 Vara.md', 'och Boende i en hyrd lägenhet är en produkt'),
    ('concepts/C-209 Ansvar.md', 'Lösningsägaren för Felhanteringen svarar'),
    ('concepts/C-209 Ansvar.md', 'vyn över Felhanteringen visar'),
    ('concepts/C-210 Ram.md', 'Årsramen för lösningen Felhanteringen är'),
    ('concepts/C-210 Ram.md', 'årsramen för lösningen Felhanteringen;'),
    ('concepts/C-211 Koppling.md', 'tät koppling mellan Felhanteringen och Hyresadministrationen.'),
    ('concepts/C-216 Livskraft.md', 'Teknisk chef äger Felhanteringen, och bovärdarna arbetar'),
    ('concepts/C-220 Centralisering.md', 'teknisk chef äger Felhanteringen och kontorscheferna'),
]

# Ritningens fyra texter: förut, nu.
DRAWING_TEXTS = [
    ('Beräkningstjänsten är utskuren som en mindre lösning', 'Beloppsuträkningen är utskuren som en mindre lösning'),
    ('Beräkningstjänsten ingår i Ansökningshandläggningen och realiserar delen Beräkning av bidrag.',
     'Beloppsuträkningen ingår i Ansökningshandläggningen och realiserar delen Beräkning av bidrag.'),
    ('Tjänsten med sina rutiner. Den håller Beräkningsinformation.',
     'Beräkningstjänsten med sina rutiner. Lösningen håller Beräkningsinformation.'),
]
BOX_NAME = ('Beräkningstjänsten', 'Beloppsuträkningen')

FACIT_FILES = {entry[0] for entry in DELAR + NYA}

failures = []


def fail(check, message):
    failures.append(f'[{check}] {message}')


def read(root, path):
    with open(os.path.join(root, path), encoding='utf-8') as file:
        return file.read()


def base_text(path):
    result = subprocess.run(['git', 'show', f'{BASE}:{path}'], cwd=HERE, capture_output=True, text=True)
    if result.returncode != 0:
        sys.exit(f'git show {BASE}:{path} gick inte: {result.stderr.strip()}')
    return result.stdout


def scanned_files(root):
    """Varje .md-fil utanför docs/adr och docs/acceptance-shots, och varje ritning under layout/."""
    found = []
    for folder, folders, files in os.walk(root):
        relative = os.path.relpath(folder, root).replace(os.sep, '/')
        folders[:] = [name for name in folders
                      if name != '.git' and f'{relative}/{name}' not in ('docs/adr', 'docs/acceptance-shots')]
        for name in files:
            path = name if relative == '.' else f'{relative}/{name}'
            if name.endswith('.md') or (path.startswith('layout/') and name.endswith('.svg')):
                found.append(path)
    return sorted(found)


def lines_of(root, path):
    """Filens rader. En ritning ger den inbäddade ritningens text och bildens text, utan reservbilderna."""
    text = read(root, path)
    if not path.endswith('.svg'):
        return text.splitlines()
    match = re.search(r'content="([^"]*)"', text)
    model = html.unescape(html.unescape(match.group(1))) if match else ''
    image = re.sub(r'<image\b[^>]*/>', '', text[:match.start()] + text[match.end():] if match else text)
    return model.splitlines() + html.unescape(image).splitlines()


def check_words(root):
    """Varje träff på ett gammalt ord står i en mening facit känner, och varje mening i facit finns."""
    known = {}
    for path, core, kind in DELAR:
        known.setdefault(path, []).append(core)
    unread = []
    for path in scanned_files(root):
        lines = lines_of(root, path)
        for number, line in enumerate(lines, 1):
            if 'Lösningen i domänen Uppföljning erbjuder' in line:
                fail('lösning', f'{path}:{number}: lösningen i domänen Uppföljning står utan sitt namn')
            for pattern, check in ((OLD_WORD, 'lösning'), (PRODUCT_WORD, 'produkt')):
                for match in pattern.finditer(line):
                    if covered(line, match, known.get(path, [])):
                        continue
                    around = line[max(0, match.start() - 50):match.end() + 50].strip()
                    if path not in FACIT_FILES:
                        unread.append(f'{path}:{number}: …{around}…')
                        if ALWAYS_SOLUTION.search(line) or pattern is PRODUCT_WORD:
                            fail(check, f'{path}:{number}: {match.group(0)} i en fil facit inte känner: …{around}…')
                        continue
                    what = ('produkten står i bestämd form' if pattern is PRODUCT_WORD
                            else 'meningen står inte i facit över delarna')
                    fail(check, f'{path}:{number}: {match.group(0)}: {what}: …{around}…')
    for path, core, kind in DELAR:
        if not os.path.exists(os.path.join(root, path)):
            fail('del', f'{path}: filen saknas')
            continue
        text = '\n'.join(lines_of(root, path))
        count = text.count(core)
        if count == 0 or (count != 1 and not path.endswith('.svg')):
            fail('del', f'{path}: meningen om {kind} står {count} gånger, inte en: "{core}"')
    return unread


def covered(line, match, cores):
    """Sant om träffen ligger inuti en av facits kärnor på raden."""
    for core in cores:
        start = line.find(core)
        while start != -1:
            if start <= match.start() and match.end() <= start + len(core):
                return True
            start = line.find(core, start + 1)
    return False


def check_new(root):
    for path, sentence in NYA:
        count = read(root, path).count(sentence)
        if count != 1:
            fail('nytt namn', f'{path}: meningen står {count} gånger, inte en: "{sentence[:110]}"')


def canonical(element):
    """Elementet som jämförbart värde: namn, attribut i ordning, barn. Blanktecken mellan element räknas inte."""
    return (element.tag, tuple(sorted(element.attrib.items())), tuple(canonical(child) for child in element))


def split_drawing(text):
    match = re.search(r'content="([^"]*)"', text)
    model = html.unescape(match.group(1))
    image = re.sub(r'<image\b[^>]*/>', '<image/>', text[:match.start()] + text[match.end():])
    return model, image


def renamed(text, name_before, name_after):
    """Basens text med de fyra texterna bytta. Rutans namn byts bara där det står ensamt, mellan avgränsarna."""
    for before, after in DRAWING_TEXTS:
        text = text.replace(before, after)
    return text.replace(name_before, name_after)


def check_drawing(root):
    """Ritningen är basens ritning med de fyra texterna bytta, i den inbäddade ritningen och i bilden."""
    base_model, base_image = split_drawing(base_text(DRAWING))
    try:
        model, image = split_drawing(read(root, DRAWING))
        tree = ET.fromstring(model)
    except (AttributeError, ET.ParseError, FileNotFoundError) as error:
        fail('ritning', f'ritningen går inte att läsa som redigerbar ritning ({type(error).__name__})')
        return []
    wanted_model = renamed(base_model, f'value="{BOX_NAME[0]}"', f'value="{BOX_NAME[1]}"')
    if canonical(tree) != canonical(ET.fromstring(wanted_model)):
        fail('ritning', 'den inbäddade ritningen är inte basens med de fyra texterna bytta: ett namn står kvar, eller en '
                        'ruta, en pil eller ett store_id har ändrats')
    wanted_image = renamed(base_image, f'>{BOX_NAME[0]}</div>', f'>{BOX_NAME[1]}</div>')
    if image != wanted_image:
        fail('ritning', 'bilden är inte basens med de fyra texterna bytta: ett namn står kvar i bilden, eller en form '
                        'har flyttats')
    boxes = []
    for box in tree.iter('object'):
        texts = [cell.get('value') for cell in tree.iter('mxCell') if cell.get('parent') == box.get('id')]
        name = next((cell.get('value') for cell in tree.iter('mxCell') if cell.get('id') == f"t-{box.get('id')}"), '?')
        boxes.append(f"{box.get('id')}: {name}, store_id {box.get('store_id')}, {len(texts)} celler i rutan")
    return boxes


def check_approved(root):
    """Vakt: de tre texter som var godkända 2 december 2026 är basens, och ingen bär ett av namnen."""
    for path in APPROVED:
        if not os.path.exists(os.path.join(root, path)) and path in MOVED:
            # #262 flyttade sidan och tog bort dess märkning: den är inte längre
            # en godkänd text. Vakten prövar bara att den inte bär ett av namnen.
            moved = MOVED[path]
            if not os.path.exists(os.path.join(root, moved)):
                fail('godkänd', f'{path} saknas, och inte heller {moved} finns')
                continue
            match = NAMES.search(read(root, moved))
            if match:
                fail('godkänd', f'{moved} (flyttad från {path}): texten bär namnet {match.group(0)}')
            continue
        text = read(root, path)
        if text != base_text(path):
            fail('godkänd', f'{path}: texten är ändrad mot basen {BASE}')
        match = NAMES.search(text)
        if match:
            fail('godkänd', f'{path}: texten bär namnet {match.group(0)}')


def run(root):
    unread = check_words(root)
    check_new(root)
    boxes = check_drawing(root)
    check_approved(root)
    print(f'Lästa filer: {len(scanned_files(root))}. Meningar i facit över delarna: {len(DELAR)}. '
          f'Meningar i facit över de nya namnen: {len(NYA)}.')
    for line in boxes:
        print(f'ritningen, {line}')
    for line in unread:
        print(f'oläst, filen står inte i facit: {line}')
    if failures:
        per_check = {}
        for line in failures:
            per_check.setdefault(line.split(']')[0] + ']', []).append(line)
        for check, lines in per_check.items():
            print(f'{check} {len(lines)} fel')
            for line in lines[:4]:
                print(f'  {line[:330]}')
            if len(lines) > 4:
                print(f'  … och {len(lines) - 4} till')
        print(f'FALLER: {len(failures)} fel')
        sys.exit(1)
    print('HÅLLER: varje lösning och produkt bär sitt nya namn, varje del heter som förut, ritningen är basens med de '
          'fyra texterna bytta, och de tre godkända texterna är orörda.')


def swap(path, before, after):
    """En ändring i en kopia: byt en text mot en annan i en fil. Texten måste stå exakt en gång."""
    def change(root):
        text = read(root, path)
        if text.count(before) != 1:
            sys.exit(f'kopian går inte att göra: "{before}" står {text.count(before)} gånger i {path}')
        with open(os.path.join(root, path), 'w', encoding='utf-8') as file:
            file.write(text.replace(before, after))
    return change


def swap_in_drawing(part, before, after):
    """En ändring i ritningen, i den inbäddade ritningen ('modell') eller i bilden ('bild')."""
    def change(root):
        text = read(root, DRAWING)
        match = re.search(r'content="([^"]*)"', text)
        inside, outside = match.group(1), (text[:match.start()], text[match.end():])
        if part == 'modell':
            if before not in inside:
                sys.exit(f'kopian går inte att göra: "{before}" står inte i den inbäddade ritningen')
            inside = inside.replace(before, after)
        else:
            if before not in outside[1]:
                sys.exit(f'kopian går inte att göra: "{before}" står inte i bilden')
            outside = (outside[0], outside[1].replace(before, after))
        with open(os.path.join(root, DRAWING), 'w', encoding='utf-8') as file:
            file.write(outside[0] + 'content="' + inside + '"' + outside[1])
    return change


# De felaktiga kopiorna: vad som är fel, kontrollen som ska falla, ändringen.
COPIES = [
    ('en lösning heter Felanmälan igen, i Värdeström (C-190)', 'lösning',
     swap('concepts/C-190 Värdeström.md', 'ligger också i lösningen Felhanteringen, som',
          'ligger också i lösningen Felanmälan, som')),
    ('lösningen Hyra står kvar på sidan om lagarna', 'lösning',
     swap('docs/lagar.md', 'En ändring i lösningen Hyresadministrationen tvingar', 'En ändring i Hyra tvingar')),
    ('informationsobjektet Felanmälan har bytt namn till Felhanteringen i exemplet', 'del',
     swap(BRINK, '- **Felanmälan** och dess **arbetsorder**', '- **Felhanteringen** och dess **arbetsorder**')),
    ('modulen Hyra har bytt namn till Hyresadministrationen på sidan om lagarna', 'del',
     swap('docs/lagar.md', 'moduler Hyra och Teknisk förvaltning', 'moduler Hyresadministrationen och Teknisk förvaltning')),
    ('applikationen Beräkningstjänsten har bytt namn till Beloppsuträkningen i Applikationstjänst (C-128)', 'del',
     swap('concepts/C-128 Applikationstjänst.md', 'applikationen Beräkningstjänsten ger',
          'applikationen Beloppsuträkningen ger')),
    ('produkten står i bestämd form, Boendet i en hyrd lägenhet, i Extern produkt (C-119)', 'produkt',
     swap('concepts/C-119 Extern produkt.md', 'Boende i en hyrd lägenhet;', 'Boendet i en hyrd lägenhet;')),
    ('lösningen i domänen Uppföljning står utan sitt namn i avsnittet Livskraft', 'lösning',
     swap(MYND, 'Statistikframställningen erbjuder den, och chefen', 'Lösningen i domänen Uppföljning erbjuder den, och chefen')),
    ('bilden bär det nya namnet men den inbäddade ritningen det gamla', 'ritning',
     swap_in_drawing('modell', 'value=&quot;Beloppsuträkningen&quot;', 'value=&quot;Beräkningstjänsten&quot;')),
    ('den inbäddade ritningen bär det nya namnet men bilden det gamla', 'ritning',
     swap_in_drawing('bild', '>Beloppsuträkningen</div>', '>Beräkningstjänsten</div>')),
    ('rutan för den mindre lösningen har tappat sitt store_id', 'ritning',
     swap_in_drawing('modell', 'store_id=&quot;C-055&quot; id=&quot;b-tjanst&quot;', 'id=&quot;b-tjanst&quot;')),
]


def run_copies():
    """Gör varje felaktig kopia av lagret i en tillfällig mapp och kör provet på den."""
    wrong = 0
    for number, (what, check, change) in enumerate(COPIES, 1):
        with tempfile.TemporaryDirectory() as folder:
            copy = os.path.join(folder, 'lager')
            shutil.copytree(HERE, copy, ignore=shutil.ignore_patterns('.git'))
            change(copy)
            result = subprocess.run([sys.executable, os.path.abspath(__file__), '--rot', copy], cwd=HERE,
                                    capture_output=True, text=True)
        hits = [line.strip() for line in result.stdout.splitlines() if line.strip().startswith(f'[{check}] ')
                and not re.fullmatch(r'\[[^]]+\] \d+ fel', line.strip())]
        last = (result.stdout.strip().splitlines() or [result.stderr.strip()])[-1]
        fell = result.returncode == 1 and bool(hits)
        wrong += 0 if fell else 1
        print(f'kopia {number} ({what}): slutkod {result.returncode}; {last}')
        print(f'  {hits[0][:300] if hits else "ingen rad från kontrollen [" + check + "]"}')
    if wrong:
        print(f'FALLER: provet går igenom på {wrong} av {len(COPIES)} felaktiga kopior')
        sys.exit(1)
    print(f'HÅLLER: provet faller på alla {len(COPIES)} felaktiga kopior, vart och ett i den kontroll som kopian gäller')


def main():
    parser = argparse.ArgumentParser(description='Prov för ärende #264: namnen på lösningar och produkter i exemplen.')
    parser.add_argument('--rot', default=HERE, help='lagret som provas, om det inte är mappen provet körs från')
    parser.add_argument('--kopior', action='store_true', help='gör de felaktiga kopiorna och kör provet på dem')
    arguments = parser.parse_args()
    if arguments.kopior:
        run_copies()
    else:
        run(os.path.abspath(arguments.rot))


main()
