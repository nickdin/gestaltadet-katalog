---
id: C-074
term: Roll
terms:
  - term: Roll
    language: sv
    source: catalogue
definition: "det en aktör agerar som inom organisationen, med det ansvar som hör till"
kind: element-type
associative:
  - concept: "[[C-125 Kompetens]]"
    label: kräver
---
# C-074 Roll

**Definition:** det en aktör agerar som inom organisationen, med det ansvar som hör till

## Anmärkning

En roll kräver kompetens ([[C-125 Kompetens]]), och kompetensen hämtas ofta ur en disciplin ([[C-124 Disciplin]]). Ett team eller en organisationsenhet kan verka i flera roller. En roll kan vara den som fastställer styrning ([[C-183 fastställs av]]), chefen för en organisationsenhet. Rollen bär också mandat ([[C-189 Mandat]]): befogenheten att fastställa styrning.

En roll är inte en befattning ([[C-222 Befattning]]), det en person är anställd som. Det som bär ansvar ([[C-209 Ansvar]]) eller mandat, eller som utför något i ett beteende, är en roll. Befattningen bär ingetdera. Den fyller rollen, och det skrivs med tilldelas ([[C-096 tilldelas]]). Utformningen eller styrningen pekar ut rollen, och organisationen bestämmer vilken befattning som fyller den. Arbetsordningen hos Myndigheten för föreningsstöd säger att enhetschefen beslutar om stöd upp till ett basbelopp. Handläggningen Pröva en ansökan pekar ut rollen den som beslutar, och befattningen enhetschef fyller den.

Något ägs på tre sätt, och en regel säger när något får en ägarroll. Ett styrmedel eller en bärare ägs av den som fastställt det ([[C-183 fastställs av]]). Ett styrobjekt, verksamheten, en domän, en portfölj, en lösning, ägs av den som har mandatet ([[C-189 Mandat]]) över det. Ett arkitekturelement får en ägarroll som egen typ bara när ett regelverk utanför katalogen frågar vem som svarar per element: informationsobjektet har informationsägaren ([[C-167 Informationsägare]]), verksamhetsbeteendet processägaren ([[C-206 Processägare]]), båda skrivna med ansvarar för ([[C-208 ansvarar för]]). Allt annat ägs genom det som rymmer det. Linjechefen ([[C-207 Linjechef]]) är begreppet för förekomsterna, som katalogen inte ritar.

## Motsvarigheter

Motsvarar ArchiMates Business Role.

Motsvarar Actor i Unified Modeling Language (UML), som UML självt definierar som en roll en användare eller ett annat system spelar mot subjektet. Ett annat system är en applikation ([[C-071 Applikation]]), och aktören ([[C-073 Aktör]]) som spelar rollen ritas inte där. Simbanan (ActivityPartition) är rollen när den är döpt efter en. Det gäller också när simbanan bär en befattnings namn, för den som utför stegen är rollen.

Value Delivery Modeling Language (VDML) har en roll per samverkanstyp: Performer i en CapabilityMethod, Party i ett BusinessNetwork och Member i en Community, och RoleDefinition i rollbiblioteket. Alla är rollen. VDML kallar också Position i en OrgUnit en roll. Den är befattningen ([[C-222 Befattning]]) när OrgUnit är en organisationsenhet, och rollen när OrgUnit är ett team eller ett forum.

Motsvarar Role i ARIS, som utför steg i en process. ARIS Role rymmer också den allmänna befattningen, som enhetschef.

## Exempel

den som beslutar i en handläggning, handläggare i Pröva en ansökan, processägare, linjechef, lösningsägare, initiativets ägare.
