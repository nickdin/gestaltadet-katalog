"""Proof for issue #230: the concepts that are no types are sorted into subject groups, and the perspectives stand in the settled order.

Usage: python3 docs/acceptance-shots/issue-230-sortering.py <catalogue to test>

The proof builds the site from the catalogue with `interlingua publish` into a
temporary folder and reads the built register page, `files/index.html`, and the
built start page, `index.html`. It never reads the sorting note itself: the
sorting it expects is written out below, copied from the comment of
27 November 2026 on the issue, so a note that says something else falls.

It prints the groups as the register page shows them, and then checks:

- how many concepts stand under "Övriga begrepp";
- that every subject group has the sub-groups and the concepts the comment
  gives it, in the comment's order, each concept in one place only;
- that the six perspectives stand in the order strategy, business,
  information, application, technology, experience;
- that the groups Aspekter and Datakategorier open with Aspekt (C-004) and
  Datakategori (C-201);
- that the start page lists the same groups in the same order.

Exit status 0 means every check held, 1 that at least one fell.
"""

import re
import subprocess
import sys
import tempfile
from pathlib import Path

INTERLINGUA = Path.home() / "Devbox/interlingua/.venv/bin/interlingua"

# The order of the perspectives, from the comment of 1 December 2026.
PERSPECTIVES = ["C-108", "C-109", "C-066", "C-110", "C-111", "C-144"]

# The sorting of 27 November 2026. A group without sub-groups has the one key "".
# Two concepts of the comment are left out, because each has become a type that
# can be drawn since, and a type stays in its perspective's group:
# Informationsområde (C-198), under Informationens delar in the comment, and
# Leverabel (C-171), under Förändring in the comment. BECAME_TYPES checks them.
SORTING = {
    "Styrning": {
        "Grunden": "C-002 C-001 C-003 C-015 C-149 C-188",
        "Styrformer": "C-005 C-006 C-042 C-043 C-215 C-044 C-045 C-046 C-047 C-049 C-050",
        "Mandat och ansvar": "C-189 C-209 C-117 C-214 C-210 C-207 C-121 C-123",
        "Mål och omvärld": "C-170 C-169 C-187 C-186 C-029 C-030",
        "Val och följder": "C-025 C-027 C-026 C-028 C-213 C-023 C-024",
        "Livskraft": "C-216 C-217 C-218 C-219 C-220 C-211",
    },
    "Arkitekturarbete": {
        "Arkitekturen": "C-031 C-032 C-034 C-033",
        "Beskrivningen": "C-035 C-057 C-054 C-056 C-041 C-052 C-036 C-037 C-038 C-053 C-106",
        "Språket": "C-039 C-212",
        "Arbetet": "C-107 C-105 C-116",
    },
    "Gemensamma överbegrepp": {
        "Beteende": "C-157 C-179 C-180 C-070 C-077 C-126 C-078 C-083",
        "Det som utför och möter": "C-075 C-076 C-082 C-122",
    },
    "Verksamhet": {
        "Produkter och resultat": "C-119 C-118 C-174 C-173 C-191 C-181",
        "Arbetssätt och kunnande": "C-196 C-124 C-150 C-125",
    },
    "Informationshantering": {
        "Informationens delar": "C-161 C-197 C-162",
        "Behandling och dataskydd": "C-168 C-163 C-164",
        "Arkiv och offentlighet": "C-199 C-200",
        "Skydd": "C-166",
    },
    "Värde": {"": "C-192 C-194 C-193"},
    "Förändring": {"": "C-013 C-172"},
}
OPENED_BY = {"Aspekter": "C-004", "Datakategorier": "C-201"}
BECAME_TYPES = {"C-198": "Informationsperspektiv", "C-171": "Förändringsperspektiv"}

Group = dict[str, list[str]]


def plain(markup: str) -> str:
    """Return the text of a piece of markup, without the boxes that explain a term."""
    markup = re.sub(r'<span class="term-box".*?</span></span>', "", markup, flags=re.S)
    return re.sub(r"\s+", " ", re.sub(r"<[^>]+>", "", markup)).strip()


def read_register(page: str) -> tuple[dict[str, Group], dict[str, str]]:
    """Return each group of the register page with its sub-groups and their concept ids, and the concept each group opens with.

    A concept that stands straight under the group's heading is under the sub-group "".
    """
    main = page[page.index("<main>") : page.index("</main>")]
    groups: dict[str, Group] = {}
    openers: dict[str, str] = {}
    group = sub = None
    pieces = re.finditer(r"<(h2|h3)[^>]*>(.*?)</\1>|<li>(.*?)</li>|<p>(<a [^>]*>.*?</a>)</p>", main, flags=re.S)
    for piece in pieces:
        tag, heading, item, opener = piece.groups()
        if tag == "h2":
            group, sub = plain(heading), ""
            groups[group] = {}
        elif tag == "h3" and group is not None:
            sub = plain(heading)
        elif group is not None:
            found = re.search(r"<small>(C-\d+)</small>", item or opener)
            if not found:
                continue
            if opener:
                openers[group] = found.group(1)
            else:
                groups[group].setdefault(sub, []).append(found.group(1))
    return groups, openers


