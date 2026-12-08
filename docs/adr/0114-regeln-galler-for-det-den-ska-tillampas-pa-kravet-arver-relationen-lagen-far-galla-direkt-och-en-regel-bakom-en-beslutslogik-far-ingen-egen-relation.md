# Regeln gäller för det den ska tillämpas på, kravet ärver relationen, lagen får gälla direkt, och en regel bakom en beslutslogik får ingen egen relation

Beslutat av Nicklas 8 december 2026, i grillningen av #39, när lagret inte kunde säga vilket beteende eller informationsobjekt en regel gäller för utan en beslutslogik emellan.

## Sammanhang

Arkitekter talar om LRIP: lag, regel, information och process. De vill registrera de fyra och relatera dem till varandra. Katalogen hade redan alla fyra som begrepp. Lagen är extern påverkan (`C-029`) i en bärare (`C-016`). Regeln (`C-020`) är organisationens egen och härleds ur (`C-064`) påverkan. Informationen är informationsobjektet (`C-060`), och processen är ett verksamhetsbeteende (`C-157`).

Det som saknades var en relation. Regeln nådde ett beteende bara genom en beslutslogik (`C-178`), eller stod i beteendets text. Anta att riksdagen ändrar förvaltningslagens bestämmelse om kommunikation. Juristen hos Myndigheten för föreningsstöd frågar vilka handläggningar som berörs. Svaret gick inte att läsa fram ur lagret.

Tre saker var givna sedan ärendet skrevs. Styrobjekten (`C-003`) är fem, och en process eller ett informationsobjekt är inget styrobjekt. Beslut 58 och 61 ställer redan krav (`C-021`) på ett beteende och på paret beteende och objekt, i en förteckning utanför lagret. Vägen genom beslutslogiken finns.

## Beslut

- **Regeln får en egen relationstyp, gäller för (`C-231`).** Definitionen är: relationstyp som anger att en regel eller extern påverkan ska tillämpas på ett arkitekturelement. Relationen går från regeln till elementet. Myndighetens regel att parten får del av underlaget och tid att yttra sig gäller för Pröva en ansökan och Pröva ett återkrav.
- **Regeln pekar på det den säger något om.** Brinkstadsbostäders regel att Hyresfordran gallras två år efter betalning gäller för informationsobjektet, i varje beteende som använder det. Regeln att ingen hämtar uppgifter om hyresgästens arbetsgivare i Avhysa vid obetald hyra gäller för handläggningen. En relation kan inte peka på ett par, så en regel om en behandling pekar på beteendet och nämner objektet i sin text.
- **Målet får vara vilket arkitekturelement som helst.** Myndighetens regel att behörigheten på en lagringsyta följer den högsta klassen där gäller för lagringsytorna. Den är en regel och inget krav, och den ska gå att se på grupprummet i en vy.
- **Kravet ärver relationen.** Teknisk chef hos Brinkstadsbostäder kräver att Åtgärda en felanmälan får stå still högst fyra timmar. Styrobjektet är lösningen som processen ligger i, och relationen säger vilken del av lösningen kravet gäller för. Förteckningen utanför lagret behåller nivåerna. Regel och krav skiljs fortfarande på vad de säger, inte på vart de får peka.
- **En extern påverkan får gälla direkt.** Brinkstadsbostäder har ingen egen regel om att hyran får vara högst en vecka försenad. Bestämmelsen i hyreslagen gäller för Avhysa vid obetald hyra utan regel emellan. Kedjan är lag, regel, process där organisationen har en egen regel, och lag, process där den inte har det.
- **Relationen går från bestämmelsen, inte från bäraren.** Jordabalken är en bärare med hundratals bestämmelser. Den externa påverkan som gäller för handläggningen heter efter bestämmelsen, och bäraren bär den. Då går det att läsa fram vilka beteenden en ändrad paragraf träffar.
- **Princip, mål och intern påverkan är inga källor.** En princip (`C-018`) når ett beteende genom kravet eller regeln som följer av den, för det är konsekvensen som går att pröva. Gränsen mot intern påverkan (`C-030`) är densamma som för beslutslogiken.
- **En regel bakom en beslutslogik får ingen egen relation till beteendet.** Myndigheten har regeln att bidraget räknas ur antalet medlemmar och lokalavdelningar. Beslutslogiken som räknar fram beloppet härleds ur regeln, och en aktivitet i Pröva en ansökan använder (`C-095`) logiken. En vy får visa att regeln gäller för handläggningen som en härledd relation. Kedjan i en vy blir lag, regel, logik, aktivitet och objekt där logiken finns.
- **Informationen som behövs för att pröva en regel syns i beteendets åtkomst.** Pröva en ansökan måste kunna läsa Ansökan och underlaget för att följa regeln om kommunikation. Det syns i att handläggningen har åtkomst till (`C-101`) objekten. Regeln får ingen egen relation till informationen den prövas med.

