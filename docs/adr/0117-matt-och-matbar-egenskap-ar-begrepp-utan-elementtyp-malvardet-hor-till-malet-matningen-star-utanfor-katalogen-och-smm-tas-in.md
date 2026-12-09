# Mått och mätbar egenskap är begrepp utan elementtyp, målvärdet hör till målet, mätningen står utanför katalogen, och SMM tas in

Beslutat av Nicklas 9 december 2026, i grillningen av #19, när fyra beslut hade skjutit på måttet och katalogen använde ordet i flera begrepp utan att definiera det.

## Sammanhang

[[0019-malet-forblir-styrmedel-och-ritas-som-styrmedelselement-portfolj-ar-en-elementtyp|Beslut 19]] sade att mått, mättillfälle, utfall och prognos inte blir katalogbegrepp och att måttet står i målets text. Efter det hänvisade fyra beslut till ett måttbegrepp som inte fanns. [[0025-paverkan-och-bedomning-ar-elementtyper-strategin-ar-sammanhangande-styrbeslut-visionen-ar-ett-mal-utan-matt-och-bmm-tas-in-med-andamalet-som-katalogens-tillagg|Beslut 25]] gjorde Vision (`C-187`) till ett mål utan mått. [[0026-omgs-ovriga-specifikationer-sorteras-i-tre-fack-bacm-vdml-och-uml-tas-in-sysml-ar-utanfor-och-utbytesspecifikationerna-ar-programmets-sak|Beslut 26]] lät Structured Metrics Metamodel (SMM) vänta tills lagret hade ett måttbegrepp. [[0027-vardestrom-ar-en-elementtyp-i-strategiperspektivet-utfallet-ar-tillstandet-losningen-ar-formagans-implementation-och-bacm-tas-in-med-hinder-vinst-och-svar-som-begrepp-i-texten|Beslut 27]] lämnade passningen i Business Architecture Core Metamodel (BACM), ValueCharacteristic, omappad. [[0028-varde-ar-en-elementtyp-i-strategiperspektivet-dit-vardeerbjudandet-flyttar-arbetssatt-ar-ett-begrepp-svaret-heter-hjalp-och-vdml-tas-in-med-rakneverket-omappat|Beslut 28]] lämnade måttklasserna i Value Delivery Modeling Language (VDML) omappade. [[0077-ordningen-mellan-stegen-i-en-vardestrom-sager-att-ett-steg-forutsatter-ett-varde-vardet-star-mellan-stegen-och-tillstandet-ar-tecknet-pa-att-det-ar-levererat|Beslut 77]] sade att ett värde utan mätetal inte är färdigt.

Katalogen krävde alltså mått av Värde (`C-195`) och Effektmål (`C-170`) utan att säga vad ett mått är. Den använde också två ord, mått och mätetal, för samma sak.

SMM 1.2 lästes i sin helhet. Den skiljer fyra saker: egenskapen som mäts (Characteristic), sättet att mäta den (Measure), resultatet (Measurement) och tillfället (Observation). VDML 1.1 och BACM 1.0 lästes i de delar som hämtar mått från SMM.

Grillningen gick fyra rundor med sexton frågor, och varje fråga avgjordes på ett fall ur de två exempelorganisationerna.

## Beslut

