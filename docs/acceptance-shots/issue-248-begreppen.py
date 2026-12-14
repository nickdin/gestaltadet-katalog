#!/usr/bin/env python3
"""Prov för ärende #248: startnoten placerar begreppsgrupperna under rubriken Begreppen.

Provet läser två saker i den arbetskopia det får:

1. Startnoten `docs/startsida.md` mot den sparade förlagan
   `issue-248-golden-startsida.md`, som ligger bredvid det här skriptet och är
   startnoten som den såg ut före ändringen. Startnoten ska vara lika med
   förlagan, så när som på rubriken `## Begreppen`, markeringsraden
   `<!-- interlingua: concepts -->` och tomraderna runt dem, direkt efter
   avsnittet Börja här. Provet redovisar tre delar var för sig: front matter
   med godkännandena, texten före det inlagda och texten efter det inlagda.

2. Den byggda förstasidan, `index.html`. Rubrikerna ska stå i ordningen
   inledningen, Börja här, Begreppen, Varför, interlingua, Om mig, Kontakt.
   Under Begreppen ska det stå länkar till begreppsgrupperna, och rubriken
   Vägar in ska saknas.

Användning, från arbetskopians rot:

    python3 docs/acceptance-shots/issue-248-begreppen.py <arbetskopia> <mapp för bygget>

Finns ingen `index.html` i mappen för bygget kör provet `interlingua publish`
dit först. Mappen ska ligga utanför arbetskopian. Provet slutar med `PASS`
och 0, eller `FAIL` och 1.
"""

from __future__ import annotations

import subprocess
import sys
from html.parser import HTMLParser
from pathlib import Path

INTERLINGUA = "/home/nickdin/Devbox/interlingua/.venv/bin/interlingua"
GOLDEN = Path(__file__).resolve().parent / "issue-248-golden-startsida.md"
INSERTED = ["## Begreppen", "", "<!-- interlingua: concepts -->", ""]
HEADING_BEFORE = "## Börja här"
HEADING_AFTER = "## Varför"
EXPECTED_HEADINGS = [
    "En begreppskatalog för arkitektur och styrning",
    "Börja här",
    "Begreppen",
    "Varför",
    "interlingua",
    "Om mig",
    "Kontakt",
]
GROUP_LINK_PREFIX = "files/index.html#"
SKIPPED_CLASSES = {"term-box", "authorship"}


def split_front_matter(lines: list[str]) -> tuple[list[str], list[str]]:
    """Dela filen i front matter, med sina två streckrader, och brödtexten."""
    if not lines or lines[0] != "---":
        raise SystemExit("FAIL: startnoten börjar inte med front matter")
    end = lines.index("---", 1)
    return lines[: end + 1], lines[end + 1 :]


def compare_with_golden(note: Path) -> list[str]:
    """Jämför startnoten med förlagan och ge en rad per fel."""
    golden_front, golden_body = split_front_matter(GOLDEN.read_text(encoding="utf-8").split("\n"))
    front, body = split_front_matter(note.read_text(encoding="utf-8").split("\n"))
    errors: list[str] = []

    same_front = front == golden_front
    print(f"  front matter med godkännandena, {len(golden_front)} rader i förlagan: "
          f"{'lika' if same_front else 'OLIKA'}")
    if not same_front:
        errors.append("front matter skiljer sig från förlagan")

    split_at = golden_body.index(HEADING_AFTER)
    golden_before, golden_after = golden_body[:split_at], golden_body[split_at:]
    if HEADING_BEFORE not in golden_before:
        raise SystemExit("FAIL: förlagan saknar avsnittet Börja här före Varför")

    before = body[: len(golden_before)]
    same_before = before == golden_before
    print(f"  texten före det inlagda, inledningen och Börja här, {len(golden_before)} rader i förlagan: "
          f"{'lika' if same_before else 'OLIKA'}")
    if not same_before:
        errors.append("texten före det inlagda skiljer sig från förlagan")

    rest = body[len(golden_before) :]
    inserted = rest[: len(INSERTED)]
    has_inserted = inserted == INSERTED
    print(f"  det inlagda direkt efter Börja här, {len(INSERTED)} rader: "
          f"{'rubriken Begreppen och markeringsraden' if has_inserted else 'SAKNAS, där står ' + repr(inserted)}")
    if not has_inserted:
        errors.append("rubriken Begreppen och markeringsraden står inte direkt efter avsnittet Börja här")
        after = rest
    else:
        after = rest[len(INSERTED) :]

    same_after = after == golden_after
    print(f"  texten efter det inlagda, Varför, interlingua, Om mig och Kontakt, {len(golden_after)} rader i förlagan: "
          f"{'lika' if same_after else 'OLIKA'}")
    if not same_after:
        errors.append("texten efter det inlagda skiljer sig från förlagan")
    return errors


