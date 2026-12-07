---
id: C-175
term: Verksamhetsaktivitet
terms:
  - term: Verksamhetsaktivitet
    language: sv
    status: preferred
    source: concept new
definition: odelat stycke arbete som en aktör i verksamheten utför som ett steg i ett verksamhetsbeteende
kind: element-type
generic: '[[C-126 Aktivitet]]'
partitive: '[[C-157 Verksamhetsbeteende]]'
associative:
  - concept: '[[C-128 Applikationstjänst]]'
    label: använder
  - concept: '[[C-071 Applikation]]'
    label: använder
  - concept: '[[C-139 Applikationsgränssnitt]]'
    label: använder
---
# C-175 Verksamhetsaktivitet

**Definition:** odelat stycke arbete som en aktör i verksamheten utför som ett steg i ett verksamhetsbeteende

## Anmärkning

Verksamhetsaktiviteten är ett steg i ett verksamhetsbeteende ([[C-157 Verksamhetsbeteende]]): i en verksamhetsprocess ([[C-130 Verksamhetsprocess]]), en handläggning ([[C-160 Handläggning]]) eller en verksamhetsfunktion ([[C-158 Verksamhetsfunktion]]), som rymmer den ([[C-100 aggregerar]]). Samma steg kan ingå i flera beteenden. Det är då ett och samma steg, och vart och ett av beteendena rymmer det. Ett steg utlöser ([[C-098 utlöser]]) nästa. Aktiviteten namnges som beteendena, med ett verb i infinitiv följt av objektet. Insidan av en process ritas i BPMN och insidan av en handläggning i CMMN; en arkitekturbeskrivning visar aktiviteterna när flödet är det den ska visa, inte annars.

Ett steg använder ([[C-095 använder]]) de applikationstjänster ([[C-128 Applikationstjänst]]) och applikationer ([[C-071 Applikation]]) det behöver. I handläggningen Pröva en ansökan hos Myndigheten för föreningsstöd använder steget Räkna ut bidraget applikationstjänsten Beräkna verksamhetsbidrag. Ingen handläggare gör något i steget, och det syns på att ingen roll ([[C-074 Roll]]) tilldelas ([[C-096 tilldelas]]) det. Steget är ändå verksamhetens arbete, och applikationstjänsten realiserar det inte. Har en applikationstjänst flera applikationsgränssnitt ([[C-139 Applikationsgränssnitt]]) får steget också använda ett av dem.

## Motsvarigheter

ArchiMate har ingen aktivitetstyp: en export skriver en verksamhetsaktivitet som Business Process, med skillnaden förlorad på vägen ut, och en import läser varje Business Process som verksamhetsprocess.

I ARIS är verksamhetsaktiviteten EPC:ns funktion (OT_FUNC).

Verksamhetsaktiviteten är det BPMN kallar Task i en process och CMMN kallar Task i ett case. En aktivitet som en roll ([[C-074 Roll]]) tilldelas är BPMN:s User Task och CMMN:s HumanTask; en som använder ([[C-095 använder]]) en applikationstjänst ([[C-128 Applikationstjänst]]) utan att någon roll tilldelas är BPMN:s Service Task.

Motsvarar Action i Unified Modeling Language (UML) när en aktör i verksamheten utför den. Slaget av handling är text i aktiviteten, som BPMN:s uppgiftstyper.

Motsvarar Activity i Value Delivery Modeling Language (VDML), arbete som en deltagare i en roll bidrar med. En aktivitet vars arbete görs av en hel CapabilityMethod ritas som det beteendet, som det yttre beteendet rymmer, så som BPMN-tabellen gör med Sub-Process.
