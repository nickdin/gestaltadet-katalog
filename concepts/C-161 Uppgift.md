---
id: C-161
term: Uppgift
terms:
  - term: Uppgift
    language: sv
    status: preferred
    source: concept new
  - term: attribut
    language: sv
    source: concept change
    status: admitted
definition: information om en enskild egenskap hos en företeelse, den minsta enhet ett informationsobjekt består av
partitive: '[[C-060 Informationsobjekt]]'
---
# C-161 Uppgift

**Definition:** information om en enskild egenskap hos en företeelse, den minsta enhet ett informationsobjekt består av

## Anmärkning

En uppgift är ett begrepp, ingen elementtyp. Den registreras inte som eget element och ritas inte som egen ruta. Den står i informationsobjektets ([[C-060 Informationsobjekt]]) lista över uppgifter och ritas inuti dess ruta, som attributen i en entitetstyp. Varje uppgift som ritas har sitt begrepp i katalogen, som informationsobjektet självt ([[0024-tillstand-ar-en-elementtyp-uppgiften-ar-informationsmodellens-attribut-och-lagret-ar-den-delade-datamodell-sdmn-beskriver|beslut 24]]). Raden i listan pekar på begreppet, kötid i Bostadssökande på begreppet Kötid, och det som återanvänds mellan två informationsobjekt är begreppet, definitionen, inget element. Interlingua har ännu inget fält för listan (interlingua #906); tills det finns står uppgifterna som en lista under en rubrik i informationsobjektets beskrivning.

Ett informationsobjekt består av uppgifter, och samma uppgift kan ingå i flera sammanställningar ([[C-162 Sammanställning]]). Att en uppgift klassas eller regleras för sig är aldrig ensamt ett skäl att bryta ut den till ett eget informationsobjekt. Personnumret hos Myndigheten för föreningsstöd är en uppgift i Företrädare. Den identifierande uppgiften är hur en förekomst av ett informationsobjekt identifieras, ärendenumret. Statusuppgiften bär verksamhetsobjektets tillstånd ([[C-182 Tillstånd]]): dess tillåtna värden är tillstånden. [[0018-uppgift-sammanstallning-och-behandling-ar-begrepp-inte-elementtyper|Beslut 18]]; attributet och listan [[0024-tillstand-ar-en-elementtyp-uppgiften-ar-informationsmodellens-attribut-och-lagret-ar-den-delade-datamodell-sdmn-beskriver|beslut 24]].

Uppgift är förvaltningens och lagens ord, det personuppgiften, sekretessen och uppgiftsskyldigheten gäller, och därför det föredragna. Attribut är informationsmodelleringens ord för samma sak och är tillåten term. En personuppgift är en uppgift som direkt eller indirekt kan knytas till en levande person; det avgörs av uppgiften, inte av var den står.

Offentlighets- och sekretesslagen fäster sekretessen på uppgiften, ofta i ett sammanhang, "i ärende om bidrag, för uppgift om enskilds personliga förhållanden". En uppgift som omfattas av sekretess är ändå en vanlig uppgift i sitt informationsobjekt. Sekretessparagrafen står i organisationens förteckning utanför lagret. Förteckningen pekar på informationsobjektet och namnger uppgiften, eller på representationen som innehåller uppgiften. Sammanhanget läses ur det verksamhetsbeteende som har åtkomst till informationsobjektet. Sekretessen följer uppgiften vart den tar vägen och gäller inte handlingen; sekretessmarkeringen på handlingen är representationens ([[C-085 Representation]]) märkning ([[0031-handlingen-ar-representationen-allman-handling-och-gallring-ar-begrepp-forteckningarna-bor-utanfor-lagret-och-lagringsytan-far-vara-fysisk|beslut 31]]).

En uppgift klassas inte för sig. Klassen sätts på informationsobjektet och gäller alla förekomster, var de än ligger. En representation ([[C-085 Representation]]) har klassen hos de informationsobjekt den visar, den högsta av dem. Den får en egen rad i klassningsförteckningen när den visar mindre eller mer än objekten gör. Rapporten Förbrukning per byggnad hos Brinkstadsbostäder visar bara summor. Den får raden öppen, fast Mätvärde är känslig.

## Motsvarigheter

Den identifierande uppgiften, ärendenumret, är SBVR:s reference scheme ([[0023-regeln-anger-vad-som-ska-galla-kravet-ar-en-sorts-regel-katalogen-ar-organisationens-ordlista-och-sbvr-tas-in-med-faststalls-av-som-relationstyp|beslut 23]]).

SDMN:s itemComponents, fälten i en ItemDefinition, är uppgifter.

Motsvarar Property i Unified Modeling Language (UML), attributet i klassen. De värden uppgiften får anta är dess värdemängd ([[C-197 Värdemängd]]), och en DataType är uppgiftens format, text. [[0029-klassen-ar-informationsobjektet-tillstandsmaskinen-ar-tillstandsvyn-anvandningsfallet-ar-tjansten-vardemangd-ar-ett-begrepp-och-uml-tas-in-for-lasarnas-skull-utan-tveksamma-rader|Beslut 29]].

## Exempel

en förenings organisationsnummer, ett hyresbelopp, datumet en ansökan kom in.
