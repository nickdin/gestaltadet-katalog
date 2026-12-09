# Representationen ger form åt informationsobjektet med en egen relationstyp, åtkomsten följer den inte, och en läsning ritas inte mot representationen

Beslutat av Nicklas 8 och 9 december 2026, i grillningen av #35, när katalogen inte sade med vilken relation en representation kopplas till sitt objekt i ett lager och om åtkomsten till objektet också når representationen.

## Sammanhang

[[0034-beteendet-nar-informationsobjektet-genom-verksamhetsobjektet-och-direkt-atkomsten-foljer-realiseras-av-men-inte-aggregerar|Beslut 34]] lät åtkomsten följa realiseras av (`C-094`) ett steg, från verksamhetsobjektet till informationsobjektet, och lämnade representationen till ett eget ärende. [[0031-handlingen-ar-representationen-allman-handling-och-gallring-ar-begrepp-forteckningarna-bor-utanfor-lagret-och-lagringsytan-far-vara-fysisk|Beslut 31]] hade gjort Representation (`C-085`) till ett tredje mål för har åtkomst till (`C-101`). Sambandet mellan representationen och objektet fanns bara som en begreppsrelation, "ger form åt", och ritningarna över Ta fram statistik ritade pilen som associeras med (`C-099`) i väntan på ett svar.

Frågorna hängde ihop. Ritas objektet och representationen med realiseras av (`C-094`), härleder programmet åtkomsten till representationen, vad katalogen än säger.

Tre beslut hade kommit till sedan ärendet skrevs. [[0062-beteendet-far-ha-atkomst-direkt-till-lagringsytan-och-kartan-visar-da-vilka-beteenden-som-nar-varje-yta|Beslut 62]] lät ett beteende ha åtkomst direkt till en Lagringsyta (`C-165`), så att lagret visar var beteendet når ett objekt. [[0067-arkivet-har-tva-enheter-handlingsslaget-lases-ur-verksamhetsbeteendet-och-handlingstypen-ar-representationen-redovisad-under-aktiviteten-dar-handlingen-kommer-in-eller-upprattas|Beslut 67]] lät arkivet redovisa handlingstypen bara under aktiviteten där handlingen kommer in eller upprättas. [[0115-kallan-for-ett-informationsobjekt-ar-lagringsytan-dar-forekomsterna-forst-skrivs-lagret-harleder-den-ur-skapar-och-bara-resursdata-kraver-en-enda-kalla|Beslut 115]] läste fram källan ur villkoret att en representation av objektet ligger på ytan.

Grillningen gick tre rundor med åtta frågor, och varje fråga avgjordes på ett fall ur de två exempelorganisationerna.

## Beslut

- **Representationen kopplas bara till informationsobjektet (`C-060`), aldrig till verksamhetsobjektet (`C-159`).** Beslutsbrevet hos Myndigheten för föreningsstöd ritas mot Beslut om bidrag och inte mot Ärende. Vägen från Ärende till Beslutsbrevet går genom ett informationsobjekt, och lagret har en väg i stället för två.
- **Åtkomsten till ett objekt når inte objektets representationer.** Pröva en ansökan har åtkomst till Ärende och når därför Ansökan. Ansökan har representationen ansökningstabellen i datalagret, som Ta fram statistik använder. Pröva en ansökan får ingen åtkomst till ansökningstabellen. Varje par av beteende och representation ritas för sig, och en ritad åtkomst till en representation är aldrig överflödig.
- **Relationen är en egen relationstyp, ger form åt (`C-232`).** Den går från representationen till informationsobjektet. Tre saker läses ur just den relationen: var beteendet når objektet, var objektet har sin källa och vilken klass representationen har.
- **Definitionen är "relationstyp som anger att en representation bär uppgifter ur förekomsterna av ett informationsobjekt".** Förekomsterna skiljer relationen från beskriver (`C-065`): en ritning av informationsmodellen över Ansökan redogör för typen och bär inga uppgifter ur någon ansökan. "Uppgifter ur" rymmer ett urval och en summa. Jourlistan hos Brinkstadsbostäder bär bara telefonnumren ur Hyresgäst, och rapporten Utbetalningar per kommun bär bara summor ur Utbetalning.
- **En läsning ritas inte mot representationen.** Åtkomsten till en representation ritas för det beteende som tar emot, upprättar, kopierar, lämnar ut eller gallrar den. Pröva en ansökan upprättar Beslutsbrevet, och den åtkomsten ritas. Samma handläggning läser ansökan i ärendets mapp, och det ritas inte: beteendet har åtkomst till Ansökan och till mappen, och en representation av Ansökan ligger där.
- **En representation får ge form åt flera informationsobjekt, och lagret godtar en som ännu inte ger form åt något.** Utbetalningar per kommun ger form åt Utbetalning och Förening. En representation utan relation betyder oftast att kartan inte är färdigritad, och kontrollen i programmet stoppar den inte.
- **Relationstypen är omappad mot de andra ramverken tills källorna är lästa.** ArchiMate 3.2 låter en Representation realisera ett Business Object (avsnitt 8.4.3). Tabellerna över tillåtna relationer, bilaga B.5, saknas i den sparade kopian av specifikationen. ArchiMate 4 har tagit bort Representation (bilaga E.4).
- **Pilen från applikationen till lagringsytan avgörs inte här.** Myndighetens analysplattform tillhandahåller Datalagret, och den pilen står kvar som associeras med (`C-099`).

