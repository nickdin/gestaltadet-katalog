#!/usr/bin/env python3
"""Prov för ärende #388: Begrepp (C-239) är läst mot SBVR, UML och ARIS.

Körs från lagrets rot:

    python3 docs/acceptance-shots/issue-388-begrepp.py --kallor <mappen med källornas pdf-filer>

Källorna får inte delas och följer därför inte med lagret. Mappen är
`docs/kallor/ej-delbara` i den arbetskopia där de ligger. Provet läser
rubrikerna ur dem med `pdftotext` när det körs och sparar ingenting.

Provet läser varje `mapping/*.yaml` och begreppet Begrepp (C-239) och prövar:

1. Varje tabell som ärendet gäller (SBVR, UML, ARIS) har antingen minst en
   rad som mappar till Begrepp (C-239) eller en post för Begrepp (C-239)
   under `unmapped-concepts:`, aldrig båda och aldrig ingen. För alla andra
   tabeller säger provet bara vad som står där.
2. Ingen rad och ingen post säger att typen inte är prövad mot källan.
3. Varje rad och varje skäl namnger inom parentes minst ett avsnitt, och
   varje namngivet avsnitt finns som rubrik i källan.
4. Varje mening under Motsvarigheter som nämner SBVR, UML eller ARIS börjar
   med Motsvarar och namnger en rad som tabellen har för Begrepp (C-239).
   Varje sådan rad har en mening.

Provet prövar inte att avsnittet säger det som raden påstår. Det avgör en
läsare av källan.

Slutkod 0 och raden HÅLLER när allt stämmer, annars slutkod 1 och FALLER.
"""
import argparse
import re
import subprocess
import sys
from pathlib import Path

CONCEPT_ID = "C-239"
CONCEPT_FILE = Path("concepts/C-239 Begrepp.md")

# Tabellerna som ärendet gäller: tabell -> (namnet i begreppets text, källans fil).
TRIED = {
    "sbvr": ("SBVR", "SBVR-1.5.pdf"),
    "uml": ("UML", "UML-2.5.1.pdf"),
    "aris": ("ARIS", "ARIS-Method-Manual-10.0-SR27.pdf"),
}

PAREN = re.compile(r"\(([^()]*)\)")
SECTION = re.compile(r"\b\d+(?:\.\d+)+\b")
UNTRIED = ("not been tried", "has not been read", "not yet been read")
CLAIM = re.compile(r"^Motsvarar (?:närmast )?(.+?) i (SBVR|UML|ARIS)\b")


def sections(text):
    """Dela filen i dess toppnycklar: {'elements': [rader], ...}."""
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


def read_table(path):
    """Ge tabellens rader för begreppet och dess poster under unmapped-concepts."""
    parts = sections(path.read_text(encoding="utf-8"))
    rows = [
        item
        for part in ("elements", "relationships")
        for item in items(parts.get(part, []), "name")
        if any(
            re.match(r"\s+concepts:.*\b" + CONCEPT_ID + r"\b", line) for line in item["lines"]
        )
    ]
    unmapped = [
        item
        for item in items(parts.get("unmapped-concepts", []), "id")
        if item["head"] == CONCEPT_ID
    ]
    return rows, unmapped


def source_text(folder, filename):
    """Läs källan som text, eller None när filen saknas."""
    path = folder / filename
    if not path.exists():
        return None
    done = subprocess.run(
        ["pdftotext", "-layout", str(path), "-"], capture_output=True, text=True, check=True
    )
    return done.stdout


def is_heading(text, number):
    """Sant om källan har en rad som börjar med avsnittets nummer följt av en rubrik."""
    return re.search(r"^\s*" + re.escape(number) + r"\s+[A-Za-z]", text, re.M) is not None


