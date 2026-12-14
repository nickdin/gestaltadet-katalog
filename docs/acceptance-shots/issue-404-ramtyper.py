"""Prov för ärende #404: fem typer ritas som ram, och varje ram står för den relation typen anger.

Körs från lagrets rot: python3 docs/acceptance-shots/issue-404-ramtyper.py [utcheckning]

Utan argument prövar provet den utcheckning det ligger i. Med ett argument prövar det utcheckningen i den mappen.
Provet har två delar.

Del 1 läser tre källor och jämför dem: begreppen som anger nesting_relation_type, stycket om ramar på sidan
Notationen (docs/notationen.md) och punkten om ramar i beslut 125. Alla tre ska namnge samma fem typer:
Verksamhet (C-007), Verksamhetsdomän (C-008), Lösning (C-055), Informationsområde (C-198) och Portfölj (C-011).
Begreppen ska ange består av (C-062) för Verksamhet, Verksamhetsdomän och Informationsområde, och aggregerar (C-100)
för Lösning och Portfölj. Plattform (C-072) och Informationsobjekt (C-060) ska inte finnas med i någon källa.

Del 2 klonar utcheckningen till en tillfällig mapp och rör aldrig lagret självt. I klonen importerar provet en
ritning med interlinguas kommando import drawio. Ritningen har fem ramar, och ingen av dem bär en egen märkning:
verksamheten Myndigheten för föreningsstöd runt domänen Bidragsgivning, domänen runt lösningen
Ansökningshandläggningen, lösningen runt applikationen Ärendesystemet, portföljen Myndighetens portfölj runt
initiativet Automatisk beräkning, och informationsobjektet Föreningsinformation runt informationsobjektet Förening.
Provet skriver ut relationerna som importen skrev och jämför dem med de fem som väntas.

Faller någon del slutar provet med slutkod 1 och raden FALLER. Klonen bär bara det som är committat.
"""

import re
import subprocess
import sys
import tempfile
from pathlib import Path

INTERLINGUA = Path.home() / "Devbox" / "interlingua" / ".venv" / "bin" / "interlingua"

BUSINESS_DOMAIN = "C-008"
COMPOSED_OF = "C-062"
AGGREGATES = "C-100"
FRAME_TYPES = {
    "C-007": "composed_of",
    "C-008": "composed_of",
    "C-011": "aggregates",
    "C-055": "aggregates",
    "C-198": "composed_of",
}
TYPE_KINDS = ("element-type", "architecture-object-type")
NOTATION_PAGE = "docs/notationen.md"
NOTATION_PASSAGE = "typer rymmer andra element:"
DECISION_GLOB = "0125-*.md"
DECISION_PASSAGE = "- **En typ som rymmer annat ritas som en ram runt innehållet.**"

BUSINESS = "Myndigheten för föreningsstöd"
DOMAIN = "Bidragsgivning"
SOLUTION = "Ansökningshandläggningen"
APPLICATION = "Ärendesystemet"
PORTFOLIO = "Myndighetens portfölj"
INITIATIVE = "Automatisk beräkning"
OBJECT_FRAME = "Föreningsinformation"
OBJECT_INNER = "Förening"
EXPECTED = [
    (BUSINESS, COMPOSED_OF, DOMAIN),
    (DOMAIN, COMPOSED_OF, SOLUTION),
    (SOLUTION, AGGREGATES, APPLICATION),
    (PORTFOLIO, AGGREGATES, INITIATIVE),
    (OBJECT_FRAME, AGGREGATES, OBJECT_INNER),
]


def shape(identity: str, label: str, kind: str, parent: str, x: int, y: int, width: int, height: int) -> str:
    """En ruta eller ram i ritningen: bara namn och typ, ingen egen märkning av relationen."""
    return (
        f'<object id="{identity}" label="{label}" type="{kind}"><mxCell vertex="1" parent="{parent}">'
        f'<mxGeometry x="{x}" y="{y}" width="{width}" height="{height}" as="geometry"/></mxCell></object>'
    )


