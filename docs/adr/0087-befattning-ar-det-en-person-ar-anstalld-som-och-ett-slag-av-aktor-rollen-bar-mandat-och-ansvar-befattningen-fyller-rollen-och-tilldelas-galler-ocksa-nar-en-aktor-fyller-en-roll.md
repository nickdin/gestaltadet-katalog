# Befattning är det en person är anställd som och ett slag av aktör; rollen bär mandat och ansvar, befattningen fyller rollen, och tilldelas gäller också när en aktör fyller en roll

Beslutat av Nicklas 3 december 2026, när frågan om yrkesroll visade att Roll (`C-074`) bar två saker som olika ägare beslutar om.

## Sammanhang

Ärende #154 frågade hur Aktör (`C-073`), Roll (`C-074`), Resurs (`C-122`) och Kompetens (`C-125`) förhåller sig till varandra, och om yrkesroll ska vara ett begrepp. Tre ställen skavde. Katalogen hade inget ord för det någon är anställd som. En person var både aktör och resurs utan att någon text sade det. Kompetens var både det rollen kräver och det personen har.

Frågorna avgjordes på fall hos de två exempelorganisationerna. Det avgörande fallet står i arbetsordningen hos Myndigheten för föreningsstöd: enhetschefen beslutar om stöd upp till ett basbelopp och får lämna rätten vidare till en gruppchef. Handläggningen Pröva en ansökan pekar ut den som beslutar. Arbetsordningen pekar ut vilka anställda som får göra det. Lösningsägaren bestämmer det första och generaldirektören det andra.

Tre texter sade att mandat "följer av positionen", men katalogen hade inget begrepp för position.

ArchiMates specifikation gick inte att läsa under grillningen, eftersom den ligger bakom inloggning. Beslutet säger därför inget om ArchiMate.

## Beslut

- **Befattning (`C-222`) är ett nytt begrepp: "det en person är anställd som i en organisation".** Enhetschef, gruppchef, ekonomichef och handläggare är befattningar hos Myndigheten för föreningsstöd. Bovärd, kontorschef och teknisk chef är det hos Brinkstadsbostäder. Yrkesroll och position är tillåtna termer.
- **Befattningen är ett slag av Aktör (`C-073`).** Lagret ritar inga enskilda personer, och befattningen är sättet att visa dem. Chefen för Bidragsenheten beslutar att fyra handläggare tar verksamhetsbidragen. I lagret står Handläggare, inte de fyra. Befattningen registreras som ett element av typen aktör, som Organisationsenhet (`C-121`) och Team (`C-123`).
- **Roll (`C-074`) behåller sin definition.** Det som bär ansvar eller mandat, eller som utför något i ett beteende, är en roll. Det någon är anställd som är en befattning.
- **En befattning bär varken Mandat (`C-189`) eller Ansvar (`C-209`). Den fyller roller.** Ekonomichefen har mandat att fastställa ekonomiregler. Mandatet sitter på rollen som äger reglerna, och befattningen ekonomichef fyller den. Byter myndigheten ekonomichef följer mandatet med.
- **Man behöver inte vara chef för att ha ett mandat.** En handläggare som utses till ägare av ett initiativ har mandatet över det. De andra handläggarna har det inte. Personen fyller då rollen utan att befattningen gör det.
- **Mandat och ansvar hör till samma roll, som förut.** Sitter de på olika roller är det ett fynd.
- **Mandat (`C-189`) får definitionen "befogenhet att fastställa styrning för ett styrobjekt, som följer av en roll i organisationen".** Ordet position är nu en term för befattningen, och mandatet följer inte av den.
- **Processägare (`C-206`) och Informationsägare (`C-167`) är roller.** De utför inget i beteendet, och ingen anställs som dem. En befattning fyller dem: enhetschefen fyller processägaren för Pröva en ansökan.
- **Linjechef (`C-207`) är en roll.** Linjechefen svarar för de enskilda ärendena och bemanningen, och det som bär ansvar är en roll. Befattningen enhetschef fyller den. Chefen för Bidragsenheten har alltså en befattning och tre roller: domänens ägare, lösningsägare och linjechef. Linjechef släpper termen enhetschef.
- **tilldelas (`C-096`) får definitionen "relationstyp som anger att ett arkitekturelement utför ett annat arkitekturelements beteende eller att en aktör fyller en roll".** Mappningstabellen för VDML använde redan relationen så, på raden Participant is assigned to Role.
- **En befattning fastställer genom en roll.** Relationen fastställs av (`C-183`) går till en organisation eller ett kollegium som beslutar genom omröstning, eller till en roll. Generaldirektören fyller rollen myndighetens chef, och rollen fastställer arbetsordningen. Styrelsen hos Brinkstadsbostäder fastställer själv.
- **En befattning kan vara allmän eller höra till en enhet.** Arbetsordningen talar om enhetschefen, men bara chefen för Bidragsenheten är processägare för Pröva en ansökan. Den snävare specialiserar (`C-063`) den allmännare, och lagret ritar den nivå som påståendet gäller.
- **En person är både aktör och resurs.** HR anställer en ny handläggare åt Bidragsenheten. Hen är aktör när katalogen säger vem som agerar, och Resurs (`C-122`) när katalogen säger vad produktionen har att bemanna med.
- **Kompetens (`C-125`) är ett begrepp, och bara rollen kräver den.** Rollen Handläggare kräver att man kan bidragsförordningen. Kravet sitter i utformningen. Att den nyanställda kan förordningen, eller inte kan den än, hör till produktionen. Kravprofilen för en befattning är summan av det som rollerna den fyller kräver.

