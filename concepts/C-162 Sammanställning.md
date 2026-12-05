---
id: C-162
term: Sammanställning
terms:
  - term: Sammanställning
    language: sv
    status: preferred
    source: concept new
definition: representation som satts samman av uppgifter ur ett eller flera informationsobjekt för ett bestämt ändamål
generic: '[[C-085 Representation]]'
associative:
  - concept: '[[C-161 Uppgift]]'
    label: sätter samman
---
# C-162 Sammanställning

**Definition:** representation som satts samman av uppgifter ur ett eller flera informationsobjekt för ett bestämt ändamål

## Anmärkning

En sammanställning är en lista, en rapport eller ett utdrag. Den är alltid en representation ([[C-085 Representation]]), aldrig ett informationsobjekt ([[C-060 Informationsobjekt]]). Informationsmodellen visar det verksamheten behöver hålla reda på, inte i vilken lista eller fil det står.

Ändamålet avgör vilka uppgifter ([[C-161 Uppgift]]) som ingår i sammanställningen. Ändamålet kommer från den behandling ([[C-168 Behandling]]) som gav upphov till sammanställningen: det är dess behandlingsändamål ([[C-163 Behandlingsändamål]]), dataskyddets ändamål, inte styrningens ([[C-022 Ändamål]]).

Ett begrepp, ingen elementtyp. I lagret står en sammanställning som en representation, och den ger form åt varje informationsobjekt som dess uppgifter kommer ur, ett eller flera. Förteckningen över alla föreningars företrädare hos Myndigheten för föreningsstöd är en Excelfil med uppgifter ur Företrädare och Förening, och den ger form åt de två. Uppgifterna i en sammanställning är uppgifter i de informationsobjekt den ger form åt.

Mellan två informationsobjekt används associeras med ([[C-099 associeras med]]), specialiserar ([[C-063 specialiserar]]), består av ([[C-062 består av]]) och aggregerar ([[C-100 aggregerar]]) som i en vanlig informationsmodell. Ingen av dem är ett tecken på en sammanställning. Sammanställningen känns igen på att den är en representation.

Strukturen är informationsägarens, och listan är linjechefens. Informationsägaren ([[C-167 Informationsägare]]) har strukturansvaret: vad informationsobjektet innehåller, dess klass och vilka beteenden som får använda det. Linjechefen ([[C-207 Linjechef]]) för den enhet som tar fram en sammanställning svarar för den: att den är rätt, skyddas och sprids rätt. Chefen för Analysenheten svarar så för rapporten Utbetalningar per kommun, och chefen för Bidragsenheten är fortfarande informationsägare för Utbetalning. Den som tar fram en sammanställning blir inte informationsägare.

Den som gör en ny sammanställning ur en annans informationsobjekt har gjort en behandling. Den nya sammanställningen har klassen hos de informationsobjekt den visar, den högsta av dem. Att läsa källorna är en behandling inom deras ägares beslut ([[0035-processagaren-ar-en-roll-linjechefen-ett-begrepp-agandet-skrivs-med-ansvarar-for-typerna-ags-och-forekomsterna-svarar-linjen-for-och-styrobjekten-ags-genom-mandat|beslut 35]]).

Något framräknat är ett informationsobjekt bara när verksamheten hanterar det som en egen sak. Riskindikator per förening är ett sådant, eftersom tillsynen väljer sitt stickprov ur den. Det är då ett vanligt informationsobjekt, utan särskilt begrepp och utan särskild relation. Summor modelleras inte: stödet räknar fram dem.

Klassen sätts på informationsobjektet och gäller alla förekomster, var de än ligger. En representation har klassen hos de informationsobjekt den visar, den högsta av dem. Den får en egen rad i klassningsförteckningen när den visar mindre eller mer än objekten gör. Linjechefen för enheten som tar fram sammanställningen beslutar raden.

Mängden ensam höjer aldrig klassen. Förteckningen över alla föreningars företrädare visar varken mindre eller mer än Företrädare. Den har samma konfidentialitet som Företrädare och får ingen egen rad. Att uppgifterna är många höjer i stället kravet på lagringsytan ([[C-165 Lagringsyta]]) där förteckningen ligger. En lägre rad får sammanställningen när den visar mindre än objekten. Mätvärde hos Brinkstadsbostäder är känslig, för värdena per lägenhet visar när någon är hemma. Rapporten Förbrukning per byggnad visar bara summor och får en egen rad, öppen. En lista får en högre rad bara när den visar något som ingen enskild förekomst visar och som inte är modellerat.

