"""Prov för ärende #203: katalogen säger samma sak om registret över behandling på varje ställe.

Körs från lagrets rot: python3 docs/acceptance-shots/issue-203-register.py <lagret> <tom mapp att publicera till>

Avgörandet i ärendet: ändamålet står i registret över behandling för att artikel 30 i dataskyddsförordningen
kräver det. Den rättsliga grunden står där för att organisationen väljer det. Lagen kräver i stället att den
registrerade får veta den rättsliga grunden (artikel 13.1 c).

Provet läser nio saker och skriver ut meningarna det dömer efter. Varje sak får raden HÅLLER eller FALLER.
Slutkoden är 1 när någon sak faller.

1. Ordet registerförteckning står inte i någon fil under concepts/.
2. Anmärkningen i Behandling (C-168) säger att artikel 30 kräver ändamålet och att organisationen väljer att
   skriva den rättsliga grunden i registret.
3. Sidan Informationskartläggning säger samma sak i steg 4 och i stycket om dataskyddets dokumentation: båda
   nämner ändamålet och den rättsliga grunden i registret, och stycket säger vad lagen kräver och vad
   organisationen väljer.
4. En text som läsaren möter, ett begrepp eller en sida, nämner artikel 13.1 c som stället där lagen kräver
   att den registrerade får veta den rättsliga grunden.
5. Beslut 75 finns. Dess första rad säger vem som beslutade och när, och beslutet länkar till beslut 31 och
   beslut 55.
6. Ritningen Informationskartläggning steg har huvudfrågans ord, i det inbäddade diagrammet och i bilden.
7. Exemplet säger inte längre att myndigheten saknar regel om vad registret ska innehålla, och fyndet om
   ändamålet står kvar ordagrant, i exemplet och på sidan.
8. På de publicerade sidorna för Behandling (C-168) och Informationskartläggning leder länken beslut 75
   till en publicerad sida.
9. De publicerade sidorna visar märkningen "Skriven av AI · inte granskad" vid anmärkningen i Behandling
   (C-168) och vid sidan Informationskartläggning.

Så dömer sak 2 och 3 vem som kräver och vem som väljer. Provet delar varje mening i satser, vid ", och", vid
kolon och vid semikolon. En sats där artikel 30 eller lagen kräver något säger vad lagen kräver: det som
satsen nämner av ändamålet och den rättsliga grunden. En sats där organisationen väljer något säger på samma
sätt vad organisationen väljer. En sats om den registrerade eller om artikel 13 eller 14 handlar inte om
registret och döms inte. Saken håller när någon sats säger att lagen kräver ändamålet, någon sats säger att
organisationen väljer den rättsliga grunden, och ingen sats säger det omvända. Det omvända är att lagen
kräver den rättsliga grunden i registret, eller att organisationen väljer ändamålet.

Sak 4 läser begreppen under concepts/ och de sidor som settings.yaml räknar upp en och en under documents:.
Den läser inte besluten i en mapp under documents:, och ingen annan fil under docs/. En mening som nämner
artikel 13.1 c räknas bara när den också säger att lagen kräver att den registrerade får veta den rättsliga
grunden.
"""

import html
import re
import subprocess
import sys
from pathlib import Path

INTERLINGUA = "/home/nickdin/Devbox/interlingua/.venv/bin/interlingua"

# The store the proof reads. main() sets it from the first argument.
ROOT = Path(".")

REMARK = Path("concepts") / "C-168 Behandling.md"
PAGE = Path("docs") / "informationskartlaggning.md"
EXAMPLE = Path("docs") / "exempel" / "myndigheten-for-foreningsstod.md"
DRAWING = Path("layout") / "Exempel" / "Informationskartläggning steg.drawio.svg"
DECISIONS = Path("docs") / "adr"
SETTINGS = Path("settings.yaml")
STEP_4 = "## Steg 4: gå igenom kartan ur tre perspektiv"

# The two published pages, counted from the published folder, and the heading the label of each stands under.
PUBLISHED = {
    "Behandling (C-168)": (Path("file/C-168/index.html"), "<h2>Anmärkning</h2>"),
    "Informationskartläggning": (Path("document/docs/informationskartlaggning.md/index.html"), "</h1>"),
}
LABEL = "Skriven av AI · inte granskad"
DECISION_LINK = re.compile(r'<a href="([^"]*)">[Bb]eslut 75</a>')
LABEL_AFTER = re.compile(r'\s*<p class="authorship[^"]*">\s*<a href="[^"]*">([^<]*)</a>\s*</p>')

OLD_WORD = re.compile(r"registerförteckning", re.IGNORECASE)
ARTICLE_13 = re.compile(r"artikel 13\.1 c", re.IGNORECASE)
LINK = re.compile(r"\[\[([^\]|]*)\|([^\]]*)\]\]|\[\[([^\]]*)\]\]")
SENTENCE_END = re.compile(r"(?<=[.?!])\s+")

