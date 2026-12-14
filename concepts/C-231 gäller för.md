---
id: C-231
term: gäller för
terms:
  - term: gäller för
    language: sv
    status: preferred
    source: concept new
definition: relationstyp som anger att en regel eller extern påverkan ska tillämpas på ett arkitekturelement
kind: relation-type
key: applies_to
---
# C-231 gäller för

**Definition:** relationstyp som anger att en regel eller extern påverkan ska tillämpas på ett arkitekturelement

## Anmärkning

Relationen går från regeln ([[C-020 Regel]]) eller den externa påverkan ([[C-029 Extern påverkan]]) till elementet den ska tillämpas på. Ett krav ([[C-021 Krav]]) är en sorts regel och använder samma relation. Målet får vara vilket arkitekturelement som helst: ett beteende, ett informationsobjekt, en applikation eller en lagringsyta.

Regeln pekar på det den säger något om. Brinkstadsbostäder har regeln att uppgifterna i Hyresfordran gallras två år efter att fordran är betald. Den regeln gäller för informationsobjektet Hyresfordran, i varje beteende som använder det. Bolaget har också regeln att ingen hämtar uppgifter om hyresgästens arbetsgivare i handläggningen Avhysa vid obetald hyra. Den regeln handlar om vad beteendet gör och gäller för handläggningen. En relation kan inte peka på ett par, så regeln nämner objektet i sin text.

En extern påverkan gäller för elementet direkt när organisationen inte har någon egen regel emellan. Jordabalken säger att hyresrätten är förverkad när hyran är mer än en vecka försenad. Brinkstadsbostäder har ingen egen regel om veckan, och bestämmelsen gäller för Avhysa vid obetald hyra. Relationen går från bestämmelsen, en extern påverkan, och inte från bäraren ([[C-016 Bärare]]) Jordabalken. Då syns vilken bestämmelse som gäller, och vilka beteenden en lagändring träffar.

En princip ([[C-018 Princip]]), ett mål ([[C-017 Mål]]) och en intern påverkan ([[C-030 Intern påverkan]]) gäller inte för ett element med den här relationen. Principen når elementet genom regeln eller kravet som följer av den.

Regeln får ingen egen relation till ett beteende som redan når den genom en beslutslogik ([[C-178 Beslutslogik]]). Myndigheten för föreningsstöd har regeln att bidraget räknas ur antalet medlemmar och lokalavdelningar. Beslutslogiken som räknar fram beloppet härleds ur regeln ([[C-064 härleds ur]]), och en aktivitet i Pröva en ansökan använder logiken ([[C-095 använder]]). Att regeln gäller för Pröva en ansökan läses fram ur de två relationerna.

Informationen som behövs för att pröva en regel syns inte i den här relationen. Den syns i att beteendet har åtkomst till informationsobjektet ([[C-101 har åtkomst till]]).

## Motsvarigheter

Motsvarar business rule guides business process i Business Motivation Model.

Motsvarar constrainedElement i Unified Modeling Language (UML®). Associationsänden constrainedElement går från en Constraint till de element som villkoret begränsar.

## Exempel

Myndigheten för föreningsstöd har regeln att parten får del av underlaget och tid att yttra sig innan beslutet fattas. Regeln gäller för handläggningarna Pröva en ansökan och Pröva ett återkrav.
