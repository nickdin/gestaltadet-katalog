# Tjänsten nås genom gränssnittet, gränssnittet är en del av den som har det, och kanalen realiseras av systemet den finns i

Beslutat av Nicklas 7 december 2026, i grillningen av #282, när Verksamhetsgränssnitt (`C-138`), Applikationsgränssnitt (`C-139`) och Teknikgränssnitt (`C-140`) saknade relationer till tjänsten och till den som har gränssnittet.

## Sammanhang

[[0098-applikationstjansten-realiseras-av-applikationen-tekniktjansten-av-plattformen-eller-noden-och-verksamhetens-arbete-anvander-applikationstjansten|Beslut 98]] gav tjänsterna deras relationer och lämnade gränssnitten till ett eget ärende. Anta att Föreningsregistret hos Myndigheten för föreningsstöd gör applikationstjänsten Slå upp förening tillgänglig i ett API och i en sökbild. Lagret kunde inte visa att de två hör till Föreningsregistret, att tjänsten finns i båda eller vem som drabbas om API:et stängs.

## Beslut

- **Gränssnitten är frivilliga att rita.** Den som inte behöver dem ritar applikationen och tjänsten som förut.
- **nås genom (`C-230`) är en ny relationstyp, från tjänsten till gränssnittet.** Definitionen är "relationstyp som anger vilket gränssnitt en tjänst görs tillgänglig i". Slå upp förening nås genom API:et och sökbilden. En tjänst får ha flera gränssnitt, och ett gränssnitt får ge flera tjänster. Typen gäller alla tre slagens tjänst och gränssnitt.
- **Den som har gränssnittet består av (`C-062`) det.** Föreningsregistret består av API:et och sökbilden. Plattform (`C-072`) och Nod (`C-079`) består av sina teknikgränssnitt. Varje gränssnitt hör till exakt en ägare.
- **Aktör (`C-073`) består av sina kanaler.** Områdeskontoret hos Brinkstadsbostäder består av kanalen besökstiden. Appen delas av flera enheter och hör till bolaget, den aktör som rymmer dem alla.
- **Den som använder (`C-095`) en tjänst med flera gränssnitt får också använda ett av gränssnitten.** Ärendesystemet använder Slå upp förening och API:et, och Pröva en ansökan använder Slå upp förening och sökbilden. Har tjänsten ett enda gränssnitt följer vägen av tjänsten och ritas inte. För applikationstjänsten gäller det Applikation (`C-071`), Verksamhetsbeteende (`C-157`) och Verksamhetsaktivitet (`C-175`), för tekniktjänsten Applikation.
- **Är ingen tjänst namngiven ritas användningen mot applikationen, plattformen eller noden, aldrig mot gränssnittet.** Fastighetssystemet använder Ekonomisystemet, inte Ekonomisystemets API. Programmet håller varken den regeln eller regeln om flera gränssnitt, den som ritar gör det.
- **En kanal som finns i ett system realiseras av (`C-094`) Applikationsgränssnitt (`C-139`) när det är namngivet, annars av Applikation (`C-071`).** Kanalen appen realiseras av fastighetssystemet. Besökstiden står utan.
- **Resa (`C-147`) behåller raden "går genom" till Verksamhetsgränssnitt (`C-138`), utan egen relationstyp.** Det är läget från [[0027-vardestrom-ar-en-elementtyp-i-strategiperspektivet-utfallet-ar-tillstandet-losningen-ar-formagans-implementation-och-bacm-tas-in-med-hinder-vinst-och-svar-som-begrepp-i-texten|beslut 27]].

## Övervägda alternativ

- **Gränssnitten bara som text i applikationen.** Lagret hade inte kunnat svara på vad som händer när ett API stängs. Avvisat.
- **tilldelas (`C-096`) från gränssnittet till tjänsten, som ArchiMate gör.** Ett gränssnitt utför inget, och definitionen hade fått en tredje betydelse. Avvisat.
- **associeras med (`C-099`) mellan tjänsten och gränssnittet.** Relationen säger inte hur de hänger ihop. Avvisat.
- **aggregerar (`C-100`) från den som har gränssnittet.** Samma gränssnitt hade kunnat höra till flera, och lagret hade inte sagt vems det är. Avvisat.
- **Ingen relation från aktören till kanalen.** En kanal utan registrerad tjänst hade stått utan sammanhang. Avvisat.
- **Användaren ritas bara mot tjänsten.** Lagret hade inte visat vem som drabbas när ett av gränssnitten stängs. Avvisat.
- **Användaren ritas mot gränssnittet i stället för tjänsten.** Ger API:et tre tjänster hade det inte synts vilken av dem Ärendesystemet behöver. Avvisat.
- **Kanalen realiseras bara av ett applikationsgränssnitt.** Myndigheten hade fått namnge ett gränssnitt i Föreningsportalen för att visa att portalen bär kanalen. Avvisat.
- **En bredare definition av nås genom, för alla arkitekturelement.** Typen hade börjat likna använder och har åtkomst till (`C-101`). Avvisat.
- **nås genom också från resan, eller går genom som egen relationstyp.** Hyresgästen når bolaget genom appen, inte sin egen flytt, och ingen ritning behöver en egen typ än. Avvisat.

## Konsekvenser

- En ny relationstyp, nås genom (`C-230`), och tretton nya relationer mellan begreppen.
- Anmärkningarna är nya i Applikationsgränssnitt (`C-139`) och Teknikgränssnitt (`C-140`). De är ändrade i Verksamhetsgränssnitt (`C-138`), Verksamhetstjänst (`C-127`), Applikationstjänst (`C-128`), Tekniktjänst (`C-129`), Applikation (`C-071`), Plattform (`C-072`), Nod (`C-079`), Aktör (`C-073`), Verksamhetsbeteende (`C-157`) och Verksamhetsaktivitet (`C-175`). Ingen befintlig definition och ingen ritning är ändrad.
- nås genom står som omappad i tabellerna för ArchiMate, ARIS och UML. ArchiMate har samma relation åt andra hållet, och exporten vänder inga relationer. ARIS är inte läst än.
- Tillstånd (`C-182`) har sedan tidigare raden "nås genom en" till Verksamhetshändelse (`C-135`). Det är en rad mellan två begrepp, inte relationstypen.
- #282 stängs.
