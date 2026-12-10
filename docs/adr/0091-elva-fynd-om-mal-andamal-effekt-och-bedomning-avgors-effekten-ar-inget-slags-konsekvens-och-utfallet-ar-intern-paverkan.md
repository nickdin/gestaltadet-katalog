# Elva fynd om mål, ändamål, effekt och bedömning avgörs: effekten är inget slags konsekvens, och utfallet är intern påverkan

*[[0124-detaljeringsgrad-heter-abstraktionsgrad-och-lopande-text-skriver-adjektivet-ensamt-eller-hela-ordet|Beslut 124]] byter en term. Detaljeringsgrad (`C-038`) heter Abstraktionsgrad, och det här beslutet skriver det gamla ordet.*

Beslutat av Nicklas 4 december 2026, när granskningen i #43 hade hittat elva ställen där texterna om mål, ändamål, effekt och bedömning sade emot varandra eller emot begreppens relationer.

*En lösnings ändamål får härledas också ur ändamål hos det som domänen ingår i, och relationen härleds ur från Ändamål (`C-022`) till sig självt har fått sina gränser ([[0106-andamal-harleds-bara-ur-andamal-hogre-upp-far-hoppa-over-led-och-har-alltid-minst-ett-ursprung|beslut 106]]).*

## Sammanhang

Ärende #63 samlade tolv fynd ur granskningen. Ett av dem, att Princip (`C-018`) saknade relation till Konsekvens (`C-023`), avgjordes redan i [[0038-styrobjektet-tjanar-andamalet-kravet-arver-sitt-ursprung-fran-regeln-principen-anger-sina-konsekvenser-och-ritningarna-far-visa-arvda-relationer|beslut 38]]. Samma beslut lät frågan om Effekt (`C-024`) är ett slags Konsekvens vänta hit.

Fynden var av tre slag.

- Ett ord användes i två betydelser. Detaljeringsgrad betydde både fältet Detaljeringsgrad (`C-038`) och hur preciserat ett mål är.
- En text sade ett ord och relationerna ett annat. Ändamålet uttolkas ur enligt relationerna och härleds ur enligt texten. Bedömningen prövar mot enligt relationerna och påverkar enligt texten.
- En definition var smalare än det texten lade under begreppet. Det gällde Effekt (`C-024`), Bedömning (`C-185`) och Behandlingsändamål (`C-163`).

Dataskyddsförordningens artiklar 4.7, 5.1 b och 6.3 lästes i Integritetsskyddsmyndighetens fulltext, som inte är den officiella versionen.

## Beslut

- **Detaljeringsgrad betyder bara fältet.** Ett mål har ingen Detaljeringsgrad (`C-038`). Skillnaden mellan vision, verksamhetsmål och effektmål är hur preciserat målet är. "Stödet ska nå hela föreningslivet" och "Nio av tio ansökningar är beslutade inom fyra månader" är varken konceptuella, logiska eller fysiska.
- **Ändamålet följer uppdraget hos organisationen och verksamhetsdomänen.** En Lösning (`C-055`) har inget Uppdrag (`C-149`). Lösningens ändamål härleds ur ändamålen hos den domän lösningen hör hemma i och lever så länge lösningen finns.
- **Mål (`C-017`) härleds ur Ändamål (`C-022`).** Relationen står bredvid gör prövbart. Den ena säger var målet kommer ifrån, den andra vad målet gör för ändamålet.
- **Uttolkas ur är begreppets ord, härleds ur (`C-064`) lagrets relationstyp.** Ändamål (`C-022`) uttolkas ur en påverkan eller en Bärare (`C-016`), som myndighetens instruktion. Lagret skriver det med härleds ur. Det är samma lösning som beslut 38 gav bär och aggregerar.
- **Prövar mot är begreppets ord, påverkar (`C-102`) lagrets relationstyp.** Bedömning (`C-185`) prövar mot Ändamål (`C-022`), Mål (`C-017`) och Styrmedel (`C-015`). Bedömningen ändrar inte det den prövar mot.
- **Ett utfall är Intern påverkan (`C-030`).** Bedömningen av utfallet mot målet gäller därmed en påverkan, och Bedömnings definition står kvar. Att sju av tio ansökningar beslutades inom fyra månader är ett förhållande inne i organisationen, sagt utan värdeord.
- **Effekt (`C-024`) får en ny definition:** "verkan hos verksamheten eller styrobjektet som följer av ett val eller en förändring". Den gamla täckte bara det som följer av ett val i en princips riktning, inte den effekt ett Initiativ (`C-012`) åstadkommer.
- **Effekt är inget slags Konsekvens (`C-023`).** Konsekvensen är det principen anger, och den uttrycks som krav, regel eller effekt. En effekt av en förändring som ingen princip anger är ingen konsekvens. Sambandet uttrycks som står kvar.
- **Verksamhetsförändring (`C-172`) är ett slags Effekt (`C-024`).** Effekt är dess överordnade begrepp, och det lösa sambandet är en tas bort. Definitionen står kvar.
- **Behandlingsändamål (`C-163`) får en ny definition:** "särskilt och uttryckligt angivet syfte med en behandling av personuppgifter". Definitionen säger inte längre vem som bestämt syftet. Den personuppgiftsansvarige bestämmer det per behandling, och där en författning bestämmer det gäller författningens.

## Övervägda alternativ

- **Effekt som ett slags Konsekvens.** Den gamla definitionen började med ordet konsekvens. Men då ryms inte den effekt ett initiativ åstadkommer, och beslut 38 avvisade redan krav och regel som slag av konsekvens. Avvisat.
- **Härleds ur som egen relation från Ändamål till Påverkan och Bärare, bredvid uttolkas ur.** Två relationer hade sagt samma sak på två nivåer. Avvisat.
- **Påverkar som ordet för vad bedömningen gör med målet.** Bedömningen säger hur det går för målet men ändrar det inte. Avvisat som begreppets ord; det står kvar som lagrets relationstyp.
- **En vidare definition av Bedömning, som också nämner utfallet.** Utfallet är redan en påverkan. Avvisat.

## Konsekvenser

- Nya definitioner: Effekt (`C-024`) och Behandlingsändamål (`C-163`).
- Nya relationer: Mål (`C-017`) härleds ur Ändamål (`C-022`); Ändamål uttolkas ur Bärare (`C-016`); Bedömning (`C-185`) prövar mot Ändamål och Styrmedel (`C-015`); Verksamhetsförändring (`C-172`) har Effekt (`C-024`) som överordnat begrepp. Borttagen: Verksamhetsförändring är en Effekt, som löst samband.
- Anmärkningarna är ändrade i Mål (`C-017`), Ändamål (`C-022`), Effekt (`C-024`), Intern påverkan (`C-030`), Behandlingsändamål (`C-163`) och Bedömning (`C-185`). Effekt har fått ett exempel till.
- Beslut 19 har fått en not om ordet detaljeringsgrad och om Verksamhetsförändring.
- Inget exempel i `docs/exempel/` är ändrat.
