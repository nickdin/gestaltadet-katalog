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

Relationen bär också att ett element förutsätter ett annat ([[0027-vardestrom-ar-en-elementtyp-i-strategiperspektivet-utfallet-ar-tillstandet-losningen-ar-formagans-implementation-och-bacm-tas-in-med-hinder-vinst-och-svar-som-begrepp-i-texten|beslut 27]]). Ett steg i en värdeström ([[C-190 Värdeström]]) använder det värde ([[C-195 Värde]]) det förutsätter, fast ett värde inte är en funktionalitet. Hos Myndigheten för föreningsstöd använder steget få utbetalning värdet Besked om stödet. [[0077-ordningen-mellan-stegen-i-en-vardestrom-sager-att-ett-steg-forutsatter-ett-varde-vardet-star-mellan-stegen-och-tillstandet-ar-tecknet-pa-att-det-ar-levererat|Beslut 77]].

## Motsvarigheter

Motsvarar ArchiMates Serving, riktningen vänd.

Motsvarar Usage i Unified Modeling Language (UML), aktörens streck till användningsfallet, Include mellan två användningsfall och kopplingen (Connector) från en komponents krävda gränssnitt till ett givet. [[0029-klassen-ar-informationsobjektet-tillstandsmaskinen-ar-tillstandsvyn-anvandningsfallet-ar-tjansten-vardemangd-ar-ett-begrepp-och-uml-tas-in-for-lasarnas-skull-utan-tveksamma-rader|Beslut 29]].
