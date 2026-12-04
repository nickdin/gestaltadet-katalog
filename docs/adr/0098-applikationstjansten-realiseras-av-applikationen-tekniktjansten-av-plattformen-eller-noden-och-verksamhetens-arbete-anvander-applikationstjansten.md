# Applikationstjänsten realiseras av applikationen, tekniktjänsten av plattformen eller noden, och verksamhetens arbete använder applikationstjänsten

Beslutat av Nicklas 5 december 2026, när Applikationstjänst (`C-128`) och Tekniktjänst (`C-129`) efter beslut 96 inte hade någon relation i lagret.

## Sammanhang

[[0096-verksamhetstjansten-realiseras-av-verksamhetsbeteendet-inte-av-applikationstjansten-och-produkten-har-ingen-egen-realisering|Beslut 96]] sa att registerenhetens arbete realiserar verksamhetstjänsten Tillhandahålla registeruppgifter och använder applikationstjänsten Slå upp förening. Ingen relation bar det. En läsare som öppnade Slå upp förening såg varken applikationen som ger tjänsten eller arbetet som använder den. Applikation (`C-071`) hade inga relationer alls. Ärende #278 frågade vilka relationer applikationstjänsten ska ha och om samma svar gäller tekniktjänsten.

[[0022-aktivitet-och-beslutslogik-ar-elementtyper-bpmn-cmmn-och-dmn-tas-in-som-bestandsdelar-i-beteendet-med-egna-mappningstabeller|Beslut 22]] sa samtidigt att ett steg som en applikation utför åt verksamheten realiseras av en applikationstjänst. Samma koppling hade då fått två ord: steget realiseras av tjänsten, och hela arbetet använder den.

## Beslut

- **Applikationstjänst (`C-128`) realiseras av (`C-094`) Applikation (`C-071`).** Hos Myndigheten för föreningsstöd realiserar Föreningsregistret applikationstjänsten Slå upp förening. Applikationsbeteende (`C-179`) får ingen relation till tjänsten: sökfunktionen inuti registret är applikationens insida.
- **En applikationstjänst har högst en applikation bakom sig och får stå utan.** Anta att både Föreningsregistret och datalagret kan svara på om en förening finns. Det är två tjänster, en per applikation, och då syns det att de överlappar. Föreningsregistret hämtar folkbokföringsuppgifter från Skatteverket. Myndigheten känner tjänsten Hämta folkbokföringsuppgifter, inte systemet bakom den, och tjänsten står utan applikation.
- **Verksamhetsbeteende (`C-157`) använder (`C-095`) Applikationstjänst (`C-128`).** Registerenhetens arbete och handläggningen Pröva en ansökan använder Slå upp förening. Relationen är frivillig och gäller många mot många.
- **Verksamhetsaktivitet (`C-175`) använder Applikationstjänst (`C-128`), och realiseras inte av den.** I Pröva en ansökan använder steget Räkna ut bidraget applikationstjänsten Beräkna verksamhetsbidrag, som Beräkningstjänsten ger. Ingen handläggare gör något i steget. Det syns på att ingen roll tilldelas (`C-096`) steget. Steget är ändå verksamhetens arbete. Ledet i beslut 22 om att steget realiseras av applikationstjänsten gäller inte längre.
- **Beteendet och steget får också använda Applikation (`C-071`) direkt.** Hos Brinkstadsbostäder använder processen Åtgärda en felanmälan fastighetssystemet, och ingen har namngett någon applikationstjänst där. Samma par ritas på ett sätt: mot tjänsten när den är namngiven, annars mot applikationen. Programmet håller inte den regeln, den som ritar gör det.
- **Applikation (`C-071`) använder Applikationstjänst (`C-128`) och Applikation (`C-071`).** Ärendesystemet använder Beräkna verksamhetsbidrag. Fastighetssystemet använder Ekonomisystemet när det skickar verifikationer dit. Regeln om ett sätt per par gäller också här.
- **Beslutslogik (`C-178`) realiseras av Applikationstjänst (`C-128`).** Regeln för hur verksamhetsbidraget räknas ut är en beslutslogik, och Beräkna verksamhetsbidrag kör den. En regel är inget arbete, och tjänsten gör regeln körbar. Det ledet i beslut 22 står kvar och har fått en relation.
- **Tekniktjänst (`C-129`) realiseras av Plattform (`C-072`) eller Nod (`C-079`).** Den gemensamma plattformen i datahallen realiserar Databaslagring. Leverantörens driftmiljö är en nod och realiserar Webbhotell. En tekniktjänst har högst en plattform eller nod bakom sig och får stå utan.
- **Applikation (`C-071`) använder Tekniktjänst (`C-129`).** Föreningsregistret använder Databaslagring. Verksamhetsbeteende (`C-157`) får ingen relation till tekniktjänsten: en handläggare möter tekniken genom en applikation.
- **Användningsfallet i UML med en applikation som subjekt läses om.** Namnet är tjänsten, och subjektet är applikationen som realiserar den. Händelseflödet är applikationens insida och ritas inte.
- **Ingen ritning ändras.**

