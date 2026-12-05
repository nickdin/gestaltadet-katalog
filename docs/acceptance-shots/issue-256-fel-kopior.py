"""issue-256-fel-kopior.py: hjälpskript för ärende #256. Skriver kopior av kartan, var och en med ett fel.

Körs från lagrets rot: python3 docs/acceptance-shots/issue-256-fel-kopior.py MÅL

MÅL är en mapp utanför lagret. Skriptet skriver en fil per fel i MÅL och ändrar ingenting i lagret. Felen är de ett
slarvigt läst ärende ger:

- typ-med-nummer: rutan Ansökan har typen "Informationsobjekt (C-060)", med begreppsnumret kvar.
- pil-omvänd: pilen från Ta fram statistik till Utbetalningar per kommun skriver, men har åtkomstläget read.
- text-omärkt: texten i rutan Beslut är inte märkt som utsmyckning.
- ordbit-märkt: ordet "läser" på pilen till Ansökan är märkt som utsmyckning.
- bilden-ändrad: en färg i bilden är ändrad, som om någon sparat ritningen om i draw.io.
- okänd-relationstyp: pilen från Ta fram statistik till Utbetalningar per kommun har typen "förmår", som inte finns som relationstyp.
- okänt-ord: ordet "aggregerar" på pilen från Utbetalningar per kommun till Utbetalning är "förmår", som inte matchar någon
  relationstyp. Inläsningen släpper in pilen utan typ, och först `interlingua match` ställer frågan om en okänd relation.
- okänd-elementtyp: rutan Ansökan har typen "Påhittad", som inte finns som elementtyp.

Provet docs/acceptance-shots/issue-256-marken.py läser sedan var och en med --fil och ska falla på alla.
"""
import sys
from pathlib import Path

MAP = Path('layout/Exempel/Ta fram statistik karta.drawio.svg')

# Felet: (gammal text, ny text) i filens text, där den inbäddade ritningen står med &quot; och &lt; som i filen.
Q = '&quot;'
ERRORS = {
    'typ-med-nummer': (f'type={Q}Informationsobjekt{Q} id={Q}b-o-ansokan{Q}',
                       f'type={Q}Informationsobjekt (C-060){Q} id={Q}b-o-ansokan{Q}'),
    'pil-omvänd': (f'type={Q}har åtkomst till{Q} access={Q}write{Q} id={Q}e-access-5{Q}',
                   f'type={Q}har åtkomst till{Q} access={Q}read{Q} id={Q}e-access-5{Q}'),
    'text-omärkt': (f'decoration={Q}true{Q} id={Q}o-beslut-def{Q}', f'id={Q}o-beslut-def{Q}'),
    'ordbit-märkt': (f'&lt;mxCell id={Q}e-access-0-l{Q}', f'&lt;MARKER'),
    'bilden-ändrad': ('stroke="#1a1a1a"', 'stroke="#1a1a1b"'),
    'okänd-relationstyp': (f'type={Q}har åtkomst till{Q} access={Q}write{Q} id={Q}e-access-5{Q}',
                           f'type={Q}förmår{Q} access={Q}write{Q} id={Q}e-access-5{Q}'),
    'okänt-ord': (f'value={Q}aggregerar{Q}', f'value={Q}förmår{Q}'),
    'okänd-elementtyp': (f'type={Q}Informationsobjekt{Q} id={Q}b-o-ansokan{Q}',
                         f'type={Q}Påhittad{Q} id={Q}b-o-ansokan{Q}'),
}


def main():
    if len(sys.argv) != 2:
        sys.exit('Användning: issue-256-fel-kopior.py MÅL')
    target = Path(sys.argv[1])
    target.mkdir(parents=True, exist_ok=True)
    text = MAP.read_text(encoding='utf-8')
    for name, (old, new) in ERRORS.items():
        if name == 'ordbit-märkt':
            # Ordbiten ligger som en bar cell; felet är att den får ett omslag med märket.
            bare = f'&lt;mxCell id={Q}e-access-0-l{Q}'
            if text.count(bare) != 1:
                sys.exit(f'{name}: ordbiten finns {text.count(bare)} gånger, inte en')
            start = text.index(bare)
            end = text.index('&lt;/mxCell&gt;', start) + len('&lt;/mxCell&gt;')
            cell = text[start:end].replace(f' id={Q}e-access-0-l{Q}', '', 1)
            value = 'läser'
            cell = cell.replace(f' value={Q}{value}{Q}', '', 1)
            wrapped = (f'&lt;object label={Q}{value}{Q} decoration={Q}true{Q} id={Q}e-access-0-l{Q}&gt;'
                       f'{cell}&lt;/object&gt;')
            broken = text[:start] + wrapped + text[end:]
        else:
            if text.count(old) < 1:
                sys.exit(f'{name}: "{old}" finns inte i kartan')
            broken = text.replace(old, new, 1)
        (target / f'{name}.drawio.svg').write_text(broken, encoding='utf-8')
        print(f'{target / (name + ".drawio.svg")}')


main()
