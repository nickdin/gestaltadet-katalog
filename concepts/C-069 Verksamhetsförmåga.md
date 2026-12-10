---
id: C-069
term: Verksamhetsförmåga
terms:
  - term: Verksamhetsförmåga
    language: sv
    source: catalogue
definition: "vad verksamheten kan göra, oberoende av hur och av vem det utförs"
kind: element-type
associative:
  - concept: '[[C-069 Verksamhetsförmåga]]'
    label: kan bestå av
---
# C-069 Verksamhetsförmåga

**Definition:** vad verksamheten kan göra, oberoende av hur och av vem det utförs

## Anmärkning

Förmågan finns för att verksamheten ska kunna planera sin utveckling. Den säger vad som ska bli bättre och hur man vet att det är nått, och den står kvar när lösning, arbetssätt och organisation byts. Därför skärs en förmåga så att dess mål kan ändras utan att målen för förmågorna bredvid måste ändras. Myndigheten för föreningsstöd byter från manuell till automatisk beräkning av bidraget. Målet för Beräkning av bidrag står kvar, och planen för Tillsyn rörs inte. Pengarna går till initiativet och till lösningen. Man investerar alltså för förmågan, inte i den.

En förmåga är något verksamheten kan. Den kan realiseras på flera sätt och finns kvar när lösningen byts. En förmåga är en möjlighet, inte något som pågår: den realiseras av verksamhetsbeteenden ([[C-157 Verksamhetsbeteende]]), processer, handläggningar och funktioner. Arbete som pågår löpande, utan början och slut, är därför en verksamhetsfunktion ([[C-158 Verksamhetsfunktion]]), inte en förmåga. Förmågor namnges med substantiv: Analys, Säkerhetsrådgivning, Verksamhetsstyrning. Flera lösningar för samma förmåga visar var utformningen är dubblerad.

Dubbleringen gäller lösningar som finns. Två utformningar som någon väger mot varandra före ett val är inte två lösningar. De är två beskrivningar ([[C-035 Arkitekturbeskrivning]]) av samma lösning, och ingen av dem beskriver ännu någon arkitektur. Chefen för Bidragsenheten väger manuell beräkning med en ny mall mot automatisk beräkning. Båda gäller lösningen Ansökningshandläggningen. Jämförelsen har två led. Först ställs komponenterna bredvid varandra: en gapanalys ([[C-105 Gapanalys]]) visar vad varje alternativ lägger till och tar bort. Sedan bedömer chefen om varje alternativ klarar målet för Beräkning av bidrag, högst ett felräknat belopp på hundra beslut. Det är en bedömning ([[C-185 Bedömning]]). Produkten jämförs inte, för den är det lösningen lämnar och inte lösningen. Valet är ett styrbeslut ([[C-019 Styrbeslut]]), och den som har ram och mandat för alternativet fattar det. Mallen ryms i lösningens ram, och den väljer chefen själv. Automatiken ryms inte där, och den väljer generaldirektören. Det valda alternativet blir lösningens målarkitektur ([[C-054 Målarkitektur]]). Två lösningar som redan finns jämförs på samma sätt men utan gapanalys, för de är två arkitekturobjekt. Då ställer en vy komponenterna bredvid varandra.

Målet ([[C-017 Mål]]) sätts på förmågan, ramen på de lösningar ([[C-055 Lösning]]) som realiserar den. En lösning realiserar exakt en förmåga; en förmåga kan ha flera lösningar, och en komponent kan ingå i flera lösningar.

En lösning realiserar förmågan på den nivå där lösningen är skuren. Ansökningshandläggningen realiserar Bidragsprövning. Delen Beräkning av bidrag har ingen egen lösning, och helhetens lösning bär den. Anta att chefen för Bidragsenheten skär ut Beräkningstjänsten med sina rutiner. De blir då en mindre lösning, Beloppsuträkningen, som ingår i Ansökningshandläggningen och realiserar delen. Förmågor och lösningar formas efter varandra. En förmågekarta som är finare än lösningarna visar var en lösning kan skäras. En mindre lösning som saknar egen förmåga på kartan är ett fynd: antingen saknar kartan en del, eller så är lösningen en komponent.

En tät koppling ([[C-211 Koppling]]) i arbetet avgör inte om en förmåga delas. Anta att beräkningen och bedömningen ligger i samma steg i Ärendesystemet. Varje ändrad beräkningsregel kräver då att hela steget testas på nytt. Beräkning av bidrag är ändå en del av Bidragsprövning. Förmågan är oberoende av hur arbetet utförs, och steget i Ärendesystemet är ett hur. Annars skulle förmågekartan ritas om varje gång ett system byggs om.

