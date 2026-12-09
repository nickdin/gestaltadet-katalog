---
id: C-012
term: Initiativ
terms:
  - term: Initiativ
    language: sv
    source: catalogue
definition: "tidsbegränsad förändringsinsats med definierat slut"
kind: element-type
partitive: '[[C-011 Portfölj]]'
associative:
  - concept: '[[C-172 Verksamhetsförändring]]'
    label: åstadkommer
  - concept: '[[C-069 Verksamhetsförmåga]]'
    label: utvecklar
  - concept: '[[C-017 Mål]]'
    label: prövas mot
---
# C-012 Initiativ

**Definition:** tidsbegränsad förändringsinsats med definierat slut

## Anmärkning

Ett initiativ är det som flyttar verksamheten mot dess inriktning, och kartan ska kunna visa vad som pågår och vad det ändrar. Det är en elementtyp i förändringsperspektivet ([[C-235 Förändringsperspektiv]]), bredvid leverabeln och portföljen. Ett projekt registreras som ett initiativ ([[C-013 Projekt]]). Initiativet är också ett styrobjekt ([[C-003 Styrobjekt]]), se initiativstyrning ([[C-045 Initiativstyrning]]).

Initiativet utvecklar en verksamhetsförmåga ([[C-069 Verksamhetsförmåga]]) och prövas mot ett mål ([[C-017 Mål]]). Automatisk beräkning av verksamhetsbidraget utvecklar Beräkning av bidrag och prövas mot effektmålet att handläggningstiden sjunker med en timme per ärende. I lagret skrivs båda med relationstypen påverkar ([[C-102 påverkar]]). Det initiativet lämnar ifrån sig är dess leverabel ([[C-171 Leverabel]]). Leverabeln realiseras av ([[C-094 realiseras av]]) initiativet. Portföljen ([[C-011 Portfölj]]) aggregerar sina initiativ.

Ett initiativ kan bestå av ([[C-062 består av]]) initiativ. En del är ett eget initiativ när den har en egen ägare och en egen ram. Automatisk beräkning ändrar både Ansökningshandläggningen och Registerförvaltningen. Får delen i Registerförvaltningen en egen ägare och en egen ram är den ett initiativ i Automatisk beräkning. En sprint eller en uppgift utan egen ägare registreras inte. Den står i initiativets plan.

Verksamhetsuppföljningen kallar ofta initiativen uppdrag: ett projekt, ett utvecklingsuppdrag, en förbättring registreras som initiativ. Ett tidsbundet arbete som inte förändrar verksamheten är inget initiativ. Det är ett ärende i en handläggning ([[C-160 Handläggning]]).

Två prov sorterar ett beställt arbete. Förändrar arbetet verksamheten? Då är det ett initiativ. Annars är det ett ärende, och det som lämnas är en leverans av en produkt ([[C-014 Produkt]]). Produktens slag följer vad mottagaren gör med den. Vem som beställde arbetet avgör varken sorten eller slaget.

Ett regeringsuppdrag kan därför vara tre saker. Regeringen ger Myndigheten för föreningsstöd i uppdrag att utreda hur stödet når små föreningar. Inget förändras hos myndigheten, och uppdraget är ett ärende i handläggningen Besvara ett regeringsuppdrag. Regeringen bedömer stödet med rapporten. Rapporten är en leverans av produkten Utredning åt regeringen, ett bedömningsunderlag ([[C-221 Bedömningsunderlag]]). Nästa utredning är en ny leverans av samma produkt. Regeringen ger myndigheten i uppdrag att införa ett nytt stöd till ungdomsföreningar. Myndigheten bygger handläggningen och ändrar Ärendesystemet. Det arbetet är ett initiativ. Slutredovisningen till regeringen om hur införandet gick är en leverans av ett bedömningsunderlag. Regeringen ger myndigheten i uppdrag att under ett år ge kommunerna en vägledning om hur de prövar föreningsbidrag. Kommunernas handläggare prövar sina bidrag med vägledningen. Den är en leveransprodukt ([[C-174 Leveransprodukt]]) mot kommunerna, fast regeringen beställde den.

Den som ger initiativet dess ram ([[C-210 Ram]]) startar det och utser dess ägare. Det är en delegation ([[C-214 Delegation]]). Portföljens ägare gör det för initiativen i portföljen. En lösningsägare gör det för ett initiativ som ryms i lösningens egen ram, och det initiativet får ingen egen rad i portföljen: det ryms i lösningens rad. Ett initiativ får en egen rad när det behöver något lösningsägaren inte har: pengar utöver lösningens ram, eller en ändring i någon annans lösning.

