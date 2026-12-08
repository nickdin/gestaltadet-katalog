---
id: C-054
term: Målarkitektur
terms:
  - term: Målarkitektur
    language: sv
    source: catalogue
definition: "arkitekturbeskrivning som avser tidsperspektivet målläge och uttrycker den avsedda arkitekturen hos ett arkitekturobjekt"
generic: "[[C-035 Arkitekturbeskrivning]]"
associative:
  - concept: "[[C-054 Målarkitektur]]"
    label: förfinar
  - concept: "[[C-054 Målarkitektur]]"
    label: prövas mot
---
# C-054 Målarkitektur

**Definition:** arkitekturbeskrivning som avser tidsperspektivet målläge och uttrycker den avsedda arkitekturen hos ett arkitekturobjekt

## Anmärkning

Ett arkitekturobjekt har högst en gällande målarkitektur per tidshorisont och detaljeringsgrad ([[C-038 Detaljeringsgrad]]), och arkitekturen realiseras enligt den. En ny målarkitektur ersätter bara den som har samma arkitekturobjekt, samma tidshorisont och samma detaljeringsgrad. Målarkitekturen för 2028 för lösningen Statistikframställningen hos Myndigheten för föreningsstöd står alltså kvar när lösningsägaren godkänner en för 2030. På vägen dit har objektet noll eller flera transitionsarkitekturer. Domänens målarkitektur förfinar verksamhetens, prövas mot den och använder dess arkitekturelement; det binder nivåerna ihop.

Perspektiven är vyer i målarkitekturen, beskrivna var för sig och i relation till varandra genom korrespondenser. En vy kan saknas eller beslutas senare utan att det blir en annan målarkitektur. Det som finns per perspektiv är principer och referensarkitekturer.

Målarkitekturen skiljer sig från referensarkitekturen, som uttrycker de allmänna valen i samma arkitektur: målarkitekturen uttrycker de bestämda valen. Den beslutar inga principer, för där är valen redan gjorda. Den utformas enligt principer som redan är beslutade, prövas mot dem och hänvisar till dem.

Som dokument är målarkitekturen en bärare ([[C-016 Bärare]]): målen och kraven står i den. Principerna står i referensarkitekturen; mål och krav är ändå inga delar av arkitekturen.

Före valet kan flera förslag till målläge finnas för samma arkitekturobjekt. Varje förslag är en arkitekturbeskrivning ([[C-035 Arkitekturbeskrivning]]) som ännu inte beskriver någon arkitektur, och inget av dem är en målarkitektur. Myndigheten för föreningsstöd har två förslag för lösningen Ansökningshandläggningen: manuell beräkning med en ny mall och automatisk beräkning. När generaldirektören har valt automatiken är det förslaget lösningens målarkitektur, och det andra är avslaget. Objektet har alltså fortfarande högst en målarkitektur för den tidshorisonten och den detaljeringsgraden.

Målbild och viljeinriktning används som synonymer.

## Motsvarigheter

TOGAF: target architecture; finns inte i ISO 42010.

## Exempel

verksamhetens målarkitektur; målarkitekturen för en verksamhetsdomän; målarkitekturen för en lösning.
