# Detaljeringsgraden mäter hur mycket som lämnas öppet åt realiseringen, de tre värdena är egna begrepp, och kartan över Ta fram statistik är fysisk och hålls hel

*[[0124-detaljeringsgrad-heter-abstraktionsgrad-och-lopande-text-skriver-adjektivet-ensamt-eller-hela-ordet|Beslut 124]] byter termerna. Detaljeringsgrad (`C-038`) heter Abstraktionsgrad, och de tre värdena heter Konceptuell abstraktionsgrad (`C-236`), Logisk abstraktionsgrad (`C-237`) och Fysisk abstraktionsgrad (`C-238`). Det här beslutet skriver de gamla orden.*

Beslutat av Nicklas 10 december 2026, i grillningen av #364, eftersom ingen kunde sortera ett element som konceptuellt, logiskt eller fysiskt med det katalogen sa. Beslutet gäller på prov.

## Sammanhang

Detaljeringsgrad (`C-038`) hade bara sin definition: en egenskap som anger om en beskrivning eller ett element är konceptuell, logisk eller fysisk. Inget begrepp sa vad som skiljer de tre. Frågan kom upp när beskrivningen "Statistikframställningen, nuläge" hos Myndigheten för föreningsstöd behövde en grad (#257). Kartan över Ta fram statistik har få detaljer men namnger sina system, och den gick inte att sortera.

Programmet håller en regel: en beskrivning visar bara element av sin egen grad, och samma sak på en annan grad är ett annat element, bundet med realiseras av (`C-094`).

Ett första underlag sa att konceptuell är en övergripande beskrivning med få detaljer, logisk en som är oberoende av implementation och fysisk en som pekar ut implementationen. Det mätte två saker: mängden detaljer för konceptuell, och bindningen till en implementation för de två andra. Kartan blev då både konceptuell och fysisk.

## Beslut

- **Graden mäter hur mycket som lämnas öppet åt realiseringen.** Konceptuell säger vad något är eller gör. Logisk säger hur det är uppbyggt. Fysisk pekar ut det som realiserar det. Realiseringen får vara digital eller analog.
- **Grovhet är inte grad.** Lagringsytan Datalagret har samma grad med och utan sina kolumner.
- **De tre värdena är egna begrepp:** Konceptuell detaljeringsgrad (`C-236`), Logisk detaljeringsgrad (`C-237`) och Fysisk detaljeringsgrad (`C-238`). Definitionen av Detaljeringsgrad (`C-038`) står orörd.
- **Abstraktionsnivå är synonym till Detaljeringsgrad (`C-038`).** Ett namnbyte prövas i ett eget ärende.
- **Uppbyggt betyder vilka delar något har och hur delarna hänger ihop.** Ett samband mellan två element finns redan på konceptuell grad.
- **En Verksamhetsförmåga (`C-069`) är alltid konceptuell.** En Lösning (`C-055`) och dess komponenter är logiska eller fysiska. Ingen annan typ är låst till en grad. Typerna som definieras som fysiska, till exempel Anläggning (`C-091`), går att ta på, och det är en annan sak.
- **Ett element har en eller flera realiseringar på graden under.** Det gäller både från konceptuell till logisk och från logisk till fysisk.
- **Grad och förekomst är två olika saker.** Applikationen Fastighetssystemet hos bostadsbolaget är en enda utpekad sak, men förekomsterna är felanmälningarna i den.
- **Ett Informationsobjekt (`C-060`) får vara fysiskt.** Representationen (`C-085`) är dess form, inte dess realisering.
- **En beskrivning visar bara element av sin egen grad.** Ett element som är likadant på alla grader, som aktören Analysenheten eller funktionen Ta fram statistik, får graden hos beskrivningen det står i.
- **Kartan över Ta fram statistik hålls hel.** Beskrivningen "Statistikframställningen, nuläge" är fysisk, och alla femton element i kartan är fysiska. Lösningen kan också ha ett konceptuellt nuläge.

## Övervägda alternativ

- **Konceptuell betyder grov, med få detaljer.** Då mäter konceptuell något annat än logisk och fysisk, och en grov karta som namnger sina system går inte att sortera. Informationsperspektiv (`C-066`) säger också att stegen område, informationsobjekt och uppgift inte är detaljeringsgrader. Avvisat.
- **Förmågan är logisk.** Då finns ingen ruta kvar som är friare än förmågan, och konceptuell blir tom för verksamheten. Förmågan är också definierad som oberoende av hur. Avvisat.
- **Fysisk grad är förekomstnivån.** Det håller för applikationen och lagringsytan, som pekar ut en enda sak. Det håller inte för informationsobjektet och processen, där det enskilda ärendet är förekomsten, och inte för aktören, som är en enda utpekad enhet redan på konceptuell grad. Avvisat.
- **Informationsobjektet stannar vid konceptuell och logisk, och det fysiska är alltid representationen.** Då blandar varje karta som visar informationsobjekt bredvid namngivna system två grader. Avvisat.
- **Kartan delas i en konceptuell och en fysisk beskrivning.** Pilarna mellan beteende, informationsobjekt, representation och lagringsyta hamnar då mellan två beskrivningar, och ingen av dem får visa dem. Avvisat.
- **De tre betydelserna står i definitionen av Detaljeringsgrad (`C-038`).** En definition som bär tre betydelser blir tre meningar i en. Avvisat.
- **Begreppen heter bara konceptuell, logisk och fysisk.** Sju definitioner använder redan fysisk om det som går att ta på. Avvisat.
- **"Digitalt eller analogt" i den fysiska definitionen.** Orden sorterar ingenting. De står i anmärkningen. Avvisat.

## Konsekvenser

- Tre nya begrepp finns, `C-236`, `C-237` och `C-238`. Definitionerna är skrivna av AI och godkända 10 december 2026. Anmärkningarna och exemplen är skrivna av AI och inte granskade.
- Detaljeringsgrad (`C-038`) har fått synonymen Abstraktionsnivå, en anmärkning och ett exempel. Verksamhetsförmåga (`C-069`) har fått ett stycke om sin grad.
- Beslut 74 har fått en not: beskrivningar delar element bara inom samma grad.
- #225 kan gå vidare: beskrivningen är fysisk, och varje element i kartan registreras som fysiskt.
- Lagret får två element med samma namn när en konceptuell och en fysisk beskrivning visar samma aktör eller funktion. Om ett sådant element i stället ska få stå i beskrivningar av flera grader är en fråga i programmets ärendelista.
- Tre saker saknar fortfarande exempel i lagret: ett konceptuellt nuläge av Statistikframställningen, en beskrivning på logisk grad, och ett fysiskt informationsobjekt som går att skilja från sin representation.
