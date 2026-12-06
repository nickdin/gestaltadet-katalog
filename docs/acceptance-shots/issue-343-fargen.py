"""Prov för ärende #343: beslut 39 och docs/grafisk-profil.css säger samma sak om märkningens färger, och det stämmer med den byggda sidan.

Körs från lagrets rot: python3 docs/acceptance-shots/issue-343-fargen.py [rot]
Utan argument läser provet lagret i arbetskatalogen. Med ett argument läser det lagret i den
mappen, till exempel en kopia av basen eller en felaktig kopia av grenen.

Provet kopierar lagret till en tillfällig mapp utanför lagret. I kopian, och bara där, skriver
det tre godkännanden med interlingua text record, så att sajten visar ett märke för vart och
ett av de fyra lägena. Det publicerar kopian med interlingua publish till samma tillfälliga
mapp. Sedan öppnar det sex byggda sidor i /usr/bin/chromium --headless och läser den färg
webbläsaren räknat fram för raden och för varje märke. Sidorna visas i ljust läge.

Provet jämför sedan tre saker med färgerna:

1. Sidan. Raden och märkena för de tre lägena utom AI · inte granskad har en och samma färg.
   Raden och märket för AI · inte granskad har också en och samma färg. Båda färgerna är grå
   och ligger mellan sidans textfärg och dess bakgrund: dämpade, ingen varningsfärg.
2. Beslut 39. Har AI · inte granskad en annan färg än de andra lägena ska beslutet säga det,
   och inte säga att märket har samma färg som raden. Har alla lägen samma färg ska beslutet
   inte tala om en egen färg.
3. Stilmallen. Har AI · inte granskad en annan färg ska regeln i docs/grafisk-profil.css
   finnas, och kommentaren ovanför den ska tala om raden och märket och säga samma sak som
   beslutet. Har alla lägen samma färg gör regeln ingenting, och provet säger det.

Slutkod 0 och raden HÅLLER när allt stämmer, annars slutkod 1 och raden FALLER med felen.
"""

import json
import re
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

INTERLINGUA = "/home/nickdin/Devbox/interlingua/.venv/bin/interlingua"
CHROMIUM = "/usr/bin/chromium"
DECISION = "docs/adr/0039-varje-text-pa-sajten-sager-vem-som-skrivit-den-och-om-agaren-godkant-den.md"
THEME = "docs/grafisk-profil.css"
RULE = ".authorship-ai-unreviewed a"

# Godkännandena som provet skriver i kopian: texten, läget och dagen.
APPROVALS = [
    ("C-003:definition", "owner", None),
    ("C-006:remark", "owner-ai-edited", "2026-11-24"),
    ("C-007:definition", "ai-approved", "2026-11-24"),
]

# Sidorna som provet öppnar, räknat från den publicerade mappen.
PAGES = [
    "index.html",
    "file/C-001/index.html",
    "file/C-003/index.html",
    "file/C-006/index.html",
    "file/C-007/index.html",
    "authorship/index.html",
]

STATES = {
    "authorship-owner": "Utan AI",
    "authorship-owner-ai-edited": "AI-redigerad",
    "authorship-ai-approved": "AI · godkänd",
    "authorship-ai-unreviewed": "AI · inte granskad",
}
UNREVIEWED = "authorship-ai-unreviewed"

# Orden som beslut 39 och stilmallens kommentar ska ha när AI · inte granskad har en egen färg.
DECISION_OWN = "har en egen dämpad färg"
DECISION_SAME = "i samma dämpade textfärg som raden"
DECISION_PAGE = "På sidan Så märks texterna har alla fyra märkena samma färg"
COMMENT_NEEDS = ("Raden och märket", "egen dämpad färg", "ingen varningsfärg")
COMMENT_OLD = ("Etiketten", "länkfärgen")

