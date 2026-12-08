---
id: C-073
term: Aktör
terms:
  - term: Aktör
    language: sv
    source: catalogue
definition: "person, team eller organisation som kan agera inom eller mot verksamheten"
kind: element-type
associative:
  - concept: "[[C-032 Arkitekturobjekt]]"
    label: är leverantör till
  - concept: '[[C-138 Verksamhetsgränssnitt]]'
    label: består av
---
# C-073 Aktör

**Definition:** person, team eller organisation som kan agera inom eller mot verksamheten

## Anmärkning

En aktör kan vara den som fastställer styrning ([[C-183 fastställs av]]): en organisation, en organisationsenhet eller ett kollegium som beslutar genom omröstning, till exempel en styrelse. En befattning ([[C-222 Befattning]]) fastställer genom en roll ([[C-074 Roll]]) som den fyller.

Aktören har tre slag i lagret: organisationsenheten ([[C-121 Organisationsenhet]]), teamet ([[C-123 Team]]) och befattningen. Befattningen är katalogens sätt att visa personer, för lagret ritar inga enskilda personer.

En aktör består av ([[C-062 består av]]) sina kanaler ([[C-138 Verksamhetsgränssnitt]]). En kanal som flera enheter delar hör till den aktör som rymmer dem alla.

En person är både aktör och resurs ([[C-122 Resurs]]). Det är två sätt att se samma person. Hen är aktör när katalogen säger vem som agerar, och resurs när katalogen säger vad produktionen har att bemanna med.

## Motsvarigheter

Motsvarar ArchiMates Business Actor. En befattning ([[C-222 Befattning]]) ritas där som en allmän Business Actor, till exempel bovärd.

Aktören som fastställer styrning motsvarar SBVR:s authority.

I Unified Modeling Language (UML) är Actor en roll ([[C-074 Roll]]), inte aktören som spelar den. Aktören syns i UML som en simbana (ActivityPartition) döpt efter en organisation eller en enhet.

Motsvarar Actor och Person i Value Delivery Modeling Language (VDML). En automat som deltagare är där en Actor, här en applikation ([[C-071 Applikation]]) eller utrustning ([[C-090 Utrustning]]).

## Exempel

en person, en befattning, ett team, en organisationsenhet, en extern part.
