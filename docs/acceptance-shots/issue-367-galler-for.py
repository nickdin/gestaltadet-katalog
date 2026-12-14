#!/usr/bin/env python3
"""Prov för ärende #367: gäller för (C-231) är läst mot källan för varje mappningstabell.

Körs från lagrets rot: python3 docs/acceptance-shots/issue-367-galler-for.py

Provet läser de elva mappningstabellerna och begreppet gäller för (C-231) och
prövar fyra saker:

1. Varje tabell har antingen en rad under `relationships:` som mappar till
   C-231 eller en post för C-231 under `unmapped-concepts:`, aldrig båda och
   aldrig ingen.
2. Ingen post säger att relationen inte är läst mot källan.
3. Raden eller skälet namnger inom parentes avsnittet i källan där det är
   läst. Raden i bmm.yaml är läst före ärendet och undantas.
4. Under Motsvarigheter i begreppet nämns standarden för varje tabell som har
   en rad, och ingen standard vars tabell saknar rad.

Slutkod 0 och raden HÅLLER när allt stämmer, annars slutkod 1 och FALLER.
"""
import re
import sys
from pathlib import Path

CONCEPT_ID = "C-231"
CONCEPT_FILE = Path("concepts/C-231 gäller för.md")

# Tabell -> namnet som standarden har i begreppens texter.
TABLES = {
    "aris": "ARIS",
    "bacm": "BACM",
    "bmm": "Business Motivation Model",
    "bpmn": "BPMN",
    "cmmn": "CMMN",
    "dmn": "DMN",
    "sbvr": "SBVR",
    "sdmn": "SDMN",
    "smm": "SMM",
    "uml": "Unified Modeling Language",
    "vdml": "VDML",
}
# Raden i den här tabellen är läst före ärendet och står kvar som den var.
READ_BEFORE = {"bmm"}

# Ett ställe i källan inom parentes: (7.6.1), (3.4.1.2, figure 71), (B.3),
# (10.1 to 10.4), (clauses 8 to 16).
PLACE = re.compile(
    r"\(((?:[A-Z]\.)?\d+(?:\.\d+)+[^()]*|[A-Z]\.\d+[^()]*|clauses? \d+[^()]*)\)"
)
UNREAD = "has not been read"


def sections(text):
    """Dela filen i dess toppnycklar: {'relationships': [rader], ...}."""
    found, name = {}, None
    for line in text.splitlines():
        match = re.match(r"^([a-z-]+):", line)
        if match:
            name = match.group(1)
            found[name] = []
        elif name is not None:
            found[name].append(line)
    return found


def items(lines, key):
    """Dela en sektions rader i poster som börjar med `  - <key>:`.

    Kommentarsraderna närmast före en post hör till posten.
    """
    result, comments, current = [], [], None
    for line in lines:
        if line.startswith(f"  - {key}:"):
            current = {"head": line.split(":", 1)[1].strip(), "lines": comments + [line]}
            result.append(current)
            comments = []
        elif line.strip().startswith("#"):
            comments.append(line)
            current = None
        elif not line.strip():
            comments, current = [], None
        elif current is not None:
            current["lines"].append(line)
    return result


def flat(lines):
    return " ".join(part.strip().lstrip("#").strip() for part in lines)


def main():
    failures, report, with_row = [], [], []
    for table, standard in TABLES.items():
        path = Path("mapping") / f"{table}.yaml"
        if not path.exists():
            failures.append(f"{path}: tabellen finns inte")
            continue
        parts = sections(path.read_text(encoding="utf-8"))
        rows = [
            item
            for item in items(parts.get("relationships", []), "name")
            if any(
                re.match(r"\s+concepts:.*\b" + CONCEPT_ID + r"\b", line)
                for line in item["lines"]
            )
        ]
        unmapped = [
            item
            for item in items(parts.get("unmapped-concepts", []), "id")
            if item["head"] == CONCEPT_ID
        ]
        if rows:
            with_row.append(table)
        if not rows and not unmapped:
            failures.append(f"{path}: varken rad eller omappad post för {CONCEPT_ID}")
            continue
        if rows and unmapped:
            failures.append(f"{path}: både rad och omappad post för {CONCEPT_ID}")
            continue
        if len(rows) + len(unmapped) > 1:
            failures.append(f"{path}: fler än en rad eller post för {CONCEPT_ID}")
            continue
        item = (rows or unmapped)[0]
        text = flat(item["lines"])
        if UNREAD in text:
            failures.append(f"{path}: posten säger att relationen inte är läst mot källan")
            continue
        places = PLACE.findall(text)
        kind = f"rad {item['head']}" if rows else "omappad"
        if table in READ_BEFORE:
            report.append(f"{path}: {kind}, läst före ärendet")
        elif not places:
            failures.append(f"{path}: {kind}, men inget avsnitt i källan är namngivet")
        else:
            report.append(f"{path}: {kind}, läst i {'; '.join(places)}")

    concept = CONCEPT_FILE.read_text(encoding="utf-8")
    match = re.search(r"^## Motsvarigheter\n(.*?)(?=^## |\Z)", concept, re.S | re.M)
    correspondences = match.group(1) if match else ""
    sentences = [line for line in correspondences.splitlines() if line.strip()]
    for table, standard in TABLES.items():
        named = [line for line in sentences if standard in line]
        if table in with_row and not named:
            failures.append(
                f"{CONCEPT_FILE}: Motsvarigheter nämner inte {standard}, som har en rad i {table}.yaml"
            )
        if table not in with_row and named:
            failures.append(
                f"{CONCEPT_FILE}: Motsvarigheter nämner {standard}, som saknar rad i {table}.yaml"
            )
    report.append(
        f"{CONCEPT_FILE}: {len(sentences)} meningar under Motsvarigheter, "
        f"tabeller med rad: {', '.join(with_row) or 'inga'}"
    )

    for line in report:
        print(line)
    if failures:
        print("FALLER:")
        for line in failures:
            print(f"- {line}")
        return 1
    print(
        f"HÅLLER: {len(TABLES)} tabeller, {len(with_row)} med rad och "
        f"{len(TABLES) - len(with_row)} med skäl, alla lästa mot källan."
    )
    return 0


if __name__ == "__main__":
    sys.exit(main())
