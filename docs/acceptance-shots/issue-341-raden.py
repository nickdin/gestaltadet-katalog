"""issue-341-raden.py: prov för ärende #341, kört från lagrets rot.

Sidan Så märks texterna ska beskriva det sajten visar: en rad för hela sidan och ett
kort märke vid en text som avviker från raden. Namnet står i hela meningen i de tre
första lägena och aldrig i märket.

Provet publicerar lagret till en tom mapp med `interlingua publish` och läser sidan
som besökaren får, authorship/index.html. Det gör två saker med de två omskrivna
styckena.

Först jämför det styckena mening för mening med ordalydelsen här nedanför. En mening
som är ändrad, tillagd eller borttagen fäller provet. Provet tolkar alltså inte
texten; det känner bara igen de meningar som är kontrollerade.

Sedan kontrollerar det mot den byggda sajten det som meningarna påstår:

- Raden står för det mesta på en sida med märkta texter, och efter sidans texter.
- Raden nämner ägarens namn i de tre första lägena och inte i det fjärde.
- Inget märke på sajten nämner ägarens namn.
- Sist på sidan står fyra märken bredvid var sin hela mening, och hela meningen
  nämner namnet i de tre första lägena och inte i det fjärde.

Provet faller (slutkod 1) om

- publish inte skrev sidan, eller sidan saknar sin huvuddel,
- ordet etikett står kvar på sidan i någon böjning,
- inledningen eller stycket under De fyra lägena har en annan mening än de
  kontrollerade,
- sajten visar något annat än meningarna påstår, enligt listan ovan,
- någon annan rad i markdownfilen än de två styckena är ändrad sedan basen,
- filhuvudets authorship är ändrat,
- `interlingua text unapproved` inte går att köra, eller inte längre räknar upp
  sidan som ändrad sedan godkännandet.

Körning: python3 docs/acceptance-shots/issue-341-raden.py [lagrets mapp]
"""
import hashlib
import html
import re
import subprocess
import sys
import tempfile
from pathlib import Path

INTERLINGUA = "/home/nickdin/Devbox/interlingua/.venv/bin/interlingua"
SOURCE = "docs/sa-marks-texterna.md"
PAGE = Path("authorship") / "index.html"

# Filhuvudet som det stod på basen 6dc1731. Ärendet lämnar det orört.
HEADER = [
    "---",
    "authorship:",
    "  document:",
    "    state: ai-approved",
    "    approved: 2026-11-23",
    "    wording: 07d8c2bb69005fa2e53e5aa22671948a7771c6b6dd35fc351aa3dd0c22f89bb6",
    "---",
]
# Markdownfilens rader räknade från noll: inledningen och stycket under De fyra lägena.
INTRO_LINE = 9
STATES_LINE = 13
# SHA-256 över filens övriga rader på basen 6dc1731.
REST_SHA256 = "23085cdb1d8fd182f5e72f16985777f018f387b9572428de21be3f34e7ca79b6"

# De kontrollerade meningarna i inledningen. De två sista lämnar ärendet orörda.
INTRO = [
    "Gestaltadet.se visar vem som har skrivit en text och om jag har granskat den.",
    "Oftast står det på en rad för hela sidan, efter sidans texter.",
    "En text som avviker från raden har ett kort märke, som säger detsamma om just den texten.",
    "Nästan all text här är skriven av AI: jag bestämmer innehållet, och AI formulerar det.",
    "Du ska därför kunna se om en text är min egen ord för ord eller en formulering som jag ännu inte har läst.",
]
# De kontrollerade meningarna under De fyra lägena. Den första lämnar ärendet orörd.
STATES = [
    "En text har alltid ett av fyra lägen.",
    "Raden säger i en hel mening vilket läge sidans texter har.",
    "I de tre första lägena står mitt namn, {owner}, i hela meningen.",
    "I det fjärde läget nämner hela meningen inget namn.",
    "Märket är kortare och nämner aldrig mitt namn.",
    "Sist på den här sidan står varje märke bredvid hela meningen.",
]

