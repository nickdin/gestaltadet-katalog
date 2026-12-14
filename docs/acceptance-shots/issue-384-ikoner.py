"""Ticket #384: ikonerna och ikonarket, lästa ur lagret.

Körs från lagrets rot: python3 docs/acceptance-shots/issue-384-ikoner.py

En typ hittar sin ikon så här: ikoner/<typens term med små bokstäver>.svg.
Undantaget är Verksamhets-, Applikations- och Teknik- följt av ett av de sju
delade orden. Då är filen ikoner/<ordet>.svg.

Vilket elementnamn en ruta får bära står i tabellen NAMN. Varje rad säger
var i docs/exempel/ namnet står och vilket ord där som säger typen. Ordet
står på raden eller i rubriken över den. För några namn säger exemplet inte
typen med något ord. De raderna har None, och provet räknar upp dem.
"""
import glob
import os
import re
import sys
import xml.etree.ElementTree as ET

SHARED = ['process', 'funktion', 'aktivitet', 'händelse', 'tjänst', 'gränssnitt', 'samverkan']
SHEET = 'docs/research/notation-provritningar/ikonarket.html'
NS = '{http://www.w3.org/2000/svg}'
failures = []


def fail(text):
    failures.append(text)
    print('FEL:', text)


def read(path):
    with open(path, encoding='utf-8') as handle:
        return handle.read()


def concepts():
    found = {}
    for path in sorted(glob.glob('concepts/*.md')):
        front = read(path).split('\n---')[0] + '\n'
        term = re.search(r'^term: *(.*)$', front, re.M).group(1)
        covers = re.search(r'^covers:\n((?: *- .*\n)+)', front, re.M)
        ident = re.search(r'^id: *(.*)$', front, re.M).group(1)
        found[ident] = (term, re.findall(r'C-\d+', covers.group(1)) if covers else [])
    return found


def word(term):
    for prefix in ('Verksamhets', 'Applikations', 'Teknik'):
        for shared in SHARED:
            if term == prefix + shared:
                return shared
    return term.lower()


def drawing(element):
    """The shapes of an icon, without layout or presentation: what the eye sees."""
    return tuple(
        (child.tag.replace(NS, ''), tuple(sorted((k, ' '.join(v.split())) for k, v in child.attrib.items())))
        for child in element.iter() if child is not element)


store = concepts()
perspectives = {ident: covers for ident, (_, covers) in store.items() if covers}
types = sorted({t for covers in perspectives.values() for t in covers})
print(f'perspektiv: {len(perspectives)}, elementtyper: {len(types)}')

files = sorted(glob.glob('ikoner/*.svg'))
drawings = {}
for path in files:
    try:
        root = ET.fromstring(read(path))
    except ET.ParseError as error:
        fail(f'{path} går inte att läsa som SVG: {error}')
        continue
    if root.tag != NS + 'svg':
        fail(f'{path}: roten är inte svg')
    if root.get('fill') != 'none' or root.get('stroke') != 'currentColor':
        fail(f'{path}: roten har inte fill="none" och stroke="currentColor"')
    for element in root.iter():
        if element.get('fill', 'none') != 'none' or element.get('style') or element.tag == NS + 'style':
            fail(f'{path}: {element.tag.replace(NS, "")} har fyllning eller stil')
        if element.get('stroke', 'currentColor') != 'currentColor':
            fail(f'{path}: {element.tag.replace(NS, "")} har en färg')
    drawings[os.path.basename(path)[:-4]] = drawing(root)
print(f'ikonfiler: {len(files)}')

words = {word(store[t][0]) for t in types}
for t in types:
    if word(store[t][0]) not in drawings:
        fail(f'{store[t][0]} ({t}) har ingen ikonfil')
for extra in sorted(set(drawings) - words):
    fail(f'ikoner/{extra}.svg hör inte till någon elementtyp')

for p, covers in sorted(perspectives.items()):
    seen = {}
    for t in covers:
        shape = drawings.get(word(store[t][0]))
        if shape is None:
            continue
        if shape in seen:
            fail(f'{store[p][0]} ({p}): {seen[shape]} och {store[t][0]} ({t}) har samma teckning')
        seen[shape] = f'{store[t][0]} ({t})'

by_shape = {}
for name, shape in drawings.items():
    by_shape.setdefault(shape, []).append(name)
for names in by_shape.values():
    if len(names) > 1:
        fail(f'samma teckning i flera filer: {", ".join(names)}')

