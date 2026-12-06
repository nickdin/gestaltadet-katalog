"""Prov för ärende #250: beslut 39 säger hur märkningen visas, en rad per sida och korta märken.

Körs från lagrets rot: python3 docs/acceptance-shots/issue-250-markningen.py [rot]
Utan argument läser provet lagret i arbetskatalogen. Med ett argument läser det lagret
i den mappen, till exempel en kopia av basen eller en felaktig kopia av grenen.

Provet jämför beslut 39 med en byggd sajt (#342). Det kopierar lagret till en tillfällig
mapp utanför lagret. I kopian, och bara där, skriver det åtta godkännanden med
interlingua text record, så att sajten får en sida för vart och ett av de fall beslutet
beskriver:

- startsidan, där ett avsnitt avviker från de andra,
- tre begreppssidor där en text avviker, en för vart och ett av de tre andra märkena,
- en begreppssida där alla texter har samma läge och samma dag,
- en begreppssida där texterna är godkända två olika dagar,
- en begreppssida där två lägen har lika många texter,
- en mappningstabell, som är en enda märkt text,
- ritningssidan och sidan Så märks texterna.

Provet publicerar kopian med interlingua publish till samma tillfälliga mapp. Ur sidornas
HTML läser det raden (authorship-line) och märkena (authorship-mark). Exemplen i beslut 39
står i kursiv i beslutets punkter, och provet jämför dem med det sajten visar. Ett datum
skrivs som ÅÅÅÅ-MM-DD och ägarens namn som orden ägarens namn på båda sidor, så att
jämförelsen gäller orden och inte dagen eller personen.

Provet läser också beslutets punkter under rubriken Beslut. En punkt börjar med "- **" och
räcker fram till nästa punkt eller nästa rubrik. Det som HTML inte visar i ord, till exempel
att raden talar för det läge som flest texter har, kräver provet som ord i punkten. Punkten
Varje text har ett av fyra lägen jämförs rad för rad med issue-250-golden.txt, som är
punkten så som den stod på basen för #250.

Slutkod 0 och raden HÅLLER när allt stämmer, annars slutkod 1 och raden FALLER med felen.
"""

import html
import re
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

INTERLINGUA = "/home/nickdin/Devbox/interlingua/.venv/bin/interlingua"
DECISION = "docs/adr/0039-varje-text-pa-sajten-sager-vem-som-skrivit-den-och-om-agaren-godkant-den.md"
GOLDEN = Path(__file__).with_name("issue-250-golden.txt")

# Godkännandena som provet skriver i kopian: texten, läget och dagen.
APPROVALS = [
    ("C-003:definition", "owner", None),
    ("C-006:remark", "owner-ai-edited", "2026-11-24"),
    ("C-008:examples", "ai-approved", "2026-11-24"),
    ("C-001:definition", "ai-approved", "2026-11-24"),
    ("C-001:remark", "ai-approved", "2026-11-24"),
    ("C-002:definition", "owner-ai-edited", "2026-11-20"),
    ("C-002:remark", "owner-ai-edited", "2026-11-24"),
    ("C-007:definition", "ai-approved", "2026-11-24"),
]

# Sidorna som provet läser, räknat från den publicerade mappen, och fallet var och en visar.
START = "index.html"  # startsidan: fyra avsnitt godkända samma dag, ett inte granskat
DEVIATING = {  # en text avviker: läget på den avvikande texten -> sidan
    "owner": "file/C-003/index.html",  # definitionen
    "owner-ai-edited": "file/C-006/index.html",  # anmärkningen
    "ai-approved": "file/C-008/index.html",  # exemplen
    "ai-unreviewed": START,
}
ALL_SAME = "file/C-001/index.html"  # två texter, båda godkända samma dag
TWO_DATES = "file/C-002/index.html"  # två texter i samma läge, godkända olika dagar
TIE = "file/C-007/index.html"  # två texter, en godkänd och en inte granskad
SINGLE = "mapping/archimate/index.html"  # en mappningstabell: en enda märkt text
DRAWINGS = "drawings/index.html"
STATES_PAGE = "authorship/index.html"  # Så märks texterna
STATE_ORDER = ["owner", "owner-ai-edited", "ai-approved", "ai-unreviewed"]

