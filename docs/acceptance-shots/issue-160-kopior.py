"""Felritade kopior för provet i ärende #160.

Körs från katalogens rot: python3 docs/acceptance-shots/issue-160-kopior.py MAPP
Skriptet lägger fem kopior av katalogen under MAPP, var och en med ett fel i en ritning, och kör
provet issue-160-domaner.py på var och en. Det skriver provets slutkod och FEL-rader per kopia.

k1  Romben på pilen mellan Verksamhet (C-007) och Portfölj (C-011) sitter vid Portfölj: omvänd mening.
k2  Antalet vid Portfölj på pilen från Verksamhetsdomän (C-008) är 0..* som förut.
k3  Rutan Produkt (C-014) står kvar utan pil.
k4  Raden i rutan Utvecklingsstyrning säger "sedd från produktionen".
k5  Den inbäddade ritningen är rätt, men bilden är basens bild.

I k1 till k4 exporterar draw.io bilden på nytt, så att bara det utpekade felet skiljer.
"""
import re
import shutil
import subprocess
import sys
import xml.etree.ElementTree as ET
from pathlib import Path
from xml.sax.saxutils import quoteattr

BASE = '979f7a8'
MODEL = 'layout/Styrning/Styrobjekt begreppsmodell.drawio.svg'
FLOW = 'layout/Styrning/Styrning flöde.drawio.svg'
HEADER = 'background: #f5f5f5; background-color: #f5f5f5; color-scheme: light;'


def embedded(svg_text):
    return ET.fromstring(svg_text).attrib['content']


def once(text, old, new):
    assert text.count(old) == 1, (old, text.count(old))
    return text.replace(old, new)


def export(drawing, target):
    source = target.with_suffix('.drawio')
    source.write_text(drawing, encoding='utf-8')
    subprocess.run(['xvfb-run', '-a', 'drawio', '--no-sandbox', '--disable-gpu', '--password-store=basic', '--export', '--format', 'svg',
                    '--embed-diagram', '--svg-theme', 'light', '--output', str(target), str(source)],
                   capture_output=True, timeout=300, check=True)
    source.unlink()
    text = target.read_text(encoding='utf-8')
    target.write_text(re.sub(r'(<svg xmlns="http://www.w3.org/2000/svg" style=")[^"]*(")', rf'\g<1>{HEADER}\2', text, count=1),
                      encoding='utf-8')


def cell(drawing, cell_id):
    return re.search(r'[ \t]*<mxCell (?:[^>]*\s)?id="%s"(?:\s[^>]*)?(?:/>|>.*?</mxCell>)\n' % re.escape(cell_id), drawing, re.S).group(0)


def k1(model, flow, base_model):
    arrow = cell(model, 'e-verk-port')
    wrong = once(arrow, 'startArrow=diamondThin;startFill=1;startSize=12;endArrow=none;',
                 'startArrow=none;endArrow=diamondThin;endFill=1;endSize=12;')
    return once(model, arrow, wrong), flow


def k2(model, flow, base_model):
    number = cell(model, '27')
    return once(model, number, once(number, 'value="1"', 'value="0..*"')), flow


def k3(model, flow, base_model):
    box = ''.join(cell(base_model, i) for i in ('15', '16', '44', '60', '15-id', '15-def'))
    anchor = cell(model, '17')
    return once(model, anchor, box + anchor), flow


def k4(model, flow, base_model):
    return model, once(flow, 'sedd från utformningen', 'sedd från produktionen')


def main():
    out = Path(sys.argv[1])
    model_text, flow_text = Path(MODEL).read_text(encoding='utf-8'), Path(FLOW).read_text(encoding='utf-8')
    base_text = subprocess.run(['git', 'show', f'{BASE}:{MODEL}'], capture_output=True, text=True, check=True).stdout
    for name, make in (('k1', k1), ('k2', k2), ('k3', k3), ('k4', k4), ('k5', None)):
        root = out / name
        (root / 'layout/Styrning').mkdir(parents=True)
        shutil.copytree('concepts', root / 'concepts')
        shutil.copy('retired-ids.yaml', root / 'retired-ids.yaml')
        if make:
            model, flow = make(embedded(model_text), embedded(flow_text), embedded(base_text))
            export(model, root / MODEL)
            export(flow, root / FLOW)
        else:
            # basens bild med den nya inbäddade ritningen i content
            wrong = re.sub(r' content="[^"]*"', lambda m: ' content=' + quoteattr(embedded(model_text)), base_text, count=1)
            (root / MODEL).write_text(wrong, encoding='utf-8')
            (root / FLOW).write_text(flow_text, encoding='utf-8')
        run = subprocess.run([sys.executable, 'docs/acceptance-shots/issue-160-domaner.py', str(root)], capture_output=True, text=True)
        print(f'{name}: slutkod {run.returncode}')
        for line in run.stdout.splitlines():
            if 'FEL' in line or line.startswith(('FALLER', 'HÅLLER')):
                print('  ' + line.strip())


main()
