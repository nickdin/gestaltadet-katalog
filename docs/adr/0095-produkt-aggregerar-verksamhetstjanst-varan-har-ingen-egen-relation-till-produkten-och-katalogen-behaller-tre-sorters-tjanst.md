# Produkt aggregerar verksamhetstjänst, varan har ingen egen relation till produkten, och katalogen behåller tre sorters tjänst

Beslutat av Nicklas 4 december 2026, när ritningen Produkt begreppsmodell inte kunde rita någon pil till Verksamhetstjänst (`C-127`) eftersom lagret saknade relationen.

## Sammanhang

Produkt (`C-014`) definieras som ett ”varaktigt erbjudande av tjänster och/eller varor som levereras som en helhet till en mottagare”. Varorna hade en relation i lagret: Produkt aggregerar Verksamhetsobjekt (`C-159`), och Vara (`C-191`) hade dessutom en egen rad, ”ingår i” Produkt. Tjänsterna hade ingen relation. Ändå sa anmärkningarna i Produkt (`C-014`) och Verksamhetstjänst (`C-127`) att produkten ”erbjuder” sina verksamhetstjänster. Ordet erbjuder bar redan relationen mellan Lösning (`C-055`) och produkten.

[[0027-vardestrom-ar-en-elementtyp-i-strategiperspektivet-utfallet-ar-tillstandet-losningen-ar-formagans-implementation-och-bacm-tas-in-med-hinder-vinst-och-svar-som-begrepp-i-texten|Beslut 27]] hade sagt att tjänsterna i en produkt är verksamhetstjänster. [[0021-formageprodukt-ar-produkten-sedd-fran-losningen-formagetjanst-ar-verksamhetstjansten-i-den-produkterna-skiljs-pa-vad-de-ar-for-mottagaren|Beslut 21]] hade sagt att applikations- och tekniktjänster står på komponentnivå. Ingen av dem sa vilken relation som binder produkten till tjänsten. Grillningen i #274 avgjorde det.

Under grillningen kom en fråga till. ArchiMate 4 har en enda tjänst, i den del av språket som är gemensam för alla domäner. Katalogen har tre: Verksamhetstjänst (`C-127`), Applikationstjänst (`C-128`) och Tekniktjänst (`C-129`), under familjebegreppet Tjänst (`C-075`).

## Beslut

- **Produkt (`C-014`) aggregerar (`C-100`) Verksamhetstjänst (`C-127`).** Raden står på Produkt, bredvid raden om Verksamhetsobjekt (`C-159`). Leveransprodukten Registeruppgifter om föreningar aggregerar verksamhetstjänsten Tillhandahålla registeruppgifter. Anta att Registerförvaltningen också erbjuder Registerutdrag till kommuner. Utan relationen såg läsaren två produkter och en tjänst, men inte vilken produkt tjänsten hörde till.
- **Tjänsten är ett eget element bredvid produkten.** Produkten namnges med ett substantiv efter det mottagaren får. Tjänsten namnges med ett verb efter det verksamheten gör för mottagaren. Hos Brinkstadsbostäder aggregerar produkten Hyresförhållandet verksamhetstjänsten Upplåta lägenhet, och produkten Felavhjälpningen aggregerar Avhjälpa fel.
- **Boendet i en hyrd lägenhet är en produkt, inte en tjänst.** Den aggregerar bara verksamhetstjänster, för lägenheten förblir bolagets. Exemplet i Vara (`C-191`) sa att boendet är en verksamhetstjänst och är omskrivet.
- **Relationen är frivillig.** En produkt aggregerar verksamhetsobjekt, verksamhetstjänster eller båda. Riskindikator per förening aggregerar ett verksamhetsobjekt och ingen tjänst.
- **Samma tjänst får ingå i flera produkter när samma lösning erbjuder dem.** Anta att Ansökningshandläggningen erbjuder Verksamhetsbidraget och ett projektbidrag. Båda aggregerar Pröva ansökan. Det en annan lösning bidrar med kommer som en leveransprodukt, aldrig som en tjänst i produkten.
- **Produkten aggregerar bara verksamhetstjänster.** Applikationstjänsten Slå upp förening är en tjänst, men applikationen Föreningsregistret ger den ensam. Katalogen är här snävare än ArchiMate, som låter en produkt aggregera tjänster ur alla domäner.
- **Vara (`C-191`) har ingen egen relation till Produkt (`C-014`).** Varan är ett verksamhetsobjekt, och produkten aggregerar verksamhetsobjekt. Raden ”ingår i” sa samma sak en gång till med ett annat ord. Verksamhetsbidraget aggregerar verksamhetsobjektet Ärendebeslut och varan Det utbetalda bidraget med samma relation.
- **Katalogen behåller tre sorters tjänst.** Verksamhetstjänsten Tillhandahålla registeruppgifter ger lösningen Registerförvaltningen som helhet, med människor, process och system. Applikationstjänsten Slå upp förening ger applikationen ensam. Med tre typer syns den gränsen i rutan. Varje typ hör också till exakt ett perspektiv.
- **Ritningen Produkt begreppsmodell visar Verksamhetstjänst (`C-127`) som en typ av Tjänst (`C-075`).** Pilen från produkten går till Verksamhetstjänst och aldrig till Tjänst. Läsaren ser då att ordet tjänster i definitionen pekar på en av sorterna under Tjänst, på samma sätt som ordet varor pekar på en del av verksamhetsobjekten. Rutan Tjänst lämnades först utanför ritningen, av oro för att läsaren skulle tro att en produkt får aggregera vilken sorts tjänst som helst. Den lades till samma dag, eftersom pilen är en typ av svarar på den oron.

## Övervägda alternativ

- **En ny relation ”erbjuder” från produkten till tjänsten.** Den följer anmärkningarnas ord. Men lösningen erbjuder redan produkten, och samma ord hade då burit två relationer. Avvisat.
- **Ingen relation, tjänsten läses ut genom lösningen.** En lösning med två produkter visar då inte vilken produkt tjänsten hör till. Avvisat.
- **Behålla raden ”ingår i” på Vara (`C-191`) och ge tjänsten en motsvarande rad.** Varan och tjänsten hade då haft två pilar var till produkten. Avvisat.
- **En enda tjänstetyp, som i ArchiMate 4.** Gränsen mellan det lösningen ger som helhet och det en komponent ger hade då fått sägas i ord i varje beskrivning. Avvisat.

## Konsekvenser

- Produkt (`C-014`) har relationen aggregerar till Verksamhetstjänst (`C-127`). Vara (`C-191`) har inte längre relationen ”ingår i” till Produkt (`C-014`).
- Anmärkningarna är ändrade i Produkt (`C-014`), Verksamhetstjänst (`C-127`), Leveransprodukt (`C-174`) och Vara (`C-191`). Exemplet är ändrat i Vara (`C-191`). Tjänst (`C-075`) är orörd.
- Ritningen Produkt begreppsmodell får rutorna Verksamhetstjänst (`C-127`) och Tjänst (`C-075`), pilen från Produkt (`C-014`) till Verksamhetstjänst och pilen är en typ av mellan de två. Den förlorar pilen ”ingår i” från Vara (`C-191`).
- Verksamhetstjänst (`C-127`) har fortfarande ingen relation till det som realiserar den. Den frågan har ett eget ärende.
- Mappningstabellen mot ArchiMate är skriven mot en äldre utgåva, där varje domän har sin egen tjänst. Hur den ska läsas mot ArchiMate 4 har ett eget ärende.
- #274 stängs.
