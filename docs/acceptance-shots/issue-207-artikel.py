"""issue-207-artikel.py: prov för ärende #207, kört från lagrets rot.

Provet publicerar lagret till en tom mapp med `interlingua publish` och läser sidan
som publish skrev för docs/verksamhetsformagan-och-dess-grannar.md. Det läser alltså
det besökaren får, inte markdownfilen.

Provet faller (slutkod 1) om

- sidan inte står under documents: i settings.yaml,
- publish inte skrev någon sida för dokumentet,
- ingen annan publicerad sida länkar till den, så att den inte nås från sajtens dokument,
- sidans rubriker på andra nivån inte är ärendets åtta avsnitt, i ärendets ordning,
- sidan inte har exakt två tabeller (publish ritar inga tabeller i ett dokument, så en
  tabell är här ett textblock med fast teckenbredd och lodstreck mellan cellerna),
- den första tabellen inte säger vilken förmåga som lämnar och använder vilken produkt,
  så som FACIT_PRODUKTER säger,
- den andra tabellen inte säger förmågans mål per produkt, så som FACIT_MAL säger,
- sidan inte visar ritningen Bidragsprövning förmåga och lösning,
- sidan använder ett ord som ärendets gränser utesluter.

Körning: python3 docs/acceptance-shots/issue-207-artikel.py [lagrets mapp]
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
DRAWING = "Bidragsprövning förmåga och lösning"

# De åtta avsnitten, ordagrant och i ordning ur ärendet #207.
SECTIONS = [
    "Vad förmågan är till för",
    "Förmågan och lösningen",
    "När en förmåga delas",
    "Förmågan och produkten",
    "Förmågan och värdeströmmen",
    "Vem som ansvarar för vad",
    "Nuläge och målläge",
    "När ett annat begrepp passar bättre",
]

# Första tabellen: (förmåga, produkt) -> vad förmågan gör med produkten.
# Ett par som inte står här ska ha en tom cell.
FACIT_PRODUKTER = {
    ("Bidragsprövning", "Verksamhetsbidrag"): "lämnar",
    ("Analys", "Riskindikator per förening"): "lämnar",
    ("Tillsyn", "Riskindikator per förening"): "använder",
}
PRODUKTER_RADER = ["Bidragsprövning", "Analys", "Tillsyn"]
PRODUKTER_KOLUMNER = ["Verksamhetsbidrag", "Riskindikator per förening"]

# Andra tabellen: (förmåga, produkt) -> förmågans mål för produkten. Cellerna är korta för att
# tabellen ska få plats på sidan. Stycket före tabellen säger vad de mäter: tiden till ett beslut,
# och felräknade belopp på hundra beslut.
FACIT_MAL = {
    ("Bidragsprövning", "Verksamhetsbidrag"): "tre månader",
    ("Bidragsprövning", "Projektbidrag"): "två månader",
    ("Beräkning av bidrag", "Verksamhetsbidrag"): "högst ett på hundra",
    ("Beräkning av bidrag", "Projektbidrag"): "högst ett på hundra",
}
MAL_RADER = ["Bidragsprövning", "Beräkning av bidrag"]
MAL_KOLUMNER = ["Verksamhetsbidrag", "Projektbidrag"]

# Ord som ärendets gränser utesluter ur artikeln.
FORBIDDEN = ["målnivå", "golv", "Föreningsregistret", "stabilitetstest", "beslutstest", "sekvenstest", "bytestest"]

failures = []


def fail(message):
    failures.append(message)


def text_of(fragment):
    """Texten läsaren ser i en bit HTML: taggarna bort, tecknen avkodade, blanktecknen samlade.

    Publish lägger en ruta med begreppets definition vid varje term, <span class="term-box">.
    Rutan visas först när läsaren pekar på termen och hör inte till texten, så den tas bort.
    """
    fragment = re.sub(r'<span class="term-box".*?</span>\s*</span>', "", fragment, flags=re.S)
    return re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", "", fragment))).strip()


def tables_of(page):
    """Varje tabell på sidan som en lista av rader, varje rad en lista av cellernas text.

    Publish ritar inga tabeller i ett dokument. Sidans tabeller är därför textblock med
    fast teckenbredd, <pre class="code">, där ett lodstreck skiljer cellerna och raden
    under huvudet bara har streck. Ett sådant block räknas som en tabell.
    """
    tables = []
    for block in re.findall(r'<pre class="code">(.*?)</pre>', page, flags=re.S):
        lines = [line for line in html.unescape(block).split("\n") if line.strip()]
        if len(lines) < 2 or "|" not in lines[0] or not re.fullmatch(r"[-|]+", lines[1].strip()):
            continue
        tables.append([[cell.strip() for cell in line.split("|")] for line in lines[:1] + lines[2:]])
    return tables


def compare(name, table, row_names, column_names, facit):
    """Jämför en tabell med sitt facit, cell för cell, och säger varje cell som skiljer sig."""
    if not table:
        fail(f"{name}: tabellen saknar rader")
        return
    head, body = table[0], table[1:]
    if head[1:] != column_names:
        fail(f"{name}: kolumnerna är {head[1:]}, väntat {column_names}")
        return
    if [row[0] for row in body if row] != row_names:
        fail(f"{name}: raderna är {[row[0] for row in body if row]}, väntat {row_names}")
        return
    for row in body:
        if len(row) != len(head):
            fail(f"{name}: raden {row[0]} har {len(row)} celler, väntat {len(head)}")
            continue
        for column, cell in zip(column_names, row[1:]):
            expected = facit.get((row[0], column), "")
            if cell != expected:
                fail(f"{name}: {row[0]} vid {column} säger {cell!r}, väntat {expected!r}")


def main():
    store = Path(sys.argv[1] if len(sys.argv) > 1 else ".").resolve()

    settings = (store / "settings.yaml").read_text(encoding="utf-8")
    documents = re.search(r"^documents:\n((?:[ \t]+.*\n)+)", settings, flags=re.M)
    listed = documents is not None and re.search(rf"^\s+-\s+{re.escape(SOURCE)}\s*$", documents.group(1), flags=re.M)
    if not listed:
        fail(f"settings.yaml: {SOURCE} står inte under documents:")

    with tempfile.TemporaryDirectory(prefix="issue-207-") as scratch:
        folder = Path(scratch) / "site"
        subprocess.run([INTERLINGUA, "publish", str(store), str(folder)], check=True, stdout=subprocess.DEVNULL)

        page_file = folder / PAGE
        if not page_file.exists():
            fail(f"{PAGE}: publish skrev ingen sida för dokumentet")
            return
        page = page_file.read_text(encoding="utf-8")

        # Nås sidan från sajtens dokument? Någon annan publicerad sida ska länka till den.
        target = "document/" + SOURCE + "/index.html"
        linking = sorted(
            str(other.relative_to(folder))
            for other in folder.rglob("*.html")
            if other != page_file and re.search(r'href="(?:\.\./)*' + re.escape(target) + '"', other.read_text(encoding="utf-8"))
        )
        if linking:
            print(f"länkad från {len(linking)} publicerade sidor, först {linking[0]}")
        else:
            fail(f"ingen annan publicerad sida länkar till {target}")

    main_part = re.search(r"<main\b.*?</main>", page, flags=re.S)
    body = main_part.group(0) if main_part else page

    headings = [text_of(h) for h in re.findall(r"<h2\b[^>]*>(.*?)</h2>", body, flags=re.S)]
    print(f"avsnitt: {len(headings)}")
    for heading in headings:
        print(f"  {heading}")
    if headings != SECTIONS:
        fail(f"avsnitten är {headings}, väntat {SECTIONS}")

    tables = tables_of(body)
    print(f"tabeller: {len(tables)}")
    for table in tables:
        for row in table:
            print("  | " + " | ".join(row) + " |")
        print()
    if len(tables) != 2:
        fail(f"sidan har {len(tables)} tabeller, väntat 2")
    else:
        compare("tabellen över förmåga och produkt", tables[0], PRODUKTER_RADER, PRODUKTER_KOLUMNER, FACIT_PRODUKTER)
        compare("tabellen över förmågans mål per produkt", tables[1], MAL_RADER, MAL_KOLUMNER, FACIT_MAL)

    images = re.findall(r"<img\b[^>]*>", body) + re.findall(r"<object\b[^>]*>", body) + re.findall(r"<svg\b", body)
    shown = any(DRAWING in html.unescape(tag) for tag in images) or DRAWING in html.unescape(body) and bool(images)
    print(f"ritningen {DRAWING}: {'visas' if shown else 'visas inte'}")
    if not shown:
        fail(f"sidan visar inte ritningen {DRAWING}")

    for sentence in ["Målet för Bidragsprövning är tiden till ett beslut.",
                     "Målet för Beräkning av bidrag är högst ett felräknat belopp på hundra beslut."]:
        if sentence not in text_of(body):
            fail(f"stycket före den andra tabellen säger inte: {sentence}")

    seen = text_of(body)
    for word in FORBIDDEN:
        if re.search(rf"\b{re.escape(word)}", seen, flags=re.I):
            fail(f"sidan använder ordet {word}")


main()
if failures:
    for failure in failures:
        print(f"FEL: {failure}")
    print(f"FALLER: {len(failures)} fel.")
    sys.exit(1)
print("HÅLLER: sidan publiceras med åtta avsnitt och två tabeller som stämmer med facit.")