DRAWING = (
    '<mxfile host="prov"><diagram id="p1" name="Sida-1"><mxGraphModel><root><mxCell id="0"/><mxCell id="1" parent="0"/>'
    + shape("n1", BUSINESS, "Verksamhet", "1", 40, 40, 520, 400)
    + shape("n2", DOMAIN, "Verksamhetsdomän", "n1", 40, 60, 440, 300)
    + shape("n3", SOLUTION, "Lösning", "n2", 40, 60, 360, 200)
    + shape("n4", APPLICATION, "Applikation", "n3", 40, 60, 160, 60)
    + shape("n5", PORTFOLIO, "Portfölj", "1", 600, 40, 240, 160)
    + shape("n6", INITIATIVE, "Initiativ", "n5", 40, 60, 160, 60)
    + shape("n7", OBJECT_FRAME, "Informationsobjekt", "1", 600, 240, 240, 160)
    + shape("n8", OBJECT_INNER, "Informationsobjekt", "n7", 40, 60, 160, 60)
    + "</root></mxGraphModel></diagram></mxfile>"
)


class StepFailed(Exception):
    """Ett kommando som provet behöver gick inte igenom."""


def run(*command: str, cwd: Path | None = None) -> str:
    """Kör ett kommando och ge det som skrevs ut; ett kommando som faller stoppar provet."""
    result = subprocess.run(command, cwd=cwd, capture_output=True, text=True, check=False)
    if result.returncode != 0:
        raise StepFailed(f"{' '.join(command)}: slutkod {result.returncode}: {result.stderr.strip()}")
    return result.stdout


def commit(store: Path, message: str) -> None:
    """Committa allt i klonen: interlinguas skrivande kommandon vägrar köra med ändringar som inte är committade."""
    run("git", "add", "--all", cwd=store)
    run("git", "-c", "user.name=prov", "-c", "user.email=prov@example.invalid", "commit", "-q", "-m", message, cwd=store)


def new_id(output: str, prefix: str) -> str:
    """Id:t som ett interlinguakommando skrev ut för det det skapade."""
    found = re.search(rf"\b{prefix}-\d+\b", output)
    if not found:
        raise StepFailed(f"kommandot skrev inte ut något {prefix}-id: {output.strip()}")
    return found.group(0)


def front_matter(path: Path) -> dict[str, str]:
    """Nycklarna på översta nivån i en fils front matter, som text."""
    _, block, _ = path.read_text(encoding="utf-8").split("---\n", 2)
    pairs = (line.split(":", 1) for line in block.splitlines() if line and not line.startswith((" ", "-")))
    return {key.strip(): value.strip().strip("'\"") for key, value in pairs}


def link_text(value: str) -> str:
    """Texten i en länk: '[[E-0002 Förening]]' ger 'E-0002 Förening'."""
    return value.replace("[[", "").replace("]]", "")


def concepts(store: Path) -> dict[str, dict[str, str]]:
    """Varje begrepps front matter, efter id."""
    found = {}
    for path in sorted((store / "concepts").glob("C-*.md")):
        fields = front_matter(path)
        found[fields["id"]] = fields
    return found


def named(concept_id: str, catalogue: dict[str, dict[str, str]]) -> str:
    """Ett id skrivet med termen först: 'C-008' ger 'Verksamhetsdomän (C-008)'."""
    return f"{catalogue[concept_id]['term']} ({concept_id})"


def types_in_passage(path: Path, marker: str, catalogue: dict[str, dict[str, str]]) -> set[str]:
    """Typerna som raden med markören namnger: varje id på raden vars begrepp är en typ man kan rita."""
    lines = [line for line in path.read_text(encoding="utf-8").splitlines() if marker in line]
    if len(lines) != 1:
        raise StepFailed(f"{path.name}: raden med '{marker}' finns {len(lines)} gånger, inte en")
    ids = set(re.findall(r"C-\d+", lines[0]))
    return {concept_id for concept_id in ids if catalogue[concept_id].get("kind") in TYPE_KINDS}


