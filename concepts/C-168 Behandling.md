---
id: C-168
term: Behandling
terms:
  - term: Behandling
    language: sv
    status: preferred
    source: concept new
  - term: bearbetning
    language: sv
    source: concept change
    status: admitted
definition: åtgärd som utförs på uppgifter, som att samla in, sammanställa, ändra, lämna ut eller radera dem, för ett bestämt behandlingsändamål
associative:
  - concept: '[[C-161 Uppgift]]'
    label: behandlar
  - concept: '[[C-162 Sammanställning]]'
    label: ger upphov till
  - concept: '[[C-163 Behandlingsändamål]]'
    label: har
  - concept: '[[C-157 Verksamhetsbeteende]]'
    label: utförs inom
---
# C-168 Behandling

**Definition:** åtgärd som utförs på uppgifter, som att samla in, sammanställa, ändra, lämna ut eller radera dem, för ett bestämt behandlingsändamål

## Anmärkning

Dataskyddsförordningens artikel 4.2 beskriver behandling som en åtgärd eller kombination av åtgärder beträffande personuppgifter, som insamling, registrering, lagring, bearbetning, användning, utlämning, sammanförande och radering. Här används begreppet för uppgifter ([[C-161 Uppgift]]) i allmänhet, inte bara personuppgifter. Behandlingen har behandlingsändamålet ([[C-163 Behandlingsändamål]]), och grundläggande bedömning och konsekvensbedömning görs per behandling och ändamål. Behandlingen utförs inom ett verksamhetsbeteende ([[C-157 Verksamhetsbeteende]]), det användningssammanhang en myndighets anvisningar för informationsklassning klassar utifrån.

Ett begrepp, ingen elementtyp: en behandling registreras inte som element. Den läses ur det verksamhetsbeteende som utför den och de informationsobjekt beteendet har åtkomst till ([[C-101 har åtkomst till]]). Åtkomsten är ritad eller härledd. Härledd är den när beteendet har åtkomst till ett verksamhetsobjekt ([[C-159 Verksamhetsobjekt]]) som informationsobjektet realiserar ([[C-094 realiseras av]]). Ritad direkt är den där den inte följer av verksamhetsobjektet. Pröva en ansökan har åtkomst till Ärende och når så Ansökan och Förening. Behandlingen "samla in företrädarens personnummer" läses ur beteendets åtkomst till Företrädare, där personnumret är en uppgift. Läget, läser, skriver eller båda, står på åtkomsten ([[0034-beteendet-nar-informationsobjektet-genom-verksamhetsobjektet-och-direkt-atkomsten-foljer-realiseras-av-men-inte-aggregerar|beslut 34]]).

Vem som svarar för en behandling läses ur lagret: informationsägaren för objektet, processägaren ([[C-206 Processägare]]) för beteendet och linjechefen ([[C-207 Linjechef]]) för förekomsterna ([[0035-processagaren-ar-en-roll-linjechefen-ett-begrepp-agandet-skrivs-med-ansvarar-for-typerna-ags-och-forekomsterna-svarar-linjen-for-och-styrobjekten-ags-genom-mandat|beslut 35]]). En behandling som sätter samman uppgifter ger upphov till en sammanställning ([[C-162 Sammanställning]]). Sammanställningen är en representation ([[C-085 Representation]]). En representation har klassen hos de informationsobjekt den visar, den högsta av dem. Den får en egen rad i klassningsförteckningen när den visar mindre eller mer än objekten gör. För sammanställningen gäller att strukturen är informationsägarens och listan linjechefens: linjechefen för den enhet som tar fram sammanställningen svarar för den och beslutar dess rad, och informationsägaren ([[C-167 Informationsägare]]) har kvar strukturansvaret för informationsobjekten den visar. Bearbetning är kartläggningens ord: att lägga till område i ekonomisystemets underlag eller kombinera två kolumner ur Föreningsregistret är en behandling som ger en ny sammanställning.

Paret beteende och informationsobjekt bär tre saker: ändamålet, kravet på tillgänglighet och kravet på spårbarhet. Processägaren ställer de två kraven för sin behandling. Åtgärda en felanmälan hos bostadsbolaget behöver Hyresgäst inom en timme vid en vattenläcka, för telefonnumrets skull. Samma beteende klarar flera dagar utan Hyresavtal. Kraven är inga klasser. Klassen sätts på informationsobjektet och gäller alla förekomster, var de än ligger. Klassen, konfidentialitet och riktighet, är densamma i varje behandling. Kraven står i dokumentationen utanför lagret, som ändamålet. [[0058-nulaget-bar-inga-beslut-ur-informationshanteringens-perspektiv-klassen-fasts-pa-objektet-kraven-pa-behandlingen-och-mangden-gor-aldrig-klassen-hogre|Beslut 58]].

Dokumentationen upprättas ur kartan. Registret över behandling enligt dataskyddsförordningens artikel 30 upprättas ur behandlingarna. Arkivredovisningen och informationshanteringsplanen upprättas ur handlingsslagen och handlingstyperna. Handlingsslaget läses ur verksamhetsbeteendet, och handlingstypen ur paret av aktivitet och representation ([[C-085 Representation]], [[C-200 Gallring]], [[0067-arkivet-har-tva-enheter-handlingsslaget-lases-ur-verksamhetsbeteendet-och-handlingstypen-ar-representationen-redovisad-under-aktiviteten-dar-handlingen-kommer-in-eller-upprattas|beslut 67]]). Ändamål och rättslig grund står i registret över behandling, inte i lagret: lagret ger ankaret, paret beteende och informationsobjekt, och registret säger vad som gäller för det ([[0031-handlingen-ar-representationen-allman-handling-och-gallring-ar-begrepp-forteckningarna-bor-utanfor-lagret-och-lagringsytan-far-vara-fysisk|beslut 31]], som på den punkten ersätter [[0018-uppgift-sammanstallning-och-behandling-ar-begrepp-inte-elementtyper|beslut 18]]). Ändamålet står i registret för att artikel 30 kräver det. Den rättsliga grunden står där för att organisationen väljer det: artikel 30 nämner den inte ([[0075-andamalet-star-i-registret-over-behandling-for-att-lagen-kraver-det-och-den-rattsliga-grunden-for-att-organisationen-valjer-det|beslut 75]]). Innehållet per rad, ändamål, grund och frist, ändras av juridiska skäl utan att arkitekturen gör det. Därför bor det i registret, och lagret bär ingen kopia. Informationshanteringsplanen och arkivredovisningen är bärare ([[C-016 Bärare]]) för de regler de bär; registret över behandling är ett register utan regler. Att lämna ut en handling, ett registerutdrag eller uppgifter för dataportabilitet är behandlingen lämna ut, i det beteende som prövar begäran. Det som lämnas ut är en representation i begärd form ([[0031-handlingen-ar-representationen-allman-handling-och-gallring-ar-begrepp-forteckningarna-bor-utanfor-lagret-och-lagringsytan-far-vara-fysisk|beslut 31]]).

## Motsvarigheter

ArchiMate läser behandlingen ur verksamhetsbeteendet och informationsobjekten.

## Exempel

att dela upp listan över utbetalningar per handläggare och mejla den, att lägga till område i ekonomiunderlaget, att summera felanmälningarna per byggnad, att lämna ut en handling på begäran.
