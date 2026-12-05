---
id: C-198
term: Informationsområde
terms:
  - term: Informationsområde
    language: sv
    status: preferred
    source: concept new
  - term: informationsgrupp
    language: sv
    source: concept change
    status: admitted
  - term: ämnesområde
    language: sv
    source: concept change
    status: admitted
definition: gruppering av informationsobjekt som hör ihop och vars förekomster skapas i samma verksamhetsförmåga
kind: element-type
nesting_relation_type: composed_of
associative:
  - concept: '[[C-069 Verksamhetsförmåga]]'
    label: hör hemma i
  - concept: '[[C-060 Informationsobjekt]]'
    label: består av
  - concept: '[[C-198 Informationsområde]]'
    label: kan bestå av
---
# C-198 Informationsområde

**Definition:** gruppering av informationsobjekt som hör ihop och vars förekomster skapas i samma verksamhetsförmåga

## Anmärkning

Ett informationsområde är en gruppering och inget informationsobjekt ([[C-060 Informationsobjekt]]). Området har inga förekomster. Hos Brinkstadsbostäder går det att peka på en Lägenhet och en Hyresgäst, men ingen kan peka på "en Fastighetsinformation". Området gör ändå något eget: det bär ägaren, raden i klassningsförteckningen och hemmet i förmågan.

Varje informationsobjekt ligger direkt i exakt ett område. Ett område får ligga i ett annat område, högst ett. Objektet ligger i området där dess förekomster skapas. Att en annan förmåga använder objektet är ett beroende, inte ett andra hem. Beroendet läses ur lagret: det beteende som har åtkomst till ([[C-101 har åtkomst till]]) objektet, och den lösning ([[C-055 Lösning]]) som aggregerar ([[C-100 aggregerar]]) området som en av sina komponenter.

I lagret ritas ingen relation mellan förmågan och informationen. Området hör hemma i förmågan ([[C-069 Verksamhetsförmåga]]) där förekomsterna av dess informationsobjekt skapas. Hemmet läses i lagret genom beteendet som skapar ([[C-223 skapar]]) objektet och lösningen beteendet ligger i.

Området är den enhet ägaren och analysen arbetar med. Nivån får vara grov, och ett område får stå utan informationsobjekt. Dag ett kan Fastighetsinformation hos Brinkstadsbostäder stå utan informationsobjekt, med teknisk chef som ägare och en rad i klassningsförteckningen. Byggnad och Lägenhet läggs in när de skiljs ut. Modellen får lika gärna börja med ett informationsobjekt.

Ett område delas bara när dess förmåga delas. Bidragsprövning hos Myndigheten för föreningsstöd har två delar, och Bidragsinformation består därför av två områden: Bedömningsinformation och Beräkningsinformation. Har en förmåga delar ligger varje hem i en del, aldrig i helheten. Området för helheten får stå kvar och bära ägaren och raden i klassningsförteckningen. [[0071-ett-informationsomrade-delas-nar-dess-formaga-delas-hemmet-ligger-da-alltid-i-en-del-och-beslutet-om-bidrag-skapas-i-bedomningen|Beslut 71]].

Informationsägaren ([[C-167 Informationsägare]]) ansvarar för ([[C-208 ansvarar för]]) området. Ägaren till området är ägare till varje objekt i området som saknar egen ägare, och ett objekt med egen ägare behåller den. Objekten i ett område skapas i samma förmåga och har oftast samma ägare. Ett objekt med en annan ägare är tillåtet och ett tecken på att gränsen bör prövas.

Klassen står inte i lagret. Den når objektet genom klassningsförteckningen: objektet har en egen rad, eller så gäller raden för dess område. Ett objekt med egen rad behåller den. Området bär också informationsägarens beslut om grundnivån till de objekt som saknar egen rad. Grundnivån är den nivå i en klass som organisationen har beslutat ska gälla det mesta. Chefen för Bidragsenheten säger att grundnivån räcker för Utbetalningsinformation, och Utbetalning får konfidentialiteten därifrån. Organisationen ger ingenting nedåt till ett objekt som helt saknar rad. Området skymmer inte heller det som avviker: Återkrav ligger i Utbetalningsinformation och är känsligare än Utbetalning. [[0058-nulaget-bar-inga-beslut-ur-informationshanteringens-perspektiv-klassen-fasts-pa-objektet-kraven-pa-behandlingen-och-mangden-gor-aldrig-klassen-hogre|Beslut 58]] och [[0060-grundnivan-i-klassningen-ar-ett-beslut-av-informationsagaren-aldrig-tystnad-och-den-nar-objektet-genom-egen-rad-eller-omradets-rad|60]].

Gränsen dras efter informationsmodelleringens praxis. En stark central entitet motiverar området. Objekt som inte kan leva utan varandra, hänger ihop i en transaktion eller har samma livscykel ligger i samma område. En relation mellan två objekt hör till området med många-änden. Grupperingen är ett varv till över modellen, med ett nytt perspektiv. För allmänna områden, för grova områden, och två förmågor som båda skapar förekomster av samma objekt är fel i grupperingen, inte lägen att registrera.

Skillnaden mot sammanställningen ([[C-162 Sammanställning]]): sammanställningen är en representation ([[C-085 Representation]]), en lista man kan skicka, satt samman av uppgifter ur informationsobjekt för en behandlings ändamål. Området samlar hela objekt och är ingen representation.

Informationsområde är en elementtyp i informationsperspektivet ([[C-066 Informationsperspektiv]]). Ett område består av ([[C-062 består av]]) sina informationsobjekt och får bestå av områden. Området ritas som en ram runt sina informationsobjekt, med relationerna mellan objekten som linjer. En ruta inuti ramen läses som att området består av rutan. Ett område har ingen datakategori ([[C-201 Datakategori]]); kategorin sitter på objekten i det ([[0032-datakategorin-ar-ett-begrepp-resursdata-referensdata-transaktionsdata-och-handelsedata-sitter-pa-informationsobjektet-hogst-en-och-frivillig-och-referensdata-ar-en-vardemangd-organisationen-sjalv-faststaller|beslut 32]]).

## Exempel

Bidragsinformation hos myndigheten, under chefen för Bidragsenheten. Den består av två områden, ett för varje del av förmågan Bidragsprövning. Bedömningsinformation rymmer Ansökan, Villkorsbedömning och Beslut om bidrag och hör hemma i Bedömning av rätt till bidrag. Beräkningsinformation rymmer Bidragsberäkning och hör hemma i Beräkning av bidrag. Bara en relation korsar gränsen: beslutet hänvisar till beräkningen för beloppet. Utbetalningsinformation, med Utbetalning, Återkrav, Beslut om återkrav och Redovisning, hör hemma i förmågan Utbetalning och återkrav. Föreningsinformation, med Förening, Företrädare och Kontonummer, där Kontonummer hör hemma fast utbetalningen använder det. Fastighetsinformation hos bostadsbolaget, med Fastighet, Byggnad, Lägenhet, Lokal och Mätvärde, som uthyrningen använder för debitering men inte äger. Förteckningen över alla företrädare är inget informationsområde utan en sammanställning.
