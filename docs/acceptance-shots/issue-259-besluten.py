#!/usr/bin/env python3
"""Prov för ärende #259: besluten nämner id:t för varje begrepp som hänvisar till dem.

Körs från lagrets rot: python3 docs/acceptance-shots/issue-259-besluten.py

Provet läser varje fil i concepts/ och hittar varje beslut i docs/adr/ som
filen länkar till, som [[00NN-...]] eller som docs/adr/00NN-.... Ett par är en
begreppssida och ett beslut som sidan länkar till. Paret saknar id när
beslutets text inte innehåller begreppets id, till exempel C-130.

Provet håller (slutkod 0) när inget par saknar id, utom de par som står i
FELAKTIGA nedan. Annars faller det (slutkod 1) och skriver ut paren.

Provet räknar också samma sak för mapping/ och för tre dokument under docs/.
Den räkningen är en upplysning och påverkar inte slutkoden.
"""

import re
import sys
from pathlib import Path

# Par där beslutet inte säger något om begreppet. Hänvisningen på
# begreppssidan är då fel, och id:t skrivs inte in i beslutet.
# Formen är (begreppets id, beslutets nummer).
FELAKTIGA: set[tuple[str, str]] = {
    # Beslut 23 talar om multiplicitet på relationen mellan två
    # informationsobjekt, vilken relationstyp det än är. Det nämner inte
    # associeras med.
    ("C-099", "0023"),
    # Beslut 23 säger ingenting om sammanställningar.
    ("C-162", "0023"),
    # Beslut 48 säger var produktionen ska ligga. Det nämner inte förmågan.
    ("C-069", "0048"),
    # Beslut 70 säger vem en delning vägs mot. Det nämner inte team.
    ("C-123", "0070"),
}

DOCUMENTS = ("docs/lagar.md", "docs/informationskartlaggning.md", "docs/formbibliotek.md")

LINK = re.compile(r"\[\[(\d{4})-|docs/adr/(\d{4})-|\]\((?:\.\./)*(?:docs/)?adr/(\d{4})-")
CONCEPT_ID = re.compile(r"C-\d{3}(?!\d)")


def decisions(root: Path) -> dict[str, tuple[str, str]]:
    """Beslutets nummer -> (filnamn, text)."""
    found = {}
    for path in sorted((root / "docs" / "adr").glob("[0-9][0-9][0-9][0-9]-*.md")):
        found[path.name[:4]] = (path.name, path.read_text(encoding="utf-8"))
    return found


def linked(text: str) -> list[str]:
    """Numren på de beslut som texten länkar till, i ordning och utan dubbletter."""
    numbers = []
    for match in LINK.finditer(text):
        number = next(group for group in match.groups() if group)
        if number not in numbers:
            numbers.append(number)
    return numbers


def mentions(text: str, concept_id: str) -> bool:
    return re.search(re.escape(concept_id) + r"(?!\d)", text) is not None


PLAIN = re.compile(r"(?<!interlinguas )\bbeslut (\d{1,3})\b")


def referenced(block: str) -> list[str]:
    """Numren på de beslut som ett stycke nämner, som länk eller som 'beslut 35'."""
    numbers = linked(block)
    for match in PLAIN.finditer(block):
        number = match.group(1).zfill(4)
        if number not in numbers:
            numbers.append(number)
    return numbers


def blocks(path: Path, text: str) -> list[str]:
    """Styckena i ett dokument, eller raderna i en mappningstabell med sin kommentar."""
    if path.suffix != ".yaml":
        return text.split("\n")
    found, current, in_item = [], [], False
    for line in text.split("\n"):
        stripped = line.strip()
        starts_item = stripped.startswith("- ")
        starts_comment = stripped.startswith("#")
        if (starts_item and in_item) or (starts_comment and in_item) or not stripped:
            found.append(current)
            current, in_item = [], False
        if starts_item:
            in_item = True
        current.append(stripped.lstrip("# "))
    found.append(current)
    return [" ".join(lines) for lines in found if lines]


