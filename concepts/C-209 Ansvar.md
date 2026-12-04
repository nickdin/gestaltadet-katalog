---
id: C-209
term: Ansvar
terms:
  - term: Ansvar
    language: sv
    status: preferred
    source: concept new
definition: skyldighet för en roll att svara för ett styrobjekts utfall, för ett arkitekturelement, för förekomsterna av det eller för arkitekturbeskrivningarna av ett arkitekturobjekt, och att stå till svars för det
associative:
  - concept: '[[C-074 Roll]]'
    label: bärs av
  - concept: '[[C-003 Styrobjekt]]'
    label: avser
  - concept: '[[C-189 Mandat]]'
    label: förutsätter
  - concept: '[[C-185 Bedömning]]'
    label: prövas genom
---
# C-209 Ansvar

**Definition:** skyldighet för en roll att svara för ett styrobjekts utfall, för ett arkitekturelement, för förekomsterna av det eller för arkitekturbeskrivningarna av ett arkitekturobjekt, och att stå till svars för det

## Anmärkning

Ansvar och mandat ([[C-189 Mandat]]) är två ord för samma plats. Mandatet är rätten att besluta om något. Ansvaret är att svara för hur det går. För varje sak som ägs beslutar den som svarar för den. Det är regeln som gör ägande prövbart: den som svarar för något utan att få besluta om det kan inte bära ansvaret.

Ett begrepp, ingen egen typ. Ansvaret för ett styrobjekt följer mandatet över det och skrivs inte med någon relation. Ansvaret för ett arkitekturelement skrivs med ansvarar för ([[C-208 ansvarar för]]): informationsägarens för informationsobjektet, processägarens för verksamhetsbeteendet. Ansvaret för förekomsterna, de enskilda ärendena och uppgifterna, är linjechefens ([[C-207 Linjechef]]). Det läses ur vilken organisationsenhet som tilldelas ([[C-096 tilldelas]]) beteendet. Arkitekturansvaret ([[C-117 Arkitekturansvar]]) är ett ansvar för arkitekturbeskrivningarna av ett arkitekturobjekt, inte för objektet självt.

När ett styrobjekt delegeras ([[C-214 Delegation]]) följer ansvaret för det med mandatet. Ansvaret för det omslutande styrobjektet stannar hos den som delegerar. Delegation av beslut i ärenden flyttar inget ansvar. [[0044-delegation-ar-ett-eget-begrepp-ett-delegerat-styrobjekt-tar-mandat-ansvar-och-ram-med-sig-och-beslutanderatt-i-arenden-flyttar-inget-ansvar|Beslut 44]].

Ansvaret kan inte bäras utan medel, för ingen kan svara för ett utfall den inte kan flytta. Befogenheten kan däremot hållas utan medel: den är en regel i arbetsordningen. Fyra saker måste finnas:

- befogenheten, en regel ([[C-020 Regel]]);
- ramen ([[C-210 Ram]]) över styrobjektet;
- ett styrobjekt skuret så att besluten når det utfallet beror på, provet för ett snitt i Lösning ([[C-055 Lösning]]);
- att utfallet prövas mot målet ([[C-017 Mål]]) genom en bedömning ([[C-185 Bedömning]]) som leder till styrbeslut ([[C-019 Styrbeslut]]).

Saknas något av dem har rollen befogenheten men kan inte bära ansvaret. [[0036-losningen-skars-dar-kopplingen-ar-los-ansvar-ram-och-koppling-ar-begrepp-utan-elementtyp-ramen-foljer-mandatet-och-den-som-svarar-for-en-sak-beslutar-om-den|Beslut 36]].

Ett ansvar är komplett när ägaren håller allt som måste vägas mot vartannat för att nå utfallet. Hålls två sådana saker av olika ägare kan ingen av dem väga. Då avgör den närmaste ägare som håller båda. Varje ofullständigt ansvar flyttar på så sätt beslut uppåt. Blir de många styrs verksamheten centralt utan att någon har valt det, se Centralisering ([[C-220 Centralisering]]). Ägaren högst upp hinner inte möta alla lägen, se Komplexitet ([[C-219 Komplexitet]]). Därför ska snittet mellan två ansvar gå där kopplingen ([[C-211 Koppling]]) är lös. [[0049-livskraft-ar-mattstocken-for-styrningen-samordning-granskning-komplexitet-och-centralisering-ar-nya-begrepp-kopplingen-rader-ocksa-mellan-ansvar-och-lagarna-far-en-egen-sida|Beslut 49]].

Tvärfunktionellt ansvar är inget eget begrepp. Ordet betyder en av tre saker. Det kan vara ett mandat för en aspekt ([[C-006 Aspektbaserad styrning]]): rollen fastställer regler för alla och ger råd i fallen, och svarar för reglerna men inte för utfallet. Det kan vara ett ansvar för ett omslutande styrobjekt med ram och mandat, och då är det vanligt ägande. Oftast betyder det ett ansvar för ett utfall utan ram och mandat. Rollen svarar då för något den inte får besluta om, och kan inte bära ansvaret. Det som fungerar tvärs över enheterna är det första. [[0056-den-virtuella-funktionen-ar-ett-team-som-utfor-en-verksamhetsfunktion-medlemmens-chef-svarar-for-arbetet-tills-en-fast-ram-lanar-ut-tiden-och-tvarfunktionellt-ansvar-ar-inget-eget-begrepp|Beslut 56]].

## Motsvarigheter

Att en roll har befogenheten men inte kan bära ansvaret är vad som händer med pm3:s två objektägare, se Lösningsstyrning ([[C-047 Lösningsstyrning]]): objektägaren från verksamheten svarar för lösningen, IT håller ramen och forumet beslutar. [[0036-losningen-skars-dar-kopplingen-ar-los-ansvar-ram-och-koppling-ar-begrepp-utan-elementtyp-ramen-foljer-mandatet-och-den-som-svarar-for-en-sak-beslutar-om-den|Beslut 36]].

## Exempel

Lösningsägaren för Felanmälan svarar för att utformningen klarar att en felanmälan är åtgärdad inom fem arbetsdagar, och beslutar om hur processen, informationen och fastighetssystemets modul ska fungera ihop. Hen beslutar inte om bovärdarnas bemanning och kan därför inte ensam svara för målet ([[0048-produktionsstyrning-ar-utvecklingsstyrningens-tvilling-malet-hor-till-domanen-och-en-losnings-hemdoman-ska-rymma-produktionen-som-utfor-dess-beteende|beslut 48]]). Ansvaret är ofullständigt, och varje avvägning mellan fler bovärdar och en ändrad process går till vd ([[0049-livskraft-ar-mattstocken-for-styrningen-samordning-granskning-komplexitet-och-centralisering-ar-nya-begrepp-kopplingen-rader-ocksa-mellan-ansvar-och-lagarna-far-en-egen-sida|beslut 49]]). Kontorschefen svarar för att den enskilda felanmälan från hyresgästen i Åbrinken blir åtgärdad. IT-chefen svarar för att vyn över Felanmälan visar bolaget som det är ordnat. Generaldirektören svarar för myndighetens uppdrag inför regeringen.
