---
id: C-071
term: Applikation
terms:
  - term: Applikation
    language: sv
    source: catalogue
definition: "avgränsad programvara som tillhandahåller funktionalitet åt verksamheten genom ett eget gränssnitt"
kind: element-type
generic: "[[C-122 Resurs]]"
associative:
  - concept: '[[C-128 Applikationstjänst]]'
    label: använder
  - concept: '[[C-071 Applikation]]'
    label: använder
  - concept: '[[C-129 Tekniktjänst]]'
    label: använder
  - concept: '[[C-072 Plattform]]'
    label: använder
  - concept: '[[C-079 Nod]]'
    label: använder
  - concept: '[[C-139 Applikationsgränssnitt]]'
    label: består av
  - concept: '[[C-139 Applikationsgränssnitt]]'
    label: använder
  - concept: '[[C-140 Teknikgränssnitt]]'
    label: använder
---
# C-071 Applikation

**Definition:** avgränsad programvara som tillhandahåller funktionalitet åt verksamheten genom ett eget gränssnitt

## Anmärkning

En applikation ses på två sätt. Som den är utformad är den en komponent i en lösning ([[C-055 Lösning]]). Det fungerande systemet är en resurs ([[C-122 Resurs]]) i produktionen.

En applikation realiserar ([[C-094 realiseras av]]) de applikationstjänster ([[C-128 Applikationstjänst]]) den ger. Föreningsregistret hos Myndigheten för föreningsstöd realiserar Slå upp förening. Applikationen använder ([[C-095 använder]]) själv andra applikationers tjänster och tekniktjänster ([[C-129 Tekniktjänst]]). Ärendesystemet använder applikationstjänsten Beräkna verksamhetsbidrag, och Föreningsregistret använder tekniktjänsten Databaslagring.

Den som inte har namngett någon applikationstjänst ritar relationen direkt till applikationen. Hos Brinkstadsbostäder använder processen Åtgärda en felanmälan fastighetssystemet. Fastighetssystemet använder Ekonomisystemet när det skickar verifikationer dit. Samma par ritas på ett sätt: mot tjänsten när den är namngiven, annars mot applikationen.

En applikation använder också den plattform ([[C-072 Plattform]]) eller nod ([[C-079 Nod]]) den körs på. Ekonomisystemet hos Myndigheten för föreningsstöd använder den gemensamma plattformen i datahallen. Också här ritas samma par på ett sätt: mot tekniktjänsten när den är namngiven, annars mot plattformen eller noden. Föreningsregistret använder tekniktjänsten Databaslagring, som plattformen realiserar, och får därför ingen egen relation till plattformen. En applikation kan använda flera plattformar och noder.

En applikation består av ([[C-062 består av]]) sina applikationsgränssnitt ([[C-139 Applikationsgränssnitt]]), när någon har nytta av att rita dem. Har en tjänst flera gränssnitt får den applikation som använder tjänsten också använda ett av dem. Det gäller både applikationsgränssnitt och teknikgränssnitt ([[C-140 Teknikgränssnitt]]).

Systemägare är vardagens ord för den som ansvarar ([[C-209 Ansvar]]) för en applikation inför ägaren till lösningen där applikationen är en komponent. Systemägaren har inget mandat ([[C-189 Mandat]]), för applikationen är inget styrobjekt ([[C-003 Styrobjekt]]). Är applikationen en komponent i två lösningar ansvarar systemägaren inför båda lösningsägarna. Är de två oense avgör den närmaste ägare som håller båda lösningarna. Systemägaren är skild från informationsägaren ([[C-167 Informationsägare]]) till det applikationen lagrar och från lösningsägaren ([[C-055 Lösning]]). Systemägare är inget begrepp.

Återställningstiden är ett krav ([[C-021 Krav]]) på applikationen: hur fort applikationen måste vara i bruk igen. Den härleds ur kontinuitetskravet på de verksamhetsbeteenden ([[C-157 Verksamhetsbeteende]]) som använder applikationen. Anta att Åtgärda en felanmälan hos bostadsbolaget får stå still högst fyra timmar. Anta också att en reservrutin säger hur processen utförs utan fastighetssystemet, och att processen då klarar en dag utan det. Utan reservrutinen måste fastighetssystemet vara i bruk inom fyra timmar. När flera beteenden använder samma applikation gäller den kortaste tiden.

## Motsvarigheter

Motsvarar ArchiMates Application Component.

Motsvarar Component i Unified Modeling Language (UML), och Actor när aktören är ett annat system. Komponenterna inuti en applikation är dess insida och ritas inte i lagret. Applikationen består av sina gränssnitt (Interface, Port), realiseras av sin artefakt (Manifestation) och använder det gränssnitt kopplingen (Connector) går till.
