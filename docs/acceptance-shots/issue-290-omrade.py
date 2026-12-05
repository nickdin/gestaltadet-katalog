#!/usr/bin/env python3
"""Prov för ärende #290: Informationsområde (C-198) är en egen elementtyp, en gruppering utan förekomster.

Körs från lagrets rot, eller med lagrets rot som argument:

    python3 docs/acceptance-shots/issue-290-omrade.py [rot]

Provet läser fem saker och slutar med slutkod 1 och raden FALLER om någon är fel:

1. Att Informationsområde (C-198) har den nya definitionen, är en elementtyp som
   Informationsperspektiv (C-066) täcker, och inte har Informationsobjekt (C-060)
   som överordnat begrepp.
2. Att ingen mening i concepts/ säger att ett område är eller registreras som ett
   informationsobjekt, att en relation visar att något är ett område, att förmågan
   saknar relation till informationen, eller att objekten i ett område ägs tillsammans.
3. Att regeln om exakt ett område står med samma ord i Informationsområde (C-198)
   och Informationsobjekt (C-060), och meningen om förmågan och informationen med
   samma ord i Informationsområde (C-198) och Verksamhetsförmåga (C-069).
4. Att beslut 101 finns, att dess första rad säger vem som beslutade och när, att
   resten inte nämner honom, och att beslut 18, 19, 30 och 71 har en not överst
   som länkar dit.
5. Att mappningstabellerna för ArchiMate, ARIS och UML räknar upp typen som omappad.
"""
import pathlib
import re
import sys

ROOT = pathlib.Path(sys.argv[1] if len(sys.argv) > 1 else ".")
CONCEPTS = ROOT / "concepts"
ADR = ROOT / "docs" / "adr"
MAPPING = ROOT / "mapping"

DEFINITION = (
    "gruppering av informationsobjekt som hör ihop och vars förekomster "
    "skapas i samma verksamhetsförmåga"
)
RULE = (
    "Varje informationsobjekt ligger direkt i exakt ett område. "
    "Ett område får ligga i ett annat område, högst ett."
)
NO_RELATION = "I lagret ritas ingen relation mellan förmågan och informationen."
FIRST_LINE = "Beslutat av Nicklas 5 december 2026, i grillningen av #67"
NOTED = ("0018", "0019", "0030", "0071")
TABLES = ("archimate.yaml", "aris.yaml", "uml.yaml")

# Resten av samma mening: allt fram till nästa punkt eller radbrytning.
REST = r"[^.\n]*"

# Meningar som ruta 2 förbjuder, med vad var och en säger.
FORBIDDEN = [
    ("området registreras som informationsobjekt",
     rf"områd\w*{REST}\bregistreras som (?:ett )?informationsobjekt"),
    ("området är ett informationsobjekt",
     rf"områd\w*{REST}\b(?:är|vara|blir) ett (?:enda |eget |vanligt )?informationsobjekt"),
    ("området är ett informationsobjekt",
     r"som då är ett informationsområde"),
    ("området är ett informationsobjekt",
     r"informationsobjekt som samlar de informationsobjekt"),
    ("området är ett informationsobjekt",
     r"nya objekt läggs under det"),
    ("området är ingen elementtyp",
     r"Ett begrepp, ingen elementtyp: ett informationsområde"),
    ("en relation visar området",
     r"[Rr]elationen visar att (?:den|det|något) är ett område"),
    ("förmågan saknar relation till informationen",
     r"ingen relation till informationen"),
    ("objekten ägs tillsammans",
     r"ägs tillsammans"),
]


def concept(prefix: str) -> pathlib.Path:
    return next(CONCEPTS.glob(f"{prefix} *.md"))


def front_matter(text: str) -> str:
    return text.split("\n---\n", 1)[0]


def sentence_at(text: str, start: int) -> str:
    """Raden träffen står på, kortad till meningen runt träffen."""
    line_start = text.rfind("\n", 0, start) + 1
    line_end = text.find("\n", start)
    line = text[line_start: line_end if line_end != -1 else len(text)]
    offset = start - line_start
    begin = line.rfind(". ", 0, offset)
    begin = 0 if begin == -1 else begin + 2
    return line[begin:begin + 160]


faults: list[str] = []

# 1. Definitionen, elementtypen och det överordnade begreppet.
area = concept("C-198").read_text(encoding="utf-8")
head = front_matter(area)
before = len(faults)
if f"definition: {DEFINITION}\n" not in head + "\n" and f'definition: "{DEFINITION}"' not in head:
    faults.append("C-198: definition: i front matter är inte den nya definitionen")
