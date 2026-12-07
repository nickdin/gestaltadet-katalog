---
id: C-167
term: Informationsägare
terms:
  - term: Informationsägare
    language: sv
    status: preferred
    source: concept new
definition: roll som ansvarar för ett informationsobjekt och beslutar hur det klassas och får behandlas
kind: element-type
generic: '[[C-074 Roll]]'
associative:
  - concept: '[[C-060 Informationsobjekt]]'
    label: ansvarar för
  - concept: '[[C-198 Informationsområde]]'
    label: ansvarar för
---
# C-167 Informationsägare

**Definition:** roll som ansvarar för ett informationsobjekt och beslutar hur det klassas och får behandlas

## Anmärkning

Informationsägaren äger informationsobjektet ([[C-060 Informationsobjekt]]) som typ: strukturen, klassen och besluten om vad som får göras med det. Processägaren ([[C-206 Processägare]]) äger beteendet som behandlar objektet, och linjechefen ([[C-207 Linjechef]]) svarar för förekomsterna, de faktiska uppgifterna. Riktighetskravet är informationsägarens genom klassen, kontrollen i beteendet processägarens och att uppgiften stämmer linjens. Ägarskapet skrivs med ansvarar för ([[C-208 ansvarar för]]) från rollen till objektet.

Utgångsläget är att informationsägaren är processägaren för det beteende där objektets förekomster skapas. I lagret läses det beteendet genom skapar ([[C-223 skapar]]). Den som tar in eller skapar informationen sätter därför ramarna: klassen på objektet och ändamålet ([[C-163 Behandlingsändamål]]) på den insamlande behandlingen. Ett annat beteende som vill använda objektet behöver ägarens ja och sitt eget ändamål. En utsedd informationsägare som inte är den processägaren är undantaget. Resursdata ([[C-202 Resursdata]]) saknar vanligen en självklar ägare, och organisationen behöver ge någon uppgiften. Objektets hem är något annat än det beteendet: informationsområdet ([[C-198 Informationsområde]]) som objektet ligger i. En myndighets anvisningar för informationsklassning ger ofta enhetscheferna rollen. De ansvarar för klassningen, utser dem som beskriver informationen och fastställer klassningen genom beslut, som ses över minst årligen.

Tre regler ger ett informationsobjekt dess ägare, i den här ordningen. Först gäller den som är utsedd för objektet. Sedan gäller ägaren till informationsområdet som objektet ligger i. Sist gäller utgångsläget. Redovisning ligger i informationsområdet Utbetalningsinformation. Anta att chefen för Bidragsenheten ansvarar för området, att chefen för Register- och tillsynsenheten är processägare för Granska en redovisning och att ingen är utsedd för Redovisning. Chefen för Bidragsenheten är då informationsägare för Redovisning. En ägare på området är ett beslut, och utgångsläget viker för det.

Utgångsläget ger ett svar bara när alla beteenden som skapar objektet har samma processägare. Anta att handläggningarna Pröva en ansökan och Ompröva ett beslut båda skapar Beslut om bidrag och har olika processägare. Utgångsläget pekar då på två, och två ägare kan besluta olika klass på samma objekt. Saknar också området ägare måste en informationsägare utses för objektet.

Informationsägaren svarar för objektet inför ägaren till lösningen ([[C-055 Lösning]]) där objektet skapas. Det gäller också en utsedd informationsägare. Är Hyresgäst fel klassad vänder sig vd till uthyrningschefen som ägare till lösningen där Hyresgäst skapas. Där är uthyrningschefen också informationsägare, så de två leden syns först när rollerna skiljs åt. Definitionen säger därför ansvarar och inte ytterst ansvarar.

Skapas objektet i två lösningar med olika ägare svarar informationsägaren inför den som utsåg hen. Anta att Pröva en ansökan och Ompröva ett beslut ligger i var sin lösning med var sin ägare, och att generaldirektören har utsett chefen för Bidragsenheten till informationsägare för Beslut om bidrag. Chefen för Bidragsenheten svarar då för objektet inför generaldirektören, som har mandat över båda lösningsägarna.