CLAUSE_END = re.compile(r", och |: |; ")
PURPOSE = re.compile(r"ändamål", re.IGNORECASE)
GROUND = re.compile(r"rättslig[a]? grund", re.IGNORECASE)
THE_LAW = re.compile(r"artikel 30|\blagen\b", re.IGNORECASE)
THE_ORGANISATION = re.compile(r"\borganisationen\b", re.IGNORECASE)
REQUIRES = re.compile(r"\bkräver\b", re.IGNORECASE)
CHOOSES = re.compile(r"\bväljer\b", re.IGNORECASE)
DENIED = re.compile(r"\bkräver inte\b|\binte kräver\b|\bväljer inte\b|\binte väljer\b", re.IGNORECASE)
# A clause about what the data subject is told is not about what the register holds.
NOT_THE_REGISTER = re.compile(r"\bregistrerade\b|artikel 1[34]\b", re.IGNORECASE)
DATA_SUBJECT = re.compile(r"\bregistrerade\b", re.IGNORECASE)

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


def named(clause: str) -> str:
    """Return what a clause names of the two: the purpose, the legal ground, both or neither."""
    purpose, ground = bool(PURPOSE.search(clause)), bool(GROUND.search(clause))
    if purpose and ground:
        return "både ändamålet och den rättsliga grunden"
    if purpose:
        return "ändamålet"
    return "den rättsliga grunden" if ground else ""


def law_and_choice(found: list[str]) -> tuple[bool, bool, list[str]]:
    """Read who requires and who chooses in the sentences, one clause at a time.

    Return whether a clause says the law requires the purpose, whether a clause says the organisation chooses
    the legal ground, and the clauses that say the reverse of either.
    """
    law_requires_purpose = organisation_chooses_ground = False
    reversed_clauses = []
    for sentence in found:
        for clause in CLAUSE_END.split(sentence):
            what = named(clause)
            if not what or NOT_THE_REGISTER.search(clause) or DENIED.search(clause):
                continue
            if REQUIRES.search(clause) and THE_LAW.search(clause):
                print(f"  lagen kräver {what}: {clause}")
                if what == "ändamålet":
                    law_requires_purpose = True
                else:
                    reversed_clauses.append(clause)
            if CHOOSES.search(clause) and THE_ORGANISATION.search(clause):
                print(f"  organisationen väljer {what}: {clause}")
                if what == "den rättsliga grunden":
                    organisation_chooses_ground = True
                else:
                    reversed_clauses.append(clause)
    return law_requires_purpose, organisation_chooses_ground, reversed_clauses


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
    remark = sentences(section((ROOT / REMARK).read_text(encoding="utf-8"), "## Anmärkning"))
    # A sentence may say "registret" alone once the paragraph has named the register in full.
    about = [s for s in remark if re.search(r"\bregistret\b", s.lower()) or OLD_WORD.search(s)]
    print("\n".join(f"- {s}" for s in about) if about else "- inga")
    print("Satser i anmärkningen som säger vad lagen kräver eller vad organisationen väljer:")
    law, choice, reverse = law_and_choice(remark)
    return verdict(
        law and choice and not reverse,
        f"artikel 30 kräver ändamålet: {'ja' if law else 'nej'}; "
        f"organisationen väljer att skriva den rättsliga grunden där: {'ja' if choice else 'nej'}; "
        f"satser som säger det omvända: {len(reverse)}",
    )


def page_says_the_same() -> tuple[bool, str]:
    page = (ROOT / PAGE).read_text(encoding="utf-8")
    question = bullet(section(page, STEP_4), "- **Dataskydd.**")
    documentation = bullet(page, "- Registret över behandling säger")
    print("3. Sidan Informationskartläggning.")
    print(f"Steg 4: {question or 'ingen sådan rad'}")
    print(f"Stycket om dataskyddets dokumentation: {documentation or 'ingen sådan rad'}")
    both_in_question = "ändamål" in question and "rättslig grund" in question and "registret över behandling" in question
    both_in_documentation = bool(PURPOSE.search(documentation)) and "rättsliga grunden" in documentation
    print("Satser i steg 4 som säger vad lagen kräver eller vad organisationen väljer:")
    _, _, reverse_in_question = law_and_choice(sentences(question))
    print("Satser i stycket som säger vad lagen kräver eller vad organisationen väljer:")
    law, choice, reverse_in_documentation = law_and_choice(sentences(documentation))
    reverse = reverse_in_question + reverse_in_documentation
    holds = verdict(
        both_in_question and both_in_documentation and law and choice and not reverse,
        f"steg 4 frågar efter ändamål och rättslig grund i registret: {'ja' if both_in_question else 'nej'}; "
        f"stycket nämner båda: {'ja' if both_in_documentation else 'nej'}; "
        f"stycket säger att artikel 30 kräver ändamålet: {'ja' if law else 'nej'}; "
        f"stycket säger att organisationen väljer den rättsliga grunden: {'ja' if choice else 'nej'}; "
        f"satser i steg 4 och i stycket som säger det omvända: {len(reverse)}",
    )
    return holds, question


