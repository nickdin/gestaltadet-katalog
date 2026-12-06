# Sammanställningen är en representation, inget informationsobjekt, strukturen är informationsägarens och listan linjechefens

*Den sista punkten under Konsekvenser gäller inte längre. Mappningen i `mapping/sdmn.yaml` och meningen under Motsvarigheter i Sammanställning (`C-162`) är ändrade: SDMN:s isCollection motsvarar en Representation (`C-085`). Fältet säger att uppgifterna visas som en samling, till exempel förteckningen över alla föreningars företrädare.*

Beslutat av Nicklas 5 december 2026, i grillningen av #67, när två fynd visade att texterna om Sammanställning (`C-162`) sa emot varandra: registerutdraget kallades sammanställning i ett begrepp och representation i ett annat, och relationen aggregerar (`C-100`) användes både för ett vanligt informationsobjekt och som tecknet på en sammanställning.

## Sammanhang

[[0018-uppgift-sammanstallning-och-behandling-ar-begrepp-inte-elementtyper|Beslut 18]] gjorde Sammanställning (`C-162`) till ett begrepp utan elementtyp. En sammanställning registrerades som ett Informationsobjekt (`C-060`) som aggregerar (`C-100`) de informationsobjekt den är gjord av, och relationen visade att den var en sammanställning. [[0031-handlingen-ar-representationen-allman-handling-och-gallring-ar-begrepp-forteckningarna-bor-utanfor-lagret-och-lagringsytan-far-vara-fysisk|Beslut 31]] sa att registerutdraget och filen för dataportabilitet är sammanställningar upprättade på begäran. [[0035-processagaren-ar-en-roll-linjechefen-ett-begrepp-agandet-skrivs-med-ansvarar-for-typerna-ags-och-forekomsterna-svarar-linjen-for-och-styrobjekten-ags-genom-mandat|Beslut 35]] sa att den som upprättar en sammanställning blir dess informationsägare.

Två fynd i #67 gällde de texterna. Representation (`C-085`) sa att registerutdraget är en representation av en sammanställning, medan Sammanställning (`C-162`) och beslut 31 sa att det är en sammanställning. Beslut 18 använde aggregerar (`C-100`) för ett vanligt informationsobjekt som rymmer ett utbrutet fält, och i nästa punkt som tecknet på en sammanställning.

Underlaget inför grillningen är `docs/research/sammanstallning-eget-objekt-eller-form.md`. Det läste modellspråken, rätten om handlingar, informationssäkerheten, dataskyddet och praxis, och det ställde nuläget mot tre alternativ, A, B och C.

## Beslut

- **En lista, en rapport eller ett utdrag är alltid en Representation (`C-085`), aldrig ett Informationsobjekt (`C-060`).** Informationsmodellen visar det verksamheten behöver hålla reda på, inte i vilken lista eller fil det står.
- **Sammanställning (`C-162`) får definitionen "representation som satts samman av uppgifter ur ett eller flera informationsobjekt för ett bestämt ändamål".** Begreppet blir ett slag av Representation (`C-085`), som är dess överordnade begrepp. I lagret står en sammanställning som en representation som ger form åt de informationsobjekt den hämtar uppgifter ur.
- **Förteckningen över alla föreningars företrädare är en representation.** Hos Myndigheten för föreningsstöd är den en Excelfil med uppgifter ur Företrädare och Förening. Före beslutet var den ett eget informationsobjekt som aggregerade de två. Nu ger filen form åt dem.
- **Något framräknat är ett informationsobjekt bara när verksamheten hanterar det som en egen sak.** Riskindikator per förening är ett sådant, eftersom tillsynen väljer sitt stickprov ur den. Det är då ett vanligt informationsobjekt, utan särskilt begrepp och utan särskild relation. Summor modelleras inte: stödet räknar fram dem.
- **Registerutdraget är en representation.** En sammanställning är ett slag av representation, så Sammanställning (`C-162`) och Representation (`C-085`) säger nu samma sak om utdraget.
- **Fallen i övrigt.** Förteckningen över utsatta roller hos bostadsbolaget är en fil som visar Utsatt roll. Hyresfordringar per område och förbrukning per byggnad är rapporter. Utbetalningar per kommun hos myndigheten är en rapport.
- **Informationsägaren (`C-167`) har strukturansvaret.** Det gäller vad informationsobjektet innehåller, dess klass och vilka beteenden som får använda det.
- **Linjechefen (`C-207`) för den enhet som tar fram en lista eller rapport svarar för den.** Linjechefen svarar för att den är rätt, skyddas och sprids rätt. Chefen för Analysenheten svarar så för rapporten Utbetalningar per kommun, och chefen för Bidragsenheten är fortfarande informationsägare för Utbetalning.
- **Regeln i beslut 35 om sammanställningens ägare gäller inte längre.** Den som upprättar en sammanställning blir inte dess informationsägare. Chefen för Analysenheten är informationsägare för Riskindikator per förening, eftersom den är ett informationsobjekt.
- **Ingen relation är ett tecken på en sammanställning.** Mellan två informationsobjekt används associeras med (`C-099`), specialiserar (`C-063`), består av (`C-062`) och aggregerar (`C-100`) som i en vanlig informationsmodell. Sammanställningen känns igen på att den är en representation.
- **En sammanställning har ingen datakategori, eftersom den är en representation.** Datakategori (`C-201`) sitter på informationsobjektet.
- **Representation (`C-085`) står kvar som katalogens begrepp**, fast ArchiMate 4 har strukit sin Representation. Hur begreppet skrivs ut till ArchiMate 4 har ett eget ärende.

