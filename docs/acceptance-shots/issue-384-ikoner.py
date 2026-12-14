"""Ticket #384: ikonerna och ikonarket, lästa ur lagret.

Körs från lagrets rot: python3 docs/acceptance-shots/issue-384-ikoner.py

En typ hittar sin ikon så här: ikoner/<typens term med små bokstäver>.svg.
Undantaget är Verksamhets-, Applikations- och Teknik- följt av ett av de sju
delade orden. Då är filen ikoner/<ordet>.svg.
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

examples = ''.join(read(p) for p in glob.glob('docs/exempel/*.md')).lower()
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
            if kind == 'name':
                named += 1
                icons_named.add(icon)
                if name.lower() not in examples:
                    fail(f'arket: elementnamnet "{name}" ({t}) står inte i docs/exempel/')
            else:
                unnamed.append(f'{term} ({t})')
    print(f'rutor med elementnamn: {named}, utan: {len(unnamed)}')
    print('utan elementnamn:', ', '.join(unnamed))
    print('ikoner utan någon ruta med elementnamn:', ', '.join(sorted(words - icons_named)) or 'inga')

print('UNDERKÄNT' if failures else 'GODKÄNT', f'({len(failures)} fel)')
sys.exit(1 if failures else 0)
