#!/usr/bin/env python3
"""Prov för ärende #303: Informationsområde (C-198) har sina begreppsrelationer.

Körs från lagrets rot, eller med lagrets rot som argument:

    python3 docs/acceptance-shots/issue-303-relationer.py [rot]

Provet läser fyra saker och slutar med slutkod 1 och raden FALLER om någon är fel:

1. Att fyra begreppsrelationer står under associative: i begreppens filer:
   Informationsområde (C-198) består av Informationsobjekt (C-060),
   Informationsområde (C-198) kan bestå av Informationsområde (C-198),
   Informationsägare (C-167) ansvarar för Informationsområde (C-198) och
   Lösning (C-055) aggregerar Informationsområde (C-198).
2. Att anmärkningen i ansvarar för (C-208) nämner området i meningen som säger
   vad relationen går till.
3. Att Informationsområde (C-198) och beslut 101 inte kallar det området gör för
   "en egen uppgift", eftersom Uppgift (C-161) är katalogens ord för något annat,
   och att meningen om hemmet i Informationsområde (C-198) säger vems
   förekomsterna är.
4. Att skälet för Informationsområde (C-198) i mappningstabellerna för ArchiMate,
   ARIS och UML slutar med ärendets nummer.
"""
import pathlib
import re
import sys

ROOT = pathlib.Path(sys.argv[1] if len(sys.argv) > 1 else ".")
CONCEPTS = ROOT / "concepts"
ADR = ROOT / "docs" / "adr"
MAPPING = ROOT / "mapping"

# Från, etikett, till.
RELATIONS = (
    ("C-198", "består av", "C-060"),
    ("C-198", "kan bestå av", "C-198"),
    ("C-167", "ansvarar för", "C-198"),
    ("C-055", "aggregerar", "C-198"),
)
NAMES = {
    "C-055": "Lösning",
    "C-060": "Informationsobjekt",
    "C-167": "Informationsägare",
    "C-198": "Informationsområde",
}
GOES_TO = "Relationen går från rollen till det den äger"
OWN_TASK = "en egen uppgift"
HOME = "Området hör hemma i förmågan"
WHOSE = "där förekomsterna av dess informationsobjekt skapas"
TICKET = "(gestaltadet-katalog #290)"
TABLES = ("archimate.yaml", "aris.yaml", "uml.yaml")


def concept(prefix: str) -> pathlib.Path:
    return next(CONCEPTS.glob(f"{prefix} *.md"))


def named(concept_id: str) -> str:
    return f"{NAMES[concept_id]} ({concept_id})"


def associative(concept_id: str) -> set[tuple[str, str]]:
    """Paren (etikett, till) under associative: i begreppets front matter."""
    front = concept(concept_id).read_text(encoding="utf-8").split("\n---\n", 1)[0]
    block = re.search(r"^associative:\n((?:  .*\n?)*)", front, re.M)
    if not block:
        return set()
    pairs = re.findall(
        r"^  - concept: ['\"]\[\[(C-\d+) [^\]]*\]\]['\"]\n    label: (.+)$",
        block.group(1),
        re.M,
    )
    return {(label.strip(), target) for target, label in pairs}


def sentence_from(text: str, opening: str) -> str:
    """Meningen som börjar med opening, fram till första punkt följd av blanksteg eller radslut."""
    start = text.find(opening)
    if start == -1:
        return ""
    end = re.search(r"\.(?= |\n|$)", text[start:])
    return text[start: start + end.end()] if end else text[start:]


faults: list[str] = []

# 1. Begreppsrelationerna.
found = 0
for source, label, target in RELATIONS:
    if (label, target) in associative(source):
        found += 1
    else:
        faults.append(
            f"{source}: relationen {named(source)} {label} {named(target)} står inte under associative:"
        )
print(f"1. Begreppsrelationerna: {found} av {len(RELATIONS)}")

# 2. Anmärkningen i ansvarar för (C-208).
remark = concept("C-208").read_text(encoding="utf-8")
goes_to = sentence_from(remark, GOES_TO)
names_area = "[[C-198 Informationsområde]]" in goes_to
if not goes_to:
    faults.append(f'C-208: meningen "{GOES_TO} ..." finns inte i anmärkningen')
elif not names_area:
    faults.append("C-208: meningen om vad relationen går till nämner inte Informationsområde (C-198)")
print(f"2. Anmärkningen i ansvarar för (C-208): området {'nämns' if names_area else 'nämns INTE'}")

# 3. Orden i Informationsområde (C-198) och beslut 101.
area = concept("C-198").read_text(encoding="utf-8")
decisions = sorted(ADR.glob("0101-*.md"))
own_task = 0
if OWN_TASK in area:
    own_task += 1
    faults.append(f'C-198: anmärkningen säger "{OWN_TASK}"')
for decision in decisions:
    if OWN_TASK in decision.read_text(encoding="utf-8"):
        own_task += 1
        faults.append(f'docs/adr/{decision.name[:4]}: beslutet säger "{OWN_TASK}"')
if not decisions:
    faults.append("docs/adr/: beslut 101 finns inte")
home = sentence_from(area, HOME)
whose = WHOSE in home
if not home:
    faults.append(f'C-198: meningen "{HOME} ..." finns inte i anmärkningen')
elif not whose:
    faults.append(f"C-198: meningen om hemmet säger inte vems förekomsterna är: {home}")
print(
    f'3. Orden: "{OWN_TASK}" på {own_task} ställen, '
    f"meningen om hemmet {'säger' if whose else 'säger INTE'} vems förekomsterna är"
)

# 4. Mappningstabellerna.
numbered = 0
for name in TABLES:
    text = (MAPPING / name).read_text(encoding="utf-8")
    entry = re.search(r"^  - id: C-198\n    reason: >-\n((?:      .*\n?)+)", text, re.M)
    reason = " ".join(entry.group(1).split()) if entry else ""
    if reason.endswith(TICKET):
        numbered += 1
    else:
        faults.append(f"mapping/{name}: skälet för Informationsområde (C-198) slutar inte med {TICKET}")
print(f"4. Mappningstabellerna: skälet bär ärendets nummer i {numbered} av {len(TABLES)} tabeller")

if faults:
    print("FALLER:")
    for fault in faults:
        print(f"- {fault}")
    sys.exit(1)
print("GÅR IGENOM")
