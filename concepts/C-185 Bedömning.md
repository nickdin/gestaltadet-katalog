---
id: C-185
term: Bedömning
terms:
  - term: Bedömning
    language: sv
    status: preferred
    source: concept new
definition: omdöme om hur en påverkan slår mot ett styrobjekts ändamål, mål eller styrmedel
kind: governance-type
associative:
  - concept: '[[C-184 Påverkan]]'
    label: härleds ur
  - concept: '[[C-017 Mål]]'
    label: prövar mot
  - concept: '[[C-019 Styrbeslut]]'
    label: leder till
  - concept: '[[C-022 Ändamål]]'
    label: prövar mot
  - concept: '[[C-015 Styrmedel]]'
    label: prövar mot
---
# C-185 Bedömning

**Definition:** omdöme om hur en påverkan slår mot ett styrobjekts ändamål, mål eller styrmedel

## Anmärkning

Typ i styrmedelsfamiljen, som Ändamål och Påverkan: ingen prövas mot en bedömning, men den är länken mellan det som händer och det som beslutas. Bedömningen härleds ur ([[C-064 härleds ur]]) den påverkan ([[C-184 Påverkan]]) den gäller och prövar den mot ett ändamål, ett mål eller ett annat styrmedel. Bedömningen ändrar inte det den prövar mot. I lagret skrivs prövar mot med relationstypen påverkar ([[C-102 påverkar]]). Ett styrmedel som svarar på bedömningen härleds ur den.

Bedömningen är någons vid en tidpunkt. Den står i en bärare ([[C-016 Bärare]]), riskanalysen, omvärldsanalysen, som fastställs av ([[C-183 fastställs av]]) den som gjort den, och en bedömning kan bygga på en annan. Styrka, svaghet, möjlighet och hot, SWOT, är fyra slags bedömning och står som ord i bedömningens text, inte som begrepp. En risk ([[C-186 Risk]]) är en bedömning med sannolikhet och följd.

Bedömningen av utfallet mot målet ([[C-017 Mål]]) sluter styrningens krets: den leder till styrbeslut ([[C-019 Styrbeslut]]), och genom den prövas ansvaret ([[C-209 Ansvar]]) för styrobjektet. [[0036-losningen-skars-dar-kopplingen-ar-los-ansvar-ram-och-koppling-ar-begrepp-utan-elementtyp-ramen-foljer-mandatet-och-den-som-svarar-for-en-sak-beslutar-om-den|Beslut 36]].

Utfallet är då den påverkan bedömningen gäller. Det är en intern påverkan ([[C-030 Intern påverkan]]), ett förhållande inne i organisationen. Månadsrapporten hos Myndigheten för föreningsstöd visar att sju av tio ansökningar beslutades inom fyra månader. Generaldirektören bedömer det mot målet nio av tio.

Bedömningen av utfallet når ägaren på två vägar. Uppföljningen går genom linjen: den som svarar för förekomsterna rapporterar. Granskningen ([[C-218 Granskning]]) prövar förekomsterna direkt, förbi linjen. Det ägaren bedömer med är ett bedömningsunderlag ([[C-221 Bedömningsunderlag]]) när en lösning lämnar det: månadsrapporten till generaldirektören om ansökningar äldre än tre månader, eller granskarens rapport. Lagret har ingen relation mellan underlaget och bedömningen. [[0049-livskraft-ar-mattstocken-for-styrningen-samordning-granskning-komplexitet-och-centralisering-ar-nya-begrepp-kopplingen-rader-ocksa-mellan-ansvar-och-lagarna-far-en-egen-sida|Beslut 49]].

## Motsvarigheter

Motsvarar Assessment i Business Motivation Model och i ArchiMates motivationsmodell ([[0025-paverkan-och-bedomning-ar-elementtyper-strategin-ar-sammanhangande-styrbeslut-visionen-ar-ett-mal-utan-matt-och-bmm-tas-in-med-andamalet-som-katalogens-tillagg|beslut 25]]).

## Exempel

Att föreningarna blir färre är ett hot mot målet att stödet når hela föreningslivet; att hyresgästerna blir äldre är en möjlighet för bolagets trygghetsboenden.
