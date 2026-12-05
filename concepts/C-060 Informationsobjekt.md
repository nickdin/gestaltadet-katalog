---
id: C-060
term: Informationsobjekt
terms:
  - term: Informationsobjekt
    language: sv
    source: catalogue
  - term: entitetstyp
    language: sv
    source: concept change
    status: admitted
definition: "avgränsad mängd information som verksamheten hanterar som en enhet"
kind: element-type
nesting_relation_type: composed_of
generic: "[[C-122 Resurs]]"
---
# C-060 Informationsobjekt

**Definition:** avgränsad mängd information som verksamheten hanterar som en enhet

## Anmärkning

Ett informationsobjekt är informationssidan av det verksamheten hanterar: ett verksamhetsobjekt ([[C-159 Verksamhetsobjekt]]) realiseras av ett eller flera informationsobjekt. Det är en typ i informationsperspektivet. Begreppet som definierar objektet hör till katalogen, inte till arkitekturen: katalogen är organisationens ordlista, och begreppet ärende tas in där när arkitekturen namnger objektet Ärende ([[0023-regeln-anger-vad-som-ska-galla-kravet-ar-en-sorts-regel-katalogen-ar-organisationens-ordlista-och-sbvr-tas-in-med-faststalls-av-som-relationstyp|beslut 23]]). [[0016-verksamhetsobjekt-ar-en-elementtyp|Beslut 16]].

Ett informationsobjekt består av uppgifter ([[C-161 Uppgift]]), attributen. Uppgifterna ritas inuti rutan, inte som egna element, och varje uppgift som ritas har sitt begrepp i katalogen, som objektet självt ([[0024-tillstand-ar-en-elementtyp-uppgiften-ar-informationsmodellens-attribut-och-lagret-ar-den-delade-datamodell-sdmn-beskriver|beslut 24]]). Informationsobjektet har inget eget tillstånd: en uppgift, statusfältet, bär verksamhetsobjektets tillstånd ([[C-182 Tillstånd]]) ([[0024-tillstand-ar-en-elementtyp-uppgiften-ar-informationsmodellens-attribut-och-lagret-ar-den-delade-datamodell-sdmn-beskriver|beslut 24]]). Multipliciteten mellan två informationsobjekt, "ett ärende har exakt en sökande", står på relationen mellan dem, i dess beskrivning tills interlingua har fältet, och ritningarna visar den ([[0023-regeln-anger-vad-som-ska-galla-kravet-ar-en-sorts-regel-katalogen-ar-organisationens-ordlista-och-sbvr-tas-in-med-faststalls-av-som-relationstyp|beslut 23]]).

Nivån väljs efter vad verksamheten behöver hålla reda på och hur den hanterar informationen. Att något klassas eller regleras för sig är aldrig ensamt ett skäl att bryta ut det. Nivån får vara grov och förfinas över tid. Modellen får börja med ett informationsområde ([[C-198 Informationsområde]]) utan informationsobjekt, och informationsobjekten läggs in i området när de skiljs ut. Modellen får lika gärna börja med ett informationsobjekt. Personnumret hos Myndigheten för föreningsstöd regleras för sig och är ändå en uppgift i Företrädare. Informationsägaren sätter klassen på informationsobjektet, inte på uppgiften eller lagringsytan. Klassen sätts på informationsobjektet och gäller alla förekomster, var de än ligger. Klassen är konfidentialitet och riktighet. Den står i organisationens klassningsförteckning, som pekar på objektet, och lagret bär inga nivåer. Tillgänglighet och spårbarhet är inga klasser. De är krav som processägaren ställer på behandlingen; se [[C-166 Informationstillgång]]. [[0058-nulaget-bar-inga-beslut-ur-informationshanteringens-perspektiv-klassen-fasts-pa-objektet-kraven-pa-behandlingen-och-mangden-gor-aldrig-klassen-hogre|Beslut 58]].

Lagret ritar typer, och informationsägaren sätter klassen på typen. Nivån i varje klass måste hålla för varje förekomst, också den som ställer störst krav: det värsta fallet gäller. Beror nivån på värdet i en uppgift, är uppgiften ändå en vanlig uppgift med en värdemängd ([[C-197 Värdemängd]]). Bostadsbolagets Yrkesroll har uppgiften utsatt roll med värdena ja och nej. Informationsägaren sätter nivån så att den håller för de utsatta rollerna.

Blir nivån för hög för de övriga rollerna, kan verksamheten börja hantera de utsatta rollerna för sig. Utsatt roll är då ett eget informationsobjekt som specialiserar ([[C-063 specialiserar]]) Yrkesroll. Skälet är att bolaget hanterar de rollerna för sig, inte att de klassas för sig. Utsatt roll ärver Yrkesrolls uppgifter och lägger till sina egna; exemplet Brinkstadsbostäder visar vilka. Uppgiften utsatt roll står kvar i Yrkesroll, eftersom den skiljer de två objekten åt.

