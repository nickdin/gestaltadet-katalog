---
id: C-129
term: Tekniktjänst
terms:
  - term: Tekniktjänst
    language: sv
    source: catalogue
definition: "tjänst som en teknisk resurs ger sin omgivning"
kind: element-type
generic: "[[C-075 Tjänst]]"
associative:
  - concept: '[[C-072 Plattform]]'
    label: realiseras av
  - concept: '[[C-079 Nod]]'
    label: realiseras av
  - concept: '[[C-140 Teknikgränssnitt]]'
    label: nås genom
---
# C-129 Tekniktjänst

**Definition:** tjänst som en teknisk resurs ger sin omgivning

## Anmärkning

En tekniktjänst realiseras av ([[C-094 realiseras av]]) den plattform ([[C-072 Plattform]]) eller nod ([[C-079 Nod]]) som ger den. Den gemensamma plattformen i datahallen hos Myndigheten för föreningsstöd realiserar tekniktjänsten Databaslagring. Leverantörens driftmiljö är en nod och realiserar Webbhotell. En tjänst har högst en plattform eller nod bakom sig.

En tekniktjänst behöver ingen plattform eller nod i lagret. Anta att myndigheten känner Webbhotell ur avtalet och inte ritar leverantörens nod. Tjänsten står då utan nod.

En applikation ([[C-071 Applikation]]) använder ([[C-095 använder]]) tekniktjänsten. Föreningsregistret använder Databaslagring, och Föreningsportalen använder Webbhotell. Anta att IT byter databasprodukt. Lagret visar då vilka applikationer som berörs. Är ingen tekniktjänst namngiven använder applikationen plattformen eller noden direkt, som Ekonomisystemet använder plattformen i datahallen. Ett verksamhetsbeteende ([[C-157 Verksamhetsbeteende]]) använder ingen tekniktjänst: en handläggare möter tekniken genom en applikation.

Tjänsten nås genom ([[C-230 nås genom]]) ett eller flera teknikgränssnitt ([[C-140 Teknikgränssnitt]]). Har den flera får applikationen också använda ett av gränssnitten.

## Motsvarigheter

Motsvarar ArchiMates Technology Service.
