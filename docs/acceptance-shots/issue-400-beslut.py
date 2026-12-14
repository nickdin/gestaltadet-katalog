#!/usr/bin/env python3
"""Prov för ärende #400: sajten förklarar inte ordet Beslut i texterna om Beslut (E-0180) med Styrbeslut (C-019).

Körs från lagrets rot: python3 docs/acceptance-shots/issue-400-beslut.py

Sajten markerar varje ord i en text som är en form av ett begrepps term, och rutan vid ordet länkar till begreppet.
Beslut är en tillåten term för Styrbeslut (C-019). Ordet Beslut i en text om informationsobjektet Beslut (E-0180)
får därför rutan för Styrbeslut, om det inte står som en länk till elementet.

Provet bygger sajten med `interlingua publish` i en tillfällig mapp och prövar tre saker:

1. Ingen sida för något som beskrivningen Statistikframställningen, nuläge (D-0002) räknar upp har ett markerat ord
   vars ruta länkar till Styrbeslut (C-019). Sidorna är beskrivningens egen, dess element, relationer och vyer och
   ritningen Informationen i Ta fram statistik (G-0002).
2. De tre texter som nämner informationsobjektet Beslut vid namn länkar namnet till sidan för Beslut (E-0180):
   Tabellerna i datalagret (E-0186), Ta fram statistik har åtkomst till Beslut (R-0045) och Tabellerna i datalagret
   ger form åt Beslut (R-0052). Sidan för Beslut (E-0180) har en första mening.
3. De åtta relationerna av typen ger form åt (C-232), R-0051 till R-0058, har en och samma lydelse i begreppets ord:
   "<representationen> bär uppgifter ur förekomsterna av [[<informationsobjektet>]]." Länken i meningen går till
   elementet som relationen slutar i.

Slutkod 0 och raden HÅLLER när allt stämmer, annars slutkod 1 och FALLER med en rad per fel.
Sökvägen till interlingua kan sättas med miljövariabeln INTERLINGUA. Provet ändrar ingenting i lagret.
"""
import html
import os
import re
import subprocess
import sys
import tempfile
from pathlib import Path

INTERLINGUA = os.environ.get('INTERLINGUA', str(Path.home() / 'Devbox/interlingua/.venv/bin/interlingua'))
DESCRIPTION = 'D-0002'
DIAGRAM = 'G-0002'
WRONG_CONCEPT = 'C-019'
OBJECT = 'E-0180'
NAMING_PAGES = ('E-0186', 'R-0045', 'R-0052')
FORM_RELATIONS = tuple(f'R-{number:04d}' for number in range(51, 59))
FORM_TYPE = 'C-232'
PHRASING = re.compile(r'^(?P<subject>.+) bär uppgifter ur förekomsterna av \[\[(?P<target>E-\d{4} [^\]]+)\]\]\.$')

# Ett markerat ord och begreppet dess ruta länkar till.
MARK = re.compile(
    r'<span class="term-mark" tabindex="0">(?P<word>[^<]*)<span class="term-box" role="tooltip">'
    r'<a href="[^"]*?(?P<concept>C-\d+)/index\.html">'
)
LEAD = re.compile(r'<p class="lead-sentence">(.*?)</p>', re.S)
BOX = re.compile(r'<span class="term-box".*?</span></span>', re.S)


def store_file(identity):
    """Lagrets fil för ett id, sökt i mapparna där id:t är filnamnets början."""
    found = [path for path in Path('.').glob(f'*/{identity} *.md') if path.parts[0] != 'docs']
    return found[0] if len(found) == 1 else None


def front_matter(path):
    """Radernas nyckel och värde i filens front matter, och listorna som rader under sin nyckel."""
    text = path.read_text(encoding='utf-8')
    block = text.split('---', 2)[1]
    values, lists, key = {}, {}, None
    for line in block.splitlines():
        entry = re.match(r"^([a-z_]+):\s*(.*)$", line)
        if entry:
            key = entry.group(1)
            values[key] = entry.group(2).strip().strip("'\"")
            lists[key] = []
        elif key and line.strip().startswith('- '):
            lists[key].append(line.strip()[2:].strip().strip("'\""))
    return values, lists


def link_id(link):
    match = re.match(r'\[\[([A-Z]-\d+)', link)
    return match.group(1) if match else None


