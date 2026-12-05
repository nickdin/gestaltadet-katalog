"""Gör en kopia av en ritning med en pil "ses från", för ärendena #242 och #302.

Körs mot en kopia av ritningen, aldrig mot en fil under layout/ i lagret. Skriptet vägrar en sökväg under layout/.
Ritningen skrivs över på plats, så ange alltid sökvägen till en kopia.

Läge 1, en ny pil från Lösningsstyrning (C-047) i ritningen Styrning flöde:

    python3 docs/acceptance-shots/issue-242-ses-fran-kopia.py <ritning> <pilens text> <rutans text>

Skriptet lägger till en ruta med rutans text och en pil från rutan inom Lösningsstyrning (C-047) till den nya rutan.
Pilens text läggs i en egen cell under pilen, som i lagrets ritningar. Texten kan vara tom, och då läggs ingen cell till.

Läge 2, en pil i omslag i ritningen Ta fram statistik karta (ärende #302):

    python3 docs/acceptance-shots/issue-242-ses-fran-kopia.py --omslag <ritning> <pilens text>

draw.io lägger en cell i ett <object> när cellen har egna egenskaper. Id:t sitter då på omslaget och inte på pilen. Skriptet
ger pilen e-access-0, som ligger i ett omslag, texten, i cellen under pilen.
"""
import html
import os
import re
import sys


def refuse_layout(path):
    layout = os.path.realpath('layout') + os.sep
    if os.path.realpath(path).startswith(layout):
        sys.exit(f'FEL: {path} ligger under layout/. Ange en kopia utanför lagrets ritningar.')


def read_model(path):
    raw = open(path, encoding='utf-8').read()
    match = re.search(r'content="([^"]*)"', raw)
    return raw, match, html.unescape(match.group(1))


def write_model(path, raw, match, model):
    open(path, 'w', encoding='utf-8').write(raw.replace(match.group(0), 'content="' + html.escape(model, quote=True) + '"'))


def new_arrow(path, label, box_text):
    raw, match, model = read_model(path)
    # 20 är rutan inom gruppen Lösningsstyrning i ritningen Styrning flöde (grupp 19).
    if '<mxCell id="20"' not in model or 'Lösningsstyrning' not in model:
        sys.exit('FEL: ritningen har ingen ruta för Lösningsstyrning (C-047) med id 20')
    addition = f'''        <mxCell id="kopia-ruta" parent="1" style="rounded=0;whiteSpace=wrap;html=1;fillColor=#f3f3f3;strokeColor=#4d4d4d;" value="{html.escape(box_text, quote=True)}" vertex="1">
          <mxGeometry height="40" width="120" x="1000" y="612" as="geometry" />
        </mxCell>
        <mxCell id="kopia-pil" edge="1" parent="1" source="20" target="kopia-ruta" style="edgeStyle=orthogonalEdgeStyle;endArrow=classic;html=1;" value="">
          <mxGeometry relative="1" as="geometry" />
        </mxCell>
'''
    if label:
        addition += f'''        <mxCell id="kopia-pil-text" connectable="0" parent="kopia-pil" style="edgeLabel;html=1;align=center;verticalAlign=middle;resizable=0;points=[];fontSize=8;" value="{html.escape(label, quote=True)}" vertex="1">
          <mxGeometry relative="1" as="geometry" />
        </mxCell>
'''
    end = model.index('</root>')
    write_model(path, raw, match, model[:end] + addition + model[end:])
    print(f'{path}: pil "{label}" från Lösningsstyrning till en ruta "{box_text}"')


def wrapped_arrow(path, label):
    raw, match, model = read_model(path)
    # Pilen e-access-0 ligger i ett omslag, och dess text ligger i cellen e-access-0-l under omslagets id,
    # som i övriga ritningar.
    pattern = re.compile(r'(<mxCell id="e-access-0-l"[^>]*?\bvalue=")[^"]*(")')
    if not re.search(r'<object\b[^>]*\bid="e-access-0"', model) or not pattern.search(model):
        sys.exit('FEL: ritningen har inget omslag e-access-0 med en textcell e-access-0-l under')
    model = pattern.sub(lambda found: found.group(1) + html.escape(label, quote=True) + found.group(2), model, count=1)
    write_model(path, raw, match, model)
    print(f'{path}: pilen e-access-0 i ett omslag har nu texten "{label}"')


args = sys.argv[1:]
if args and args[0] == '--omslag' and len(args) == 3:
    refuse_layout(args[1])
    wrapped_arrow(args[1], args[2])
elif len(args) == 3 and args[0] != '--omslag':
    refuse_layout(args[0])
    new_arrow(*args)
else:
    sys.exit(__doc__)