for shared in SHARED:
    holders = [t for t in types if word(store[t][0]) == shared]
    print(f'delat ord {shared}: {len(holders)} typer, en fil')
    if len(holders) < 2:
        fail(f'ordet {shared} delas inte av flera typer')

M = 'docs/exempel/myndigheten-for-foreningsstod.md'
B = 'docs/exempel/brinkstadsbostader.md'
# typ: (namn i rutan, fil, rad, namnet så som raden skriver det, ordet som säger typen)
NAMN = {
    'C-145': ('Hyresgästen', B, 202, 'hyresgästen', 'målgrupp (C-145)'),
    'C-146': ('Ett hem som fungerar', B, 162, 'ett hem som fungerar', 'behov'),
    'C-147': ('Att flytta', B, 162, 'att flytta', 'resan'),
    'C-069': ('Bidragsprövning', M, 255, 'Bidragsprövning', 'verksamhetsförmåga (C-069)'),
    'C-190': ('Att få stöd', M, 236, 'Att få stöd', 'värdeström'),
    'C-148': ('En bostad man får på kötid', B, 162, 'en bostad man får på kötid', 'värdeerbjudandet'),
    'C-195': ('Besked om stödet', M, 236, 'Besked om stödet', 'värdet'),
    'C-007': ('Myndigheten för föreningsstöd', M, 1, 'Myndigheten för föreningsstöd', None),
    'C-008': ('Bidragsgivning', M, 129, 'Bidragsgivningen', 'verksamhetsdomän'),
    'C-055': ('Ansökningshandläggningen', M, 121, 'Ansökningshandläggningen', 'lösning'),
    'C-014': ('Verksamhetsbidrag', M, 54, 'Verksamhetsbidrag', 'produkt'),
    'C-073': ('Föreningen Norrsken', M, 85, 'Föreningen Norrsken', None),
    'C-074': ('Handläggare', M, 121, 'Handläggare', 'rollen'),
    'C-167': ('Chefen för Register- och tillsynsenheten', M, 219,
              'Chefen för Register- och tillsynsenheten', 'informationsägare'),
    'C-206': ('Chefen för Analysenheten', M, 95, 'Chefen för Analysenheten', 'processägare'),
    'C-084': ('Att registret inte ändras under ansökningsomgången', M, 178,
              'att registret inte ändras under ansökningsomgången', 'kommit överens'),
    'C-127': ('Störningsjouren', B, 184, 'störningsjouren', 'verksamhetstjänst'),
    'C-130': ('Genomföra ansökningsomgången', M, 266, 'Genomföra ansökningsomgången', 'verksamhetsprocess'),
    'C-135': ('Ansökan kommer in', M, 95, 'Ansökan kommer in', None),
    'C-138': ('Kundcenter', B, 18, 'kundcenter', None),
    'C-141': ('Arkitekterna', M, 168, 'Arkitekterna', None),
    'C-156': ('Arkitekturrådet', M, 121, 'Arkitekturrådet', None),
    'C-158': ('Hålla föreningsregistret aktuellt', M, 257,
              'Hålla föreningsregistret aktuellt', 'verksamhetsfunktion'),
    'C-159': ('Lägenheten', B, 201, 'lägenheten', 'verksamhetsobjekt'),
    'C-182': ('Ledig lägenhet', B, 201, 'lägenheten som ledig', 'tillstånd'),
    'C-160': ('Pröva en ansökan', M, 48, 'Pröva en ansökan', 'handläggning'),
    'C-175': ('Skicka betalningsuppdraget', M, 133, 'skicka betalningsuppdraget', None),
    'C-178': ('Verksamhetsbidragets storlek', M, 58, 'Verksamhetsbidragets storlek', None),
    'C-060': ('Ansökan', M, 65, 'Ansökan', 'informationsobjekt'),
    'C-085': ('Förteckningen över utsatta roller', B, 60,
              'Förteckningen över utsatta roller', 'representation'),
    'C-198': ('Bidragsinformation', M, 254, 'Bidragsinformation', 'informationsområde'),
    'C-071': ('Ärendesystemet', M, 114, 'Ärendesystemet', None),
    'C-165': ('Datalagret', M, 261, 'datalagret', 'lagringsyta'),
    'C-128': ('E-tjänsten', M, 113, 'e-tjänsten', None),
    'C-131': ('Diarieföra en inkommen handling', M, 276,
              'Diarieföra en inkommen handling', 'applikationsprocess'),
    'C-176': ('Räknar ut verksamhetsbidraget', M, 117, 'räknar ut verksamhetsbidraget', None),
    'C-133': ('Bevaka frister', M, 276, 'Bevaka frister', 'applikationsfunktion'),
    'C-136': ('Avvikelselarm', B, 79, 'avvikelselarm', None),
    'C-139': ('Mina sidor', B, 80, 'Mina sidor', None),
    'C-072': ('Gemensam plattform', M, 119, 'gemensam plattform', 'plattform'),
    'C-079': ('Driftcentralen', B, 107, 'driftcentralen', None),
    'C-080': ('Bovärdens mobil', B, 78, 'bovärdens mobil', None),
    'C-088': ('Eget nät', B, 107, 'eget nät', None),
    'C-090': ('Ventilationsaggregat', B, 107, 'ventilationsaggregat', 'utrustning'),
    'C-091': ('Myndighetens datahall', M, 119, 'myndighetens datahall', None),
    'C-092': ('Stammar', B, 29, 'stammar', None),
    'C-093': ('Vatten', B, 55, 'vatten', None),
    'C-132': ('Ta nattlig säkerhetskopia', M, 276, 'Ta nattlig säkerhetskopia', 'teknikprocess'),
    'C-134': ('Hålla data återställbara', M, 276, 'Hålla data återställbara', 'teknikfunktion'),
    'C-012': ('Automatisk beräkning', M, 24, 'automatisk beräkning', 'initiativet'),
    'C-011': ('Utvecklingsportfölj', M, 20, 'utvecklingsportfölj', 'portfölj'),
    'C-239': ('Lokalavdelning', M, 107, 'Lokalavdelning', 'begrepp'),
}


