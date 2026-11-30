"""Prov för ärende 221: sidan Formbibliotek länkar själv till de två biblioteksfilerna.

Provet publicerar lagret till en tom mapp och läser sidan som `publish` skrev för
`docs/formbibliotek.md`. Det svarar på fyra frågor om den sidan:

1. Finns länken Formbibliotek för draw.io, med filen i bygget som mål?
2. Finns länken Formbibliotek för Excalidraw, med filen i bygget som mål?
3. Är den utskrivna adressen `https://gestaltadet.se/katalog/library/` borta?
4. Är uppmaningen "Gå till sidan Katalog" borta?

Kör från lagrets rot:

    python3 docs/acceptance-shots/issue-221-lankar.py <lagret> <tom mapp att publicera till>

Provet slutar med 0 när alla fyra svaren är ja, annars med 1.
"""

from __future__ import annotations

import subprocess
import sys
from pathlib import Path

INTERLINGUA = "/home/nickdin/Devbox/interlingua/.venv/bin/interlingua"

# Sidan som publish skriver för dokumentet, räknat från den publicerade mappen.
PAGE = Path("document/docs/formbibliotek.md/index.html")

# Länkarna så som ärendet skriver dem, med målet relativt sidan.
LINKS = {
    "Formbibliotek för draw.io": "../../../library/drawio/library-drawio.xml",
    "Formbibliotek för Excalidraw": "../../../library/excalidraw/library-excalidraw.excalidrawlib",
}

PRINTED_ADDRESS = "https://gestaltadet.se/katalog/library/"
ROUTE_TO_CATALOGUE = "Gå till sidan Katalog"


def main() -> int:
    if len(sys.argv) != 3:
        print(__doc__)
        return 2
    store, folder = Path(sys.argv[1]), Path(sys.argv[2])
    subprocess.run([INTERLINGUA, "publish", str(store), str(folder)], check=True, stdout=subprocess.DEVNULL)

    page_file = folder / PAGE
    page = page_file.read_text(encoding="utf-8")
    failures = 0

    for text, target in LINKS.items():
        anchor = f'<a href="{target}">{text}</a>'
        in_page = anchor in page
        file_built = (page_file.parent / target).resolve().is_file()
        if in_page and file_built:
            print(f"länk finns, filen finns i bygget: {anchor}")
        else:
            failures += 1
            print(f"FEL: länk i sidan: {in_page}, filen i bygget: {file_built}: {anchor}")

    for label, needle in (("utskriven adress", PRINTED_ADDRESS), ("uppmaning", ROUTE_TO_CATALOGUE)):
        hits = page.count(needle)
        if hits:
            failures += 1
            print(f"FEL: {label} står kvar, {hits} gånger: {needle}")
        else:
            print(f"{label} är borta: {needle}")

    print(f"issue-221-lankar: {4 - failures} av 4 rätt")
    return 1 if failures else 0


if __name__ == "__main__":
    sys.exit(main())
