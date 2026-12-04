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

En verksamhetstjänst kräver mer än applikationstjänster: också processer och kompetens. Den tjänst en lösning ([[C-055 Lösning]]) ger som helhet är därför en verksamhetstjänst, och en förmågeprodukt ([[C-014 Produkt]]) aggregerar ([[C-100 aggregerar]]) den. Den är inte en applikations- eller tekniktjänst: de står på komponentnivå. Leveransprodukten Registeruppgifter om föreningar aggregerar verksamhetstjänsten Tillhandahålla registeruppgifter, som realiseras av applikationstjänsten Slå upp förening och registerenhetens arbete. [[0021-formageprodukt-ar-produkten-sedd-fran-losningen-formagetjanst-ar-verksamhetstjansten-i-den-produkterna-skiljs-pa-vad-de-ar-for-mottagaren|Beslut 21]].

Tjänsten är ett eget element bredvid produkten. Produkten namnges med ett substantiv efter det mottagaren får. Tjänsten namnges med ett verb efter det verksamheten gör för mottagaren. Hos Brinkstadsbostäder aggregerar produkten Felavhjälpningen verksamhetstjänsten Avhjälpa fel. En produkt behöver ingen tjänst, och samma tjänst får ingå i flera produkter när samma lösning erbjuder dem.

## Motsvarigheter

Motsvarar ArchiMates Business Service.

Motsvarar UseCase i Unified Modeling Language (UML) när subjektet är verksamheten eller en lösning. Användningsfallets namn är tjänsten, dess händelseflöde beteendet som realiserar den, och aktörens streck till det är använder ([[C-095 använder]]). [[0029-klassen-ar-informationsobjektet-tillstandsmaskinen-ar-tillstandsvyn-anvandningsfallet-ar-tjansten-vardemangd-ar-ett-begrepp-och-uml-tas-in-for-lasarnas-skull-utan-tveksamma-rader|Beslut 29]].
