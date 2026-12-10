# Informationen har inga fasta nivåer, helheten är informationsvyn, och de fyra modellerna är tre slags diagram ur samma vy

*[[0124-detaljeringsgrad-heter-abstraktionsgrad-och-lopande-text-skriver-adjektivet-ensamt-eller-hela-ordet|Beslut 124]] byter en term. Detaljeringsgrad (`C-038`) heter Abstraktionsgrad, och det här beslutet skriver det gamla ordet.*

Beslutat av Nicklas 10 december 2026, i grillningen av #37, när ett förslag om tre namngivna nivåer, ordet informationssamling och fyra modeller för olika läsare behövde ett svar.

## Sammanhang

Förslaget i #37 hade tre delar. Den första var en fast trappa: informationsområde, informationsgrupp och informationsobjekt. Den andra var ordet informationssamling för alla tre tillsammans. Den tredje var fyra modeller för olika läsare: översikt, områdesmodell, gruppmodell och attributmodell.

Ärendet skrevs när Informationsområde (`C-198`) var ett Informationsobjekt (`C-060`). [[0101-informationsomradet-ar-en-egen-elementtyp-en-gruppering-utan-forekomster-och-varje-informationsobjekt-ligger-direkt-i-exakt-ett-omrade|Beslut 101]] gjorde området till en egen elementtyp, och grillningen tog det beslutet som givet. Definitionen av Informationsområde och regeln att varje informationsobjekt ligger direkt i exakt ett område rörs inte.

ISO 42010 finns inte bland källorna. Kapitel 13 i ArchiMate 3.2 lästes i stället; det återger standardens modell i 2011 års utgåva. Där riktar sig en vy till bestämda intressenter och svarar på deras frågor, och synvinkeln ramar in frågorna och styr vyn. Det beslutet säger om ISO 42010 är alltså läst i andra hand.

## Beslut

- **En informationsgrupp är ett informationsområde som ligger i ett annat informationsområde.** Den är inget eget begrepp och ingen egen nivå. Bedömningsinformation ligger i Bidragsinformation hos Myndigheten för föreningsstöd. Föreningsinformation har inga områden i sig: Förening, Företrädare och Bankkonto ligger direkt i den. Trappan har inget fast antal steg. Informationsgrupp och ämnesområde står kvar som tillåtna termer för Informationsområde (`C-198`).
- **Katalogen tar inte in termen informationssamling.** Helheten är informationsvyn, den Arkitekturvy (`C-052`) som uttrycker en arkitektur ur Informationsperspektiv (`C-066`). Vill myndigheten ha en ram runt alltihop lägger den ett område överst.
- **De fyra modellerna är diagram (`C-106`) ur samma informationsvy.** De är varken arkitekturvyer eller nya element. En Arkitekturbeskrivning (`C-035`) har en vy per perspektiv.
- **Diagrammen är av tre slag och får inga egna begrepp.** Översikten visar områdena som ramar utan innehåll. Diagrammet över ett område visar områdets informationsobjekt och relationerna mellan dem. Diagrammet över ett informationsobjekt visar objektets uppgifter (`C-161`). Områdesmodellen och gruppmodellen är samma slag, eftersom båda öppnar ett område.
- **Lagret vet inte vilket informationsobjekt som är centralt i ett område.** När områdena ritas som ramar utan innehåll blir en relation som korsar gränsen en linje mellan ramarna. Beslut om bidrag hänvisar till Bidragsberäkning, och det blir en linje mellan Bedömningsinformation och Beräkningsinformation. Den centrala entiteten är ett skäl när gränsen dras.
- **Ett informationsobjekt som hör hemma i ett annat område ritas utanför ramen, med sitt eget område utskrivet vid rutan.** Diagrammet över Utbetalningsinformation ritar Bankkonto utanför ramen, med Föreningsinformation vid rutan. En ruta inuti ramen läses som att området består av (`C-062`) rutan.
- **Katalogen har inget begrepp för den som ett diagram ritas för.** Diagrammet säger i rubriken vilken fråga det svarar på. Målgrupp (`C-145`) används inte för läsaren.
- **Stegen område, informationsobjekt och uppgift är inga detaljeringsgrader (`C-038`).** En översikt och ett diagram över ett objekts uppgifter kan båda vara konceptuella.
- **En främmande nyckel hör till den logiska nivån och står inte som uppgift i informationsobjektet.** Utbetalning hänvisar till Bankkonto, och kontonumret är en uppgift i Bankkonto.
- **Att rita översikten och ett områdes diagram ur lagret är programmets arbete.** Katalogen säger bara vad diagrammen visar.

## Övervägda alternativ

- **Tre fasta nivåer: område, grupp och objekt.** Föreningsinformation skulle behöva en påhittad grupp för att fylla mellannivån. Den centrala entiteten skiljer inte heller gruppen från området, eftersom Informationsområde (`C-198`) redan säger att en stark central entitet motiverar ett område. Avvisat.
- **Informationssamling som ord för helheten.** Katalogen har redan informationsvyn, och två ord för samma sak läses som två saker. Avvisat.
- **Fyra arkitekturvyer, en per modell.** En beskrivning har en vy per perspektiv. Avvisat.
- **En markering i lagret för det centrala objektet.** Diagrammet behöver den inte, eftersom linjen mellan ramarna räknas fram ur relationerna mellan objekten. Avvisat.
- **Ett begrepp för läsaren, efter ISO 42010:s stakeholder.** I standardens modell hör intressenten och frågan till synvinkeln, som i katalogen är Arkitekturperspektiv (`C-036`), inte till den enskilda bilden. Avvisat.
- **Den främmande nyckeln som uppgift i informationsobjektet.** Nyckeln kommer först när någon utformar en databas. Avvisat.

## Konsekvenser

- Anmärkningen i Informationsperspektiv (`C-066`) har sex nya stycken om diagrammen, helheten och detaljeringsgraden. Texten är skriven av AI och inte granskad.
- Informationsområde (`C-198`) och Informationsobjekt (`C-060`) är inte ändrade.
- Exemplet i #37, med grupperna Ansökan, Beslut och Utbetalning i Bidragsinformation, skrivs inte in. Det stämmer inte med exempelmyndighetens områden.
- Att programmet ritar översikten och ett områdes diagram är ärende #1739 i `nickdin/interlingua`.
