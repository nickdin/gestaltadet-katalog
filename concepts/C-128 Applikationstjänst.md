---
id: C-128
term: Applikationstjänst
terms:
  - term: Applikationstjänst
    language: sv
    source: catalogue
definition: "tjänst som en applikation ger sin omgivning"
kind: element-type
generic: "[[C-075 Tjänst]]"
associative:
  - concept: '[[C-071 Applikation]]'
    label: realiseras av
  - concept: '[[C-139 Applikationsgränssnitt]]'
    label: nås genom
---
# C-128 Applikationstjänst

**Definition:** tjänst som en applikation ger sin omgivning

## Anmärkning

En applikationstjänst realiseras av ([[C-094 realiseras av]]) den applikation ([[C-071 Applikation]]) som ger den. Hos Myndigheten för föreningsstöd realiserar Föreningsregistret applikationstjänsten Slå upp förening. En tjänst har högst en applikation bakom sig. Anta att både Föreningsregistret och datalagret kan svara på om en förening finns. Det är två applikationstjänster, en per applikation, och då syns det att de överlappar. Applikationens insida, dess processer och funktioner, har ingen relation till tjänsten.

En applikationstjänst behöver ingen applikation i lagret. Föreningsregistret hämtar folkbokföringsuppgifter från Skatteverket. Myndigheten känner applikationstjänsten Hämta folkbokföringsuppgifter, inte systemet bakom den, och tjänsten står utan applikation.

Två slags element använder ([[C-095 använder]]) en applikationstjänst. Det ena är verksamhetens arbete: ett verksamhetsbeteende ([[C-157 Verksamhetsbeteende]]) eller ett steg i det, en verksamhetsaktivitet ([[C-175 Verksamhetsaktivitet]]). Handläggningen Pröva en ansökan använder Slå upp förening. Steget Räkna ut bidraget använder Beräkna verksamhetsbidrag, som applikationen Beräkningstjänsten ger. Det andra är en annan applikation. Ärendesystemet använder Beräkna verksamhetsbidrag.

Applikationstjänsten realiserar inte arbetet. Ingen handläggare gör något i steget Räkna ut bidraget, men steget är ändå verksamhetens. Av samma skäl har verksamhetstjänsten ([[C-127 Verksamhetstjänst]]) ingen relation till applikationstjänsten.

Tjänsten nås genom ([[C-230 nås genom]]) ett eller flera applikationsgränssnitt ([[C-139 Applikationsgränssnitt]]). Har den flera får den som använder tjänsten också använda ett av gränssnitten.

En applikationstjänst kan realisera en beslutslogik ([[C-178 Beslutslogik]]). Regeln för hur verksamhetsbidraget räknas ut är en beslutslogik, och Beräkna verksamhetsbidrag kör den.

## Motsvarigheter

Motsvarar ArchiMates Application Service.

Motsvarar UseCase i Unified Modeling Language (UML) när subjektet är en applikation. Användningsfallets namn är tjänsten, och subjektet är applikationen som realiserar den. Händelseflödet är applikationens insida och ritas inte.
