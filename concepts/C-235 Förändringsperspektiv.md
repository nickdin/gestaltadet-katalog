---
id: C-235
term: Förändringsperspektiv
terms:
  - term: Förändringsperspektiv
    language: sv
    status: preferred
    source: concept new
definition: arkitekturperspektiv som avser verksamhetens tidsbegränsade förändringsinsatser, det de lämnar ifrån sig och portföljerna där de vägs mot varandra
covers:
  - '[[C-012 Initiativ]]'
  - '[[C-011 Portfölj]]'
  - '[[C-171 Leverabel]]'
generic: '[[C-036 Arkitekturperspektiv]]'
authorship:
  definition:
    state: ai-approved
    approved: 2026-12-09
    wording: e552aaee6cd66f1b6e6debf063005a2fc7f1596576ae3113c724e84b5a0a3958
---
# C-235 Förändringsperspektiv

**Definition:** arkitekturperspektiv som avser verksamhetens tidsbegränsade förändringsinsatser, det de lämnar ifrån sig och portföljerna där de vägs mot varandra

## Anmärkning

Ett av de sju perspektiven. Det rymmer arbetet som förändrar verksamheten och har ett slut: initiativen ([[C-012 Initiativ]]), leverablerna ([[C-171 Leverabel]]) som initiativen lämnar ifrån sig och portföljerna ([[C-011 Portfölj]]) där initiativen vägs mot varandra.

Det initiativen ändrar står kvar i sitt eget perspektiv. Förmågan står i strategiperspektivet ([[C-108 Strategiperspektiv]]) och applikationen i applikationsperspektivet ([[C-110 Applikationsperspektiv]]). Relationerna går ändå mellan perspektiven, och ett diagram kan visa initiativet bredvid förmågan det utvecklar och applikationen som leverabeln blir.

Arbetet finns för att åstadkomma en verksamhetsförändring ([[C-172 Verksamhetsförändring]]). Förändringen är ingen typ här. Den är skillnaden mellan nuläget och målbilden, och gapanalysen ([[C-105 Gapanalys]]) visar den.

Det löpande arbetet med en lösning hör inte hit. När IT rättar ett fel i Ärendesystemet är det vidmakthållande ([[C-224 Vidmakthållande]]) som lösningens ram betalar, och inget initiativ. Ett vidmakthållande som görs som initiativ hör hit, till exempel bytet av det uttjänta Ärendesystemet.

Verksamhetsarkitekturen håller perspektivet, liksom verksamhet och upplevelse.

## Motsvarigheter

Motsvarar ArchiMate 3.2:s implementations- och migrationslager, som heter Implementation and Migration Domain i ArchiMate 4. Work Package är initiativet och Deliverable leverabeln. Plateau är ett läge som en arkitekturbeskrivning med ett tidsperspektiv ([[C-037 Tidsperspektiv]]) uttrycker, och Gap är gapanalysen. Ingen av de två är ett element i katalogen. Implementation Event har ingen motsvarighet: ett initiativs tidpunkter står i dess plan.

## Exempel

Hos Myndigheten för föreningsstöd: utvecklingsportföljen, initiativet Automatisk beräkning av verksamhetsbidraget och dess leverabel Beräkningstjänsten med hämtning ur registret.
