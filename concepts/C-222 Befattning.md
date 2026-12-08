---
id: C-222
term: Befattning
terms:
  - term: Befattning
    language: sv
    status: preferred
    source: concept new
  - term: yrkesroll
    language: sv
    source: concept change
    status: admitted
  - term: position
    language: sv
    source: concept change
    status: admitted
definition: det en person är anställd som i en organisation
generic: '[[C-073 Aktör]]'
associative:
  - concept: '[[C-074 Roll]]'
    label: fyller
---
# C-222 Befattning

**Definition:** det en person är anställd som i en organisation

## Anmärkning

En befattning är katalogens sätt att visa personer. Lagret ritar inga enskilda personer. Det ritar det de är anställda som: en handläggare, en enhetschef, en bovärd. Befattningen följer organisationen. Den som leder organisationen bestämmer vilka befattningar som finns, och en person får sin befattning genom anställningen. Registrerad är befattningen ett element av typen aktör ([[C-073 Aktör]]).

En befattning bär varken mandat ([[C-189 Mandat]]) eller ansvar ([[C-209 Ansvar]]). Den fyller roller ([[C-074 Roll]]), och rollen bär dem. Arbetsordningen säger vilken befattning som fyller vilken roll. Att en befattning fyller en roll skrivs med tilldelas ([[C-096 tilldelas]]) från befattningen till rollen.

Ett prov skiljer de två. Det som bär ansvar eller mandat, eller som utför något i ett beteende, är en roll. Det någon är anställd som är en befattning. Ofta har de samma namn: befattningen handläggare fyller rollen Handläggare i en handläggning.

Befattningen och rollen ändras av olika skäl och av olika ägare. Får en gruppchef besluta om större belopp ändras arbetsordningen, men inte handläggningen. Kräver handläggningen två som beslutar ändras utformningen, men ingen får en ny befattning.

En person kan fylla en roll utan att befattningen gör det. En handläggare som utses till ägare av ett initiativ ([[C-012 Initiativ]]) har mandatet över initiativet. De andra handläggarna har det inte. Man behöver alltså inte vara chef för att ha ett mandat.

En befattning kan vara allmän eller höra till en enhet: enhetschef, och chef för en viss enhet. Den snävare specialiserar ([[C-063 specialiserar]]) den allmännare, och lagret ritar den nivå som påståendet gäller.

Befattningen kräver ingen kompetens ([[C-125 Kompetens]]) själv. Kravprofilen för en befattning är summan av det som rollerna den fyller kräver. Kräver profilen något som ingen roll kräver saknas en roll i utformningen.

Yrkesroll och position är tillåtna termer.

## Motsvarigheter

Value Delivery Modeling Language (VDML) har Position, en plats i en organisationsenhet. VDML kallar den en roll, men beskriver det någon är anställd som: den följer tjänstens benämning, den kan stå tom, och den fyller roller i annan samverkan. Position i en organisationsenhet motsvarar därför befattningen. I ett team ([[C-123 Team]]) eller ett forum ([[C-156 Forum]]) är Position en roll ([[C-074 Roll]]), för ingen anställs som en plats där.

ARIS har Position, den enskilda platsen som personer bemannar. Den motsvarar befattningen. En allmän befattning, som enhetschef, är i ARIS en Role.

ArchiMate har ingen egen typ för befattningen. Den ritas som en allmän Business Actor, och den tilldelas en Business Role. Befattningen bovärd är en Business Actor. Rollen som bedömer och åtgärdar en felanmälan är en Business Role.

En simbana som bär en befattnings namn är rollen, inte befattningen. Simbanan säger vem som utför stegen, och det som utför något i ett beteende är en roll. Det gäller Lane i Business Process Model and Notation (BPMN) och ActivityPartition i Unified Modeling Language (UML).

## Exempel

Enhetschef, gruppchef, ekonomichef och handläggare hos Myndigheten för föreningsstöd; bovärd, kontorschef och teknisk chef hos Brinkstadsbostäder.

Chefen för Bidragsenheten har en befattning, enhetschef. Den fyller tre roller: domänens ägare, lösningsägare och linjechef.
