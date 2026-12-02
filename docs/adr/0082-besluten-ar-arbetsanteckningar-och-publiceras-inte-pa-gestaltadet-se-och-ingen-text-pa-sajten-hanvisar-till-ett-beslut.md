# Besluten är arbetsanteckningar och publiceras inte på gestaltadet.se, och ingen text på sajten hänvisar till ett beslut

Beslutat av Nicklas 2 december 2026, när han såg att besluten uppenbart är skrivna av AI och inte i hans ställe, och därför är arbetsmaterial och inte katalogens text.

## Sammanhang

[[0039-varje-text-pa-sajten-sager-vem-som-skrivit-den-och-om-agaren-godkant-den|Beslut 39]] lät besluten ligga kvar på sajten som öppna arbetsanteckningar. Skälet var att de annars hade blivit lika publika som förut, men utan märkning.

Tre veckor senare visade sajten 73 beslut, och ägaren hade inte granskat något av dem. Begreppssidorna, mappningstabellerna och tre av sajtens egna sidor hänvisade till ett beslut på 638 ställen. En läsare som följde en hänvisning hamnade i en lång och teknisk text som AI hade skrivit och ingen människa hade läst för läsarens skull.

Besluten är viktiga för arbetet med katalogen. De säger vad som bestämdes, varför och vad som valdes bort, och en senare grillning börjar i dem. Men de är anteckningar för den som arbetar med katalogen. De är inte text som ägaren står för inför läsaren.

## Beslut

- **Besluten publiceras inte på gestaltadet.se.** De ligger kvar i mappen `docs/adr/` i arkivet på GitHub, öppet för den som letar. Det upphäver punkten i beslut 39 om att besluten ligger kvar på sajten.
- **Ingen text på sajten hänvisar till ett beslut.** Hänvisningen tas bort ur begreppssidorna, mappningstabellerna och sajtens egna sidor, och sajten länkar inte till besluten på GitHub. Hos Verksamhetsprocess (`C-130`) slutar stycket om återkravet hos Myndigheten för föreningsstöd med meningen "Beslut 81." Den meningen stryks, och stycket bär sitt skäl själv: ingen erbjuds ett återkrav.
- **En mening som lutar sig mot ett beslut skrivs om.** "Det säger beslut 42" säger ingenting när läsaren inte når beslutet. Meningen säger i stället skälet.
- **Spåret går från beslutet till begreppet.** Ett beslut nämner id:t för varje begrepp det gäller, som [[0081-en-produkt-har-flera-vardestrommar-bara-genom-flera-vardeerbjudanden-erbjudandet-riktas-till-dem-organisationen-finns-till-for-och-aterkravet-har-ingen-vardestrom|beslut 81]] nämner Verksamhetsprocess (`C-130`). Den som vill veta varför ett begrepp ser ut som det gör söker efter begreppets id bland besluten. Ett beslut som saknar id:t får det inskrivet innan hänvisningen tas bort ur begreppets fil.
- **Sidan Besluten bakom katalogen lämnar sajten.** Texten blir inledningen till mappen `docs/adr/` på GitHub. Den är då inte längre en märkt text.
- **Besluten märks inte.** Märkningen gäller det gestaltadet.se visar, och besluten visas inte där. Sidan Så märks texterna nämner inte längre besluten.
- **Reglerna för hur ett beslut skrivs står kvar.** Första raden säger vem som beslutade, när och varför. Bara den raden nämner den som beslutade. Arkivet är publikt även när sajten inte visar besluten.

## Övervägda alternativ

- **Låta hänvisningen stå kvar och länka den till GitHub.** Läsaren hade då nått besluten från 638 ställen på sajten, bara ett klick längre bort. Avvisat: besluten ska inte vara tillgängliga genom sajten.
- **Låta orden "beslut 81" stå kvar utan länk.** Läsaren kan inte följa en sådan hänvisning. Avvisat.
- **Låta hänvisningen stå kvar i filen men dölja den på sajten.** Texten hade då funnits i två versioner, en på GitHub och en på sajten, och ägaren hade godkänt en annan text än den läsaren ser. Avvisat.
- **Låta sajten säga att besluten finns på GitHub.** Det är samma dörr som den första punkten stänger. Avvisat.
- **Låta besluten ligga kvar tills ägaren hunnit granska dem.** Ägaren tänker inte granska 73 arbetsanteckningar ord för ord, och under tiden hade de stått som katalogens text. Avvisat.

## Konsekvenser

- En adress till ett beslut på gestaltadet.se slutar fungera. Besluten har legat på sajten i tre veckor.
- Meningen på Så märks texterna om hur många texter som är granskade räknar 73 ogranskade texter färre.
- Så märks texterna ändras i tre meningar och förlorar sitt godkännande tills ägaren har godkänt sidan igen.
- Arbetet görs i en ordning som håller sajten hel: först får besluten de id:n som saknas, sedan tas hänvisningarna bort, och sist tas mappen ur `settings.yaml`.
- En text på sajten måste bära sitt skäl själv. Det gör anmärkningarna längre på några ställen.
