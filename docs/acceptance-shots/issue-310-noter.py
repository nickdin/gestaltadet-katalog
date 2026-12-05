#!/usr/bin/env python3
"""Prov för ärende #310: beslut 32 och beslut 34 har var sin not överst om vad beslut 102 ändrar där.

Körs från lagrets rot, eller med lagrets rot som argument:

    python3 docs/acceptance-shots/issue-310-noter.py [rot]

Beslut 32 sa kvar att golvet i Informationsobjekt (C-060) ger gränsen mot Värdemängd (C-197).
Beslut 34 sa kvar att Företrädare aggregerar Personnummer. Beslut 102 ändrade båda sakerna.

Provet läser tre saker i vart och ett av de två besluten och slutar med slutkod 1 och
raden FALLER om någon är fel:

1. Att noten står överst, mellan rubriken och raden om vem som beslutade.
2. Att noten länkar till beslut 102 och lyder som NOTES säger.
3. Att texten under noten står kvar. Provet tar bort noten och jämför resten av filen
   med ett fingeravtryck av beslutet som det lyder på basen 187020c. Den raden är en
   vakt: den går igenom också på basen.
"""
import hashlib
import pathlib
import sys

ROOT = pathlib.Path(sys.argv[1] if len(sys.argv) > 1 else ".")
ADR = ROOT / "docs" / "adr"

LINK = (
    "[[0102-klassen-satts-pa-informationsobjektet-representationen-far-en-egen-rad-och-inget-bryts-ut-"
    "for-att-klassas-eller-regleras-for-sig|Beslut 102]]"
)
# Per beslut: noten ord för ord, och fingeravtrycket (SHA-256) av beslutet utan not.
NOTES = {
    "0032": (
        f"*{LINK} ändrar en punkt här, gränsen mot Värdemängd (`C-197`). "
        "Informationsobjekt (`C-060`) har inget golv längre, och att något klassas eller regleras för sig "
        "är aldrig ensamt ett skäl att bryta ut det. "
        "Värdena får ett informationsobjekt när verksamheten behöver hålla reda på dem och hanterar dem för sig, "
        "som Stödform. "
        "Referensdata (`C-203`) är informationsobjektet vars förekomster är värdena, "
        "och värdemängden ritas aldrig som ruta.*",
        "b4db4b540eb4b9ff257c05db5f54222d4b16422435e8956178076e8352d4736e",
    ),
    "0034": (
        f"*{LINK} ändrar exemplet här. "
        "Personnummer hos Myndigheten för föreningsstöd är en Uppgift (`C-161`) i Företrädare. "
        "Det är inget eget Informationsobjekt (`C-060`), och Företrädare aggregerar (`C-100`) det inte. "
        "Behandlingen \"samla in företrädarens personnummer\" läses ur åtkomsten till Företrädare. "
        "Regeln att åtkomsten inte följer aggregerar (`C-100`) står kvar, och exemplet behöver ett annat par.*",
        "9ef70373ea839cad43b2814373de40c0eff793ac7e8dc1e0647415b5ae493890",
    ),
}

faults: list[str] = []
for number, (note, fingerprint) in NOTES.items():
    name = f"beslut {int(number)}"
    paths = sorted(ADR.glob(f"{number}-*.md"))
    if len(paths) != 1:
        faults.append(f"{name}: {len(paths)} filer börjar med {number}-, en väntas")
        print(f"{name}: {len(paths)} fil")
        continue
    lines = paths[0].read_text(encoding="utf-8").split("\n")
    decided = next((i for i, line in enumerate(lines) if line.startswith("Beslutat av ")), len(lines))
    top = [line for line in lines[1:decided] if line.strip()]
    notes_top = [line for line in top if "[[0102-" in line]
    notes_anywhere = sum(1 for line in lines if line.startswith("*[[0102-"))
    on_top = len(notes_top) == 1 and notes_anywhere == 1
    if not on_top:
        faults.append(
            f"{name}: {len(notes_top)} noter om beslut 102 står mellan rubriken och raden om vem som beslutade, "
            f"och {notes_anywhere} i hela filen; en väntas på båda ställena"
        )
    worded = notes_top == [note]
    if not worded:
        faults.append(f"{name}: noten lyder inte som väntat: {notes_top}")
    rest = [lines[0], ""] + lines[decided:] if top == notes_top else [line for line in lines if line not in notes_top]
    kept = hashlib.sha256("\n".join(rest).encode("utf-8")).hexdigest() == fingerprint
    if not kept:
        faults.append(f"{name}: texten utanför noten lyder inte som på basen 187020c")
    print(
        f"{name}: noten överst {'ja' if on_top else 'NEJ'}, "
        f"lyder som väntat {'ja' if worded else 'NEJ'}, "
        f"texten under noten står kvar {'ja' if kept else 'NEJ'}"
    )

if faults:
    print("FALLER:")
    for fault in faults:
        print(f"- {fault}")
    sys.exit(1)
print("GÅR IGENOM")