LINE = re.compile(r'<p class="authorship authorship-line authorship-([\w-]+)">(.*?)</p>', flags=re.S)
MARK = re.compile(r'<span class="authorship authorship-mark authorship-([\w-]+)">(.*?)</span>', flags=re.S)
STATE_ROW = re.compile(r'<li><span class="authorship authorship-mark authorship-([\w-]+)">(.*?)</span>(.*?)</li>', flags=re.S)
LINKS_TO_STATES_PAGE = re.compile(r'<a href="[^"]*authorship/index\.html">')
DATE = re.compile(r"\d{4}-\d{2}-\d{2}")
ITALIC = re.compile(r"\*([^*]+)\*")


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


def owner_of(root: Path) -> str:
    """Ägarens namn så som settings.yaml skriver det."""
    for line in (root / "settings.yaml").read_text(encoding="utf-8").split("\n"):
        if line.startswith("owner:"):
            return line.split(":", 1)[1].strip().strip("\"'")
    sys.exit("settings.yaml namnger ingen ägare, och då visar sajten ingen märkning")


def text_of(fragment: str) -> str:
    """Texten läsaren ser i en bit HTML: taggarna bort, tecknen avkodade, blanktecknen samlade."""
    return re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", "", fragment))).strip()


def bullets(text: str) -> dict[str, list[str]]:
    """Beslutets punkter: punktens fetstilta inledning utan punkt -> punktens rader."""
    found: dict[str, list[str]] = {}
    current = None
    for line in text.split("\n"):
        if line.startswith("- **"):
            title = line[4:].split("**", 1)[0].rstrip(".")
            current = found.setdefault(title, [])
            current.append(line)
        elif line.startswith("#"):
            current = None
        elif current is not None:
            current.append(line)
    for lines in found.values():
        while lines and not lines[-1].strip():
            lines.pop()
    return found


def examples(body: str) -> list[str]:
    """Exemplen i en punkt: det som står i kursiv, utan punktens fetstilta inledning."""
    return ITALIC.findall(body.replace("**", ""))


def require(faults: list[str], body: str, phrase: str, what: str) -> None:
    if phrase not in body:
        faults.append(f"{what}: orden «{phrase}» saknas")


