---
id: C-014
term: Produkt
terms:
  - term: Produkt
    language: sv
    source: catalogue
  - term: Förmågeprodukt
    language: sv
    source: concept change
definition: varaktigt erbjudande av tjänster och/eller varor som levereras som en helhet till en mottagare
kind: element-type
associative:
  - concept: "[[C-084 Överenskommelse]]"
    label: regleras av
  - concept: "[[C-073 Aktör]]"
    label: levereras till
  - concept: '[[C-159 Verksamhetsobjekt]]'
    label: aggregerar
  - concept: '[[C-014 Produkt]]'
    label: kan bestå av
  - concept: '[[C-055 Lösning]]'
    label: erbjuds av
  - concept: '[[C-127 Verksamhetstjänst]]'
    label: aggregerar
---
# C-014 Produkt

**Definition:** varaktigt erbjudande av tjänster och/eller varor som levereras som en helhet till en mottagare

## Anmärkning

Produkten är erbjudandet, det mottagaren får. Den aggregerar de verksamhetsobjekt ([[C-159 Verksamhetsobjekt]]) som lämnas över. En produkt kan regleras av en överenskommelse ([[C-084 Överenskommelse]]) mellan den som tillhandahåller produkten och en namngiven mottagare. En hyresgäst i Åbrinken har ett hyresavtal i sitt namn. En produkt till en målgrupp ([[C-145 Målgrupp]]) behöver ingen överenskommelse. Föreningen Ekbacken ansöker om Verksamhetsbidrag utan att något är avtalat med just den, och löftet till föreningarna bärs av värdeerbjudandet ([[C-148 Värdeerbjudande]]). Produkten är inget styrobjekt ([[C-003 Styrobjekt]]) och har ingen egen ägare. Ägaren till lösningen som erbjuder produkten beslutar om den och svarar för den, se Lösningsstyrning ([[C-047 Lösningsstyrning]]).

Produkten specialiseras på två sätt som korsar varandra. Efter var mottagaren finns är den intern ([[C-118 Intern produkt]]) eller extern ([[C-119 Extern produkt]]). Efter vad produkten är för mottagaren finns tre slag. Verksamhetsprodukten ([[C-173 Verksamhetsprodukt]]) går till dem organisationen finns till för och fullgör dess uppdrag mot dem. Mottagaren använder leveransprodukten ([[C-174 Leveransprodukt]]) för att själv kunna producera. Mottagaren använder bedömningsunderlaget ([[C-221 Bedömningsunderlag]]) för att göra en bedömning. Alla tre erbjuds av en lösning ([[C-055 Lösning]]), verksamhetsprodukten av den lösning verksamheten fullgör sitt uppdrag genom. Verksamhetsprodukten är alltid extern. Leveransprodukten och bedömningsunderlaget kan vara interna eller externa. Ingen av de fem är en egen elementtyp; alla registreras som produkt. Förmågeprodukt är ordet när lösningen kallas förmågekonfiguration: det en förmågas lösning lämnar ut genom luckan i rummets vägg, vilket av de tre slagen det än blir.

Slaget säger vad produkten är för en viss mottagare, och en produkt kan ha olika slag mot olika mottagare. Hos Myndigheten för föreningsstöd väljer tillsynen stickprov med Riskindikator per förening, och mot tillsynen är den en leveransprodukt. Läser generaldirektören den för att bedöma om tillsynen når de föreningar där risken är störst, är den ett bedömningsunderlag mot generaldirektören. Lagret har en enda produkt.

En intern produkt är en leveransprodukt eller ett bedömningsunderlag. Allt som lämnas inom myndigheten är något mottagaren producerar med, som Drift och support av Ärendesystemet och arbetsplatser med lokalvård, eller något mottagaren bedömer med, som månadsrapporten till generaldirektören. Den som kartlägger frågar därför om varje intern produkt vad mottagaren producerar eller bedömer med den. Finns inget svar är det troligen ingen produkt.

Produkten aggregerar ([[C-100 aggregerar]]) sitt innehåll: verksamhetsobjekt ([[C-159 Verksamhetsobjekt]]) och verksamhetstjänster ([[C-127 Verksamhetstjänst]]). Varorna i erbjudandet är varor ([[C-191 Vara]]), de verksamhetsobjekt som blir mottagarens. Tjänsterna är verksamhetstjänster. Applikationstjänster och tekniktjänster aggregerar produkten inte, för de står på komponentnivå. Ingen sort säger vara eller tjänst, för en produkt blandar ofta. Verksamhetsbidrag aggregerar verksamhetstjänsten Pröva ansökan, verksamhetsobjektet Ärendebeslut och varan Det utbetalda bidraget.

