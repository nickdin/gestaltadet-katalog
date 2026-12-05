#!/usr/bin/env python3
"""Prov för ärende #289: klassen sätts på informationsobjektet, representationen får en egen rad, och inget bryts ut för att klassas.

Körs från lagrets rot, eller med lagrets rot som argument:

    python3 docs/acceptance-shots/issue-289-klass.py [rot]

Provet läser fem saker och slutar med slutkod 1 och raden FALLER om någon är fel:

1. Att ingen mening i concepts/ säger att det som klassas eller regleras för sig är
   ett eget informationsobjekt, att personnumret är ett informationsobjekt, att en
   uppgift med sekretess är ett eget informationsobjekt, att sekretessparagrafen står
   i ett elements beskrivning, eller att något klassas för sig.
2. Att Informationsobjekt (C-060) bär ärendets två meningar om nivån ord för ord.
3. Att Informationsobjekt (C-060), Informationstillgång (C-166), Representation (C-085),
   Uppgift (C-161) och Behandling (C-168) bär samma tre meningar om var klassen sitter
   och när en representation får en egen rad.
4. Att Värdemängd (C-197) och Referensdata (C-203) bär samma två meningar om rutan,
   och att begreppsrelationen från Referensdata till Värdemängd heter "ger värdena i".
5. Att beslut 102 finns, att dess första rad säger vem som beslutade och när, att
   resten inte nämner honom, att det bär principen, och att beslut 18, 29, 30, 31, 40
   och 58 har var sin not som länkar dit. Noten söks på sina ord bland noterna överst,
   inte på sin plats.
"""
import pathlib
import re
import sys

ROOT = pathlib.Path(sys.argv[1] if len(sys.argv) > 1 else ".")
CONCEPTS = ROOT / "concepts"
ADR = ROOT / "docs" / "adr"

LEVEL = (
    "Nivån väljs efter vad verksamheten behöver hålla reda på och hur den hanterar informationen. "
    "Att något klassas eller regleras för sig är aldrig ensamt ett skäl att bryta ut det."
)
CLASS_SENTENCES = (
    "Klassen sätts på informationsobjektet och gäller alla förekomster, var de än ligger.",
    "En representation har klassen hos de informationsobjekt den visar, den högsta av dem.",
    "Den får en egen rad i klassningsförteckningen när den visar mindre eller mer än objekten gör.",
)
CLASS_CONCEPTS = ("C-060", "C-166", "C-085", "C-161", "C-168")
BOX_SENTENCES = (
    "Värdemängden ritas aldrig som ruta.",
    "Referensdata är informationsobjektet vars förekomster är värdena, som Stödform hos Myndigheten för föreningsstöd.",
)
BOX_CONCEPTS = ("C-197", "C-203")
NEW_LABEL = "ger värdena i"
OLD_LABEL = "är en fastställd"
PRINCIPLE = "Informationssäkerhet och dataskydd riktar sig alltid mot förekomster"
FIRST_LINE = "Beslutat av Nicklas 5 december 2026, i grillningen av #67"
NOTED = ("0018", "0029", "0030", "0031", "0040", "0058")

# Meningar som ruta 1 förbjuder, med vad var och en säger.
FORBIDDEN = (
    ("det som klassas eller regleras för sig är ett eget objekt",
     re.compile(r"för sig (är|blir) (alltid )?ett eget (informations)?objekt", re.I)),
    ("golvet för vad som blir ett eget objekt",
     re.compile(r"\bgolv(et)?\b", re.I)),
    ("personnumret är ett informationsobjekt",
     re.compile(r"personnum\w*,? (är|blir) ett (eget )?informationsobjekt", re.I)),
    ("en uppgift med sekretess är ett eget informationsobjekt",
     re.compile(r"sekretess\w* (är|blir) (därför )?ett eget informationsobjekt", re.I)),
    ("sekretessparagrafen står i elementets beskrivning",
     re.compile(r"paragrafen i (sin|dess|elementets) beskrivning", re.I)),
    ("reglering för sig ger ett eget objekt",
     re.compile(r"(reglering för sig|reglerad för sig)", re.I)),
    ("något klassas för sig",
     re.compile(r"klassas för sig", re.I)),
)
# Varje mening som innehåller "inte" eller "aldrig" undantas, också en som säger det förbjudna.
DENIES = re.compile(r"\b(inte|aldrig)\b", re.I)

faults: list[str] = []


def concept(prefix: str) -> pathlib.Path:
    return next(CONCEPTS.glob(f"{prefix} *.md"))


def plain(text: str) -> str:
    """Texten utan länkarna inom parentes, så att samma mening känns igen med och utan länk."""
    return re.sub(r" \(\[\[[^\]]*\]\]\)", "", text)


def sentences(text: str) -> list[str]:
    body = text.split("\n---\n", 1)[1] if text.startswith("---\n") else text
    return [s.strip() for s in re.split(r"(?<=[.?!])\s+|\n+", body) if s.strip()]


