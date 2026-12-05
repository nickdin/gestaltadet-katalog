#!/usr/bin/env python3
"""Prov för ärende #233: beslut 31 och beslut 55 har var sin not om beslut 75.

Körs från lagrets rot, eller med lagrets rot som argument:

    python3 docs/acceptance-shots/issue-233-noter.py [rot]

Provet letar i vart och ett av de två besluten efter en not som länkar till
beslut 75. En not är ett kursivt stycke, alltså ett stycke som börjar och
slutar med en asterisk. Provet hittar noten på innehållet, inte på platsen
bland de andra noterna. Det läser fyra saker i noten och slutar med slutkod 1
och raden FALLER om någon är fel i något av besluten:

1. Att noten länkar till filen för beslut 75, och att den filen finns.
2. Att noten står i början, före raden om vem som beslutade.
3. Att noten säger vad beslut 75 preciserar: lagen kräver bara ändamålet i
   registret över behandling, kravet står i artikel 30, och den rättsliga
   grunden står där för att organisationen väljer det.
4. Att noten namnger stället i beslutet som preciseras. I beslut 31 är det
   punkten "Förteckningarna bor utanför lagret". I beslut 55 är det
   huvudfrågan för dataskydd och punkten "Kartan bär bara nivån i varje klass".
"""
import pathlib
import re
import sys

ROOT = pathlib.Path(sys.argv[1] if len(sys.argv) > 1 else ".")
ADR = ROOT / "docs" / "adr"
TARGET = "0075-andamalet-star-i-registret-over-behandling"

# Vad noten ska säga, lika i båda besluten.
SAYS = {
    "lagen kräver bara ändamålet": r"[Ll]agen kräver bara ändamålet i registret över behandling",
    "kravet står i artikel 30": r"[Kk]ravet står i artikel 30",
    "organisationen väljer den rättsliga grunden": (
        r"[Dd]en rättsliga grunden står i registret för att organisationen väljer det"
    ),
}
# Stället i beslutet som noten ska namnge.
PLACES = {
    "0031": {"punkten Förteckningarna bor utanför lagret": "Förteckningarna bor utanför lagret"},
    "0055": {
        "huvudfrågan för dataskydd": "huvudfrågan för dataskydd",
        "punkten Kartan bär bara nivån i varje klass": "Kartan bär bara nivån i varje klass",
    },
}


def yes(value):
    return "ja" if value else "NEJ"


def examine(number):
    """Läser ett beslut och ger raderna att skriva ut och antalet fel."""
    paths = sorted(ADR.glob(f"{number}-*.md"))
    if len(paths) != 1:
        return [f"beslut {int(number)}: {len(paths)} filer, väntat 1"], 1
    paragraphs = paths[0].read_text(encoding="utf-8").split("\n\n")
    decided = next(
        (i for i, p in enumerate(paragraphs) if p.startswith("Beslutat av")), None
    )
    notes = [
        (i, p)
        for i, p in enumerate(paragraphs)
        if p.startswith("*") and p.rstrip().endswith("*") and f"[[{TARGET}" in p
    ]
    name = f"beslut {int(number)}"
    if len(notes) != 1:
        return [f"{name}: noter som länkar till beslut 75: {len(notes)}, väntat 1"], 1
    index, note = notes[0]
    link = re.search(r"\[\[(0075-[^|\]]+)", note).group(1)
    checks = {
        "länkens fil finns": (ADR / f"{link}.md").is_file(),
        "står före raden om vem som beslutade": decided is not None and index < decided,
    }
    checks.update({label: re.search(pattern, note) is not None for label, pattern in SAYS.items()})
    checks.update({label: text in note for label, text in PLACES[number].items()})
    lines = [f"{name}: noter som länkar till beslut 75: 1"]
    lines += [f"{name}: {label}: {yes(ok)}" for label, ok in checks.items()]
    return lines, sum(1 for ok in checks.values() if not ok)


failures = 0
for number in ("0031", "0055"):
    lines, wrong = examine(number)
    print("\n".join(lines))
    failures += wrong

if failures:
    print(f"FALLER: {failures} fel")
    sys.exit(1)
print("HÅLLER: beslut 31 och beslut 55 har var sin not om beslut 75")
