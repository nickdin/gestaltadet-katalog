---
id: C-208
term: ansvarar för
terms:
  - term: ansvarar för
    language: sv
    status: preferred
    source: concept new
definition: relationstyp som anger att en roll äger ett annat arkitekturelement och svarar för det
kind: relation-type
key: responsible_for
---
# C-208 ansvarar för

**Definition:** relationstyp som anger att en roll äger ett annat arkitekturelement och svarar för det

## Anmärkning

Relationen går från rollen till det den äger: informationsägaren ([[C-167 Informationsägare]]) till informationsobjektet ([[C-060 Informationsobjekt]]) och informationsområdet ([[C-198 Informationsområde]]), processägaren ([[C-206 Processägare]]) till verksamhetsbeteendet ([[C-157 Verksamhetsbeteende]]). Den svarar på frågan vem som äger, och skiljer ägandet från utförandet: tilldelas ([[C-096 tilldelas]]) säger vem som utför. Två saker behöver det svaret: härledningen nedåt, där ett informationsobjekt utan egen ägare får ägaren till sitt informationsområde, och förteckningarna med ägare per behandling.

Relationen säger vem som äger och svarar, inte vem ägaren svarar inför. Processägaren svarar inför ägaren till lösningen ([[C-055 Lösning]]) där beteendet ligger, och informationsägaren inför ägaren till lösningen där objektet skapas. Den lösningen läses i lagret genom beteendet som skapar ([[C-223 skapar]]) objektet.

Relationen är bara för ägarrollerna. Ett styrmedel eller en bärare ägs av den som fastställt det ([[C-183 fastställs av]]), och ett styrobjekt av den som har mandatet ([[C-189 Mandat]]) över det.

## Motsvarigheter

ArchiMates Assignment får inte gå från en roll till ett passivt objekt, så ArchiMate saknar motsvarighet och exporten får Association.
