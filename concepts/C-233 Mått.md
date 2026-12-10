---
id: C-233
term: Mått
terms:
  - term: Mått
    language: sv
    status: preferred
    source: concept new
  - term: mätetal
    language: sv
    source: concept change
    status: deprecated
definition: sätt att ange en egenskap hos en företeelse som ett jämförbart tal eller betyg, bestämt så att två som använder det får samma svar
associative:
  - concept: '[[C-234 Mätbar egenskap]]'
    label: anger
authorship:
  definition:
    state: owner-ai-edited
    approved: 2026-12-09
    wording: 223147d0db5bf0f3b8c0e559aa0dddff29ddad14cf2835824bd43cb27d267d2b
---
# C-233 Mått

**Definition:** sätt att ange en egenskap hos en företeelse som ett jämförbart tal eller betyg, bestämt så att två som använder det får samma svar

## Anmärkning

Ett mått säger hur något räknas eller läses av. Det säger inte vad svaret blev och inte vad svaret borde bli. Hos Myndigheten för föreningsstöd är "andel ansökningar som är beslutade inom fyra månader" ett mått. Nio av tio är målvärdet, och det hör till effektmålet ([[C-170 Effektmål]]). Sju av tio i mars är utfallet, och det hör till uppföljningen. Katalogen har inget begrepp för utfallet. När någon bedömer utfallet mot målet är det en intern påverkan ([[C-030 Intern påverkan]]), se Bedömning ([[C-185 Bedömning]]).

Måttet är ett begrepp, ingen elementtyp. Det står i texten hos det som mäts och ritas inte som egen ruta. Effektmålet och värdet ([[C-195 Värde]]) ska ha mått. Ett krav ([[C-021 Krav]]) och en risk ([[C-186 Risk]]) får ha det. Visionen ([[C-187 Vision]]) har inget mått, och verksamhetsmålet ([[C-169 Verksamhetsmål]]) prövas genom sina effektmål.

Måttet säger vad som räknas, från när till när och i vilken enhet. "Tiden från anmälan tills felet är lagat" är inget mått än. Två bovärdar hos Brinkstadsbostäder kan räkna fram olika tal ur samma felanmälningar, den ena i arbetsdagar och den andra i kalenderdagar. "Arbetsdagar från anmälan tills felet är lagat, median per månad" är ett mått.

Varje mått anger en mätbar egenskap ([[C-234 Mätbar egenskap]]), och en egenskap kan ha flera mått. Hur länge en förening väntar på besked anges både med antal dagar från ansökan till besked och med andelen ansökningar som är beslutade inom fyra månader. En gräns som ändrar vad som räknas hör till måttet. Med tre månader i stället för fyra är andelen ett annat mått.

Svaret är ett tal eller ett betyg. Betyget kommer ur en ordnad skala, som nöjd, varken eller, missnöjd i en hyresgästenkät. Det någon avgör är inget mått. Svaret på en fråga i provet för livskraft ([[C-216 Livskraft]]) är en bedömning, för två som bedömer samma domän kan svara olika.

Mätetal är ett avrått ord för mått.

## Motsvarigheter

Motsvarar Measure i Structured Metrics Metamodel (SMM™), med dess sorter för tal, kvot, betyg och rangordning. Enheten, UnitOfMeasure i SMM, och skalans steg, GradeInterval, står i måttets text. Measurement i SMM, resultatet av en mätning, och Observation, mättillfället, är uppföljningens information och har ingen motsvarighet i katalogen. SMM har ingen byggsten för målvärdet.

Motsvarar Measure i Value Delivery Modeling Language (VDML™), som hämtar den från SMM. Business Motivation Model (BMM™) kallar måttet measure of performance och låter ett mål ha ett eller flera.

## Exempel

andel ansökningar som är beslutade inom fyra månader; antal dagar från ansökan till besked, median per månad; arbetsdagar från anmälan tills felet är lagat, median per månad; andel hyresgäster som svarar nöjd på frågan om hur felet lagades.
