#!/usr/bin/env python3
"""Prov för ärende #231: funktionen heter Ta fram statistik i fem begrepp.

Körs från lagrets rot: python3 docs/acceptance-shots/issue-231-namn.py

Provet svarar på tre frågor om de fem begreppsfilerna:

1. Hur många rader i concepts/ säger analysfunktion, oavsett böjning och
   stor eller liten bokstav? Rätt svar är noll.
2. På vilka rader i de fem filerna står Ta fram statistik, och under vilken
   rubrik? Rätt svar är åtta rader, alla under Anmärkning eller Exempel.
3. Är frontmattern i de fem filerna, och varje förekomst av orden
   Analysenheten och Analys, desamma som i facit? Facit är
   docs/acceptance-shots/issue-231-golden.txt, sparat från basen innan
   meningarna ändrades.

Slutkod 0 när alla tre svaren är rätt, annars 1 och raden FALLER.

Med växeln --skriv-facit skriver provet facit ur de filer det står i. Den
körningen görs en gång, på basen.
"""

import re
import sys
from pathlib import Path

ROOT = Path.cwd()
GOLDEN = ROOT / "docs" / "acceptance-shots" / "issue-231-golden.txt"

# Filen och antalet rader där namnet ska stå.
FILES = {
    "concepts/C-101 har åtkomst till.md": 1,
    "concepts/C-162 Sammanställning.md": 1,
    "concepts/C-165 Lagringsyta.md": 2,
    "concepts/C-166 Informationstillgång.md": 2,
    "concepts/C-206 Processägare.md": 2,
}

OLD_NAME = re.compile(r"analysfunktion", re.IGNORECASE)
NEW_NAME = "Ta fram statistik"
KEPT_WORD = re.compile(r"\b(analysenheten|analys)\b", re.IGNORECASE)
ALLOWED_HEADINGS = {"## Anmärkning", "## Exempel"}

FRONT_MATTER_MARK = "F| "
ROW_MARK = "R|"


def read_lines(relative_path):
    return (ROOT / relative_path).read_text(encoding="utf-8").split("\n")


def front_matter(lines):
    """Raderna mellan filens två första ----rader."""
    if not lines or lines[0] != "---":
        raise SystemExit("filen börjar inte med ---")
    end = lines.index("---", 1)
    return lines[1:end]


def kept_words(line):
    """Varje förekomst av Analysenheten eller Analys på raden, med två ord
    före och ett ord efter. Sammanhanget gör att en ändring intill ordet
    syns, medan ett namnbyte längre bort på samma rad inte stör."""
    words = line.split()
    found = []
    for index, word in enumerate(words):
        if KEPT_WORD.search(word):
            found.append(" ".join(words[max(0, index - 2):index + 2]))
    return found


def kept_rows(lines):
    """Radnummer och rad för varje rad som nämner Analysenheten eller Analys."""
    return [(number, line) for number, line in enumerate(lines, 1)
            if KEPT_WORD.search(line)]


def write_golden():
    out = ["Facit för ärende #231, sparat från basen innan meningarna ändrades.",
           "Rader som börjar med F| är frontmatter, ordagrant.",
           "Rader som börjar med R|<radnummer>| nämner Analysenheten eller Analys.",
           ""]
    for path in FILES:
        lines = read_lines(path)
        out.append(f"=== {path}")
        out.extend(FRONT_MATTER_MARK + line for line in front_matter(lines))
        out.extend(f"{ROW_MARK}{number}| {line}"
                   for number, line in kept_rows(lines))
        out.append("")
    GOLDEN.write_text("\n".join(out), encoding="utf-8")
    print(f"skrev {GOLDEN.relative_to(ROOT)}")


