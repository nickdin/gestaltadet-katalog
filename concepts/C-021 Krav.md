---
id: C-021
term: Krav
terms:
  - term: Krav
    language: sv
    source: catalogue
definition: regel som anger en egenskap som styrobjektet ska ha
kind: governance-type
associative:
  - concept: '[[C-018 Princip]]'
    label: kan härledas ur
generic: '[[C-020 Regel]]'
---
# C-021 Krav

**Definition:** regel som anger en egenskap som styrobjektet ska ha

## Anmärkning

Ett krav är en sorts regel ([[C-020 Regel]]): regeln anger vad som ska gälla, kravet att det som ska gälla är en egenskap hos styrobjektet. Styrobjektet prövas mot kravet, och prövningen är binär. Ett krav kan härledas ur en princip via dess konsekvenser, eller komma direkt ur påverkan ([[C-184 Påverkan]]): lag och förordning, eller den överordnade nivåns krav på styrobjekten under den. Ursprunget är regelns, och kravet ärver det. Kravet ärver också regelns relation gäller för ([[C-231 gäller för]]). Den säger vilken del av styrobjektet kravet ska tillämpas på. Teknisk chef hos Brinkstadsbostäder kräver att Åtgärda en felanmälan får stå still högst fyra timmar. Styrobjektet är lösningen som processen ligger i, och kravet gäller för processen. Kravet får ha ett mått ([[C-233 Mått]]), här timmar som processen står still. Egenskapen ett krav anger behöver inte vara en mätbar egenskap ([[C-234 Mätbar egenskap]]). Det är inte ett systemkrav i kravhanteringens mening: kravet är ett styrmedel som styrobjektet prövas mot, inte en beskrivning av vad ett system ska göra.

## Motsvarigheter

SBVR skiljer inte kravet från regeln; lagret behåller ordet för att arkitekter säger krav och ArchiMate har Requirement.

## Exempel

"Alla informationsutbyten ska ha en utpekad informationsägare."
