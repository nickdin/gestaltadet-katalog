# Nio fynd om ansvar, mandat, ram och ägande avgörs: arkitekturansvaret är inget mandat, och ramen är ett styrmedel om resurser

Beslutat av Nicklas 4 december 2026, när granskningen i #43 hade hittat tolv ställen där texterna om forum, mandat, ansvar, ram och ägarrollerna sade emot varandra eller emot begreppens relationer.

## Sammanhang

Ärende #65 samlade tolv fynd ur granskningen. Fynden skrevs före beslut 50, 57 och 87, och tre av dem var redan avgjorda när grillningen började:

- Processägare (`C-206`) säger inte längre att lösningsägaren äger allt i lösningen. Lösningsägaren svarar utåt och uppåt för hela utformningen, och processägaren svarar inför lösningsägaren ([[0050-ett-beslut-fattas-av-den-som-har-bade-ram-och-mandat-ett-forum-beslutar-aldrig-aspekten-avgor-inga-enskilda-fall-och-domanens-agare-satter-losningens-ram|beslut 50]] och [[0057-en-agarroll-svarar-infor-en-losnings-agare-ordet-ytterst-stryks-ur-tre-definitioner-och-klassen-ar-densamma-i-varje-beteende|57]]).
- Exemplet i Mandat (`C-189`) som gav arkitekturrådet ett mandat fanns inte längre.
- Forum (`C-156`) beslutar aldrig (beslut 50), och Objektstyrning (`C-048`) har utgått.

Nio fynd återstod. De gällde samma sak från olika håll: texterna använde orden mandat, ansvar och äga om saker som begreppens definitioner inte rymde.

## Beslut

- **En referensarkitektur fastställs av den som har mandatet, inte av ett forum.** Arkitekturrådet hos Myndigheten för föreningsstöd går igenom en referensarkitektur för dataprodukter och ger sitt råd. Valen gäller först när den som har mandatet har fastställt den. Referensarkitektur (`C-041`) sade att ett forum antar den.
- **Arkitekturansvaret är inget mandat.** IT-chefen hos Brinkstadsbostäder bär arkitekturansvaret åt vd och skriver bedömningen om Felanmälan. Vd beslutar. Mandat (`C-189`) sade att mandatet för arkitekturen är ett arkitekturansvar. Den meningen är struken.
- **Mandat (`C-189`) utövas genom Styrmedel (`C-015`).** Relationen pekade på Styrbeslut (`C-019`), som gäller en enskild fråga. Ekonomichefen hos myndigheten fastställer ekonomiregler för hela myndigheten. Det är en regel och inget styrbeslut, och ekonomichefen utövar ändå sitt mandat.
- **En roll bär arkitekturansvaret.** Ett team eller en befattning fyller rollen ([[0087-befattning-ar-det-en-person-ar-anstalld-som-och-ett-slag-av-aktor-rollen-bar-mandat-och-ansvar-befattningen-fyller-rollen-och-tilldelas-galler-ocksa-nar-en-aktor-fyller-en-roll|beslut 87]]). Hos Brinkstadsbostäder fyller IT-chefen den, och bolaget har inget team.
- **Arkitekturansvaret ger inget ägarskap.** Den som bär det tar fram vyerna och bereder principerna. Den som fastställer en beskrivning eller en princip äger den, som Roll (`C-074`) redan säger. Teknisk chef fastställer målarkitekturen för Felanmälan som lösningsägare och äger den.
- **Arkitekturansvar (`C-117`) får en ny definition:** ansvar för att arkitekturbeskrivningarna av ett eller flera arkitekturobjekt tas fram ur ett eller flera perspektiv och är riktiga och sammanhängande. Ordet arkitekturbeskrivning rymmer nuläget, förslagen till målläge och målarkitekturen. Till ansvaret hör alltså att ta fram förslag till målarkitektur, utformade enligt principerna. Myndigheten har två förslag för Ansökningshandläggningen. Den som bär arkitekturansvaret svarar för att förslagen finns, följer principerna och hänger ihop med resten. Generaldirektören svarar för valet.
- **Arkitekturansvaret gäller utan beställning.** Håller nuläget inte mot principerna eller målen ska den som bär ansvaret säga det och föreslå ett målläge.
- **Ansvar (`C-209`) får två led till i definitionen:** skyldighet för en roll att svara för ett styrobjekts utfall, för ett arkitekturelement, för förekomsterna av det eller för arkitekturbeskrivningarna av ett arkitekturobjekt, och att stå till svars för det. Kontorschefen svarar för att felanmälan från hyresgästen i Åbrinken blir åtgärdad. Det är en förekomst. IT-chefen svarar för vyn över Felanmälan. Det är en beskrivning. Den gamla definitionen rymde ingetdera.
- **En verksamhetsdomän ligger direkt i exakt en: verksamheten eller en annan verksamhetsdomän.** Genom den ingår varje domän i verksamheten. Åbrinkens områdeskontor ligger efter flytten direkt i Teknik och ingår genom Teknik i bolaget. Relationerna i Verksamhetsdomän (`C-008`) står kvar.
- **Ram (`C-210`) får en ny definition:** styrmedel som anger vilka resurser ett styrobjekt får förbruka under en planeringsperiod. Årsramen för Felanmälan är raden i budgeten som säger vad teknisk chef får förbruka. Pengarna och bovärdarna är resurserna. Ramen gäller fortfarande bara resurser, aldrig tid, omfattning eller nytta ([[0046-portfoljen-och-initiativet-har-var-sin-agare-produkten-har-ingen-ramen-ar-bara-resurserna-och-initiativets-agare-beslutar-om-arbetet|beslut 46]]).
- **Systemägaren har inget mandat över applikationen.** Applikationen är inget styrobjekt. Systemägare är vardagens ord för den som ansvarar för en applikation inför ägaren till lösningen där applikationen är en komponent. Fastighetssystemet hos Brinkstadsbostäder är en komponent i Felanmälan och Hyra. Den som kallas systemägare svarar inför teknisk chef i det som gäller Felanmälan och inför uthyrningschefen i det som gäller Hyra. Är de två oense avgör vd. Ordet är fortfarande inget begrepp, och inget ritas i lagret.
- **Ordet systemägare står kvar i Lösning (`C-055`).** Meningen säger nu att systemägaren ansvarar för applikationen, inte för lösningen.
- **Lösningsägaren beslutar om hur delarna ska fungera ihop.** Exemplet i Ansvar (`C-209`) sade att lösningsägaren för Felanmälan beslutar om informationen. Informationsobjektet Felanmälan ägs av chefen för kundcenter.