En uppgift blir aldrig ett eget element för att den ska kunna klassas ([[0040-nivan-i-en-klass-beror-pa-vardet-i-en-uppgift-varsta-fallet-galler-eller-delmangden-blir-ett-eget-informationsobjekt-och-en-forteckning-i-ett-exemplar-ar-anda-en-typ|beslut 40]]).

En representation ([[C-085 Representation]]) har klassen hos de informationsobjekt den visar, den högsta av dem. Den får en egen rad i klassningsförteckningen när den visar mindre eller mer än objekten gör. Mätvärde hos Brinkstadsbostäder är känslig, för värdena per lägenhet visar när någon är hemma. Rapporten Förbrukning per byggnad visar bara summor och får en egen rad, öppen. Linjechefen ([[C-207 Linjechef]]) för enheten som tar fram representationen beslutar raden. Mängden ensam höjer aldrig klassen. En lista får en högre rad bara när den visar något som ingen enskild förekomst visar och som inte är modellerat.

Sekretessparagrafen står i organisationens förteckning utanför lagret. Förteckningen pekar på informationsobjektet och namnger uppgiften, eller på representationen som innehåller uppgiften. Sekretessparagrafen står alltså inte i informationsobjektets beskrivning.

En sammanställning ([[C-162 Sammanställning]]), en lista, en rapport eller ett utdrag, är inget informationsobjekt. Den är en representation ([[C-085 Representation]]) som ger form åt de informationsobjekt den hämtar uppgifter ur. Informationsmodellen visar det verksamheten behöver hålla reda på, inte i vilken lista eller fil det står. Något framräknat är ett informationsobjekt bara när verksamheten hanterar det som en egen sak, som Riskindikator per förening, som tillsynen väljer sitt stickprov ur. Summor modelleras inte. Mellan två informationsobjekt används associeras med ([[C-099 associeras med]]), specialiserar ([[C-063 specialiserar]]), består av ([[C-062 består av]]) och aggregerar ([[C-100 aggregerar]]) som i en vanlig informationsmodell. Ingen av dem är ett tecken på en sammanställning.

Ett informationsområde ([[C-198 Informationsområde]]) är inget informationsobjekt. Det är en gruppering utan förekomster och en egen elementtyp, som består av ([[C-062 består av]]) sina informationsobjekt. Varje informationsobjekt ligger direkt i exakt ett område. Ett område får ligga i ett annat område, högst ett.

Ett informationsobjekt kan ha en datakategori ([[C-201 Datakategori]]): resursdata ([[C-202 Resursdata]]), referensdata ([[C-203 Referensdata]]), transaktionsdata ([[C-204 Transaktionsdata]]) eller händelsedata ([[C-205 Händelsedata]]). Kategorin är frivillig och högst en, så att en informationsmodell kan färgas efter den och informationsägaren lista sina resursdata. Kategorin sitter på informationsobjektet, inte på verksamhetsobjektet det realiserar; ett informationsområde har ingen. En sammanställning är en representation och har därför ingen. Tills interlingua bär kategorin som ett fält på elementet står den som en mening i beskrivningen. [[0032-datakategorin-ar-ett-begrepp-resursdata-referensdata-transaktionsdata-och-handelsedata-sitter-pa-informationsobjektet-hogst-en-och-frivillig-och-referensdata-ar-en-vardemangd-organisationen-sjalv-faststaller|Beslut 32]].

Entitetstyp är informationsmodelleringens ord för samma sak: mallen, inte förekomsten. Person är en entitetstyp och ett informationsobjekt; en enskild företrädare i föreningsregistret är en entitet, ingen av delarna. Termen är tillåten så att katalogen svarar rätt när ordet används.

## Motsvarigheter

Informationsobjektet är ArchiMates Data Object.

SDMN (Shared Data Model and Notation), den datamodell BPMN, CMMN och DMN delar, kallar samma sak DataItem och dess struktur ItemDefinition; båda är informationsobjektet, strukturen dess uppgifter. Lagret är den delade datamodellen: SDMN är ett utbytesformat mellan verktygen, inget verktyg för informationsmodellering, och ett sådant verktyg får sina dataelement från lagrets informationsobjekt. [[0024-tillstand-ar-en-elementtyp-uppgiften-ar-informationsmodellens-attribut-och-lagret-ar-den-delade-datamodell-sdmn-beskriver|Beslut 24]].

Motsvarar Class i Unified Modeling Language (UML): klassdiagrammet är informationsmodellen, attributen (Property) uppgifter och en Enumeration en värdemängd ([[C-197 Värdemängd]]). Klassen i klassdiagrammet är alltid informationsobjektet. Den klass vars tillståndsmaskin ritas är det verksamhetsobjekt informationsobjektet realiserar, och aktivitetsdiagrammets objekt är verksamhetsobjektet. [[0029-klassen-ar-informationsobjektet-tillstandsmaskinen-ar-tillstandsvyn-anvandningsfallet-ar-tjansten-vardemangd-ar-ett-begrepp-och-uml-tas-in-for-lasarnas-skull-utan-tveksamma-rader|Beslut 29]].

## Exempel

en ansökan, ett ärende, en person i ett register.
