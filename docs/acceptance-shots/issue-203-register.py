"""Prov för ärende #203: katalogen säger samma sak om registret över behandling på varje ställe.

Körs från lagrets rot: python3 docs/acceptance-shots/issue-203-register.py

Avgörandet i ärendet: ändamålet står i registret över behandling för att artikel 30 i dataskyddsförordningen
kräver det. Den rättsliga grunden står där för att organisationen väljer det. Lagen kräver i stället att den
registrerade får veta den rättsliga grunden (artikel 13.1 c).

Provet läser sju saker och skriver ut meningarna det dömer efter. Varje sak får raden HÅLLER eller FALLER.
Slutkoden är 1 när någon sak faller.

1. Ordet registerförteckning står inte i någon fil under concepts/.
2. Anmärkningen i Behandling (C-168) säger att artikel 30 kräver ändamålet och att organisationen väljer att
   skriva den rättsliga grunden i registret.
3. Sidan Informationskartläggning säger samma sak i steg 4 och i stycket om dataskyddets dokumentation: båda
   nämner ändamålet och den rättsliga grunden i registret, och stycket säger vad lagen kräver och vad
   organisationen väljer.
4. En text som läsaren möter, ett begrepp eller en sida under docs/, nämner artikel 13.1 c.
5. Beslut 75 finns. Dess första rad säger vem som beslutade och när, och beslutet länkar till beslut 31 och
   beslut 55.
6. Ritningen Informationskartläggning steg har huvudfrågans ord, i det inbäddade diagrammet och i bilden.
7. Exemplet säger inte längre att myndigheten saknar regel om vad registret ska innehålla, och fyndet om
   ändamålet står kvar ordagrant, i exemplet och på sidan.
"""

import html
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]

REMARK = ROOT / "concepts" / "C-168 Behandling.md"
PAGE = ROOT / "docs" / "informationskartlaggning.md"
EXAMPLE = ROOT / "docs" / "exempel" / "myndigheten-for-foreningsstod.md"
DRAWING = ROOT / "layout" / "Exempel" / "Informationskartläggning steg.drawio.svg"
DECISIONS = ROOT / "docs" / "adr"
STEP_4 = "## Steg 4: gå igenom kartan ur tre perspektiv"

OLD_WORD = re.compile(r"registerförteckning", re.IGNORECASE)
ARTICLE_13 = re.compile(r"artikel 13\.1 c")
LINK = re.compile(r"\[\[([^\]|]*)\|([^\]]*)\]\]|\[\[([^\]]*)\]\]")
SENTENCE_END = re.compile(r"(?<=[.?!])\s+")

# The finding of the example, which the ticket says stands as it is.
FINDING = "Ändamålet för Ta fram statistik i registret över behandling nämner bara Ansökan, Beslut och Utbetalning."
# The sentence of the example that the ticket asks the builder to test against the ruling.
NO_RULE = "Myndigheten har ingen egen regel om vad registret ska innehålla."


def plain(text: str) -> str:
    """Return the text as a reader meets it: a link shows its label, or its target when it has none."""
    return LINK.sub(lambda m: m.group(2) or m.group(3) or "", text)


def sentences(text: str) -> list[str]:
    """Return the sentences of a text, one line at a time, links shown as their labels."""
    found = []
    for line in text.splitlines():
        found.extend(part.strip() for part in SENTENCE_END.split(plain(line)) if part.strip())
    return found


def section(text: str, heading: str) -> str:
    """Return the text under a level-two heading, up to the next level-two heading."""
    lines = text.splitlines()
    start = next(i for i, line in enumerate(lines) if line.strip() == heading)
    end = next((i for i in range(start + 1, len(lines)) if lines[i].startswith("## ")), len(lines))
    return "\n".join(lines[start + 1 : end])


def bullet(text: str, opening: str) -> str:
    """Return the one list item of a text that opens with the given words, or an empty string."""
    hits = [line for line in text.splitlines() if line.startswith(opening)]
    return plain(hits[0]) if len(hits) == 1 else ""


def verdict(holds: bool, what: str) -> bool:
    print(f"{'HÅLLER' if holds else 'FALLER'}: {what}\n")
    return holds


def old_word_in_concepts() -> bool:
    print("1. Rader med ordet registerförteckning under concepts/:")
    hits = []
    for path in sorted((ROOT / "concepts").glob("*.md")):
        for number, line in enumerate(path.read_text(encoding="utf-8").splitlines(), start=1):
            for sentence in sentences(line):
                if OLD_WORD.search(sentence):
                    hits.append(f"- {path.relative_to(ROOT)}:{number}: {sentence}")
    print("\n".join(hits) if hits else "- inga")
    return verdict(not hits, f"{len(hits)} meningar under concepts/ har ordet registerförteckning")


def remark_in_behandling() -> bool:
    print("2. Meningar om registret i anmärkningen i Behandling (C-168):")
    remark = sentences(section(REMARK.read_text(encoding="utf-8"), "## Anmärkning"))
    # A sentence may say "registret" alone once the paragraph has named the register in full.
    about = [s for s in remark if re.search(r"\bregistret\b", s.lower()) or OLD_WORD.search(s)]
    print("\n".join(f"- {s}" for s in about) if about else "- inga")
    law = any("artikel 30" in s and "kräver" in s and "ändamålet" in s.lower() for s in about)
    choice = any("rättsliga grunden" in s and "väljer" in s for s in remark)
    return verdict(
        law and choice,
        f"artikel 30 kräver ändamålet: {'ja' if law else 'nej'}; "
        f"organisationen väljer att skriva den rättsliga grunden där: {'ja' if choice else 'nej'}",
    )