def main() -> int:
    root = Path(".")
    adr = decisions(root)
    if not adr:
        print("FALLER: hittar inga beslut i docs/adr/. Kör provet från lagrets rot.")
        return 1

    pairs = 0
    missing: list[tuple[str, str, str]] = []
    existing: set[tuple[str, str]] = set()
    dangling: list[tuple[str, str]] = []
    for path in sorted((root / "concepts").glob("C-*.md")):
        concept_id = path.name[:5]
        term = path.stem[6:]
        for number in linked(path.read_text(encoding="utf-8")):
            if number not in adr:
                dangling.append((path.name, number))
                continue
            pairs += 1
            existing.add((concept_id, number))
            if not mentions(adr[number][1], concept_id):
                missing.append((number, concept_id, term))

    wrong = sorted(m for m in missing if (m[1], m[0]) in FELAKTIGA)
    open_pairs = sorted(m for m in missing if (m[1], m[0]) not in FELAKTIGA)
    listed_not_missing = FELAKTIGA - {(m[1], m[0]) for m in missing}
    # Beslutet nämner id:t fast paret är listat som felaktigt: listan stämmer inte.
    unused = sorted(listed_not_missing & existing)
    # Begreppssidan länkar inte längre till beslutet: hänvisningen är borttagen.
    gone = sorted(listed_not_missing - existing)

    print(f"Par av begreppssida och beslut som sidan länkar till: {pairs}")
    print(f"Par där beslutet nämner begreppets id: {pairs - len(missing)}")
    print(f"Par listade som felaktiga hänvisningar: {len(wrong)}")
    for number, concept_id, term in wrong:
        print(f"  beslut {number}: {term} ({concept_id})")
    print(f"Par där beslutet saknar begreppets id: {len(open_pairs)}")
    for number, concept_id, term in open_pairs:
        print(f"  beslut {number}: {term} ({concept_id})")
    for name, number in dangling:
        print(f"Länk till ett beslut som inte finns: {name} -> {number}")
    for concept_id, number in gone:
        print(f"Listat som felaktigt, och hänvisningen finns inte längre: beslut {number}, {concept_id}")
    for concept_id, number in unused:
        print(f"Listat som felaktigt men beslutet nämner id:t: beslut {number}, {concept_id}")

    # Upplysning: mappningstabellerna och de tre dokumenten har inget eget id.
    # Där är ett par ett begrepp och ett beslut som nämns i samma stycke
    # (dokumenten) eller på samma rad i tabellen med dess kommentar (mapping/).
    # Måttet är grovt: att två saker nämns ihop betyder inte att texten stöder
    # sig på beslutet för just det begreppet.
    print()
    print("Upplysning, påverkar inte slutkoden:")
    total_near = total_lacking = 0
    others = sorted((root / "mapping").glob("*.yaml")) + [root / d for d in DOCUMENTS]
    for path in others:
        if not path.exists():
            print(f"  {path}: finns inte")
            continue
        text = path.read_text(encoding="utf-8")
        near = set()
        for block in blocks(path, text):
            for number in referenced(block):
                if number in adr:
                    for concept_id in set(CONCEPT_ID.findall(block)):
                        near.add((number, concept_id))
        lacking = sorted(pair for pair in near if not mentions(adr[pair[0]][1], pair[1]))
        print(
            f"  {path}: {len(near)} par av beslut och begrepp som nämns ihop, "
            f"{len(lacking)} där beslutet saknar begreppets id"
        )
        total_near += len(near)
        total_lacking += len(lacking)
    print(f"  Summa: {total_near} par, {total_lacking} där beslutet saknar begreppets id")

    print()
    if open_pairs or dangling or unused:
        print("FALLER: spåret från beslut till begrepp är inte helt.")
        return 1
    print("HÅLLER: varje beslut nämner id:t för varje begrepp som länkar till det.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