MEASURE = """
<script>
(function () {
  var rows = [];
  document.querySelectorAll('.authorship-line, .authorship-mark').forEach(function (element) {
    var link = element.querySelector('a');
    var shown = link || element;
    rows.push({
      kind: element.classList.contains('authorship-line') ? 'rad' : 'märke',
      state: Array.from(element.classList).filter(function (name) {
        return name.indexOf('authorship-') === 0 && name !== 'authorship-line' && name !== 'authorship-mark';
      })[0],
      link: Boolean(link),
      color: getComputedStyle(shown).color
    });
  });
  var body = getComputedStyle(document.body);
  var out = document.createElement('pre');
  out.id = 'issue-343';
  out.textContent = JSON.stringify({rows: rows, text: body.color, background: body.backgroundColor});
  document.body.appendChild(out);
})();
</script>
"""


def git(store: Path, *args: str) -> None:
    subprocess.run(
        ["git", "-c", "user.name=prov", "-c", "user.email=prov@example.invalid", *args],
        cwd=store,
        check=True,
        capture_output=True,
    )


def tool(*args: str) -> None:
    result = subprocess.run([INTERLINGUA, *args], capture_output=True, text=True)
    if result.returncode != 0:
        sys.exit(f"interlingua {' '.join(args)} gav slutkod {result.returncode}: {result.stdout}{result.stderr}")


def build(root: Path, scratch: Path) -> Path:
    """Kopian av lagret med provets godkännanden, publicerad i den tillfälliga mappen. Lagret självt rörs inte."""
    store = scratch / "lager"
    shutil.copytree(root, store, ignore=shutil.ignore_patterns(".git"))
    git(store, "init", "-q", "-b", "main")
    git(store, "add", "-A")
    git(store, "commit", "-q", "-m", "kopia av lagret")
    for address, state, day in APPROVALS:
        tool("text", "record", str(store), address, "--state", state, *(["--approved", day] if day else []))
        git(store, "add", "-A")
        git(store, "commit", "-q", "-m", f"godkännande {address}")
    site = scratch / "sajt"
    tool("publish", str(store), str(site))
    return site


def channels(colour: str) -> tuple[int, int, int]:
    """Färgens röda, gröna och blå del, 0–255, ur rgb(…) eller color(srgb …)."""
    numbers = [float(number) for number in re.findall(r"[\d.]+", colour.split("(", 1)[1])][:3]
    if colour.startswith("color("):
        numbers = [number * 255 for number in numbers]
    return tuple(round(number) for number in numbers)


def measure(site: Path, page: str) -> dict:
    """Färgerna på en byggd sida, så som headless Chromium räknar fram dem."""
    source = site / page
    copy = source.with_name("issue-343.html")
    copy.write_text(source.read_text(encoding="utf-8").replace("</body>", MEASURE + "</body>"), encoding="utf-8")
    run = subprocess.run(
        [CHROMIUM, "--headless", "--no-sandbox", "--disable-gpu", "--dump-dom", f"file://{copy}"],
        capture_output=True,
        text=True,
    )
    found = re.search(r'<pre id="issue-343">(.*?)</pre>', run.stdout, flags=re.S)
    if not found:
        sys.exit(f"{CHROMIUM} gav inga färger för {page} (slutkod {run.returncode}): {run.stderr[-500:]}")
    return json.loads(found.group(1).replace("&quot;", '"').replace("&amp;", "&"))


def name(colour: tuple[int, int, int]) -> str:
    return "rgb({}, {}, {})".format(*colour)


def comment_above_rule(theme: str) -> str | None:
    """Kommentaren närmast ovanför regeln i stilmallen, eller None när regeln inte finns."""
    found = re.search(r"/\*((?:(?!\*/).)*)\*/\s*" + re.escape(RULE) + r"\s*\{", theme, flags=re.S)
    if found:
        return re.sub(r"\s+", " ", found.group(1)).strip()
    return "" if RULE in theme else None


