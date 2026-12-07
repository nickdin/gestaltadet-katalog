# gestaltadet.se är en hemsida med katalogen som en del, artiklarna hör till hemsidan, och programmet vet inte att de finns

Beslutat av Nicklas 7 december 2026, när sajten saknade ett menyval för artiklar och frågan blev om programmet interlingua alls ska bära artiklar.

## Sammanhang

gestaltadet.se var katalogen och inget annat. Adressen skickade läsaren till `/katalog/`, och programmet interlingua byggde varje sida. Sajten hade en enda första sida och en enda meny.

Katalogen publicerade fem dokument. Två av dem resonerar om ett ämne: Verksamhetsförmågan och dess grannar, och Informationskartläggning. En läsare hittade dem bara längst ner på sidan Filer. Första sidan hade dessutom avsnitten Om mig och Kontakt, som beskriver en person och inte ett förråd av begrepp.

Programmet ska kunna erbjudas fristående till arkitekter. Ett arkitekturteam som använder det behöver varken artiklar eller en sida om författaren. Varje sådan funktion i programmet är en funktion som bara den här sajten använder.

Två ord skiljs åt i beslutet. Sajten är allt på gestaltadet.se. Hemsidan är den del av sajten som inte är katalogen.

## Beslut

- **gestaltadet.se är en hemsida, och katalogen är en del av den.** Katalogen ligger kvar under `/katalog/` och byggs av programmet. Hemsidan byggs för sig.
- **En artikel hör till hemsidan, ett dokument till katalogen.** En artikel bygger på katalogen men hör inte till lösningen som programmet erbjuder. Ett dokument förklarar katalogen. Verksamhetsförmågan och dess grannar och Informationskartläggning är artiklar och flyttar till hemsidan. Lagar katalogen bygger på, Formbiblioteken och Så märks texterna är dokument och står kvar.
- **Hemsidan har en egen första sida.** Den bär artiklarna, Om mig och Kontakt. Katalogens första sida behåller Börja här och Varför.
- **Hemsidans meny har tre val: Artiklar, Katalog och Om mig.** Kontakt är ett avsnitt på sidan Om mig. Menyn står överst på varje sida på sajten. Katalogens egen meny står som en andra rad inne i katalogen.
- **En artikel länkar sina termer till katalogen.** I artikeln står Verksamhetsförmåga (`C-069`), och termen är en länk till begreppets sida.
- **Programmet vet inte att artiklarna finns.** Programmet publicerar en lista över förrådets begrepp med adress. Hemsidan läser listan och gör själv länkarna. Listan är den enda förbindelsen mellan hemsidan och katalogen.
- **Hemsidans bygge faller på en länk till ett begrepp som inte finns.** Ett begrepp som byter namn eller dras tillbaka i katalogen märks annars inte i artikeln.
- **Hemsidans texter säger vem som skrivit dem.** De fyra lägena gäller som i katalogen. En text på hemsidan bär en enda märkning för hela texten, inte en per avsnitt.
- **De två artiklarna flyttar som de är.** De är skrivna av AI och märks så tills de är omskrivna.
- **Hemsidan har ett eget repo, `gestaltadet-hemsida`.** Det är publikt, och innehållet har licensen CC BY 4.0. Namnet är svenskt som katalogens.
- **Den grafiska profilen hör till hemsidan.** Sidan Grafisk profil och stilmallen flyttar dit, och katalogen lånar utseendet därifrån.
- **Ingen verklig organisation nämns i en artikel.** Exemplen hämtas ur Myndigheten för föreningsstöd och bostadsbolaget, som i katalogen. Sidan Om mig är undantaget.

## Övervägda alternativ

- **Programmet får ett menyval för artiklar.** Det löser att artiklarna är svåra att hitta. Programmet får då en funktion som inget arkitekturteam behöver. Avvisat.
- **Hemsidan lämnar artikeln till programmet, som bygger sidan.** Programmet har då kvar en funktion för artiklar under annat namn. Avvisat.
- **Informationskartläggning står kvar som dokument.** Flera begrepp vilar på texten. Det gör också begreppen i artikeln om verksamhetsförmågan, och båda texterna resonerar om ett ämne i stället för att förklara katalogen. Avvisat.
- **Två skilda menyer, med en länk från katalogen tillbaka till hemsidan.** Läsaren märker då att hon byter program. Avvisat som mål. Så ser sajten ut tills programmet kan visa hemsidans meny.
- **Artiklarna ligger kvar i katalogens repo, i en mapp som programmet inte publicerar.** Katalogens repo är ett förråd som programmet läser och ett exempel på lösningen. Avvisat.
- **Hemsidan öppnar utan artiklar tills de är omskrivna.** Ett menyval utan innehåll är sämre än två ärligt märkta texter. Avvisat.
- **Repot heter `gestaltadet-site`.** Katalogens repo har ett svenskt namn, och hemsidan är svensk. Avvisat.

## Konsekvenser

- Regeln om en enda första sida och en enda meny för sajten gäller inte längre.
- Programmet får två krav, och inget av dem nämner artiklar. En utgivare ska kunna lägga sin egen sidhuvudrad överst på de publicerade sidorna. Programmet ska publicera en lista över förrådets begrepp med adress, som en annan webbplats kan länka mot.
- Katalogen lämnar ifrån sig två dokument, avsnitten Om mig och Kontakt och den grafiska profilen. Det görs när hemsidan kan ta emot dem.
- Hemsidan kan öppna innan programmet har sidhuvudraden. Till dess har katalogen sin egen meny och en länk tillbaka.
- Adresserna till de två artiklarna ändras när de flyttar.