Förteckningen över utsatta roller hos bostadsbolaget är en sammanställning: en fil som ger form åt Utsatt roll. Den säger vilka anställda som är utsatta för hot. Det är modellerat: Utsatt roll är ett informationsobjekt, eftersom bolaget hanterar de rollerna för sig. Förteckningen visar därför varken mindre eller mer än Utsatt roll. Den har klassen hos Utsatt roll och får ingen egen rad.

Att förteckningen finns i ett enda exemplar gör den inte till en förekomst. Typen är det verksamheten talar om och ställer krav på. Förekomsten är listan som den ser ut just nu, och den skiljs från nästa version genom den identifierande uppgiften, versionsdatumet. Samma mönster gäller förteckningen över alla föreningars företrädare. Det gäller också en blankett: Ansökningsblankett är handlingstypen, den enskilda ansökan förekomsten ([[0040-nivan-i-en-klass-beror-pa-vardet-i-en-uppgift-varsta-fallet-galler-eller-delmangden-blir-ett-eget-informationsobjekt-och-en-forteckning-i-ett-exemplar-ar-anda-en-typ|beslut 40]]).

Ett datalager är en lagringsyta ([[C-165 Lagringsyta]]) som en applikation tillhandahåller, och det äger ingen information. Funktionen Ta fram statistik, som läser kärnprocessens objekt in i datalagret och sätter samman dem, har en egen processägare. Den processägaren är informationsägare till de informationsobjekt som räknas fram där, som Riskindikator per förening. Källornas klass är ingång till deras klass, som sätts för sig ([[0035-processagaren-ar-en-roll-linjechefen-ett-begrepp-agandet-skrivs-med-ansvarar-for-typerna-ags-och-forekomsterna-svarar-linjen-for-och-styrobjekten-ags-genom-mandat|beslut 35]]). Representationerna i datalagret är inga sammanställningar. De är samma informationsobjekt i en ny form, ordnade för fler frågor än en. [[C-165 Lagringsyta]] säger vad som gör dem till harmoniserad data ([[0072-harmoniserad-data-ar-en-egenskap-hos-representationerna-pa-en-lagringsyta-och-inget-begrepp-syftet-ar-uppfoljning-av-verksamheten-och-dataharmonisering-ar-en-del-av-formagan-som-behover-den|beslut 72]]). Rapporterna ur datalagret, som Utbetalningar per kommun, är sammanställningar, och chefen för Analysenheten svarar för dem som linjechef.

Ett informationsområde ([[C-198 Informationsområde]]) samlar hela informationsobjekt som hör ihop. Sammanställningen är en representation, satt samman av uppgifter för ett ändamål. Datakategorin ([[C-201 Datakategori]]) sitter på informationsobjektet. En sammanställning har därför ingen datakategori.

Den potentiella handlingen i tryckfrihetsförordningen 2 kap. 6 § är en sammanställning som myndigheten kan göra tillgänglig med rutinbetonade åtgärder men ännu inte har tagit fram. Ett registerutdrag och en fil för dataportabilitet är sammanställningar som myndigheten upprättar på begäran. De är representationer ([[C-085 Representation]]), och formatkravet gäller dem. Arkivredovisningen ordnar handlingen under den process som upprättade den.

## Motsvarigheter

SDMN:s isCollection, flera av samma, är en sammanställning först när verksamheten hanterar samlingen som en enhet för ett ändamål, som förteckningen över alla företrädare; annars är "flera" bara många-änden på relationen mellan informationsobjekten ([[0023-regeln-anger-vad-som-ska-galla-kravet-ar-en-sorts-regel-katalogen-ar-organisationens-ordlista-och-sbvr-tas-in-med-faststalls-av-som-relationstyp|beslut 23]]).

## Exempel

förteckningen över alla föreningars företrädare, månadsuppföljningen av hyresfordringar per område, distributionslistan för nyhetsbrevet.
