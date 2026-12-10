---
id: C-165
term: Lagringsyta
terms:
  - term: Lagringsyta
    language: sv
    status: preferred
    source: concept new
definition: plats där representationer av information förvaras
kind: element-type
associative:
  - concept: '[[C-071 Applikation]]'
    label: tillhandahålls av
---
# C-165 Lagringsyta

**Definition:** plats där representationer av information förvaras

## Anmärkning

Lagringsytan är stället, inte formen. En representation ([[C-085 Representation]]) ligger på en lagringsyta, och samma fil flyttad till en annan mapp är samma representation på en ny lagringsyta. Behörighet, säkerhetskopiering och var uppgifterna fysiskt finns hör till lagringsytan; format och läsbarhet hör till representationen. Typen hör till applikationsperspektivet. Det är lagringsytan kartläggningens fråga "var lagras informationen" frågar efter.

En applikation ([[C-071 Applikation]]) tillhandahåller en digital lagringsyta, och den fysiska databäraren under den är en artefakt ([[C-081 Artefakt]]). Ett pappersarkiv eller ett skåp är en lagringsyta utan applikation, en fysisk plats. Så får frågan var handlingen förvaras samma svar för pappersakten som för mappen i ärendesystemet. Lagringsytan klassas inte själv. Vad den måste klara läses fram ur objekten som ligger där och ur beteendena som når den, i fyra delar. Lagringsytan aggregerar ([[C-100 aggregerar]]) de representationer som ligger på den: en icke-exklusiv del, eftersom samma representation kan ligga på flera ytor och ytan finns kvar när den tas bort.

Ärendeakten som plats, ärendets mapp i ärendesystemet, är en lagringsyta. Det handläggningen hanterar är verksamhetsobjektet ([[C-159 Verksamhetsobjekt]]), och pappersakten som bär information är en representation. Diariet är en lagringsyta, och diarieposten, datum, diarienummer, avsändare och vad handlingen rör, är ett informationsobjekt ([[C-060 Informationsobjekt]]) vars representation ligger där. Diarienumret är ärendets identifierande uppgift.

Lagringsytans krav läses fram i fyra delar:

- Konfidentialitet och riktighet: det högst klassade informationsobjektet på ytan gäller. Datalagret hos Myndigheten för föreningsstöd måste klara nivån för Företrädare så länge kopian ligger där.
- Tillgänglighet och spårbarhet: det strängaste kravet gäller bland de beteenden som når objektet på just den ytan. Datalagret får veckan från Ta fram statistik. Föreningsregistret får dagen från Pröva en ansökan.
- Mängden: många likadana uppgifter höjer ytans krav. De höjer aldrig objektets klass.
- Kopplingen: det som går att räkna ut ur objekten på ytan höjer ytans krav. Inget objekt höjs för det.

Lagret räknar ingenting. Nivåerna står i organisationens förteckningar, och den som går igenom kartan läser ihop dem med kartan.

Tillgängligheten läses i två mått: hur länge beteendet klarar sig utan objektet, och hur mycket av objektet som får gå förlorat. I båda måtten gäller det strängaste kravet bland de beteenden som når objektet på ytan. Till tillgängligheten kommer återställningstiden: hur fort lagringsytan måste vara i bruk igen. Återställningstiden är ett krav ([[C-021 Krav]]) på lagringsytan. Den härleds ur kontinuitetskravet på de beteenden som använder ytan. Har beteendet en reservrutin, som säger hur det utförs när en resurs är borta, klarar det sig längre utan ytan. Återställningstiden blir då längre. När flera beteenden använder samma yta gäller den kortaste tiden.

En reservrutin kan skapa en ny lagringsyta. Anta att teknisk chef hos bostadsbolaget beslutar att varje områdeskontor har en utskriven jourlista med hyresgästernas telefonnummer. Jourlistan är en representation av Hyresgäst på en ny lagringsyta, pärmen på kontoret. Pärmen måste klara konfidentialiteten för Hyresgäst. Kartan visar pärmen först när den finns.

Lagret visar vilka beteenden som når ytan. Ett verksamhetsbeteende ([[C-157 Verksamhetsbeteende]]) ritas med har åtkomst till ([[C-101 har åtkomst till]]) direkt till lagringsytan. Anta att bostadsbolaget har pärmen med jourlistan på områdeskontoret. Åtgärda en felanmälan har då åtkomst till pärmen. Hos Myndigheten för föreningsstöd har Ta fram statistik åtkomst till datalagret. Beteendet når ett objekt på ytan när tre saker gäller: beteendet har åtkomst till objektet, beteendet har åtkomst till ytan, och en representation av objektet ligger på ytan. Når ett beteende två ytor som båda rymmer objektet, får båda ytorna beteendets krav.

Källan för ett informationsobjekt ([[C-060 Informationsobjekt]]) är den lagringsyta där objektets förekomster först skrivs i organisationen. Varje informationsobjekt har en källa, och de andra ytorna där objektet ligger rymmer kopior. Källan sägs alltid om ett bestämt objekt. Registerytan i Föreningsregistret är källan för Företrädare, och samma yta kan rymma en kopia av ett annat objekt.

