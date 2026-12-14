---
id: C-232
term: ger form åt
terms:
  - term: ger form åt
    language: sv
    status: preferred
    source: concept new
definition: relationstyp som anger att en representation bär uppgifter ur förekomsterna av ett informationsobjekt
kind: relation-type
key: gives_form_to
authorship:
  definition:
    state: ai-approved
    approved: 2026-12-09
    wording: d4bde9d4b9f3246109f1e70ede2c37c9a155d6ea7cb26efeeb09c51cb9d65634
---
# C-232 ger form åt

**Definition:** relationstyp som anger att en representation bär uppgifter ur förekomsterna av ett informationsobjekt

## Anmärkning

Relationen går från representationen ([[C-085 Representation]]) till informationsobjektet ([[C-060 Informationsobjekt]]). Hos Myndigheten för föreningsstöd ger ansökningstabellen i datalagret form åt Ansökan, och Beslutsbrevet ger form åt Beslut om bidrag. Målet är alltid ett informationsobjekt, aldrig ett verksamhetsobjekt ([[C-159 Verksamhetsobjekt]]). Vägen från Ärende till Beslutsbrevet går genom Beslut om bidrag.

En representation får ge form åt flera informationsobjekt. Rapporten Utbetalningar per kommun ger form åt Utbetalning och Förening. Representationen behöver inte bära hela objektet: jourlistan i pärmen hos Brinkstadsbostäder bär hyresgästernas telefonnummer och ger form åt Hyresgäst. En summa är också en uppgift ur förekomsterna. Utbetalningar per kommun visar summor och ingen enskild utbetalning, och rapporten ger ändå form åt Utbetalning.

En ritning av ett informationsobjekt ger inte form åt det. Informationsmodellen över Ansökan redogör för typen och bär inga uppgifter ur någon ansökan. Ritningen beskriver ([[C-065 beskriver]]) objektet.

Åtkomsten ([[C-101 har åtkomst till]]) följer inte den här relationen. Pröva en ansökan har åtkomst till Ansökan, och får inte därmed åtkomst till ansökningstabellen.

Lagret läser tre saker ur relationen. Den första är var ett beteende når objektet: på en lagringsyta ([[C-165 Lagringsyta]]) där en representation som ger form åt objektet ligger. Den andra är var objektet har sin källa. Den tredje är vilken klass representationen har: klassen hos de informationsobjekt den ger form åt, den högsta av dem.

En representation som ännu inte ger form åt något är inget fel i lagret. Anta att bostadsbolaget registrerar rapporten Förbrukning per byggnad innan informationsobjektet Mätvärde finns i lagret. Kartan är då inte färdigritad.

## Motsvarigheter

Ingen av källorna till katalogens mappningstabeller har en relation som motsvarar ger form åt.

Manifestation i Unified Modeling Language (UML®) ligger närmast. Den går från en Artifact, en fil, till det modellelement som filen återger fysiskt. Manifestation säger att filen realiserar elementet självt, så som en kodfil realiserar en klass. Den säger inte att filen bär uppgifter ur förekomsterna. Katalogen läser den därför som realiseras av ([[C-094 realiseras av]]).

SDMN skiljer dokumentet från informationen med egenskapen itemKind. SDMN har fyra relationer mellan två DataItems. Ingen av dem säger att ett dokument bär uppgifter ur informationen.

## Exempel

Beslutsbrevet ger form åt Beslut om bidrag hos Myndigheten för föreningsstöd.
