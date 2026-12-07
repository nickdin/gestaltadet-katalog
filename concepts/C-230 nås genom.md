---
id: C-230
term: nås genom
terms:
  - term: nås genom
    language: sv
    status: preferred
    source: concept new
definition: relationstyp som anger vilket gränssnitt en tjänst görs tillgänglig i
kind: relation-type
key: reached_through
---
# C-230 nås genom

**Definition:** relationstyp som anger vilket gränssnitt en tjänst görs tillgänglig i

## Anmärkning

Relationen går från tjänsten till gränssnittet, inom samma slag. En verksamhetstjänst ([[C-127 Verksamhetstjänst]]) nås genom ett verksamhetsgränssnitt ([[C-138 Verksamhetsgränssnitt]]), en applikationstjänst ([[C-128 Applikationstjänst]]) genom ett applikationsgränssnitt ([[C-139 Applikationsgränssnitt]]) och en tekniktjänst ([[C-129 Tekniktjänst]]) genom ett teknikgränssnitt ([[C-140 Teknikgränssnitt]]).

En tjänst får ha flera gränssnitt, och ett gränssnitt får ge flera tjänster. Anta att applikationstjänsten Slå upp förening hos Myndigheten för föreningsstöd nås genom både ett API och en sökbild. Stänger myndigheten API:et finns tjänsten kvar i sökbilden.

Relationen säger var tjänsten finns, inte vem som ger den. Föreningsregistret realiserar ([[C-094 realiseras av]]) Slå upp förening, och API:et är en del av Föreningsregistret ([[C-062 består av]]).

## Motsvarigheter

ArchiMate säger samma sak med Assignment, men från gränssnittet till tjänsten. Exporten vänder inga relationer, så nås genom följer inte med till ArchiMate.
