# Skyddsräcket för en AI-agent är kontrollen i ett lager, textfilen är vägledning, och ett lånat begrepp är låntagarens eget

Beslutat av Nicklas 8 december 2026, i grillningen av #328, när ingen hade avgjort hur en AI-agent ska få katalogen och vad som håller agenten till den.

## Sammanhang

Katalogen ska gå att använda som skyddsräcke för AI-agenter. Det gäller katalogen själv, och det gäller andra organisationer som vill göra detsamma för sina agenter.

Tre agenter prövades hos Myndigheten för föreningsstöd:

- Agenten som beskriver hjälper en arkitekt att skriva beskrivningen av Ansökningshandläggningen. Den föreslår att Beräkningstjänsten äger informationsobjektet Utbetalning, fast en informationsägare (C-167) är en roll.
- Agenten som bygger skriver kod för Beräkningstjänsten. Den döper en tabell till Bidrag, fast myndighetens informationsobjekt heter Bidragsberäkning.
- Agenten som handlägger prövar en ansökan från föreningen Norrsken.

Två ord skiljs åt i beslutet. Vägledning är det agenten läser innan den skriver. Ett skyddsräcke är en kontroll som stoppar ett fel även när agenten har läst fel eller inte följer det den läst.

När beslutet fattades fanns katalogen som två textfiler på gestaltadet.se, en kort med definitioner och relationer och en fullständig med anmärkningar och mappningstabeller. Kontrollen `interlingua check` godtog en relation med fel ändar. Ett prov i programmets exempellager visade det: en relation av typen tilldelas från en applikation till ett informationsobjekt gav svaret `no violations`.

## Beslut

- **Agenten kan göra tre sorters fel, och alla tre räknas.** Fel ord: agenten skriver systemägare där katalogen säger informationsägare (C-167). Fel sort: agenten kallar Beräkningstjänsten en lösning (C-055), fast den är en applikation (C-071). Fel relation: agenten låter en applikation ansvara för ett informationsobjekt, fast ansvarar för (C-208) går från en roll.
- **Skyddsräcket är kontrollen i ett lager.** Det agenten läser i förväg är vägledning. En organisation utan eget lager har därför vägledning men inget skyddsräcke, och sajten säger det rakt ut.
- **Kontrollen ska stoppa en relation med fel ändar.** En relation i ett lager är ett fel när katalogen saknar en begreppsrelation med det ordet mellan de två sorterna. Kontrollen läser begreppsrelationerna och det som ärvs från det överordnade begreppet.
- **Agenten som beskriver får den korta textfilen hel från början.** Den hämtar ett begrepps sida när den tvekar. Ingen tjänst byggs som agenten frågar under arbetet.
- **Textfilen bär sitt datum, och katalogen får inga numrerade utgåvor.** Agenten uppmanas ange vilket datum den har följt.
- **Agenten som handlägger hålls i schack av organisationens eget lager.** Lagret säger vilket beteende agenten utför och vilka informationsobjekt den har åtkomst till. Katalogen säger vad en roll och en åtkomst är, inte vad just den agenten får göra. Agenten sorteras tills vidare som en applikation (C-071), som anmärkningen till aktör (C-073) säger om en automat.
- **Agenten som bygger får lagrets textfil som vägledning.** Ingen kontroll prövar kod mot lagret.
- **En egen katalog betyder två saker.** Det ena är att katalogen erbjuds andra att använda som den är. Det andra är att en organisation har ett eget lager i interlingua. Organisationen väljer då själv om den lånar begrepp ur katalogen.
- **Ett lånat begrepp är låntagarens eget.** Organisationen tar hem katalogen och väljer vilka begrepp den vill ha. Från den stunden gör organisationen vad den vill med begreppet. Det lånade begreppet bär sin adress i katalogen och ingen annan uppgift om ursprunget. Katalogen erbjuder ingen prenumeration på ändringar.
- **Licensen CC BY 4.0 står kvar som ett tillstånd.** Orden och begreppen kan ingen licensiera. Där lagen ger en rätt till en text eller till katalogen som helhet får alla använda materialet mot att källan anges. Där lagen inte ger någon rätt är källan något katalogen ber om. Den som bara använder orden blir inte ombedd om något. Filen som andra lånar ur bär en rad om källa och licens.

## Övervägda alternativ

- **Läsningen i förväg räknas som skyddsräcke.** En agent som har läst katalogen gör färre fel, men ingen kan lova att den följer det den läst. Avvisat.
- **En tjänst som agenten frågar under arbetet.** Den korta filen ryms hel i ett samtal och fungerar med varje AI utan drift. Tjänsten kan prövas senare om filen visar sig vara för lite. Avvisat nu.
- **Numrerade utgåvor av katalogen.** En utgåva är ett löfte om att hålla äldre versioner vid liv, och ingen har bett om det. Avvisat nu.
- **Programmet jämför ett lånat begrepp med katalogen och hämtar den nya lydelsen.** Det är en prenumeration under annat namn, och begreppet är låntagarens eget. Avvisat.
- **Ett lånat begrepp märks som ändrat när låntagaren skriver om det.** Adressen säger varifrån begreppet kom, och resten är låntagarens sak. Avvisat.
- **Licensen byts till CC0.** Det är tydligare, men det går inte att ta tillbaka och släpper också de texter som en människa har skrivit. Avvisat.
- **En jurist bedömer vad licensen täcker innan något sägs.** Sajten kan säga ärligt vad som är osäkert utan en bedömning. Avvisat nu.
- **En kontroll av kod mot lagret byggs nu.** Det är ett stort bygge, och inget fall väntar på det. Parkerat.

## Konsekvenser

- Katalogens begreppsrelationer måste vara fullständiga. Saknas en begreppsrelation stoppar kontrollen också en riktig relation, tills begreppsrelationen är tillagd. Ett befintligt lager kan få träffar första gången kontrollen körs.
- Programmet får två krav. Kontrollen ska stoppa en relation med fel ändar. Den som tar hem katalogen ska kunna välja vilka begrepp som följer med, och filen ska bära källa och licens.
- Sidan Använd katalogen med din AI (#287) säger det som är avgjort här: den korta filen som huvudväg, datumet, skillnaden mellan vägledning och skyddsräcke, och vad licensen täcker.
- Vad lagen säger om en text som AI har formulerat är inte avgjort här. Upphovsrättslagen ger rätten till den som har skapat ett verk (1 §) och en egen rätt till den som har framställt en katalog (49 §). Ingen bindande källa har lästs om var gränsen går när en människa bestämmer innehållet och AI formulerar det.
- Frågan om en agent kan vara en aktör (C-073) som fyller en roll (C-074) är öppen och får en egen grillning.
