# Applikationen använder plattformen eller noden den körs på, när ingen tekniktjänst är namngiven

Beslutat av Nicklas 7 december 2026, i grillningen av #283, när lagret bara kunde visa var en applikation körs genom en namngiven Tekniktjänst (`C-129`).

## Sammanhang

[[0098-applikationstjansten-realiseras-av-applikationen-tekniktjansten-av-plattformen-eller-noden-och-verksamhetens-arbete-anvander-applikationstjansten|Beslut 98]] gav Applikation (`C-071`) relationen använder (`C-095`) till Tekniktjänst (`C-129`), som realiseras av Plattform (`C-072`) eller Nod (`C-079`). Ekonomisystemet hos Myndigheten för föreningsstöd körs på den gemensamma plattformen i datahallen, och ingen har namngett någon tekniktjänst för det. Myndigheten hade fått hitta på en tjänst för att visa var systemet körs.

## Beslut

- **Applikation (`C-071`) använder (`C-095`) Plattform (`C-072`) och Nod (`C-079`).** Ekonomisystemet använder plattformen i datahallen. Relationerna är frivilliga och gäller många mot många.
- **använder (`C-095`) skiljer inte på att köras på plattformen och att bara nyttja den.** Anta att Föreningsportalen körs hos leverantören men sparar sina bilagor på myndighetens plattform. Stannar plattformen drabbas både portalen och Ekonomisystemet. Läggs datahallen ned måste bara Ekonomisystemet flytta. Den som vill visa den skillnaden namnger tekniktjänsterna, till exempel Applikationsdrift och Databaslagring.
- **Relationen börjar i applikationen.** Artefakt (`C-081`) och Systemprogramvara (`C-087`) får ingen relation till plattformen eller noden. Myndigheten visar var Ekonomisystemet körs utan att rita installationspaketet eller databasprodukten.
- **Relationen går bara till plattform och nod.** Styr- och övervakningssystemet hos Brinkstadsbostäder körs lokalt i varje undercentral. Undercentralen är Utrustning (`C-090`), och datorn i den är en nod. Systemet använder noden i varje undercentral.
- **Samma par ritas på ett sätt: mot tekniktjänsten när den är namngiven, annars direkt.** Det är regeln från beslut 98. Föreningsregistret använder Databaslagring och får ingen egen relation till plattformen. Programmet håller inte regeln, den som ritar gör det.

## Övervägda alternativ

- **En ny relationstyp, körs på.** Skillnaden mellan att köras på plattformen och att nyttja den hade synts utan namngivna tjänster. Men den som ritar hade fått välja mellan två ord varje gång, och typen hade behövt en definition och mappningar. Avvisat.
- **tilldelas (`C-096`) från plattformen till applikationen.** Definitionen gäller den som utför ett beteende eller fyller en roll, och en applikation är inget av dem. Avvisat.
- **Relationen börjar i Artefakt (`C-081`) och Systemprogramvara (`C-087`).** Installationspaketet för varje system hade behövt ritas först. Avvisat.
- **Relationen börjar också i Systemprogramvara (`C-087`).** Inget av exemplen använder den. Avvisat för nu.
- **Relationen går också till Enhet (`C-080`) och Utrustning (`C-090`).** Samma dator hade kunnat ritas på flera sätt. Avvisat.
- **Alltid en direkt relation till plattformen, också när tekniktjänsten är namngiven.** Samma koppling hade stått på två ställen, och båda hade behövt ändras vid en flytt. Avvisat.

## Konsekvenser

- Två nya relationer: Applikation (`C-071`) använder Plattform (`C-072`) och Nod (`C-079`).
- Nod (`C-079`) har fått en anmärkning. Anmärkningarna i Applikation (`C-071`), Plattform (`C-072`) och Tekniktjänst (`C-129`) är ändrade. Ingen definition, mappning eller ritning är ändrad.
- Den som vill se allt som drabbas om plattformen stannar läser två vägar: direkt till plattformen och genom dess tekniktjänster.
- #283 stängs.
