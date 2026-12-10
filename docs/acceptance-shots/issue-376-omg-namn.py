"""Proof for issue #376: the names of OMG's standards are written as OMG's trademark rules require.

Usage: python issue-376-omg-namn.py <catalogue to test> <site built from it> <catalogue as it was before the change>

The first folder is the copy under test. The second is what
`interlingua publish <catalogue> <site>` wrote from that copy. The third is the
catalogue at the commit before the change, and is only read to show that no
definition, no approval and no mapping differs from it.

Run it with an interpreter that has PyYAML, such as interlingua's own:
~/Devbox/interlingua/.venv/bin/python.
Exit status 0 means every check held, 1 that at least one fell.
"""

import html
import re
import sys
from pathlib import Path

import yaml

# The sign each name carries in OMG's list of trademarks. BACM and SDMN are not
# in the list and carry no sign, but the rule against the genitive covers them.
SIGNS = {"UML": "®", "BMM": "™", "BPMN": "™", "CMMN": "™", "DMN": "™", "SBVR": "™", "SMM": "™", "VDML": "™"}
WITHOUT_SIGN = ("BACM", "SDMN")
ALL_NAMES = "|".join([*SIGNS, *WITHOUT_SIGN])
# The name with a genitive ending, Swedish ("BPMN:s", "BPMNs", "SMM 1.2:s") or
# English ("BPMN's"), with or without a sign between the name and the ending.
GENITIVE = re.compile(rf"\b({ALL_NAMES})[®™]?(\s+\d[\d.]*)?(:s\b|['’]s\b|s\b)")
TRADEMARK_LINE = (
    "UML® är ett registrerat varumärke och BMM™, BPMN™, CMMN™, DMN™, SBVR™, SMM™ och VDML™ är varumärken. "
    "De tillhör Object Management Group, Inc."
)
# The history page shows old commit messages, which cannot be changed. It is
# exempt from the check of the sign, not from the check of the line.
PAGES_EXEMPT_FROM_THE_SIGN = {"history/index.html"}
FREE_TEXT_KEYS = {"reason"}


def searched_texts(root: Path) -> dict[str, str]:
    """Return the files the rule against the genitive covers: concepts, published documents and mapping tables."""
    settings = yaml.safe_load((root / "settings.yaml").read_text(encoding="utf-8"))
    paths = [*sorted((root / "concepts").glob("*.md")), *sorted((root / "mapping").glob("*.yaml"))]
    paths += [root / name for name in [settings["start_note"], *settings["documents"]]]
    return {str(path.relative_to(root)): path.read_text(encoding="utf-8") for path in paths}


def visible_text(page: str) -> str:
    """Return the text a reader sees in the body of a built page."""
    body = page.split("<body", 1)[-1]
    body = re.sub(r"<(script|style)\b.*?</\1>", " ", body, flags=re.DOTALL)
    return html.unescape(re.sub(r"\s+", " ", re.sub(r"<[^>]+>", " ", body)))


def front_matter(text: str) -> str:
    """Return a concept file's front matter, where the definition and the approval stand."""
    return text.split("\n---\n", 1)[0]


def rows_without_free_text(text: str) -> object:
    """Return a mapping table's rows with their free text taken out: names, mappings and marks of doubt remain."""
    table = yaml.safe_load(text)
    return {
        part: [{key: value for key, value in row.items() if key not in FREE_TEXT_KEYS} for row in rows]
        for part, rows in table.items()
    }


def main() -> int:
    root, site, base = (Path(argument) for argument in sys.argv[1:4])
    checks: dict[str, bool] = {}
    notes: list[str] = []

    genitives = {
        name: found
        for name, text in searched_texts(root).items()
        if (found := [match.group(0) for match in GENITIVE.finditer(text)])
    }
    count = sum(len(found) for found in genitives.values())
    checks[f"none of the ten names stands in the genitive in concepts/, the published documents or mapping/ (found {count})"] = not genitives
    for name, found in list(genitives.items())[:3]:
        notes.append(f"genitive: {name} has {found[0]}")

    pages = {str(path.relative_to(site)): visible_text(path.read_text(encoding="utf-8")) for path in sorted(site.rglob("*.html"))}
    without_line = sorted(name for name, text in pages.items() if TRADEMARK_LINE not in text)
    without_sign, wrong_sign = [], []
    for name, text in pages.items():
        for trademark, sign in SIGNS.items():
            other = "™" if sign == "®" else "®"
            if re.search(rf"\b{trademark}{other}", text):
                wrong_sign.append(f"{name} writes {trademark}{other}")
            first = re.search(rf"\b{trademark}\b", text)
            if first and name not in PAGES_EXEMPT_FROM_THE_SIGN and text[first.end() : first.end() + 1] != sign:
                without_sign.append(f"{name}: the first {trademark} has no {sign}")
        if re.search(rf"\b({'|'.join(WITHOUT_SIGN)})[®™]", text):
            wrong_sign.append(f"{name} gives BACM or SDMN a sign")
    checks[f"the site has pages ({len(pages)})"] = bool(pages)
    checks[f"every built page carries the line about Object Management Group (pages without: {len(without_line)})"] = not without_line
    checks[
        f"the first occurrence of each of the eight names carries its sign on every built page but the history (missing: {len(without_sign)})"
    ] = not without_sign
    checks[f"no name carries the wrong sign, and BACM and SDMN carry none (wrong: {len(wrong_sign)})"] = not wrong_sign
    notes += [f"no line: {name}" for name in without_line[:3]] + without_sign[:3] + wrong_sign[:3]

    rules = (root / "CLAUDE.md").read_text(encoding="utf-8")
    checks["CLAUDE.md says how the names are written and names Object Management Group, Inc."] = (
        "Object Management Group, Inc." in rules and "™" in rules and "genitiv" in rules
    )

    concepts = {path.name: path.read_text(encoding="utf-8") for path in (root / "concepts").glob("*.md")}
    base_concepts = {path.name: path.read_text(encoding="utf-8") for path in (base / "concepts").glob("*.md")}
    changed = sorted(name for name in base_concepts if front_matter(concepts.get(name, "")) != front_matter(base_concepts[name]))
    checks["no concept was added or removed"] = set(concepts) == set(base_concepts)
    checks["no concept's front matter differs from the base, so every definition and approval stands"] = not changed
    notes += [f"front matter differs: {name}" for name in changed[:3]]

    tables = {path.name: path.read_text(encoding="utf-8") for path in (root / "mapping").glob("*.yaml")}
    base_tables = {path.name: path.read_text(encoding="utf-8") for path in (base / "mapping").glob("*.yaml")}
    changed_tables = sorted(
        name for name in base_tables if name not in tables or rows_without_free_text(tables[name]) != rows_without_free_text(base_tables[name])
    )
    checks["no mapping table was added or removed"] = set(tables) == set(base_tables)
    checks["no row of a mapping table has another name, mapping or mark of doubt than in the base"] = not changed_tables
    notes += [f"rows differ: {name}" for name in changed_tables[:3]]

    for name, held in checks.items():
        print(("held  " if held else "FELL  ") + name)
    for note in notes:
        print("      " + note)
    return 0 if all(checks.values()) else 1


if __name__ == "__main__":
    sys.exit(main())
