#!/usr/bin/env python3
"""Prov för ärende #298: SDMN:s isCollection motsvarar en Representation (C-085).

Provet läser två ställen och hittar båda på innehållet, aldrig på radnumret:

1. stycket som nämner isCollection under rubriken Motsvarigheter i
   concepts/C-162 Sammanställning.md,
2. raden isCollection i mapping/sdmn.yaml och kommentaren närmast ovanför den.

Båda ska säga att isCollection motsvarar en Representation (C-085), och ingen
av dem får bära den gamla prövningen, att verksamheten hanterar samlingen som
en enhet för ett ändamål.

Körs från lagrets rot: python3 docs/acceptance-shots/issue-298-iscollection.py
En annan rot kan ges som första argument. Slutkod 0 och raden HÅLLER när båda
ställena stämmer, annars slutkod 1 och raden FALLER med varje fel.
"""

import re
import sys
from pathlib import Path

CONCEPT = "concepts/C-162 Sammanställning.md"
MAPPING = "mapping/sdmn.yaml"
EXAMPLE = "förteckningen över alla föreningars företrädare"


def concept_paragraphs(root: Path) -> list[str]:
    """Styckena som nämner isCollection under rubriken Motsvarigheter."""
    text = (root / CONCEPT).read_text(encoding="utf-8")
    section = re.search(r"^## Motsvarigheter\n(.*?)(?=^## |\Z)", text, re.S | re.M)
    if section is None:
        return []
    paragraphs = [p.strip() for p in section.group(1).split("\n\n")]
    return [p for p in paragraphs if "isCollection" in p]


def check_concept(root: Path) -> list[str]:
    paragraphs = concept_paragraphs(root)
    if len(paragraphs) != 1:
        return [
            f"{CONCEPT}: {len(paragraphs)} stycken under Motsvarigheter nämner "
            "isCollection, väntat 1"
        ]
    paragraph = paragraphs[0]
    print(f"{CONCEPT}, stycket om isCollection under Motsvarigheter:")
    print(f"  {paragraph}")
    errors = []
    if "[[C-085 Representation]]" not in paragraph:
        errors.append(f"{CONCEPT}: stycket nämner inte Representation (C-085)")
    if "hanterar samlingen som en enhet" in paragraph:
        errors.append(
            f"{CONCEPT}: stycket bär den gamla prövningen, "
            "\"hanterar samlingen som en enhet\""
        )
    if "många-änden" in paragraph:
        errors.append(
            f"{CONCEPT}: stycket säger fortfarande att isCollection kan vara "
            "många-änden på en relation"
        )
    if EXAMPLE not in paragraph:
        errors.append(f"{CONCEPT}: stycket har tappat exemplet, {EXAMPLE}")
    return errors


def mapping_row(root: Path) -> tuple[str, str] | None:
    """Kommentaren närmast ovanför raden isCollection, och radens concepts."""
    lines = (root / MAPPING).read_text(encoding="utf-8").splitlines()
    hits = [i for i, line in enumerate(lines) if line.strip() == "- name: isCollection"]
    if len(hits) != 1:
        return None
    row = hits[0]
    comment = []
    i = row - 1
    while i >= 0 and lines[i].strip().startswith("#"):
        comment.insert(0, lines[i].strip().lstrip("#").strip())
        i -= 1
    concepts = ""
    for line in lines[row + 1:]:
        if line.strip().startswith("- name:"):
            break
        if line.strip().startswith("concepts:"):
            concepts = line.split(":", 1)[1].strip()
    return " ".join(comment), concepts


def check_mapping(root: Path) -> list[str]:
    found = mapping_row(root)
    if found is None:
        return [f"{MAPPING}: raden isCollection finns inte exakt en gång"]
    comment, concepts = found
    print(f"{MAPPING}, raden isCollection:")
    print(f"  concepts: {concepts}")
    print(f"  kommentar: {comment}")
    errors = []
    if concepts != "[C-085]":
        errors.append(
            f"{MAPPING}: isCollection pekar på {concepts or 'inget'}, "
            "väntat [C-085], Representation"
        )
    lowered = comment.lower()
    if "as a unit" in lowered:
        errors.append(f"{MAPPING}: kommentaren bär den gamla prövningen, \"as a unit\"")
    if "many end" in lowered:
        errors.append(
            f"{MAPPING}: kommentaren säger fortfarande att isCollection kan vara "
            "många-änden på en relation, \"many end\""
        )
    if "C-085" not in comment:
        errors.append(f"{MAPPING}: kommentaren nämner inte Representation (C-085)")
    return errors


def main() -> int:
    root = Path(sys.argv[1]) if len(sys.argv) > 1 else Path(".")
    errors = check_concept(root) + check_mapping(root)
    if errors:
        print("FALLER:")
        for error in errors:
            print(f"- {error}")
        return 1
    print(
        "HÅLLER: isCollection motsvarar en Representation (C-085) både i "
        "Sammanställning (C-162) och i mappningen mot SDMN, och den gamla "
        "prövningen är borta."
    )
    return 0


if __name__ == "__main__":
    sys.exit(main())