def shown(markup):
    """En bit av sidan som läsaren ser den: rutorna vid de markerade orden och alla taggar borta."""
    text = re.sub(r'<[^>]+>', ' ', BOX.sub('', markup))
    return re.sub(r'\s+', ' ', html.unescape(text)).replace(' .', '.').replace(' ,', ',').strip()


def main():
    failures = []
    description = store_file(DESCRIPTION)
    if description is None:
        print(f'FALLER:\n- lagret har ingen beskrivning {DESCRIPTION}')
        return 1
    _, lists = front_matter(description)
    pages = [DESCRIPTION, DIAGRAM]
    for key in ('views', 'elements', 'relations'):
        pages += [link_id(link) for link in lists.get(key, []) if link_id(link)]
    pages = sorted(set(pages))

    with tempfile.TemporaryDirectory(prefix='issue-400-') as scratch:
        done = subprocess.run([INTERLINGUA, 'publish', '.', scratch], capture_output=True, text=True)
        if done.returncode != 0:
            last = (done.stderr or done.stdout).strip().splitlines()[-1:]
            print(f'FALLER:\n- interlingua publish föll: {" ".join(last)}')
            return 1
        site = {}
        for page in pages:
            path = Path(scratch) / 'file' / page / 'index.html'
            if path.exists():
                site[page] = path.read_text(encoding='utf-8')
            else:
                failures.append(f'sajten har ingen sida för {page}')

    # 1. Inget markerat ord länkar till Styrbeslut.
    wrong = 0
    for page, text in site.items():
        words = [match.group('word') for match in MARK.finditer(text) if match.group('concept') == WRONG_CONCEPT]
        if words:
            wrong += len(words)
            failures.append(
                f'sidan för {page} markerar {len(words)} ord med rutan för Styrbeslut ({WRONG_CONCEPT}): '
                f'{", ".join(sorted(set(words)))}'
            )
    print(f'1. Sidor lästa: {len(site)} av {len(pages)}. Markerade ord med rutan för Styrbeslut ({WRONG_CONCEPT}): {wrong}.')

    # 2. Namnet Beslut är en länk till elementet.
    lead = LEAD.search(site.get(OBJECT, ''))
    if lead and shown(lead.group(1)):
        print(f'2. {OBJECT}: {shown(lead.group(1))}')
    else:
        failures.append(f'sidan för {OBJECT} har ingen första mening')
    for page in NAMING_PAGES:
        lead = LEAD.search(site.get(page, ''))
        if not lead:
            failures.append(f'sidan för {page} har ingen första mening')
            continue
        links = len(re.findall(rf'<a href="\.\./{OBJECT}/index\.html">Beslut\b', lead.group(1)))
        print(f'2. {page}: {shown(lead.group(1))} Länkar till Beslut ({OBJECT}): {links}.')
        if links != 1:
            failures.append(f'första meningen på sidan för {page} har {links} länkar till Beslut ({OBJECT}), ska ha en')

    # 3. De åtta relationerna ger form åt har en lydelse, och länken går till relationens mål.
    held = 0
    for identity in FORM_RELATIONS:
        path = store_file(identity)
        if path is None:
            failures.append(f'lagret har ingen relation {identity}')
            continue
        values, _ = front_matter(path)
        if link_id(values.get('type', '')) != FORM_TYPE:
            failures.append(f'{identity} har inte typen ger form åt ({FORM_TYPE})')
            continue
        match = PHRASING.match(values.get('description', ''))
        if not match:
            failures.append(
                f'{identity} har inte lydelsen "... bär uppgifter ur förekomsterna av [[...]].": '
                f'{values.get("description", "")}'
            )
            continue
        target = values.get('to', '').strip('[]')
        if match.group('target') != target:
            failures.append(
                f'{identity} länkar till {match.group("target")} i meningen, men relationen slutar i {target}'
            )
            continue
        held += 1
    print(f'3. Relationer ger form åt ({FORM_TYPE}) med lydelsen "bär uppgifter ur förekomsterna av": {held} av {len(FORM_RELATIONS)}.')

    if failures:
        print('FALLER:')
        for line in failures:
            print(f'- {line}')
        return 1
    print(
        f'HÅLLER: ingen av de {len(site)} sidorna om beskrivningen {DESCRIPTION} markerar ett ord med rutan för '
        f'Styrbeslut ({WRONG_CONCEPT}), namnet Beslut länkar till {OBJECT} i tre texter, och de åtta relationerna '
        f'ger form åt ({FORM_TYPE}) har en lydelse.'
    )
    return 0


if __name__ == '__main__':
    sys.exit(main())