Lagret pekar ut källan utan något eget märke. En yta är källa för ett objekt när tre saker gäller: ett beteende skapar ([[C-223 skapar]]) objektet, samma beteende har åtkomst till ytan, och en representation av objektet ligger på ytan. Hos Myndigheten för föreningsstöd skapar funktionen Hålla föreningsregistret aktuellt Företrädare, och den har åtkomst till registerytan. Ta fram statistik har åtkomst till datalagret men skapar inte Företrädare, så datalagret rymmer en kopia. Ett beteende som tar in en uppgift utifrån skapar förekomsten i organisationen. Föreningsregistret hämtar folkbokföringsuppgifter från Skatteverket, och källan för Företrädare är ändå registerytan.

Källan läses per objekt och räknas i ytor. Anta att bovärdarna hos Brinkstadsbostäder skriver in varje ny felanmälan i en Excelfil i områdeskontorets mapp, bredvid hyresgästens telefonnummer ur fastighetssystemet. Mappen är då källan för Felanmälan och rymmer en kopia av Hyresgäst. Två beteenden som skapar samma objekt och skriver på samma yta ger en källa. Anta i stället att Pröva en ansökan skriver Beslut om bidrag i Ärendesystemet och att Ompröva ett beslut skriver det i ett eget omprövningssystem. Beslut om bidrag har då två källor, och kartan visar båda. Lagret förbjuder inte det. Kravet på en enda källa gäller resursdata ([[C-202 Resursdata]]).

Når det skapande beteendet två ytor som båda rymmer objektet visar lagret två kandidater. Anta att Hålla föreningsregistret aktuellt också sparar ett utdrag ur registret i enhetens grupprum. Kartan är då för grov. Relationen skapar står på det innersta beteende som är registrerat, och handläggningen Registrera en ny företrädare når bara registerytan. Tills handläggningen är registrerad svarar informationsägaren ([[C-167 Informationsägare]]) på vilken yta som är källan.

Källan är ett faktum om nuläget. Att andra ytor ska hämta objektet ur källan är en regel ([[C-020 Regel]]) som organisationen fastställer, och den står inte i lagret.

Harmoniserad data är representationer på en lagringsyta som är ordnade för fler frågor än en. Tre saker gäller för dem: varje objekt hålls helt, varje objekt följer den definition dess ägare har gett det, och objekten går att koppla ihop. Harmoniserad är alltså en egenskap hos representationerna på ytan. Det är inget eget slags informationsobjekt ([[C-060 Informationsobjekt]]) och ingen datakategori ([[C-201 Datakategori]]). Ansökan i datalagret hos Myndigheten för föreningsstöd är samma Ansökan som i Ärendesystemet, i formen ansökningstabellen. Tabellen med Förening är inte harmoniserad än. Datalagret hämtar den ur Ärendesystemet, och antalet medlemmar skiljer sig ibland från Föreningsregistret, som är källan.

Harmoniserad data har ett syfte, och syftet är brett: vanligen uppföljning av verksamheten. En sammanställning ([[C-162 Sammanställning]]) har ett smalare ändamål, som väljer ut uppgifterna. Utbetalningar per kommun rymmer bara de uppgifter som den frågan behöver, medan ansökningstabellen rymmer hela Ansökan. Patientdatalagen räknar upp det breda ändamålet ordagrant: "administration, planering, uppföljning, utvärdering och tillsyn av verksamheten" (2 kap. 4 §). För en statlig myndighet står skyldigheten bakom i myndighetsförordningen. Ledningen ska se till att verksamheten "bedrivs effektivt" och att den "redovisas på ett tillförlitligt och rättvisande sätt" (3 §).

Det breda syftet räcker för frågor som ingen har ställt än, men det ger ingen rätt att läsa in allt. Personuppgifter ska vara "adekvata, relevanta och inte för omfattande i förhållande till de ändamål för vilka de behandlas" (dataskyddsförordningen, artikel 5.1 c). En kopia av Företrädare i datalagret behöver därför ett behov i uppföljningen nu, inte ett som kan komma. Kravet på att bevara ärendena är inget skäl att hålla kopian. Myndigheten bevarar ärendena i källan, och datalagret är inget arkiv.

Åtgärderna som uppfyller kraven på ytan, och vilken klass eller vilket krav var och en tjänar, står i [[C-166 Informationstillgång]]. De skiljer sig från representationens åtgärder ([[C-085 Representation]]).

## Motsvarigheter

CaseFile i CMMN™ är det handläggningen hanterar, verksamhetsobjektet ([[C-159 Verksamhetsobjekt]]).

Folder i SDMN, en mapp i ett dokumentsystem som rymmer dokument och andra mappar, är en lagringsyta, och Containment i SDMN är relationen aggregerar ([[C-100 aggregerar]]).

Motsvarar DataStoreNode i Unified Modeling Language (UML®).

## Exempel

en enhets grupprum i SharePoint, diariet i Ärendesystemet, en brevlåda i Outlook.
