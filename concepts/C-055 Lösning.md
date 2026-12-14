---
id: C-055
term: Lösning
terms:
  - term: Lösning
    language: sv
    source: catalogue
  - term: Förmågekonfiguration
    language: sv
    source: catalogue
  - term: Förvaltningsobjekt
    language: sv
    source: concept change
definition: kombination av roller, processer, information och teknik som tillsammans realiserar en verksamhetsförmåga för ett eget ändamål
kind: architecture-object-type
architecture_level: solution
generic: "[[C-032 Arkitekturobjekt]]"
associative:
  - concept: "[[C-069 Verksamhetsförmåga]]"
    label: realiserar
  - concept: "[[C-122 Resurs]]"
    label: tar i anspråk
  - concept: "[[C-008 Verksamhetsdomän]]"
    label: hör hemma i
  - concept: "[[C-055 Lösning]]"
    label: kan ingå i
  - concept: '[[C-211 Koppling]]'
    label: avgränsas av
  - concept: '[[C-174 Leveransprodukt]]'
    label: använder
  - concept: '[[C-198 Informationsområde]]'
    label: aggregerar
nesting_relation_type: aggregates
---
# C-055 Lösning

**Definition:** kombination av roller, processer, information och teknik som tillsammans realiserar en verksamhetsförmåga för ett eget ändamål

## Anmärkning

En lösning känns igen på sitt ändamål och sina användare. Den realiserar exakt en verksamhetsförmåga och är vid varje tid den unika kombination av komponenter som gör förmågan möjlig. Förmågan kan ha flera lösningar, och lösningen är ett valt sätt att realisera den: den kan bytas mot ett annat utan att förmågan ändras. Lösningen består när en komponent byts. Ersätts en plattform av en annan visar lösningens beskrivning två sammansättningar, nuläget och målet, men det är en lösning hela vägen.

Perspektiv avgränsar inte en lösning. En plattform är en lösning om den har eget ändamål och någon som använder den. Dess målarkitektur ligger då på lösningsnivå, under domänens och verksamhetens, med alla vyer, även verksamhetsvyn som säger vem som använder plattformen till vad. Det som bara går att beskriva ur ett perspektiv är ingen lösning utan en arkitekturvy. Testet: går det att rita verksamhetsvyn och informationsvyn för en "teknikmålarkitektur"? Då är den en lösningsmålarkitektur under verksamhetens. Går det inte, är den teknikvyn i verksamhetens målarkitektur.

En komponent kan ingå i flera lösningar. Har komponenten eget ändamål och egna användare är den en egen lösning som de andra använder. Lönehanteringen är en lösning: HR:s rutiner, lönemodulen, bankfilen och löneinformationen. Bokföringen är en annan, och delar affärssystemet med lönehanteringen. På samma sätt kan en mindre lösning ingå i en större: det som ingår i exakt en större lösning är en del av den, det som flera använder är en egen lösning med eget hem.

En process ligger i exakt en lösning. Ett steg i processen kan beställa det en annan lösning lämnar, och det kommer då som en leveransprodukt ([[C-174 Leveransprodukt]]). Arbetet bakom leveransprodukten är ett eget beteende i den andra lösningen. Processägaren ([[C-206 Processägare]]) svarar inför ägaren till den lösning där processen ligger. Hos Myndigheten för föreningsstöd ligger processen Genomföra ansökningsomgången i Ansökningshandläggningen. Steget där bidraget betalas ut skickar ett betalningsuppdrag. Att betala ut är en egen process, Betala ut ett bidrag, i lösningen Betalningshanteringen. Den lösningen lämnar leveransprodukten Utbetalning av bidrag. En process går alltså aldrig genom flera lösningar: den ligger i en och använder det de andra lämnar.

