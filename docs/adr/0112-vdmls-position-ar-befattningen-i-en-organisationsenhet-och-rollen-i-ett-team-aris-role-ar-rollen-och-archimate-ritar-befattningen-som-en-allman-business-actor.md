# VDML:s Position är befattningen i en organisationsenhet och rollen i ett team, ARIS Role är rollen, och ArchiMate ritar befattningen som en allmän Business Actor

Beslutat av Nicklas 8 december 2026, i grillningen av #266, när Befattning (`C-222`) hade lästs mot källorna till mappningstabellerna.

## Sammanhang

[[0087-befattning-ar-det-en-person-ar-anstalld-som-och-ett-slag-av-aktor-rollen-bar-mandat-och-ansvar-befattningen-fyller-rollen-och-tilldelas-galler-ocksa-nar-en-aktor-fyller-en-roll|Beslut 87]] skilde Befattning (`C-222`) från Roll (`C-074`) men lämnade mappningstabellerna orörda. VDML:s Position pekade på Roll (`C-074`). ARIS-tabellen sa att ingen typ för en roll var bekräftad. ArchiMates specifikation gick inte att läsa då. Ärende #266 frågade vilka rader som ska peka på befattningen.

Källorna är nu lästa: VDML 1.1, ARIS Method Manual 10.0, ArchiMate 3.2 och 4, UML 2.5.1, BPMN 2.0.2, CMMN 1.1 och BACM 1.0. De ligger i mappen som inte delas och har var sin rad i `docs/kallor/README.md`.

Provet från beslut 87 avgjorde varje rad. Det som bär ansvar eller mandat, eller som utför något i ett beteende, är en roll. Det någon är anställd som är en befattning.

## Beslut

- **VDML:s Position är Befattning (`C-222`) när OrgUnit är en organisationsenhet.** VDML kallar Position en roll i en OrgUnit. Men VDML beskriver det någon är anställd som: den följer deltagarens tjänstebenämning, den kan vara en budgeterad plats som står tom, och den fyller roller i annan samverkan. Bidragsenheten hos Myndigheten för föreningsstöd har en plats som enhetschef. Den är en Position, och den fyller rollen processägare för Pröva en ansökan.
- **VDML:s Position är Roll (`C-074`) när OrgUnit är ett team eller ett forum.** VDML använder OrgUnit också för projektgrupper, kommittéer och arbetsgrupper. Teamet Arkitekterna har tre arkitekter, anställda i var sin enhet. Ingen är anställd som medlem i teamet, så platsen där är en roll. Raden bär därför två begrepp, med Befattning (`C-222`) först.
- **ARIS Position är Befattning (`C-222`).** Manualen säger att Position är den enskilda platsen i företaget, och att personer placeras på den för att visa bemanningen. Chefen för Bidragsenheten är en Position.
- **ARIS Role är Roll (`C-074`).** En Role typar personer, fylls av personer, Positions eller system, och utför steg i processen. Manualens egna exempel, avdelningschef och gruppledare, är samtidigt det katalogen kallar en allmän befattning. ARIS Role rymmer alltså både rollen och den allmänna befattningen. En Role som läses in blir en roll.
- **Processägare (`C-206`) och Informationsägare (`C-167`) står på raden för ARIS Role.** De är roller med ett särskilt ansvar och skrivs ut som en Role, på samma sätt som de står på ArchiMates Business Role.
- **ArchiMate ritar befattningen som en allmän Business Actor.** ArchiMate har ingen egen typ för det någon är anställd som. Specifikationen säger att en Business Actor får vara allmän, och att en sådan tilldelas det ansvar som en Business Role visar. Befattningen bovärd hos Brinkstadsbostäder är en Business Actor, tilldelad den Business Role som bedömer och åtgärdar i Åtgärda en felanmälan. Tabellen behöver ingen ny rad, för befattningen registreras redan som aktör.
- **Raderna för roller i UML, BPMN, CMMN och BACM står kvar.** En simbana som heter Enhetschef, med steget Besluta om stöd i, säger vem som utför steget. Den är rollen, som ofta har samma namn som befattningen. Att befattningen fyller rollen står i arbetsordningen och inte i processritningen. CMMN säger självt att vem som fyller en Case Role ligger utanför standarden, och BACM:s PerformerRole anger en sorts kunnande.

## Övervägda alternativ

- **VDML:s Position står kvar på Roll (`C-074`), efter VDML:s eget ord.** UML-raden Actor följer UML:s egen definition, och tabellen hade varit konsekvent. Men det VDML beskriver är befattningen, och raden Role fills Role in another Collaboration pekar redan på tilldelas (`C-096`), som säger att en befattning fyller en roll. Avvisat.
- **VDML:s Position bara på Befattning (`C-222`).** En ledamot i en styrgrupp hade då blivit en befattning, och ingen anställs som ledamot. Avvisat.
- **Befattningen som Business Role i ArchiMate.** Många ritar tjänstetitlar så. Ritningen kan då inte skilja befattningen bovärd från rollen som bedömer och åtgärdar. Avvisat.
- **ARIS Role bara på Roll (`C-074`), utan ord om befattningen.** Manualens egna exempel på en Role är befattningar, och en läsare av en ARIS-modell hade inte fått veta det. Avvisat.
- **Simbanan med en befattnings namn som befattning.** Det som utför något i ett beteende är en roll. Avvisat.

## Konsekvenser

- `mapping/vdml.yaml`: raden Position pekar på Befattning (`C-222`) och Roll (`C-074`).
- `mapping/aris.yaml`: ny rad för Role med Roll (`C-074`), Processägare (`C-206`) och Informationsägare (`C-167`). De tre skälen som sa att begreppen var omappade är strukna.
- **Raden för ARIS Role nämner inte Befattning (`C-222`), fast beslutet säger att den hör dit.** Programmets kontroll tillåter bara elementtyper på en rad i ARIS-tabellen, och befattningen är ett slag av Aktör (`C-073`) utan egen elementtyp. Raden säger det i sin kommentar, och texten under Motsvarigheter säger det för läsaren.
- **ARIS Position har ingen rad.** Manualen ger koden för Role men inte för Position, och koden gick inte att bekräfta i öppna källor. Position står bara i texten under Motsvarigheter.
- Befattning (`C-222`) har fått text under Motsvarigheter. Texterna i Roll (`C-074`) och Aktör (`C-073`) är rättade.
- Tabellerna för ArchiMate, UML, BPMN, CMMN och BACM är orörda.
- #266 stängs.
