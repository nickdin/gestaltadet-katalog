"""Proof for issue #375: the catalogue carries no verbatim text from OMG's specifications.

Usage: python3 issue-375-omg-citat.py <catalogue root> <folder of specification texts>

The second folder holds one .txt file per specification, made with
`pdftotext <specification>.pdf <name>.txt` from the PDF files under
docs/kallor/ej-delbara/. Those files may not be shared, so the proof only runs
where they are on disk.

The proof looks for runs of six or more consecutive words that stand alike in
a catalogue file and in a specification. Three things are taken out of the
catalogue text before the comparison, because they are not quotations: web
addresses, the specifications' titles, and names of four words or more that a
mapping table carries in a `name:` row (BMM and SBVR name their relationships
with whole clauses). A run listed in OTHER_SOURCES is printed and not counted. Exit status 0 means no run was found, 1 that one was.
"""

import pathlib
import re
import subprocess
import sys

RUN = 6
TITLES = [
    "Business Architecture Core Metamodel",
    "Business Motivation Model",
    "Business Process Model and Notation",
    "Case Management Model and Notation",
    "Decision Model and Notation",
    "Semantics of Business Vocabulary and Business Rules",
    "Shared Data Model and Notation",
    "Structured Metrics Metamodel",
    "Unified Modeling Language",
    "Value Delivery Modeling Language",
]
SKIPPED = ("docs/acceptance-shots/", "docs/kallor/")
# Runs that are not OMG text: each stands inside a quotation from another named
# source and happens to share six everyday words with a specification.
OTHER_SOURCES = {
    ("docs/research/informationsklassning-var-klassen-sitter.md", "the values of a set of"): (
        "quotation from the Article 29 Working Party's opinion 05/2014 (WP216)"
    ),
}
BREAK = " 0 "  # a digit is never part of a word, so it ends a run


def words(text: str) -> list[str]:
    """Return the text as lower-case words and numbers; punctuation is dropped."""
    return re.findall(r"[a-zåäöé]+|[0-9]+", text.lower())


def is_word(token: str) -> bool:
    return token.isalpha()


def long_names(root: pathlib.Path) -> list[str]:
    """Return the mapping tables' names of four words or more, longest first."""
    names = set()
    for table in sorted((root / "mapping").glob("*.yaml")):
        for line in table.read_text(encoding="utf-8").splitlines():
            match = re.match(r"\s*- name:\s*(.+?)\s*$", line)
            if match and len(match.group(1).split()) >= 4:
                names.add(match.group(1).strip("'\""))
    return sorted(names, key=len, reverse=True)


def without_names(text: str, phrases: list[str]) -> str:
    """Replace web addresses and each phrase with a break, whatever the letter case."""
    text = re.sub(r"https?://\S+", BREAK, text)
    for phrase in phrases:
        pattern = r"\s+".join(re.escape(part) for part in phrase.split())
        text = re.sub(pattern, BREAK, text, flags=re.IGNORECASE)
    return text


def shingles(tokens: list[str]) -> set[tuple[str, ...]]:
    return {
        tuple(tokens[i : i + RUN])
        for i in range(len(tokens) - RUN + 1)
        if all(is_word(token) for token in tokens[i : i + RUN])
    }


def runs(tokens: list[str], known: set[tuple[str, ...]]) -> list[str]:
    """Return each longest stretch of the tokens whose every six-word window is known."""
    found, i = [], 0
    while i <= len(tokens) - RUN:
        if tuple(tokens[i : i + RUN]) in known:
            j = i
            while tuple(tokens[j + 1 : j + 1 + RUN]) in known:
                j += 1
            found.append(" ".join(tokens[i : j + RUN]))
            i = j + RUN
        else:
            i += 1
    return found


def main() -> int:
    root, spec_folder = pathlib.Path(sys.argv[1]), pathlib.Path(sys.argv[2])
    specs = {
        path.stem: shingles([t for t in words(path.read_text(encoding="utf-8", errors="replace")) if is_word(t)])
        for path in sorted(spec_folder.glob("*.txt"))
    }
    if not specs:
        print(f"FELL  no specification text in {spec_folder}")
        return 1
    phrases = TITLES + long_names(root)
    listed = subprocess.run(
        ["git", "-C", str(root), "ls-files", "-z", "*.md", "*.yaml"], capture_output=True, text=True, check=True
    ).stdout.split("\0")
    files = [name for name in listed if name and not name.startswith(SKIPPED)]
    fell = 0
    for name in files:
        tokens = words(without_names((root / name).read_text(encoding="utf-8"), phrases))
        for spec, known in specs.items():
            for run in runs(tokens, known):
                if (name, run) in OTHER_SOURCES:
                    print(f"held  {name} | {spec} | {run} | {OTHER_SOURCES[(name, run)]}")
                    continue
                fell += 1
                print(f"FELL  {name} | {spec} | {run}")
    print(f"{len(files)} files read against {len(specs)} specifications: {fell} runs of {RUN} words or more")
    return 1 if fell else 0


if __name__ == "__main__":
    sys.exit(main())
