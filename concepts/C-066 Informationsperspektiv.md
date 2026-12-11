---
id: C-066
term: Informationsperspektiv
terms:
  - term: Informationsperspektiv
    language: sv
    source: catalogue
definition: arkitekturperspektiv som avser den information och de data verksamheten hanterar och sambanden mellan dem
covers:
  - "[[C-060 Informationsobjekt]]"
  - "[[C-085 Representation]]"
  - "[[C-198 Informationsområde]]"
generic: "[[C-036 Arkitekturperspektiv]]"
---
# C-066 Informationsperspektiv

**Definition:** arkitekturperspektiv som avser den information och de data verksamheten hanterar och sambanden mellan dem

## Anmärkning

Ett av de åtta perspektiven: strategi, verksamhet, information, applikation, teknik, upplevelse, förändring och begrepp.

Begreppen hör inte hit. Vad verksamheten menar med förening och företrädare står i begreppsperspektivet ([[C-240 Begreppsperspektiv]]). Informationsperspektivet visar vilken information verksamheten håller om dem.

Informationsvyn ([[C-052 Arkitekturvy]]) ritas i tre slags diagram ([[C-106 Diagram]]), och alla tre hämtas ur samma vy. Översikten visar informationsområdena ([[C-198 Informationsområde]]) som ramar utan innehåll. Diagrammet över ett område visar områdets informationsobjekt ([[C-060 Informationsobjekt]]) och relationerna mellan dem. Diagrammet över ett informationsobjekt visar objektets uppgifter ([[C-161 Uppgift]]). Varje diagram säger i rubriken vilken fråga det svarar på, till exempel "Vilken information har vi?" för översikten. Vem som läser diagrammet registreras inte.

Hos Myndigheten för föreningsstöd visar översikten Bidragsinformation, Utbetalningsinformation och Föreningsinformation. Diagrammet över Utbetalningsinformation visar Utbetalning, Återkrav, Beslut om återkrav och Redovisning. Ett område som ligger i ett annat område ritas på samma sätt, hur många led det än är: diagrammet över Bidragsinformation visar områdena Bedömningsinformation och Beräkningsinformation.

När områdena ritas som ramar utan innehåll blir en relation mellan två informationsobjekt i olika områden en linje mellan ramarna. Beslut om bidrag hänvisar till Bidragsberäkning. Diagrammet över Bidragsinformation visar därför en linje mellan Bedömningsinformation och Beräkningsinformation. Lagret pekar inte ut något informationsobjekt som det centrala i sitt område.

Ett informationsobjekt som hör hemma i ett annat område ritas utanför ramen, med sitt eget område utskrivet vid rutan. Utbetalning hänvisar till Bankkonto, och Bankkonto ligger i Föreningsinformation. Diagrammet över Utbetalningsinformation ritar därför Bankkonto utanför ramen, med Föreningsinformation vid rutan.

Helheten har inget eget ord. Allt verksamheten hanterar är informationsvyn i dess arkitekturbeskrivning. Vill verksamheten ha en ram runt alltihop lägger den ett område överst.

Stegen område, informationsobjekt och uppgift är inga abstraktionsgrader ([[C-038 Abstraktionsgrad]]). En översikt och ett diagram över ett objekts uppgifter kan båda vara konceptuella. En främmande nyckel är logisk och står inte som uppgift i informationsobjektet. Relationen bär kopplingen: Utbetalning hänvisar till Bankkonto, och kontonumret är en uppgift i Bankkonto.