## Övervägda alternativ

- **Båda orden för steget: ett helt automatiskt steg realiseras av applikationstjänsten, ett steg med en människa använder den.** Den som ritar hade fått avgöra för varje steg var gränsen går. Avvisat.
- **Två relationer från applikationstjänsten, till Applikation (`C-071`) och till Applikationsbeteende (`C-179`).** Läsaren hade nått samma sak på två vägar, som beslut 96 avvisade för produkten. Avvisat.
- **En relation från applikationstjänsten till Applikationsbeteende (`C-179`), som spegelbild av beslut 96.** Den som inte ritat applikationens funktioner hade inte sett någon applikation bakom tjänsten. Avvisat.
- **Ingen direkt relation till applikationen, vägen går alltid genom en applikationstjänst.** De flesta kartor har processer och system men inga applikationstjänster, och bolaget hade fått hitta på en tjänst för att visa att processen behöver systemet. Avvisat.
- **Flera applikationer bakom samma applikationstjänst.** Definitionen säger en applikation, och två applikationer som ger samma sak är ett överlapp som ska synas. Avvisat.
- **Tekniktjänsten realiseras av fler tekniska resurser**, också av Enhet (`C-080`), Systemprogramvara (`C-087`), Utrustning (`C-090`) och Anläggning (`C-091`). Exempelorganisationerna har inga fall för dem. Avvisat för nu.

## Konsekvenser

- Elva nya relationer: Verksamhetsbeteende (`C-157`) och Verksamhetsaktivitet (`C-175`) använder Applikationstjänst (`C-128`) och Applikation (`C-071`). Applikation (`C-071`) använder Applikationstjänst (`C-128`), Applikation (`C-071`) och Tekniktjänst (`C-129`). Applikationstjänst (`C-128`) realiseras av Applikation (`C-071`). Tekniktjänst (`C-129`) realiseras av Plattform (`C-072`) och Nod (`C-079`). Beslutslogik (`C-178`) realiseras av Applikationstjänst (`C-128`).
- Anmärkningarna är nya i Applikationstjänst (`C-128`) och Tekniktjänst (`C-129`) och ändrade i Applikation (`C-071`), Aktivitet (`C-126`), Verksamhetsbeteende (`C-157`), Verksamhetsaktivitet (`C-175`) och Applikationsaktivitet (`C-176`). Motsvarigheten om användningsfall är ändrad i Applikationstjänst (`C-128`). Ingen definition är ändrad.
- Kommentarerna om Service Task i `mapping/bpmn.yaml` och om UseCase i `mapping/uml.yaml` är ändrade. Inga rader i tabellerna är ändrade.
- Applikationsgränssnitt (`C-139`) och de två andra gränssnitten har fortfarande inga relationer. Den frågan har ett eget ärende.
- Ingen relation säger att en applikation körs på en plattform eller nod utan att en tekniktjänst är namngiven. Den frågan har ett eget ärende.
- #278 stängs.
