# Verksamhetstjänsten realiseras av verksamhetsbeteendet, inte av applikationstjänsten, och produkten har ingen egen realisering

Beslutat av Nicklas 4 december 2026, när Verksamhetstjänst (`C-127`) efter beslut 95 hade en enda relation i lagret och ingen relation till arbetet bakom tjänsten.

## Sammanhang

[[0095-produkt-aggregerar-verksamhetstjanst-varan-har-ingen-egen-relation-till-produkten-och-katalogen-behaller-tre-sorters-tjanst|Beslut 95]] gav Produkt (`C-014`) relationen aggregerar till Verksamhetstjänst (`C-127`). Det var tjänstens enda relation. Anmärkningen sa att tjänsten Tillhandahålla registeruppgifter ”realiseras av applikationstjänsten Slå upp förening och registerenhetens arbete”, men ingen relation bar det. En läsare som öppnade tjänsten såg produkten den ingår i och inget om arbetet bakom.

Anmärkningen i Produkt (`C-014`) sa samtidigt att produkten ”realiseras av det verksamhetsbeteende som tar fram” verksamhetsobjekten. Den relationen fanns inte heller i lagret. Ärende #275 frågade vad som realiserar tjänsten, om produktens realisering går genom tjänsten och hur tjänstens namn skiljs från beteendets.

## Beslut

- **Verksamhetstjänst (`C-127`) realiseras av (`C-094`) Verksamhetsbeteende (`C-157`).** Raden står på tjänsten och täcker process, handläggning och funktion. Hos Myndigheten för föreningsstöd realiserar handläggningen Pröva en ansökan tjänsten Pröva ansökan. Den som öppnar tjänsten ser då arbetet bakom och vem som är processägare för det.
- **Tjänsten har ingen relation till Applikationstjänst (`C-128`).** Registerenhetens arbete realiserar Tillhandahålla registeruppgifter och använder applikationstjänsten Slå upp förening. Anta att en kommun slår upp en förening mitt i natten, utan att någon på registerenheten gör något. Registerenhetens arbete realiserar ändå tjänsten, för enheten håller registret riktigt och svarar för det. Applikationen ensam ger bara applikationstjänsten.
- **Relationen gäller många mot många.** Anta att Brinkstadsbostäder har en jour som egen process. Då realiserar både jouren och processen Åtgärda en felanmälan tjänsten Avhjälpa fel. Ett beteende får också realisera flera tjänster.
- **Relationen är frivillig.** Brinkstadsbostäder köper störningsjouren utifrån. Bolaget känner tjänsten, inte arbetet bakom den, och tjänsten står utan beteende.
- **Beteendet ligger i den lösning som erbjuder produkten.** Det följer av beslut 88 och 95 och är ingen ny regel. Processen Betala ut ett bidrag ligger i lösningen Betalningshanteringen och realiserar ingen tjänst i Verksamhetsbidraget. Det Betalningshanteringen bidrar med kommer som en leveransprodukt.
- **Produkt (`C-014`) realiseras inte av något själv.** Vägen från produkten till arbetet går genom innehållet. Verksamhetsbidraget aggregerar tjänsten Pröva ansökan, som handläggningen Pröva en ansökan realiserar, och verksamhetsobjektet Ärendebeslut, som samma handläggning skapar. Riskindikator per förening har ingen tjänst, och där går vägen bara genom objektet.
- **Tjänsten och beteendet får heta lika.** Tjänsten namnges efter det verksamheten gör för mottagaren, beteendet efter arbetet. Ofta blir namnen olika, som Avhjälpa fel och Åtgärda en felanmälan. Ser mottagaren hela arbetet blir de nästan lika, som Pröva ansökan och Pröva en ansökan. Elementtypen skiljer dem åt, och ordet en är ingen regel.
- **Ritningen Produkt begreppsmodell visar Verksamhetsbeteende (`C-157`).** Den får pilen realiseras av från Verksamhetstjänst (`C-127`) och pilen skapar till Verksamhetsobjekt (`C-159`).

## Övervägda alternativ

- **Två rader, till beteendet och till applikationstjänsten.** Det följer anmärkningens gamla ord. Men en verksamhetstjänst hade då kunnat ritas med bara en applikation bakom sig, och gränsen från beslut 95 mellan det lösningen ger som helhet och det applikationen ger ensam hade suddats. Avvisat.
- **En tvingande relation.** Den som köper en tjänst hade fått rita leverantörens arbete som ett eget beteende. Avvisat.
- **En rad Produkt realiseras av Verksamhetsbeteende.** Läsaren hade nått samma arbete på två vägar, och de hade kunnat säga olika saker. Avvisat.
- **En regel som skiljer namnen, till exempel att tjänsten namnges ur mottagarens håll: Få ansökan prövad.** Elementtypen skiljer redan de två. Avvisat.
- **Pilen har åtkomst till mellan beteendet och verksamhetsobjektet i ritningen.** Den valdes först. Orden säger inte att beteendet tar fram objektet, och frågan fick ärende #277. [[0097-beteendet-skapar-objektet-med-en-egen-relationstyp-och-atkomsten-foljer-av-den|Beslut 97]] gav relationen skapar (`C-223`), och ritningen visar den.

## Konsekvenser

- Verksamhetstjänst (`C-127`) har relationen realiseras av till Verksamhetsbeteende (`C-157`).
- Anmärkningarna är ändrade i Verksamhetstjänst (`C-127`), Produkt (`C-014`) och Verksamhetsbeteende (`C-157`). Ingen definition är ändrad.
- Ritningen Produkt begreppsmodell har fått rutan Verksamhetsbeteende (`C-157`) och två pilar.
- Applikationstjänst (`C-128`) och Tekniktjänst (`C-129`) har fortfarande inga relationer. Ingen relation bär att beteendet använder applikationstjänsten. Den frågan har ärende #278.
- #275 stängs.
