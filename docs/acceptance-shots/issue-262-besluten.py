#!/usr/bin/env python3
"""Prov för ärende #262: besluten och sidan Besluten bakom katalogen lämnar gestaltadet.se.

Körs från lagrets rot: python3 docs/acceptance-shots/issue-262-besluten.py

Provet bygger sajten tre gånger med interlingua publish, i en tillfällig mapp
utanför lagret, och läser de byggda sidorna:

- A är arbetskopian som den står.
- B är en kopia av arbetskopian där ärendets ändring är gjord ogjord: posten för
  mappen docs/adr står åter under documents: i settings.yaml, och sidan om
  besluten ligger åter i docs/besluten-bakom-katalogen.md som mappens inledning.
- C är basen, commit f02b5d4, hämtad ur git.

Provet svarar på fem frågor:

1. Saknar documents: i settings.yaml både mappen docs/adr och sidan om besluten?
2. Visar sajten A inget beslut och ingen sida Besluten bakom katalogen? Provet
   letar efter sidor under document/docs/adr och documents/docs/adr, efter sidan
   document/docs/besluten-bakom-katalogen.md, efter en länk (href) till någon av
   dem på vilken sida som helst, och efter rubriken Besluten bakom katalogen.
   Historiksidan (history/) återger commit-meddelanden, som får nämna besluten
   med ord. Där räknas bara länkar, och provet säger att det läser den så.
3. Räknar meningen på Så märks texterna (authorship/) lika många texter färre
   på A som sajten tappar? Tappet är antalet beslut i docs/adr plus sidan om
   dem. Provet mäter det mot B, så att svaret står sig när andra ärenden lägger
   till texter. Skillnaden mot basen C skrivs ut bredvid, som upplysning.
4. Ligger sidan om besluten i docs/adr/README.md, utan märkning och utan
   meningen om etiketten vid varje beslut, och är docs/besluten-bakom-katalogen.md
   borta?
5. Säger README.md att besluten inte publiceras på gestaltadet.se?

Slutkod 0 när alla fem svaren är ja, annars 1 och raden FALLER.

Programmet hittas i miljövariabeln INTERLINGUA, annars i
~/Devbox/interlingua/.venv/bin/interlingua. Varje bygge tar ett par minuter; de
tre byggena körs samtidigt.
"""

import html
import os
import re
import shutil
import subprocess
import sys
import tempfile
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

BASE = "f02b5d4"
INTERLINGUA = os.environ.get("INTERLINGUA") or str(Path.home() / "Devbox/interlingua/.venv/bin/interlingua")

SETTINGS = "settings.yaml"
FOLDER = "docs/adr"
OLD_PAGE = "docs/besluten-bakom-katalogen.md"
NEW_PAGE = "docs/adr/README.md"
HEADING = "Besluten bakom katalogen"
ENTRY = f"  - folder: {FOLDER}\n    introduction: {OLD_PAGE}\n"
DECISION_FILE = re.compile(r"^\d{4}-.*\.md$")
COUNT = re.compile(r"(\d+) av (\d+) texter är granskade")
LINK = re.compile(r'href="([^"]*)"')
LABEL_SENTENCE = "Etiketten vid varje beslut"
OLD_README_SENTENCE = "De publiceras som sidor i katalogen."
NEW_README_SENTENCE = "publiceras inte på gestaltadet.se"


def documents_block(settings_text):
    """The lines under documents: in settings.yaml, up to the next top-level key."""
    lines = settings_text.split("\n")
    try:
        start = lines.index("documents:")
    except ValueError:
        raise SystemExit("FALLER: settings.yaml har ingen rad documents:, provet kan inte läsa listan.")
    block = []
    for line in lines[start + 1:]:
        if line and not line.startswith(" "):
            break
        block.append(line)
    return block


def copy_working_copy(root, target):
    """Copy every file git tracks or would track in root to target, without .git."""
    listed = subprocess.run(
        ["git", "ls-files", "-co", "--exclude-standard", "-z"],
        cwd=root, check=True, capture_output=True,
    ).stdout.decode("utf-8")
    for name in filter(None, listed.split("\0")):
        source = root / name
        if not source.is_file():
            continue  # deleted in the working copy but not yet in the index
        destination = target / name
        destination.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(source, destination)


