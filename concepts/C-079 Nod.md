---
id: C-079
term: Nod
terms:
  - term: Nod
    language: sv
    source: catalogue
definition: "teknisk resurs som kör eller är värd för mjukvara och annan teknik"
kind: element-type
generic: "[[C-122 Resurs]]"
associative:
  - concept: '[[C-140 Teknikgränssnitt]]'
    label: består av
---
# C-079 Nod

**Definition:** teknisk resurs som kör eller är värd för mjukvara och annan teknik

## Anmärkning

En applikation ([[C-071 Applikation]]) använder ([[C-095 använder]]) noden den körs på, när ingen tekniktjänst ([[C-129 Tekniktjänst]]) är namngiven. Styr- och övervakningssystemet hos Brinkstadsbostäder körs lokalt i varje undercentral. Undercentralen är utrustning ([[C-090 Utrustning]]), och datorn i den är en nod. Systemet använder noden i varje undercentral.

Teknisk infrastruktur som flera lösningar ([[C-055 Lösning]]) körs på är en plattform ([[C-072 Plattform]]).

En nod består av ([[C-062 består av]]) sina teknikgränssnitt ([[C-140 Teknikgränssnitt]]), när någon har nytta av att rita dem.

## Motsvarigheter

Motsvarar ArchiMates Node, delat med [[C-072 Plattform]]; raden är markerad som tveksam i mappningstabellen för ArchiMate.

Motsvarar Node i Unified Modeling Language (UML), delat med Plattform som i ArchiMate-tabellen: plattform när flera lösningar körs på den. Simbanan (ActivityPartition) är noden när den är döpt efter en.
