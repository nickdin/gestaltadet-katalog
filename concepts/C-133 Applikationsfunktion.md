---
id: C-133
term: Applikationsfunktion
terms:
  - term: Applikationsfunktion
    language: sv
    source: catalogue
definition: funktion som en applikation utför
kind: element-type
generic: "[[C-077 Funktion]]"
---
# C-133 Applikationsfunktion

**Definition:** funktion som en applikation utför

## Anmärkning

En applikationsfunktion är ett applikationsbeteende ([[C-179 Applikationsbeteende]]) som håller något i ett önskat skick. Hos Myndigheten för föreningsstöd håller Bevaka frister i Ärendesystemet fristen i varje öppet ärende bevakad, och funktionen blir aldrig färdig. Diarieföra en inkommen handling börjar när handlingen kommer in och slutar med en diariepost. Den är en applikationsprocess ([[C-131 Applikationsprocess]]). Hos Brinkstadsbostäder håller Bevaka förbrukningen i fastighetssystemet förbrukningen i varje byggnad under uppsikt och larmar när den avviker. Stegen är applikationsaktiviteter ([[C-176 Applikationsaktivitet]]).

Håller två applikationer samma sak i skick överlappar de. Föreningsregistret håller uppgifterna om föreningar aktuella. Anta att Ärendesystemet håller en egen kopia av Förening aktuell. Då överlappar de två applikationerna.

En modul är ingen applikationsfunktion. Fastighetssystemets moduler Hyra, Marknad och Teknisk förvaltning är delar av applikationen, sorterade efter ämne, och håller inget i skick. De är applikationens insida ([[C-071 Applikation]]) och står inte i lagret.

## Motsvarigheter

Motsvarar ArchiMates Application Function. ArchiMate säger bara att funktionen är något en applikation gör. Katalogen säger vad funktionen håller i skick.
