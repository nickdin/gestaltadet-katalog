"""issue-341-raden.py: prov för ärende #341, kört från lagrets rot.

Sidan Så märks texterna ska beskriva det sajten visar: en rad för hela sidan och ett
kort märke vid en text som avviker från raden. Namnet står i hela meningen i de tre
första lägena och aldrig i märket.

Provet publicerar lagret till en tom mapp med `interlingua publish` och läser sidan
som besökaren får, authorship/index.html. Sist på den sidan lägger programmet själv
till en lista där varje märke står bredvid sin hela mening. Provet jämför det texten
säger med den listan. Det läser också markdownfilen, för att se att inget annat än de
två ställena är ändrat.

Provet faller (slutkod 1) om

- publish inte skrev sidan,
- ordet etikett står kvar på sidan i någon böjning,
- inledningen inte säger rad, märke och avviker, eller har tappat sina två sista
  meningar, som ärendet lämnar orörda,
- stycket under De fyra lägena saknar meningen om att det finns fyra lägen, inte
  säger att mitt namn står i hela meningen i de tre första lägena, inte säger att
  det fjärde läget saknar namn, eller inte säger att märket saknar namn,
- någon mening i de två styckena säger emot det: ett märke med namn, eller ett
  fjärde läge med namn,
- programmets lista säger något annat än texten: ett märke som nämner ägarens
  namn, en hel mening utan namnet i något av de tre första lägena, eller en hel
  mening med namnet i det fjärde,
- någon annan rad i markdownfilen än de två styckena är ändrad sedan basen,
- filhuvudets authorship är ändrat, eller `interlingua text unapproved` inte längre
  räknar upp sidan som ändrad sedan godkännandet.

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

# Inledningens två sista meningar, som ärendet lämnar orörda.
INTRO_TAIL = (
    "Nästan all text här är skriven av AI: jag bestämmer innehållet, och AI formulerar det. "
    "Du ska därför kunna se om en text är min egen ord för ord eller en formulering som jag ännu inte har läst."
)
# Styckets första mening under De fyra lägena, som ärendet lämnar orörd.
STATES_HEAD = "En text har alltid ett av fyra lägen."

DENIALS = ("inget", "aldrig", "inte")

BOX = re.compile(r'<span class="term-box".*?</span>\s*</span>', flags=re.S)
STATE_ITEM = re.compile(
    r'<li><span class="authorship authorship-mark authorship-([a-z-]+)">(.*?)</span>(.*?)</li>', flags=re.S
)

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


def denies(sentence):
    return any(re.search(rf"(?<!\w){word}(?!\w)", sentence.lower()) for word in DENIALS)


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
        [INTERLINGUA, "text", "unapproved", str(store)], capture_output=True, text=True
    ).stdout.splitlines()
    mine = [line for line in listed if line.startswith(SOURCE)]
    print(f"text unapproved: {mine[0] if mine else 'sidan räknas inte upp'}")
    if not mine:
        fail("interlingua text unapproved räknar inte upp sidan: ett godkännande är inskrivet")


def check_intro(intro):
    print(f"inledningen: {intro}")
    if not intro.endswith(INTRO_TAIL):
        fail("inledningen har tappat eller ändrat sina två sista meningar")
    written = intro[: -len(INTRO_TAIL)] if intro.endswith(INTRO_TAIL) else intro
    lowered = written.lower()
    for word in ("rad", "märke", "avviker"):
        if not re.search(rf"(?<!\w){word}(?!\w)", lowered):
            fail(f"inledningen säger inte ordet {word!r}")
    if not any("rad" in s.lower() and "sida" in s.lower() for s in sentences_of(written)):
        fail("inledningen säger inte i en och samma mening att sidan har en rad")
    if not any("märke" in s.lower() and "avviker" in s.lower() for s in sentences_of(written)):
        fail("inledningen säger inte i en och samma mening att en text som avviker har ett märke")
    return sentences_of(written)


def check_states(paragraph, owner):
    print(f"stycket under De fyra lägena: {paragraph}")
    sentences = sentences_of(paragraph)
    if not sentences or sentences[0] != STATES_HEAD:
        fail(f"stycket under De fyra lägena börjar inte med meningen {STATES_HEAD!r}")

    named = [s for s in sentences if owner in s]
    if len(named) != 1:
        fail(f"namnet {owner} står i {len(named)} meningar i stycket under De fyra lägena, väntat 1")
    for sentence in named:
        lowered = sentence.lower()
        if "hela meningen" not in lowered or "tre första lägena" not in lowered or denies(sentence):
            fail(f"meningen med namnet säger inte att det står i hela meningen i de tre första lägena: {sentence!r}")
        if "märke" in lowered:
            fail(f"meningen med namnet nämner märket: {sentence!r}")

    fourth = [s for s in sentences if "fjärde läget" in s.lower()]
    if not any("namn" in s.lower() and denies(s) for s in fourth):
        fail("stycket säger inte att det fjärde läget saknar namn")
    return sentences


def check_no_contradiction(sentences):
    """Ingen mening i de två styckena ger märket eller det fjärde läget ett namn."""
    mark_denied = False
    for sentence in sentences:
        lowered = sentence.lower()
        if re.search(r"(?<!\w)märke[nt]?(?!\w)", lowered) and "namn" in lowered:
            if denies(sentence):
                mark_denied = True
            else:
                fail(f"en mening säger att märket nämner namnet: {sentence!r}")
        if "fjärde läget" in lowered and "namn" in lowered and not denies(sentence):
            fail(f"en mening säger att det fjärde läget nämner ett namn: {sentence!r}")
    if not mark_denied:
        fail("ingen mening säger att märket saknar namn")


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
        page_file = folder / PAGE
        if not page_file.exists():
            fail(f"{PAGE}: publish skrev ingen sida")
            return
        page = page_file.read_text(encoding="utf-8")

    main_part = re.search(r"<main\b.*?</main>", page, flags=re.S)
    body = main_part.group(0) if main_part else page

    labels = re.findall(r"\w*etikett\w*", text_of(body), flags=re.I)
    print(f"ordet etikett på sidan: {len(labels)} gånger {labels if labels else ''}".rstrip())
    if labels:
        fail(f"ordet etikett står kvar på sidan: {labels}")

    intro = re.search(r"</h1>\s*<p>(.*?)</p>", body, flags=re.S)
    states = re.search(r"<h2>De fyra lägena</h2>\s*<p>(.*?)</p>", body, flags=re.S)
    if not intro or not states:
        fail("sidan saknar inledningen eller stycket under De fyra lägena")
        return
    sentences = check_intro(text_of(intro.group(1))) + check_states(text_of(states.group(1)), owner)
    check_no_contradiction(sentences)
    check_list(body, owner)


main()
if failures:
    print("FALLER:")
    for failure in failures:
        print(f"- {failure}")
    sys.exit(1)
print("HÅLLER")
