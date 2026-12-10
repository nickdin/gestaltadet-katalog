---
id: C-237
term: Logisk abstraktionsgrad
terms:
  - term: Logisk detaljeringsgrad
    language: sv
    status: admitted
    source: concept new
  - term: Logisk abstraktionsgrad
    language: sv
    source: concept change
    status: preferred
definition: detaljeringsgrad där en arkitekturbeskrivning eller ett arkitekturelement säger hur något är uppbyggt, men lämnar öppet vad som realiserar det
generic: '[[C-038 Abstraktionsgrad]]'
authorship:
  definition:
    state: ai-approved
    approved: 2026-12-10
    wording: 70ee46492c1bb73d57fea6329b74558ac8410e3a0e05a2f98b744ea12c987765
---
# C-237 Logisk abstraktionsgrad

**Definition:** detaljeringsgrad där en arkitekturbeskrivning eller ett arkitekturelement säger hur något är uppbyggt, men lämnar öppet vad som realiserar det

## Anmärkning

Ett av de tre värdena hos detaljeringsgraden ([[C-038 Abstraktionsgrad]]), mellan konceptuell ([[C-236 Konceptuell abstraktionsgrad]]) och fysisk ([[C-238 Fysisk detaljeringsgrad]]).

Uppbyggt betyder vilka delar något har och hur delarna hänger ihop. En lösning med en statistikfunktion, ett datalager och en analytikerroll är logisk. Det är också en process med sina steg och en roll per steg, och ett informationsobjekt med sina hänvisningar till andra informationsobjekt.

Ett logiskt element säger vilken sort det är, men inte vilket. Felanmälningssystem med arbetsorder i mobilen är logiskt: det kan vara vilken produkt som helst.

Ett element som är en enda sak är svårast att ge logisk grad, för det har inga delar. En plats på varje områdeskontor som bovärdarna når utan inloggning är logisk för att den säger hur förvaringen är upplagd, en plats per kontor.

## Exempel

lösningen Statistikframställningen med en statistikfunktion, ett datalager och en analytikerroll; felanmälningssystem med arbetsorder i mobilen; Felanmälan, som hänvisar till Lägenhet och Hyresgäst; rollen Bovärd.
