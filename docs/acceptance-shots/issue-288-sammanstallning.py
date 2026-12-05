#!/usr/bin/env python3
"""Prov för ärende #288: Sammanställning (C-162) är en representation, inget informationsobjekt.

Körs från lagrets rot, eller med lagrets rot som argument:

    python3 docs/acceptance-shots/issue-288-sammanstallning.py [rot]

Provet läser fyra saker och slutar med slutkod 1 och raden FALLER om någon är fel:

1. Definitionen av Sammanställning (C-162) och dess överordnade begrepp.
2. Att ingen mening i concepts/ säger att en sammanställning är eller registreras
   som ett informationsobjekt, att en relation visar att något är en sammanställning,
   eller att en sammanställning har en representation.
3. Att texterna om ansvaret i de fem begreppen säger att linjechefen svarar för
   sammanställningen, och att ingen av dem ger sammanställningen en ägare.
4. Att beslut 100 finns med alternativen A, B och C, och att beslut 18, 31 och 35
   har en not som länkar dit.
"""
import pathlib
import re
import sys

ROOT = pathlib.Path(sys.argv[1] if len(sys.argv) > 1 else ".")
CONCEPTS = ROOT / "concepts"
ADR = ROOT / "docs" / "adr"

DEFINITION = (
    "representation som satts samman av uppgifter ur ett eller flera "
    "informationsobjekt för ett bestämt ändamål"
)

# En länk till ett begrepp direkt efter ordet, "sammanställning ([[C-162 Sammanställning]])".
LINK = r"(?:\s\(\[\[[^\]]*\]\]\))?"
# Resten av samma mening: allt fram till nästa punkt eller radbrytning.
REST = r"[^.\n]*"

# Meningar som ruta 2 förbjuder, med vad var och en säger.
FORBIDDEN = [
    ("registreras som informationsobjekt",
     rf"sammanställning\w*{REST}\bregistreras som (?:ett )?informationsobjekt"),
    ("är ett informationsobjekt",
     rf"sammanställning\w*{REST}\b(?:är|blir) ett (?:eget )?informationsobjekt"),
    ("en relation visar sammanställningen",
     rf"sammanställning\w*{LINK} som aggregerar"),
    ("en relation visar sammanställningen",
     rf"sammanställning\w*{REST}aggregerar{REST}den är gjord av"),
    ("en relation visar sammanställningen",
     r"[Rr]elationen visar att (?:den|det|något) är en sammanställning"),
    ("sammanställningen har en representation",
     r"sammanställning utan representation"),
    ("sammanställningen har en representation",
     r"representerar en sammanställning"),
    ("sammanställningen har en representation",
     r"av en sammanställning \(\[\[C-162"),
    ("sammanställningen har en representation",
     r"form åt sammanställningen"),
    ("sammanställningen har en representation",
     r"sammanställning\w* kan ha flera representationer"),
    ("sammanställningen har en representation",
     rf"sammanställningen{REST}\bhar representationer"),
    ("sammanställningen har en representation",
     r"Sammanställningen är innehåll"),
    ("sammanställningen har en representation",
     r"har det blivit en sammanställning|är det en sammanställning \("),
]

# Meningar som ger sammanställningen en ägare (ruta 3).
OWNED = [
    rf"sammanställning\w*{LINK}{REST}\bägs av processägaren",
    rf"upprättar en sammanställning{LINK} äger den",
    rf"[Ii]nformationsägare{LINK} till (?:den nya )?sammanställning",
]

RESPONSIBILITY = [
    "C-167 Informationsägare.md",
    "C-206 Processägare.md",
    "C-207 Linjechef.md",
    "C-168 Behandling.md",
    "C-162 Sammanställning.md",
]

NOTED = ["0018-", "0031-", "0035-"]

failures = []


def body(path):
    """Texten efter front matter, så att definition: i front matter inte läses som en mening."""
    text = path.read_text(encoding="utf-8")
    parts = text.split("\n---\n", 1)
    return parts[1] if text.startswith("---\n") and len(parts) == 2 else text


def front(path):
    text = path.read_text(encoding="utf-8")
    return text.split("\n---\n", 1)[0]