En produkt behöver inte ha både objekt och tjänster. Riskindikator per förening aggregerar ett verksamhetsobjekt och ingen tjänst. Hyresförhållande hos Brinkstadsbostäder aggregerar verksamhetstjänsten Upplåta lägenhet och ingen vara, för lägenheten förblir bolagets. Samma tjänst får ingå i flera produkter när samma lösning erbjuder dem. Anta att Ansökningshandläggningen också erbjuder ett projektbidrag. Båda bidragen aggregerar då Pröva ansökan. Det en annan lösning bidrar med kommer som en leveransprodukt, aldrig som en tjänst i produkten.

Produkten realiseras inte av något själv. Vägen från produkten till arbetet bakom går genom innehållet. Verksamhetsbidrag aggregerar verksamhetstjänsten Pröva ansökan, som realiseras av ([[C-094 realiseras av]]) handläggningen Pröva en ansökan. Det aggregerar också verksamhetsobjektet Ärendebeslut, som samma handläggning skapar ([[C-223 skapar]]). Riskindikator per förening har ingen tjänst. Där går vägen bara genom objektet, till funktionen Ta fram statistik, som skapar det.

Produkten är varaktig, resultatet finns per körning. Produkten Verksamhetsbidrag aggregerar verksamhetsobjektet Ärendebeslut. Bifallet till en viss förening är en leverans av produkten, inte en del av den. Ett avslag är också en leverans: föreningen har fått prövningen och beslutet, men inga pengar. Varaktig betyder att erbjudandet finns kvar mellan leveranserna, inte att det består i många år. Anta att myndigheten efter en översvämning erbjuder ett återställningsstöd som går att söka under ett enda år. Fyrtio föreningar får det, och stödet är en produkt.

En produkt utvecklas när mottagaren får något den inte fick förut. Anta att föreningarna utöver prövning, beslut och utbetalning får en förhandsutbetalning i januari. Då har Verksamhetsbidrag utvecklats. Kortar myndigheten löftet om besked från fyra månader till två är produkten densamma. Det som ändras är nivån på ett värde ([[C-195 Värde]]) i värdeerbjudandet. En produkt kan avvecklas utan att lösningen avvecklas. Anta att Ansökningshandläggningen också erbjuder ett projektbidrag och att regeringen tar bort det. Lösningen finns kvar med samma handläggare och samma system. Ingen vidmakthåller produkten. Det som vidmakthålls är lösningen, och produkten består så länge den erbjuds.

Produkten säger vad mottagaren får. Värdeerbjudandet säger vilken nytta det ger och på vilken nivå. Produkten bär därför ingen nivå och har inga egna egenskaper. Anta att Felavhjälpning hos Brinkstadsbostäder har jour på helger, anmälan i appen och ett fel avhjälpt inom fem arbetsdagar. Jouren och de fem arbetsdagarna är nivåer på värden i erbjudandet till hyresgästerna. Anmälan i appen är hur lösningen Felhanteringen är utformad. Mot en mottagare inom organisationen står nivån i krav ([[C-021 Krav]]) och överenskommelse.

Produkten hör till lösningens gräns. Inte varje resultat som lämnar en lösning hör till en produkt. Provet har två led. Vem tar emot objektet över lösningens gräns? Är det till för just den mottagaren? Ett beslut om återkrav tas emot av föreningen men är inte till för den, och hör därför inte till någon produkt. Riktningen avgör aldrig: en produkt kan gå ut till en kund, in till en annan lösning eller upp till den som styr, som vd:s kvartalsrapport till styrelsen hos Brinkstadsbostäder. Riktningen avgör inte heller slaget. Det gör det mottagaren använder produkten till. En produkt kan inte gå till den egna lösningen.

En produkt bär ett värdeerbjudande ([[C-148 Värdeerbjudande]]) bara mot dem organisationen finns till för. Det är alltså bara verksamhetsprodukten som bär ett. Verksamhetsbidrag bär ett erbjudande till föreningarna. Bedömningsunderlaget rapporten till regeringen och leveransprodukten Drift och support av Ärendesystemet bär inget. Produkten har ingen egen relation till värdeströmmen ([[C-190 Värdeström]]). Varje erbjudande har en värdeström, och en produkt med två erbjudanden har därför två.