# 1. Förbjudna meningar i concepts/.
files = sorted(CONCEPTS.glob("*.md"))
forbidden = 0
for path in files:
    for sentence in sentences(path.read_text(encoding="utf-8")):
        for says, pattern in FORBIDDEN:
            if not pattern.search(sentence):
                continue
            if pattern.pattern.startswith("\\bgolv") and not re.search(r"objekt|sekretess", sentence, re.I):
                continue
            if DENIES.search(sentence):
                continue
            forbidden += 1
            faults.append(f"{path.name}: {says}: {sentence[:150]}")
            break
print(f"1. Förbjudna meningar i concepts/: {forbidden} i {len(files)} filer")

# 2. Meningarna om nivån i Informationsobjekt (C-060).
level = 1 if LEVEL in plain(concept("C-060").read_text(encoding="utf-8")) else 0
if not level:
    faults.append("C-060: meningarna om nivån står inte med ärendets ord")
print(f"2. Nivån: ärendets två meningar står ord för ord i {level} av 1 begrepp")

# 3. Samma ord om klassen och raden.
counts = []
for sentence in CLASS_SENTENCES:
    found = 0
    for prefix in CLASS_CONCEPTS:
        if sentence in plain(concept(prefix).read_text(encoding="utf-8")):
            found += 1
        else:
            faults.append(f"{prefix}: saknar meningen: {sentence}")
    counts.append(found)
print(
    f"3. Samma ord: klassen på informationsobjektet i {counts[0]} av {len(CLASS_CONCEPTS)} begrepp, "
    f"representationens klass i {counts[1]} av {len(CLASS_CONCEPTS)}, "
    f"den egna raden i {counts[2]} av {len(CLASS_CONCEPTS)}"
)

# 4. Rutan och etiketten.
box = []
for sentence in BOX_SENTENCES:
    found = 0
    for prefix in BOX_CONCEPTS:
        if sentence in plain(concept(prefix).read_text(encoding="utf-8")):
            found += 1
        else:
            faults.append(f"{prefix}: saknar meningen: {sentence}")
    box.append(found)
front = concept("C-203").read_text(encoding="utf-8").split("\n---\n", 1)[0]
relation = re.search(r"- concept: '\[\[C-197 Värdemängd\]\]'\n\s+label: (.*)", front)
label = relation.group(1).strip() if relation else "saknas"
if label != NEW_LABEL:
    faults.append(f"C-203: begreppsrelationen till Värdemängd (C-197) heter \"{label}\", inte \"{NEW_LABEL}\"")
if OLD_LABEL in front:
    faults.append(f"C-203: etiketten \"{OLD_LABEL}\" står kvar")
print(
    f"4. Rutan: värdemängden ritas aldrig som ruta i {box[0]} av {len(BOX_CONCEPTS)} begrepp, "
    f"referensdata är informationsobjektet i {box[1]} av {len(BOX_CONCEPTS)}, etiketten är \"{label}\""
)

# 5. Beslut 102 och noterna.
decisions = sorted(ADR.glob("0102-*.md"))
first_line_ok = 0
named_later = 0
principle = 0
if len(decisions) != 1:
    faults.append(f"docs/adr: {len(decisions)} filer börjar med 0102-, en väntas")
else:
    lines = decisions[0].read_text(encoding="utf-8").split("\n")
    body = [line for line in lines[1:] if line.strip()]
    if body and body[0].startswith(FIRST_LINE):
        first_line_ok = 1
    else:
        faults.append("beslut 102: första raden säger inte vem som beslutade, när och i vilken grillning")
    named_later = sum(line.count("Nicklas") for line in body[1:])
    if named_later:
        faults.append(f"beslut 102: resten av beslutet nämner Nicklas {named_later} gånger")
    principle = 1 if any(PRINCIPLE in line for line in body) else 0
    if not principle:
        faults.append("beslut 102: principen om förekomsterna står inte i beslutet")
notes = 0
for number in NOTED:
    lines = next(ADR.glob(f"{number}-*.md")).read_text(encoding="utf-8").split("\n")
    top = []
    for line in lines[1:]:
        if line.startswith("## ") or line.startswith("Beslutat av"):
            break
        top.append(line)
    if any(line.startswith("*[[0102-") and line.rstrip().endswith("*") for line in top):
        notes += 1
    else:
        faults.append(f"beslut {int(number)}: ingen not överst som länkar till beslut 102")
linked = sum(path.read_text(encoding="utf-8").count("[[0102-") for path in files)
if linked:
    faults.append(f"concepts/: {linked} länkar till beslut 102, ingen text på sajten hänvisar till ett beslut")
print(
    f"5. Beslut 102: {len(decisions)} fil, första raden {'stämmer' if first_line_ok else 'FALLER'}, "
    f"Nicklas nämnd {named_later} gånger i resten, principen i {principle} av 1, "
    f"{notes} av {len(NOTED)} noter, {linked} länkar dit ur concepts/"
)

if faults:
    print("FALLER:")
    for fault in faults:
        print(f"- {fault}")
    sys.exit(1)
print("GÅR IGENOM")
