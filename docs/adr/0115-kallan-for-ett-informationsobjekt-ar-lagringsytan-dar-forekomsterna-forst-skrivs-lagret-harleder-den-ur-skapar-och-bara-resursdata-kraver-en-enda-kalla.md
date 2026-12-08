# Källan för ett informationsobjekt är lagringsytan där förekomsterna först skrivs, lagret härleder den ur skapar, och bara resursdata kräver en enda källa

Beslutat av Nicklas 8 december 2026, i grillningen av #34, när lagret inte kunde säga på vilken yta ett informationsobjekt har sin källa och vilka ytor som rymmer kopior.

## Sammanhang

[[0032-datakategorin-ar-ett-begrepp-resursdata-referensdata-transaktionsdata-och-handelsedata-sitter-pa-informationsobjektet-hogst-en-och-frivillig-och-referensdata-ar-en-vardemangd-organisationen-sjalv-faststaller|Beslut 32]] sa att varje resursdataobjekt ska ha en källa och lämnade frågan om var källan är till ett eget ärende. Anmärkningen till Resursdata (`C-202`) sa att lagret inte pekar ut källan ännu. Frågan ställs i varje organisation med mer än ett system: var är Förening master?

Ärendet hade tre vägar. Informationsägaren (`C-167`) svarar utanför lagret. Ett fält märker en yta som källa. Eller källan läses ur åtkomsten.

Två beslut hade kommit till sedan ärendet skrevs. [[0062-beteendet-far-ha-atkomst-direkt-till-lagringsytan-och-kartan-visar-da-vilka-beteenden-som-nar-varje-yta|Beslut 62]] lät ett beteende ha åtkomst direkt till en lagringsyta (`C-165`). [[0097-beteendet-skapar-objektet-med-en-egen-relationstyp-och-atkomsten-foljer-av-den|Beslut 97]] gav lagret relationen skapar (`C-223`) från beteendet till informationsobjektet (`C-060`). Den tredje vägen gick därför att pröva.

Hos Myndigheten för föreningsstöd ligger Förening och Företrädare i Föreningsregistret och som kopior i datalagret. Datalagret hämtar Förening ur Ärendesystemet och inte ur Föreningsregistret. Grillningen gick fyra rundor, och varje fråga avgjordes på ett fall ur de två exempelorganisationerna.

## Beslut

- **Varje informationsobjekt (`C-060`) har en källa, inte bara resursdata.** Ansökan är transaktionsdata och har sin källa i Ärendesystemet, på samma sätt som Företrädare har sin i Föreningsregistret.
- **Källan är en lagringsyta (`C-165`), och den sägs alltid om ett bestämt informationsobjekt.** Registerytan i Föreningsregistret är källan för Företrädare. Applikationen (`C-071`) är för grov, eftersom den kan tillhandahålla flera ytor: Ärendesystemet har både diariet och ärendemapparna. Representationen (`C-085`) räcker inte ensam, eftersom samma representation får ligga på flera ytor.
- **Källan är ett faktum: den första ytan i organisationen där det skapande beteendet skriver förekomsten.** Att andra ytor ska hämta objektet därifrån är en regel (`C-020`) som organisationen fastställer utanför lagret. Anta att en ny förening anmäler sig i Föreningsportalen och att uppgifterna förs över till Föreningsregistret varje natt. Det föreningen lämnar i portalen är en anmälan. Förening skapas när funktionen Hålla föreningsregistret aktuellt för in den, och källan är registerytan.
- **Lagret pekar ut källan genom härledning och får inget fält.** En yta är källa för ett objekt när tre saker gäller: ett beteende skapar (`C-223`) objektet, samma beteende har åtkomst till (`C-101`) ytan, och en representation (`C-085`) av objektet ligger på ytan. Hålla föreningsregistret aktuellt skapar Företrädare och har åtkomst till registerytan. Ta fram statistik har åtkomst till datalagret men skapar inte Företrädare, så datalagret rymmer en kopia.
- **Källorna räknas i ytor, aldrig i beteenden.** Två beteenden som skapar samma objekt och skriver på samma yta ger en källa.
- **Källan läses per objekt.** Anta att bovärdarna hos Brinkstadsbostäder skriver in varje ny felanmälan i en Excelfil i områdeskontorets mapp, bredvid hyresgästens telefonnummer ur fastighetssystemet. Mappen är källan för Felanmälan och rymmer en kopia av Hyresgäst. En sammanställning (`C-162`) får ingen särregel.
- **Ett objekt får ha två källor.** Anta att Pröva en ansökan skriver Beslut om bidrag i Ärendesystemet och att Ompröva ett beslut skriver det i ett eget omprövningssystem. Beslut om bidrag har då två källor, och kartan visar båda. Kontrollen i programmet rapporterar inget.
- **Bara Resursdata (`C-202`) kräver en enda källa.** Många beteenden använder ett resursdataobjekt, och inget av dem har till uppgift att hålla det rätt. Två källor för Förening är därför en brist som arkitekten bedömer. Transaktionsdata får oftast sin källa i processen som skapar dem, och två källor för Beslut om bidrag är en upplysning.
- **Två kandidater betyder att kartan är för grov.** Anta att Hålla föreningsregistret aktuellt också sparar ett utdrag ur registret i enhetens grupprum. Härledningen ger då två ytor. Relationen skapar står på det innersta beteende som är registrerat, och handläggningen Registrera en ny företrädare når bara registerytan. Tills handläggningen är registrerad svarar informationsägaren (`C-167`) på vilken yta som är källan.
- **En uppgift som hämtas utifrån har sin källa där den först skrivs i organisationen.** Föreningsregistret hämtar folkbokföringsuppgifter från Skatteverket. Beteendet som tar in uppgiften räknas som det skapande, och källan för Företrädare är registerytan. Skatteverket ligger utanför kartan och får inget eget ord.
- **Källa blir inget eget begrepp.** Ordet förklaras i anmärkningen till Lagringsyta (`C-165`), eftersom källan är en yta och gäller alla informationsobjekt. Resursdata (`C-202`) behåller kravet och hänvisar dit.
- **Programmet ska visa källan i en listning.** Listningen säger för varje informationsobjekt vilken yta som är källan, eller vilka som är kandidater, och på vilka andra ytor objektet ligger. Den märker ut ett objekt som saknar källa eller har flera, oavsett datakategori. Ingen källa betyder oftast att kartan inte är färdigritad.

