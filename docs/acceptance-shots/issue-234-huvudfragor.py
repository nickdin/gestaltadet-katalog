"""Prov för ärende #234: ritningen Informationskartläggning steg har sidans huvudfrågor.

Körs från lagrets rot:

    python3 docs/acceptance-shots/issue-234-huvudfragor.py [lagret]

Sidan Informationskartläggning har tre punkter under steg 4: Informationssäkerhet, Dataskydd och
Offentlighet och arkiv. Varje punkt börjar med en huvudfråga och slutar med vem som går igenom.
Ritningen har en ruta per punkt. Rutan ska ha sidans huvudfråga ord för ord och därefter vem som går igenom.

Ritningen har två former i samma fil. Den inbäddade ritningen är den som draw.io öppnar. Bilden är den
som sajten visar. Provet läser båda.

Provet gör tre jämförelser för var och en av de tre rutorna och skriver ut texterna det dömer efter.
Varje jämförelse får raden HÅLLER eller FALLER. Slutkoden är 1 när någon jämförelse faller.

1. Texten i den inbäddade ritningen är sidans huvudfråga och därefter sidans mening om vem som går igenom.
2. Texten i bilden är samma två meningar.
3. Bilden visar hela texten. Rutans textfält klipper text som går utanför fältet. Provet jämför därför
   höjden som draw.io mätte texten till när bilden skrevs med fältets höjd.

Så läser provet sidan. Huvudfrågan är punktens text från rubrikordet till och med det första frågetecknet.
Vem som går igenom är punktens sista mening, och den ska sluta med "går igenom." En länk till ett begrepp
läses som ordet läsaren ser.

Så läser provet ritningen. Rutan är den grupp vars rubrik är punktens rubrikord. Rutans text står i den
cell i gruppen vars id slutar på "-def". Ritningen får skriva begreppets id inom parentes efter ett ord,
"Informationsägaren (C-167)". Provet tar bort en sådan parentes innan det jämför.
"""

import html
import re
import sys
import xml.etree.ElementTree as ET
from pathlib import Path

PAGE = Path("docs") / "informationskartlaggning.md"
DRAWING = Path("layout") / "Exempel" / "Informationskartläggning steg.drawio.svg"
STEP_4 = "## Steg 4"
PERSPECTIVES = ["Informationssäkerhet", "Dataskydd", "Offentlighet och arkiv"]
REVIEWS = "går igenom."

SVG = "{http://www.w3.org/2000/svg}"
WIKI_LINK = re.compile(r"\[\[([^\]|]+)(?:\|([^\]]+))?\]\]")
CONCEPT_ID = re.compile(r" \(C-\d+\)")
TAG = re.compile(r"<[^>]+>")


def plain(text: str) -> str:
    """Return the text with every run of whitespace as one space."""
    return " ".join(text.split())


def page_points(page: str) -> dict[str, tuple[str, str]]:
    """Return the main question and the sentence about who reviews, for each point under step 4."""
    start = page.index(STEP_4)
    end = page.find("\n## ", start + 1)
    section = page[start : end if end != -1 else len(page)]
    points = {}
    for name in PERSPECTIVES:
        lead = f"- **{name}.** "
        lines = [line for line in section.splitlines() if line.startswith(lead)]
        if len(lines) != 1:
            sys.exit(f"sidan har {len(lines)} punkter som börjar med {lead!r} under steg 4, inte 1")
        text = WIKI_LINK.sub(lambda m: m.group(2) or m.group(1), lines[0][len(lead) :])
        if "?" not in text:
            sys.exit(f"punkten {name} på sidan har inget frågetecken")
        question = plain(text[: text.index("?") + 1])
        reviewer = plain(re.split(r"(?<=[.?]) ", text)[-1])
        if not reviewer.endswith(REVIEWS):
            sys.exit(f"punkten {name} på sidan slutar inte med vem som går igenom: {reviewer!r}")
        points[name] = (question, reviewer)
    return points


