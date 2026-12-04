---
id: C-127
term: Verksamhetstjänst
terms:
  - term: Verksamhetstjänst
    language: sv
    source: catalogue
definition: "tjänst som verksamheten ger sin omgivning"
kind: element-type
generic: "[[C-075 Tjänst]]"
associative:
  - concept: '[[C-157 Verksamhetsbeteende]]'
    label: realiseras av
---
# C-127 Verksamhetstjänst

**Definition:** tjänst som verksamheten ger sin omgivning

## Anmärkning

En verksamhetstjänst kräver mer än applikationstjänster: också processer och kompetens. Den tjänst en lösning ([[C-055 Lösning]]) ger som helhet är därför en verksamhetstjänst, och en förmågeprodukt ([[C-014 Produkt]]) aggregerar ([[C-100 aggregerar]]) den. Den är inte en applikations- eller tekniktjänst: de står på komponentnivå. Leveransprodukten Registeruppgifter om föreningar aggregerar verksamhetstjänsten Tillhandahålla registeruppgifter. [[0021-formageprodukt-ar-produkten-sedd-fran-losningen-formagetjanst-ar-verksamhetstjansten-i-den-produkterna-skiljs-pa-vad-de-ar-for-mottagaren|Beslut 21]].

Tjänsten är ett eget element bredvid produkten. Produkten namnges med ett substantiv efter det mottagaren får. Tjänsten namnges med ett verb efter det verksamheten gör för mottagaren. Hos Brinkstadsbostäder aggregerar produkten Felavhjälpningen verksamhetstjänsten Avhjälpa fel. En produkt behöver ingen tjänst, och samma tjänst får ingå i flera produkter när samma lösning erbjuder dem.

Tjänsten realiseras av ([[C-094 realiseras av]]) verksamhetsbeteende ([[C-157 Verksamhetsbeteende]]): en process, en handläggning eller en funktion. Hos Myndigheten för föreningsstöd realiserar handläggningen Pröva en ansökan tjänsten Pröva ansökan. Registerenhetens arbete realiserar Tillhandahålla registeruppgifter och använder applikationstjänsten Slå upp förening. Tjänsten har ingen egen relation till applikationstjänsten ([[C-128 Applikationstjänst]]). Anta att en kommun slår upp en förening mitt i natten, utan att någon på registerenheten gör något. Registerenhetens arbete realiserar ändå tjänsten, för enheten håller registret riktigt och svarar för det. Applikationen ensam ger bara applikationstjänsten.

Flera beteenden får realisera samma tjänst, och ett beteende får realisera flera tjänster. Anta att Brinkstadsbostäder har en jour som egen process. Då realiserar både jouren och processen Åtgärda en felanmälan tjänsten Avhjälpa fel. Beteendet ligger i den lösning som erbjuder produkten. Processen Betala ut ett bidrag ligger i lösningen Betalningshanteringen och realiserar därför ingen tjänst i Verksamhetsbidraget. Det Betalningshanteringen bidrar med kommer som en leveransprodukt ([[C-174 Leveransprodukt]]).

En tjänst behöver inget beteende i lagret. Brinkstadsbostäder köper störningsjouren utifrån. Bolaget känner tjänsten, inte arbetet bakom den, och tjänsten står utan beteende.

Tjänsten och beteendet får heta lika. Beteendet namnges efter arbetet. Ofta blir namnen olika, som Avhjälpa fel och Åtgärda en felanmälan. Ser mottagaren hela arbetet blir namnen nästan lika, som Pröva ansökan och Pröva en ansökan. Elementtypen skiljer dem åt.

## Motsvarigheter

Motsvarar ArchiMates Business Service.

Motsvarar UseCase i Unified Modeling Language (UML) när subjektet är verksamheten eller en lösning. Användningsfallets namn är tjänsten, dess händelseflöde beteendet som realiserar den, och aktörens streck till det är använder ([[C-095 använder]]). [[0029-klassen-ar-informationsobjektet-tillstandsmaskinen-ar-tillstandsvyn-anvandningsfallet-ar-tjansten-vardemangd-ar-ett-begrepp-och-uml-tas-in-for-lasarnas-skull-utan-tveksamma-rader|Beslut 29]].
