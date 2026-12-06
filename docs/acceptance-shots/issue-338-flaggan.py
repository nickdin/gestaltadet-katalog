#!/usr/bin/env python3
"""Ticket #338: varje prov som startar draw.io skickar med --password-store=basic.

Kör från lagrets rot: python3 docs/acceptance-shots/issue-338-flaggan.py

Provet läser varje .py-fil i docs/acceptance-shots/ och letar upp argumentlistorna som startar programmet drawio.
En sådan lista har 'drawio' som sin första textpost, eller direkt efter de omslag som proven använder
('xvfb-run', '-a', 'timeout', '180'). En lista som bara nämner ordet, som ['import', 'drawio', ...] för
interlingua import drawio, startar inte programmet och räknas inte.

Provet skriver ut hur många skript och hur många argumentlistor det hittade, och faller på en lista där flaggan saknas
(med skriptets namn och radnummer) och på att inget skript hittades alls. Det kräver inte något visst antal skript:
en annan gren kan lägga till eller ta bort ett prov som startar draw.io.
"""
import ast
import sys
from pathlib import Path

FLAGGA = '--password-store=basic'
OMSLAG = {'xvfb-run', '-a', 'timeout', '180'}
MAPP = Path('docs/acceptance-shots')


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
    if not skript:
        print('FALLER: inget skript startar draw.io, så provet har inget att läsa')
        return 1
    if saknas:
        for plats in saknas:
            print(f'FALLER: {FLAGGA} saknas i {plats}')
        return 1
    print(f'HÅLLER: flaggan {FLAGGA} finns i alla {listor} argumentlistor')
    return 0


if __name__ == '__main__':
    sys.exit(main())