def page_says_the_same() -> tuple[bool, str]:
    page = PAGE.read_text(encoding="utf-8")
    question = bullet(section(page, STEP_4), "- **Dataskydd.**")
    documentation = bullet(page, "- Registret över behandling säger")
    print("3. Sidan Informationskartläggning.")
    print(f"Steg 4: {question or 'ingen sådan rad'}")
    print(f"Stycket om dataskyddets dokumentation: {documentation or 'ingen sådan rad'}")
    both_in_question = "ändamål" in question and "rättslig grund" in question and "registret över behandling" in question
    both_in_documentation = "ändamålet" in documentation and "rättsliga grunden" in documentation
    law_and_choice = "artikel 30" in documentation and "kräver" in documentation and "väljer" in documentation
    holds = verdict(
        both_in_question and both_in_documentation and law_and_choice,
        f"steg 4 frågar efter ändamål och rättslig grund i registret: {'ja' if both_in_question else 'nej'}; "
        f"stycket nämner båda: {'ja' if both_in_documentation else 'nej'}; "
        f"stycket säger vad artikel 30 kräver och vad organisationen väljer: {'ja' if law_and_choice else 'nej'}",
    )
    return holds, question


def article_13_named() -> bool:
    print("4. Meningar som nämner artikel 13.1 c, i begreppen och på sidorna under docs/:")
    readers = sorted((ROOT / "concepts").glob("*.md")) + sorted((ROOT / "docs").glob("*.md"))
    readers += sorted((ROOT / "docs" / "exempel").glob("*.md"))
    hits = []
    for path in readers:
        for sentence in sentences(path.read_text(encoding="utf-8")):
            if ARTICLE_13.search(sentence):
                hits.append(f"- {path.relative_to(ROOT)}: {sentence}")
    print("\n".join(hits) if hits else "- inga")
    return verdict(bool(hits), f"{len(hits)} meningar nämner artikel 13.1 c")


def decision_75() -> bool:
    print("5. Beslut 75:")
    files = sorted(DECISIONS.glob("0075-*.md"))
    if len(files) != 1:
        print(f"- {len(files)} filer heter docs/adr/0075-*.md")
        return verdict(False, "beslut 75 finns inte som en fil")
    lines = [line for line in files[0].read_text(encoding="utf-8").splitlines() if line.strip()]
    first = lines[1] if len(lines) > 1 else ""
    text = "\n".join(lines)
    print(f"- {files[0].relative_to(ROOT)}")
    print(f"- första raden: {first}")
    opens = first.startswith("Beslutat av Nicklas 20 november 2026")
    links = {number: f"[[{number}-" in text for number in ("0031", "0055")}
    return verdict(
        opens and all(links.values()),
        f"första raden säger vem som beslutade och när: {'ja' if opens else 'nej'}; "
        f"länk till beslut 31: {'ja' if links['0031'] else 'nej'}; "
        f"länk till beslut 55: {'ja' if links['0055'] else 'nej'}",
    )


def drawing_has_the_question(question: str) -> bool:
    print("6. Ritningen Informationskartläggning steg:")
    words = question.removeprefix("- **Dataskydd.**").strip()
    # The step 4 item may say more than the question; the drawing's box holds the question and who goes through.
    asked = words[: words.index("?") + 1] if "?" in words else words
    box = f"{asked} Processägaren går igenom."
    svg = DRAWING.read_text(encoding="utf-8")
    # The embedded diagram is escaped once as an attribute of the image, and its own attributes once more.
    embedded = html.unescape(html.unescape(svg))
    in_diagram = f'value="{box}"' in embedded
    # The image draws each box's words as one text element after the root tag that carries the diagram.
    in_picture = f">{box}</div>" in svg.split(">", 1)[1]
    print(f"- rutans ord efter sidan: {box}")
    return verdict(
        bool(asked) and in_diagram and in_picture,
        f"orden står i det inbäddade diagrammet: {'ja' if in_diagram else 'nej'}; "
        f"orden står i bilden: {'ja' if in_picture else 'nej'}",
    )


def example_goes_with_the_ruling() -> bool:
    print("7. Exemplet Myndigheten för föreningsstöd, i exemplets fil och på sidan:")
    holds = True
    for path in (EXAMPLE, PAGE):
        found = sentences(path.read_text(encoding="utf-8"))
        no_rule = found.count(NO_RULE)
        finding = found.count(FINDING)
        about = [s for s in found if s.startswith("Myndigheten har ingen egen regel om")]
        print(f"- {path.relative_to(ROOT)}: meningen om regeln lyder: {' '.join(about) or 'saknas'}")
        print(f"- {path.relative_to(ROOT)}: fyndet om ändamålet står {finding} gång ordagrant")
        holds = holds and no_rule == 0 and finding == 1 and len(about) == 1
    return verdict(
        holds,
        "exemplet säger inte att myndigheten saknar regel om vad registret ska innehålla, "
        "och fyndet står kvar ordagrant" if holds else
        "exemplet säger att myndigheten saknar regel om vad registret ska innehålla, eller fyndet är ändrat",
    )


def main() -> int:
    results = [old_word_in_concepts(), remark_in_behandling()]
    same, question = page_says_the_same()
    results += [same, article_13_named(), decision_75(), drawing_has_the_question(question), example_goes_with_the_ruling()]
    failed = results.count(False)
    print(f"{'FALLER' if failed else 'HÅLLER'}: {failed} av {len(results)} saker faller")
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
