---
id: C-148
term: Värdeerbjudande
terms:
  - term: Värdeerbjudande
    language: sv
    source: catalogue
definition: "det som en eller flera produkter utlovas göra för en målgrupp eller en namngiven aktör"
kind: element-type
value_proposition:
  aimed_at: "[[C-152 riktas till]]"
  meets: "[[C-153 möter]]"
associative:
  - concept: "[[C-145 Målgrupp]]"
    label: riktas till
  - concept: "[[C-073 Aktör]]"
    label: riktas till
  - concept: "[[C-146 Behov]]"
    label: möter
  - concept: "[[C-014 Produkt]]"
    label: bygger på
---
# C-148 Värdeerbjudande

**Definition:** det som en eller flera produkter utlovas göra för en målgrupp eller en namngiven aktör

## Anmärkning

Värdeerbjudandet står mellan produkt och behov: en produkt möter ett behov bara genom ett värdeerbjudande, aldrig direkt. Det riktas till exakt en målgrupp eller en namngiven aktör ur en målgrupp, bygger på en eller flera produkter och möter ett eller flera behov. Produkten är det som levereras ([[C-014 Produkt]]); värdeerbjudandet är vad den utlovas göra. Samma produkt kan bära olika värdeerbjudanden till olika målgrupper. Värdeerbjudandet hör till strategiperspektivet ([[C-108 Strategiperspektiv]]): löftet är strategi, affärsmodellens kärna, medan produkten som håller löftet hör till verksamhetsperspektivet.

Elementets text säger hur erbjudandet hjälper med vart och ett av behoven. Texten per behov är en hjälp ([[C-194 Hjälp]]), ett begrepp utan typ: hur erbjudandet röjer behovets hinder och ger dess vinst. Ett behov utan hjälp är passningen synliggjord. Värdeerbjudandet realiseras av ([[C-094 realiseras av]]) en värdeström ([[C-190 Värdeström]]), stegen där värdet byggs upp.

Ett erbjudande riktas bara till dem organisationen finns till för ([[C-145 Målgrupp]]). Myndigheten för föreningsstöd finns till för de människor som företräder ideella föreningar, och Verksamhetsbidrag bär ett erbjudande till dem. Rapporten till regeringen är en produkt men bär inget erbjudande, för regeringen styr myndigheten. Det rapporten ska hålla står i uppdraget och i regeringens krav. Gränsen räknas från hela organisationen. IT lämnar Drift och support av Ärendesystemet till Bidragsenheten, och handläggarna är ingen målgrupp. Det IT lovar står i krav ([[C-021 Krav]]) och överenskommelse ([[C-084 Överenskommelse]]). Utåt bär erbjudandet löftet, och inåt bär krav och överenskommelse det.

Erbjudandet säger vad alla i målgruppen lovas, innan någon har tackat ja. Vad som gäller en namngiven mottagare står i överenskommelsen, och den får avvika från erbjudandets nivå. Brinkstadsbostäder lovar alla hyresgäster ett fel avhjälpt inom fem arbetsdagar. Anta att bolaget också erbjuder 24 timmar mot en avgift. Erbjudandet har då två nivåer, och överenskommelsen säger vilken en viss hyresgäst har valt.

Ett erbjudande har exakt en värdeström. Bär en produkt två erbjudanden har den därför två värdeströmmar. Brinkstadsbostäder lovar dem i bostadskön en bostad på kötid. Hushåll som kommunen anvisar går förbi kön och lovas en bostad inom två månader från anvisningen. Produkten är densamma, Boende i en hyrd lägenhet, och värdeströmmarna är två.

Erbjudandet består av ([[C-062 består av]]) sina värden ([[C-195 Värde]]), de mätbara nyttor det utlovar: ett värde per nytta, som hjälpen står en per behov.

Det erbjudandet lovar är värden, inga mål. Pengar på kontot är ett värde. Löftet är värdet med en utlovad nivå: inom fyra månader från ansökan. Att hålla löftet är domänens mål för produktionen, och vad utformningen ska klara är förmågans mål ([[C-069 Verksamhetsförmåga]]). Ägaren till lösningen ([[C-055 Lösning]]) som erbjuder produkten ansvarar för erbjudandet, dess värden och värdeströmmen.

Bygger erbjudandet på produkter ur flera lösningar avgör det som binder ägarna samman. Svarar den ena ägaren inför den andra, mot krav ([[C-021 Krav]]) och överenskommelse ([[C-084 Överenskommelse]]), ansvarar den som erbjuder produkten. Annars ansvarar den närmaste som håller alla lösningarna. Brinkstadsbostäder lovar en bostad på kötid och ett fel lagat inom veckan. Erbjudandet bygger på Boende i en hyrd lägenhet, som består av en produkt ur lösningen Hyresadministrationen och en ur lösningen Felhanteringen. Ingen av de två ägarna svarar inför den andra, och vd ansvarar för erbjudandet. Erbjudandet delas inte i två efter lösningarna, för hyresgästen behöver ett hem som fungerar och möter ett löfte. Att ansvaret ligger hos vd visas alltid, och en bedömning ([[C-185 Bedömning]]) säger hur tungt det väger. Här väger det lätt: felen stannar hos teknisk chef, och till vd går bara det som rör båda delarna.

## Motsvarigheter

ValueProposition i Business Architecture Core Metamodel (BACM) mappas hit och dess ValueItem till hjälpen; passningen, ValueCharacteristic, är ett omdöme som någon gör och inget mått ([[C-233 Mått]]), och katalogen visar den genom att ett behov saknar hjälp.

Motsvarar ValueProposition i Value Delivery Modeling Language (VDML™), värdena sedda från mottagaren med dess nöjdhet, och Value Proposition i Strategyzers kanvaser.

## Exempel

ett bidrag som går att söka på en kväll, riktat till föreningarnas företrädare: rätt belopp betalas ut i tid utan att föreningen själv behöver räkna ut det.
