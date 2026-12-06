#!/usr/bin/env python3
"""Ticket #338: de prov som startar draw.io skickar med --password-store=basic.

Kör från lagrets rot: python3 docs/acceptance-shots/issue-338-flaggan.py

Provet läser varje .py-fil i docs/acceptance-shots/ och letar upp argumentlistorna som startar programmet drawio.
En sådan lista har 'drawio' som sin första textpost, eller direkt efter de omslag som proven använder
('xvfb-run', '-a', 'timeout', '180'). En lista som bara nämner ordet, som ['import', 'drawio', ...] för
interlingua import drawio, startar inte programmet och räknas inte.

Provet känner bara igen de listorna. Ett skript som startar draw.io på ett annat sätt hittas därför inte. De åtta
skript som ärende #338 namnger (NAMNGIVNA) måste finnas bland de hittade. Ett annat skript som startar draw.io på ett
annat sätt går provet förbi.

Provet skriver ut hur många skript och hur många argumentlistor det hittade. Det faller

- på en lista där flaggan saknas, med skriptets namn och radnummer,
- på ett av de åtta namngivna skripten som det inte hittar, med skriptets namn.
"""
import ast
import sys
from pathlib import Path

FLAGGA = '--password-store=basic'
OMSLAG = {'xvfb-run', '-a', 'timeout', '180'}
MAPP = Path('docs/acceptance-shots')
NAMNGIVNA = (
    'issue-160-domaner.py', 'issue-160-kopior.py', 'issue-198-kopior.py', 'issue-256-proven-198-kopior.py',
    'issue-293-begreppsmodell.py', 'issue-293-felkopior.py', 'issue-293-karta-med-fynd.py', 'issue-293-karta.py',
)


def textposter(lista):
    """Listans poster som är textkonstanter, med None för varje post som inte är det."""
    return [post.value if isinstance(post, ast.Constant) and isinstance(post.value, str) else None
            for post in lista.elts]


def startar_drawio(poster):
    """Sant när 'drawio' är programmet: första posten, eller efter bara omslagsposter."""
    if 'drawio' not in poster:
        return False
    return all(post in OMSLAG for post in poster[:poster.index('drawio')])


def argumentlistor(fil):
    """Rad och poster för varje lista i filen som startar draw.io. Listor som byggs med + (['xvfb-run', '-a'] + kommando) räknas inte: bara kommandot själv."""
    trad = ast.parse(fil.read_text(encoding='utf-8'), filename=str(fil))
    for nod in ast.walk(trad):
        if isinstance(nod, ast.List):
            poster = textposter(nod)
            if startar_drawio(poster):
                yield nod.lineno, poster


def main():
    if not MAPP.is_dir():
        sys.exit(f'{MAPP} finns inte: kör provet från lagrets rot')
    skript, listor, saknas = set(), 0, []
    for fil in sorted(MAPP.glob('*.py')):
        if fil.name == Path(__file__).name:
            continue
        for rad, poster in argumentlistor(fil):
            skript.add(fil.name)
            listor += 1
            if FLAGGA not in poster:
                saknas.append(f'{fil.name}:{rad}')
    print(f'hittade {len(skript)} skript med {listor} argumentlistor som startar draw.io')
    for namn in sorted(skript):
        print(f'  {namn}')
    ohittade = [namn for namn in NAMNGIVNA if namn not in skript]
    for namn in ohittade:
        print(f'FALLER: {namn} finns inte bland de hittade skripten, så provet kan inte se om flaggan finns där')
    for plats in saknas:
        print(f'FALLER: {FLAGGA} saknas i {plats}')
    if ohittade or saknas:
        return 1
    print(f'HÅLLER: flaggan {FLAGGA} finns i alla {listor} argumentlistor')
    return 0


if __name__ == '__main__':
    sys.exit(main())
