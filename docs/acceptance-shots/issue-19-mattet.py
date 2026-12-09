"""issue-19-mattet.py: prov för ärende #19, kört från lagrets rot.

Ärendet gav katalogen två begrepp utan elementtyp, Mått (C-233) och Mätbar
egenskap (C-234), en mappningstabell för Structured Metrics Metamodel (SMM) och
fyllde i de rader i tabellerna för VDML och BACM som väntade på måttet.

Provet läser filerna i lagret och faller (slutkod 1) om

- något av de två begreppen saknas eller har en annan definition än den godkända,
- något av dem har en elementtyp (raden `kind:`),
- Mått inte har mätetal som avrådd term,
- SMM:s Measure inte mappas till C-233 eller Characteristic inte till C-234,
- SMM:s Measurement eller Observation har fått ett begrepp,
- VDML:s Measure, Characteristic eller MeasuredCharacteristic mappas fel,
- någon rad i vdml.yaml eller bacm.yaml fortfarande säger att den väntar,
- BACM:s ValueCharacteristic har fått ett begrepp,
- Värde (C-195) fortfarande säger mätetal.

Körning: python3 docs/acceptance-shots/issue-19-mattet.py [lagrets mapp]
"""
import re
import sys
from pathlib import Path

DEFINITIONS = {
    "C-233 Mått": "sätt att ange en egenskap hos en företeelse som ett jämförbart tal eller betyg, bestämt så att två som använder det får samma svar",
    "C-234 Mätbar egenskap": "egenskap som går att ange med ett mått och som hör till en namngiven företeelse",
}


def front_matter(text):
    return text.split("---", 2)[1]


def rows(text):
    """Every `- name:` row of a mapping table: name -> the lines that follow it."""
    found = {}
    for block in re.split(r"\n\s*- name: ", "\n" + text)[1:]:
        name, _, rest = block.partition("\n")
        body = rest.split("\nrelationships:")[0].split("\nunmapped-concepts:")[0]
        found.setdefault(name.strip(), body)
    return found


def concepts_of(body):
    match = re.search(r"concepts: \[([^\]]*)\]", body)
    return [c.strip() for c in match.group(1).split(",")] if match else []


def main(store):
    faults = []
    for stem, definition in DEFINITIONS.items():
        path = store / "concepts" / f"{stem}.md"
        if not path.exists():
            faults.append(f"{stem}: filen saknas")
            continue
        head = front_matter(path.read_text(encoding="utf-8"))
        if f"definition: {definition}\n" not in head:
            faults.append(f"{stem}: definitionen är en annan än den godkända")
        if re.search(r"^kind:", head, re.M):
            faults.append(f"{stem}: har en elementtyp, ska vara ett begrepp utan")
        if "state: owner-ai-edited" not in head:
            faults.append(f"{stem}: definitionen är inte märkt som godkänd")
    matt = store / "concepts" / "C-233 Mått.md"
    if matt.exists() and not re.search(
        r"- term: mätetal\n(?:    .*\n)*?    status: deprecated", matt.read_text(encoding="utf-8")
    ):
        faults.append("C-233 Mått: mätetal är inte en avrådd term")

    smm_path = store / "mapping" / "smm.yaml"
    if not smm_path.exists():
        faults.append("mapping/smm.yaml: filen saknas")
    else:
        smm = rows(smm_path.read_text(encoding="utf-8"))
        for name, want in (("Measure", ["C-233"]), ("Characteristic", ["C-234"]), ("Measurement", []), ("Observation", [])):
            got = concepts_of(smm.get(name, ""))
            if name not in smm or got != want:
                faults.append(f"smm.yaml: {name} mappas till {got or 'inget'}, ska vara {want or 'inget'}")

    vdml = rows((store / "mapping" / "vdml.yaml").read_text(encoding="utf-8"))
    for name, want in (("Measure", ["C-233"]), ("Characteristic", ["C-234"]), ("MeasuredCharacteristic", ["C-234"])):
        got = concepts_of(vdml.get(name, ""))
        if got != want:
            faults.append(f"vdml.yaml: {name} mappas till {got or 'inget'}, ska vara {want}")
    for table in ("vdml.yaml", "bacm.yaml"):
        text = (store / "mapping" / table).read_text(encoding="utf-8")
        waiting = [line.strip() for line in text.splitlines() if re.search(r"\bwaits?\b", line)]
        for line in waiting:
            faults.append(f"{table}: en rad väntar fortfarande: {line}")
    bacm = rows((store / "mapping" / "bacm.yaml").read_text(encoding="utf-8"))
    if concepts_of(bacm.get("ValueCharacteristic", "")):
        faults.append("bacm.yaml: ValueCharacteristic har fått ett begrepp, ska vara omappad")

    if "mätetal" in (store / "concepts" / "C-195 Värde.md").read_text(encoding="utf-8"):
        faults.append("C-195 Värde: säger fortfarande mätetal")

    for fault in faults:
        print("FEL", fault)
    print(f"{len(faults)} fel" if faults else "inga fel")
    return 1 if faults else 0


if __name__ == "__main__":
    sys.exit(main(Path(sys.argv[1] if len(sys.argv) > 1 else ".")))
