"""Gör en kopia av en ritning med en pil från Lösningsstyrning (C-047) till en ny ruta, för ärende #242.

Körs mot en kopia av ritningen, aldrig mot en fil under layout/ i lagret:

    python3 docs/acceptance-shots/issue-242-ses-fran-kopia.py <ritning> <pilens text> <rutans text>

Skriptet lägger till en ruta med rutans text och en pil från rutan inom Lösningsstyrning (C-047) i
ritningen Styrning flöde till den nya rutan. Pilens text kan vara tom. Ritningen skrivs över på
plats, så ange alltid sökvägen till en kopia.
"""
import html
import re
import sys

path, label, box_text = sys.argv[1:4]

raw = open(path, encoding='utf-8').read()
match = re.search(r'content="([^"]*)"', raw)
model = html.unescape(match.group(1))

# 20 är rutan inom gruppen Lösningsstyrning i ritningen Styrning flöde (grupp 19).
if '<mxCell id="20"' not in model or 'Lösningsstyrning' not in model:
    sys.exit('FEL: ritningen har ingen ruta för Lösningsstyrning (C-047) med id 20')

addition = f'''        <mxCell id="kopia-ruta" parent="1" style="rounded=0;whiteSpace=wrap;html=1;fillColor=#f3f3f3;strokeColor=#4d4d4d;" value="{html.escape(box_text, quote=True)}" vertex="1">
          <mxGeometry height="40" width="120" x="1000" y="612" as="geometry" />
        </mxCell>
        <mxCell id="kopia-pil" edge="1" parent="1" source="20" target="kopia-ruta" style="edgeStyle=orthogonalEdgeStyle;endArrow=classic;html=1;" value="{html.escape(label, quote=True)}">
          <mxGeometry relative="1" as="geometry" />
        </mxCell>
'''
end = model.index('</root>')
model = model[:end] + addition + model[end:]
open(path, 'w', encoding='utf-8').write(raw.replace(match.group(0), 'content="' + html.escape(model, quote=True) + '"'))
print(f'{path}: pil "{label}" från Lösningsstyrning till en ruta "{box_text}"')