# Klassen som programmet ger raden och märket i det fjärde läget, skriven av AI och inte granskad.
UNREVIEWED = "authorship-ai-unreviewed"

BOX = re.compile(r'<span class="term-box".*?</span>\s*</span>', flags=re.S)
STATE_ITEM = re.compile(
    r'<li><span class="authorship authorship-mark authorship-([a-z-]+)">(.*?)</span>(.*?)</li>', flags=re.S
)

LINE = re.compile(r'<p class="authorship authorship-line ([a-z-]+)">(.*?)</p>', flags=re.S)
MARK = re.compile(r'<span class="authorship authorship-mark ([a-z-]+)">(.*?)</span>', flags=re.S)

failures = []


def fail(message):
    failures.append(message)


def text_of(fragment):
    """Texten läsaren ser i en bit HTML: rutorna och taggarna bort, tecknen avkodade, blanktecknen samlade."""
    fragment = BOX.sub("", fragment)
    return re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", "", fragment))).strip()


def sentences_of(text):
    """Styckets meningar. En punkt inuti gestaltadet.se delar inte, eftersom inget blanktecken följer den."""
    return [part.strip() for part in re.split(r"(?<=[.!?])\s+", text) if part.strip()]


def check_source(store):
    """Markdownfilen: filhuvudet och alla rader utom de två styckena är som på basen."""
    lines = (store / SOURCE).read_text(encoding="utf-8").split("\n")
    if lines[: len(HEADER)] != HEADER:
        fail(f"{SOURCE}: filhuvudets authorship är ändrat: {lines[1:6]}")
    rest = [line for number, line in enumerate(lines) if number not in (INTRO_LINE, STATES_LINE)]
    digest = hashlib.sha256("\n".join(rest).encode("utf-8")).hexdigest()
    print(f"övriga rader i {SOURCE}: sha256 {digest}")
    if digest != REST_SHA256:
        fail(f"{SOURCE}: en annan rad än de två styckena är ändrad sedan basen")

    listed = subprocess.run(
        [INTERLINGUA, "text", "unapproved", str(store)], check=True, stdout=subprocess.PIPE, text=True
    ).stdout.splitlines()
    mine = [line for line in listed if line.startswith(SOURCE)]
    print(f"text unapproved: {mine[0] if mine else 'sidan räknas inte upp'}")
    if not mine:
        fail("interlingua text unapproved räknar inte upp sidan: ett godkännande är inskrivet")


def check_wording(name, paragraph, expected):
    """Stycket har de kontrollerade meningarna, i samma ordning, och inga andra."""
    print(f"{name}: {paragraph}")
    found = sentences_of(paragraph)
    for sentence in found:
        if sentence not in expected:
            fail(f"{name} har en mening som inte är kontrollerad: {sentence!r}")
    for sentence in expected:
        if sentence not in found:
            fail(f"{name} saknar meningen {sentence!r}")
    if sorted(found) == sorted(expected) and found != expected:
        fail(f"{name} har meningarna i en annan ordning än den kontrollerade")


def main_of(page_file):
    """Sidans huvuddel, eller None med ett fel när sidan saknar den."""
    part = re.search(r"<main\b.*?</main>", page_file.read_text(encoding="utf-8"), flags=re.S)
    if not part:
        fail(f"{page_file.name} i {page_file.parent.name}: sidan saknar sin huvuddel <main>")
        return None
    return part.group(0)


