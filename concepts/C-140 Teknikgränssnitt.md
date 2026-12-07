---
id: C-140
term: Teknikgränssnitt
terms:
  - term: Teknikgränssnitt
    language: sv
    source: catalogue
definition: "gränssnitt där en teknisk resurs gör sina tjänster tillgängliga"
kind: element-type
generic: "[[C-076 Gränssnitt]]"
---
# C-140 Teknikgränssnitt

**Definition:** gränssnitt där en teknisk resurs gör sina tjänster tillgängliga

## Anmärkning

En plattform ([[C-072 Plattform]]) eller nod ([[C-079 Nod]]) består av ([[C-062 består av]]) sina gränssnitt, och en tekniktjänst ([[C-129 Tekniktjänst]]) nås genom ([[C-230 nås genom]]) dem. Anta att plattformen i datahallen hos Myndigheten för föreningsstöd har två anslutningspunkter för databaser. Plattformen består av de två, och tekniktjänsten Databaslagring nås genom båda.

Har tekniktjänsten flera gränssnitt får applikationen ([[C-071 Applikation]]) använda ([[C-095 använder]]) både tjänsten och sitt gränssnitt. Anta att Föreningsregistret använder den ena anslutningspunkten och Ärendesystemet den andra. Vill IT stänga den ena visar lagret vilket system som drabbas. Har tjänsten ett enda gränssnitt ritas bara tjänsten. Är ingen tekniktjänst namngiven ritas användningen mot plattformen eller noden, aldrig mot gränssnittet.

Gränssnittet är frivilligt att rita.

## Motsvarigheter

Motsvarar ArchiMates Technology Interface.

Motsvarar Interface och Port i Unified Modeling Language (UML) när en nod eller exekveringsmiljö ger dem.
