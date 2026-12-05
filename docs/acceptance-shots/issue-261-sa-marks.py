#!/usr/bin/env python3
"""Prov för ärende #261: sidan Så märks texterna nämner inte längre besluten.

Körs från lagrets rot: python3 docs/acceptance-shots/issue-261-sa-marks.py

Provet svarar på tre frågor om docs/sa-marks-texterna.md:

1. Är sidan ord för ord basens sida med de tre beställda ändringarna gjorda,
   och inget annat? Provet hämtar basens sida ur git (commit 41b18ba), gör de
   tre ändringarna i den och jämför resultatet tecken för tecken med sidan i
   arbetskopian. Raderna om godkännandet i frontmattern hålls utanför den
   jämförelsen.
2. Står raderna om godkännandet i frontmattern kvar som på basen? Ett nytt
   godkännande hade ändrat dem.
3. Räknar interlingua text unapproved upp sidan som ändrad sedan den
   godkändes?

Slutkod 0 när alla tre svaren är ja, annars 1 och raden FALLER.

Programmet hittas i miljövariabeln INTERLINGUA, annars i
~/Devbox/interlingua/.venv/bin/interlingua.
"""

import difflib
import os
import subprocess
import sys
from pathlib import Path

BASE = "41b18ba"
PAGE = "docs/sa-marks-texterna.md"
INTERLINGUA = os.environ.get("INTERLINGUA") or str(Path.home() / "Devbox/interlingua/.venv/bin/interlingua")

# De tre ändringarna som ärendet beställer: meningen på basen och meningen efteråt.
# Den första meningen stryks, tillsammans med mellanslaget framför den.
CHANGES = [
    (" Sidan finns enligt beslut 39.", ""),
    (
        "Ett beslut, en mappningstabell och en ritning är en text var.",
        "En mappningstabell och en ritning är en text var.",
    ),
    (
        "Jag granskar texterna efter hand, definitionerna först och besluten sist.",
        "Jag granskar texterna efter hand, definitionerna först.",
    ),
]

# Raden som interlingua text unapproved skriver om en godkänd text som har ändrats.
STALE_LINE = f"{PAGE}  changed since it was recorded as ai-approved on 2026-11-23 ({PAGE})"


def split_approval(text):
    """Dela sidan i raderna om godkännandet och resten.

    Raderna om godkännandet är nyckeln authorship i frontmattern och de
    indragna raderna under den.
    """
    approval, rest = [], []
    lines = text.split("\n")
    in_front_matter = False
    in_approval = False
    for number, line in enumerate(lines):
        if line == "---":
            in_front_matter = number == 0
            in_approval = False
            rest.append(line)
        elif in_front_matter and line == "authorship:":
            in_approval = True
            approval.append(line)
        elif in_front_matter and in_approval and line.startswith(" "):
            approval.append(line)
        else:
            in_approval = False
            rest.append(line)
    return "\n".join(approval), "\n".join(rest)


def main():
    failures = []

    base_text = subprocess.run(
        ["git", "show", f"{BASE}:{PAGE}"], capture_output=True, text=True, check=True
    ).stdout
    here_text = Path(PAGE).read_text(encoding="utf-8")

    expected = base_text
    for old, new in CHANGES:
        found = expected.count(old)
        if found != 1:
            sys.exit(f"Provet kan inte köras: basens sida har meningen {found} gånger, inte en: {old.strip()}")
        expected = expected.replace(old, new)

    base_approval, _ = split_approval(base_text)
    here_approval, here_rest = split_approval(here_text)
    _, expected_rest = split_approval(expected)

    # Fråga 1: sidan är basens sida med de tre ändringarna, och inget annat.
    if here_rest == expected_rest:
        print(f"1. Sidan är basens sida ({BASE}) med de tre ändringarna, tecken för tecken: {len(here_rest)} tecken lika.")
    else:
        failures.append("sidan är inte basens sida med de tre ändringarna")
        print("1. Sidan skiljer sig från basens sida med de tre ändringarna:")
        diff = difflib.unified_diff(
            expected_rest.split("\n"), here_rest.split("\n"), "väntat", "sidan", lineterm="", n=0
        )
        for line in diff:
            print("   " + line)

    # Fråga 2: raderna om godkännandet står kvar som på basen.
    if here_approval == base_approval and base_approval:
        print(f"2. Raderna om godkännandet i frontmattern är basens: {len(base_approval.splitlines())} rader lika.")
    else:
        failures.append("raderna om godkännandet i frontmattern är inte basens")
        print("2. Raderna om godkännandet i frontmattern skiljer sig från basens:")
        diff = difflib.unified_diff(
            base_approval.split("\n"), here_approval.split("\n"), "basen", "sidan", lineterm="", n=0
        )
        for line in diff:
            print("   " + line)

    # Fråga 3: interlingua räknar upp sidan som ändrad sedan den godkändes.
    listed = subprocess.run(
        [INTERLINGUA, "text", "unapproved", "."], capture_output=True, text=True, check=True
    ).stdout.split("\n")
    about_page = [line for line in listed if line.startswith(PAGE + "  ")]
    if about_page == [STALE_LINE]:
        print("3. interlingua text unapproved räknar upp sidan: " + STALE_LINE)
    else:
        failures.append("interlingua text unapproved räknar inte upp sidan som ändrad sedan den godkändes")
        said = about_page[0] if about_page else "ingen rad om sidan"
        print("3. interlingua text unapproved säger: " + said)

    if failures:
        print("FALLER:")
        for failure in failures:
            print("- " + failure)
        sys.exit(1)
    print("HÅLLER: de tre meningarna lyder som beställt, inget annat ord är ändrat och sidan väntar på nytt godkännande.")


if __name__ == "__main__":
    main()