def main() -> int:
    catalogue = Path(sys.argv[1]).resolve()
    with tempfile.TemporaryDirectory() as site:
        subprocess.run([str(INTERLINGUA), "publish", str(catalogue), site], check=True, capture_output=True)
        register = (Path(site) / "files/index.html").read_text(encoding="utf-8")
        start = (Path(site) / "index.html").read_text(encoding="utf-8")
    terms = dict(re.findall(r">([^<>]+) <small>(C-\d+)</small>", register))
    terms = {concept: term for term, concept in terms.items()}
    groups, openers = read_register(register)
    concept_groups = {name: subs for name, subs in groups.items() if name not in ("Mappningstabeller", "Dokument")}

    print("Grupperna på sidan Register, i sidans ordning:")
    for name, subs in concept_groups.items():
        count = sum(len(ids) for ids in subs.values())
        opener = f", öppnar med {terms[openers[name]]} ({openers[name]})" if name in openers else ""
        print(f"{name} ({count}){opener}")
        if name in SORTING or name == "Övriga begrepp":
            for sub, ids in subs.items():
                listed = ", ".join(f"{terms[c]} ({c})" for c in ids)
                print(f"  {sub + ': ' if sub else ''}{listed}")
    print()

    checks: list[tuple[bool, str]] = []
    other = [c for ids in groups.get("Övriga begrepp", {}).values() for c in ids]
    print(f"Begrepp under Övriga begrepp: {len(other)}")

    for name, expected_subs in SORTING.items():
        expected = {sub: ids.split() for sub, ids in expected_subs.items()}
        actual = groups.get(name)
        if actual is None:
            checks.append((False, f"gruppen {name} finns på sidan"))
            continue
        for sub, ids in expected.items():
            label = f"{name} / {sub}" if sub else name
            got = actual.get(sub, [])
            detail = ""
            if got != ids:
                missing = [f"{terms.get(c, '?')} ({c})" for c in ids if c not in got]
                extra = [f"{terms.get(c, '?')} ({c})" for c in got if c not in ids]
                detail = f": saknas {missing}, står där utan att höra dit {extra}" if missing or extra else ": annan ordning"
            checks.append((got == ids, f"{label} har sina {len(ids)} begrepp i kommentarens ordning{detail}"))
        unexpected = [sub for sub in actual if sub not in expected]
        checks.append((not unexpected, f"{name} har inga andra underrubriker än kommentarens{': ' + str(unexpected) if unexpected else ''}"))

    subject_order = [name for name in groups if name in SORTING]
    checks.append((subject_order == list(SORTING), f"ämnesgrupperna står i kommentarens ordning: {', '.join(subject_order) or 'inga'}"))

    placed = [c for subs in concept_groups.values() for ids in subs.values() for c in ids]
    twice = sorted({f"{terms[c]} ({c})" for c in placed if placed.count(c) > 1})
    checks.append((not twice, f"inget begrepp står på två ställen{': ' + str(twice) if twice else ''}"))
    sorted_ids = {c for subs in SORTING.values() for ids in subs.values() for c in ids.split()}
    still_other = sorted(f"{terms[c]} ({c})" for c in other if c in sorted_ids)
    checks.append((not still_other, f"inget sorterat begrepp står kvar under Övriga begrepp (kvar: {len(still_other)})"))

    for concept, perspective in BECAME_TYPES.items():
        home = [name for name, subs in concept_groups.items() if any(concept in ids for ids in subs.values())]
        checks.append((home == [perspective], f"{terms[concept]} ({concept}) står bara under {perspective}: {home}"))

    perspective_order = re.findall(r'<h2 id="perspective-(C-\d+)"', register)
    listed = ", ".join(f"{terms[c]} ({c})" for c in perspective_order)
    print(f"Perspektivens ordning: {listed}")
    checks.append((perspective_order[: len(PERSPECTIVES)] == PERSPECTIVES, "de sex perspektiven står först i ordningen strategi, verksamhet, information, applikation, teknik, upplevelse"))

    for name, concept in OPENED_BY.items():
        checks.append((openers.get(name) == concept, f"gruppen {name} öppnar med begreppet {concept}"))

    start_groups = [plain(link) for link in re.findall(r'<li><a href="files/index\.html#[^"]*">(.*?)</a></li>', start)]
    checks.append((start_groups == list(concept_groups), f"startsidan räknar upp samma {len(concept_groups)} grupper i samma ordning som sidan Register (startsidan har {len(start_groups)})"))

    print()
    for held, text in checks:
        print(f"{'håller' if held else 'FALLER'}  {text}")
    fell = sum(not held for held, _ in checks)
    print(f"\n{len(checks) - fell} av {len(checks)} kontroller håller")
    return 1 if fell else 0


if __name__ == "__main__":
    sys.exit(main())