## Övervägda alternativ

- **Ett fält som märker en yta som källa.** Märket kan säga emot det som är ritat. Det blir också ett beslut i lagret, och källan är ett faktum. Avvisat.
- **Informationsägaren svarar utanför lagret, och kartan visar inget.** Lagret har redan de tre relationerna som svaret följer av. Avvisat.
- **Källan är ytan som informationsägaren har bestämt att andra ska hämta från.** [[0058-nulaget-bar-inga-beslut-ur-informationshanteringens-perspektiv-klassen-fasts-pa-objektet-kraven-pa-behandlingen-och-mangden-gor-aldrig-klassen-hogre|Beslut 58]] säger att nuläget inte bär beslut. Arkitektens fynd hos Myndigheten för föreningsstöd är just att myndigheten saknar en regel om att en kopia hämtas ur källan. Avvisat.
- **Källan är applikationen.** En applikation kan tillhandahålla flera ytor. Avvisat.
- **Källan är representationen.** Samma representation får ligga på flera ytor och vore då både källa och kopia. Avvisat.
- **En yta som bara rymmer en sammanställning av objektet är aldrig källa.** Information skapas ibland i en fil som också rymmer uppgifter ur andra objekt, som bovärdarnas Excelfil. Lagret märker inte heller ut en sammanställning: den står som en representation. Avvisat.
- **Kontrollen i programmet stoppar ett objekt med två källor.** Två källor är något arkitekten bedömer och inget fel i lagret. Avvisat.
- **Kravet på en enda källa gäller alla datakategorier.** Bristen uppstår där ingen har till uppgift att hålla objektet rätt, och det gäller resursdata. Avvisat.
- **Ett eget begrepp för källa.** Källan läses fram ur lagret och ritas inte. Harmoniserad data blev en egenskap utan begrepp i [[0072-harmoniserad-data-ar-en-egenskap-hos-representationerna-pa-en-lagringsyta-och-inget-begrepp-syftet-ar-uppfoljning-av-verksamheten-och-dataharmonisering-ar-en-del-av-formagan-som-behover-den|beslut 72]], och beteendet där förekomsterna skapas fick inget eget ord i [[0090-ett-informationsobjekts-hem-ar-informationsomradet-och-beteendet-dar-forekomsterna-skapas-har-inget-eget-ord|beslut 90]]. Avvisat.

## Konsekvenser

- Anmärkningen till Lagringsyta (`C-165`) förklarar källan och härledningen. Anmärkningen till Resursdata (`C-202`) behåller kravet på en enda källa och hänvisar dit. Meningen om att lagret inte pekar ut källan ännu är borta.
- Beslut 32 har fått en not.
- Fallen med anmälan i Föreningsportalen, omprövningssystemet, utdraget i grupprummet och bovärdarnas Excelfil är antaganden i det här beslutet och i anmärkningen. De står inte i exempeltexterna.
- Listningen har ärende #1693 hos interlingua.
- Varifrån en kopia hämtas avgörs inte här. Beslutet säger vilken yta som är källan för Förening, inte att datalagret hämtar Förening ur Ärendesystemet.
- Frågan om en fil där uppgifterna skrivs först är en sammanställning (`C-162`) avgörs inte här. Källan beror inte på svaret.
- #34 stängs.
