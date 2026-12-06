"""Prov för ärende #281: skapar (C-223) markeras creation: true, och beslut 97 har en not om det.

Körs från lagrets rot: python3 docs/acceptance-shots/issue-281-skapar.py

Provet kopierar lagret, med den C-223 som just den kopian har, till en egen mapp i en tillfällig katalog. I
kopian skriver det ett fall ur Myndigheten för föreningsstöd (docs/exempel/) med interlingua: handläggningen
Pröva en ansökan, verksamhetsaktiviteten Betala ut bidrag och verksamhetsobjektet Ärendebeslutet. Pröva en
ansökan skapar (C-223) Ärendebeslutet, Betala ut bidrag läser det, och en lagrad relation flödar till (C-097)
går från handläggningen till utbetalningen. Ingen åtkomst med läget skriver är ritad.

Provet läser tre saker:

1. Flödet. interlingua check skriver en rad om den lagrade relationen flödar till när programmet självt
   härleder samma flöde. Här kan flödet bara härledas om programmet räknar skapandet som att skriva. Raden ska
   finnas och namnge relationen skapar som den skrivande.
2. Åtkomsten. Provet ritar sedan dessutom en åtkomst med läget skriver från Pröva en ansökan till
   Ärendebeslutet. check ska säga att den är överflödig, eftersom den följer av skapandet.
3. Noten. Konsekvensen i beslut 97 som säger att programmet ännu inte räknar skapar som skriver ska på samma
   rad ha en not som säger att programmet gör det nu.

Slutkod 0 när alla tre stämmer, annars 1 och en rad FALLER per sak som inte stämmer. Programmet känner igen
typen bara på markeringen (interlingua #1516), aldrig på namnet eller nyckeln. Utan creation: true, eller med
creation: false, härleds därför inget flöde, och den ritade åtkomsten är inte överflödig.
"""

import re
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
INTERLINGUA = "/home/nickdin/Devbox/interlingua/.venv/bin/interlingua"
CREATION_CONCEPT = "concepts/C-223 skapar.md"
CASE_HANDLING_TYPE = "C-160"  # Handläggning
ACTIVITY_TYPE = "C-175"  # Verksamhetsaktivitet
OBJECT_TYPE = "C-159"  # Verksamhetsobjekt
ACCESS_TYPE = "C-101"  # har åtkomst till
FLOW_TYPE = "C-097"  # flödar till
CREATION_TYPE = "C-223"  # skapar
OLD_CONSEQUENCE = "Programmet räknar ännu inte skapar som skriver när det härleder flöden."
NOTE_MARK = "*Not "
NOTE_SAYS = "Programmet räknar nu skapar"


def git(store: Path, *args: str) -> None:
    subprocess.run(
        ["git", "-c", "user.name=prov", "-c", "user.email=prov@example.invalid", *args],
        cwd=store,
        check=True,
        capture_output=True,
    )


def tool(*args: str) -> str:
    result = subprocess.run([INTERLINGUA, *args], capture_output=True, text=True)
    if result.returncode != 0:
        sys.exit(f"interlingua {' '.join(args)} gav slutkod {result.returncode}: {result.stdout}{result.stderr}")
    return result.stdout


def new_element(store: Path, name: str, element_type: str, description: str) -> str:
    out = tool("element", "new", str(store), "--name", name, "--type", element_type, "--level", "conceptual", "--description", description)
    git(store, "add", "-A")
    git(store, "commit", "-m", f"element {name}")
    return re.search(r"E-\d{4}", out).group(0)


def new_relation(store: Path, source: str, target: str, relation_type: str, description: str, *extra: str) -> str:
    out = tool("relation", "new", str(store), "--from", source, "--to", target, "--type", relation_type, "--description", description, *extra)
    git(store, "add", "-A")
    git(store, "commit", "-m", f"relation {description}")
    return re.search(r"R-\d{4}", out).group(0)


def copy_store(scratch: Path) -> Path:
    """Copy the store as it stands here, without its documents and drawings, into a git repo of its own."""
    store = scratch / "lager"
    shutil.copytree(ROOT, store, ignore=shutil.ignore_patterns(".git", "docs", "layout"))
    (store / "docs").mkdir()
    git(store, "init", "-q", "-b", "main")
    git(store, "add", "-A")
    git(store, "commit", "-q", "-m", "kopia av lagret")
    return store


