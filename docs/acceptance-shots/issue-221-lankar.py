"""Prov för ärende 221: sidan Formbibliotek länkar själv till de två biblioteksfilerna.

Provet publicerar lagret till en tom mapp och läser sidan som `publish` skrev för
`docs/formbibliotek.md`. Det svarar på fyra frågor om den sidan:

1. Finns länken Formbibliotek för draw.io, med filen i bygget som mål?
2. Finns länken Formbibliotek för Excalidraw, med filen i bygget som mål?
3. Är den utskrivna adressen `https://gestaltadet.se/katalog/library/` borta?
4. Skickar ingen mening läsaren till sidan Katalog för att hämta en fil?

Fråga 4 läser varje mening på sidan som nämner sidan Katalog, med vilka ord den än gör det. En enda sorts
mening får nämna den: en som säger att samma länkar också står där, utan att tilltala läsaren. Varje annan
mening som nämner sidan Katalog räknas som att den skickar läsaren dit, till exempel "Gå till sidan Katalog",
"Öppna sidan Katalog" och "Du når sidan Katalog med ordet Katalog i menyn".

Kör från lagrets rot:

    python3 docs/acceptance-shots/issue-221-lankar.py <lagret> <tom mapp att publicera till>

Provet slutar med 0 när alla fyra svaren är ja, annars med 1.
"""

from __future__ import annotations

import html
import re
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

NAMES_THE_CATALOGUE_PAGE = re.compile(r"\bsidan Katalog\b")
# The one sentence the ticket allows: it says the same links stand there too, and tells the reader nothing to do.
SAME_LINKS = re.compile(r"\bsamma länkar\b", re.IGNORECASE)
ADDRESSES_THE_READER = re.compile(r"\b(du|dig|din|ditt|dina)\b", re.IGNORECASE)

TERM_BOX = re.compile(r'<span class="term-box".*?</span></span>', re.DOTALL)
BLOCK = re.compile(r"<(p|li|h[1-6])\b[^>]*>(.*?)</\1>", re.DOTALL)
TAG = re.compile(r"<[^>]+>")
SENTENCE_END = re.compile(r"(?<=[.?!:])\s+")


def sentences(page: str) -> list[str]:
    """Return the sentences a reader meets in the page's main part, without the boxes that explain a term."""
    main = page[page.index("<main>") : page.index("</main>")]
    found = []
    for block in BLOCK.finditer(TERM_BOX.sub("", main)):
        text = " ".join(html.unescape(TAG.sub("", block.group(2))).split())
        found.extend(part for part in SENTENCE_END.split(text) if part)
    return found


def sends_to_the_catalogue_page(sentence: str) -> bool:
    """Say whether a sentence naming the page Katalog does more than note that the same links stand there."""
    return not SAME_LINKS.search(sentence) or bool(ADDRESSES_THE_READER.search(sentence))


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

    hits = page.count(PRINTED_ADDRESS)
    if hits:
        failures += 1
        print(f"FEL: utskriven adress står kvar, {hits} gånger: {PRINTED_ADDRESS}")
    else:
        print(f"utskriven adress är borta: {PRINTED_ADDRESS}")

    naming = [s for s in sentences(page) if NAMES_THE_CATALOGUE_PAGE.search(s)]
    sending = [s for s in naming if sends_to_the_catalogue_page(s)]
    print(f"meningar som nämner sidan Katalog: {len(naming)}")
    for sentence in naming:
        print(f"- {'skickar läsaren dit' if sentence in sending else 'säger bara att samma länkar står där'}: {sentence}")
    if sending:
        failures += 1
        print(f"FEL: {len(sending)} meningar skickar läsaren till sidan Katalog")
    else:
        print("ingen mening skickar läsaren till sidan Katalog")

    print(f"issue-221-lankar: {4 - failures} av 4 rätt")
    return 1 if failures else 0


if __name__ == "__main__":
    sys.exit(main())