def pages_the_reader_meets() -> list[Path]:
    """Return the pages that settings.yaml lists one by one under documents:, not the folders it lists there."""
    pages, inside = [], False
    for line in (ROOT / SETTINGS).read_text(encoding="utf-8").splitlines():
        if not line.startswith((" ", "\t")):
            inside = line.strip() == "documents:"
            continue
        entry = line.strip()
        if inside and entry.startswith("- ") and ":" not in entry:
            pages.append(ROOT / entry.removeprefix("- ").strip())
    return pages


def says_where_the_law_requires_the_ground(sentence: str) -> bool:
    """Say whether a sentence says that the law requires that the data subject learns the legal ground."""
    return bool(
        REQUIRES.search(sentence)
        and not DENIED.search(sentence)
        and GROUND.search(sentence)
        and DATA_SUBJECT.search(sentence)
    )


def article_13_named() -> bool:
    print("4. Meningar som nämner artikel 13.1 c, i begreppen och på sidorna under documents: i settings.yaml:")
    readers = sorted((ROOT / "concepts").glob("*.md")) + pages_the_reader_meets()
    hits = saying = 0
    for path in readers:
        for sentence in sentences(path.read_text(encoding="utf-8")):
            if ARTICLE_13.search(sentence):
                hits += 1
                says = says_where_the_law_requires_the_ground(sentence)
                saying += says
                print(
                    f"- {path.relative_to(ROOT)}: {sentence}\n"
                    f"  säger att lagen kräver att den registrerade får veta den rättsliga grunden: {'ja' if says else 'nej'}"
                )
    if not hits:
        print("- inga")
    return verdict(
        saying > 0,
        f"{hits} meningar nämner artikel 13.1 c, och {saying} av dem säger att lagen där kräver att den "
        "registrerade får veta den rättsliga grunden",
    )


def decision_75() -> bool:
    print("5. Beslut 75:")
    files = sorted((ROOT / DECISIONS).glob("0075-*.md"))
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
    svg = (ROOT / DRAWING).read_text(encoding="utf-8")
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
    for relative in (EXAMPLE, PAGE):
        found = sentences((ROOT / relative).read_text(encoding="utf-8"))
        no_rule = found.count(NO_RULE)
        finding = found.count(FINDING)
        about = [s for s in found if s.startswith("Myndigheten har ingen egen regel om")]
        print(f"- {relative}: meningen om regeln lyder: {' '.join(about) or 'saknas'}")
        print(f"- {relative}: fyndet om ändamålet står {finding} gång ordagrant")
        holds = holds and no_rule == 0 and finding == 1 and len(about) == 1
    return verdict(
        holds,
        "exemplet säger inte att myndigheten saknar regel om vad registret ska innehålla, "
        "och fyndet står kvar ordagrant" if holds else
        "exemplet säger att myndigheten saknar regel om vad registret ska innehålla, eller fyndet är ändrat",
    )


def published_link_to_decision_75(folder: Path) -> bool:
    print("8. Länken beslut 75 på de publicerade sidorna:")
    holds = True
    for name, (relative, _) in PUBLISHED.items():
        page_file = folder / relative
        targets = DECISION_LINK.findall(page_file.read_text(encoding="utf-8"))
        if not targets:
            print(f"- {name}: sidan har ingen länk med orden beslut 75")
            holds = False
            continue
        for target in targets:
            published = (page_file.parent / target).resolve()
            leads = published.is_file() and "0075-" in target
            print(f"- {name}: {target}\n  leder till en publicerad sida för beslut 75: {'ja' if leads else 'nej'}")
            holds = holds and leads
    return verdict(holds, "länken beslut 75 leder till en publicerad sida, på båda sidorna" if holds else
                   "länken beslut 75 saknas på en sida eller leder inte till en publicerad sida")


def published_label(folder: Path) -> bool:
    print(f"9. Märkningen på de publicerade sidorna, som ska lyda {LABEL}:")
    holds = True
    for name, (relative, heading) in PUBLISHED.items():
        page = (folder / relative).read_text(encoding="utf-8")
        label = LABEL_AFTER.match(page, page.index(heading) + len(heading)) if heading in page else None
        shown = label.group(1).strip() if label else "ingen märkning"
        print(f"- {name}, efter {heading}: {shown}")
        holds = holds and shown == LABEL
    return verdict(holds, f"båda sidorna visar märkningen {LABEL}" if holds else
                   f"en sida visar inte märkningen {LABEL}")


def main() -> int:
    global ROOT
    if len(sys.argv) != 3:
        print(__doc__)
        return 2
    ROOT, folder = Path(sys.argv[1]), Path(sys.argv[2])
    results = [old_word_in_concepts(), remark_in_behandling()]
    same, question = page_says_the_same()
    results += [same, article_13_named(), decision_75(), drawing_has_the_question(question), example_goes_with_the_ruling()]
    subprocess.run([INTERLINGUA, "publish", str(ROOT), str(folder)], check=True, stdout=subprocess.DEVNULL)
    results += [published_link_to_decision_75(folder), published_label(folder)]
    failed = results.count(False)
    print(f"{'FALLER' if failed else 'HÅLLER'}: {failed} av {len(results)} saker faller")
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
