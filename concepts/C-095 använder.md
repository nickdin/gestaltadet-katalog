---
id: C-095
term: använder
terms:
  - term: använder
    language: sv
    source: catalogue
definition: "relationstyp som anger att ett arkitekturelement nyttjar den funktionalitet ett annat arkitekturelement tillhandahåller"
kind: relation-type
key: depends_on
---
# C-095 använder

**Definition:** relationstyp som anger att ett arkitekturelement nyttjar den funktionalitet ett annat arkitekturelement tillhandahåller

## Anmärkning

Relationen går från det nyttjande elementet till det tillhandahållande.

Relationen bär också att ett element förutsätter ett annat. Ett steg i en värdeström ([[C-190 Värdeström]]) använder det värde ([[C-195 Värde]]) det förutsätter, fast ett värde inte är en funktionalitet. Hos Myndigheten för föreningsstöd använder steget få utbetalning värdet Besked om stödet.

## Motsvarigheter

Motsvarar ArchiMates Serving, riktningen vänd.

Motsvarar Usage i Unified Modeling Language (UML), aktörens streck till användningsfallet, Include mellan två användningsfall och kopplingen (Connector) från en komponents krävda gränssnitt till ett givet.
