"""Proof for issue #372: nothing from ArchiMate or TOGAF is reproduced in the catalogue.

Usage: python3 issue-372-archimate-bort.py <catalogue to test> <catalogue as it was before the change>

The first folder is the copy under test. The second is the catalogue at the
commit before the change, and is only read to show that no definition, no
approval and no row of the other mapping tables differs from it.
Exit status 0 means every check held, 1 that at least one fell.
"""

import re
import sys
from pathlib import Path

NAMES = re.compile(r"archimate|togaf|open group", re.IGNORECASE)
# A drawing carries its picture as one long run of encoded letters. Such a run
# is not text a reader sees, and three letters in it may spell a name by chance.
ENCODED_RUN = re.compile(r"[A-Za-z0-9+/=%]{80,}")
# The name with a genitive ending ("ArchiMates", "ArchiMate:s",
# "ArchiMate 3.2:s") or joined to another word with a hyphen, with or without
# the sign ® between the name and the ending.
GENITIVE_OR_HYPHEN = re.compile(r"ArchiMate®?(s\b|:s|-|\s+\d[\d.]*:s)")
TRADEMARK_LINE = "ArchiMate är ett registrerat varumärke som tillhör The Open Group."
PAGES_WITH_THE_NAME = {"C-039 Metamodell.md", "C-212 Notation.md"}
ROOT_FILES = ("README.md", "CONTEXT.md", "CLAUDE.md")


def readable(path: Path) -> str:
    """Return the text of a file a reader sees, with encoded picture data cut out."""
    text = path.read_text(encoding="utf-8")
    return ENCODED_RUN.sub("", text) if path.suffix == ".svg" else text


def files_naming(root: Path) -> set[str]:
    """Return every file in the searched places whose readable text names one of the three."""
    found = set()
    for folder in ("concepts", "mapping", "layout"):
        for path in sorted((root / folder).rglob("*")):
            if path.is_file() and NAMES.search(readable(path)):
                found.add(str(path.relative_to(root)))
    for name in ROOT_FILES:
        if NAMES.search(readable(root / name)):
            found.add(name)
    return found


def body(text: str) -> str:
    """Return a concept file's text after its front matter."""
    return text.split("\n---\n", 1)[1]


def front_matter(text: str) -> str:
    """Return a concept file's front matter, where the definition and the approval stand."""
    return text.split("\n---\n", 1)[0]


def section(text: str, heading: str) -> str:
    """Return the text under one second-level heading of a concept file."""
    parts = re.split(r"^## (.+)$", body(text), flags=re.MULTILINE)
    sections = {parts[i].strip(): parts[i + 1] for i in range(1, len(parts), 2)}
    return sections.get(heading, "")


def rows(text: str) -> list[str]:
    """Return a mapping table's lines that are not comments."""
    return [line for line in text.splitlines() if not line.lstrip().startswith("#")]


def main() -> int:
    root, base = Path(sys.argv[1]), Path(sys.argv[2])
    concepts = {path.name: path.read_text(encoding="utf-8") for path in sorted((root / "concepts").glob("*.md"))}
    base_concepts = {path.name: path.read_text(encoding="utf-8") for path in sorted((base / "concepts").glob("*.md"))}
    naming = files_naming(root)
    allowed = {f"concepts/{name}" for name in PAGES_WITH_THE_NAME} | {"CLAUDE.md"}

    other_tables = sorted(path.name for path in (base / "mapping").glob("*.yaml") if path.name != "archimate.yaml")
    changed_rows = [
        name
        for name in other_tables
        if not (root / "mapping" / name).is_file()
        or rows((root / "mapping" / name).read_text(encoding="utf-8"))
        != rows((base / "mapping" / name).read_text(encoding="utf-8"))
    ]
    changed_front_matter = sorted(
        name for name in base_concepts if name not in concepts or front_matter(concepts[name]) != front_matter(base_concepts[name])
    )
    definition_line = re.compile(r"^\*\*Definition:\*\*.*$", re.MULTILINE)
    changed_definition_lines = sorted(
        name
        for name in base_concepts
        if name in concepts and definition_line.findall(concepts[name]) != definition_line.findall(base_concepts[name])
    )
    genitives = sorted(name for name, text in concepts.items() if GENITIVE_OR_HYPHEN.search(body(text)))

    checks = {
        "mapping/archimate.yaml is gone": not (root / "mapping" / "archimate.yaml").exists(),
        "the three names are found only in Metamodell (C-039), Notation (C-212) and CLAUDE.md": naming <= allowed,
        "no concept names TOGAF": not any(re.search("togaf", body(text), re.IGNORECASE) for text in concepts.values()),
        "no concept writes ArchiMate with a genitive or a hyphen": not genitives,
        "no concept's front matter differs from the base, so every definition and approval stands": not changed_front_matter,
        "no concept's definition line differs from the base": not changed_definition_lines,
        "no concept was added or removed": set(concepts) == set(base_concepts),
        "no row of the eleven other mapping tables differs from the base": len(other_tables) == 11 and not changed_rows,
    }
    # The type names the removed table held, read from the base. A page that
    # names ArchiMate must not carry any of them: the name alone is allowed.
    type_names = re.findall(r"^  - name: (.+)$", (base / "mapping" / "archimate.yaml").read_text(encoding="utf-8"), re.MULTILINE)
    for name in sorted(PAGES_WITH_THE_NAME):
        text = body(concepts.get(name, "\n---\n"))
        reproduced = sorted({type_name for type_name in type_names if re.search(rf"\b{re.escape(type_name)}\b", text)})
        checks[f"{name}: no type name from the removed table stands on the page"] = bool(type_names) and not reproduced
        if reproduced:
            print(f"      {name} carries the type name {reproduced[0]}")
        first = re.search(r"ArchiMate", text)
        remark = [line for line in section(concepts.get(name, "\n---\n"), "Anmärkning").splitlines() if line.strip()]
        checks[f"{name}: the first ArchiMate on the page carries ®"] = bool(first) and text[first.end() : first.end() + 1] == "®"
        checks[f"{name}: the remark ends with the line about the trademark"] = bool(remark) and remark[-1] == TRADEMARK_LINE
        checks[f"{name}: The Open Group is named only in the line about the trademark"] = [
            line for line in text.splitlines() if "open group" in line.lower()
        ] == [TRADEMARK_LINE]

    for name, held in checks.items():
        print(("held  " if held else "FELL  ") + name)
    for label, names in (
        ("names one of the three", sorted(naming - allowed)),
        ("genitive or hyphen", genitives),
        ("front matter differs", changed_front_matter),
        ("definition line differs", changed_definition_lines),
        ("rows differ", changed_rows),
    ):
        if names:
            print(f"      {label}: {len(names)} file(s), the first is {names[0]}")
    return 0 if all(checks.values()) else 1


if __name__ == "__main__":
    sys.exit(main())
