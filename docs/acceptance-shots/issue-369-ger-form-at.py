#!/usr/bin/env python3
"""Prov för ärende #369: ger form åt (C-232) är läst mot källan för varje mappningstabell.

Körs från lagrets rot: python3 docs/acceptance-shots/issue-369-ger-form-at.py

Provet läser de elva mappningstabellerna och begreppet ger form åt (C-232) och
prövar fem saker:

1. Varje tabell har antingen en rad under `relationships:` som mappar till
   C-232 eller en post för C-232 under `unmapped-concepts:`, aldrig båda och
   aldrig ingen.
2. Ingen post säger att relationen inte är läst mot källan.
3. Raden eller skälet namnger inom parentes avsnittet i källan där det är
   läst.
4. Begreppet har avsnittet Motsvarigheter. För varje tabell som har en rad
   finns där en mening som börjar med Motsvarar och nämner standarden, och
   ingen sådan mening nämner en standard vars tabell saknar rad.
5. Avsnittet har meningen som börjar "Ingen av" och säger att ingen har en
   relation som motsvarar ger form åt, om och bara om ingen tabell har en rad.

Slutkod 0 och raden HÅLLER när allt stämmer, annars slutkod 1 och FALLER.
"""
import re
import sys
from pathlib import Path

CONCEPT_ID = "C-232"
CONCEPT_FILE = Path("concepts/C-232 ger form åt.md")

# Tabell -> namnen som standarden har i begreppens texter.
TABLES = {
    "aris": ("ARIS",),
    "bacm": ("BACM", "Business Architecture Core Metamodel"),
    "bmm": ("BMM", "Business Motivation Model"),
    "bpmn": ("BPMN",),
    "cmmn": ("CMMN",),
    "dmn": ("DMN",),
    "sbvr": ("SBVR",),
    "sdmn": ("SDMN",),
    "smm": ("SMM",),
    "uml": ("UML", "Unified Modeling Language"),
    "vdml": ("VDML",),
}

# Ett ställe i källan inom parentes: (19.3.3, 19.5.9), (10.4.1, table 10.51),
# (10.3.2 to 10.3.5), (clauses 8 to 16).
PLACE = re.compile(
    r"\(((?:[A-Z]\.)?\d+(?:\.\d+)+[^()]*|[A-Z]\.\d+[^()]*|clauses? \d+[^()]*)\)"
)
UNREAD = "has not been read"
NONE_SENTENCE = re.compile(r"^Ingen av .* motsvarar ger form åt\.$")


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


def names(sentence, standard_names):
    return any(re.search(r"\b" + re.escape(name) + r"\b", sentence) for name in standard_names)


def main():
    failures, report, with_row = [], [], []
    for table in TABLES:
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
        if not places:
            failures.append(f"{path}: {kind}, men inget avsnitt i källan är namngivet")
        else:
            report.append(f"{path}: {kind}, läst i {'; '.join(places)}")

    concept = CONCEPT_FILE.read_text(encoding="utf-8")
    match = re.search(r"^## Motsvarigheter\n(.*?)(?=^## |\Z)", concept, re.S | re.M)
    if not match:
        failures.append(f"{CONCEPT_FILE}: avsnittet Motsvarigheter finns inte")
        sentences = []
    else:
        sentences = [
            sentence.strip()
            for sentence in re.split(r"(?<=\.)\s+", match.group(1))
            if sentence.strip()
        ]
    claims = [sentence for sentence in sentences if sentence.startswith("Motsvarar ")]
    for table, standard_names in TABLES.items():
        claimed = [sentence for sentence in claims if names(sentence, standard_names)]
        if table in with_row and not claimed:
            failures.append(
                f"{CONCEPT_FILE}: Motsvarigheter har ingen mening som börjar med Motsvarar "
                f"och nämner {standard_names[-1]}, som har en rad i {table}.yaml"
            )
        if table not in with_row and claimed:
            failures.append(
                f"{CONCEPT_FILE}: Motsvarigheter säger Motsvarar om {standard_names[-1]}, "
                f"som saknar rad i {table}.yaml"
            )
    says_none = any(NONE_SENTENCE.match(sentence) for sentence in sentences)
    if match and not with_row and not says_none:
        failures.append(
            f"{CONCEPT_FILE}: ingen tabell har en rad, men Motsvarigheter saknar meningen "
            "som säger att ingen har en relation som motsvarar ger form åt"
        )
    if with_row and says_none:
        failures.append(
            f"{CONCEPT_FILE}: Motsvarigheter säger att ingen har en motsvarande relation, "
            f"men {', '.join(with_row)} har en rad"
        )
    report.append(
        f"{CONCEPT_FILE}: {len(sentences)} meningar under Motsvarigheter, "
        f"{len(claims)} börjar med Motsvarar, meningen om att ingen motsvarar: "
        f"{'finns' if says_none else 'saknas'}, tabeller med rad: {', '.join(with_row) or 'inga'}"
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
        f"{len(TABLES) - len(with_row)} med skäl, alla lästa mot källan, "
        "och Motsvarigheter säger samma sak."
    )
    return 0


if __name__ == "__main__":
    sys.exit(main())