Initiativets ägare beslutar om arbetet, alltså hur det läggs upp inom ramen och kraven, och svarar för att leverabeln blir klar. Ägaren till lösningen ([[C-055 Lösning]]) som ändras ställer kraven ([[C-021 Krav]]) på leverabeln och tar emot den. Lösningens ägare svarar också för effekten, för effekten uppstår i lösningen när initiativet är slut. Ryms kraven inte i ramen avgör den som satte ramen: antingen höjer hen ramen, eller så sänker lösningsägaren kravet. Initiativets ägare stryker inga krav. Är två lösningsägare oense avgör ägaren till det styrobjekt som omsluter båda.

Ett initiativ som bygger en ny lösning behöver någon som tar emot den. Den som startar initiativet utser därför samtidigt den blivande lösningsägaren, som ställer kraven från början. I ett initiativ utan mottagande ägare ställer ingen kraven, och ingen tar emot leverabeln.

I ett projekt ([[C-013 Projekt]]) är beställaren initiativets ägare. Projektledaren leder arbetet åt ägaren och har inget eget mandat. Styrgruppen är ett forum ([[C-156 Forum]]): den ger råd och kan komma överens, men den beslutar inte. Beslutar styrgruppen i praktiken om omfattningen ersätter den ett mandat som saknas, på samma sätt som objektforumet i Lösningsstyrning ([[C-047 Lösningsstyrning]]).

Arbetet med en lösning ([[C-055 Lösning]]) är av fem slag: vidmakthållande ([[C-224 Vidmakthållande]]), vidareutveckling ([[C-225 Vidareutveckling]]), nyutveckling ([[C-226 Nyutveckling]]), avveckling ([[C-227 Avveckling]]) och innovation ([[C-228 Innovation]]). Slagen skiljs på vad arbetet gör med lösningen. Vidareutveckling, nyutveckling, avveckling och innovation görs alltid som initiativ. Vidmakthållande görs oftast löpande och är då inget initiativ. Ett stort vidmakthållande görs som ett initiativ. Myndigheten för föreningsstöd byter det uttjänta Ärendesystemet mot en ny applikation. Bytet ändrar inte vad lösningen ska göra. Men det förändrar lösningens teknik och har ett slut, och det är ett initiativ. Ett initiativ kan rymma arbete av två slag. Vilket arbete som pågår i vilket skede av lösningens liv står i Fas ([[C-229 Fas]]).

Gränsen mellan förvaltning och portfölj går inte mellan vidareutveckling och nyutveckling. Den går där lösningens ram tar slut. Ett initiativ som håller en lösning i skick vägs i portföljen på en risk ([[C-186 Risk]]) som undviks, inte på ett effektmål ([[C-170 Effektmål]]).

Initiativet bär inga alternativ. Två utformningar som vägs mot varandra före ett val är förslag till målläge för lösningen ([[C-054 Målarkitektur]]), och initiativet startar när valet är gjort. Automatisk beräkning blev ett initiativ först när generaldirektören hade valt den framför en ny mall. Ett försök som ska avgöra valet är däremot innovation.

## Motsvarigheter

Motsvarar ArchiMates Work Package. ArchiMate använder Work Package också för en sprint, en uppgift och en projektportfölj. I katalogen är bara en del med egen ägare och egen ram ett initiativ, och projektportföljen är en portfölj ([[C-011 Portfölj]]).

Initiative i Business Architecture Core Metamodel (BACM) är ett initiativ, och dess Change den verksamhetsförändring ([[C-172 Verksamhetsförändring]]) initiativet åstadkommer.

Initiativet är inte Business Motivation Models Course of Action, vägvalet, som är ett styrbeslut ([[C-019 Styrbeslut]]); initiativet är arbetet som genomför vägvalet.

## Exempel

Automatisk beräkning av verksamhetsbidraget hos Myndigheten för föreningsstöd: vidareutveckling som rör två lösningar och står i portföljen. Bidragsenhetens nya mallar för kompletteringsbegäran: vidareutveckling inom lösningens egen ram. Ett försök på åtta veckor som prövar om ansökningar kan förgranskas maskinellt: innovation. Bytet av det uttjänta Ärendesystemet: vidmakthållande som görs som ett initiativ.