Den som ansvarar för helheten prövar däremot alltid lösningens snitt när förmågan delas. Provet för ett snitt står i Lösning ([[C-055 Lösning]]). Skälet är att ett mål ska kunna nås. Målet sitter på förmågan och ramen ([[C-210 Ram]]) på lösningen. Är lösningen tätt kopplad till en annan lösning kan ägaren inte ändra den ensam. Målet hänger då på två ägare med var sin ram. En verksamhet som ska kunna ändra sig i tid behöver mål som en ägare kan nå inom sin ram, se Livskraft ([[C-216 Livskraft]]).

Prövningen tvingar ingen att skära. Anta att chefen för Bidragsenheten behåller Ansökningshandläggningen som en lösning. Hen äger den, håller hela ramen och sätter båda målen. Hen kan bygga om steget i Ärendesystemet ur sin egen ram, och den täta kopplingen inuti lösningen är ingen brist. Ingenting skrivs. Anta i stället att hen skär ut Beloppsuträkningen och ger den en egen ägare med egen ram. Den täta kopplingen går då mellan två lösningar. Går den att lösa blir det ett initiativ ([[C-012 Initiativ]]). Går den inte skrivs den som en bedömning ([[C-185 Bedömning]]) på Ansökningshandläggningen.

En förmåga står kvar när en leverantör utför arbetet. Bovärden hos Brinkstadsbostäder reparerar själv eller beställer en entreprenör. Anta att bolaget lägger alla reparationer på en entreprenör. Bolaget ska fortfarande kunna få en droppande kran lagad, och Reparation står kvar på kartan. Lösningen ändras, förmågan gör det inte. Teknisk chef sätter målet om fem arbetsdagar som förut. Förmågan upphör först när verksamheten inte längre ska kunna saken. Anta att tillsynen över bidragen flyttas från Myndigheten för föreningsstöd till en annan myndighet. Då upphör Tillsyn hos myndigheten.

Förmågan är inget styrobjekt ([[C-003 Styrobjekt]]), men någon ansvarar för den ([[C-209 Ansvar]]). Det är ägaren till den innersta verksamhetsdomän ([[C-008 Verksamhetsdomän]]) som rymmer alla lösningar som realiserar förmågan. Ägaren ansvarar för förmågans delar och helhet: hur den är skuren och vad den ska klara. Samma ägare håller domänens portfölj ([[C-011 Portfölj]]) och sätter förmågans mål. Chefen för Bidragsenheten ansvarar för Bidragsprövning. Har Bidragsprövning två lösningar hos två enhetschefer ansvarar generaldirektören, som sätter målet och fördelar det på de två lösningsägarna. Hamnar ansvaret hos högsta ledningen syns det att förmågan är delad på flera domäner. Ansvaret följer av var lösningarna hör hemma, och ingen ritar det i lagret.

Samma regel gäller en del. Har delen ingen egen lösning gäller helhetens lösningar. Chefen för Bidragsenheten ansvarar för både Bidragsprövning och Beräkning av bidrag, och sätter båda målen. Den som ansvarar för en del sitter aldrig högre än den som ansvarar för helheten. Den som ansvarar för helheten avgör om en del ska skäras ut. Ansvaret för utformningen följer alltså förmågorna.

Produktionen behöver inte spegla förmågorna. Den ska ligga i samma domän som lösningen, och inuti domänen får den delas in fritt. Chefen för Bidragsenheten får dela handläggarna i två grupper efter län, fast förmågan är delad i prövning och beräkning. Hen håller fortfarande både utformningen och bemanningen. Katalogen väljer inte organisation, men den är inte neutral. Verksamhetsdomän ([[C-008 Verksamhetsdomän]]) förklarar det.

En organisationsenhet ([[C-121 Organisationsenhet]]) utför arbete i en förmåga när enheten tilldelas ([[C-096 tilldelas]]) ett beteende som realiserar förmågan. Lagret har ingen egen relation mellan enheten och förmågan, och förmågan är fortfarande oberoende av vem som utför den. En förmågekarta får ändå visa enheten vid förmågan, som en genväg genom beteendet. Kartan kan därför ritas innan lösningarna är skurna. Det räcker med ett grovt verksamhetsbeteende ([[C-157 Verksamhetsbeteende]]). Myndigheten för föreningsstöd beskriver processen Ta fram statistik, som realiserar Analys. Analysenheten och Bidragsenheten tilldelas båda processen, och kartan visar dem vid Analys. Flera enheter vid samma förmåga visar var produktionen är delad.

