"""issue-256-lagg-marken.py: lägger de dolda märkena i kartan över Ta fram statistik, för ärende #256.

Körs från lagrets rot:

    python3 docs/acceptance-shots/issue-256-lagg-marken.py [FIL]

FIL är kartan, som standard `layout/Exempel/Ta fram statistik karta.drawio.svg`. Skriptet skriver märkena i den inbäddade
ritningen, attributet `content` i filens rot-`<svg>`, och rör ingenting annat i filen. Bilden är därför byte för byte
den som fanns. Skriptet vägrar köra på en karta som redan har märken.

Märkena är de som `interlingua import drawio` läser (nickdin/interlingua#1478). Varje märke är ett attribut på ett
`<object>` som läggs runt cellen, så som draw.io skriver det under Redigera data:

- Rutans ram `b-*` blir rutans element: `label` är namnet ur namnraden `t-*`, `type` är typen ur typraden `*-id`, utan
  begreppsnumret. Ramen får också `noLabel=1` i sin stil. Utan den ritar draw.io namnet över ramens mitt nästa gång
  någon sparar filen, eftersom ramen nu har en `label`.
- `decoration="true"` på bakgrundsramen, teckenförklaringens rubrik och texter, och i varje ruta på namnraden, typraden
  och texten. Cellens text flyttas till objektets `label`, så att den ritas som förut.
- Pilar får `type`: läser och skriver är "har åtkomst till", ger form åt och tillhandahåller är "associeras med".
  Läser får `access="read"` och skriver `access="write"`. Aggregerar och använder behöver inget märke.

Pilarnas ord, strecken under rutornas namn och teckenförklaringens streck får inga märken.
"""
import html
import re
import sys
import xml.etree.ElementTree as ET

DEFAULT_FILE = 'layout/Exempel/Ta fram statistik karta.drawio.svg'

# Pilens ord -> (relationstypens term, åtkomstläge). Pilar med andra ord får inget märke.
ARROW_WORDS = {
    'läser': ('har åtkomst till', 'read'),
    'skriver': ('har åtkomst till', 'write'),
    'ger form åt': ('associeras med', None),
    'tillhandahåller': ('associeras med', None),
}
LEGEND_TEXTS = ('legend-title', 'legend-t0', 'legend-t1', 'legend-t2', 'legend-t3')
BACKGROUND = 'frame'


def plain(value):
    """Cellens text utan taggar och med entiteterna upplösta."""
    return ' '.join(html.unescape(re.sub('<[^>]+>', ' ', value or '')).split())


def without_number(type_line):
    """Typraden utan begreppsnumret: 'Informationsobjekt (C-060)' blir 'Informationsobjekt'."""
    stripped = re.sub(r'\s*\(C-\d+\)\s*$', '', plain(type_line))
    if not stripped or stripped == plain(type_line):
        sys.exit(f'typraden "{type_line}" slutar inte med ett begreppsnummer')
    return stripped


def escape_attribute(text):
    """Så som draw.io skriver ett attribut i `content`: de fem tecknen, radbrytning som &#10;."""
    return (text.replace('&', '&amp;').replace('<', '&lt;').replace('>', '&gt;')
            .replace('"', '&quot;').replace('\n', '&#10;'))


def wrap(parent, cell, marks):
    """Lägger cellen i ett <object> med märkena. Cellens id och text flyttas till objektet."""
    index = list(parent).index(cell)
    wrapper = ET.Element('object')
    wrapper.set('label', marks.pop('label', cell.attrib.pop('value', '')))
    cell.attrib.pop('value', None)
    for name, value in marks.items():
        wrapper.set(name, value)
    wrapper.set('id', cell.attrib.pop('id'))
    parent.remove(cell)
    wrapper.append(cell)
    parent.insert(index, wrapper)


def mark_content(content):
    """Den inbäddade ritningen med märkena, som text. Samma indrag och radbrytningar som förut."""
    tree = ET.fromstring(content)
    root = tree.find('.//root')
    if root.find('object') is not None:
        sys.exit('kartan har redan märken; skriptet körs bara på en karta utan')
    cells = {c.get('id'): c for c in root.findall('mxCell')}

    # Varje ruta är en grupp (style="group") vars ram heter b-<grupp>, namnrad t-<grupp>, typrad <grupp>-id och text
    # <grupp>-def.
    groups = [i for i, c in cells.items() if c.get('style') == 'group']
    if not groups:
        sys.exit('kartan har inga grupper, alltså inga rutor')
    plan = []
    for group in groups:
        frame, name, kind, definition = (cells[i] if i in cells else sys.exit(f'cellen {i} saknas')
                                         for i in (f'b-{group}', f't-{group}', f'{group}-id', f'{group}-def'))
        plan.append((frame, {'label': plain(name.get('value')), 'type': without_number(kind.get('value'))}))
        plan += [(name, {'decoration': 'true'}), (kind, {'decoration': 'true'}),
                 (definition, {'decoration': 'true'})]
    plan.append((cells[BACKGROUND], {'decoration': 'true'}))
    plan += [(cells[i], {'decoration': 'true'}) for i in LEGEND_TEXTS]

    # Pilens ord är värdet i barncellen <pil>-l, en ordbit som hänger på pilen.
    for cell in cells.values():
        if cell.get('edge') != '1' or cell.get('source') is None:
            continue
        words = [c for c in cells.values() if c.get('parent') == cell.get('id')]
        if len(words) != 1:
            sys.exit(f'pilen {cell.get("id")} har {len(words)} ord, inte ett')
        word = plain(words[0].get('value'))
        if word in ARROW_WORDS:
            relation_type, access = ARROW_WORDS[word]
            marks = {'type': relation_type}
            if access:
                marks['access'] = access
            plan.append((cell, marks))
        elif word not in ('aggregerar', 'använder'):
            sys.exit(f'pilen {cell.get("id")} har ordet "{word}", som skriptet inte känner')

    for cell, marks in plan:
        if marks.get('type') and cell.get('vertex') == '1':
            # Ramens namn ska inte ritas: ramen har nu en label, och bilden ska se ut som förut.
            cell.set('style', cell.get('style') + 'noLabel=1;')
        wrap(root, cell, dict(marks))

    ET.indent(tree, space='  ')
    return ET.tostring(tree, encoding='unicode') + '\n'


def main():
    path = sys.argv[1] if len(sys.argv) > 1 else DEFAULT_FILE
    with open(path, encoding='utf-8', newline='') as handle:
        svg = handle.read()
    found = list(re.finditer(r' content="([^"]*)"', svg))
    if len(found) != 1:
        sys.exit(f'{path}: {len(found)} attribut content i filen, inte ett')
    old = html.unescape(found[0].group(1))
    if escape_attribute(old) != found[0].group(1):
        sys.exit(f'{path}: ritningen skrivs inte tillbaka så som den lästes, skriptet ändrar ingenting')
    new = mark_content(old)
    start, end = found[0].span(1)
    with open(path, 'w', encoding='utf-8', newline='') as handle:
        handle.write(svg[:start] + escape_attribute(new) + svg[end:])
    print(f'{path}: märkena lagda, {new.count("<object")} celler har ett omslag')


if __name__ == '__main__':
    main()