En produkt erbjuds av exakt en lösning. Det andra lösningar bidrar med kommer till den lösningen som leveransprodukter ([[C-174 Leveransprodukt]]). Verksamhetsbidrag lovar en prövning, ett beslut och en utbetalning. Lösningen Ansökningshandläggningen erbjuder bidraget, och dess ägare svarar för vad bidraget lovar och för att utformningen kan hålla det, även om en annan lösning betalar ut. Den lösningens ägare svarar i sin tur inför Ansökningshandläggningens ägare, mot krav och överenskommelse. Så finns det en som svarar på var sida om varje gräns. Två lösningar med var sin produkt kan använda samma utbetalning.

En produkt kan bestå av ([[C-062 består av]]) produkter. Regeln om exakt en lösning gäller då varje del, inte helheten. Boende i en hyrd lägenhet hos Brinkstadsbostäder består av Hyresförhållande, som lösningen Hyresadministrationen erbjuder, och Felavhjälpning, som lösningen Felhanteringen erbjuder. Uthyrningschefen svarar för den ena delen och teknisk chef för den andra, var och en direkt mot hyresgästen. Ingen av dem svarar inför den andra. För helheten ansvarar den närmaste som håller alla delarnas lösningar, här vd. Delen är en produkt som alla andra, och katalogen har inget eget begrepp för den. Helheten ses från mottagaren. Felhanteringen lagar en droppande kran utan att Hyresadministrationen gör något den dagen, men hyresgästen har ett boende, inte ett hyresförhållande och en felavhjälpning. Hos den som tillhandahåller finns två delar, och var och en utvecklas för sig.

Ett prov med två led skiljer delen från leveransprodukten ([[C-174 Leveransprodukt]]). Vänder sig mottagaren direkt till lösningen? Har lösningen ett eget löfte till mottagaren? En hyresgäst i Åbrinken anmäler själv den droppande kranen i appen, och fem arbetsdagar är Felhanteringens eget löfte. Felavhjälpning är en del av Boende i en hyrd lägenhet. Anta att utbetalningen hos Myndigheten för föreningsstöd ligger i en egen lösning hos ekonomichefen. Föreningen Ekbacken ber aldrig ekonomichefen om något. Pengarna följer av beslutet, och löftet om fyra månader är Bidragsenhetens. Utbetalningen är en leveransprodukt, och ekonomichefen svarar inför chefen för Bidragsenheten. Att en produkt blandar varor och tjänster ger inga delar: Verksamhetsbidrag blandar en prövning och en utbetalning och är en produkt ur en lösning.

En förmågekarta får rita produkten från den förmåga ([[C-069 Verksamhetsförmåga]]) som lämnar den, innan lösningen är känd. Pilen är en genväg genom beteendet. Funktionen Ta fram statistik realiserar Analys och tar fram Riskindikator per förening. Kartan visar då att Analys lämnar Riskindikator per förening och att Tillsyn använder den. Lagret får ingen relation mellan förmågan och produkten, och produkten erbjuds fortfarande av exakt en lösning.

Löftet har två sidor. Lösningsägaren svarar för vad som utlovas och för att utformningen kan hålla det. Linjechefen ([[C-207 Linjechef]]) svarar för varje enskild leverans och för det enskilda resultatet. Har en förening fått bifall men inga pengar avgör orsaken vem som svarar: handläggaren som glömde att skicka utbetalningen, eller handläggningen som saknar ett steg som fångar felet.

En produkt namnges med ett substantiv i obestämd form: Rekrytering, Riskindikator per förening. Produkten är ett erbjudande till många mottagare, och den obestämda formen säger det. Produkten namnges efter det mottagaren får. Förmågan ([[C-069 Verksamhetsförmåga]]) namnges efter det verksamheten kan. Lösningen ([[C-055 Lösning]]) namnges i bestämd form och heter aldrig som en produkt den erbjuder.

## Motsvarigheter

Motsvarar ArchiMates Product.

ProductOffering i Business Architecture Core Metamodel (BACM), med MerchandiseOffering och ServiceOffering, mappas hit. Villkoren BACM lägger i erbjudandet står i överenskommelsen. Det verksamheten själv köper in, BACM:s OutsourcedServiceOffering och ProcurementOffering, är en överenskommelse ([[C-084 Överenskommelse]]) med en aktör som är leverantör till ([[C-155 är leverantör till]]).