def main() -> int:
    root = (Path(sys.argv[1]) if len(sys.argv) > 1 else Path.cwd()).resolve()
    if not Path(CHROMIUM).exists():
        sys.exit(f"{CHROMIUM} finns inte, och utan den kan färgerna inte läsas")
    faults: list[str] = []

    linked: dict[str, set] = {}
    plain: dict[str, set] = {}
    text = background = None
    with tempfile.TemporaryDirectory(prefix="issue-343-") as scratch:
        site = build(root, Path(scratch))
        for page in PAGES:
            result = measure(site, page)
            text, background = channels(result["text"]), channels(result["background"])
            for row in result["rows"]:
                colour = channels(row["color"])
                print(f"{page}: {row['kind']} {STATES[row['state']]}, {'länk' if row['link'] else 'utan länk'}: {name(colour)}")
                (linked if row["link"] else plain).setdefault(row["state"], set()).add((row["kind"], colour))
    print(f"sidans textfärg {name(text)}, sidans bakgrund {name(background)}")

    for state, label in STATES.items():
        if "märke" not in {kind for kind, _ in linked.get(state, set())}:
            faults.append(f"sidan: inget märke med länk för läget {label} är läst")
    others = {colour for state in STATES if state != UNREVIEWED for _, colour in linked.get(state, set())}
    unreviewed = {colour for _, colour in linked.get(UNREVIEWED, set())}
    if {kind for kind, _ in linked.get(UNREVIEWED, set())} != {"rad", "märke"}:
        faults.append("sidan: raden och märket för AI · inte granskad är inte båda lästa")
    if len(others) != 1:
        faults.append(f"sidan: raden och märkena för de tre andra lägena har {len(others)} färger, väntat 1: {sorted(map(name, others))}")
    if len(unreviewed) != 1:
        faults.append(f"sidan: raden och märket för AI · inte granskad har {len(unreviewed)} färger, väntat 1: {sorted(map(name, unreviewed))}")
    low, high = sorted([sum(text), sum(background)])
    for colour in sorted(others | unreviewed):
        if max(colour) - min(colour) > 24:
            faults.append(f"sidan: färgen {name(colour)} är inte grå, och en varningsfärg är inte dämpad")
        if not low < sum(colour) < high:
            faults.append(f"sidan: färgen {name(colour)} ligger inte mellan textfärgen och bakgrunden")
    own_colour = unreviewed != others
    without_link = {colour for marks in plain.values() for _, colour in marks}
    page_same = len(plain) == len(STATES) and len(without_link) == 1
    print(f"AI · inte granskad: {sorted(map(name, unreviewed))}; de tre andra lägena: {sorted(map(name, others))}; Så märks texterna, märkena utan länk: {sorted(map(name, without_link))}")

    decision = (root / DECISION).read_text(encoding="utf-8")
    theme = (root / THEME).read_text(encoding="utf-8")
    comment = comment_above_rule(theme)
    if own_colour:
        if DECISION_OWN not in decision:
            faults.append(f"beslut 39: sidan ger AI · inte granskad en egen färg, men orden «{DECISION_OWN}» saknas")
        if DECISION_SAME in decision:
            faults.append(f"beslut 39: sidan ger AI · inte granskad en egen färg, men beslutet säger «{DECISION_SAME}»")
        if comment is None:
            faults.append(f"stilmallen: regeln {RULE} saknas")
        else:
            for words in COMMENT_NEEDS:
                if words not in comment:
                    faults.append(f"stilmallen: kommentaren ovanför regeln saknar orden «{words}»")
            for words in COMMENT_OLD:
                if words in comment:
                    faults.append(f"stilmallen: kommentaren ovanför regeln säger «{words}», som inte stämmer med beslut 39")
    else:
        if DECISION_OWN in decision:
            faults.append(f"beslut 39: beslutet säger «{DECISION_OWN}», men på sidan har alla fyra lägena samma färg")
        if comment is not None:
            faults.append(f"stilmallen: regeln {RULE} finns men ändrar ingen färg på sidan")
    if (DECISION_PAGE in decision) != page_same:
        faults.append(
            f"beslut 39: orden «{DECISION_PAGE}» {'står' if DECISION_PAGE in decision else 'saknas'}, "
            f"men på sidan Så märks texterna har märkena {len(without_link)} färger"
        )

    if faults:
        print("FALLER:")
        for fault in faults:
            print(f"- {fault}")
        return 1
    print("HÅLLER: beslut 39 och stilmallen säger samma sak om färgerna som den byggda sidan visar")
    return 0


if __name__ == "__main__":
    sys.exit(main())
