# Varje text på sajten säger vem som skrivit den och om ägaren godkänt den

Beslutat av Nicklas 11 november 2026, när han ville att läsaren på gestaltadet.se alltid ska kunna se om en text är hans egen eller skriven av AI.

*Besluten ligger inte längre kvar på sajten. De är arbetsanteckningar och publiceras inte på gestaltadet.se, och ingen text på sajten hänvisar till ett beslut ([[0082-besluten-ar-arbetsanteckningar-och-publiceras-inte-pa-gestaltadet-se-och-ingen-text-pa-sajten-hanvisar-till-ett-beslut|beslut 82]]). Resten av beslutet gäller.*

## Sammanhang

Nästan all text på sajten är skriven av AI. Katalogens ägare bestämmer innehållet i grillningar, och Claude skriver orden. Sajten sade inget om det. Historiken visade till och med ägarens namn ensamt på beskrivningar som Claude skrivit. En läsare kunde alltså inte skilja en text som ägaren står för ord för ord från en text som ägaren aldrig läst.

## Beslut

- **Varje text har ett av fyra lägen.**
  1. Skriven av ägaren.
  2. Skriven av ägaren, redigerad av AI, godkänd av ägaren.
  3. Skriven av AI, granskad och godkänd av ägaren.
  4. Skriven av AI, inte granskad.
- **Den som skrev orden är skribenten.** En definition som ägaren bestämt i en grillning och Claude formulerat är skriven av AI. Kommenterar AI bara, och ägaren skriver om själv, är texten fortfarande ägarens.
- **Godkännandet gäller ordalydelsen.** Ägaren har läst just den formuleringen och står för den som sin egen. Att ägaren bestämt innehållet räcker inte.
- **Bara ägaren godkänner.** Ägaren pekar ut en namngiven text i taget, och Claude skriver in godkännandet med datum. Claude märker aldrig en text som godkänd på eget initiativ.
- **Varje ordändring av AI tar bort godkännandet**, även ett kommatecken. Texten går då till läge 4 tills ägaren godkänt den igen. Ny text från AI börjar alltid i läge 4. Två ändringar tar inte bort godkännandet: att texten flyttas eller får en ändrad länk, och ett exakt byte av ett ord mot ett annat som ägaren själv beställt.
- **Märkningen gäller det gestaltadet.se visar.** På en begreppssida märks definitionen, anmärkningen och exemplen var för sig. Ett beslut, en mappningstabell och en ritning är en text var. Startsidan märks per avsnitt. Termer, relationer och sidor som programmet bygger ur dem märks inte: de är uppgifter, inte formulerad text.
- **Läsaren ser en etikett vid varje text.** Etiketten säger läget och, för en godkänd text, datumet. Läge 4 har en egen dämpad färg, ingen varningsfärg. Etiketten länkar till sidan Så märks texterna, som förklarar lägena och visar hur många texter som är granskade.
- **Historiken visar att AI var med.** En ändring som Claude var medförfattare till visas i historiken som gjord av ägaren med AI, och beskrivningarna märks som skrivna av AI och inte granskade.
- **Besluten ligger kvar på sajten som öppna arbetsanteckningar.** De skrivs inte om för läsaren. Läsaren möter dem under ordet beslut, inte ADR: "[[0025-paverkan-och-bedomning-ar-elementtyper-strategin-ar-sammanhangande-styrbeslut-visionen-ar-ett-mal-utan-matt-och-bmm-tas-in-med-andamalet-som-katalogens-tillagg|beslut 25]]", med länk. De får en egen sida, Besluten bakom katalogen, som säger vad de är. Varje besluts första rad säger för läsaren vem som beslutade, när och varför.
- **Allt som fanns när märkningen infördes börjar i läge 4.** Ägaren granskar startsidan, Så märks texterna och beslutssidans inledning innan märkningen syns. Resten granskar ägaren efter hand, definitionerna först och besluten sist.

## Övervägda alternativ

- **Tre lägen, utan läget för text som ägaren skrivit och AI redigerat.** Då hade en korrekturläst text från ägaren sett ut som skriven av AI. Avvisat.
- **En gräns för hur liten en ändring får vara utan att räknas.** Någon måste då avgöra vad som är för litet, och det avgörandet syns inte för läsaren. Avvisat: varje ordändring räknas.
- **Märkning per sida eller per stycke.** Per sida kan ägaren inte godkänna en definition utan att ha läst exemplen. Per stycke blir det för många märkningar att hålla reda på. Avvisat.
- **Vänta med märkningen tills texterna är granskade.** Sajten hade då fortsatt att se ut som ägarens egen text under tiden. Avvisat: det ogranskade syns från första dagen.
- **Ta bort besluten från sajten och länka till GitHub.** Besluten hade varit lika publika som förut, men utan märkning. Avvisat.
- **Skriva om besluten för läsaren.** Det ger 30 långa texter som AI skrivit om och ingen människa läser, och en formulering som glider märker ingen. Avvisat nu; en omgång i klarspråk är ett eget ärende.

## Konsekvenser

- En mappningstabell är mest uppgifter men märks ändå som en text, eftersom varje rad är en bedömning som AI gjort.
- De stora svepen, bytet från ADR till beslut och de nya första raderna, görs innan ägaren börjar granska. Annars faller godkännanden på vägen.
- Etiketterna, räkningen, beslutssidan och kontrollen av att en godkänd text inte ändrats är programmets arbete och ligger i interlinguas ärenden.