def compare_sources(store: Path) -> bool:
    """Del 1: skriv ut vad begreppen, sidan Notationen och beslut 125 säger om ramtyperna, och säg om de stämmer."""
    catalogue = concepts(store)
    declared = {
        concept_id: fields["nesting_relation_type"]
        for concept_id, fields in catalogue.items()
        if "nesting_relation_type" in fields
    }
    page = types_in_passage(store / NOTATION_PAGE, NOTATION_PASSAGE, catalogue)
    decision = types_in_passage(next((store / "docs" / "adr").glob(DECISION_GLOB)), DECISION_PASSAGE, catalogue)
    print("Del 1. Begreppen som anger nesting_relation_type:")
    for concept_id in sorted(declared):
        print(f"  {named(concept_id, catalogue)}: {declared[concept_id]}")
    print("Sidan Notationen namnger: " + ", ".join(named(i, catalogue) for i in sorted(page)))
    print("Beslut 125 namnger: " + ", ".join(named(i, catalogue) for i in sorted(decision)))
    return declared == FRAME_TYPES and page == set(FRAME_TYPES) and decision == set(FRAME_TYPES)


def import_drawing(checkout: Path, scratch: Path) -> list[tuple[str, str, str]]:
    """Del 2: klona utcheckningen, importera ritningen i klonen och ge relationerna som importen skrev."""
    store = scratch / "lager"
    run("git", "clone", "-q", str(checkout), str(store))
    created = run(
        str(INTERLINGUA), "element", "new", str(store), "--name", "Föreningsstöd", "--type", BUSINESS_DOMAIN,
        "--level", "conceptual", "--description", "Myndighetens arbete med stöd till föreningar.",
    )
    domain = new_id(created, "E")
    commit(store, "Provets arkitekturobjekt")
    created = run(
        str(INTERLINGUA), "description", "new", str(store), "--object", domain, "--kind", "current-state",
        "--as-of", "2026", "--level", "conceptual", "--owner", "Generaldirektören", "--title", "Provets beskrivning",
    )
    description = new_id(created, "D")
    commit(store, "Provets beskrivning")
    before = set((store / "relations").glob("*.md"))
    drawing = scratch / "ramar.drawio"
    drawing.write_text(DRAWING, encoding="utf-8")
    answer = run(str(INTERLINGUA), "import", "drawio", str(store), str(drawing), "--description", description)
    print("Del 2. Importens svar: " + answer.replace(str(scratch), "<tillfällig mapp>").strip())
    written = []
    for relation in sorted(set((store / "relations").glob("*.md")) - before):
        fields = front_matter(relation)
        source = link_text(fields["from"]).split(" ", 1)[1]
        target = link_text(fields["to"]).split(" ", 1)[1]
        identifier, _, term = link_text(fields["type"]).partition(" ")
        print(f"  {source} --[{term} ({identifier})]--> {target}")
        written.append((source, identifier, target))
    return written


def main() -> int:
    checkout = Path(sys.argv[1]).resolve() if len(sys.argv) > 1 else Path(__file__).resolve().parents[2]
    head = run("git", "log", "-1", "--format=%h", cwd=checkout).strip()
    print(f"Utcheckning: {head}")
    try:
        sources_agree = compare_sources(checkout)
        with tempfile.TemporaryDirectory(prefix="issue-404-ramtyper-") as folder:
            written = import_drawing(checkout, Path(folder))
    except StepFailed as failure:
        print(f"FALLER: {failure}")
        return 1
    frames_read_right = sorted(written) == sorted(EXPECTED)
    if sources_agree and frames_read_right:
        print("HÅLLER: begreppen, sidan Notationen och beslut 125 namnger samma fem ramtyper, och importen läste varje ram rätt.")
        return 0
    if not sources_agree:
        print("FALLER: begreppen, sidan Notationen och beslut 125 namnger inte samma fem ramtyper med rätt relation.")
    if not frames_read_right:
        print("FALLER: importen skrev inte de fem relationer som väntas.")
    return 1


if __name__ == "__main__":
    sys.exit(main())