def heading(lines, number):
    """The nearest ## heading above a line: it types the names in a list."""
    return next((line for line in reversed(lines[:number]) if line.startswith('## ')), '')


lines = {path: read(path).split('\n') for path in (M, B)}
untyped = []
for t, (name, path, number, form, type_word) in NAMN.items():
    line = lines[path][number - 1] if number <= len(lines[path]) else ''
    if form.lower() not in line.lower():
        fail(f'tabellen: {path} rad {number} har inte "{form}" ({t})')
    if type_word is None:
        untyped.append(f'{name} ({t})')
    elif type_word.lower() not in (line + ' ' + heading(lines[path], number)).lower():
        fail(f'tabellen: {path} rad {number} säger inte "{type_word}" om "{name}" ({t})')
named, unnamed, icons_named = 0, [], set()
if not os.path.exists(SHEET):
    fail(f'{SHEET} finns inte')
else:
    sections = dict(re.findall(r'<section data-perspective="(C-\d+)">(.*?)</section>', read(SHEET), re.S))
    for p, covers in sorted(perspectives.items()):
        boxes = re.findall(
            r'<div class="box" data-type="(C-\d+)">(<svg.*?</svg>)<div><div class="type">(.*?)</div>'
            r'<div class="(name|none)">(.*?)</div></div></div>', sections.get(p, ''))
        if sorted(box[0] for box in boxes) != sorted(covers):
            fail(f'arket: avsnittet för {store[p][0]} ({p}) visar inte exakt perspektivets typer')
        for t, svg, term, kind, name in boxes:
            icon = word(store[t][0])
            if term != store[t][0]:
                fail(f'arket: rutan för {t} säger {term}, lagret säger {store[t][0]}')
            if drawing(ET.fromstring(svg)) != drawings.get(icon):
                fail(f'arket: rutan för {term} ({t}) visar en annan teckning än ikoner/{icon}.svg')
            row = NAMN.get(t)
            if kind == 'name':
                named += 1
                icons_named.add(icon)
                if row is None:
                    fail(f'arket: {term} ({t}) bär "{name}", men exemplen ger inget namn den typen')
                elif name != row[0]:
                    fail(f'arket: {term} ({t}) bär "{name}", tabellen säger "{row[0]}"')
            else:
                unnamed.append(f'{term} ({t})')
                if row is not None:
                    fail(f'arket: {term} ({t}) saknar namn, tabellen säger "{row[0]}"')
    print(f'rutor med elementnamn: {named}, utan: {len(unnamed)}')
    print('utan elementnamn:', ', '.join(unnamed))
    print(f'raden säger inte typen med något ord ({len(untyped)}):', ', '.join(untyped))
    print('ikoner utan någon ruta med elementnamn:', ', '.join(sorted(words - icons_named)) or 'inga')

print('FALLER' if failures else 'HÅLLER', f'({len(failures)} fel)')
sys.exit(1 if failures else 0)
