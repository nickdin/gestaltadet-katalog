"""Prov för ärende #280: fyra anmärkningar länkar till skapar (C-223), och
Informationsägare (C-167) säger ordningen mellan de tre reglerna om ägaren.

Kör: python3 docs/acceptance-shots/issue-280-lanken.py [rot]
Slutkod 0 och sista raden HÅLLER när allt stämmer, annars 1 och FALLER.
"""
import pathlib
import sys

LINK = "[[C-223 skapar]]"
# Fil -> uttrycket som länken ska stå i samma stycke som.
PLACES = {
    "C-167 Informationsägare.md": "det beteende där objektets förekomster skapas",
    "C-206 Processägare.md": "det beteende där objektets förekomster skapas",
    "C-202 Resursdata.md": "det beteende där förekomsterna skapas",
    "C-208 ansvarar för.md": "lösningen där objektet skapas",
}
ORDER = [
    "Först gäller den som är utsedd för objektet",
    "Sedan gäller ägaren till informationsområdet",
    "Sist gäller utgångsläget",
]
ONE_OWNER = "bara när alla beteenden som skapar objektet har samma processägare"
ANSWERS_TO = "svarar informationsägaren inför den som utsåg hen"


def main(root: pathlib.Path) -> int:
    concepts = root / "concepts"
    faults = []
    if not (concepts / "C-223 skapar.md").is_file():
        faults.append("concepts/C-223 skapar.md finns inte, så länken pekar på ingenting")
    for name, phrase in PLACES.items():
        paragraphs = (concepts / name).read_text(encoding="utf-8").split("\n")
        hits = [p for p in paragraphs if phrase in p]
        if not hits:
            faults.append(f"{name}: uttrycket ”{phrase}” saknas")
        elif not any(LINK in p for p in hits):
            faults.append(f"{name}: stycket med ”{phrase}” länkar inte till {LINK}")
        else:
            print(f"{name}: stycket med ”{phrase}” länkar till {LINK}")
    owner = (concepts / "C-167 Informationsägare.md").read_text(encoding="utf-8")
    positions = [owner.find(sentence) for sentence in ORDER]
    if -1 in positions:
        faults.append("C-167 Informationsägare.md: ordningen mellan de tre reglerna saknas")
    elif positions != sorted(positions):
        faults.append("C-167 Informationsägare.md: de tre reglerna står i fel ordning")
    else:
        print("C-167 Informationsägare.md: ordningen är den utsedda, områdets ägare, utgångsläget")
    for sentence, what in ((ONE_OWNER, "fallet med olika processägare"), (ANSWERS_TO, "vem ägaren svarar inför vid två lösningar")):
        if sentence in owner:
            print(f"C-167 Informationsägare.md: säger {what}")
        else:
            faults.append(f"C-167 Informationsägare.md: säger inte {what}")
    for fault in faults:
        print(fault)
    print("FALLER" if faults else "HÅLLER")
    return 1 if faults else 0


if __name__ == "__main__":
    sys.exit(main(pathlib.Path(sys.argv[1] if len(sys.argv) > 1 else ".")))