- **Mått (`C-233`) är ett begrepp utan elementtyp.** Det står i texten hos det som mäts och ritas inte som egen ruta, som Uppgift (`C-161`) står i informationsobjektet. Ingen har hittills behövt peka på ett mått från ett tredje håll. Den delen av beslut 19 som sade att måttet inte blir ett katalogbegrepp gäller inte längre.
- **Definitionen är "sätt att ange en egenskap hos en företeelse som ett jämförbart tal eller betyg, bestämt så att två som använder det får samma svar".** Hos Myndigheten för föreningsstöd är "andel ansökningar som är beslutade inom fyra månader" ett mått. Nio av tio är inget sätt och därför inget mått.
- **Det som räknas fram är ett mått, det som någon avgör är inget mått.** Det är vad "två som använder det får samma svar" säger. Ett betyg ur en ordnad skala är ett mått: nöjd, varken eller, missnöjd i en hyresgästenkät hos Brinkstadsbostäder. Svaret på en fråga i provet för Livskraft (`C-216`) är en Bedömning (`C-185`), för två som bedömer samma domän kan svara olika.
- **Ett mått säger vad som räknas, från när till när och i vilken enhet.** "Tiden från anmälan tills felet är lagat" är inget mått än, för två bovärdar kan räkna fram olika tal. "Arbetsdagar från anmälan tills felet är lagat, median per månad" är ett mått.
- **Mätbar egenskap (`C-234`) är ett eget begrepp utan elementtyp.** Det är det ett mått anger. En egenskap kan ha flera mått: hur länge en förening väntar på besked anges både med antal dagar från ansökan till besked och med andelen ansökningar som är beslutade inom fyra månader.
- **Definitionen är "egenskap som går att ange med ett mått och som hör till en namngiven företeelse".** "Väntetid" ensamt är ingen mätbar egenskap. "Hur länge en förening väntar på besked, i värdeströmmen Att få stöd" är en.
- **Begreppet är smalare än ordet egenskap.** Krav (`C-021`) anger en egenskap som styrobjektet ska ha, och den behöver inte vara mätbar. Kravets definition står orörd.
- **Målvärdet och måldatumet hör till målet, inte till måttet.** Höjer myndigheten målet från nio av tio till 95 procent är måttet detsamma. En gräns som ändrar vad som räknas hör däremot till måttet: fyra månader i "beslutade inom fyra månader". Ett värde har mått men inget målvärde. Nivån som utlovas står i Krav (`C-021`) och Överenskommelse (`C-084`).
- **Mätningen och mättillfället står kvar utanför katalogen.** Sju av tio i mars är uppföljningens information, som beslut 19 sade. Ett utfall som någon bedömer mot målet är en Intern påverkan (`C-030`), och rapporten det står i är ett Bedömningsunderlag (`C-221`).
- **Effektmål (`C-170`) och Värde (`C-195`) ska ha mått. Krav (`C-021`) och Risk (`C-186`) får ha.** Vision (`C-187`) har inget mått. Verksamhetsmål (`C-169`) prövas genom sina effektmål. Tillstånd (`C-182`) har inget mått: ärendet är beslutat eller inte.
- **Ordet är mått. Mätetal är avrått.**
- **SMM tas in med en egen mappningstabell.** Measure med sina sorter är Mått (`C-233`), och Characteristic är Mätbar egenskap (`C-234`). Scope, enheten och skalans steg står i text. Measurement och Observation är omappade som uppföljningens information. Biblioteken, kategorierna, operationerna och relationsklasserna är programmets sak. SMM har ingen byggsten för målvärde.
- **VDML:s Measure är Mått (`C-233`), och dess Characteristic och MeasuredCharacteristic är Mätbar egenskap (`C-234`).** Measurement, Observation och Scenario står kvar omappade, nu med skälet att de är uppföljningens information.
- **BACM:s passning, ValueCharacteristic, är ett omdöme och inget mått.** BACM beskriver den som en bedömning av hur väl ett värdeerbjudande passar en kunds förväntningar. Någon hos Brinkstadsbostäder avgör att erbjudandet om felanmälan passar hyresgäster i äldre hus dåligt. Raden står kvar omappad, och katalogen visar passningen genom att ett behov saknar Hjälp (`C-194`). Den blir inte Bedömning (`C-185`), som gäller hur en påverkan slår mot ett mål eller ett styrmedel.

## Övervägda alternativ

- **Mått som elementtyp.** Antal dagar från ansökan till besked blir då en ruta som både värdet och målet pekar på. Varje mål och varje värde får minst en ruta till, och det behövs en relationstyp. Avvisat.
- **Oförändrat, måttet som ett odefinierat ord.** Katalogen kräver mått av värdet utan att kunna säga vad ett mått är. Avvisat.
- **Egenskapen står i måttets text utan att bli ett begrepp**, första förslaget. Då går det inte att säga att två mått anger samma sak. Avvisat.
- **Kravets egenskap och den mätbara egenskapen är samma begrepp.** Kravets egenskap är vidare, och kravets definition hade då behövt en egen grillning. Avvisat.
- **Termerna egenskap, storhet, kännetecken, kvalitet och indikator.** Egenskap används redan vidare i Krav (`C-021`) och Tillstånd (`C-182`). Storhet måste de flesta läsare slå upp. Kännetecken låter som något man har eller inte har. Kvalitet står redan som vanligt ord i flera begrepp. Indikator brukar betyda måttet. Avvisade.
- **Definitionen "en metod att mäta en entitets egenskaper genom att tillskriva den jämförbara numeriska eller symboliska värden"**, första utkastet. Svaren i provet för livskraft blev mått, för ja och nej är jämförbara symboliska värden. Entitet betyder entitetstyp i katalogens övriga texter. Avvisat.
- **Definitionen "en egenskap hos en entitet som genom mått går att mäta"**, första utkastet. Bisatsen går att läsa som att entiteten mäts. Avvisat.
- **Ett ja eller nej som någon avgör är också ett mått.** Provets svar hade då varit både mått och bedömning, och BACM:s passning ett mått. Avvisat.

## Konsekvenser

- Nya begrepp Mått (`C-233`) och Mätbar egenskap (`C-234`), med anmärkning, motsvarigheter och exempel. Mått anger Mätbar egenskap som begreppsrelation. Definitionerna är skrivna av ägaren, redigerade av AI och godkända 9 december 2026.
- Värde (`C-195`) säger mått i stället för mätetal, och dess exempel har färdiga mått. Effektmål (`C-170`), Krav (`C-021`), Risk (`C-186`) och Värdeerbjudande (`C-148`) namnger Mått (`C-233`).
- Ny `mapping/smm.yaml`: 44 byggstenar och 15 samband. `mapping/vdml.yaml` och `mapping/bacm.yaml` har inga rader kvar som väntar på måttet.
- SMM 1.2 ligger bland källorna som inte får delas och har en rad i källförteckningen.
- Beslut 19, 26, 27, 28 och 77 har fått var sin not.
- Artikeln om att mäta och följa upp en värdeström, #21, väntar inte längre på måttet.
- #19 stängs.
