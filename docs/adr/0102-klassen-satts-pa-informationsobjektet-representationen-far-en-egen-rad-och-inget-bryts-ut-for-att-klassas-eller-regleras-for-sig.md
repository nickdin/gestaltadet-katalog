# Klassen sätts på informationsobjektet, representationen får en egen rad, och inget bryts ut för att klassas eller regleras för sig

Beslutat av Nicklas 5 december 2026, i grillningen av #67, när fynden om klassning och reglering visade att katalogen formade informationsmodellen efter regelverken.

## Sammanhang

[[0030-informationsomradet-ar-ett-begrepp-utan-elementtyp-ett-informationsobjekt-som-bestar-av-sina-objekt-varje-objekt-har-ett-hem-och-nivan-far-vara-grov|Beslut 30]] gjorde skärregeln i Informationsobjekt (`C-060`) till ett golv: det som klassas, ägs eller regleras för sig var alltid ett eget informationsobjekt. [[0018-uppgift-sammanstallning-och-behandling-ar-begrepp-inte-elementtyper|Beslut 18]] hade gett exemplet personnumret. [[0031-handlingen-ar-representationen-allman-handling-och-gallring-ar-begrepp-forteckningarna-bor-utanfor-lagret-och-lagringsytan-far-vara-fysisk|Beslut 31]] lät en uppgift med sekretess bli ett eget informationsobjekt med paragrafen i sin beskrivning. [[0040-nivan-i-en-klass-beror-pa-vardet-i-en-uppgift-varsta-fallet-galler-eller-delmangden-blir-ett-eget-informationsobjekt-och-en-forteckning-i-ett-exemplar-ar-anda-en-typ|Beslut 40]] lät golvet avgöra när en delmängd blir ett eget informationsobjekt. [[0058-nulaget-bar-inga-beslut-ur-informationshanteringens-perspektiv-klassen-fasts-pa-objektet-kraven-pa-behandlingen-och-mangden-gor-aldrig-klassen-hogre|Beslut 58]] sa att en sammanställning klassas för sig, och [[0029-klassen-ar-informationsobjektet-tillstandsmaskinen-ar-tillstandsvyn-anvandningsfallet-ar-tjansten-vardemangd-ar-ett-begrepp-och-uml-tas-in-for-lasarnas-skull-utan-tveksamma-rader|Beslut 29]] tog in Värdemängd (`C-197`).

Fynden F66, F67 och F113 i #67 gällde de texterna. Utfallet av grillningen står i en kommentar i #67. Underlaget inför grillningen är `docs/research/sammanstallning-eget-objekt-eller-form.md`. [[0100-sammanstallningen-ar-en-representation-inget-informationsobjekt-strukturen-ar-informationsagarens-och-listan-linjechefens|Beslut 100]] bär den del av utfallet som gäller Sammanställning (`C-162`), och [[0101-informationsomradet-ar-en-egen-elementtyp-en-gruppering-utan-forekomster-och-varje-informationsobjekt-ligger-direkt-i-exakt-ett-omrade|beslut 101]] den del som gäller Informationsområde (`C-198`).

## Principen

Informationssäkerhet och dataskydd riktar sig alltid mot förekomster, och arkitekturen hjälper till med strukturen. Katalogen modellerar information för att verksamheten ska kunna hantera den väl. Den modellerar inte för att ge regelverken något att fästa sina rader på. Regelverken tillgodoses i förteckningar utanför lagret.

## Beslut

- **Golvet i Informationsobjekt (`C-060`) tas bort.** Regeln lyder: "Nivån väljs efter vad verksamheten behöver hålla reda på och hur den hanterar informationen. Att något klassas eller regleras för sig är aldrig ensamt ett skäl att bryta ut det."
- **Personnummer hos Myndigheten för föreningsstöd är en uppgift i Företrädare.** Det var ett eget informationsobjekt, utbrutet för att det regleras för sig.
- **Utsatt roll hos Brinkstadsbostäder står kvar som informationsobjekt.** Skälet är att bolaget hanterar de rollerna för sig.
- **Klassen sätts på informationsobjektet och gäller alla förekomster, en eller många, var de än ligger.**
- **En Representation (`C-085`) har klassen hos de informationsobjekt den visar, den högsta av dem.** Den får en egen rad i klassningsförteckningen när den visar mindre eller mer än objekten gör. Mätvärde hos Brinkstadsbostäder är känslig, för värdena per lägenhet visar när någon är hemma. Rapporten Förbrukning per byggnad visar bara summor och får raden öppen.
- **Linjechefen (`C-207`) för enheten som tar fram representationen beslutar raden.**
- **Mängden ensam höjer aldrig klassen.** Den höjer kravet på lagringsytan. En lista får en högre rad bara när den visar något som ingen enskild förekomst visar och som inte är modellerat.
- **Sekretessparagrafen står inte i lagret.** Den står i organisationens förteckning utanför lagret. Förteckningen pekar på informationsobjektet och namnger uppgiften, eller på representationen som innehåller uppgiften. Uppgift (`C-161`) säger inte längre att en uppgift med sekretess är ett eget informationsobjekt. En representations beskrivning får fortfarande säga att den är allmän handling och när.
- **Värdemängd (`C-197`) ritas aldrig som ruta.** Referensdata (`C-203`) är informationsobjektet vars förekomster är värdena, som Stödform hos Myndigheten för föreningsstöd. Värdemängden för uppgiften stödform är text vid uppgiften, "förekomsterna av Stödform". När en värdemängd får ett informationsobjekt följer regeln om nivån.
- **Begreppsrelationen från Referensdata (`C-203`) till Värdemängd (`C-197`) heter "ger värdena i".** Den hette "är en fastställd".

## Konsekvenser

- Anmärkningarna är ändrade i Informationsobjekt (`C-060`), Informationstillgång (`C-166`), Representation (`C-085`), Uppgift (`C-161`), Behandling (`C-168`), Sammanställning (`C-162`), Värdemängd (`C-197`), Referensdata (`C-203`) och Allmän handling (`C-199`). Ingen definition är ändrad.
- Förteckningen över utsatta roller hos Brinkstadsbostäder visar Utsatt roll och har dess klass. Sammanställning (`C-162`) sa förut att förteckningen gav en ny uppgift och fick högre konfidentialitet.
- Beslut 18, 29, 30, 31, 40 och 58 har fått var sin not om det som inte gäller längre.
- har åtkomst till (`C-101`) använder fortfarande Personnummer som exempel på ett informationsobjekt som Företrädare aggregerar (`C-100`). Exemplet behöver ett annat par och är inte ändrat här.
- Exempelfilerna och ritningarna är inte ändrade här. Där står Personnummer kvar som informationsobjekt tills de har fått sin ändring.