def main() -> int:
    root = (Path(sys.argv[1]) if len(sys.argv) > 1 else Path.cwd()).resolve()
    owner = owner_of(root)
    text = (root / DECISION).read_text(encoding="utf-8")
    found = bullets(text)
    faults: list[str] = []

    def same(words: str) -> str:
        """Orden med datum och ägarens namn skrivna på ett sätt, lika för beslutet och sajten."""
        return DATE.sub("ÅÅÅÅ-MM-DD", re.sub(r"\s+", " ", words).strip().replace(owner, "ägarens namn"))

    def body(title: str) -> str:
        if title not in found:
            faults.append(f"punkten «{title}» saknas")
            return ""
        return "\n".join(found[title])

    # Det sajten visar: raderna och märkena på varje sida som provet läser.
    lines: dict[str, list[str]] = {}
    marks: dict[str, list[tuple[str, str]]] = {}
    with tempfile.TemporaryDirectory(prefix="issue-250-") as scratch:
        site = build(root, Path(scratch))
        pages = {name: (site / name).read_text(encoding="utf-8") for name in {*DEVIATING.values(), ALL_SAME, TWO_DATES, TIE, SINGLE, DRAWINGS, STATES_PAGE}}
    for name in sorted(pages):
        page = pages[name]
        lines[name] = [text_of(match.group(2)) for match in LINE.finditer(page)]
        marks[name] = [(match.group(1), text_of(match.group(2))) for match in MARK.finditer(page)]
        for words in lines[name]:
            print(f"{name}: rad: {words}")
        for _, words in marks[name]:
            print(f"{name}: märke: {words}")
        if not lines[name] and not marks[name]:
            print(f"{name}: ingen rad och inget märke")
        if name != STATES_PAGE:
            for match in [*LINE.finditer(page), *MARK.finditer(page)]:
                if not LINKS_TO_STATES_PAGE.match(match.group(2)):
                    faults.append(f"sajten, {name}: «{text_of(match.group(2))}» länkar inte till Så märks texterna")

    def line_of(name: str) -> str:
        if len(lines[name]) != 1:
            faults.append(f"sajten, {name}: sidan har {len(lines[name])} rader, väntat 1")
            return ""
        return same(lines[name][0])

    def mark_of(state: str) -> str:
        name = DEVIATING[state]
        shown = [words for mark_state, words in marks[name] if mark_state == state]
        if len(marks[name]) != 1 or len(shown) != 1:
            faults.append(f"sajten, {name}: sidan har märkena {[words for _, words in marks[name]]}, väntat ett enda, för läget {state}")
            return ""
        return same(shown[0])

    if "Läsaren ser en etikett vid varje text" in found:
        faults.append("punkten «Läsaren ser en etikett vid varje text» står kvar")

    notes = [line for line in text.split("## ", 1)[0].split("\n") if line.startswith("*") and line.endswith("*")]
    if not any("1 december 2026" in note and "rad" in note and "märke" in note for note in notes):
        faults.append("anmärkningen överst: ingen kursiv rad nämner raden, märket och 1 december 2026")

    line = body("Läsaren ser en rad för hela sidan")
    if line:
        require(faults, line, "direkt efter sidans sista märkta text", "raden, var den står")
        require(faults, line, "länkar till sidan Så märks texterna", "raden, länken")
        require(faults, line, "det läge som flest texter på sidan har", "raden, vilket läge den talar för")
        for wrong in ("färst", "minst antal", "minsta antal"):
            if wrong in line:
                faults.append(f"raden, vilket läge den talar för: orden «{wrong}» står i punkten")
        require(faults, line, "en enda märkt text", "raden, formen en enda märkt text")
        require(faults, line, "utan inledning", "raden, formen en enda märkt text")
        said = [same(example) for example in examples(line)]
        shown = [line_of(ALL_SAME), line_of(START), line_of(SINGLE)]
        if said != shown:
            faults.append(f"raden, de tre formerna: beslutet har exemplen {said}, sajten visar {shown} på {ALL_SAME}, {START} och {SINGLE}")
        drawings = line_of(DRAWINGS)
        said_all = next((example for example in said if example.startswith("Alla avsnitt på sidan:")), "")
        if not said_all or not drawings.startswith(said_all.split(":")[0].replace("avsnitt", "ritningar") + ":"):
            faults.append(f"raden, ritningssidan: sajten visar «{drawings}», och beslutets form för alla avsnitt är «{said_all}»")
        require(faults, line, "På ritningssidan står ordet ritningar där de andra sidorna har ordet avsnitt", "raden, ritningssidan")

    span = body("Godkända texter med olika datum hör ihop")
    if span:
        require(faults, span, "Raden visar då spannet", "spannet")
        said = [same(example) for example in examples(span)]
        shown = line_of(TWO_DATES)
        if len(said) != 1 or said[0] not in shown or "ÅÅÅÅ-MM-DD – ÅÅÅÅ-MM-DD" not in said[0]:
            faults.append(f"spannet: beslutet har exemplen {said}, sajten visar «{shown}» på {TWO_DATES}")

    mark = body("En text som avviker får ett kort märke")
    if mark:
        require(faults, mark, "till höger på textens rubrikrad", "märket, var det står")
        require(faults, mark, "till höger på definitionens första rad", "märket, definitionens")
        require(faults, mark, "Märket nämner inte ägarens namn", "märket, ägarens namn")
        listed = [same(row.strip().split(". ", 1)[1].strip("*")) for row in found["En text som avviker får ett kort märke"][1:] if row.strip()[:2] in ("1.", "2.", "3.", "4.", "5.", "6.")]
        shown = [mark_of(state) for state in STATE_ORDER]
        if listed != shown:
            faults.append(f"märket, de fyra märkena: beslutet räknar upp {listed}, sajten visar {shown}")
        for name in sorted(marks):
            for _, words in marks[name]:
                if owner in words:
                    faults.append(f"märket, ägarens namn: sajten visar märket «{words}» med ägarens namn på {name}")
        if not re.search(r"</h1>\s*<span class=\"authorship authorship-mark authorship-owner\">.*?</span>\s*<p class=\"definition\">", pages[DEVIATING["owner"]], flags=re.S):
            faults.append(f"märket, definitionens: på {DEVIATING['owner']} står märket inte närmast före definitionen")
        if not re.search(r"<h2>[^<]*<span class=\"authorship authorship-mark authorship-owner-ai-edited\">", pages[DEVIATING["owner-ai-edited"]]):
            faults.append(f"märket, var det står: på {DEVIATING['owner-ai-edited']} står märket inte i textens rubrik")

    tie = body("Lika många texter i två lägen ger ingen rad")
    if tie:
        require(faults, tie, "Varje text på sidan får i stället ett märke", "lika många texter i två lägen")
        if lines[TIE] or len(marks[TIE]) != 2:
            faults.append(f"lika många texter i två lägen: sajten visar {len(lines[TIE])} rader och {len(marks[TIE])} märken på {TIE}, väntat ingen rad och 2 märken")

    page = body("Så märks texterna visar varje märke bredvid hela meningen")
    rows = [(state, same(text_of(short)), same(text_of(rest).lstrip("–- "))) for state, short, rest in STATE_ROW.findall(pages[STATES_PAGE])]
    for _, short, sentence in rows:
        print(f"{STATES_PAGE}: märket «{short}» står bredvid meningen «{sentence}»")
    if page:
        said = [same(example) for example in examples(page)]
        if len(said) != 2 or (said[0], said[1]) not in [(short, sentence) for _, short, sentence in rows]:
            faults.append(f"Så märks texterna: beslutet har märket och meningen {said}, sajten visar {[(short, sentence) for _, short, sentence in rows]}")
    if mark and [short for _, short, _ in rows] != listed:
        faults.append(f"Så märks texterna: sidan räknar upp märkena {[short for _, short, _ in rows]}, beslutet {listed}")
    if [state for state, _, _ in rows] != STATE_ORDER:
        faults.append(f"Så märks texterna: sidan har lägena {[state for state, _, _ in rows]}, väntat {STATE_ORDER}")

    start = body("Startsidan har raden")
    if start:
        require(faults, start, "raden står efter dess sista märkta avsnitt", "startsidan")
        if len(lines[START]) != 1:
            faults.append(f"startsidan: sajten visar {len(lines[START])} rader på {START}, väntat 1")

    golden = GOLDEN.read_text(encoding="utf-8").rstrip("\n").split("\n")
    states = found.get("Varje text har ett av fyra lägen", [])
    if states != golden:
        faults.append(f"de fyra lägena: punkten har {len(states)} rader och skiljer sig från issue-250-golden.txt ({len(golden)} rader)")

    for title in ("Bara ägaren godkänner", "Varje ordändring av AI tar bort godkännandet"):
        body(title)
    if "- **Märkning per sida eller per stycke.**" not in text:
        faults.append("det avvisade alternativet «Märkning per sida eller per stycke» saknas")

    if faults:
        print("FALLER:")
        for fault in faults:
            print(f"- {fault}")
        return 1
    print(f"HÅLLER: beslut 39 säger raden med tre former, spannet, {len(rows)} märken, lika många texter i två lägen, Så märks texterna och startsidan så som den byggda sajten visar dem; de fyra lägena är {len(golden)} rader lika med issue-250-golden.txt")
    return 0


if __name__ == "__main__":
    sys.exit(main())
