---
id: D-0002
object: '[[E-0177 Statistikframställningen]]'
kind: current-state
status: proposal
level: physical
as_of: 2026-12
owner: Chefen för Analysenheten
views:
  - '[[V-0009 Lösningen och funktionen]]'
  - '[[V-0010 Informationen och dess form]]'
  - '[[V-0011 Lagringsytorna och applikationerna]]'
elements:
  - '[[E-0178 Ta fram statistik]]'
  - '[[E-0179 Ansökan]]'
  - '[[E-0180 Beslut]]'
  - '[[E-0181 Företrädare]]'
  - '[[E-0182 Förening]]'
  - '[[E-0183 Utbetalning]]'
  - '[[E-0184 Utbetalningar per kommun]]'
  - '[[E-0185 Riskindikator per förening]]'
  - '[[E-0186 Tabellerna i datalagret]]'
  - '[[E-0187 Excelfil]]'
  - '[[E-0188 Datalagret]]'
  - '[[E-0189 Grupprummet]]'
  - '[[E-0190 Myndighetens analysplattform]]'
  - '[[E-0191 Ärendesystemet]]'
  - '[[E-0192 Föreningsregistret]]'
  - '[[E-0177 Statistikframställningen]]'
relations:
  - '[[R-0044 Ta fram statistik har åtkomst till Ansökan]]'
  - '[[R-0045 Ta fram statistik har åtkomst till Beslut]]'
  - '[[R-0046 Ta fram statistik har åtkomst till Företrädare]]'
  - '[[R-0047 Ta fram statistik har åtkomst till Förening]]'
  - '[[R-0048 Ta fram statistik har åtkomst till Utbetalning]]'
  - '[[R-0049 Ta fram statistik har åtkomst till Utbetalningar per kommun]]'
  - '[[R-0050 Ta fram statistik skapar Riskindikator per förening]]'
  - '[[R-0051 Tabellerna i datalagret ger form åt Ansökan]]'
  - '[[R-0052 Tabellerna i datalagret ger form åt Beslut]]'
  - '[[R-0053 Tabellerna i datalagret ger form åt Företrädare]]'
  - '[[R-0054 Tabellerna i datalagret ger form åt Förening]]'
  - '[[R-0055 Tabellerna i datalagret ger form åt Utbetalning]]'
  - '[[R-0056 Excelfil ger form åt Riskindikator per förening]]'
  - '[[R-0057 Utbetalningar per kommun ger form åt Utbetalning]]'
  - '[[R-0058 Utbetalningar per kommun ger form åt Förening]]'
  - '[[R-0059 Datalagret aggregerar Tabellerna i datalagret]]'
  - '[[R-0060 Grupprummet aggregerar Excelfil]]'
  - '[[R-0061 Myndighetens analysplattform associeras med Datalagret]]'
  - '[[R-0062 Myndighetens analysplattform använder Ärendesystemet]]'
  - '[[R-0063 Ta fram statistik har åtkomst till Datalagret]]'
  - '[[R-0064 Ta fram statistik har åtkomst till Grupprummet]]'
  - '[[R-0065 Statistikframställningen aggregerar Ta fram statistik]]'
  - '[[R-0066 Statistikframställningen aggregerar Datalagret]]'
  - '[[R-0067 Statistikframställningen aggregerar Riskindikator per förening]]'
---
# D-0002 Statistikframställningen, nuläge

Beskrivningen visar hur lösningen Statistikframställningen hos Myndigheten för föreningsstöd ser ut i dag. Funktionen Ta fram statistik läser fem informationsobjekt i Datalagret, skriver rapporten Utbetalningar per kommun och skapar Riskindikator per förening. Ritningen Informationen i Ta fram statistik visar också vilken form varje informationsobjekt har, på vilken lagringsyta formen ligger och vilken applikation som tillhandahåller Datalagret.

## Konsekvenser

## Åtgärder