## Övervägda alternativ

De tre alternativen står i underlaget, prövade på fyra fall ur exempelorganisationerna.

- **Alternativ A: urval är form, härledning är ett objekt.** Det som bara väljer, sorterar eller kopierar befintliga uppgifter är en representation. Det som räknar fram något nytt, en summa eller en indikator, är ett informationsobjekt som relateras till sina källor med en härledningsrelation. Hyresfordringar per område och förbrukning per byggnad hade då blivit egna informationsobjekt. Underlaget säger att katalogen saknar en relation för härledning. Beslutet går en annan väg: summor modelleras inte, och det framräknade är ett informationsobjekt bara när verksamheten hanterar det som en egen sak, utan särskild relation. Avvisat.
- **Alternativ B: allt sammansatt är form.** En sammanställning är aldrig ett informationsobjekt, och det som räknas fram står som härledda uppgifter i den representation som bär dem. Underlaget säger att begreppen för det verksamheten räknar fram och följer upp då hamnar utanför informationsmodellen. Beslutet behåller Riskindikator per förening som informationsobjekt. Avvisat.
- **Alternativ C: bara det fixerade är något.** Den möjliga sammanställningen är en del av källan. Först den som tagits fram och används är något eget, en representation med ett eget syfte och en egen rad i informationshanteringsplanen. Härledda uppgifter räknas till källobjekten. Underlaget säger att alternativet har samma lucka som alternativ B för det som räknas fram. Avvisat.

## Konsekvenser

- Sammanställning (`C-162`) har ny definition och Representation (`C-085`) som överordnat begrepp. Informationsobjekt (`C-060`) är inte längre överordnat begrepp.
- Anmärkningarna är ändrade i Sammanställning (`C-162`), Representation (`C-085`), Informationsobjekt (`C-060`), Informationsägare (`C-167`), Processägare (`C-206`), Linjechef (`C-207`), Behandling (`C-168`), Informationsområde (`C-198`), Allmän handling (`C-199`) och Datakategori (`C-201`).
- Beslut 18, 31 och 35 har fått var sin not om det som inte gäller längre.
- Klassen på en representation och regeln om nivån i informationsmodellen har ett eget ärende, #289. Meningarna om att en sammanställning klassas för sig står därför kvar tills dess.
- Exempelfilerna och ritningarna visar fortfarande det gamla och har egna ärenden, #292 och #293.
- Mappningen av SDMN:s isCollection till Sammanställning (`C-162`) i `mapping/sdmn.yaml` och meningen om isCollection under Motsvarigheter i begreppet är inte ändrade. De utgår från den äldre definitionen.
