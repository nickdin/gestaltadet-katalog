---
id: C-195
term: Värde
terms:
  - term: Värde
    language: sv
    status: preferred
    source: concept new
  - term: värdeobjekt
    language: sv
    source: concept change
    status: deprecated
definition: nytta som det en produkt levererar ger sin mottagare och som går att mäta
kind: element-type
partitive: '[[C-148 Värdeerbjudande]]'
associative:
  - concept: '[[C-190 Värdeström]]'
    label: realiseras av
---
# C-195 Värde

**Definition:** nytta som det en produkt levererar ger sin mottagare och som går att mäta

## Anmärkning

Värdet är den nytta mottagaren får; hjälpen ([[C-194 Hjälp]]) är det erbjudandet gör för ett behov. Värdeerbjudandet ([[C-148 Värdeerbjudande]]) består av ([[C-062 består av]]) sina värden, ett per nytta, som hjälpen står där en per behov. Värdet är en elementtyp i strategiperspektivet ([[C-108 Strategiperspektiv]]) och en del av värdeerbjudandet.

Värdet realiseras av ([[C-094 realiseras av]]) värdeströmmen ([[C-190 Värdeström]]) eller dess steg. Så visar värdeströmskartan vilket värde varje steg tillför, i samma riktning som värdeerbjudandet realiseras av värdeströmmen. Värdet går att mäta, men måttet är inget begrepp i katalogen förrän Structured Metrics Metamodel (SMM) prövats ([[0026-omgs-ovriga-specifikationer-sorteras-i-tre-fack-bacm-vdml-och-uml-tas-in-sysml-ar-utanfor-och-utbytesspecifikationerna-ar-programmets-sak|beslut 26]]).

Värdet är nyttan, inte mätetalet. En förening som söker stöd hos Myndigheten för föreningsstöd får besked om stödet, och det är värdet. Tiden från ansökan till besked och andelen föreningar som förstår skälen är två sätt att mäta det. Varje värde säger i sin text hur det mäts. Ett värde utan mätetal är inte färdigt, för då kan ingen säga om steget ger nytta. Anta att någon skriver in värdet Trygghet i ansökan utan att säga hur det mäts. Det värdet är inte färdigt.

Lagret får ett värde bara där det finns ett värdeerbjudande. Handläggarna hos Myndigheten för föreningsstöd har nytta av Drift och support av Ärendesystemet, men den produkten bär inget erbjudande, och lagret får inget värde för den. Anta att IT lovar svar inom en timme. Den nivån står i krav ([[C-021 Krav]]) och överenskommelse ([[C-084 Överenskommelse]]). [[0094-produkt-definieras-utan-ledet-om-att-utvecklas-vidmakthallas-och-avvecklas-produkten-bar-ingen-niva-och-overenskommelsen-har-namngivna-parter|Beslut 94]].

Ett värde står mellan två steg i värdeströmmen. Steget som tillför värdet realiserar det, och nästa steg använder ([[C-095 använder]]) det. Steget få beslut realiserar Besked om stödet, och steget få utbetalning använder det. [[0077-ordningen-mellan-stegen-i-en-vardestrom-sager-att-ett-steg-forutsatter-ett-varde-vardet-star-mellan-stegen-och-tillstandet-ar-tecknet-pa-att-det-ar-levererat|Beslut 77]].

Värdeobjekt är ett avrått ord för värdet. Ordet används ibland för det ett steg levererar. Katalogen säger värde, för ett objekt är i katalogen något som har tillstånd, som verksamhetsobjektet ([[C-159 Verksamhetsobjekt]]). Besked om stödet är värdet. Ärendebeslutet är verksamhetsobjektet, och att det är meddelat är tecknet på att värdet är levererat. [[0077-ordningen-mellan-stegen-i-en-vardestrom-sager-att-ett-steg-forutsatter-ett-varde-vardet-star-mellan-stegen-och-tillstandet-ar-tecknet-pa-att-det-ar-levererat|Beslut 77]].

## Motsvarigheter

Motsvarar ArchiMates Value, som får sin rad när ArchiMate-tabellen ses över. [[0028-varde-ar-en-elementtyp-i-strategiperspektivet-dit-vardeerbjudandet-flyttar-arbetssatt-ar-ett-begrepp-svaret-heter-hjalp-och-vdml-tas-in-med-rakneverket-omappat|Beslut 28]].

Motsvarar ValueDefinition, ValuePropositionComponent och ValueAdd i Value Delivery Modeling Language (VDML): värdet som sort, sett från mottagaren och som en aktivitets bidrag. [[0028-varde-ar-en-elementtyp-i-strategiperspektivet-dit-vardeerbjudandet-flyttar-arbetssatt-ar-ett-begrepp-svaret-heter-hjalp-och-vdml-tas-in-med-rakneverket-omappat|Beslut 28]].

## Exempel

för myndighetens Att få stöd: besked om stödet, mätt med tiden från ansökan till besked och med andelen föreningar som förstår skälen; för bostadsbolagets felanmälan: ett lagat fel, mätt med tiden från anmälan tills felet är lagat.
