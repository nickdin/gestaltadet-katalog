# Beteendet skapar objektet med en egen relationstyp, och åtkomsten följer av den

Beslutat av Nicklas 4 december 2026, när ritningen Produkt begreppsmodell skulle visa arbetet bakom en produkt och relationen har åtkomst till (`C-101`) inte sa vem som tar fram objektet.

## Sammanhang

Lagret hade en enda relation mellan Verksamhetsbeteende (`C-157`) och Verksamhetsobjekt (`C-159`): har åtkomst till (`C-101`), med läget skriver, läser eller båda på den enskilda relationen. [[0045-resultatet-ar-verksamhetsobjektet-ett-beteende-lamnar-ifran-sig-produkten-ar-erbjudandet-vid-losningens-grans-och-ett-resultat-kan-sakna-produkt|Beslut 45]] sa att resultatet läses ur att beteendet skriver objektet, och avvisade en egen relation för resultatet.

Två fall visade att det inte räckte. Hos Myndigheten för föreningsstöd skriver handläggningen Pröva en ansökan i två verksamhetsobjekt. Den för Ärende från inkommet till avgjort, och den tar fram Ärendebeslutet. Båda relationerna hade läget skriver, och lagret kunde inte se vilket objekt handläggningen tar fram. [[0096-verksamhetstjansten-realiseras-av-verksamhetsbeteendet-inte-av-applikationstjansten-och-produkten-har-ingen-egen-realisering|Beslut 96]] sa samma dag att en produkt inte realiseras av något själv. Vägen från Riskindikator per förening till arbetet bakom går då bara genom objektet. Anta att funktionen Ta fram statistik tar fram indikatorn och att tillsynen rättar i den. Läsaren ser två beteenden som skriver och inte vilket som tar fram den.

En begreppsmodell visar dessutom bara typerna. Där stod har åtkomst till utan läge. [[0090-ett-informationsobjekts-hem-ar-informationsomradet-och-beteendet-dar-forekomsterna-skapas-har-inget-eget-ord|Beslut 90]] hade samma dag konstaterat att lagret inte skiljer på att skapa och att skriva. Ärende #277 frågade om beteendet ska få en egen relation till det objekt det tar fram.

## Beslut

- **Katalogen får relationstypen skapar (`C-223`).** Definitionen är ”relationstyp som anger att ett arkitekturelement skapar förekomsterna av ett annat arkitekturelement”. Relationen går från beteendet till objektet. Pröva en ansökan skapar Ärendebeslutet, och Ta fram statistik skapar Riskindikator per förening.
- **Den som skapar ett objekt skriver också i det.** Åtkomsten följer av relationen och ritas inte dessutom. Har åtkomst till (`C-101`) står kvar för allt annat. Pröva en ansökan har åtkomst till Ärende med läget skriver. Tillsynen, som rättar i indikatorn, har åtkomst till den.
- **Relationen gäller skapandet, också av ett objekt som aldrig lämnar beteendet.** Anta att Pröva en ansökan skapar verksamhetsobjektet Kompletteringsbegäran, som bara används inne i handläggningen. Handläggningen skapar både den och Ärendebeslutet.
- **Resultat är fortfarande inget eget begrepp.** Resultatet är det objekt beteendet skapar och någon utanför beteendet tar emot. Ärendebeslutet är ett resultat, för föreningen får det. Kompletteringsbegäran är inget resultat.
- **Relationen gäller många mot många.** Anta att myndigheten också har handläggningen Ompröva ett beslut. Då skapar två handläggningar Ärendebeslutet.
- **Relationen står på det innersta beteende som är registrerat.** Processen Genomföra ansökningsomgången rymmer Pröva en ansökan. Relationen till Ärendebeslutet står på handläggningen, och processen får ingen egen. Är bara processen kartlagd står relationen på den, tills handläggningen registreras.
- **Målet får vara ett Verksamhetsobjekt (`C-159`) eller ett Informationsobjekt (`C-060`).** Handläggningen Granska en redovisning skapar informationsobjektet Redovisning. Regeln om vem som är informationsägare går då att läsa ur lagret.
- **Skapandet följer inte realiseras av (`C-094`).** Verksamhetsobjektet Ärende realiseras av informationsobjekten Ansökan och Förening. Den som skapar ett Ärende skapar inte Förening, som kommer ur registret. Relationen till ett informationsobjekt ritas därför för sig.
- **Ritningen Produkt begreppsmodell visar skapar mellan Verksamhetsbeteende (`C-157`) och Verksamhetsobjekt (`C-159`).** Åtkomsten hör till processvyn och ritas inte där.

## Övervägda alternativ

- **En markering på åtkomsten, bredvid skriver och läser.** Inget nytt begrepp hade behövts. Men en begreppsmodell visar bara typerna, och där hade det fortfarande stått har åtkomst till. Avvisat.
- **Relationen gäller bara resultatet, det som lämnas till någon utanför.** Om relationen var rätt hade då berott på vem som tar emot, inte på vad beteendet gör. Samma arbete hade fått eller förlorat relationen när en mottagare kom till. Avvisat.
- **Ordet tar fram.** Anmärkningen i Produkt (`C-014`) använde det. Men att ta fram betyder också att hämta, som att ta fram en akt, och det är att läsa. Beslut 14, 35 och 90 säger redan skapa om samma sak. Avvisat.
- **Relationen också på beteendet som rymmer det skapande beteendet.** Två relationer till samma objekt säger samma sak två gånger. Avvisat.
- **Bara verksamhetsobjekt som mål.** Regeln om informationsägaren hade då fortfarande stått bara i text. Avvisat.

## Konsekvenser

- Katalogen har relationstypen skapar (`C-223`). Verksamhetsbeteende (`C-157`) har relationen till Verksamhetsobjekt (`C-159`) och till Informationsobjekt (`C-060`).
- Anmärkningarna är ändrade i Verksamhetsbeteende (`C-157`), Verksamhetsobjekt (`C-159`), har åtkomst till (`C-101`) och Produkt (`C-014`).
- Beslut 45 och 90 har fått var sin not.
- Mappningstabellerna mot ArchiMate, ARIS och UML säger att skapar (`C-223`) är omappad, eftersom den inte är läst mot källorna. Hur den läses där har ärende #279. *Not 8 december 2026:* Relationen är läst mot källorna till alla elva tabellerna. Den har en rad mot UML, ArchiMate, BPMN, VDML och BACM och är omappad med skäl i de sex andra. Se [[0111-skapar-far-standardens-eget-ord-dar-det-finns-foljer-annars-raden-for-det-skrivande-beteendet-och-ar-omappad-dar-inget-beteende-skriver|beslut 111]].
- Programmet räknar ännu inte skapar som skriver när det härleder flöden. Den som vill ha flödet härlett ritar tills vidare också åtkomsten. Ändringen har ärende #1516 hos interlingua. *Not 6 december 2026:* Programmet räknar nu skapar (`C-223`) som skriver när det härleder flöden. Det känner igen typen på markeringen `creation: true` i begreppet. Åtkomsten ska inte längre ritas dessutom. Kontrollen i interlingua rapporterar en ritad åtkomst med läget skriver bredvid skapar (`C-223`) som överflödig.
- Informationsägare (`C-167`), Processägare (`C-206`) och Resursdata (`C-202`) skriver fortfarande ut beteendet där förekomsterna skapas, utan länk till relationen. Det har ärende #280.
- #277 stängs.
