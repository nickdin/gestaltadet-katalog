---
id: C-085
term: Representation
terms:
  - term: Representation
    language: sv
    source: catalogue
  - term: informationsbärare
    language: sv
    source: concept change
    status: admitted
  - term: handling
    language: sv
    source: concept change
    status: admitted
  - term: handlingstyp
    language: sv
    source: concept change
    status: admitted
definition: "konkret, ofta mänskligt läsbar form som ett informationsobjekt tar"
kind: element-type
associative:
  - concept: '[[C-060 Informationsobjekt]]'
    label: ger form åt
  - concept: '[[C-165 Lagringsyta]]'
    label: ligger på
---
# C-085 Representation

**Definition:** konkret, ofta mänskligt läsbar form som ett informationsobjekt tar

## Anmärkning

En utskriven blankett eller en pappersakt är en representation, det fysiska som bär information. Informationsbärare i kartläggningens mening är representationen. Stället den ligger på är lagringsytan ([[C-165 Lagringsyta]]), som aggregerar ([[C-100 aggregerar]]) den. Samma representation kan ligga på flera ytor, och ytan finns kvar när representationen tas bort. Att samma representation ligger på flera ytor betyder att den kopierats dit, och beteendet som gjorde kopian har gjort en behandling ([[C-168 Behandling]]). En kopia i annan form, utskriften, är en ny representation, och radering ska nå varje yta.

Handling och handlingstyp är tillåtna termer. Tryckfrihetsförordningens handling, "framställning i skrift eller bild samt upptagning", är en form, och katalogen ritar typer: elementet Ansökningsblankett är handlingstypen, den enskilda ansökan förekomsten. En handling som förvaras hos myndigheten och har kommit in eller upprättats är en allmän handling ([[C-199 Allmän handling]]). Ett verksamhetsbeteende ([[C-157 Verksamhetsbeteende]]) har åtkomst till ([[C-101 har åtkomst till]]) den representation det tar emot, upprättar, kopierar, lämnar ut eller gallrar. Arkivet redovisar handlingstypen under den verksamhetsaktivitet ([[C-175 Verksamhetsaktivitet]]) där handlingen kommer in eller upprättas. Att kopiera eller lämna ut representationen ger ingen ny handlingstyp: en handläggare som sparar en kopia av ansökningsblanketten i sin mapp har inte upprättat något. Ett beteende som lagrar innehållet i en ny form har upprättat en ny representation. En representation får en egen rad i informationshanteringsplanen när den har ett nytt syfte i ett annat beteende: tabellen med ansökningar i ett datalager, och också ansökningsblanketten som tillsynen lägger i ett tillsynsärende. Utan nytt syfte är representationen en kopia, och raden för den första representationen säger vad som gäller för den ([[0068-en-kopierad-representation-ger-ingen-ny-handlingstyp-men-innehall-i-ny-form-med-nytt-syfte-i-ett-annat-beteende-gor-det|beslut 68]]). Arkivredovisningen ordnar bevarande och gallring ([[C-200 Gallring]]) efter handlingstypen och efter handlingsslaget, de handlingar som ett helt beteende avsätter. Vad som gäller står i informationshanteringsplanen, inte i lagret ([[0067-arkivet-har-tva-enheter-handlingsslaget-lases-ur-verksamhetsbeteendet-och-handlingstypen-ar-representationen-redovisad-under-aktiviteten-dar-handlingen-kommer-in-eller-upprattas|beslut 67]]).

Till representationen hör format och läsbarhet, märkningen av klassen, signering och låsning. Äkthet, att handlingen är oförändrad över tid, är riktighet tillämpad på representationen under hela bevarandetiden. Representationen har inget tillstånd ([[C-182 Tillstånd]]): arkiverad och gallrad är aktiviteter i arkivvården, inte lägen hos handlingen, och att ärendet är arkiverat är verksamhetsobjektets tillstånd. [[0031-handlingen-ar-representationen-allman-handling-och-gallring-ar-begrepp-forteckningarna-bor-utanfor-lagret-och-lagringsytan-far-vara-fysisk|Beslut 31]].

En sammanställning ([[C-162 Sammanställning]]) är ett slag av representation: en lista, en rapport eller ett utdrag som satts samman av uppgifter ur ett eller flera informationsobjekt för ett bestämt ändamål. Ett registerutdrag och en fil för dataportabilitet är sammanställningar som myndigheten upprättar på begäran. De är representationer, och formatkravet gäller dem.

Klassen sätts på informationsobjektet och gäller alla förekomster, var de än ligger. En representation har klassen hos de informationsobjekt den visar, den högsta av dem. Den får en egen rad i klassningsförteckningen när den visar mindre eller mer än objekten gör. Mätvärde hos Brinkstadsbostäder är känslig, för värdena per lägenhet visar när någon är hemma. Rapporten Förbrukning per byggnad visar bara summor och får en egen rad, öppen. Linjechefen ([[C-207 Linjechef]]) för enheten som tar fram representationen beslutar raden. Mängden ensam höjer aldrig klassen. En lista får en högre rad bara när den visar något som ingen enskild förekomst visar och som inte är modellerat.

Sekretessparagrafen står i organisationens förteckning utanför lagret. Förteckningen pekar på informationsobjektet och namnger uppgiften, eller på representationen som innehåller uppgiften. Sekretessparagrafen står alltså inte i representationens beskrivning. Beskrivningen får fortfarande säga att representationen är allmän handling och när den blir det.

Tre åtgärder på representationen tjänar klassen på informationsobjektet och kraven på behandlingen ([[C-166 Informationstillgång]]): märkning, signering och format.

Märkningen tjänar konfidentialiteten: den gör nivån synlig på formen. Informationsägaren sätter nivån på objektet, men den som håller dokumentet ser inte objektet. Representationen bär därför märkningen själv, till exempel som "Intern" i sidfoten eller som känslighetsetikett på filen. Varje representation av samma objekt bär märket för sig.

Signeringen uppfyller riktigheten. Riktighet är en klass som informationsägaren sätter på objektet. Åtgärden på representationen är signering: elektronisk underskrift, lås, kontrollsumma eller versionshistorik med författare. Ett upprättat beslut visas vara myndighetens och oförändrat genom signaturen på representationen, inte genom databasen bakom. EU:s förordning eIDAS säger vilka elektroniska underskrifter som räknas.

Formatet uppfyller tillgängligheten. Filen ska gå att öppna idag, i ett format som verksamheten har program för, och om tjugo år, i ett format som Riksarkivet godkänner.

## Motsvarigheter

Motsvarar ArchiMates Representation. SDMN:s Document, ett dokument tryckt eller elektroniskt, är en representation, och dess Physical är det när saken bär information. Utan informationssida är den ett verksamhetsobjekt ([[C-159 Verksamhetsobjekt]]). [[0024-tillstand-ar-en-elementtyp-uppgiften-ar-informationsmodellens-attribut-och-lagret-ar-den-delade-datamodell-sdmn-beskriver|Beslut 24]].