Provet gäller vem som utför arbetet. Den som använder en produkt ([[C-014 Produkt]]) utför inte förmågan som lämnar den. Tillsynen väljer sitt stickprov ur Riskindikator per förening, och Register- och tillsynsenheten står ändå inte vid Analys. Var uppgifterna lagras avgör inte heller. Mottagaren avgör lika lite. Bidragsenheten räknar varje månad ansökningar äldre än tre månader åt generaldirektören, och det är arbete i Analys.

Förmågans mål säger vad utformningen ska klara, inte vad som blev gjort. Bidragsprövning ska klara ett beslut inom tre månader med normal bemanning. Att nio av tio ansökningar är beslutade i tid är domänens mål för produktionen. Tar chefen in två handläggare till når domänen sitt mål, men förmågan är densamma. Förmågan blir bättre först när utformningen ändras. Det gör ett initiativ ([[C-012 Initiativ]]) eller en ändring inom lösningens ram.

Det som varje lösning måste klara är ett krav ([[C-021 Krav]]), inget mål. Varje beslut om bidrag ska ha en motivering, enligt förvaltningslagen. Ingen chef kan välja en lägre nivå. Kravet sitter på lösningen, för förmågan är inget styrobjekt. Det gäller Ansökningshandläggningen, och varje annan lösning som realiserar Bidragsprövning. Målet sitter alltså på förmågan, kravet och ramen på lösningen. En mening hör till förmågan om den stämmer när lösningen byts helt.

Provet för en förmåga: portföljens ägare kan sätta ett eget mål för den och veta när det är nått, utan att ändra målen för förmågorna bredvid. Beräkning av bidrag klarar provet. Chefen för Bidragsenheten kan kräva högst ett felräknat belopp på hundra beslut, vem eller vad som än räknar. Fördelning av ansökningar på handläggare klarar det inte. Ingen vill ha en bättre fördelning för dess egen skull, och delen försvinner om ansökningarna läggs i en gemensam kö. Den är en verksamhetsaktivitet ([[C-175 Verksamhetsaktivitet]]).

Provet är provet för lös koppling ([[C-211 Koppling]]) mellan två förmågor. Mellan förmågor mäts kopplingen i målen, mellan lösningar i komponenterna. Chefen för Bidragsenheten skärper målet för Beräkning av bidrag till högst ett felräknat belopp på tvåhundra beslut. Målet för Bedömning av rätt till bidrag står kvar, och planen för Tillsyn rörs inte.

En förmåga kan bestå av ([[C-062 består av]]) förmågor. Delen är en förmåga som alla andra, och samma prov gäller på varje nivå. Varje del har en enda helhet. Bidragsprövning består av Bedömning av rätt till bidrag och Beräkning av bidrag. Behöver två förmågor samma del är den en egen förmåga bredvid dem. Katalogen har inget eget begrepp för delen och inga namn på nivåerna.

Delarna överlappar inte, och tillsammans täcker de allt helheten kan. En förmåga har alltså antingen inga delar, eller delar utan rest. Ett mål får ändå stå kvar på helheten. Ett beslut inom tre månader är målet för Bidragsprövning, och ingen behöver fördela det på delarna.

Ett mål som inte går att ändra för en del ensam hör hemma på helheten. Anta att chefen för Bidragsenheten sätter två månader på Bedömning av rätt till bidrag och en månad på Beräkning av bidrag. Ska bedömningen få mer tid måste beräkningen få mindre, så länge beslutet ska komma inom tre månader. Tidsmålet står därför på Bidragsprövning. Delarna står kvar, för målet om felräknade belopp går fortfarande att ändra ensamt. Provet kräver ett eget mål, inte att varje mål är eget.

En förmåga delas när två krav är uppfyllda. Någon vill sätta ett eget mål för en del, och delen står kvar när bidragssorten, kundgruppen eller kanalen försvinner. Chefen för Bidragsenheten vill kräva högst ett felräknat belopp på hundra beslut, och Beräkning av bidrag står kvar vilka bidrag myndigheten än lämnar. Därför delar hen Bidragsprövning. Underhåll hos Brinkstadsbostäder är inte delad, för ingen har velat sätta ett eget mål för lägenhetsunderhållet.

