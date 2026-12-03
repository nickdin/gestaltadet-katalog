---
id: C-096
term: tilldelas
terms:
  - term: tilldelas
    language: sv
    source: catalogue
definition: relationstyp som anger att ett arkitekturelement utför ett annat arkitekturelements beteende eller att en aktör fyller en roll
kind: relation-type
key: assigned_to
---
# C-096 tilldelas

**Definition:** relationstyp som anger att ett arkitekturelement utför ett annat arkitekturelements beteende eller att en aktör fyller en roll

## Anmärkning

Relationen går från det utförande elementet till beteendet. Den går också från en aktör ([[C-073 Aktör]]) till den roll ([[C-074 Roll]]) som aktören fyller: befattningen ([[C-222 Befattning]]) enhetschef tilldelas rollen processägare. Den säger vem som utför, inte vem som äger: ägandet är ansvarar för ([[C-208 ansvarar för]], [[0035-processagaren-ar-en-roll-linjechefen-ett-begrepp-agandet-skrivs-med-ansvarar-for-typerna-ags-och-forekomsterna-svarar-linjen-for-och-styrobjekten-ags-genom-mandat|beslut 35]]).

## Motsvarigheter

Motsvarar ArchiMates Assignment.

Motsvarar Deployment i Unified Modeling Language (UML), artefakten driftsatt på noden, och simbanan (ActivityPartition) som utför stegen i den. [[0029-klassen-ar-informationsobjektet-tillstandsmaskinen-ar-tillstandsvyn-anvandningsfallet-ar-tjansten-vardemangd-ar-ett-begrepp-och-uml-tas-in-for-lasarnas-skull-utan-tveksamma-rader|Beslut 29]].
