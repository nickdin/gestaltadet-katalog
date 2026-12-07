---
id: C-138
term: Verksamhetsgränssnitt
terms:
  - term: Verksamhetsgränssnitt
    language: sv
    source: catalogue
  - term: Kanal
    language: sv
    source: catalogue
definition: "gränssnitt där en aktör gör verksamhetstjänster tillgängliga"
kind: element-type
generic: "[[C-076 Gränssnitt]]"
associative:
  - concept: '[[C-139 Applikationsgränssnitt]]'
    label: realiseras av
  - concept: '[[C-071 Applikation]]'
    label: realiseras av
---
# C-138 Verksamhetsgränssnitt

**Definition:** gränssnitt där en aktör gör verksamhetstjänster tillgängliga

## Anmärkning

Kallas också kanal: där verksamheten gör sina tjänster tillgängliga är också det människor använder för att nå den, samma sak sedd från två håll. Resor går genom kanaler ([[C-147 Resa]]).

En aktör ([[C-073 Aktör]]) består av ([[C-062 består av]]) sina kanaler. Anta att hyresgästen hos Brinkstadsbostäder kan anmäla ett fel i appen, på telefon eller på områdeskontorets besökstid. Områdeskontoret består av kanalen besökstiden. Appen delas av flera enheter och hör därför till den aktör som rymmer dem alla, bolaget.

En verksamhetstjänst ([[C-127 Verksamhetstjänst]]) nås genom ([[C-230 nås genom]]) kanalerna. Avhjälpa fel nås genom appen, telefonen och besökstiden. Vill bolaget stänga telefonen visar lagret vilka tjänster som bara nås den vägen.

En kanal som finns i ett system realiseras av ([[C-094 realiseras av]]) systemets applikationsgränssnitt ([[C-139 Applikationsgränssnitt]]) när det är namngivet, annars av applikationen ([[C-071 Applikation]]). Kanalen appen realiseras av fastighetssystemet. Stannar fastighetssystemet faller appen, men besökstiden finns kvar.

Kanalen är frivillig att rita.

## Motsvarigheter

Motsvarar ArchiMates Business Interface.

Touchpoint i Business Architecture Core Metamodel (BACM), interaktionen mellan verksamheten och kunden, är ett verksamhetsgränssnitt.
