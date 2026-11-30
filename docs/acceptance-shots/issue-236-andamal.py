"""Prov för ärende 236: sidan Informationskartläggning visar Behandlingsändamål (C-163) vid ordet om ändamålet.

Provet publicerar lagret till en tom mapp och läser sidan som `publish` skrev för
`docs/informationskartlaggning.md`. Det letar upp tre meningar som handlar om ändamålet i registret över
behandling, och läser vilket begrepp sidan visar vid ordet om ändamålet i var och en:

1. "Lagen kräver … i registret, och organisationen väljer att skriva den rättsliga grunden där."
2. "Myndigheten har ingen egen regel om vad … i registret ska nämna."
3. "… står där för att artikel 30 i dataskyddsförordningen kräver det."

Rätt svar är Behandlingsändamål (C-163), dataskyddets ändamål. Fel svar är Ändamål (C-022), styrningens
ändamål, eller att ordet inte visar något begrepp alls.

Kör från lagrets rot:

    python3 docs/acceptance-shots/issue-236-andamal.py <lagret> <tom mapp att publicera till>

Provet slutar med 0 när alla tre orden visar Behandlingsändamål (C-163), annars med 1.
"""

from __future__ import annotations

import html
import re
import subprocess
import sys
from pathlib import Path

INTERLINGUA = "/home/nickdin/Devbox/interlingua/.venv/bin/interlingua"

# Sidan som publish skriver för dokumentet, räknat från den publicerade mappen.
PAGE = Path("document/docs/informationskartlaggning.md/index.html")

RIGHT = "C-163"

# The three sentences, each found by the words around the word about the purpose.
SENTENCES = {
    "meningen om lagens krav i steg 4": re.compile(r"^Lagen kräver \S+ i registret, och organisationen väljer"),
    "meningen om myndighetens regel i exemplet": re.compile(
        r"^Myndigheten har ingen egen regel om vad \S+ i registret ska nämna"
    ),
    "meningen om artikel 30 i stycket om dataskyddets dokumentation": re.compile(
        r"^\S+ står där för att artikel 30 i dataskyddsförordningen kräver det"
    ),
}

# A word the page marks as a term: the word, then the box that names the concept and links to it.
MARKED = re.compile(
    r'<span class="term-mark"[^>]*>([^<]*)<span class="term-box"[^>]*>'
    r'<a href="[^"]*/file/(C-\d+)/index\.html">[^<]*</a>.*?</span></span></span>',
    re.DOTALL,
)
# A word the page shows as a link to a concept.
LINKED = re.compile(r'<a href="[^"]*/file/(C-\d+)/index\.html">([^<]*)</a>')
BLOCK = re.compile(r"<(p|li)\b[^>]*>(.*?)</\1>", re.DOTALL)
TAG = re.compile(r"<[^>]+>")
SENTENCE_END = re.compile(r"(?<=[.?!])\s+")
# A word and the concept the page shows at it, as this proof writes the pair while it reads a sentence.
PAIR = re.compile(r"⟦([^⟧→]*)→(C-\d+)⟧")
PURPOSE = re.compile(r"ändamål", re.IGNORECASE)


def sentences(page: str) -> list[str]:
    """Return the sentences of the page's main part, each marked or linked word written as ⟦word→concept⟧."""
    main = page[page.index("<main>") : page.index("</main>")]
    main = MARKED.sub(lambda m: f"⟦{m.group(1)}→{m.group(2)}⟧", main)
    main = LINKED.sub(lambda m: f"⟦{m.group(2)}→{m.group(1)}⟧", main)
    found = []
    for block in BLOCK.finditer(main):
        text = " ".join(html.unescape(TAG.sub("", block.group(2))).split())
        found.extend(part for part in SENTENCE_END.split(text) if part)
    return found


def as_read(sentence: str) -> str:
    """Return a sentence as the reader meets it, without the concepts."""
    return PAIR.sub(lambda m: m.group(1), sentence)


def concept_name(store: Path, concept: str) -> str:
    """Return the term of a concept, read from the name of its file in the store."""
    files = sorted((store / "concepts").glob(f"{concept} *.md"))
    return files[0].stem.removeprefix(concept).strip() if files else "okänt begrepp"


def main() -> int:
    if len(sys.argv) != 3:
        print(__doc__)
        return 2
    store, folder = Path(sys.argv[1]), Path(sys.argv[2])
    subprocess.run([INTERLINGUA, "publish", str(store), str(folder)], check=True, stdout=subprocess.DEVNULL)

    found = sentences((folder / PAGE).read_text(encoding="utf-8"))
    right = 0
    for label, opening in SENTENCES.items():
        hits = [s for s in found if opening.search(as_read(s))]
        if len(hits) != 1:
            print(f"FEL: {label}: {len(hits)} sådana meningar på sidan")
            continue
        sentence = hits[0]
        words = [(word, concept) for word, concept in PAIR.findall(sentence) if PURPOSE.search(word)]
        print(f"{label}: {as_read(sentence)}")
        if len(words) != 1:
            print(f"FEL: sidan visar inget begrepp vid ordet om ändamålet, {len(words)} märkta ord om ändamål")
            continue
        word, concept = words[0]
        shown = f"{concept_name(store, concept)} ({concept})"
        if concept == RIGHT:
            right += 1
            print(f"ordet {word} visar {shown}")
        else:
            print(f"FEL: ordet {word} visar {shown}")

    print(f"issue-236-andamal: {right} av {len(SENTENCES)} rätt")
    return 0 if right == len(SENTENCES) else 1


if __name__ == "__main__":
    sys.exit(main())
