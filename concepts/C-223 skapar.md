---
id: C-223
term: skapar
terms:
  - term: skapar
    language: sv
    status: preferred
    source: concept new
definition: relationstyp som anger att ett arkitekturelement skapar förekomsterna av ett annat arkitekturelement
kind: relation-type
key: creates
creation: true
---
# C-223 skapar

**Definition:** relationstyp som anger att ett arkitekturelement skapar förekomsterna av ett annat arkitekturelement

## Anmärkning

Relationen går från beteendet till det element beteendet skapar.

Från ett verksamhetsbeteende ([[C-157 Verksamhetsbeteende]]) får målet vara ett verksamhetsobjekt ([[C-159 Verksamhetsobjekt]]) eller ett informationsobjekt ([[C-060 Informationsobjekt]]). Hos Myndigheten för föreningsstöd skapar handläggningen Pröva en ansökan Ärendebeslutet, och funktionen Ta fram statistik skapar Riskindikator per förening. Den som skapar ett objekt skriver också i det. Den åtkomsten ([[C-101 har åtkomst till]]) följer av relationen och ritas inte dessutom.

Ett beteende som bara ändrar i ett objekt skapar det inte. Pröva en ansökan för Ärende från inkommet till avgjort och har åtkomst till det med läget skriver. Anta att tillsynen rättar i Riskindikator per förening. Tillsynen har då åtkomst till indikatorn, och Ta fram statistik skapar den.

Relationen gäller skapandet, också av ett objekt som aldrig lämnar beteendet. Anta att Pröva en ansökan skapar verksamhetsobjektet Kompletteringsbegäran, som bara används inne i handläggningen. Handläggningen skapar både den och Ärendebeslutet. Resultatet är det objekt beteendet skapar och någon utanför beteendet tar emot. Ärendebeslutet är ett resultat, för föreningen får det. Kompletteringsbegäran är inget resultat.

Flera beteenden får skapa samma objekt, och ett beteende får skapa flera. Anta att myndigheten också har handläggningen Ompröva ett beslut. Då skapar två handläggningar Ärendebeslutet. Relationen står på det innersta beteende som är registrerat. Processen Genomföra ansökningsomgången rymmer Pröva en ansökan, och relationen till Ärendebeslutet står på handläggningen. Processen får ingen egen. Är bara processen kartlagd står relationen på den, tills handläggningen registreras.

Skapandet följer inte realiseras av ([[C-094 realiseras av]]). Verksamhetsobjektet Ärende realiseras av informationsobjekten Ansökan och Förening. Den som skapar ett Ärende skapar inte Förening, som kommer ur registret. Relationen till ett informationsobjekt ritas därför för sig. Handläggningen Granska en redovisning skapar informationsobjektet Redovisning.