def extract_base(root, target):
    """Write the files of the base commit to target."""
    archive = subprocess.run(["git", "archive", BASE], cwd=root, check=True, capture_output=True).stdout
    target.mkdir(parents=True)
    subprocess.run(["tar", "-x", "-C", str(target)], input=archive, check=True)


def undo_change(copy):
    """Make the ticket's change undone in a copy. Returns why it cannot be done, or None."""
    settings = copy / SETTINGS
    text = settings.read_text(encoding="utf-8")
    if any(FOLDER in line or OLD_PAGE in line or NEW_PAGE in line for line in documents_block(text)):
        return "documents: i settings.yaml nämner redan mappen eller sidan"
    if not (copy / NEW_PAGE).is_file():
        return f"{NEW_PAGE} finns inte"
    if (copy / OLD_PAGE).exists():
        return f"{OLD_PAGE} finns redan"
    settings.write_text(text.replace("documents:\n", "documents:\n" + ENTRY, 1), encoding="utf-8")
    shutil.move(copy / NEW_PAGE, copy / OLD_PAGE)
    return None


def publish(store, site):
    """Build the site of a store. Returns the program's last output line."""
    done = subprocess.run([INTERLINGUA, "publish", str(store), str(site)], capture_output=True, text=True)
    if done.returncode != 0:
        raise SystemExit(f"FALLER: interlingua publish {store} gav slutkod {done.returncode}:\n{done.stdout}{done.stderr}")
    return done.stdout.strip().split("\n")[-1]


def counted(site):
    """The sentence on Så märks texterna that counts the texts, and its two numbers."""
    page = (site / "authorship" / "index.html").read_text(encoding="utf-8")
    text = re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", " ", page)))
    found = COUNT.search(text)
    if not found:
        raise SystemExit(f"FALLER: {site}/authorship/index.html har ingen mening som räknar texterna.")
    return found.group(0), int(found.group(1)), int(found.group(2))


def shown(site):
    """What the built site shows of the decisions and of the page about them."""
    pages, links, headings = [], [], []
    for folder in (f"document/{FOLDER}", f"documents/{FOLDER}", f"document/{OLD_PAGE}", f"document/{NEW_PAGE}"):
        if (site / folder).exists():
            pages.extend(str(path.relative_to(site)) for path in sorted((site / folder).rglob("index.html")))
    for path in sorted(site.rglob("*.html")):
        name = str(path.relative_to(site))
        text = path.read_text(encoding="utf-8")
        for target in LINK.findall(text):
            if FOLDER in target or "besluten-bakom-katalogen" in target:
                links.append(f"{name} -> {target}")
        if HEADING in text and not name.startswith("history/"):
            headings.append(name)
    return pages, links, headings