class FrontPage(HTMLParser):
    """Samlar förstasidans rubriker i ordning och grupplänkarna under varje rubrik.

    Text i en förklaringsruta till en term och i märkningen om vem som skrivit
    texten hör inte till rubriken och hoppas över.
    """

    def __init__(self) -> None:
        super().__init__()
        self.headings: list[str] = []
        self.group_links: list[int] = []
        self._in_heading = False
        self._text: list[str] = []
        self._skip_depth = 0

    def handle_starttag(self, tag: str, attrs: list[tuple[str, str | None]]) -> None:
        attributes = dict(attrs)
        if tag in ("h1", "h2"):
            self._in_heading = True
            self._text = []
            return
        if self._in_heading and tag == "span":
            classes = set((attributes.get("class") or "").split())
            if self._skip_depth or classes & SKIPPED_CLASSES:
                self._skip_depth += 1
            return
        if tag == "a" and not self._in_heading and self.headings:
            if (attributes.get("href") or "").startswith(GROUP_LINK_PREFIX):
                self.group_links[-1] += 1

    def handle_endtag(self, tag: str) -> None:
        if tag in ("h1", "h2") and self._in_heading:
            self._in_heading = False
            self.headings.append(" ".join("".join(self._text).split()))
            self.group_links.append(0)
        elif self._in_heading and tag == "span" and self._skip_depth:
            self._skip_depth -= 1

    def handle_data(self, data: str) -> None:
        if self._in_heading and not self._skip_depth:
            self._text.append(data)


def read_front_page(index: Path) -> list[str]:
    """Läs den byggda förstasidan och ge en rad per fel."""
    page = FrontPage()
    page.feed(index.read_text(encoding="utf-8"))
    errors: list[str] = []
    for heading, links in zip(page.headings, page.group_links):
        print(f"  rubrik: {heading or '(tom)'} – {links} länkar till begreppsgrupper under den")
    if page.headings != EXPECTED_HEADINGS:
        errors.append(f"rubrikerna står i ordningen {page.headings}, väntat {EXPECTED_HEADINGS}")
    if "Vägar in" in page.headings:
        errors.append("rubriken Vägar in står kvar")
    links_by_heading = dict(zip(page.headings, page.group_links))
    if links_by_heading.get("Begreppen", 0) == 0:
        errors.append("inga länkar till begreppsgrupper står under rubriken Begreppen")
    for heading, links in links_by_heading.items():
        if heading != "Begreppen" and links:
            errors.append(f"{links} länkar till begreppsgrupper står under rubriken {heading or '(tom)'}")
    return errors


def main() -> int:
    if len(sys.argv) != 3:
        raise SystemExit(__doc__)
    store, site = Path(sys.argv[1]).resolve(), Path(sys.argv[2]).resolve()
    if store == site or store in site.parents:
        raise SystemExit("FAIL: mappen för bygget ska ligga utanför arbetskopian")

    print("Startnoten mot förlagan:")
    errors = compare_with_golden(store / "docs" / "startsida.md")

    index = site / "index.html"
    if not index.exists():
        subprocess.run([INTERLINGUA, "publish", str(store), str(site)], check=True, stdout=subprocess.DEVNULL)
    print("Den byggda förstasidan:")
    errors += read_front_page(index)

    for error in errors:
        print(f"fel: {error}")
    print("PASS" if not errors else "FAIL")
    return 0 if not errors else 1


if __name__ == "__main__":
    sys.exit(main())
