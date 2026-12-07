# Funktion håller något i skick i alla tre perspektiv, och modulen är applikationens insida

Beslutat av Nicklas 7 december 2026, i grillningen av #351, när Verksamhetsfunktion (`C-158`) hade fått skicket i sin definition och familjebegreppet Funktion (`C-077`) fortfarande sade gruppering.

## Sammanhang

[[0104-verksamhetsfunktionen-haller-nagot-i-skick-steget-ar-odelat-och-far-delas-och-processagaren-arvs-langs-aggregerar|Beslut 104]] gav Verksamhetsfunktion (`C-158`) definitionen "verksamhetsbeteende som håller något i ett önskat skick över tid och därför aldrig blir färdigt". Funktion (`C-077`) sade fortfarande "gruppering av det en aktör, en applikation eller en teknisk resurs gör, efter ett valt kriterium". Applikationsfunktion (`C-133`) och Teknikfunktion (`C-134`) sade att funktionen grupperar det en applikation eller en teknisk resurs gör. Arten sade alltså något annat än sin familj.

Grillningen gick två rundor (1 + 4 frågor). Fallet i första rundan var Ärendesystemet hos Myndigheten för föreningsstöd. Bevaka frister håller fristen i varje öppet ärende bevakad och blir aldrig färdig. Diarieföra en inkommen handling börjar när handlingen kommer in och slutar med en diariepost. Med gruppering går de två inte att skilja åt. Med skicket är den första en funktion och den andra en process.

## Beslut

- **Funktion (`C-077`) får en ny definition:** "beteende som håller något i ett önskat skick över tid och därför aldrig blir färdigt". Skicket gäller alla tre perspektiv.
- **De tre typerna säger bara vem som utför.** Verksamhetsfunktion (`C-158`) är "funktion som aktörer i verksamheten utför". Applikationsfunktion (`C-133`) är "funktion som en applikation utför". Teknikfunktion (`C-134`) är "funktion som en teknisk resurs utför". Familjen är byggd som Process (`C-070`) med sina tre typer. Skicket står på ett ställe.
- **Regeln om resultat gäller i alla tre perspektiv.** Det som lämnar ett resultat varje gång det utförs är en process, också när det återkommer utan slut. Plattformen i myndighetens datahall tar en säkerhetskopia varje natt. Ta nattlig säkerhetskopia är en Teknikprocess (`C-132`). Teknikfunktionen är Hålla data återställbara, och den rymmer processen med aggregerar (`C-100`).
- **Två applikationer som håller samma sak i skick överlappar.** Föreningsregistret håller uppgifterna om föreningar aktuella. Håller Ärendesystemet en egen kopia av Förening aktuell överlappar de två.
- **En modul är applikationens insida, tills vidare.** Fastighetssystemets moduler Hyra, Marknad och Teknisk förvaltning hos Brinkstadsbostäder håller inget i skick och är inga applikationsfunktioner. De är delar av Applikation (`C-071`), sorterade efter ämne, och står inte i lagret. Beslutet gäller just nu och får ändras när katalogen har prövats mer på applikationer och teknik.
- **Namnregeln gäller hela familjen.** En funktion namnges med ett verb i infinitiv följt av objektet, som Bevaka frister.

## Övervägda alternativ

- **Familjen står kvar som gruppering, och verksamhetsfunktionen är den gruppering där kriteriet är skicket.** Då betyder ordet funktion två saker i katalogen, och familjens definition räcker inte för att sortera med: vilken gruppering som helst duger som funktion. Avvisat.
- **Familjen delas, så att Verksamhetsfunktion (`C-158`) lämnar Funktion (`C-077`).** Då täcker familjen bara applikationer och teknik, och samma ord har två betydelser sida vid sida. Avvisat.
- **Skicket utskrivet i alla fyra definitionerna.** Då står samma mening på fyra ställen, och en ändring ska göras fyra gånger. Avvisat.
- **Modulen som egen applikation, så att fastighetssystemet består av fem applikationer.** Då kan en lösning peka på just en modul. Men modulerna har inget eget gränssnitt mot omvärlden och kan inte bytas var för sig. Inte valt nu.
- **Säkerhetskopieringen själv som teknikfunktion**, för att den i dagligt tal går löpande. Varje körning lämnar en kopia, så den är en process. Avvisat.

## Konsekvenser

- Definitionerna i `C-077`, `C-133`, `C-134` och `C-158` är ändrade. `C-158` säger detsamma som efter beslut 104, nu genom sin familj. Anmärkningarna i `C-077`, `C-133` och `C-134` är omskrivna.
- Exempelfilen om Myndigheten för föreningsstöd säger att Ärendesystemet diarieför inkommande handlingar och bevakar frister, och att plattformen tar en säkerhetskopia varje natt. Exempelfilen om Brinkstadsbostäder hämtar applikationsfunktionen ur Bevaka förbrukningen, inte ur modulerna.
- `mapping/archimate.yaml`: raderna Application Function och Technology Function är märkta tveksamma, som Business Function redan var. ArchiMate 3.2 säger att en applikationsfunktion är automatiserat beteende som en applikationskomponent utför, och att en teknikfunktion är en samling teknikbeteende. Katalogen säger vad funktionen håller i skick. Skälet på de tre raderna om Interaction följer nu Interaktion (`C-083`) efter beslut 104.
- Beslut 15 och 104 får en not som pekar hit.