Ett eget mål räcker alltså inte ensamt. En förmåga delas efter vad verksamheten kan, aldrig efter bidragssort, kundgrupp eller kanal. Myndigheten prövar verksamhetsbidrag och projektbidrag med samma förmåga. Anta att chefen för Bidragsenheten vill ha beslut om projektbidrag inom två månader, medan verksamhetsbidragen får ta tre. Hen sätter då två mål på Bidragsprövning, ett per bidragssort. Prövning av projektbidrag blir ingen del, för den försvinner den dag förordningen om projektbidrag upphävs. Skillnaden mellan sorterna syns som två mål eller två lösningar.

Det som en sort kräver utöver den andra kan däremot vara en del. Anta att myndigheten varje år publicerar statistik över bidragen för allmänheten, med en beskrivning av kvaliteten, och att ledningen följer samma bidrag i en egen översikt. Publicering för allmänheten är ingen del, för den följer en kundgrupp. Kvalitetssäkring av statistik står kvar även om publiceringen upphör. Vill chefen för Analysenheten sätta ett eget mål för den blir den en del av Analys, och resten av Analys får då också ett namn. Att statistiken kommer den dag myndigheten har lovat är ett mål för Analys, ingen del.

Tre tecken visar att en del kanske inte är en förmåga:

- Delen byter namn eller försvinner när arbetssätt, system eller organisation byts.
- Ingen skulle besluta annorlunda för att delen finns.
- Delen går bara att förstå som ett steg i en ordning.

Tecknen fäller inte delen ensamma. De två kraven avgör. Myndigheten bedömer rätten till bidrag innan den räknar ut beloppet, och Beräkning av bidrag är ändå en förmåga. Ordningen hör hemma i värdeströmmen ([[C-190 Värdeström]]) och i processen. Ett steg i en värdeström får använda en förmåga på vilken nivå som helst.

I lagret ritas ingen relation mellan förmågan och informationen. Ett informationsområde ([[C-198 Informationsområde]]) hör hemma i förmågan där förekomsterna av dess informationsobjekt skapas. Hemmet läses genom beteendet som skapar ([[C-223 skapar]]) objektet och lösningen ([[C-055 Lösning]]) beteendet ligger i. Andra förmågor har beroenden till området, lästa ur sina lösningar och beteenden.

Hemmet får vara en del, på vilken nivå som helst. När en förmåga delas modellerar verksamheten om dess information, och informationsområdet kan då också delas. Modelleringen prövar båda snitten med frågan vad som hör ihop mer än något annat. Går informationen inte att dela längs förmågans delar är det ett tecken på att snittet i förmågan eller i informationen är fel. Tecknet gäller informationen och inte systemet. Det verksamheten vet står kvar när systemet byts, och det gör inte ett steg i systemet. Var hemmet hamnar avgör modelleringen, och katalogen sätter inget mönster för det.

Har en förmåga delar ligger varje hem i en del, aldrig i helheten. Myndigheten har modellerat informationen i Bidragsprövning. Ansökan, Villkorsbedömning och Beslut om bidrag skapas i Bedömning av rätt till bidrag. Bidragsberäkning, med underlaget och beloppet, skapas i Beräkning av bidrag. Beslutet skrivs efter uträkningen, men det är ordning och hör till processen. Ett avslag visar var beslutet hör hemma: det finns utan beräkning, men aldrig utan bedömning. Informationen gick alltså att dela längs förmågans delar, och ingen tredje del behövdes.

Namnet säger att förmågan är verksamhetens; typen hör till strategiperspektivet.

En verksamhetsförmåga har alltid konceptuell abstraktionsgrad ([[C-236 Konceptuell abstraktionsgrad]]). Den säger vad verksamheten kan göra och lämnar öppet hur. Det som binder förmågan är lösningen ([[C-055 Lösning]]), och den är logisk eller fysisk. En fysisk beskrivning visar därför lösningen och inte förmågan.

## Motsvarigheter

Business Architecture Core Metamodel (BACM) definierar Capability på samma sätt: förmågan att producera ett utfall utan att säga hur. Dess CapabilityBehavior är det verksamhetsbeteende som realiserar förmågan, och dess CapabilityImplementation är lösningen. En värdeström ([[C-190 Värdeström]]) använder ([[C-095 använder]]) de förmågor dess steg förutsätter: förmågan är en möjlighet, det som pågår i steget är processen.

Value Delivery Modeling Language (VDML™) delar förmågan i tre. CapabilityDefinition, förmågan som sort, är verksamhetsförmågan. CapabilityOffer, en organisationsenhets förmåga med sina resurser, är lösningen ([[C-055 Lösning]]). CapabilityLibrary, samlingen av alla, är förmågekartan, en arkitekturvy och inget element.
