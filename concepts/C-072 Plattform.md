---
id: C-072
term: Plattform
terms:
  - term: Plattform
    language: sv
    source: catalogue
definition: teknisk infrastruktur som flera lösningar körs på
kind: element-type
generic: "[[C-122 Resurs]]"
associative:
  - concept: '[[C-140 Teknikgränssnitt]]'
    label: består av
---
# C-072 Plattform

**Definition:** teknisk infrastruktur som flera lösningar körs på

## Anmärkning

En plattform är delad: flera lösningar ([[C-055 Lösning]]) körs på den. Teknisk infrastruktur som bär en enda lösning är en nod ([[C-079 Nod]]). Myndigheten för föreningsstöd har en gemensam plattform i datahallen, och fyra av systemen körs på den. Leverantörens driftmiljö bär bara Föreningsportalen och är en nod.

En applikation ([[C-071 Applikation]]) använder ([[C-095 använder]]) plattformen den körs på. Ekonomisystemet använder plattformen i datahallen. Är tekniktjänsten ([[C-129 Tekniktjänst]]) namngiven använder applikationen tjänsten i stället, som Föreningsregistret använder Databaslagring. Den som vill veta vilka applikationer som drabbas om plattformen stannar läser därför båda vägarna: direkt till plattformen och genom dess tekniktjänster.

Relationen skiljer inte på att köras på plattformen och att bara nyttja den. Anta att Föreningsportalen körs hos leverantören men sparar sina bilagor på myndighetens plattform. Både portalen och Ekonomisystemet använder då plattformen. Läggs datahallen ned måste Ekonomisystemet flytta, men portalen behöver bara en ny plats för bilagorna. Den som vill visa skillnaden namnger tekniktjänsterna: Ekonomisystemet använder Applikationsdrift, och portalen använder Databaslagring.

En plattform består av ([[C-062 består av]]) sina teknikgränssnitt ([[C-140 Teknikgränssnitt]]), när någon har nytta av att rita dem.

## Motsvarigheter

Delar ArchiMates Node med [[C-079 Nod]]; raden är markerad som tveksam i mappningstabellen för ArchiMate.

Delar Node i Unified Modeling Language (UML) med [[C-079 Nod]]: plattform när flera lösningar körs på den, efter definitionen.
