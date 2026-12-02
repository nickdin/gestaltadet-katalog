# Brinkstadsbostäder lägger områdeskontoren inuti Teknik: IT-chefen bedömer, vd beslutar, målarkitekturen gäller bolaget och kundcenter stannar i Uthyrning

Beslutat av Nicklas 2 december 2026, när exemplet Brinkstadsbostäder skulle få sitt andra steg, flytten från nuläget till en målarkitektur (#167).

## Sammanhang

[[0052-bada-exemplen-bar-fynd-med-flit-varje-exempel-visar-ocksa-en-skillnad-som-inte-ar-ett-fynd-och-exemplen-byggs-i-tre-steg-fran-nulage-till-malarkitektur|Beslut 52]] sade att exemplen byggs i tre steg och att steg två är flytten: en målarkitektur (`C-054`) där en svaghet är löst, och en gapanalys (`C-105`) som visar vad som tillkommer och upphör. Svagheten som flyttas ligger i lösningen Felhanteringen hos Brinkstadsbostäder. Exemplet kallar den Felanmälan tills namnen är bytta (#264). Teknisk chef äger lösningen, och bovärdarna arbetar på tre områdeskontor vars chefer lyder direkt under vd. Tar en åtgärd åtta dagar kan bara vd väga fler bovärdar mot en ändrad process.

[[0054-fynd-blir-inget-begrepp-ett-hinder-for-livskraften-ar-en-avvikelse-dar-en-princip-ar-faststalld-och-en-bedomning-dar-ingen-ar-det|Beslut 54]] sade att flytten börjar i en bedömning (`C-185`) och ett styrbeslut (`C-019`), eftersom bolaget inte har fastställt någon princip för hur ansvaret delas in. Exemplet sade bara att den som har arkitekturansvaret (`C-117`) gör bedömningen. [[0070-produktionen-ska-ligga-i-losningens-hemdoman-men-behover-inte-spegla-formagorna-delningen-visas-alltid-och-vags-mot-den-narmaste-agare-som-haller-bada|Beslut 70]] gav fyra vägar ur en delning. Ärendet var skrivet före det och nämnde två.

Frågorna avgjordes på fallet: kranen som droppar i Åbrinken och tar åtta dagar att laga.

## Beslut

- **Bolaget lägger de tre områdeskontoren som domäner inuti Teknik.** Varje kontor är fortfarande en verksamhetsdomän (`C-008`) med egen kontorschef, egna bovärdar och egen ram. Kontorschefen lyder under teknisk chef och inte under vd. Teknisk chef håller då både utformningen och produktionen, och målet fem arbetsdagar får en ägare under vd.
- **Vägen är den tredje av de fyra i [[0070-produktionen-ska-ligga-i-losningens-hemdoman-men-behover-inte-spegla-formagorna-delningen-visas-alltid-och-vags-mot-den-narmaste-agare-som-haller-bada|beslut 70]]: en ägare sätts över båda.** Ägaren kan vara en ny chef eller en som redan finns. Här är det teknisk chef. Priset en nivå till gäller då kontoren och inte hela bolaget. Vägarna är fortfarande fyra.
- **IT-chefen bär arkitekturansvaret (`C-117`) för hela bolaget åt vd och gör bedömningen.** Bolaget har 90 anställda och ingen arkitekt. Arkitekturansvaret är ett ansvar som någon bär och ingen egen tjänst. IT-chefen räknar inför affärsplanen avvägningarna om lösningen som gick till vd under året: elva, med tre veckors väntan i snitt. Bedömningen är att ordningen är en svaghet.
- **Vd fattar styrbeslutet.** Vd är den närmaste ägare som håller både tekniken och kontoren. Styrelsen har delegerat den löpande förvaltningen till vd i vd-instruktionen och får veta beslutet.
- **Målarkitekturen och gapanalysen gäller verksamheten Brinkstadsbostäder, sedd ur styrningen.** Lösningen är densamma efter flytten: processen, bovärdarna, appen och modulen. Det som ändras är bolagets indelning. IT-chefen tar fram målarkitekturen, och vd fastställer den (`C-183`).
- **Gapanalysen säger tre saker.** Det här upphör: områdeskontoren som domäner direkt under vd. Det här tillkommer: områdeskontoren som domäner inuti Teknik, där teknisk chef sätter kontorens ramar och ansvarar för målet fem arbetsdagar. Det här är oförändrat: lösningen, bovärdarna på sina kontor, kontorschefen som linjechef (`C-207`), attesträtten och kundcenter. Åtta domäner under vd blir fem.
- **Priset står i exemplet.** I nuläget kan ingen ta pengarna för en ny version av appen till fler bovärdar. Efter flytten kan teknisk chef det. Skyddet för morgondagen ligger hos teknisk chef själv, och vd följer upp balansen varje kvartal. Teknisk chef får mer att hålla ihop, och kontorscheferna kommer ett steg längre från vd.
- **Kundcenter stannar i Uthyrning.** Kundcenter tar emot de felanmälningar som inte kommer i appen och lyder under uthyrningschefen. Det är en delning som står kvar. Den väger lätt: steget är ett enda och lika varje gång, och ingen avvägning om kundcenter gick till vd under året. Vd skriver det som ett styrbeslut med skäl och prövar det igen om ett år.
- **Flytten är ett initiativ (`C-012`), Områdeskontoren till Teknik.** Vd startar det och utser teknisk chef till ägare. Initiativet ger attestordningen en ny text, lägger kontorens budgetar under Teknik och slutar vid årsskiftet. Flytten görs i ett steg, utan transitionsarkitektur.
- **Initiativet står i bolagets portfölj (`C-011`), bredvid stambytena.** Det ändrar domäner som fyra chefer äger och ryms därför inte i någon lösnings ram. Det kostar knappt några pengar och tävlar om teknisk chefs tid. Bolaget kallar portföljen investeringsportföljen.
- **Flytten får två ritningar i `layout/Exempel`.** Den ena visar domänindelningen i målläget. Den andra visar gapet, med var sin färg för det som upphör och det som tillkommer, och med delningen mot kundcenter markerad. De ritas i ett eget ärende efter nulägets ritningar (#165).
- **Nuläget står kvar i exemplet.** Flytten har ett eget avsnitt efter Organisation och domäner.

## Övervägda alternativ

- **Bovärdarna lämnar kontoren och läggs under teknisk chef.** Kontorschefen förlorar då sin personal, och närheten till området blir svagare. Avvisat.
- **Lösningen skärs i tre, en per kontor.** Hyresgästerna får olika processer, och bolaget betalar tre utformningar. Avvisat.
- **En ny förvaltningschef sätts över tekniken och kontoren.** Hela bolaget får en nivå till, fast en chef som redan finns kan hålla båda halvorna. Avvisat.
- **Vd fastställer regeln om fyrtio öppna felanmälningar och flyttar inget.** Den stora frågan går fortfarande till vd, och gapanalysen hade bara visat en ny regel. Avvisat.
- **Den valda vägen räknas som en femte väg.** Den är ett fall av den tredje, och [[0070-produktionen-ska-ligga-i-losningens-hemdoman-men-behover-inte-spegla-formagorna-delningen-visas-alltid-och-vags-mot-den-narmaste-agare-som-haller-bada|beslut 70]] står kvar med fyra. Avvisat.
- **Målarkitekturen gäller lösningen.** Lösningen ändras inte, och en gapanalys av den hade varit tom. Avvisat.
- **En konsult gör bedömningen.** Läsaren hade då inte sett att någon i bolaget bär arkitekturansvaret. Avvisat.
- **Kundcenters mottagning flyttas till Teknik.** Delningen väger lätt, och exemplet visar bättre att en flytt inte behöver lösa allt. Avvisat.
- **Ett nytt organisationsschema ritas för målläget.** Det säger samma sak som domänindelningen efter flytten. Avvisat.

## Konsekvenser

- Ingen definition ändras.
- `docs/exempel/brinkstadsbostader.md` har fått avsnittet Flytten. IT-chefen står som den som bär arkitekturansvaret, och den tredje vägen rymmer både en ny förvaltningschef och teknisk chef.
- Exemplet har nu två initiativ: stambytet, som ändrar husen, och Områdeskontoren till Teknik, som ändrar styrningen.
- Två avvägningar är påhittade för exemplets skull: elva avvägningar med tre veckors väntan, och att ingen gällde kundcenter.
- Myndigheten för föreningsstöd säger fortfarande den som har arkitekturansvaret, utan att namnge någon.
- Exemplet säger investeringsportföljen om bolagets enda portfölj. Namnet står kvar som bolagets eget ord.
