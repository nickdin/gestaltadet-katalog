# Informationsområdet är en egen elementtyp, en gruppering utan förekomster, och varje informationsobjekt ligger direkt i exakt ett område

*[[0124-detaljeringsgrad-heter-abstraktionsgrad-och-lopande-text-skriver-adjektivet-ensamt-eller-hela-ordet|Beslut 124]] byter en term. Detaljeringsgrad (`C-038`) heter Abstraktionsgrad, och det här beslutet skriver det gamla ordet.*

Beslutat av Nicklas 5 december 2026, i grillningen av #67, när fem fynd om Informationsområde (`C-198`) ledde till att området inte längre är ett Informationsobjekt (`C-060`).

## Sammanhang

[[0030-informationsomradet-ar-ett-begrepp-utan-elementtyp-ett-informationsobjekt-som-bestar-av-sina-objekt-varje-objekt-har-ett-hem-och-nivan-far-vara-grov|Beslut 30]] gjorde Informationsområde (`C-198`) till ett begrepp utan elementtyp. Området registrerades som ett Informationsobjekt (`C-060`) som består av (`C-062`) de informationsobjekt det samlar, och relationen visade att det var ett område. [[0018-uppgift-sammanstallning-och-behandling-ar-begrepp-inte-elementtyper|Beslut 18]] och [[0019-malet-forblir-styrmedel-och-ritas-som-styrmedelselement-portfolj-ar-en-elementtyp|beslut 19]] hade avvisat detaljeringsgrad som skäl för en egen typ, och beslut 30 avvisade en elementtyp för området med hänvisning till dem. [[0071-ett-informationsomrade-delas-nar-dess-formaga-delas-hemmet-ligger-da-alltid-i-en-del-och-beslutet-om-bidrag-skapas-i-bedomningen|Beslut 71]] sa när ett område delas och lät området förfinas genom att nya objekt läggs under det.

Fem fynd i #67 gällde de texterna: F59 och F61 till F64. Utfallet av grillningen står i en kommentar i #67.

Underlaget inför grillningen är `docs/research/sammanstallning-eget-objekt-eller-form.md`. [[0100-sammanstallningen-ar-en-representation-inget-informationsobjekt-strukturen-ar-informationsagarens-och-listan-linjechefens|Beslut 100]] bär den del av utfallet som gäller Sammanställning (`C-162`).

## Beslut

- **Informationsområde (`C-198`) är inget informationsobjekt.** Det är en gruppering, och området har inga förekomster. Hos Brinkstadsbostäder går det att peka på en Lägenhet och en Hyresgäst. Ingen kan peka på "en Fastighetsinformation".
- **Definitionen är "gruppering av informationsobjekt som hör ihop och vars förekomster skapas i samma verksamhetsförmåga".** Informationsobjekt (`C-060`) är inte längre överordnat begrepp.
- **Informationsområde är en egen elementtyp i informationsperspektivet.** Skälet är inte detaljeringsgrad utan att området är ett annat slags sak. Området gör något eget: det bär ägaren, raden i klassningsförteckningen och hemmet i förmågan.
- **Ett område består av (`C-062`) sina informationsobjekt och får bestå av områden.** Informationsägaren (`C-167`) ansvarar för (`C-208`) området, och en Lösning (`C-055`) aggregerar (`C-100`) det. Området ritas som en ram runt sina informationsobjekt.
- **Regeln lyder: "Varje informationsobjekt ligger direkt i exakt ett område. Ett område får ligga i ett annat område, högst ett."** Lägenhet ligger så direkt i ett område, och det området får i sin tur ligga i ett annat.
- **Ett område får stå utan informationsobjekt.** Dag ett kan Fastighetsinformation stå utan informationsobjekt, med teknisk chef som ägare och en rad i klassningsförteckningen. Byggnad och Lägenhet läggs in när de skiljs ut. Modellen får lika gärna börja med ett informationsobjekt.
- **Meningen om att området får en representation går.** Området är inget informationsobjekt, så frågan uppstår inte.
- **Informationsområde (`C-198`) och Verksamhetsförmåga (`C-069`) säger: "I lagret ritas ingen relation mellan förmågan och informationen."** Begreppsrelationen att Informationsområde hör hemma i Verksamhetsförmåga (`C-069`) står kvar. Hemmet läses i lagret genom beteendet som skapar (`C-223`) objektet och lösningen beteendet ligger i.
- **Objekten i ett område skapas i samma förmåga och har oftast samma ägare.** Ett objekt med en annan ägare är tillåtet och ett tecken på att gränsen bör prövas. Orden "ägs tillsammans" går.
- **Området känns igen på sin elementtyp.** Mellan två informationsobjekt används består av (`C-062`) som i en vanlig informationsmodell, och relationen är inte längre ett tecken på ett område.

## Konsekvenser

- Informationsområde (`C-198`) har ny definition och är en elementtyp. Informationsperspektiv (`C-066`) täcker typen. En ram av typen läses som består av (`C-062`).
- Anmärkningarna är ändrade i Informationsområde (`C-198`), Informationsobjekt (`C-060`), Verksamhetsförmåga (`C-069`) och Informationsägare (`C-167`).
- Mappningstabellerna för ArchiMate, ARIS och UML säger att den nya typen är omappad tills den är läst mot källan.
- Beslut 18, 19, 30 och 71 har fått var sin not om det som inte gäller längre.
- Ett prov i en kopia av katalogen visade att interlingua tar emot typen. Programmet skrev ett område som består av ett informationsobjekt och av ett område, en informationsägare som ansvarar för området och en lösning som aggregerar det. `render svg` ritade området som en ram runt sina informationsobjekt.
- Samma prov visade två saker programmet inte gör. `check` säger inte ifrån när ett informationsobjekt ligger i två områden, eller när ett område ligger i två. Ägaren till ett område härleds inte heller till objekten: den läses genom att följa relationerna. Det läggs som ett ärende i `nickdin/interlingua`.
- Exempelfilerna och ritningarna är inte ändrade här.
- Ärende #37 utgick från att området är ett informationsobjekt, och det gäller inte längre.