Varje lösning hör hemma i exakt en verksamhetsdomän, den där den styrs, aldrig direkt i verksamheten. En gemensam lösning hör hemma i den domän som har i uppdrag att tillhandahålla den. Att lösningar i andra domäner använder dess leveransprodukter ([[C-174 Leveransprodukt]]) ändrar inte det: deras behov är intern påverkan, som lösningens ändamål uttolkas ur ([[C-022 Ändamål]]). En leverantör kan leverera hela lösningen, och den hör ändå hemma i den domän som beställer den ([[C-155 är leverantör till]]). Domänen själv är ingen lösning: den avgränsas av uppdrag och styrning och består medan dess lösningar byts. En lösning har ändamål men inget uppdrag ([[C-149 Uppdrag]]).

Lösningen är både styrobjekt och arkitekturobjekt. Som styrobjekt är den det som styrningen av förvaltning och utveckling avser; som arkitekturobjekt ligger den på lösningsnivå. Lösningsägaren har mandatet ([[C-189 Mandat]]) över lösningen som styrobjekt: en, aldrig två. Processägaren ([[C-206 Processägare]]) äger beteendena i lösningen och informationsägaren ([[C-167 Informationsägare]]) informationen. Lösningsägaren svarar utåt och uppåt för hela utformningen, och processägaren svarar för beteendet inför lösningsägaren. Lösningsägaren äger hur beteendena, informationen och tekniken ska fungera ihop, nu och över tid, och fastställer ([[C-183 fastställs av]]) målarkitekturen ([[C-054 Målarkitektur]]). Arkitekturansvaret ([[C-117 Arkitekturansvar]]) tar fram målarkitekturen, och initiativ ([[C-012 Initiativ]]) i portföljen genomför den. Systemägaren ansvarar för applikationen ([[C-071 Applikation]]), inte för lösningen.

Lösningsägaren svarar också för lösningens produkter, för en produkt har ingen egen ägare. När ett initiativ ändrar lösningen ställer lösningsägaren kraven på det initiativet lämnar och svarar för effekten. Initiativets ägare beslutar om arbetet. En lösningsägare får starta ett eget initiativ inom lösningens ram.

Lösningen innehåller utformningen: beteendet som typ, rollerna, informationens struktur och tekniken. Produktionen ligger utanför lösningen. Produktionen är de enskilda ärendena och de resurser ([[C-122 Resurs]]) som utför dem: personerna, det fungerande systemet och lokalen. Rollen Handläggare ingår i Ansökningshandläggningen. Handläggaren som har rollen ingår inte. Lösningsägaren svarar för utformningen och för vad lösningen lovar. Linjechefen ([[C-207 Linjechef]]) svarar för de enskilda ärendena, bemanningen och varje enskild leverans. Domänens ägare svarar för produktionens mål. Lösningsägaren svarar för att utformningen ger rätt resultat, och linjechefen för det enskilda resultatet, till exempel bifallet till en viss förening. Lösningens ram betalar det som ändrar utformningen, också rättningar av lösningen. Drift och support är produktion och betalas ur produktionens ram.

Ordet rättning rymmer två saker. En rättning av lösningen ändrar utformningen: teknikern ändrar programmet som räknar lokalavdelningar fel. Den betalas ur lösningens ram. Att rätta en enskild uppgift, till exempel antalet lokalavdelningar för en viss förening, är registervård. Den ändrar en förekomst och är produktion.

Lösningens hem är den innersta verksamhetsdomän vars ägare sätter lösningens ram. En lösning som ingår i en större har samma hem som den större. En annan domän kan utföra lösningens beteende. Teknisk chef äger Felhanteringen, och bovärdarna på områdeskontoren utför Åtgärda en felanmälan. Ligger lösningen och produktionen i var sin domän kan ingen av de två ägarna väga utformningen mot bemanningen. Det gör den närmaste ägare som omsluter båda. Verksamhetsdomän ([[C-008 Verksamhetsdomän]]) förklarar det. Vilka produkter lösningen lämnar avgör inte var den hör hemma.

