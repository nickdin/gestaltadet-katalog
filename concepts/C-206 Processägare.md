---
id: C-206
term: Processägare
terms:
  - term: Processägare
    language: sv
    status: preferred
    source: concept new
definition: 'roll som ansvarar för ett verksamhetsbeteende: hur det är ordnat och att det följer de regler och beslut som gäller för det'
kind: element-type
generic: '[[C-074 Roll]]'
associative:
  - concept: '[[C-157 Verksamhetsbeteende]]'
    label: ansvarar för
---
# C-206 Processägare

**Definition:** roll som ansvarar för ett verksamhetsbeteende: hur det är ordnat och att det följer de regler och beslut som gäller för det

## Anmärkning

Processägaren äger verksamhetsbeteendet ([[C-157 Verksamhetsbeteende]]) som typ: hur det är ordnat, dess regler och kontroller, och att det klarar klassens krav. Rollen är det andra ledet i ett upplägg för informationshantering. Informationsägaren ([[C-167 Informationsägare]]) äger informationsobjektet som typ, dess struktur, klass och vad som får göras med det. Förekomsterna, de faktiska ärendena och uppgifterna, svarar linjechefen ([[C-207 Linjechef]]) för, chefen för den organisationsenhet som tilldelas beteendet. Riktigheten är därmed tre saker: kravet är informationsägarens, kontrollen i beteendet processägarens och att förekomsten stämmer linjens. Ofta är linjechefen också processägare och informationsägare, och delningen syns först när rollerna skiljs åt.

Ordet säger process, men rollen äger alla tre slagen av beteende, handläggning ([[C-160 Handläggning]]) och verksamhetsfunktion ([[C-158 Verksamhetsfunktion]]) lika väl: katalogen svarar när ordet används. Ägarskapet skrivs med ansvarar för ([[C-208 ansvarar för]]) från rollen till beteendet. Att en roll eller en enhet tilldelas ([[C-096 tilldelas]]) beteendet säger vem som utför, inte vem som äger. Ett beteende utan egen processägare har ägaren till det beteende som rymmer det, längs aggregerar ([[C-100 aggregerar]]). Härledningen läses ur lagret och kopieras aldrig. En verksamhetsaktivitet ([[C-175 Verksamhetsaktivitet]]) har aldrig egen ägare.

Det som många beteenden använder behöver en ägare, som resursdata ([[C-202 Resursdata]]) i informationsperspektivet. Ett steg som ingår i flera beteenden med samma processägare har den ägaren. Har beteendena olika processägare lyfts arbetet ut till ett eget beteende med egen processägare, och de andra beteendena rymmer det. Anta att Pröva en ansökan och Granska en förening i tillsyn båda kontrollerar företrädaren mot folkbokföringen, och att handläggningarna har olika processägare. Kontrollen blir då ett eget beteende, och dess processägare svarar för hur den går till. Att flera enheter utför samma beteende delar däremot ingenting. Utformningen finns en gång och har en processägare, och varje linjechef ([[C-207 Linjechef]]) svarar för sin enhets förekomster.

Behandlingarna ([[C-168 Behandling]]) i beteendet ska hålla sig inom informationsägarens beslut, och processägaren prövar att de gör det. Rutinen som säger hur är en bärare ([[C-016 Bärare]]) som fastställs av ([[C-183 fastställs av]]) processägaren, med det mandat ([[C-189 Mandat]]) som följer av rollen. Processägaren är också utgångsläget för vem som äger informationen. Om inget annat beslutats är ett informationsobjekts ägare processägaren för det beteende där objektets förekomster skapas. I lagret läses det beteendet genom skapar ([[C-223 skapar]]). Den som tar fram en sammanställning ([[C-162 Sammanställning]]), en lista eller en rapport, blir inte informationsägare. Strukturen är informationsägarens, och listan är linjechefens: linjechefen för den enhet som tar fram sammanställningen svarar för den.

Processägaren ställer två krav på sin behandling av ett informationsobjekt: tillgänglighet och spårbarhet. Tillgängligheten har två mått: hur länge beteendet klarar sig utan objektet, och hur mycket av objektet som får gå förlorat. Spårbarheten gäller vem som gjorde vad. Hos Myndigheten för föreningsstöd behöver Pröva en ansökan objektet Förening samma dag, och chefen för Bidragsenheten anger dagen. Ta fram statistik klarar en vecka utan Förening, och chefen för Analysenheten anger veckan. Kraven är inga klasser, och informationsägaren sätter dem inte. De fästs på paret beteende och objekt och står i en förteckning utanför lagret.

Processägaren ställer också kontinuitetskravet på sitt beteende: den längsta tid beteendet får stå still. Kravet gäller hela beteendet, vilken resurs som än faller bort. Anta att teknisk chef hos bostadsbolaget anger att akuta fel får bli liggande högst fyra timmar. Cheferna för områdeskontoren utför processen, och uthyrningschefen äger Hyresgäst. Ingen av dem anger tiden. Tiden står i dokumentationen av kontinuiteten, utanför lagret.

Reservrutinen säger hur beteendet utförs när en resurs är borta. Reservrutinen är en bärare ([[C-016 Bärare]]) som fastställs av ([[C-183 fastställs av]]) processägaren. Beteendet är detsamma, och reservrutinen blir inget eget beteende.

Den som har både ram och mandat avgör avvägningen mellan två beteenden. Anta att bovärdarna inte räcker till både akuta fel och besiktningarna när hyresgäster flyttar ut. Hos bostadsbolaget beslutar då vd.

Vd kan avgöra i förväg med en princip ([[C-018 Princip]]), som bolagets Akuta fel före planerat underhåll. Prioritetsordningen är en sådan princip och inget eget begrepp.

Processägaren äger beteendet, inte lösningen ([[C-055 Lösning]]). Lösningsägaren har mandatet över lösningen som styrobjekt och svarar utåt och uppåt för hela utformningen: rollerna, beteendet, informationen och tekniken. Processägaren svarar för beteendet inför lösningsägaren. Är handläggningen Pröva en ansökan fel upplagd vänder sig generaldirektören till lösningsägaren, och lösningsägaren till processägaren. Varje beteende med en processägare ligger i en lösning, så det finns alltid en lösningsägare att svara inför. En process ligger i exakt en lösning, också när ett steg beställer arbete av en annan lösning ([[C-055 Lösning]]). Definitionen säger därför ansvarar och inte ytterst ansvarar. En intern produkt beteendet behöver, en leveransprodukt ([[C-174 Leveransprodukt]]) ur en annan lösning, har sin egen processägare. Den yttre ställer krav ([[C-021 Krav]]) på det den tar emot, och ansvaret byter hand vid leveransen.

Typ i verksamhetsperspektivet, en typ av roll ([[C-074 Roll]]).

## Motsvarigheter

Skrivs ut som ArchiMates Business Role, som informationsägaren.

## Exempel

teknisk chef för processen Åtgärda en felanmälan hos bostadsbolaget; chefen för Bidragsenheten för handläggningen Pröva en ansökan hos Myndigheten för föreningsstöd; chefen för Analysenheten för processen Ta fram statistik; chefen för Register- och tillsynsenheten för funktionen Hålla föreningsregistret aktuellt.
