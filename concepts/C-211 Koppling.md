---
id: C-211
term: Koppling
terms:
  - term: Koppling
    language: sv
    status: preferred
    source: concept new
definition: grad i vilken en ändring i ett arkitekturelement, en lösning eller ett styrobjekt tvingar fram en ändring i ett annat vid samma tidpunkt
associative:
  - concept: '[[C-055 Lösning]]'
    label: råder mellan
  - concept: '[[C-003 Styrobjekt]]'
    label: råder mellan
  - concept: '[[C-069 Verksamhetsförmåga]]'
    label: råder mellan
---
# C-211 Koppling

**Definition:** grad i vilken en ändring i ett arkitekturelement, en lösning eller ett styrobjekt tvingar fram en ändring i ett annat vid samma tidpunkt

## Anmärkning

Ett begrepp, ingen egen typ. Tät och lös är skalans två ändar och står i texten, inte som egna begrepp. Tät koppling betyder att det ena måste ändras samtidigt som det andra: ingen slack i tid, inget utbyte av delar. Lös koppling betyder att det ena kan ändras utan att det andra måste ändras samtidigt.

Kopplingen är måttet på ett snitt. Gränsen mellan två lösningar ([[C-055 Lösning]]) går där kopplingen är lös, och en leveransprodukt ([[C-174 Leveransprodukt]]) med krav ([[C-021 Krav]]) är formen för en lös koppling. Kopplingen är ett omdöme man gör när man skär, inte något som registreras mellan varje par av lösningar. Den som skär hittar täta kopplingar av två sorter. En tät koppling som går att lösa blir ett initiativ ([[C-012 Initiativ]]) i portföljen. En som inte går att lösa skrivs som en bedömning ([[C-185 Bedömning]]) på lösningen, som dess ägare bär med öppna ögon. [[0036-losningen-skars-dar-kopplingen-ar-los-ansvar-ram-och-koppling-ar-begrepp-utan-elementtyp-ramen-foljer-mandatet-och-den-som-svarar-for-en-sak-beslutar-om-den|Beslut 36]].

Kopplingen råder också mellan styrobjekt ([[C-003 Styrobjekt]]) och mellan det två ägare håller. Regeln är densamma: ett snitt mellan två ansvar ([[C-209 Ansvar]]) ska gå där kopplingen är lös. Tätast är kopplingen mellan en lösnings beteende och produktionen som utför det, se Verksamhetsdomän ([[C-008 Verksamhetsdomän]]). Ett löst snitt är också en dämpare av komplexiteten ([[C-219 Komplexitet]]). [[0049-livskraft-ar-mattstocken-for-styrningen-samordning-granskning-komplexitet-och-centralisering-ar-nya-begrepp-kopplingen-rader-ocksa-mellan-ansvar-och-lagarna-far-en-egen-sida|Beslut 49]].

Kopplingen råder också mellan två förmågor ([[C-069 Verksamhetsförmåga]]). Där mäts den i målen. Kopplingen är lös när målet för den ena förmågan kan ändras utan att målet för den andra måste ändras. Provet står i Verksamhetsförmåga. En tät koppling i arbetet, i ett system eller i bemanningen, säger däremot ingenting om förmågan. Den hör till lösningen. Så länge en lösning bär två förmågor finns inget snitt, och en tät koppling inuti lösningen är ingen brist. Den som delar en förmåga prövar ändå alltid om lösningen ska skäras. Först när ägaren skär är den täta kopplingen en av de två sorterna ovan.

Ordet är Charles Perrows, ur Normal Accidents (1984), där tät koppling tillsammans med sammansatta samspel är det som gör olyckor oundvikliga.

## Exempel

Fastighetssystemets moduler delar grunddata och release: tät koppling mellan Felanmälan och Hyra. Ansökningshandläggningen använder leveransprodukten Registeruppgifter om föreningar: lös koppling. Processen Åtgärda en felanmälan och bovärdarnas ärenden: tät koppling mellan det teknisk chef och kontorscheferna håller. Målet för Beräkning av bidrag skärps utan att målet för Bedömning av rätt till bidrag ändras: lös koppling mellan två förmågor.