def main():
    root = Path.cwd()
    if not (root / SETTINGS).is_file():
        raise SystemExit("FALLER: kör provet från lagrets rot, där settings.yaml ligger.")
    failures = []

    # Fråga 1: listan i settings.yaml.
    block = documents_block((root / SETTINGS).read_text(encoding="utf-8"))
    named = [line.strip() for line in block if FOLDER in line or "besluten-bakom-katalogen" in line]
    print("1. documents: i settings.yaml nämner varken mappen docs/adr eller sidan om besluten:",
          "ja" if not named else "nej, " + "; ".join(named))
    if named:
        failures.append("documents: i settings.yaml nämner mappen docs/adr eller sidan om besluten")

    # De tre byggena.
    work = Path(tempfile.mkdtemp(prefix="issue-262-"))
    try:
        copy_b, copy_c = work / "kopia-b", work / "bas-c"
        copy_working_copy(root, copy_b)
        obstacle = undo_change(copy_b)
        extract_base(root, copy_c)
        builds = {"A": (root, work / "sajt-a"), "C": (copy_c, work / "sajt-c")}
        if obstacle is None:
            builds["B"] = (copy_b, work / "sajt-b")
        with ThreadPoolExecutor(max_workers=3) as pool:
            running = {name: pool.submit(publish, store, site) for name, (store, site) in builds.items()}
            for name in sorted(running):
                print(f"   bygge {name}: {running[name].result().split(' to ')[0]}")

        # Fråga 2: vad sajten A visar.
        pages, links, headings = shown(builds["A"][1])
        print("2. Sajten A visar inget beslut och ingen sida Besluten bakom katalogen:",
              "ja" if not (pages or links or headings) else "nej")
        print(f"   sidor för beslut eller för sidan om dem: {len(pages)}" + (f", först {pages[0]}" if pages else ""))
        print(f"   länkar till ett beslut eller till sidan om dem: {len(links)}" + (f", först {links[0]}" if links else ""))
        print(f"   sidor med rubriken {HEADING}: {len(headings)}" + (f", först {headings[0]}" if headings else ""))
        print("   historiksidan (history/) är läst på länkar och inte på ord")
        if pages:
            failures.append(f"sajten visar {len(pages)} sidor för beslut eller för sidan om dem")
        if links:
            failures.append(f"sajten har {len(links)} länkar till ett beslut eller till sidan om dem")
        if headings:
            failures.append(f"{len(headings)} sidor på sajten bär rubriken {HEADING}")

        # Fråga 3: meningen på Så märks texterna.
        sentence_a, _, total_a = counted(builds["A"][1])
        sentence_c, _, total_c = counted(builds["C"][1])
        decisions = sorted(p.name for p in (root / FOLDER).iterdir() if DECISION_FILE.match(p.name))
        lost = len(decisions) + 1
        print(f"   meningen på A: {sentence_a}")
        if obstacle is None:
            sentence_b, _, total_b = counted(builds["B"][1])
            print(f"   meningen på B: {sentence_b}")
            same = total_b - total_a == lost
            print(f"3. Meningen räknar {total_b - total_a} texter färre på A än på B, "
                  f"och sajten tappar {len(decisions)} beslut och sidan om dem, {lost} texter:",
                  "ja" if same else "nej")
            if not same:
                failures.append(f"meningen räknar {total_b - total_a} texter färre, sajten tappar {lost}")
        else:
            print(f"3. Meningen räknar lika många texter färre som sajten tappar: nej, "
                  f"kopian B går inte att göra ({obstacle}), så ändringen är inte gjord i arbetskopian")
            failures.append("ändringen är inte gjord i arbetskopian, så meningen räknar inga texter färre")
        print(f"   meningen på basen C ({BASE}): {sentence_c}; skillnad mot A: {total_c - total_a} texter (upplysning)")
    finally:
        shutil.rmtree(work)

    # Fråga 4: sidan om besluten ligger i mappen, utan märkning.
    new_page, old_page = root / NEW_PAGE, root / OLD_PAGE
    problems = []
    if old_page.exists():
        problems.append(f"{OLD_PAGE} finns kvar")
    if not new_page.is_file():
        problems.append(f"{NEW_PAGE} finns inte")
    else:
        text = new_page.read_text(encoding="utf-8")
        if not text.startswith(f"# {HEADING}\n"):
            problems.append(f"{NEW_PAGE} börjar inte med rubriken {HEADING}")
        if text.startswith("---") or "authorship:" in text:
            problems.append(f"{NEW_PAGE} bär märkningen")
        if LABEL_SENTENCE in text:
            problems.append(f"{NEW_PAGE} talar om etiketten vid varje beslut")
    print(f"4. Sidan om besluten ligger i {NEW_PAGE}, utan märkning och utan meningen om etiketten vid varje beslut:",
          "ja" if not problems else "nej, " + "; ".join(problems))
    failures.extend(problems)

    # Fråga 5: README.md.
    readme = (root / "README.md").read_text(encoding="utf-8")
    line = next((l for l in readme.split("\n") if f"`{FOLDER}/`" in l), "")
    right = OLD_README_SENTENCE not in readme and NEW_README_SENTENCE in line
    print("5. README.md säger att besluten inte publiceras på gestaltadet.se:", "ja" if right else "nej")
    print(f"   raden: {line}")
    if not right:
        failures.append("README.md säger inte att besluten inte publiceras på gestaltadet.se")

    if failures:
        print("FALLER:")
        for failure in failures:
            print(f"- {failure}")
        return 1
    print("HÅLLER: besluten och sidan om dem är borta från sajten, och meningen räknar dem inte.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