def check_lines(store: Path, relation: str) -> list[str]:
    """The lines `check` prints about one stored relation, without the scratch folder's path."""
    result = subprocess.run([INTERLINGUA, "check", str(store)], capture_output=True, text=True)
    lines = (result.stdout + result.stderr).replace(f"{store}/", "").splitlines()
    return [line for line in lines if relation in line.split(":")[0]]


def show(lines: list[str], nothing: str) -> None:
    print("\n".join(f"  {line}" for line in lines) or f"  ({nothing})")


def marking() -> str:
    """The line of C-223's front matter that carries `creation`, or 'ingen rad'."""
    front_matter = (ROOT / CREATION_CONCEPT).read_text(encoding="utf-8").split("---\n", 2)[1]
    return next((line for line in front_matter.splitlines() if line.startswith("creation:")), "ingen rad")


def consequence() -> str:
    """The line of beslut 97 that holds the consequence about the program, or '' when it is gone."""
    decision = next((ROOT / "docs" / "adr").glob("0097-*.md"))
    return next((line for line in decision.read_text(encoding="utf-8").splitlines() if OLD_CONSEQUENCE in line), "")


def main() -> int:
    print(f"{CREATION_CONCEPT} bär: {marking()}")
    failures = []
    with tempfile.TemporaryDirectory(prefix="issue-281-") as scratch_name:
        store = copy_store(Path(scratch_name))
        handle = new_element(store, "Pröva en ansökan", CASE_HANDLING_TYPE, "Handläggningen där myndigheten prövar en förenings ansökan om bidrag.")
        pay = new_element(store, "Betala ut bidrag", ACTIVITY_TYPE, "Steget där myndigheten betalar ut det bidrag som ett ärendebeslut ger föreningen.")
        decision = new_element(store, "Ärendebeslutet", OBJECT_TYPE, "Beslutet som Pröva en ansökan lämnar: bifall, delvis bifall eller avslag.")
        creates = new_relation(store, handle, decision, CREATION_TYPE, "Pröva en ansökan skapar Ärendebeslutet")
        new_relation(store, pay, decision, ACCESS_TYPE, "Betala ut bidrag läser Ärendebeslutet", "--access", "read")
        flow = new_relation(store, handle, pay, FLOW_TYPE, "Pröva en ansökan flödar till Betala ut bidrag")
        print(f"fixtur: Pröva en ansökan skapar Ärendebeslutet ({creates}), Betala ut bidrag läser det, och {flow} är flödar till mellan dem")

        about_flow = check_lines(store, flow)
        print("1. flödet, check om den lagrade relationen flödar till:")
        show(about_flow, "ingen rad om flödet: programmet härleder det inte")
        if not (len(about_flow) == 1 and "is also concluded from" in about_flow[0] and f"({creates})" in about_flow[0]):
            failures.append("programmet härleder inte flödet ur relationen skapar")

        drawn = new_relation(store, handle, decision, ACCESS_TYPE, "Pröva en ansökan skriver Ärendebeslutet", "--access", "write")
        about_access = check_lines(store, drawn)
        print(f"2. åtkomsten, check om den dessutom ritade åtkomsten med läget skriver ({drawn}):")
        show(about_access, "ingen rad om åtkomsten: programmet ser den inte som överflödig")
        if not (len(about_access) == 1 and "redundant" in about_access[0] and f"({creates})" in about_access[0]):
            failures.append("programmet säger inte att den ritade åtkomsten följer av relationen skapar")

    line = consequence()
    note = line.split(OLD_CONSEQUENCE, 1)[1] if line else ""
    print("3. noten, raden i beslut 97 efter konsekvensens första mening:")
    show([note.strip()] if note.strip() else [], "konsekvensen finns inte i beslut 97")
    if not (NOTE_MARK in note and NOTE_SAYS in note):
        failures.append("konsekvensen i beslut 97 har ingen not om att programmet nu räknar skapar som skriver")

    for failure in failures:
        print(f"FALLER: {failure}")
    if failures:
        return 1
    print("OK: programmet räknar skapandet som att skriva, och beslut 97 har noten")
    return 0


if __name__ == "__main__":
    sys.exit(main())