def check_site(folder, owner):
    """Raderna och märkena på hela den byggda sajten, mot det meningarna påstår."""
    with_texts = with_line = lines = marks = 0
    for page_file in sorted(folder.rglob("index.html")):
        page = page_file.read_text(encoding="utf-8")
        page_lines, page_marks = LINE.findall(page), MARK.findall(page)
        if not page_lines and not page_marks:
            continue
        where = page_file.parent.relative_to(folder)
        with_texts += 1
        with_line += bool(page_lines)
        lines += len(page_lines)
        marks += len(page_marks)
        for state, line in page_lines:
            line = text_of(line)
            if state == UNREVIEWED and owner in line:
                fail(f"{where}: raden i det fjärde läget nämner namnet: {line!r}")
            if state != UNREVIEWED and owner not in line:
                fail(f"{where}: raden i ett av de tre första lägena nämner inte namnet: {line!r}")
        for state, mark in page_marks:
            if owner in text_of(mark):
                fail(f"{where}: ett märke nämner namnet: {text_of(mark)!r}")
    print(f"sidor med märkta texter: {with_texts}, varav {with_line} har en rad; {lines} rader och {marks} märken lästa")
    if not 2 * with_line > with_texts:
        fail(f"raden står inte oftast på en sida med märkta texter: {with_line} av {with_texts} sidor")

    document = main_of(folder / "document" / SOURCE / "index.html")
    if document is not None:
        tail = LINE.search(document)
        after = text_of(document[tail.end() :]) if tail else None
        print(f"artikelns egen sida: raden {'står sist, efter texterna' if after == '' else 'står inte sist'}")
        if after != "":
            fail("på artikelns egen sida står raden inte efter sidans texter")


def check_list(body, owner):
    """Programmets lista sist på sidan: märket utan namn, hela meningen med namn i de tre första lägena."""
    items = STATE_ITEM.findall(body)
    if len(items) != 4:
        fail(f"programmets lista har {len(items)} märken, väntat 4")
        return
    for number, (state, mark, sentence) in enumerate(items, start=1):
        mark, sentence = text_of(mark), text_of(sentence).lstrip("– ").strip()
        print(f"läge {number} ({state}): märket [{mark}], hela meningen [{sentence}]")
        if owner in mark:
            fail(f"märket för läge {number} nämner namnet, men texten säger att det inte gör det: {mark!r}")
        if number <= 3 and owner not in sentence:
            fail(f"hela meningen för läge {number} nämner inte namnet, men texten säger att den gör det: {sentence!r}")
        if number == 4 and owner in sentence:
            fail(f"hela meningen för läge 4 nämner namnet, men texten säger att den inte gör det: {sentence!r}")


def main():
    store = Path(sys.argv[1] if len(sys.argv) > 1 else ".").resolve()
    owner_line = re.search(r"^owner:\s*(.+)$", (store / "settings.yaml").read_text(encoding="utf-8"), flags=re.M)
    if not owner_line:
        fail("settings.yaml namnger ingen owner, så märkningen är avstängd")
        return
    owner = owner_line.group(1).strip()

    check_source(store)

    with tempfile.TemporaryDirectory(prefix="issue-341-") as scratch:
        folder = Path(scratch) / "site"
        subprocess.run([INTERLINGUA, "publish", str(store), str(folder)], check=True, stdout=subprocess.DEVNULL)
        if not (folder / PAGE).exists():
            fail(f"{PAGE}: publish skrev ingen sida")
            return
        body = main_of(folder / PAGE)
        if body is None:
            return
        check_site(folder, owner)

    labels = re.findall(r"\w*etikett\w*", text_of(body), flags=re.I)
    print(f"ordet etikett på sidan: {len(labels)} gånger {labels if labels else ''}".rstrip())
    if labels:
        fail(f"ordet etikett står kvar på sidan: {labels}")

    intro = re.search(r"</h1>\s*<p>(.*?)</p>", body, flags=re.S)
    states = re.search(r"<h2>De fyra lägena</h2>\s*<p>(.*?)</p>", body, flags=re.S)
    if not intro or not states:
        fail("sidan saknar inledningen eller stycket under De fyra lägena")
        return
    check_wording("inledningen", text_of(intro.group(1)), INTRO)
    check_wording("stycket under De fyra lägena", text_of(states.group(1)), [s.format(owner=owner) for s in STATES])
    check_list(body, owner)


main()
if failures:
    print("FALLER:")
    for failure in failures:
        print(f"- {failure}")
    sys.exit(1)
print("HÅLLER")
