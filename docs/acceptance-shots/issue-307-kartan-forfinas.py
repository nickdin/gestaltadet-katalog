#!/usr/bin/env python3
"""Prov för ärende #307: sidan Informationskartläggning säger när kartan förfinas, med samma skäl som resten av sidan.

Körs från lagrets rot, eller med lagrets rot som argument:

    python3 docs/acceptance-shots/issue-307-kartan-forfinas.py [rot]

Sidan sa att kartan förfinas när ett perspektiv kräver det, till exempel när personnumret
behöver bli ett eget objekt. Efter #289 är personnumret en uppgift i Företrädare, och
ett krav från ett perspektiv är aldrig ensamt ett skäl att bryta ut något.

Provet läser fyra saker i docs/informationskartlaggning.md och slutar med slutkod 1 och
raden FALLER om någon är fel:

1. Att exakt en mening börjar med "Kartan förfinas", att den lyder som REFINED och
   att exemplet i EXAMPLE följer direkt efter den.
2. Att ingen mening på sidan nämner personnumret tillsammans med ordet objekt.
3. Att sidan fortfarande säger "Kartan delar ett objekt först när verksamheten hanterar
   delen för sig." Meningen är inte ändrad i ärendet, så den raden är en vakt.
4. Att stycket före meningen lyder som förut. Också den raden är en vakt.
"""
import pathlib
import re
import sys

ROOT = pathlib.Path(sys.argv[1] if len(sys.argv) > 1 else ".")
PAGE = ROOT / "docs" / "informationskartlaggning.md"

BEFORE = (
    "Kartan får börja grovt. Första dagen räcker ett [[C-198 Informationsområde|informationsområde]] "
    "med en ägare. Klassen står i klassningsförteckningen, på områdets rad. "
)
REFINED = "Kartan förfinas när verksamheten börjar hantera en del av ett objekt för sig."
EXAMPLE = (
    "Bostadsbolaget Brinkstadsbostäder hanterar de utsatta [[C-074 Roll|rollerna]] för sig, "
    "och därför är Utsatt roll ett eget objekt på kartan."
)
SPLITS = "Kartan delar ett objekt först när verksamheten hanterar delen för sig."

text = PAGE.read_text(encoding="utf-8")
sentences = [s.strip() for s in re.split(r"(?<=[.?!])\s+|\n+", text) if s.strip()]
faults: list[str] = []

refined = [s for s in sentences if s.startswith("Kartan förfinas")]
as_expected = refined == [REFINED]
followed = f"{REFINED} {EXAMPLE}\n" in text
if not as_expected:
    faults.append(f"meningen om när kartan förfinas lyder inte som väntat: {refined}")
if not followed:
    faults.append("exemplet med Utsatt roll följer inte direkt efter meningen om när kartan förfinas")
print(
    f"1. Kartan förfinas: {len(refined)} mening, {'lyder som väntat' if as_expected else 'lyder INTE som väntat'}, "
    f"exemplet {'följer' if followed else 'följer INTE'}"
)

personal = [s for s in sentences if re.search(r"personnum", s, re.I) and re.search(r"objekt", s, re.I)]
for sentence in personal:
    faults.append(f"en mening nämner personnumret tillsammans med ordet objekt: {sentence}")
print(f"2. Meningar som nämner personnumret tillsammans med ordet objekt: {len(personal)}")

splits = sentences.count(SPLITS)
if splits != 1:
    faults.append(f"meningen om när kartan delar ett objekt står {splits} gånger, en väntas")
print(f"3. Kartan delar ett objekt först när verksamheten hanterar delen för sig: {splits} mening")

before = text.count("\n" + BEFORE + "Kartan förfinas")
if before != 1:
    faults.append("stycket före meningen om när kartan förfinas lyder inte som förut")
print(f"4. Stycket före meningen lyder som förut: {'ja' if before == 1 else 'NEJ'}")

if faults:
    print("FALLER:")
    for fault in faults:
        print(f"- {fault}")
    sys.exit(1)
print("GÅR IGENOM")
