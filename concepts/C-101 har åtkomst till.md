---
id: C-101
term: har åtkomst till
terms:
  - term: har åtkomst till
    language: sv
    source: catalogue
definition: "relationstyp som anger att ett arkitekturelement kan läsa eller skriva ett annat arkitekturelement"
kind: relation-type
key: accesses
access: true
---
# C-101 har åtkomst till

**Definition:** relationstyp som anger att ett arkitekturelement kan läsa eller skriva ett annat arkitekturelement

## Anmärkning

Relationen går från det beteendeelement som har åtkomsten till det element det läser eller skriver. Ett beteende som skapar ([[C-223 skapar]]) ett objekt skriver också i det. Den åtkomsten följer av skapandet och ritas inte dessutom.

Från ett verksamhetsbeteende ([[C-157 Verksamhetsbeteende]]) får målet vara ett verksamhetsobjekt ([[C-159 Verksamhetsobjekt]]), ett informationsobjekt ([[C-060 Informationsobjekt]]), en representation ([[C-085 Representation]]) eller en lagringsyta ([[C-165 Lagringsyta]]). Åtkomsten följer realiseras av ([[C-094 realiseras av]]) ett steg: den som har åtkomst till ett verksamhetsobjekt har också åtkomst till informationsobjekten som realiserar det. Den åtkomsten ritas inte; ritas den ändå är den överflödig. Åtkomst direkt till ett informationsobjekt ritas där den inte följer av verksamhetsobjektet: ett uppslag i ett register, ett utlämnande, en sammanställning. Åtkomsten följer däremot inte aggregerar ([[C-100 aggregerar]]). Åtkomst till Förening hos Myndigheten för föreningsstöd ger ingen åtkomst till Bankkonto, som Förening aggregerar, så en ritad åtkomst till Bankkonto är inte överflödig. Åtkomsten följer inte heller ger form åt ([[C-232 ger form åt]]). Åtkomst till Ansökan ger ingen åtkomst till ansökningstabellen i datalagret, som ger form åt Ansökan.

Åtkomsten till en representation ritas för det beteende som tar emot, upprättar, kopierar, lämnar ut eller gallrar den. Den härleds aldrig och är aldrig överflödig. Ett beteende som bara läser representationen ritas inte mot den. Pröva en ansökan läser Ansökan i ärendets mapp, och det syns redan: beteendet har åtkomst till Ansökan och till mappen, och en representation av Ansökan ligger där.

Åtkomsten till en lagringsyta säger att beteendet använder ytan. Den ritas alltid och härleds aldrig. Åtgärda en felanmälan har åtkomst till pärmen på områdeskontoret, och Ta fram statistik har åtkomst till datalagret. Beteendet når ett informationsobjekt på en lagringsyta när tre saker gäller: beteendet har åtkomst till objektet, beteendet har åtkomst till ytan, och en representation av objektet ligger på ytan. Så visar lagret vilka beteenden som når objektet på just den ytan.

Paret beteende och informationsobjekt är ankaret för behandlingen ([[C-168 Behandling]]). Förteckningarna utanför lagret fäster tre svar på paret: ändamålet, kravet på tillgänglighet och kravet på spårbarhet. Relationen bär inget av svaren.

Relationen bär fältet `access` med värdet `read`, `write` eller `read-write`; markeringen `access: true` på begreppet säger det. Ur två åtkomster till samma objekt, ett beteende som skriver och ett som läser, härleder programmet flödet mellan beteendena. Det flödet lagras aldrig som flödar till ([[C-097 flödar till]]).

## Motsvarigheter

Motsvarar ArchiMates Access.

Motsvarar en handlings läsning eller skrivning av ett objekt i Unified Modeling Language (UML) (StructuralFeatureAction, LinkAction).
