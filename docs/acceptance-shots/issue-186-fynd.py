"""Prov för ärende #186: Team (C-123) använder inte ordet fynd, och definitionen är oförändrad.

Körs från lagrets rot: python3 docs/acceptance-shots/issue-186-fynd.py [rot]

Utan argument läser provet lagret som skriptet ligger i. Med en mapp som argument läser det den mappens
concepts/C-123 Team.md, så att samma skript kan köras mot en kopia av basen.

Provet gör fyra saker:

1. Det räknar varje ord som börjar på bokstäverna fynd, med stor eller liten bokstav, i hela filen och skriver ut
   meningarna. Fynd, fyndet och fynden räknas, och det gör också varje annat ord med den början, som fyndig.
   Ett ord som slutar på fynd, som arkivfynd, räknas inte. Beslut 54 säger att fynd inte är något begrepp.
   En träff fäller provet.
2. Det räknar på samma sätt varje ord som börjar på bokstäverna avvikelse och skriver ut meningarna.
   Avvikelse (C-213) är rätt ord bara där en organisation har fastställt en princip, och anmärkningen till
   Team (C-123) nämner ingen sådan. En träff fäller därför provet: då har ordet fynd bara bytts mot ett annat begrepp.
3. Det kontrollerar att anmärkningen fortfarande säger det som de två meningarna med ordet fynd sade.
   Texten under rubriken Anmärkning ska ha orden arbetssättet och tiden, som är det de två ägarna äger,
   och länken [[C-210 Ram]]. Orden söks i texten som läsaren möter, inte i länkarnas adresser.
   Saknas något av de tre faller provet. Då har meningarna strukits, inte skrivits om.
4. Det jämför definitionen med docs/acceptance-shots/issue-186-golden.txt, som sparades från basen 7b489c9
   före ändringen. Fem nycklar i filens huvud jämförs var för sig: id, term, terms, definition och generic.
   Raden **Definition:** jämförs med definitionen i golden. Varje skillnad fäller provet.
   Nyckeln authorship jämförs inte, och inte heller någon annan nyckel som golden saknar.
   Ett godkännande skrivs under authorship och ändrar ingen definition.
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

LINK = re.compile(r"\[\[[^\]|]*(?:\|([^\]]*))?\]\]")
REMARK_HEADING = "## Anmärkning"
REMARK_MUST_HAVE = [
    ("ordet arbetssättet", re.compile(r"\barbetssättet\b")),
    ("ordet tiden", re.compile(r"\btiden\b")),
    ("länken [[C-210 Ram]]", re.compile(re.escape("[[C-210 Ram]]"))),
]

KEYS = ["id", "term", "terms", "definition", "generic"]
TOP_LEVEL_KEY = re.compile(r"^([^\s:#-][^:]*):")


def front_matter(lines: list[str]) -> list[str]:
    """Return the lines between the two --- lines that open a file."""
    if not lines or lines[0] != "---":
        raise ValueError("filen börjar inte med front matter")
    end = lines.index("---", 1)
    return lines[1:end]


def blocks(head: list[str]) -> dict[str, list[str]]:
    """Split a front matter into its top-level keys, each with its own line and the indented lines under it."""
    found: dict[str, list[str]] = {}
    current = None
    for line in head:
        key = TOP_LEVEL_KEY.match(line)
        if key:
            current = found.setdefault(key.group(1), [])
        if current is not None:
            current.append(line)
    return found


def scalar(block: list[str]) -> str:
    """Return the value of a one-line key, without the quotes YAML allows around it."""
    value = block[0].split(":", 1)[1].strip()
    if len(value) >= 2 and value[0] == value[-1] and value[0] in "\"'":
        value = value[1:-1]
    return value


def report_word(label: str, pattern: re.Pattern[str], lines: list[str]) -> int:
    """Print the hits on a word and the sentences that carry it; return the number of hits."""
    hits = sum(len(pattern.findall(line)) for line in lines)
    print(f"Träffar på ord som börjar på {label} i {CONCEPT}: {hits}")
    for line in lines:
        for sentence in SENTENCE_END.split(line):
            if pattern.search(sentence):
                print(f"- {sentence.strip()}")
    return hits


def remark(lines: list[str]) -> str:
    """Return the text under the remark heading, up to the next heading of the same level."""
    if REMARK_HEADING not in lines:
        return ""
    start = lines.index(REMARK_HEADING) + 1
    end = next((n for n in range(start, len(lines)) if lines[n].startswith("## ")), len(lines))
    return "\n".join(lines[start:end])


def missing_in_remark(lines: list[str]) -> list[str]:
    """Print what the remark must still hold and return the labels of what it lacks."""
    text = remark(lines)
    # The words are sought in what the reader meets: a link counts by its shown words, never by its address,
    # since the address of the link to beslut 56 holds the word tiden.
    shown = LINK.sub(lambda link: link.group(1) or "", text)
    missing = [
        label
        for label, pattern in REMARK_MUST_HAVE
        if not pattern.search(text if label.startswith("länken") else shown)
    ]
    held = len(REMARK_MUST_HAVE) - len(missing)
    print(f"Anmärkningen har orden arbetssättet och tiden och länken [[C-210 Ram]]: {held} av {len(REMARK_MUST_HAVE)}")
    for label in missing:
        print(f"- anmärkningen saknar {label}")
    return missing


def definition_differences(lines: list[str]) -> list[str]:
    """Compare the five keys and the **Definition:** line with the golden; return one line per difference."""
    golden = blocks(front_matter(GOLDEN.read_text(encoding="utf-8").splitlines()))
    actual = blocks(front_matter(lines))
    differences = []
    for key in KEYS:
        if key not in actual:
            differences.append(f"- nyckeln {key} saknas i filens huvud")
        elif golden[key] != actual[key]:
            differences.append(f"- {key}: golden {golden[key]!r}, filen {actual[key]!r}")
    expected_body = "**Definition:** " + scalar(golden["definition"])
    body = [line for line in lines if line.startswith("**Definition:**")]
    if body != [expected_body]:
        differences.append(f"- raden **Definition:**: golden {[expected_body]!r}, filen {body!r}")
    return differences


def main() -> int:
    root = Path(sys.argv[1]).resolve() if len(sys.argv) > 1 else HERE.parents[1]
    lines = (root / CONCEPT).read_text(encoding="utf-8").splitlines()
    failures = []

    if report_word("fynd", WORD, lines):
        failures.append("ett ord som börjar på fynd står kvar")
    if report_word("avvikelse", DEVIATION, lines):
        failures.append("ett ord som börjar på avvikelse står i filen")

    if missing_in_remark(lines):
        failures.append("anmärkningen säger inte längre vem som äger arbetssättet och tiden, eller nämner inte Ram (C-210)")

    differences = definition_differences(lines)
    if differences:
        print("Definitionen mot golden (id, term, terms, definition, generic och raden **Definition:**): skillnader")
        print("\n".join(differences))
        failures.append("definitionen är ändrad")
    else:
        print("Definitionen mot golden (id, term, terms, definition, generic och raden **Definition:**): oförändrad")

    if failures:
        print("FALLER: " + "; ".join(failures))
        return 1
    print(
        "HÅLLER: inget ord börjar på fynd eller avvikelse, anmärkningen har de två ägarna och Ram (C-210), "
        "och definitionen är oförändrad"
    )
    return 0


if __name__ == "__main__":
    sys.exit(main())
