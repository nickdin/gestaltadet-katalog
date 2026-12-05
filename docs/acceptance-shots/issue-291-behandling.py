#!/usr/bin/env python3
"""Prov för ärende #291: planen bär reglerna, och gallringsfristen ritas inte i lagret.

Körs från lagrets rot, eller med lagrets rot som argument:

    python3 docs/acceptance-shots/issue-291-behandling.py [rot]

Provet läser tre saker och slutar med slutkod 1 och raden FALLER om någon är fel:

1. Att anmärkningen i Behandling (C-168) säger "för de regler de bär" och inte
   "för de regler de fastställer", och att definitionen är orörd.
2. Att anmärkningen i Gallring (C-200) säger att regeln inte registreras som
   element i lagret, att ingen mening säger motsatsen, och att begreppet
   fortfarande säger att tillämpningsbesluten är regler som planen bär.
3. Att beslut 31 har en not överst, före raden om vem som beslutade, som säger
   vad som avvisades. Noten från beslut 100 ska stå kvar, och det avvisade
   alternativet i brödtexten ska lyda som förut: ett äldre beslut skrivs inte om.
"""
import pathlib
import re
import sys

ROOT = pathlib.Path(sys.argv[1] if len(sys.argv) > 1 else ".")
BEHANDLING = ROOT / "concepts" / "C-168 Behandling.md"
GALLRING = ROOT / "concepts" / "C-200 Gallring.md"
ADR = ROOT / "docs" / "adr"

DEFINITION_168 = (
    "**Definition:** åtgärd som utförs på uppgifter, som att samla in, sammanställa, "
    "ändra, lämna ut eller radera dem, för ett bestämt behandlingsändamål"
)
DEFINITION_200 = (
    "**Definition:** förstöring av allmänna handlingar, beslutad per handlingsslag "
    "eller handlingstyp med en frist"
)
# Det avvisade alternativet i beslut 31, som det lyder på basen.
REJECTED = (
    "- **Gallringsfrist som regel (`C-020`) med representationen som styrobjekt.** "
    "Styrobjekt (`C-003`) är verksamheten, en domän, en portfölj, inte en blankett. "
    "Fristen är det planen fastställer. Avvisat."
)
NOT_REGISTERED = r"registreras inte som element i lagret"
REGISTERED = r"[Rr]egel\w*[^.\n]*\bregistreras (?:också |även )?som element i lagret"


def remark(path):
    """Texten under rubriken Anmärkning, fram till nästa rubrik."""
    text = path.read_text(encoding="utf-8")
    match = re.search(r"^## Anmärkning\n(.*?)(?=^## |\Z)", text, re.S | re.M)
    if match is None:
        raise SystemExit(f"FALLER: {path} har ingen rubrik Anmärkning")
    return match.group(1)


def yes(value):
    return "ja" if value else "NEJ"


failures = []

# 1. Behandling (C-168)
text_168 = BEHANDLING.read_text(encoding="utf-8")
remark_168 = remark(BEHANDLING)
bears = remark_168.count("för de regler de bär")
establishes = text_168.count("för de regler de fastställer")
definition_168 = DEFINITION_168 in text_168.splitlines()
print(
    f'1. Behandling (C-168): "för de regler de bär" {bears} gång i anmärkningen, '
    f'"för de regler de fastställer" {establishes} gånger, '
    f"definitionen orörd: {yes(definition_168)}"
)
if bears != 1 or establishes != 0 or not definition_168:
    failures.append("1")

# 2. Gallring (C-200)
text_200 = GALLRING.read_text(encoding="utf-8")
remark_200 = remark(GALLRING)
sentences = re.split(r"(?<=[.:])\s+", remark_200)
not_registered = sum(1 for s in sentences if re.search(NOT_REGISTERED, s))
registered = sum(1 for s in sentences if re.search(REGISTERED, s))
plan_bears = "är regler ([[C-020 Regel]]) som planen bär" in remark_200
definition_200 = DEFINITION_200 in text_200.splitlines()
print(
    f"2. Gallring (C-200): {not_registered} mening säger att regeln inte registreras "
    f"som element i lagret, {registered} säger motsatsen, "
    f"tillämpningsbesluten är regler som planen bär: {yes(plan_bears)}, "
    f"definitionen orörd: {yes(definition_200)}"
)
if not_registered != 1 or registered != 0 or not plan_bears or not definition_200:
    failures.append("2")

# 3. Beslut 31
files = sorted(ADR.glob("0031-*.md"))
if len(files) != 1:
    raise SystemExit(f"FALLER: {len(files)} filer heter 0031-*.md i {ADR}")
lines = files[0].read_text(encoding="utf-8").splitlines()
decided = next((i for i, line in enumerate(lines) if line.startswith("Beslutat av")), 0)
notes = [
    line for line in lines[:decided]
    if line.startswith("*") and line.endswith("*")
]
about_rejected = [
    note for note in notes
    if "avvisa" in note
    and "Regel (`C-020`)" in note
    and "styrobjekt" in note
    and re.search(NOT_REGISTERED, note)
]
note_100 = any("[[0100-" in note for note in notes)
rejected_untouched = lines.count(REJECTED) == 1
print(
    f"3. Beslut 31: {len(about_rejected)} not överst om vad som avvisades, "
    f"av {len(notes)} noter, noten från beslut 100 står kvar: {yes(note_100)}, "
    f"det avvisade alternativet i brödtexten orört: {yes(rejected_untouched)}"
)
if len(about_rejected) != 1 or not note_100 or not rejected_untouched:
    failures.append("3")

if failures:
    print("FALLER: punkt " + ", ".join(failures))
    sys.exit(1)
print("HÅLLER: planen bär reglerna, och regeln registreras inte som element i lagret.")
