# Ordlista

Posterna nedan definierar de ord katalogen själv är byggd av. De kom från interlinguas `CONTEXT.md` vid commit `4f9b954` (interlinguas #355 berättelse 54 och #356), tillsammans med beslutet som nu heter `docs/adr/0009-utsidan-ar-ett-sjatte-perspektiv.md`. Först flyttade de oförändrade på engelska till det privata lager som föregick katalogen, så att inget resonemang gick förlorat på vägen. Interlinguas ordlista behåller det programmet själv känner till.

Nio poster där sade både något om programmet och något om den här katalogen: *Perspective*, *Governance element*, *Principle*, *Value proposition*, *Canvas*, *Aspect*, *Architecture object*, *Replacement* och *Canvas note*. Det som gäller katalogen står nedan (interlinguas #355 berättelse 55, #357). Det som gäller vilken katalog som helst står kvar i interlinguas ordlista. Sist står vilka av katalogens begrepp interlinguas ordlista hänvisade till med id.

Posterna är översatta till svenska (#4) med samma innehåll som de engelska: samma påståenden, samma gränsdragningar. Engelska ord som är termer i sig står kvar som främmande ord i kursiv. Posternas namn är katalogens termer med begreppets id. En post utan id är ett ord ordlistan behöver men som inte är ett begrepp i katalogen. Begreppen definieras i `concepts/`: säger ordlistan och katalogen olika är katalogen den enda definitionen.

## Språket

### Beskrivningar och vad de är gjorda av

**Canvas**:
Det finns tre: affärsmodellen (*business model*), uppdragsmodellen (*mission model*) och behov mot erbjudande. Varje arkitekturobjekt kan ha affärsmodellens eller uppdragsmodellens canvas, eller båda.

**Arkitekturperspektiv (C-036)**:
Den ståndpunkt som styr en vy och avgör vilka elementtyper den täcker. Det finns åtta: strategi (affär), verksamhet, information (som rymmer data), applikation, teknik, upplevelse, förändring och begrepp. Begrepp är vad verksamheten menar och hur begreppen hänger ihop, med en enda typ, Begrepp (C-239) (beslut 126). Förändring är verksamhetens tidsbegränsade förändringsinsatser, det de lämnar ifrån sig och portföljerna där de vägs mot varandra (beslut 118). Upplevelse är utsidan: vem organisationen finns för, vad de behöver och vad de går igenom (EDGY:s *Experience*). Upplevelse rymmer det som finns där utan organisationen (målgrupp, behov, resa). Det organisationen gör för dem hör till verksamhet. Varje elementtyp och arkitekturobjektstyp hör till exakt ett perspektiv, så att den har en ägare. Finns samma slags sak i flera perspektiv har var och en en egen typ (verksamhetstjänst, applikationstjänst, tekniktjänst). Var och en är då ett slags tjänst, ett familjebegrepp som inte självt är en typ. Vem som äger ett perspektivs vyer och principer är ett teams sak, aldrig perspektivets egen.
_Undvik_: *viewpoint*, lager, *architecture domain*

**Aspekt (C-004)**:
En egenskap hos det som styrs som går tvärs igenom varje perspektiv: Säkerhet (C-112), Juridik (C-113), Ekonomi (C-114) och Struktur och sammanhang (C-115). Listan är sluten och katalogens egen, och varje aspekt är ett eget begrepp.

**Disciplin (C-124)**:
Ett område av kunskap och praxis, vidare än någon enskild organisation: "vad disciplinen säger om X". Ett begrepp för gemensam förståelse, aldrig något en organisation registrerar. En disciplin behöver inte följa ett perspektiv. Tjänstedesign utformar och prövar både upplevelsen och lösningen, över perspektiven.
_Undvik_: team, roll, arkitekturdisciplin (det slags disciplin som gäller arkitektur)

**Arkitekturdisciplin (C-116)**:
En disciplin vars område är arkitekturens kunskap och praxis: informationsarkitektur, enterprisearkitektur. Varje perspektiv hör till en arkitekturdisciplin, och en disciplin kan hålla flera: verksamhetsarkitektur håller verksamhet och upplevelse. Enterprisearkitektur är den som inget eget perspektiv har. Den har i stället sammanhanget tvärs över perspektiven och arkitekturstyrningen, Arkitekturstyrning (C-049).
_Undvik_: disciplin (det vida ordet), perspektiv, team, roll

**Roll (C-074)**:
Det en aktör uppträder som inom organisationen, med det ansvar som hör till: processägare, linjechef, den som beslutar i en handläggning. Aktören är en person, ett team eller en organisationsenhet. Det en person är anställd som är en befattning (C-222), som fyller rollen. En roll kräver kompetens, och kompetensen hämtas ofta ur en disciplin.
_Undvik_: disciplin (området, inte organisationens eget)

**Team (C-123)**:
En grupp människor som arbetar med en gemensam uppgift, inom en organisationsenhet eller över flera. Det är en virtuell organisation vid sidan av den formella linjen, av det slag ett projekt ofta bemannas med. Ett team är ett eget begrepp och ett slags aktör, liksom en organisationsenhet är det. Ingen av dem är ett slags den andra, och registrerade är båda element av typen aktör. Ett team uppträder i en eller flera roller och kan bära arkitekturansvar. Ett team är aldrig ett perspektiv: det kan bära flera perspektiv hos flera arkitekturobjekt, eller ett perspektiv för hela verksamheten.
_Undvik_: organisationsenhet (den formella linjen, med egen ledning), disciplin, perspektiv

**Arkitekturansvar (C-117)**:
Ansvaret för att arkitekturbeskrivningarna av ett eller flera arkitekturobjekt tas fram ur ett eller flera perspektiv och är riktiga och sammanhängande. En roll bär det, och ett team eller en befattning fyller rollen: "Team Information fyller rollen som bär informationsperspektivet för domänen Bidragsgivning". Den som bär det tar fram vyerna och förslagen till målarkitektur och bereder principerna. Den som fastställer äger.
_Undvik_: arkitekturdomän (en domän har ett eget uppdrag; arkitekturarbete är en funktion i någon annans tjänst), *architecture domain*, ägarskap

**Enterprisearkitektur**:
En arkitekturdisciplin. Inom en organisation är det den roll som bär ansvaret för verksamhetsnivån, hela verksamheten, över alla perspektiv. Dess vyer använder alla perspektiven utan att vara ett.
_Undvik_: ett eget perspektiv

**Canvasanteckning**:
Något en beskrivning säger som hör hemma i en ruta på en canvas och inte namnger något slags sak. Till exempel vem som betalar för vilken produkt, vilka resurser som kostar mest, hur organisationen förhåller sig till en målgrupp, vems stöd ett uppdrag behöver.

### Vad beskrivningar beskriver

**Arkitekturobjekt (C-032)**:
Den verksamhet, verksamhetsdomän eller lösning en beskrivning handlar om. Varje arkitekturobjekt är ett styrobjekt, Styrobjekt (C-003), det en styrning gäller. Ett arkitekturobjekt är ett styrobjekt som har en utformning, och arkitekturarbetet finns för att styrningen av det ska fungera bättre. En portfölj och ett initiativ är styrobjekt men har ingen utformning och därför ingen arkitektur (beslut 59). Katalogen har fem styrobjekt: verksamheten, verksamhetsdomänen, lösningen, portföljen och initiativet. Allt annat beskrivs för att de fem ska kunna styras (beslut 66).

**Styrmedelselement**:
Ett element av någon av styrmedelstyperna (ändamål, mål, princip, arkitekturprincip, styrbeslut, regel, krav, påverkan, bedömning) eller av bärare, det dokument styrmedlen, ändamålen och bedömningarna är skrivna i. Styrmedel (C-015) namnger familjen i katalogen och är aldrig självt en typ: ingen skriver ett styrmedel, man skriver en princip eller en regel. Typen kan ange vilka slags beskrivningar som fastställer den (`decided_by` på styrmedelstypens begrepp, en lista av beskrivningsslag). Markeringen är en spärr: en beskrivning av annat slag får lista elementet utan att fastställa det, och ett styrmedel som fastställs genom sin bärare berörs inte. Katalogen markerar princip och arkitekturprincip så, med referensarkitekturen som enda slag.

**Princip (C-018)**:
Ett styrmedelselement av typen princip eller arkitekturprincip: ett ställningstagande som säger vilken riktning som ska väljas när flera alternativ är möjliga. Arkitekturprincipen väljer mellan utformningsalternativ. Principen står i en bärare som den med mandat fastställer. Bland arkitekturbeskrivningarna fastställer bara en antagen referensarkitektur en princip, genom att lista den (beslut 43). En nuläges- eller transitionsbeskrivning kan visa en princip som gäller men fastställer den aldrig. En beskrivning prövas aldrig mot en princip den själv fastställer.

### Utsidan

**Målgrupp (C-145)**:
Människor som delar ett behov eller en situation och som organisationen finns för. Ett slags människor, aldrig en part: den kan inte agera, skriva under eller kontaktas. Den finns där oavsett om någon produkt erbjuds den. En elementtyp i upplevelseperspektivet, och den enda typen för det canvasarna kallar *customer segment* och *beneficiary*. Om en målgrupp betalar eller inte avgör inte vad den är.
_Undvik_: *customer segment*, *beneficiary*, aktör (en part som kan agera), mottagare (positionen hos den målgrupp eller aktör ett värdeerbjudande riktas till, eller hos den aktör en produkt levereras till: ena änden av en relation, aldrig en typ)

**Behov (C-146)**:
Det människor vill åstadkomma och få gjort (EDGY:s *task*). Det är personens eget och finns där oavsett om organisationen möter det. Dess egen text säger tre saker: vad som står i vägen för det, hindret (Hinder (C-192)); vad som vinns med det, vinsten (Vinst (C-193)); och vad människor i dag använder för att få det gjort. Inget av de tre är en typ. En elementtyp i upplevelseperspektivet.
_Undvik_: *task* (på svenska läses det som ett uppdrag), ärende, krav (ett styrmedelselement)

**Resa (C-147)**:
De händelser och aktiviteter människor går igenom i sina liv (EDGY:s *journey*). Den är personens, inte organisationens: den kan gå genom flera organisationer och finns där utan någon av dem. En elementtyp i upplevelseperspektivet.
_Undvik_: process (det organisationen gör)

**Värdeerbjudande (C-148)**:
Det en produkt utlovas göra för någon. Det riktas till en målgrupp eller en namngiven aktör ur den, alltså bara till dem organisationen finns till för, bygger på en eller flera produkter och möter ett eller flera behov. Ett värdeerbjudande har exakt en värdeström (Värdeström (C-190)), och en produkt har flera värdeströmmar bara genom flera värdeerbjudanden (beslut 81). För varje behov har det en hjälp (Hjälp (C-194)) som säger hur det röjer behovets hinder och ger dess vinst. En produkt är det som levereras, och samma produkt kan bära olika värdeerbjudanden till olika målgrupper. Värdeerbjudandet står mellan produkt och behov: en produkt möter ett behov bara genom ett värdeerbjudande, aldrig direkt. En elementtyp i strategiperspektivet sedan beslut 28, för affärsmodellen är strategi och värdeerbjudandet dess kärna.
_Undvik_: produkt, erbjudande

**Kanal**:
En andra term för verksamhetsgränssnitt, Verksamhetsgränssnitt (C-138). Där en aktör gör sina verksamhetstjänster tillgängliga är det medel människor använder för att nå aktören: samma sak sedd från sina två sidor.
_Undvik_: en egen typ

**Uppdrag (C-149)**:
Det organisationen, eller en del av den, har att göra. För en myndighet ger regeringen uppdraget. En verksamhetsdomän skärs ut efter sitt uppdrag: att pröva ansökningar om statsbidrag är ett, att föra register över föreningarna ett annat. Ett rent begrepp, aldrig en typ. Varje uppdrag har sin egen logik: att fullgöra ett *mission* eller att få betalt för det som erbjuds. Lagret skriver inte ner logiken någonstans. Den canvas som ritas säger den.
_Undvik_: *mission* (uppdragsmodellens ord, *mission model canvas*), ändamål (det ett uppdrag ger)

### Tiden

**Alternativ**:
Ett förslag till målläge som ännu inte är valt. Det är en arkitekturbeskrivning (C-035) som inte beskriver någon arkitektur, och katalogen har inget eget begrepp för det. Det valda alternativet blir målarkitekturen (C-054) (beslut 80).

**Ersättning**:
Hur en målarkitektur säger att en sak blir en annan sak: ett nytt element som *ersätter* det gamla, genom en relation av typen ersätter (C-104), det gamla borttaget.

### Förvaltning och förändring

Fem slag av arbete med en lösning, och lösningens faser. Slagen skiljs på vad arbetet gör med lösningen (beslut 107).

**Vidmakthållande (C-224)**:
Arbete som håller en lösning i det skick den ska ha: drift, support, rättningar och byte av uttjänt teknik. Oftast löpande, ibland ett initiativ. Drift och support är produktion. Rättningar och teknikbyten ändrar utformningen, och lösningens ram betalar dem (beslut 47). Ingen vidmakthåller en produkt (beslut 94).

**Vidareutveckling (C-225)**:
Arbete som ändrar vad en lösning som finns ska göra eller hur väl. Alltid ett initiativ, också när det är litet.

**Nyutveckling (C-226)**:
Arbete som skapar en lösning som inte fanns. Alltid ett initiativ. Den blivande lösningsägaren utses när initiativet startar.

**Avveckling (C-227)**:
Arbete som lägger ned en lösning. Alltid ett initiativ. Att ta bort en produkt ur en lösning som står kvar är vidareutveckling.

**Innovation (C-228)**:
Arbete som prövar en idé om en lösning i liten skala och lämnar en bedömning av om idén ska genomföras. Alltid ett initiativ. En analys på beställning beskriver bara och är ett ärende i en handläggning.

**Fas (C-229)**:
Skede i en lösnings liv: under uppbyggnad, i förvaltning, under avveckling eller avvecklad. Bara en lösning har fas. Fasen säger något om lösningen, och slaget säger något om arbetet.

**Arbete med en lösning**:
Det de fem slagen är slag av. Inget eget begrepp. Uppräkningen står i Fas (C-229).

### Utformning och produktion

Ord som inte är begrepp i katalogen. De förklaras i Verksamhetsdomän (C-008) (beslut 47).

**Utformning**:
Det en lösning innehåller: beteendet som typ, rollerna, informationens struktur och tekniken. Lösningsägaren svarar för den.

**Produktion**:
De enskilda ärendena och de resurser som utför dem. Allt utförande är produktion, också drift, support, registervård och rekrytering. Linjechefen svarar för varje ärende och för bemanningen. Domänens ägare svarar för produktionens mål (beslut 50). Styrningen av den är Produktionsstyrning (C-215) (beslut 48).

**Utveckling**:
Att ändra utformningen. Rättningar av lösningen hör hit, fast de görs löpande.

**Rättning**, **registervård**:
Två saker som båda kallas rättning. En rättning av lösningen ändrar utformningen, till exempel programmet som räknar fel. Registervård rättar en enskild uppgift och är produktion (beslut 50).

**Delning**:
En lösning hör hemma i en domän, och en annan domän utför dess beteende. Delningen visas alltid och vägs mot den närmaste ägare som håller båda. Skilda roller är ingen delning: lösningsägaren och linjechefen får vara olika personer i samma domän. Förklaras i Verksamhetsdomän (C-008) (beslut 48 och 70).

**Utvecklingsdomän**, **produktionsdomän**:
Inte två sorters domän. Varje verksamhetsdomän har en utformning och en produktion. Den som säger utvecklingsdomänen menar domänens utformning och ändringen av den.

**Lösningsstyrning**:
Styrningen av en lösning, Lösningsstyrning (C-047). Lösningens ägare beslutar om lösningen och om dess produkter, och produkten har ingen egen ägare (beslut 46 och 63).
_Undvik_: produktstyrning, objektstyrning

**Kärnverksamhet**:
En domän som har en del av organisationens uppdrag utifrån.

**Stödverksamhet**:
En domän med ett inre uppdrag från ledningen att stödja de andra. IT är stödverksamhet på samma sätt som HR.

**Affär**:
Ett företags uppdrag utifrån. Ordet används aldrig om ett inre uppdrag.

### Förmågor

Ord som inte är begrepp i katalogen. De förklaras i Verksamhetsförmåga (C-069) (beslut 69).

**Delförmåga**:
En förmåga som är del av en annan. Den är en verksamhetsförmåga som alla andra, och katalogen har inget eget begrepp för den.

**Förmågekarta**:
En arkitekturvy över förmågorna och deras delar. Varje del har en enda helhet, och delarna täcker helheten utan överlapp och utan rest.

### Livskraft

Ord ur Stafford Beers modell för livskraftiga system, *Viable System Model*, och ord katalogen använder när den prövar en domäns livskraft. Bara de med id är begrepp i katalogen (beslut 49).

**Livskraft (C-216)**:
Förmågan att klara uppdraget i dag och att ändra sig i tid. Prövas på verksamheten och på varje verksamhetsdomän, aldrig på en lösning.
_Undvik_: *viability* som eget ord

**Anpassningsbarhet**:
Livskraftens ena halva: att ändra sig i tid när omvärlden ändras. Inget eget begrepp.

**System 1**:
Beers ord för det som gör arbetet: de domäner som bär en del av det yttre uppdraget. Stödverksamheten hör inte hit.

**System 2**:
Beers ord för Samordning (C-217).

**System 3**:
Beers ord för styrningen här och nu: ägaren till det omslutande sätter ram och mål och följer utfallet. System 3\* är Granskning (C-218).

**System 4**:
Beers ord för blicken utåt och framåt: påverkan bedöms och blir strategi och målarkitektur. Ett arbete, ingen roll.

**System 5**:
Beers ord för identiteten: ägaren med uppdrag, ändamål och principer. Ägaren håller också balansen mellan i dag och i morgon.

***Variety***:
Beers ord för Komplexitet (C-219).

**Dämpare**, **förstärkare**:
Beers två sätt att möta komplexiteten. En dämpare minskar antalet lägen som kräver beslut: en regel, en princip, ett löst snitt. En förstärkare ökar förmågan att svara: delegation av båda sorterna, kunnande, bemanning, verktyg (beslut 70). Förklaras i Komplexitet (C-219).

**Decentralisering**:
Den andra änden av skalan i Centralisering (C-220). Inget eget begrepp.

**Uppföljning**:
Bedömningen av utfallet som går genom linjen: den som svarar för förekomsterna rapporterar. Inget eget begrepp. Förklaras i Granskning (C-218). Rapporten som ägaren bedömer med är ett bedömningsunderlag (C-221).

**Bedömningsunderlag**:
Produkt som mottagaren använder för att göra en bedömning, Bedömningsunderlag (C-221). Det tredje slaget av produkt, bredvid verksamhetsprodukten och leveransprodukten. Mottagarens användning avgör slaget, aldrig riktningen eller innehållet (beslut 86).
_Undvik_: styrprodukt (det man styr med är styrmedlen), kunskapsprodukt (säger innehållet, inte användningen), underlagsprodukt

**Balans**:
Två avvägningar, inget eget begrepp. I dag mot i morgon: produktionens ram mot ramen för ändring. Domänens frihet mot helhetens sammanhållning: graden i Centralisering (C-220).

**Larmväg**:
Vägen en akut fara tar rakt upp till ledningen, förbi rapporterna. Nämns i Livskraft (C-216).

### Tillgänglighet och kontinuitet

Ord katalogen använder om de krav processägaren ställer på avbrott. Inget av dem är ett begrepp i katalogen: vart och ett är ett krav (C-021) eller en bärare (C-016) (beslut 58 och 61).

**Tillgänglighet**:
Krav på paret beteende och informationsobjekt, i två mått: hur länge beteendet klarar sig utan objektet, och hur mycket av objektet som får gå förlorat.
_Undvik_: tillgänglighet i vanlig drift, återställningspunkt som eget ord

**Kontinuitet**:
Krav på hela verksamhetsbeteendet: den längsta tid det får stå still, vilken resurs som än faller bort.
_Undvik_: kris och vanlig drift för att skilja kontinuitet från tillgänglighet, längsta tålbara avbrott som eget ord

**Återställningstid**:
Krav på en applikation eller en lagringsyta: hur fort den måste vara i bruk igen. Härleds ur kontinuitetskravet på de beteenden som använder resursen, och den kortaste tiden gäller.

**Reservrutin**:
Bärare som säger hur ett beteende utförs när en resurs är borta. Beteendet är detsamma, och rutinen syns på kartan genom den lagringsyta den skapar.

### Katalogens begrepp bakom interlinguas ord

Katalogens egna termer (svenska, `C-nnn`) är auktoriteten. De engelska orden nedan är de namn interlinguas kod och dokumentation använder för dem.

Interlinguas ordlista hänvisade till katalogens begrepp med id på de här ställena. Hänvisningarna flyttades hit när ordlistan skrevs om (interlinguas #357):

- **Concept**: `C-nnn`
- **Description**: Arkitekturbeskrivning (C-035)
- **View**: Arkitekturvy (C-052)
- **Perspective**: Arkitekturperspektiv (C-036)
- **Aspect**: Aspekt (C-004)
- **Detail level**: Abstraktionsgrad (C-038)
- **Architecture object**: Arkitekturobjekt (C-032), Styrobjekt (C-003)
- **Architecture level**: Arkitekturnivå (C-033)
- **Element**: Arkitekturelement (C-034)
- **Time perspective**: Tidsperspektiv (C-037)
