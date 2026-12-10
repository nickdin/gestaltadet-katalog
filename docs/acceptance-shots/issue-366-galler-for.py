"""Proof for issue #366: the page Informationskartläggning says which rule applies to what.

Usage: python3 issue-366-galler-for.py <path to informationskartlaggning.md>

The page is split at its second-level headings, and each check reads one
section. Exit status 0 means every check held, 1 that at least one fell.
"""

import re
import sys


def sections(text: str) -> dict[str, str]:
    """Return the page's sections keyed by their second-level heading."""
    parts = re.split(r"^## (.+)$", text, flags=re.MULTILINE)
    return {parts[i].strip(): parts[i + 1] for i in range(1, len(parts), 2)}


def main() -> int:
    page = sections(open(sys.argv[1], encoding="utf-8").read())
    step4 = page["Steg 4: gå igenom kartan ur tre perspektiv"]
    step5 = page["Steg 5: skriv varje fynd som en avvikelse eller en bedömning"]
    carries = page["Vad kartan bär och inte bär"]
    follow_up = page["Följdfrågor under varje huvudfråga"]
    deviation = next(
        (line for line in step5.splitlines() if line.startswith("- **Informationssäkerhet: en avvikelse.**")),
        "",
    )
    checks = {
        "step 4 links the relation type gäller för (C-231)": "[[C-231 gäller för|gäller för]]" in step4,
        "step 4 says the rule is not on the map": "Regeln står inte på kartan." in step4,
        "step 5 says the rule applies to the storage areas and so to grupprummet": (
            "Regeln gäller för myndighetens lagringsytor, och alltså för grupprummet." in deviation
        ),
        "step 5 says a finding against a provision is an assessment": (
            "Bestämmelsen är ändå inget styrmedel, och ett fynd mot den är en bedömning." in step5
        ),
        "the section on what the map carries says it carries no rules": "Kartan bär inga regler heller." in carries,
        "the follow-up questions ask which rules apply to the storage area": (
            "- Vilka regler gäller för lagringsytan, och följer lagringsytan dem?" in follow_up
        ),
    }
    for name, held in checks.items():
        print(("held  " if held else "FELL  ") + name)
    return 0 if all(checks.values()) else 1


if __name__ == "__main__":
    sys.exit(main())
