"""issue-266-befattningen.py: prov för ärende #266, kört från lagrets rot.

Ärendet flyttar Befattning (C-222) in i mappningstabellerna:

- VDML:s Position pekar på Befattning (C-222) först och Roll (C-074) sedan.
- ARIS har en rad för Role (OT_PERS_TYPE) med Roll (C-074) först, följd av
  Processägare (C-206) och Informationsägare (C-167), och inget av de tre
  begreppen står längre som omappat.
- Befattning (C-222) har text under Motsvarigheter som nämner VDML:s Position,
  ARIS Position och ArchiMates Business Actor, och som inte säger Business Role
  om befattningen själv.
- Roll (C-074) räknar inte längre upp Position bland de roller som alltid är
  rollen, och nämner ARIS Role.
- Aktör (C-073) säger att befattningen ritas som en allmän Business Actor.

Provet läser filerna och tolkar ingenting. Det faller (slutkod 1) med en rad
per fel.

Körning: <interlinguas python> docs/acceptance-shots/issue-266-befattningen.py [rot]
"""
import sys
from pathlib import Path

import yaml

root = Path(sys.argv[1] if len(sys.argv) > 1 else ".")
faults = []
holds = []


def claim(ok, text_ok, text_fault):
    (holds if ok else faults).append(text_ok if ok else text_fault)


def rows(table):
    data = yaml.safe_load((root / "mapping" / table).read_text(encoding="utf-8"))
    return {row["name"]: row for row in data["elements"]}, data


def section(concept, heading):
    text = next((root / "concepts").glob(concept + " *.md")).read_text(encoding="utf-8")
    if "## " + heading not in text:
        return ""
    return text.split("## " + heading, 1)[1].split("\n## ", 1)[0]


vdml, _ = rows("vdml.yaml")
position = vdml["Position"].get("concepts")
claim(position == ["C-222", "C-074"],
      "vdml.yaml: Position pekar på C-222 och sedan C-074",
      f"vdml.yaml: Position pekar på {position}, inte på C-222 och sedan C-074")

aris, aris_data = rows("aris.yaml")
role = aris.get("OT_PERS_TYPE", {}).get("concepts")
claim(role == ["C-074", "C-167", "C-206"],
      "aris.yaml: OT_PERS_TYPE pekar på C-074, C-167 och C-206",
      f"aris.yaml: OT_PERS_TYPE pekar på {role}, inte på C-074, C-167 och C-206")
unmapped = {entry["id"] for entry in aris_data["unmapped-concepts"]}
left = sorted(unmapped & {"C-074", "C-167", "C-206"})
claim(not left,
      "aris.yaml: C-074, C-167 och C-206 står inte som omappade",
      f"aris.yaml: {', '.join(left)} står kvar som omappade")

befattning = section("C-222", "Motsvarigheter")
claim("VDML" in befattning and "Position i en organisationsenhet motsvarar därför befattningen" in befattning,
      "C-222 Befattning: säger att VDML:s Position i en organisationsenhet är befattningen",
      "C-222 Befattning: säger inte att VDML:s Position i en organisationsenhet är befattningen")
claim("ARIS har Position" in befattning,
      "C-222 Befattning: nämner ARIS Position",
      "C-222 Befattning: nämner inte ARIS Position")
claim("Den ritas som en allmän Business Actor" in befattning and "Befattningen bovärd är en Business Actor." in befattning,
      "C-222 Befattning: befattningen ritas som en allmän Business Actor",
      "C-222 Befattning: säger inte att befattningen ritas som en allmän Business Actor")
claim("är rollen, inte befattningen" in befattning,
      "C-222 Befattning: simbanan med en befattnings namn är rollen",
      "C-222 Befattning: säger inte att simbanan med en befattnings namn är rollen")

roll = section("C-074", "Motsvarigheter")
claim("Position i en organisationsenhet, Performer" not in roll and "[[C-222 Befattning]]" in roll,
      "C-074 Roll: Position är inte längre alltid rollen, och texten länkar till befattningen",
      "C-074 Roll: räknar fortfarande Position bland rollerna, eller länkar inte till befattningen")
claim("Motsvarar Role i ARIS" in roll,
      "C-074 Roll: nämner ARIS Role",
      "C-074 Roll: nämner inte ARIS Role")

aktor = section("C-073", "Motsvarigheter")
claim("[[C-222 Befattning]]) ritas där som en allmän Business Actor" in aktor,
      "C-073 Aktör: befattningen ritas som en allmän Business Actor",
      "C-073 Aktör: säger inte att befattningen ritas som en allmän Business Actor")

for line in holds + faults:
    print("    " + line)
print("    FALLER" if faults else "    HÅLLER")
sys.exit(1 if faults else 0)