Målet ([[C-017 Mål]]) sätts på förmågan, vad som ska vara möjligt, och ramen på var och en av lösningarna som realiserar den. Det lösningen erbjuder är produkter ([[C-014 Produkt]]), förmågeprodukter av alla tre slagen. Verksamhetsprodukter ([[C-173 Verksamhetsprodukt]]) levererar organisationen genom lösningen till dem den finns till för, för att fullgöra sitt uppdrag. Mottagaren använder leveransprodukter ([[C-174 Leveransprodukt]]) för att själv kunna producera, och bedömningsunderlag ([[C-221 Bedömningsunderlag]]) för att göra en bedömning. Så får en lösning vissa av sina delar, information till exempel, från andra lösningar: lösningen använder ([[C-095 använder]]) deras leveransprodukter. Domänens ägare sätter lösningens ram för ändring ur domänens ram för ändring, som portföljen ([[C-011 Portfölj]]) väger mot initiativen.

Ett förvaltningsobjekt som realiserar flera förmågor är i katalogens ögon flera lösningar som delar komponenter, eller en lösning för en grövre förmåga. Förmågekartan visar vilket.

En lösning som är ett element namnges med ett substantiv i bestämd form: Ansökningshandläggningen, Lönehanteringen, Bokföringen. Förmågan namnges i obestämd form ([[C-069 Verksamhetsförmåga]]). Den bestämda formen säger att lösningen är ett valt sätt att realisera den. Namnet säger vad lösningen är till för och bildas ur beteendet den rymmer. Handläggningen heter Pröva en ansökan, och lösningen heter Ansökningshandläggningen. En lösning med flera beteenden får namn efter det de åstadkommer tillsammans. En lösning som bara nämns i löpande text får stå utan namn.

Namnet är lösningens eget. Inget informationsobjekt ([[C-060 Informationsobjekt]]), ingen applikation ([[C-071 Applikation]]) och ingen produkt ([[C-014 Produkt]]) i samma beskrivning bär det. Lösningen är en helhet. Heter den som en av delarna läser man lösningen som den delen, oftast som systemet. Det gäller också en plattform: applikationen heter Föreningsregistret, och lösningen omkring den heter Registerförvaltningen. Leveransprodukten som lösningen erbjuder heter Registeruppgifter om föreningar. Namnet bildas inte heller ur förmågans namn eller ur namnet på en produkt lösningen erbjuder. En förmåga kan ha flera lösningar och en lösning flera produkter, och formen ensam räcker inte för att skilja dem åt. Förmågan Bidragsprövning har lösningen Ansökningshandläggningen, inte Bidragsprövningen.

Andra ord för samma sak. Förmågekonfiguration är katalogens andra term: ordet betonar sammansättningen, lösningen sedd från det som bygger den. ISO 42010 kallar det *system of interest*. I dagligt tal kallas en lösning av det här slaget ofta en funktion, till exempel arkitekturfunktionen.

Provet för ett snitt, fyra delar. Samförändring: två lösningar ska kunna ändras var för sig. Måste de alltid ändras tillsammans klarar snittet inte provet. Det är ett fynd med tre utfall. Har de samma ändamål och samma användare är de en lösning. Går kopplingen att lösa blir det ett initiativ ([[C-012 Initiativ]]). Går den inte skriver ägaren en bedömning ([[C-185 Bedömning]]) på lösningen och bär den. Felhanteringen och Hyresadministrationen hos Brinkstadsbostäder delar fastighetssystemet, och en ändring i den ena tvingar fram en ändring i den andra. Systemet är en standardprodukt, så kopplingen går inte att lösa. Teknisk chef bär den som en bedömning på Felhanteringen. Gränssnittet: gränsen går där kopplingen ([[C-211 Koppling]]) är lös. Lös betyder att det ena kan ändras utan att det andra måste ändras samtidigt. Det som korsar gränsen är en leveransprodukt ([[C-174 Leveransprodukt]]) med krav ([[C-021 Krav]]) och överenskommelse ([[C-084 Överenskommelse]]). Provet gäller komponenterna: beteende, information och teknik. En applikation ([[C-071 Applikation]]) som två lösningar delar är en komponent, och provet gäller den. Personerna som bemannar lösningen, och deras kompetens, korsar fritt: de är resurser ([[C-122 Resurs]]) i produktionen. Mandatet: ägaren kan besluta över varje komponent innanför och har ramen ([[C-210 Ram]]) att genomföra. Där ägaren inte kan det är gränsen fel eller mandatet. Delning: det flera använder, och som har eget ändamål och egna användare, bryts ut som egen lösning med egen ägare. En applikation som två lösningar bara delar är en komponent i båda. Regeln är David Parnas (1972): varje modul döljer ett beslut som troligen ändras, så att ändringen stannar innanför gränsen. En organisation som antar provet gör det som arkitekturprincip ([[C-040 Arkitekturprincip]]) i sin referensarkitektur; katalogen definierar, organisationen fastställer.