## Övervägda alternativ

- **Linjechefens ansvar för förekomsterna är inget Ansvar (`C-209`).** Definitionen hade då stått kvar, men [[0036-losningen-skars-dar-kopplingen-ar-los-ansvar-ram-och-koppling-ar-begrepp-utan-elementtyp-ramen-foljer-mandatet-och-den-som-svarar-for-en-sak-beslutar-om-den|beslut 36]] räknar det som ansvar. Avvisat.
- **En allmän definition av Ansvar: skyldighet för en roll att svara för något.** Den hade hållit om ett femte slag av ansvar dyker upp, men den avgränsar mindre. Avvisat.
- **Arkitekturansvaret gäller att arkitekturen är riktigt beskriven.** Ett förslag till målläge beskriver ännu ingen arkitektur, så ansvaret för att ta fram förslag hade fallit utanför. Avvisat.
- **Verksamhetsdomän (`C-008`) kan ingå i Verksamhet (`C-007`), i stället för ingår i.** Relationen hade då inte sagt att varje domän hör till verksamheten. Texten ändrades i stället.

## Konsekvenser

- Tre definitioner är ändrade: Arkitekturansvar (`C-117`), Ansvar (`C-209`) och Ram (`C-210`).
- En relation är flyttad: Mandat (`C-189`) utövas genom Styrmedel (`C-015`) i stället för Styrbeslut (`C-019`).
- Anmärkningarna är ändrade i Verksamhetsdomän (`C-008`), Referensarkitektur (`C-041`), Lösning (`C-055`), Applikation (`C-071`), Arkitekturansvar (`C-117`), Mandat (`C-189`), Ansvar (`C-209`) och Ram (`C-210`). Exemplen är ändrade i Arkitekturansvar och Ansvar. Ordlistan i `CONTEXT.md` följer med.
- Ritningen Mandat och ansvar begreppsmodell visar fortfarande pilen från Mandat till Styrbeslut och de gamla definitionerna. Den rättas i ett eget ärende.
- Beslut 23, 35, 36 och 46 har fått var sin not.
