"""Proof for issue #376: the names of OMG's standards are written as OMG's trademark rules require.

Usage: ~/Devbox/interlingua/.venv/bin/python issue-376-omg-namn.py <catalogue to test> <site built from it> <catalogue as it was before the change>

The first folder is the copy under test. The second is what
`interlingua publish <catalogue> <site>` wrote from that copy. The third is the
catalogue at the commit before the change, and is only read to show that no
definition, no approval, no published document and no mapping differs from it.

The interpreter needs PyYAML, which interlingua's own has.
Exit status 0 means every check held, 1 that at least one fell.

Two things the proof does not see. A mapping table's page has the table's file
name in lower case as its heading, "Mappningstabell bpmn", which the program
writes. And the proof does not ask that a name stands before a common noun.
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
# The standards' full names, which the rule against the genitive covers too.
FULL_NAMES = (
    "Unified Modeling Language",
    "Business Motivation Model",
    "Business Process Model and Notation",
    "Case Management Model and Notation",
    "Decision Model and Notation",
    "Semantics of Business Vocabulary and Business Rules",
    "Structured Metrics Metamodel",
    "Value Delivery Modeling Language",
    "Business Architecture Core Metamodel",
    "Shared Data Model and Notation",
)
ALL_NAMES = "|".join([*SIGNS, *WITHOUT_SIGN, *FULL_NAMES])
# A name with a genitive ending, Swedish ("BPMN:s", "BPMNs", "SMM 1.2:s") or
# English ("BPMN's"). A sign, a version number or markup such as "**" or "]]"
# may stand between the name and the ending, and the name may be in lower case.
GENITIVE = re.compile(rf"\b({ALL_NAMES})[®™*_\]`]*(\s+\d[\d.]*)?(:s\b|['’]s\b|s\b)", re.IGNORECASE)
TRADEMARK_LINE = (
    "UML® är ett registrerat varumärke och BMM™, BPMN™, CMMN™, DMN™, SBVR™, SMM™ och VDML™ är varumärken. "
    "De tillhör Object Management Group, Inc."
)
# The history page shows old commit messages, which cannot be changed. It is
# exempt from the check of the sign, not from the check of the line.
PAGES_EXEMPT_FROM_THE_SIGN = {"history/index.html"}
FREE_TEXT_KEYS = {"reason"}

Checks = dict[str, bool]


def texts(root: Path, pattern: str) -> dict[str, str]:
    """Return the text of every file under the root that matches the pattern, by its path from the root."""
    return {str(path.relative_to(root)): path.read_text(encoding="utf-8") for path in sorted(root.glob(pattern))}


def published_documents(root: Path) -> dict[str, str]:
    """Return the start note and the documents the settings publish, by their path from the root."""
    settings = yaml.safe_load((root / "settings.yaml").read_text(encoding="utf-8"))
    return {name: (root / name).read_text(encoding="utf-8") for name in [settings["start_note"], *settings["documents"]]}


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


def genitive_checks(root: Path, notes: list[str]) -> Checks:
    """Check that no name stands in the genitive in the concepts, the published documents or the mapping tables."""
    searched = {**texts(root, "concepts/*.md"), **texts(root, "mapping/*.yaml"), **published_documents(root)}
    found = {name: matches for name, text in searched.items() if (matches := [match.group(0) for match in GENITIVE.finditer(text)])}
    notes += [f"genitive: {name} has {matches[0]}" for name, matches in list(found.items())[:3]]
    count = sum(len(matches) for matches in found.values())
    return {f"no name of a standard stands in the genitive in concepts/, the published documents or mapping/ (found {count})": not found}


def site_checks(site: Path, notes: list[str]) -> Checks:
    """Check the line about the owner and the sign at each name's first occurrence, on every built page."""
    pages = {name: visible_text(page) for name, page in texts(site, "**/*.html").items()}
    without_line = [name for name, text in pages.items() if TRADEMARK_LINE not in text]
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
    notes += [f"no line: {name}" for name in without_line[:3]] + without_sign[:3] + wrong_sign[:3]
    return {
        f"the site has pages ({len(pages)})": bool(pages),
        f"every built page carries the line about Object Management Group (pages without: {len(without_line)})": not without_line,
        f"the first occurrence of each of the eight names carries its sign on every built page but the history (missing: {len(without_sign)})": not without_sign,
        f"no name carries the wrong sign, and BACM and SDMN carry none (wrong: {len(wrong_sign)})": not wrong_sign,
    }


def rule_checks(root: Path) -> Checks:
    """Check that the catalogue's rule file says how the names are written."""
    rules = (root / "CLAUDE.md").read_text(encoding="utf-8")
    return {
        "CLAUDE.md says how the names are written and names Object Management Group, Inc.": "Object Management Group, Inc." in rules
        and "™" in rules
        and "genitiv" in rules
    }


def base_checks(root: Path, base: Path, notes: list[str]) -> Checks:
    """Check that the change left every definition, approval, published document and mapping as the base has it."""
    concepts, base_concepts = texts(root, "concepts/*.md"), texts(base, "concepts/*.md")
    changed_concepts = sorted(name for name in base_concepts if front_matter(concepts.get(name, "")) != front_matter(base_concepts[name]))
    tables, base_tables = texts(root, "mapping/*.yaml"), texts(base, "mapping/*.yaml")
    changed_tables = sorted(
        name for name in base_tables if name not in tables or rows_without_free_text(tables[name]) != rows_without_free_text(base_tables[name])
    )
    documents, base_documents = published_documents(root), published_documents(base)
    changed_documents = sorted(name for name in base_documents if documents.get(name) != base_documents[name])
    notes += [f"front matter differs: {name}" for name in changed_concepts[:3]]
    notes += [f"rows differ: {name}" for name in changed_tables[:3]]
    notes += [f"document differs: {name}" for name in changed_documents[:3]]
    return {
        "no concept was added or removed": set(concepts) == set(base_concepts),
        "no concept's front matter differs from the base, so every definition and approval stands": not changed_concepts,
        "no published document differs from the base, so the approvals of the start note and the documents stand": not changed_documents,
        "no mapping table was added or removed": set(tables) == set(base_tables),
        "no row of a mapping table has another name, mapping or mark of doubt than in the base": not changed_tables,
    }


def main() -> int:
    root, site, base = (Path(argument) for argument in sys.argv[1:4])
    notes: list[str] = []
    checks = {**genitive_checks(root, notes), **site_checks(site, notes), **rule_checks(root), **base_checks(root, base, notes)}
    for name, held in checks.items():
        print(("held  " if held else "FELL  ") + name)
    for note in notes:
        print("      " + note)
    return 0 if all(checks.values()) else 1


if __name__ == "__main__":
    sys.exit(main())