Klassen är konfidentialitet och riktighet. Informationsägaren sätter båda på objektet, och de är desamma i varje beteende som använder det. Skadan om hyresgästens namn och telefonnummer läcker är densamma hos uthyrningen som hos bovärden. Tre saker skiljer sig mellan beteendena. Den första är ändamålet, alltså vad beteendet får göra med objektet. Den andra är kraven på tillgänglighet och spårbarhet, som processägaren ställer för sin behandling. Den tredje är det beteendet självt skapar, som är ett eget objekt med egen klass. En lösning som får objektet från en annan lösning följer informationsägarens beslut som användare. Felhanteringen får Hyresgäst från uthyrningschefens lösning, och teknisk chef håller sig till uthyrningschefens beslut om vad bovärdarna får se. Informationsägaren beslutar om sitt objekt och aldrig om den andra lösningen. Vill teknisk chef att bovärdarna ska se mer än uthyrningschefen tillåter avgör vd, som gav båda deras mandat.

Klassen står i organisationens klassningsförteckning, som pekar på objektet i lagret. Lagret visar vem som är informationsägare, aldrig vad hen har beslutat. Riktigheten sätter informationsägaren efter den användning som tål minst fel. Ett fel i Bankkonto skickar pengarna till fel konto i Genomföra ansökningsomgången, och kopiorna ärver felet från källan.

Informationsägaren klassar utan att känna den framtida användningen. Anta att en ny lösning hos bostadsbolaget om ett år vill skicka hyresavier som sms. Konfidentialiteten håller för all användning, och den nya lösningens processägare ställer sina egna krav på tillgänglighet och spårbarhet. Bara riktigheten kan behöva prövas om: avierna tål färre fel i telefonnumret än uthyrningen gör. Den nya lösningen ställer då ett krav ([[C-021 Krav]]) på uthyrningschefen, som beslutar om nivån höjs.

Ägarskapet följer informationsobjektet, inte lagringsytan ([[C-165 Lagringsyta]]) eller applikationen ([[C-071 Applikation]]). Att en enhets uppgifter ligger i ett gemensamt system gör inte systemets objektansvarige till informationsägare. Den som hämtar en annans sammanställning och skickar den vidare blir inte informationsägare för de informationsobjekt som sammanställningen ger form åt. Den som tar fram en sammanställning ([[C-162 Sammanställning]]) ur en annans informationsobjekt blir inte informationsägare. Strukturen är informationsägarens, och listan är linjechefens. Informationsägaren har strukturansvaret: vad informationsobjektet innehåller, dess klass och vilka beteenden som får använda det. Linjechefen ([[C-207 Linjechef]]) för den enhet som tar fram sammanställningen svarar för den: att den är rätt, skyddas och sprids rätt. Chefen för Analysenheten svarar så för rapporten Utbetalningar per kommun, och chefen för Bidragsenheten är fortfarande informationsägare för Utbetalning.

Informationsägaren ansvarar också för ([[C-208 ansvarar för]]) informationsområdet ([[C-198 Informationsområde]]). Ägaren till ett område är ägare till varje objekt i området som saknar egen ägare. Härledningen läses ur lagret och kopieras aldrig. Objekten i ett område har oftast samma ägare. Ett objekt med en annan ägare är tillåtet och ett tecken på att gränsen bör prövas.

Typ i verksamhetsperspektivet, en typ av roll ([[C-074 Roll]]).

## Exempel

chefen för Bidragsenheten för Ansökan, Villkorsbedömning, Bidragsberäkning, Beslut om bidrag, Utbetalning, Återkrav, Beslut om återkrav och Redovisning; chefen för Register- och tillsynsenheten för Förening, Företrädare, Bankkonto och Tillsynsärende; chefen för Analysenheten för Riskindikator per förening; uthyrningschefen i bostadsbolaget för Hyresgäst, Hyresavtal och Hyresfordran.