def sentence_around(text, start, end):
    left = max(text.rfind(". ", 0, start), text.rfind("\n", 0, start)) + 1
    right = text.find(".", end)
    right = len(text) if right == -1 else right + 1
    return text[left:right].strip()


# 1. Definitionen och det överordnade begreppet.
c162 = CONCEPTS / "C-162 Sammanställning.md"
fm = front(c162)
if f"definition: {DEFINITION}\n" not in fm + "\n":
    failures.append("C-162: definition: i front matter är inte den nya definitionen")
if f"**Definition:** {DEFINITION}\n" not in body(c162):
    failures.append("C-162: raden **Definition:** är inte den nya definitionen")
if "generic: '[[C-085 Representation]]'" not in fm:
    failures.append("C-162: överordnat begrepp är inte Representation (C-085)")
print(f"1. Definitionen: {'FALLER' if failures else 'stämmer'}")

# 2. Förbjudna meningar i concepts/.
files = sorted(CONCEPTS.glob("C-*.md"))
hits = []
for path in files:
    text = body(path)
    for label, pattern in FORBIDDEN:
        for match in re.finditer(pattern, text):
            hits.append((path.name, label, sentence_around(text, match.start(), match.end())))
for name, label, sentence in hits:
    failures.append(f"{name}: {label}: {sentence[:160]}")
print(f"2. Förbjudna meningar i concepts/: {len(hits)} i {len(files)} filer")

# 3. Ansvaret i de fem begreppen.
missing, owned = [], []
for name in RESPONSIBILITY:
    text = body(CONCEPTS / name)
    sentences = re.split(r"(?<=[.?])\s+", text)
    says = any(
        "linjechef" in s.lower() and "svarar för" in s
        and re.search(r"sammanställning|lista eller en rapport", s)
        for s in sentences
    )
    if not says:
        missing.append(name)
    for pattern in OWNED:
        for match in re.finditer(pattern, text):
            owned.append((name, sentence_around(text, match.start(), match.end())))
for name in missing:
    failures.append(f"{name}: ingen mening säger att linjechefen svarar för sammanställningen")
for name, sentence in owned:
    failures.append(f"{name}: sammanställningen har en ägare: {sentence[:160]}")
print(
    f"3. Ansvaret: {len(RESPONSIBILITY) - len(missing)} av {len(RESPONSIBILITY)} begrepp säger att "
    f"linjechefen svarar för sammanställningen, {len(owned)} meningar ger den en ägare"
)

# 4. Beslut 100 och noterna.
decision = sorted(ADR.glob("0100-*.md"))
alternatives, notes = 0, 0
if len(decision) != 1:
    failures.append(f"docs/adr: {len(decision)} filer heter 0100-*.md, väntade 1")
else:
    text = decision[0].read_text(encoding="utf-8")
    for letter in "ABC":
        # Alternativet står som en egen punkt som slutar med ordet Avvisat.
        if re.search(rf"^- \*\*Alternativ {letter}: [^*]+\*\*.* Avvisat\.$", text, re.M):
            alternatives += 1
        else:
            failures.append(f"beslut 100: alternativ {letter} står inte som avvisat alternativ")
    if "`C-162`" not in text or "`C-085`" not in text:
        failures.append("beslut 100: nämner inte Sammanställning (C-162) och Representation (C-085) med id")
for prefix in NOTED:
    (path,) = ADR.glob(prefix + "*.md")
    lines = path.read_text(encoding="utf-8").split("\n")
    if lines[2].startswith("*[[0100-") and "|Beslut 100]]" in lines[2] and lines[2].endswith("*"):
        notes += 1
    else:
        failures.append(f"beslut {int(prefix[:4])}: första stycket under rubriken är ingen not som länkar till beslut 100")
print(f"4. Beslut 100: {len(decision)} fil, {alternatives} av 3 alternativ avvisade, {notes} av 3 noter")

if failures:
    print("FALLER:")
    for failure in failures:
        print(f"- {failure}")
    sys.exit(1)
print("STÅR: inget av det ärendet förbjuder finns kvar")
