---
id: C-202
term: Resursdata
terms:
  - term: Resursdata
    language: sv
    status: preferred
    source: concept new
  - term: masterdata
    language: sv
    source: concept change
  - term: kärndata
    language: sv
    source: concept change
definition: informationsobjekt om det verksamheten har och som dess transaktioner hänvisar till
kind: data-category
generic: '[[C-060 Informationsobjekt]]'
---
# C-202 Resursdata

**Definition:** informationsobjekt om det verksamheten har och som dess transaktioner hänvisar till

## Anmärkning

Resursdata är det verksamheten har: det som finns kvar mellan transaktionerna och som de märks med. En ansökan hänvisar till sin förening, en hyresfordran till sitt hyresavtal. Ett avtal är resursdata fast det har en livscykel: det ligger kvar i åratal och transaktionerna hänvisar till det. Masterdata och kärndata är tillåtna termer.

Ett begrepp, ingen elementtyp: en datakategori ([[C-201 Datakategori]]) för ett informationsobjekt ([[C-060 Informationsobjekt]]). Resursdata saknar vanligen en självklar ägare, eftersom många beteenden använder dem och inget av dem har till uppgift att hålla dem rätt. Organisationen behöver därför ge någon uppgiften. Den kan utse en informationsägare ([[C-167 Informationsägare]]) för objektet. Den kan också inrätta en verksamhetsfunktion ([[C-158 Verksamhetsfunktion]]) som håller objektet i skick. Då skapas förekomsterna där, och funktionens processägare ([[C-206 Processägare]]) blir informationsägare genom utgångsläget. Beteendet där förekomsterna skapas läses i lagret genom skapar ([[C-223 skapar]]).

Informationsarkitektens bidrag är en central källa och bred användning. Varje resursdataobjekt ska ha en enda källa: den lagringsyta ([[C-165 Lagringsyta]]) där förekomsterna först skrivs, så att andra ytor hämtar därifrån. Lagret pekar ut källan genom beteendet som skapar objektet, och anmärkningen till lagringsytan säger hur. Två källor för ett resursdataobjekt är en brist som arkitekten bedömer. Informationsobjekt av de andra datakategorierna har också en källa, men bara resursdata har kravet på en enda.

## Exempel

Förening, Företrädare och Bankkonto hos Myndigheten för föreningsstöd; Fastighet, Lägenhet, Hyresgäst och Hyresavtal hos Brinkstadsbostäder.
