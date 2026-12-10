---
id: C-038
term: Abstraktionsgrad
terms:
  - term: Detaljeringsgrad
    language: sv
    source: catalogue
    status: deprecated
  - term: Abstraktionsnivå
    language: sv
    source: concept change
    status: admitted
  - term: Abstraktionsgrad
    language: sv
    source: concept change
    status: preferred
definition: "egenskap hos en arkitekturbeskrivning eller ett arkitekturelement som anger om den är konceptuell, logisk eller fysisk"
---
# C-038 Abstraktionsgrad

**Definition:** egenskap hos en arkitekturbeskrivning eller ett arkitekturelement som anger om den är konceptuell, logisk eller fysisk

## Anmärkning

Detaljeringsgraden säger hur mycket en beskrivning eller ett element lämnar öppet åt den som ska realisera det. Den har tre värden: konceptuell ([[C-236 Konceptuell abstraktionsgrad]]), logisk ([[C-237 Logisk abstraktionsgrad]]) och fysisk ([[C-238 Fysisk abstraktionsgrad]]).

Graden mäter inte hur många detaljer som visas. En grov karta som namnger sina system är fysisk. Ett diagram över alla uppgifter i ett informationsobjekt kan vara konceptuellt.

Varje steg ner i grad är ett val. Ett element har en eller flera realiseringar på graden under, och relationen realiseras av ([[C-094 realiseras av]]) binder dem. Förmågan Analys hos Myndigheten för föreningsstöd är konceptuell. Lösningen Statistikframställningen realiserar den. Lösningen är logisk när den beskrivs med en statistikfunktion, ett datalager och en analytikerroll. Den är fysisk när den beskrivs med Analysenheten, Myndighetens analysplattform och Datalagret.

En beskrivning visar bara element av sin egen grad. Vissa element är likadana på alla grader: aktören Analysenheten och funktionen Ta fram statistik lämnar inget öppet och pekar inte ut något nytt. Ett sådant element får graden hos beskrivningen det står i.

Graden är inte förekomsten. Ett fysiskt element pekar ofta ut en enda sak, som ett bestämt system. Felanmälan nummer 4711 hos bostadsbolaget är däremot en förekomst av informationsobjektet Felanmälan och inget fysiskt element.

Typen kan begränsa graden. En verksamhetsförmåga ([[C-069 Verksamhetsförmåga]]) är alltid konceptuell.

## Exempel

Samma lagringsyta hos bostadsbolaget på tre grader: förvaring av jourlistan (konceptuell); en plats på varje områdeskontor som bovärdarna når utan inloggning (logisk); pärmen på områdeskontoret (fysisk).
