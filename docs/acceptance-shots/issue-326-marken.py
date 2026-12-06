"""issue-326-marken.py: prov för ärende #326, kört från lagrets rot.

Provet publicerar lagret till en tom mapp med `interlingua publish` och läser sidan
som publish skrev för docs/verksamhetsformagan-och-dess-grannar.md. Det läser alltså
det besökaren får, inte markdownfilen.

Sajten lägger en ruta med ett begrepps definition på varje ord som är en term i
katalogen. Ett sådant ord är ett märkt ord: <span class="term-mark"> med begreppets
länk i rutan. Provet räknar de märkta orden för Styrbeslut (C-019), Bedömning (C-185),
Ärendebeslut (C-181) och Enhet (C-080), och de vanliga länkarna till samma fyra begrepp.

Provet faller (slutkod 1) om

- publish inte skrev någon sida för dokumentet,
- något annat ord än beslutar i meningen om portföljens ägare är märkt som
  Styrbeslut (C-019), eller det ordet inte är märkt,
- sidan har en vanlig länk till Styrbeslut (C-019) eller Bedömning (C-185), för då
  pekar ordet fortfarande på fel begrepp fast rutan är borta,
- något ord är märkt som Bedömning (C-185),
- något ord är märkt som Enhet (C-080), för artikeln menar en organisationsenhet
  varje gång den säger enhet,
- något av de tre namnen saknas eller står ett annat antal gånger än förut: steget
  få beslut tre gånger, informationsobjektet Beslut om bidrag en gång och förmågan
  Bedömning av rätt till bidrag tre gånger.

Körning: python3 docs/acceptance-shots/issue-326-marken.py [lagrets mapp]
"""
import html
import re
import subprocess
import sys
import tempfile
from pathlib import Path

INTERLINGUA = "/home/nickdin/Devbox/interlingua/.venv/bin/interlingua"
SOURCE = "docs/verksamhetsformagan-och-dess-grannar.md"
# Sidan som publish skriver för dokumentet, räknat från den publicerade mappen.
PAGE = Path("document") / SOURCE / "index.html"

CONCEPTS = {
    "C-019": "Styrbeslut (C-019)",
    "C-185": "Bedömning (C-185)",
    "C-181": "Ärendebeslut (C-181)",
    "C-080": "Enhet (C-080)",
}

# Det enda ord som ska vara märkt som Styrbeslut (C-019), och orden närmast före det.
KEPT_WORD = "beslutar"
KEPT_BEFORE = "Portföljens ägare"

# Namnen som står kvar, och hur många gånger sidan ska säga vart och ett.
NAMES = {"få beslut": 3, "Beslut om bidrag": 1, "Bedömning av rätt till bidrag": 3}

BOX = re.compile(r'<span class="term-box".*?</span>\s*</span>', flags=re.S)
MARK = re.compile(
    r'<span class="term-mark"[^>]*>([^<]*)<span class="term-box"[^>]*><a href="[^"]*file/(C-\d+)/index\.html">'
)
LINK = re.compile(r'<a href="[^"]*file/(C-\d+)/index\.html">(.*?)</a>', flags=re.S)

failures = []


def fail(message):
    failures.append(message)


def text_of(fragment):
    """Texten läsaren ser i en bit HTML: rutorna och taggarna bort, tecknen avkodade, blanktecknen samlade."""
    fragment = BOX.sub("", fragment)
    return re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", "", fragment))).strip()


def marks_of(body):
    """Varje märkt ord på sidan: begreppets id, ordet och texten närmast före och efter."""
    found = []
    for match in MARK.finditer(body):
        box = BOX.match(body, match.end(1))
        after_start = box.end() if box else match.end()
        before = text_of(body[max(0, match.start() - 1500) : match.start()])[-40:]
        after = text_of(body[after_start : after_start + 1500])[:30]
        found.append((match.group(2), html.unescape(match.group(1)), before, after))
    return found


def links_of(body):
    """Varje vanlig länk till ett begrepp i löptexten: begreppets id och länkens text. Länken i en ruta räknas inte."""
    return [(match.group(1), text_of(match.group(2))) for match in LINK.finditer(BOX.sub("", body))]


def main():
    store = Path(sys.argv[1] if len(sys.argv) > 1 else ".").resolve()

    with tempfile.TemporaryDirectory(prefix="issue-326-") as scratch:
        folder = Path(scratch) / "site"
        subprocess.run([INTERLINGUA, "publish", str(store), str(folder)], check=True, stdout=subprocess.DEVNULL)
        page_file = folder / PAGE
        if not page_file.exists():
            fail(f"{PAGE}: publish skrev ingen sida för dokumentet")
            return
        page = page_file.read_text(encoding="utf-8")

    main_part = re.search(r"<main\b.*?</main>", page, flags=re.S)
    body = main_part.group(0) if main_part else page

    marks = marks_of(body)
    links = links_of(body)
    for concept_id, name in CONCEPTS.items():
        marked = [mark for mark in marks if mark[0] == concept_id]
        linked = [link for link in links if link[0] == concept_id]
        print(f"{name}: {len(marked)} märkta ord, {len(linked)} länkar")
        for _, word, before, after in marked:
            print(f"  märkt: …{before} [{word}] {after}…")
        for _, text in linked:
            print(f"  länk: [{text}]")

    for concept_id, word, before, after in marks:
        if concept_id == "C-019" and not (word == KEPT_WORD and before.endswith(KEPT_BEFORE)):
            fail(f"ordet {word!r} är märkt som {CONCEPTS['C-019']}: …{before} [{word}] {after}…")
        if concept_id in ("C-185", "C-080"):
            fail(f"ordet {word!r} är märkt som {CONCEPTS[concept_id]}: …{before} [{word}] {after}…")
    kept = [mark for mark in marks if mark[0] == "C-019" and mark[1] == KEPT_WORD and mark[2].endswith(KEPT_BEFORE)]
    if len(kept) != 1:
        fail(f"ordet {KEPT_WORD!r} efter {KEPT_BEFORE!r} är märkt som {CONCEPTS['C-019']} {len(kept)} gånger, väntat 1")
    for concept_id in ("C-019", "C-185"):
        for linked_id, text in links:
            if linked_id == concept_id:
                fail(f"sidan länkar ordet {text!r} till {CONCEPTS[concept_id]}")

    seen = text_of(body)
    for name, expected in NAMES.items():
        count = len(re.findall(rf"(?<!\w){re.escape(name)}(?!\w)", seen))
        print(f"namnet {name}: {count} gånger")
        if count != expected:
            fail(f"namnet {name!r} står {count} gånger på sidan, väntat {expected}")


main()
if failures:
    print("FALLER:")
    for failure in failures:
        print(f"- {failure}")
    sys.exit(1)
print("HÅLLER")