def embedded_cells(svg_root: ET.Element) -> list[tuple[str, str, str]]:
    """Return id, text and parent of every cell in the embedded drawing.

    A cell may sit in an <object> or <UserObject> wrapper. The id and the text are then on the wrapper,
    and the parent is on the mxCell inside it.
    """
    model = ET.fromstring(svg_root.attrib["content"])
    cells = []
    for element in model.iter():
        if element.tag in ("object", "UserObject"):
            inner = element.find("mxCell")
            parent = inner.attrib.get("parent", "") if inner is not None else ""
            cells.append((element.attrib.get("id", ""), element.attrib.get("label", ""), parent))
        elif element.tag == "mxCell" and "id" in element.attrib:
            cells.append((element.attrib["id"], element.attrib.get("value", ""), element.attrib.get("parent", "")))
    return cells


def text_cell_of(cells: list[tuple[str, str, str]], name: str) -> str:
    """Return the id of the text cell in the box whose heading is the name."""
    headings = [parent for _, value, parent in cells if plain(TAG.sub(" ", html.unescape(value))) == name]
    if len(headings) != 1:
        sys.exit(f"den inbäddade ritningen har {len(headings)} rubriker med texten {name!r}, inte 1")
    texts = [cell_id for cell_id, _, parent in cells if parent == headings[0] and cell_id.endswith("-def")]
    if len(texts) != 1:
        sys.exit(f"rutan {name} har {len(texts)} celler vars id slutar på -def, inte 1")
    return texts[0]


def image_cell(svg_root: ET.Element, cell_id: str) -> tuple[str, float, float]:
    """Return the text the image shows for the cell, the height draw.io measured it to, and the cell's height."""
    groups = [g for g in svg_root.iter(f"{SVG}g") if g.attrib.get("data-cell-id") == cell_id]
    if len(groups) != 1:
        sys.exit(f"bilden har {len(groups)} grupper för cellen {cell_id}, inte 1")
    group = groups[0]
    foreign = group.find(f".//{SVG}foreignObject")
    fallback = group.find(f".//{SVG}image")
    frame = group.find(f".//{SVG}rect")
    if foreign is None or fallback is None or frame is None:
        sys.exit(f"bilden saknar text, reservbild eller ram för cellen {cell_id}")
    return plain("".join(foreign.itertext())), float(fallback.attrib["height"]), float(frame.attrib["height"])


def verdict(holds: bool) -> str:
    return "HÅLLER" if holds else "FALLER"


def main() -> int:
    root = Path(sys.argv[1]) if len(sys.argv) > 1 else Path(".")
    points = page_points((root / PAGE).read_text(encoding="utf-8"))
    svg_root = ET.parse(root / DRAWING).getroot()
    cells = embedded_cells(svg_root)
    values = {cell_id: value for cell_id, value, _ in cells}

    failed = 0
    for name in PERSPECTIVES:
        question, reviewer = points[name]
        expected = f"{question} {reviewer}"
        cell_id = text_cell_of(cells, name)
        embedded = plain(TAG.sub(" ", html.unescape(values[cell_id])))
        shown, text_height, cell_height = image_cell(svg_root, cell_id)
        same_embedded = CONCEPT_ID.sub("", embedded) == expected
        same_image = CONCEPT_ID.sub("", shown) == expected
        whole = text_height <= cell_height
        failed += [same_embedded, same_image, whole].count(False)

        print(f"Rutan {name} (cell {cell_id})")
        print(f"  Sidan, huvudfrågan:       {question}")
        print(f"  Sidan, vem som går igenom: {reviewer}")
        print(f"  Den inbäddade ritningen:  {embedded}")
        print(f"  Bilden:                   {shown}")
        print(f"  1. Den inbäddade ritningen har sidans huvudfråga och vem som går igenom: {verdict(same_embedded)}")
        print(f"  2. Bilden har sidans huvudfråga och vem som går igenom: {verdict(same_image)}")
        print(f"  3. Bilden visar hela texten, textens höjd {text_height:g} mot fältets höjd {cell_height:g}: {verdict(whole)}")

    print(f"{len(PERSPECTIVES) * 3 - failed} av {len(PERSPECTIVES) * 3} jämförelser håller, {failed} faller")
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