if f"**Definition:** {DEFINITION}\n" not in area:
    faults.append("C-198: raden **Definition:** är inte den nya definitionen")
if not re.search(r"^kind: element-type$", head, re.M):
    faults.append("C-198: begreppet är ingen elementtyp (kind: element-type saknas)")
if re.search(r"^generic:.*C-060", head, re.M):
    faults.append("C-198: Informationsobjekt (C-060) är överordnat begrepp")
perspective = front_matter(concept("C-066").read_text(encoding="utf-8"))
covers = perspective.split("covers:", 1)[1] if "covers:" in perspective else ""
if "[[C-198 " not in covers:
    faults.append("C-066: Informationsperspektiv täcker inte Informationsområde (C-198)")
print(f"1. Definitionen och elementtypen: {'stämmer' if len(faults) == before else 'FALLER'}")

# 2. Förbjudna meningar i concepts/.
files = sorted(CONCEPTS.glob("*.md"))
forbidden = 0
for path in files:
    text = path.read_text(encoding="utf-8")
    seen: set[tuple[str, str]] = set()
    for what, pattern in FORBIDDEN:
        for match in re.finditer(pattern, text):
            sentence = sentence_at(text, match.start())
            if (what, sentence) in seen:
                continue
            seen.add((what, sentence))
            forbidden += 1
            faults.append(f"{path.name}: {what}: {sentence}")
print(f"2. Förbjudna meningar i concepts/: {forbidden} i {len(files)} filer")

# 3. Samma ord i begreppen.
rule_in = [p for p in ("C-198", "C-060") if RULE in concept(p).read_text(encoding="utf-8")]
relation_in = [p for p in ("C-198", "C-069") if NO_RELATION in concept(p).read_text(encoding="utf-8")]
for prefix in ("C-198", "C-060"):
    if prefix not in rule_in:
        faults.append(f"{prefix}: regeln om exakt ett område står inte med ärendets ord")
for prefix in ("C-198", "C-069"):
    if prefix not in relation_in:
        faults.append(f"{prefix}: meningen om förmågan och informationen står inte med ärendets ord")
print(
    f"3. Samma ord: regeln om exakt ett område i {len(rule_in)} av 2 begrepp, "
    f"meningen om förmågan och informationen i {len(relation_in)} av 2 begrepp"
)

# 4. Beslut 101 och noterna.
decisions = sorted(ADR.glob("0101-*.md"))
first_line_ok = 0
named_later = 0
if len(decisions) != 1:
    faults.append(f"docs/adr: {len(decisions)} filer börjar med 0101-, en väntas")
else:
    lines = decisions[0].read_text(encoding="utf-8").split("\n")
    body = [line for line in lines[1:] if line.strip()]
    if body and body[0].startswith(FIRST_LINE):
        first_line_ok = 1
    else:
        faults.append("beslut 101: första raden säger inte vem som beslutade, när och i vilken grillning")
    named_later = sum(line.count("Nicklas") for line in body[1:])
    if named_later:
        faults.append(f"beslut 101: resten av beslutet nämner Nicklas {named_later} gånger")
notes = 0
for number in NOTED:
    lines = next(ADR.glob(f"{number}-*.md")).read_text(encoding="utf-8").split("\n")
    top = [line for line in lines[1:] if line.strip()][:1]
    if top and top[0].startswith("*[[0101-") and "C-198" in top[0]:
        notes += 1
    else:
        faults.append(f"beslut {int(number)}: ingen not överst som länkar till beslut 101")
print(
    f"4. Beslut 101: {len(decisions)} fil, första raden {'stämmer' if first_line_ok else 'FALLER'}, "
    f"Nicklas nämnd {named_later} gånger i resten, {notes} av {len(NOTED)} noter"
)

# 5. Mappningstabellerna.
unmapped = 0
for name in TABLES:
    text = (MAPPING / name).read_text(encoding="utf-8")
    tail = text.split("\nunmapped-concepts:", 1)[1] if "\nunmapped-concepts:" in text else ""
    if re.search(r"^  - id: C-198$", tail, re.M):
        unmapped += 1
    else:
        faults.append(f"mapping/{name}: Informationsområde (C-198) står inte under unmapped-concepts")
print(f"5. Mappningstabellerna: omappad i {unmapped} av {len(TABLES)} tabeller")

if faults:
    print("FALLER:")
    for fault in faults:
        print(f"- {fault}")
    sys.exit(1)
print("GÅR IGENOM")
