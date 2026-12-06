"""Prov för ärende #250: beslut 39 säger hur märkningen visas, en rad per sida och korta märken.

Körs från lagrets rot: python3 docs/acceptance-shots/issue-250-markningen.py [rot]
Utan argument läser provet beslutet i arbetskatalogen. Med ett argument läser det beslutet
i den mappen, till exempel en kopia av basen eller en felaktig kopia av grenen.

Provet läser beslutets punkter under rubriken Beslut. En punkt börjar med "- **" och räcker
fram till nästa punkt eller nästa rubrik. Punkten Varje text har ett av fyra lägen jämförs
rad för rad med issue-250-golden.txt, som är punkten så som den stod på basen.

Slutkod 0 och raden HÅLLER när allt stämmer, annars slutkod 1 och raden FALLER med felen.
"""

import sys
from pathlib import Path

DECISION = "docs/adr/0039-varje-text-pa-sajten-sager-vem-som-skrivit-den-och-om-agaren-godkant-den.md"
GOLDEN = Path(__file__).with_name("issue-250-golden.txt")

# De fyra korta märkena, i lägenas ordning, så som sajten visar dem.
MARKS = [
    "*Utan AI*",
    "*AI-redigerad · godkänd 2026-11-24*",
    "*AI · godkänd 2026-11-24*",
    "*AI · inte granskad*",
]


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


def require(faults: list[str], body: str, phrase: str, what: str) -> None:
    if phrase not in body:
        faults.append(f"{what}: orden «{phrase}» saknas")


def main() -> int:
    root = Path(sys.argv[1]) if len(sys.argv) > 1 else Path.cwd()
    text = (root / DECISION).read_text(encoding="utf-8")
    found = bullets(text)
    faults: list[str] = []

    def body(title: str) -> str:
        if title not in found:
            faults.append(f"punkten «{title}» saknas")
            return ""
        return "\n".join(found[title])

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
        require(faults, line, "*Alla avsnitt på sidan: skrivna av AI · granskade och godkända av ägarens namn 2026-11-24*", "raden, formen alla avsnitt")
        require(faults, line, "*Övriga avsnitt på sidan: ", "raden, formen övriga avsnitt")
        require(faults, line, "en enda märkt text", "raden, formen en enda märkt text")
        require(faults, line, "utan inledning: *Skriven av AI · inte granskad*", "raden, formen en enda märkt text")

    span = body("Godkända texter med olika datum hör ihop")
    if span:
        require(faults, span, "Raden visar då spannet", "spannet")
        require(faults, span, "*godkända 2026-11-20 – 2026-11-24*", "spannet")

    mark = body("En text som avviker får ett kort märke")
    if mark:
        require(faults, mark, "till höger på textens rubrikrad", "märket, var det står")
        require(faults, mark, "till höger på definitionens första rad", "märket, definitionens")
        listed = [row.strip().split(". ", 1)[1] for row in found["En text som avviker får ett kort märke"][1:] if row.strip()[:2] in ("1.", "2.", "3.", "4.", "5.", "6.")]
        if listed != MARKS:
            faults.append(f"märket, de fyra märkena: beslutet räknar upp {listed}, sajten visar {MARKS}")

    tie = body("Lika många texter i två lägen ger ingen rad")
    if tie:
        require(faults, tie, "Varje text på sidan får i stället ett märke", "lika många texter i två lägen")

    page = body("Så märks texterna visar varje märke bredvid hela meningen")
    if page:
        require(faults, page, "*AI · godkänd 2026-11-24* står till exempel bredvid meningen *Skriven av AI · granskad och godkänd av ägarens namn 2026-11-24*", "Så märks texterna")

    start = body("Startsidan har raden")
    if start:
        require(faults, start, "raden står efter dess sista märkta avsnitt", "startsidan")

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
    print(f"HÅLLER: beslut 39 säger raden med tre former, spannet, {len(MARKS)} märken, lika många texter i två lägen, Så märks texterna och startsidan; de fyra lägena är {len(golden)} rader lika med issue-250-golden.txt")
    return 0


if __name__ == "__main__":
    sys.exit(main())