## Övervägda alternativ

- **Yrkesroll som ett slag av roll.** Det hade lämnat Roll orörd. Men befattningen och rollen ändras av olika skäl och av olika ägare, och den enkla vägen hade gömt det. Avvisat.
- **Yrkesroll som tillåten term för Roll, utan nytt begrepp.** Katalogen kan då inte säga att enhetschefen fyller rollen den som beslutar. Avvisat.
- **Mandatet på befattningen och ansvaret på rollen.** Förslaget i tredje rundan. Det drog isär mandat och ansvar, som ska höra till samma roll, och det klarade inte handläggaren som utses till ägare av ett initiativ. Avvisat.
- **Linjechefen som befattning.** Beslutat i tredje rundan och ändrat i fjärde, när provet för en roll var satt: linjechefen bär ansvar.
- **Befattningen som fristående begrepp, varken aktör eller roll.** Det kräver en egen elementtyp och en ny definition av Roll. Avvisat.
- **En ny relationstyp, fyller.** Katalogen hade fått 23 relationstyper, och VDML-raden hade pekat fel. Avvisat.
- **Kompetens delad i krav och innehav.** Mönstret finns redan: utformningen pekar ut, och produktionen fyller. Avvisat.
- **Namnen yrkesroll och position som huvudterm.** Enhetschef är inget yrke, och yrkesroll och roll är två ord på -roll för två saker som just har skilts åt. Position var ordet i de gamla texterna om mandat. Båda står kvar som tillåtna termer.

## Konsekvenser

- Nytt begrepp: Befattning (`C-222`), underordnat Aktör (`C-073`), med relationen fyller till Roll (`C-074`).
- Nya definitioner i tilldelas (`C-096`) och Mandat (`C-189`).
- Anmärkningar ändrade i Aktör (`C-073`), Roll (`C-074`), tilldelas (`C-096`), Resurs (`C-122`), Kompetens (`C-125`), fastställs av (`C-183`), Mandat (`C-189`), Processägare (`C-206`) och Linjechef (`C-207`). Exemplen bytta i Roll och utökade i Aktör.
- Ordlistan `CONTEXT.md` och de två exempelorganisationerna nämner befattningen.
- Mappningstabellerna är orörda. VDML:s Position pekar fortfarande på Roll (`C-074`), och ARIS och ArchiMate är inte prövade mot Befattning. Det tas i ett eget ärende.
- Ritningen Mandat och ansvar begreppsmodell visar inte Befattning. Det tas i ett eget ärende.
- Brinkstadsbostäders informationsobjekt Yrkesroll behåller sitt namn. Det är bolagets eget namn på ett register.
