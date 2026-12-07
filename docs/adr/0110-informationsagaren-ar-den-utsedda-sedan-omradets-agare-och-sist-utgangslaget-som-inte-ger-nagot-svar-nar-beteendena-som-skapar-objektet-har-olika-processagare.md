# Informationsägaren är den utsedda, sedan områdets ägare och sist utgångsläget, som inte ger något svar när beteendena som skapar objektet har olika processägare

Beslutat av Nicklas 7 december 2026, i grillningen av #280, när länken till skapar (`C-223`) visade två fall där regeln om informationsägaren inte gav ett svar.

## Sammanhang

[[0035-processagaren-ar-en-roll-linjechefen-ett-begrepp-agandet-skrivs-med-ansvarar-for-typerna-ags-och-forekomsterna-svarar-linjen-for-och-styrobjekten-ags-genom-mandat|Beslut 35]] gav utgångsläget: informationsägaren är, om inget annat beslutats, processägaren för det beteende där objektets förekomster skapas. [[0097-beteendet-skapar-objektet-med-en-egen-relationstyp-och-atkomsten-foljer-av-den|Beslut 97]] gav lagret relationen skapar (`C-223`), och utgångsläget går sedan dess att läsa ur lagret. Ärende #280 skulle länka texterna i Informationsägare (`C-167`), Processägare (`C-206`) och Resursdata (`C-202`) till relationen.

Länken visade två fall utan svar. Det första: beslut 97 låter flera beteenden skapa samma objekt. Anta att handläggningarna Pröva en ansökan och Ompröva ett beslut hos Myndigheten för föreningsstöd båda skapar informationsobjektet Beslut om bidrag och har olika processägare. Utgångsläget pekar då på två. Det andra: [[0101-informationsomradet-ar-en-egen-elementtyp-en-gruppering-utan-forekomster-och-varje-informationsobjekt-ligger-direkt-i-exakt-ett-omrade|beslut 101]] säger att ägaren till ett Informationsområde (`C-198`) äger varje objekt i området som saknar egen ägare. Ingen text sa vilken av de två reglerna som går först.

## Beslut

- **Tre regler ger ett informationsobjekt dess ägare, i ordning.** Först gäller den som är utsedd för objektet, sedan ägaren till informationsområdet som objektet ligger i, sist utgångsläget. Redovisning ligger i Utbetalningsinformation. Anta att chefen för Bidragsenheten ansvarar för området, att chefen för Register- och tillsynsenheten är processägare för Granska en redovisning och att ingen är utsedd för Redovisning. Chefen för Bidragsenheten är då informationsägare. En ägare på området är ett sådant annat beslut som utgångsläget viker för.
- **Utgångsläget ger ett svar bara när alla beteenden som skapar objektet har samma processägare.** Har de olika processägare ger utgångsläget inget svar. Saknar också området ägare måste en informationsägare utses för objektet.
- **Skapas objektet i två lösningar med olika ägare svarar informationsägaren inför den som utsåg hen.** Anta att Pröva en ansökan och Ompröva ett beslut ligger i var sin lösning, och att generaldirektören har utsett chefen för Bidragsenheten till informationsägare för Beslut om bidrag. Hen svarar då inför generaldirektören, som har mandat över båda lösningsägarna. Skapas objektet i en enda lösning svarar informationsägaren som förut inför den lösningens ägare.
- **Texterna länkar till skapar (`C-223`).** Uttrycket det beteende där förekomsterna skapas står kvar, som [[0090-ett-informationsobjekts-hem-ar-informationsomradet-och-beteendet-dar-forekomsterna-skapas-har-inget-eget-ord|beslut 90]] säger, och en mening efter det säger att beteendet läses i lagret genom relationen. ansvarar för (`C-208`) får samma länk för lösningen där objektet skapas.
- **Ingen definition ändras.**

## Övervägda alternativ

- **Båda processägarna är informationsägare gemensamt.** Två ägare kan besluta olika klass på samma objekt. Avvisat.
- **Ägaren till det beteende som skapar flest eller de första förekomsterna.** Det går inte att läsa ur lagret, som ritar typer och inte förekomster. Avvisat.
- **Utgångsläget går före områdets ägare.** Utgångsläget säger redan att det gäller om inget annat beslutats, och att någon ansvarar för området är ett beslut. Avvisat.
- **Informationsägaren svarar inför var och en av de två lösningsägarna.** Två att svara inför kan kräva olika saker av samma klassning. Avvisat.

## Konsekvenser

- Anmärkningarna i Informationsägare (`C-167`), Processägare (`C-206`), Resursdata (`C-202`) och ansvarar för (`C-208`) länkar till skapar (`C-223`). Informationsägare (`C-167`) säger också ordningen och de två fallen.
- Beslut 35 och 90 har fått var sin not.
- Resursdata (`C-202`) säger att resursdata vanligen har en utsedd informationsägare, skild från processägaren. I exemplen har Företrädare och Hyresgäst samma person i båda rollerna. Om texten eller exemplen ska ändras har ett eget ärende.
- #280 stängs.