def main():
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--kallor", default="docs/kallor/ej-delbara", type=Path)
    folder = parser.parse_args().kallor

    failures, report, row_names = [], [], {}
    for path in sorted(Path("mapping").glob("*.yaml")):
        table = path.stem
        rows, unmapped = read_table(path)
        if table not in TRIED:
            state = (
                f"rad {', '.join(item['head'] for item in rows)}" if rows
                else "omappad post" if unmapped
                else "ingen rad och ingen post"
            )
            report.append(f"{path}: {state} för {CONCEPT_ID}; tabellen hör inte till ärendet")
            continue
        row_names[table] = [item["head"] for item in rows]
        if not rows and not unmapped:
            failures.append(f"{path}: varken rad eller omappad post för {CONCEPT_ID}")
            continue
        if rows and unmapped:
            failures.append(f"{path}: både rad och omappad post för {CONCEPT_ID}")
            continue
        text = source_text(folder, TRIED[table][1])
        if text is None:
            failures.append(
                f"{path}: källan {TRIED[table][1]} finns inte i {folder}, "
                "så avsnitten kan inte prövas"
            )
            continue
        for item in rows or unmapped:
            kind = f"rad {item['head']}" if rows else "omappad"
            body = flat(item["lines"])
            if any(phrase in body for phrase in UNTRIED):
                failures.append(f"{path}: {kind}, posten säger att typen inte är prövad mot källan")
                continue
            named = [n for inside in PAREN.findall(body) for n in SECTION.findall(inside)]
            named = list(dict.fromkeys(named))
            if not named:
                failures.append(f"{path}: {kind}, men inget avsnitt i källan är namngivet")
                continue
            missing = [number for number in named if not is_heading(text, number)]
            if missing:
                failures.append(
                    f"{path}: {kind}, avsnitt {', '.join(missing)} finns inte som rubrik "
                    f"i {TRIED[table][1]}"
                )
            else:
                report.append(
                    f"{path}: {kind}, läst i {', '.join(named)}; "
                    f"alla är rubriker i {TRIED[table][1]}"
                )

    concept = CONCEPT_FILE.read_text(encoding="utf-8")
    match = re.search(r"^## Motsvarigheter\n(.*?)(?=^## |\Z)", concept, re.S | re.M)
    sentences = (
        [s.strip() for s in re.split(r"(?<=\.)\s+", match.group(1)) if s.strip()] if match else []
    )
    if not match:
        failures.append(f"{CONCEPT_FILE}: avsnittet Motsvarigheter finns inte")
    by_name = {name: table for table, (name, _) in TRIED.items()}
    claimed = {table: [] for table in TRIED}
    compared = 0
    for sentence in sentences:
        mentioned = [n for n in by_name if re.search(r"\b" + n + r"\b", sentence)]
        if not mentioned:
            continue
        compared += 1
        claim = CLAIM.match(sentence)
        if not claim:
            failures.append(
                f"{CONCEPT_FILE}: meningen som nämner {', '.join(mentioned)} börjar inte med "
                f"Motsvarar och går inte att jämföra med tabellen: {sentence}"
            )
            continue
        name, table = claim.group(1), by_name[claim.group(2)]
        if name in row_names.get(table, []):
            claimed[table].append(name)
        else:
            failures.append(
                f"{CONCEPT_FILE}: Motsvarigheter säger Motsvarar {name} i {claim.group(2)}, "
                f"men {table}.yaml har ingen rad {name} för {CONCEPT_ID}"
            )
    for table, names in row_names.items():
        for name in names:
            if name not in claimed[table]:
                failures.append(
                    f"{CONCEPT_FILE}: {table}.yaml har raden {name} för {CONCEPT_ID}, "
                    "men Motsvarigheter har ingen mening om den"
                )
    report.append(
        f"{CONCEPT_FILE}: {len(sentences)} meningar under Motsvarigheter, {compared} nämner "
        "SBVR, UML eller ARIS och är jämförda med tabellerna"
    )

    for line in report:
        print(line)
    if failures:
        print("FALLER:")
        for line in failures:
            print(f"- {line}")
        return 1
    with_row = [table for table, names in row_names.items() if names]
    print(
        f"HÅLLER: {len(TRIED)} tabeller prövade, {len(with_row)} med rad "
        f"({', '.join(with_row) or 'ingen'}) och {len(TRIED) - len(with_row)} med skäl, "
        "varje avsnitt finns i källan, och Motsvarigheter säger samma sak."
    )
    return 0


if __name__ == "__main__":
    sys.exit(main())