## Övervägda alternativ

- **Regeln står kvar i beteendets text.** Frågan om vad en lagändring träffar går då inte att besvara ur lagret. Avvisat.
- **Realiseras av (`C-094`).** ArchiMate använder Realization från kärnelementet till ett Requirement. Men handläggningen förverkligar inte ett förbud, den prövas mot det, och Hyresfordran förverkligar inte en gallringsfrist. Regeln kräver ett läge och vidtar ingen åtgärd. Avvisat.
- **Påverkar (`C-102`).** Definitionen säger att ett element förändrar ett annats egenskaper, tillstånd eller drivkraft. Regeln förändrar inget, den är en måttstock. Avvisat.
- **Definitionen säger "ska efterlevas av".** Ett informationsobjekt och en lagringsyta kan inte efterleva något. Avvisat.
- **Definitionen säger "är applicerbar på".** Det säger att regeln kan tillämpas, inte att den ska gälla. Avvisat.
- **Definitionen räknar upp regel, krav och extern påverkan.** Kravet är en sorts regel, och uppräkningen hade sagt att det inte är det. Avvisat.
- **En egen relation från regeln till informationen den prövas med.** Den säger samma sak som regelns relation till beteendet och beteendets åtkomst till objektet. Den hade också blandats ihop med relationen från en regel till objektet den handlar om. Avvisat.
- **Relationen går från bäraren.** En pil från hela Jordabalken säger inte vilken bestämmelse som gäller. Avvisat.
- **Regeln pekar på beteendet också när en beslutslogik står emellan.** Samma sak står då på två ställen som kan gå isär. Beslut 33 härleder flödet mellan två beteenden på samma sätt. Avvisat.
- **Bara beteenden och informationsobjekt som mål.** Kraven på en lagringsyta i beslut 58 och på en applikation i beslut 61 får då ingen plats i lagret, och inte heller regeln om behörighet på en lagringsyta. Avvisat.

## Konsekvenser

- Katalogen har relationstypen gäller för (`C-231`). Regel (`C-020`), Krav (`C-021`), Extern påverkan (`C-029`) och Beslutslogik (`C-178`) nämner den i sina anmärkningar.
- Mappningstabellen för Business Motivation Model har relationen på raden business rule guides business process, som förut var omappad. BMM:s relation slutar bara i en process och börjar bara i en regel.
- I ArchiMate är relationen omappad. ArchiMate säger samma sak med Realization, men från kärnelementet till kravet, och exporten vänder inga relationer. Tabellerna för ARIS och UML är inte lästa mot sina källor för den här relationen.
- De två exempeltexterna bär fallen ur grillningen. Lagret har ännu inga element ur exemplen, så relationerna registreras när elementen gör det.
- Arkitekturprincip (`C-040`) har etiketten gäller för till Arkitekturperspektiv (`C-036`). En princip är ingen källa till relationstypen, så etiketten får ett annat ord i ett eget ärende.
- Beslut 58 och 61 har fått en not: kraven de ställer på ett beteende får relationen, och nivåerna står kvar i förteckningen.
- Sidan Informationskartläggning skrivs om i ett eget ärende, som beslut 55 förutsåg.
- ArchiMate 4 gör Business Rule till en sorts Requirement. Katalogens tabell följer version 3.2, där Regel (`C-020`) är omappad. Frågan om tabellen ska följa version 4 har ett eget ärende.
- #39 stängs.
