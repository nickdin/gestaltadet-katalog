---
id: C-157
term: Verksamhetsbeteende
terms:
  - term: Verksamhetsbeteende
    language: sv
    status: preferred
    source: concept new
definition: det aktörer i verksamheten gör, ordnat som process, handläggning eller funktion
associative:
  - concept: '[[C-159 Verksamhetsobjekt]]'
    label: har åtkomst till
  - concept: '[[C-159 Verksamhetsobjekt]]'
    label: skapar
  - concept: '[[C-060 Informationsobjekt]]'
    label: skapar
  - concept: '[[C-128 Applikationstjänst]]'
    label: använder
  - concept: '[[C-071 Applikation]]'
    label: använder
  - concept: '[[C-139 Applikationsgränssnitt]]'
    label: använder
---
# C-157 Verksamhetsbeteende

**Definition:** det aktörer i verksamheten gör, ordnat som process, handläggning eller funktion

## Anmärkning

Verksamhetsbeteende är familjebegreppet för verksamhetsperspektivets beteenden: verksamhetsprocess ([[C-130 Verksamhetsprocess]]), verksamhetsfunktion ([[C-158 Verksamhetsfunktion]]) och handläggning ([[C-160 Handläggning]]). De tre är syskon av samma rang, skilda åt av hur arbetet är ordnat. Processen har start, slut och fast stegföljd. Handläggningen har start och slut, men stegen väljs efter hand. Funktionen håller något i ett önskat skick och blir aldrig färdig. Alla tre kan realisera en verksamhetsförmåga ([[C-069 Verksamhetsförmåga]]), har åtkomst till verksamhetsobjekt ([[C-159 Verksamhetsobjekt]]), kan utlösa varandra och rymma varandra. Stegen i alla tre är verksamhetsaktiviteter ([[C-175 Verksamhetsaktivitet]]), som beteendet rymmer. En processägare ([[C-206 Processägare]]) äger beteendet, skrivet med ansvarar för ([[C-208 ansvarar för]]); ett beteende utan egen har ägaren till det beteende som rymmer det.

Ett beteende skapar ([[C-223 skapar]]) de objekt det tar fram, verksamhetsobjekt eller informationsobjekt. Pröva en ansökan skapar Ärendebeslutet. Samma handläggning för Ärende framåt och har åtkomst till det. Ett beteende kan realisera en verksamhetstjänst ([[C-127 Verksamhetstjänst]]). Pröva en ansökan realiserar tjänsten Pröva ansökan.

Ett beteende använder ([[C-095 använder]]) de applikationstjänster ([[C-128 Applikationstjänst]]) och applikationer ([[C-071 Applikation]]) som arbetet behöver. Registerenhetens arbete hos Myndigheten för föreningsstöd använder applikationstjänsten Slå upp förening. Hos Brinkstadsbostäder använder Åtgärda en felanmälan fastighetssystemet, där ingen tjänst är namngiven. Samma par ritas på ett sätt: mot tjänsten när den är namngiven, annars mot applikationen. Har en applikationstjänst flera applikationsgränssnitt ([[C-139 Applikationsgränssnitt]]) får beteendet också använda ett av dem.

Beteendet når informationen på två sätt. Processvyn ritar åtkomsten till verksamhetsobjektet, och genom det har beteendet åtkomst till de informationsobjekt ([[C-060 Informationsobjekt]]) som realiserar det ([[C-094 realiseras av]]). Den åtkomsten härleds och ritas inte. Direkt till ett informationsobjekt ritas bara det som inte följer av verksamhetsobjektet: ett uppslag i ett register, ett utlämnande, en sammanställning beteendet gör. Åtkomsten följer inte aggregerar ([[C-100 aggregerar]]). Behandlingen ([[C-168 Behandling]]) läses ur beteendets åtkomst till informationsobjektet, ritad eller härledd.

Processägaren ställer ett kontinuitetskrav på beteendet: den längsta tid beteendet får stå still. Kravet är ett krav ([[C-021 Krav]]) på hela beteendet, och det gäller vilken resurs som än faller bort: personal, lokaler, applikationer eller information. Tiden står i dokumentationen av kontinuiteten, utanför lagret. Tål delar av beteendet olika långa stopp gäller värsta fallet. Anta att en vattenläcka hos bostadsbolaget får vänta högst fyra timmar och en droppande kran fem arbetsdagar. Båda är Åtgärda en felanmälan, och processen får fyra timmar. Nuläget delar beteendet först när verksamheten utför delen för sig. Har bolaget en jour som egen process med egen ordning, står jouren som ett eget beteende med sin egen tid.

Arkivredovisningens klassificeringsstruktur är beteendena lästa ur lagret, ingen egen sak. Det Riksarkivets föreskrifter om arkivredovisning kallar process är allt arbete som avsätter handlingar. I lagret är det ett verksamhetsbeteende, ordnat som process, handläggning eller funktion. Handlingarna som beteendet avsätter är dess handlingsslag ([[C-200 Gallring]]). Genomföra ansökningsomgången hos Myndigheten för föreningsstöd avsätter ansökningsärenden. HR:s löpande arbete med att försörja myndigheten med personal är en funktion, och den avsätter anställningsbeslut. När ett beteende rymmer ett annat väljer myndigheten i sin klassificeringsstruktur vilket av dem som bär handlingsslaget. En handling redovisas under ett beteende, inte under två.

## Motsvarigheter

Motsvarar CapabilityBehavior i Business Architecture Core Metamodel (BACM), beteendebeskrivningen som levererar en förmåga, en av flera varianter som ger samma utfall. De regler och policyer BACM låter samma klass bära är i lagret styrmedel ([[C-015 Styrmedel]]).

Motsvarar CapabilityMethod i Value Delivery Modeling Language (VDML™), ett återanvändbart aktivitetsnätverk som levererar en förmåga, likt en processdefinition men lika gärna en handläggning. Ett beteende följer ett arbetssätt ([[C-196 Arbetssätt]]), som står i dess text.