Två lösningar för samma förmåga känns igen på tre saker: användarna, ändamålet och kopplingen. En lösning sträcker sig så långt som den är utformad för att användas. Den som utformningen inte räknar som användare har en egen lösning, hur lik den än är. Anta att analysplattformen hos Myndigheten för föreningsstöd har åtta licenser, alla hos Analysenheten. En controller hos Bidragsenheten gör då månadssiffran i ett eget kalkylblad, med en egen kopia av ansökningarna. Det är en andra lösning för Analys. Ett annat verktyg gör ensamt ingen andra lösning. Säger utformningen att alla enheter gör sina sammanställningar ur datalagret, i plattformen eller i ett kalkylblad, är kalkylbladet en komponent i samma lösning. Ändamålet som prövas är lösningens, inte leveransens. En lösning kan lämna flera produkter till olika mottagare, och olika mottagare eller olika siffror gör ingen andra lösning. Två lösningar har olika ändamål först när de finns för olika slags arbete. En andra lösning för projektbidragen hade haft ett eget ändamål. Controllerns kalkylblad finns för samma slags arbete som plattformen och är en dubblering. Ägaren till det styrobjekt som omsluter båda lösningarna, här generaldirektören, avgör om det får stå kvar. Två lösningar ger två produkter även när innehållet är detsamma, för produkten hör till sin lösning.

När IT-avdelningen "äger systemen" i alla lösningar är det tre saker och aldrig en fjärde: arkitekturansvar ([[C-117 Arkitekturansvar]]) för teknik- och applikationsperspektivet, alltså vyerna; systemägare per applikation ([[C-071 Applikation]]) inuti varje lösning, under dess lösningsägare; och egna plattformslösningar i IT:s domän, som levererar leveransprodukter mot krav. Aldrig lösningsägare till verksamhetens lösning. Ansvar ([[C-209 Ansvar]]) som skärs på komponent utan någon som äger lösningen är ägarskap över vyer, och det som bara kan beskrivas ur ett perspektiv är ingen lösning.

En lösning är i en fas ([[C-229 Fas]]): under uppbyggnad, i förvaltning, under avveckling eller avvecklad. Fasen säger vilket arbete med lösningen som pågår.

## Motsvarigheter

Motsvarar CapabilityImplementation i Business Architecture Core Metamodel (BACM), den samling resurser och utförare som implementerar en förmåga; lagrets skärpning är att en lösning realiserar exakt en förmåga.

Motsvarar också CapabilityOffer i Value Delivery Modeling Language (VDML™), en organisationsenhets förmåga med de resurser, metoder och personpooler som levererar den.

Förvaltningsobjekt är det ord en förvaltningsmodell byggd på pm3 använder för lösningen som styrobjekt (se Lösningsstyrning, [[C-047 Lösningsstyrning]]). Där äger två objektet tillsammans, en objektägare från verksamheten och en från IT; katalogen har en ägare. pm3 kallar objektet i dag leveransområde, under byggstenen ansvarsområde, och kallade det tidigare objekt.

## Exempel

ett IT-system med sina processer och sin information; en teknisk plattform med sina användare; en tjänst.
