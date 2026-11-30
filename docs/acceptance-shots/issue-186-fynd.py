"""Prov för ärende #186: Team (C-123) använder inte ordet fynd, och definitionen är oförändrad.

Körs från lagrets rot: python3 docs/acceptance-shots/issue-186-fynd.py [rot]

Utan argument läser provet lagret som skriptet ligger i. Med en mapp som argument läser det den mappens
concepts/C-123 Team.md, så att samma skript kan köras mot en kopia av basen.

Provet gör tre saker:

1. Det räknar varje ord som börjar på fynd, som fynd, fyndet och fynden, i hela filen och skriver ut meningarna.
   Beslut 54 säger att fynd inte är något begrepp. En träff fäller provet.
2. Det räknar varje ord som börjar på avvikelse och skriver ut meningarna. Avvikelse (C-213) är rätt ord bara
   där en organisation har fastställt en princip, och anmärkningen till Team (C-123) nämner ingen sådan.
   En träff fäller därför provet: då har ordet fynd bara bytts mot ett annat begrepp.
3. Det jämför filens front matter, rad för rad, med docs/acceptance-shots/issue-186-golden.txt, som sparades
   från basen 7b489c9 före ändringen, och raden **Definition:** med definitionen i front matter.
   Varje skillnad fäller provet.
"""

import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
CONCEPT = "concepts/C-123 Team.md"
GOLDEN = HERE / "issue-186-golden.txt"

WORD = re.compile(r"\bfynd\w*", re.IGNORECASE)
DEVIATION = re.compile(r"\bavvikelse\w*", re.IGNORECASE)
SENTENCE_END = re.compile(r"(?<=[.?!])\s+")


def front_matter(lines: list[str]) -> list[str]:
    """Return the front matter of a file, both --- lines included."""
    if not lines or lines[0] != "---":
        raise ValueError("filen börjar inte med front matter")
    end = lines.index("---", 1)
    return lines[: end + 1]


def report_word(label: str, pattern: re.Pattern[str], lines: list[str]) -> int:
    """Print the hits on a word and the sentences that carry it; return the number of hits."""
    hits = sum(len(pattern.findall(line)) for line in lines)
    print(f"Träffar på {label} i {CONCEPT}: {hits}")
    for line in lines:
        for sentence in SENTENCE_END.split(line):
            if pattern.search(sentence):
                print(f"- {sentence.strip()}")
    return hits


def main() -> int:
    root = Path(sys.argv[1]).resolve() if len(sys.argv) > 1 else HERE.parents[1]
    lines = (root / CONCEPT).read_text(encoding="utf-8").splitlines()
    failures = []

    if report_word("fynd", WORD, lines):
        failures.append("ordet fynd står kvar")
    if report_word("avvikelse", DEVIATION, lines):
        failures.append("ordet avvikelse står i filen")

    golden = GOLDEN.read_text(encoding="utf-8").splitlines()
    actual = front_matter(lines)
    differences = [
        f"- rad {number}: golden {old!r}, filen {new!r}"
        for number, (old, new) in enumerate(zip(golden, actual), start=1)
        if old != new
    ]
    if len(golden) != len(actual):
        differences.append(f"- golden har {len(golden)} rader, filen {len(actual)}")
    definition = next(line for line in actual if line.startswith("definition: "))
    expected_body = "**Definition:** " + definition.removeprefix("definition: ").strip('"')
    if expected_body not in lines:
        differences.append(f"- raden {expected_body!r} står inte i filen")
    if differences:
        print("Definitionen och front matter mot golden: skillnader")
        print("\n".join(differences))
        failures.append("front matter eller definitionen är ändrad")
    else:
        print("Definitionen och front matter mot golden: oförändrad")

    if failures:
        print("FALLER: " + "; ".join(failures))
        return 1
    print("HÅLLER: ingen träff på fynd eller avvikelse, och definitionen är oförändrad")
    return 0


if __name__ == "__main__":
    sys.exit(main())