def read_golden():
    """Facit per fil: frontmatterns rader och förekomsterna av de två orden."""
    golden = {}
    current = None
    for line in GOLDEN.read_text(encoding="utf-8").split("\n"):
        if line.startswith("=== "):
            current = golden.setdefault(line[4:], {"front": [], "words": []})
        elif current is None:
            continue
        elif line.startswith(FRONT_MATTER_MARK):
            current["front"].append(line[len(FRONT_MATTER_MARK):])
        elif line == FRONT_MATTER_MARK.rstrip():
            current["front"].append("")
        elif line.startswith(ROW_MARK):
            number, _, text = line[len(ROW_MARK):].partition("| ")
            current["words"].extend(
                (int(number), words) for words in kept_words(text))
    return golden


def heading_above(lines, number):
    """Närmaste rubrik på nivå två ovanför raden, eller platsen före den första."""
    for line in reversed(lines[:number - 1]):
        if line.startswith("## "):
            return line
    in_front_matter = number <= lines.index("---", 1) + 1
    return "frontmatter" if in_front_matter else "före första rubriken"


def main():
    if sys.argv[1:] == ["--skriv-facit"]:
        write_golden()
        return 0

    failures = []

    # 1. Det gamla namnet, i hela concepts/.
    old_hits = []
    for path in sorted((ROOT / "concepts").glob("*.md")):
        for number, line in enumerate(
                path.read_text(encoding="utf-8").split("\n"), 1):
            for match in OLD_NAME.finditer(line):
                word = re.search(r"\w*" + re.escape(match.group()) + r"\w*", line)
                old_hits.append(f"{path.relative_to(ROOT)}:{number}: {word.group()}")
    print(f"Träffar på analysfunktion i concepts/: {len(old_hits)}")
    for hit in old_hits:
        print(f"  {hit}")
    if old_hits:
        failures.append(f"{len(old_hits)} träffar på analysfunktion, ska vara 0")

    # 2. Det nya namnet, i de fem filerna.
    print()
    total = 0
    new_lines = []
    for path, expected in FILES.items():
        lines = read_lines(path)
        count = 0
        for number, line in enumerate(lines, 1):
            if NEW_NAME not in line:
                continue
            count += 1
            heading = heading_above(lines, number)
            for sentence in re.split(r"(?<=[.:;]) ", line):
                if NEW_NAME in sentence:
                    new_lines.append(
                        f"  {path}:{number} under {heading}: {sentence}")
            if heading not in ALLOWED_HEADINGS:
                failures.append(
                    f"{path}:{number}: {NEW_NAME} står under {heading}")
        total += count
        if count != expected:
            failures.append(
                f"{path}: {NEW_NAME} står på {count} rader, ska vara {expected}")
    print(f"Rader med {NEW_NAME} i de fem filerna: {total}")
    for line in new_lines:
        print(line)

    # 3. Facit: frontmatter och de två orden som ska stå kvar.
    print()
    print("Jämförelse med facit (frontmatter, Analysenheten och Analys):")
    golden = read_golden()
    for path in FILES:
        lines = read_lines(path)
        differences = []
        if path not in golden:
            differences.append("filen saknas i facit")
        else:
            if front_matter(lines) != golden[path]["front"]:
                differences.append("frontmattern skiljer sig från facit")
            now = [(number, words) for number, line in kept_rows(lines)
                   for words in kept_words(line)]
            for item in golden[path]["words"]:
                if item not in now:
                    differences.append(f"borta: rad {item[0]}: {item[1]}")
            for item in now:
                if item not in golden[path]["words"]:
                    differences.append(f"ny: rad {item[0]}: {item[1]}")
        if differences:
            for difference in differences:
                print(f"  {path}: {difference}")
                failures.append(f"{path}: {difference}")
        else:
            kept = len(golden[path]["words"])
            print(f"  {path}: oförändrad "
                  f"({len(golden[path]['front'])} rader frontmatter, "
                  f"{kept} förekomster av orden)")

    print()
    if failures:
        print("FALLER:")
        for failure in failures:
            print(f"- {failure}")
        return 1
    print("HÅLLER: 0 träffar på analysfunktion, 8 rader med Ta fram statistik "
          "under Anmärkning eller Exempel, facit oförändrat")
    return 0


if __name__ == "__main__":
    sys.exit(main())