## Övervägda alternativ

- **Åtkomsten härleds till representationen.** Listan över handlingstyper per beteende skulle då ge varje beteende som rör Ansökan varje form av Ansökan. Bara vissa beteenden ger en handlingstyp, och en härledning kan inte skilja ut dem. Var beteendet når objektet har redan sitt svar genom lagringsytan. Avvisat.
- **Realiseras av (`C-094`) mellan objektet och representationen**, som i ArchiMate. Programmet härleder åtkomst genom den relationstypen. En rapport med summor förverkligar inte heller objektet. Avvisat.
- **Associeras med (`C-099`) blir regeln**, som ritningarna hade. Associeras med är sambandet som ingen annan relationstyp fångar, och den har ingen riktning. Programmet skulle få känna igen relationen på vilka typer den går mellan. Skapar (`C-223`) och gäller för (`C-231`) fick egna typer av samma skäl. Avvisat.
- **Representationen får också kopplas direkt till verksamhetsobjektet**, som i ArchiMate. Definitionen av Representation (`C-085`) säger "form som ett informationsobjekt tar". Avvisat.
- **Varje läsning ritas mot representationen.** Det säger samma sak två gånger, eftersom åtkomsten till objektet och till ytan redan visar läsningen. Avvisat.
- **Definitionen "gör ett informationsobjekt greppbart".** Greppbart går att läsa som begripligt, och då passar en ritning in. En tabell i ett datalager faller utanför. Avvisat.
- **Definitionen "bär förekomsterna av ett informationsobjekt i ett format".** En rapport som bara visar summor bär inga förekomster. Format betyder filformatet i anmärkningen till Representation (`C-085`). Avvisat.
- **En mappning mot ArchiMate ur minnet.** Inget påstås om en standard utan att källan är läst. Avvisat.

## Konsekvenser

- Nytt begrepp ger form åt (`C-232`), en relationstyp med anmärkning, motsvarigheter och exempel. Definitionen är skriven av AI och godkänd 9 december 2026.
- Anmärkningen till har åtkomst till (`C-101`) säger att åtkomsten inte följer ger form åt och när åtkomsten till en representation ritas. Meningen om att frågan inte är avgjord är borta. Anmärkningen till Representation (`C-085`) namnger relationstypen.
- Begreppsrelationen "ger form åt" på Representation (`C-085`) står kvar. Den säger hur begreppen hänger ihop, och relationstypen säger vad ett lager ritar.
- Beslut 34 och beslut 62 har fått var sin not.
- Ritningarna över Ta fram statistik ritas om i #370. Mappningen läses mot källorna i #369. Pilen från applikationen till lagringsytan är #368.
- Listningen av källor hos interlingua, #1693, läser relationstypen ger form åt.
- #35 stängs.
