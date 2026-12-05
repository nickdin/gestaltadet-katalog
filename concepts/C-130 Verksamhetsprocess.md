---
id: C-130
term: Verksamhetsprocess
terms:
  - term: Verksamhetsprocess
    language: sv
    source: catalogue
definition: "process som aktörer i verksamheten utför"
kind: element-type
generic: "[[C-070 Process]]"
---
# C-130 Verksamhetsprocess

**Definition:** process som aktörer i verksamheten utför

## Anmärkning

En verksamhetsprocess har en början och ett slut, och namnet säger vad processen åstadkommer. Den namnges med ett verb i infinitiv följt av objektet: Ta fram årsredovisningen, Producera statistik, Göra dataskyddsbedömning. Det som inte går att namnge så är ingen process. Arbete som pågår löpande, utan början och slut, är en verksamhetsfunktion ([[C-158 Verksamhetsfunktion]]), som namnges på samma sätt; typen bär skillnaden.

En process är ett verksamhetsbeteende ([[C-157 Verksamhetsbeteende]]): den har en egen start, en händelse som sätter igång den, och ett eget resultat som någon utanför kedjan tar emot. Det som saknar endera är en verksamhetsaktivitet ([[C-175 Verksamhetsaktivitet]]) i någon annan process.

Resultatet är det verksamhetsobjekt ([[C-159 Verksamhetsobjekt]]) processen lämnar ifrån sig. Den som tar emot det finns utanför processen själv. Resultat är inget eget begrepp och får ingen egen relation: det läses ur att processen skriver objektet ([[C-101 har åtkomst till]]). Ett resultat kan höra till en produkt ([[C-014 Produkt]]) eller sakna produkt.

En process kan realisera ([[C-094 realiseras av]]) ett steg i en värdeström ([[C-190 Värdeström]]), men den behöver inte göra det. Hos Myndigheten för föreningsstöd realiserar handläggningen Pröva ett återkrav inget steg, för ingen erbjuds ett återkrav.

Arkivredovisningens klassificeringsstruktur läses ur verksamhetsbeteendena, inte bara ur processerna. Det står i Verksamhetsbeteende ([[C-157 Verksamhetsbeteende]]).

## Motsvarigheter

Motsvarar ArchiMates Business Process. I BPMN motsvarar den Process; stegen i den är verksamhetsaktiviteter och ritas i BPMN, och en delprocess är en process som processen rymmer.

Motsvarar Activity i Unified Modeling Language (UML) när aktörer i verksamheten utför den, med stegen som Action; tabellen speglar BPMN-tabellen rad för rad.
