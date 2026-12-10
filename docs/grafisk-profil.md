# Grafisk profil

GestaltaDets utseende på sajten: gestaltadet.se med katalogen under `/katalog/`. Värdena står i `grafisk-profil.css` bredvid den här sidan, och den filen är den enda källan: sidan förklarar, stilmallen gäller. Profilen beslutades första gången 1 november 2026 (#15) och sågs över 10 december 2026 (#172). Översynen bytte färgerna och typsnittet, valde en ny uppställning för sidorna och gav GestaltaDet en ikon (#17). Utkasten bedömdes på en yta i Claude Design, med sidan för Uppdrag (C-149) som exempel.

## Ledord: signifikant enkelhet

GestaltaDet är personligt men precist: en människa med en röst, inte en byrå med ett uttryck. Designen ska inte konkurrera med innehållet; begreppen, tabellerna och ritningarna är hjärtat. Varje visuellt val ska ha ett syfte, och allt som inte förmedlar något tas bort, på samma sätt som ett diagram med hög data-ink ratio. Det som är på samma nivå ska se likadant ut, det som är på olika nivåer ska se märkbart olika ut.

## Omfång

Profilen gäller sajtens sidor: katalogen, startsidan och det som kommer runt dem. Katalogens bilder ritas av interlingua, och hur de ser ut (pilar, färger, första intrycket) är interlinguas ärenden [#914](https://github.com/nickdin/interlingua/issues/914) och [#916](https://github.com/nickdin/interlingua/issues/916). Diagramkonventionerna, tunna linjer, form och placering före färg, läggs till här när bilderna kan styras.

## Färgerna

Sajten är svartvit med en enda färg. Katalogens bilder har redan en färg per arkitekturperspektiv, och en svartvit sida konkurrerar inte med dem. Sajten följer läsarens inställning för ljust eller mörkt läge; det mörka byter bara värdena, rollerna är desamma.

![GestaltaDets färger i ljust och mörkt läge](grafisk-profil-farger.svg)

| Roll | Ljust | Mörkt | Används för |
| --- | --- | --- | --- |
| Bakgrund | `#FCFCFC` nästan vitt | `#151515` nästan svart | sidans yta |
| Text | `#111111` nästan svart | `#ECEAE6` benvit | löptext, rubriker och länkar; aldrig rent svart eller rent vitt |
| Sekundär text | `#555555` | `#A8A8A8` | förklaringar, etiketter |
| Linje | `#D9D9D9` | `#333333` | tunna gränser, tabellinjer |
| Yta | `#F5F5F3` | `#1E1E1E` | kodrutor och andra avgränsade ytor |
| Accent | `#C8401E` orangerött | `#F0764F` | ett begrepps id i en länk, sidan läsaren är på, länken under pekaren, linjen i ikonen |

Accenten är sajtens enda färg. Den bär fyra saker och inget annat: ett begrepps id bredvid namnet i en länk, strecket under den sida läsaren är på i sidhuvudet, den länk pekaren är över och linjen i ikonen. Rubriker och länkar är svarta; en länk känns igen på understrykningen, inte på färgen.

Kontrasten är mätt med den formel webbläsare och tillgänglighetsreglerna (WCAG) använder, där text behöver 4,5 mot sin bakgrund. I ljust läge har text 18,4, sekundär text 7,3 och accenten 4,9 mot bakgrunden, och accenten 4,6 mot ytan. I mörkt läge har text 15,2, sekundär text 7,7 och accenten 6,4 mot bakgrunden. Alla klarar kravet.

Den första profilen hade varm sand som bakgrund, teal som primärfärg och terrakotta som accent. De värdena gäller inte längre.

## Typsnitt

Löptext, rubriker och ordmärket står i antikva, ett typsnitt med klackar, så att sidan läses som ett uppslagsverk. Sajten använder den antikva läsarens enhet redan har: Iowan Old Style på iPhone och Mac, Palatino Linotype på Windows, och enhetens egen antikva där ingen av dem finns. Det kostar ingenting och laddar direkt, men bokstäverna ser lite olika ut på olika enheter. Sidhuvudets meny, sökfältet och ett begrepps id står i grotesk, enhetens eget typsnitt utan klackar, eftersom de är gränssnitt och inte text.

Ett typsnitt som ser likadant ut hos alla läsare måste sajten själv bära som filer, och det kan interlingua inte än ([interlingua #1771](https://github.com/nickdin/interlingua/issues/1771)).

Rubriker skrivs med vanliga gemener och versaler, aldrig enbart versaler. De står i normal vikt, och storleken skiljer dem från löptexten. Fetstil reserveras för att styra blicken; kursiv för ett begrepp i teknisk bemärkelse och för främmande termer, som EDGY:s *journey*.

## Måtten

- Brödtext 19 px (`1.1875rem`), radavstånd 1,58.
- Spalten är interlinguas, 52 rem, drygt 800 px, eftersom katalogens tabeller och bilder behöver bredden. Ren prosa blir något bred i den; den nya uppställningen nedan ger texten en smalare spalt.
- Länkar understrukna, i textens färg.
- Rundade hörn på rutor, 4 till 6 px.

## Uppställningen

Översynen valde uppställningen ur utkastet Uppslagsverket. Sidornas uppbyggnad skrivs av interlingua, så uppställningen gäller först när den är byggd där ([interlingua #1770](https://github.com/nickdin/interlingua/issues/1770)). Till dess har sidorna den uppställning de hade, i de nya färgerna och det nya typsnittet.

Ett begrepps sida ställs upp så här:

- Definitionen står stort och kursivt direkt under namnet, utan ruta, med en linje under.
- Relationerna, diagrammen begreppet visas i och närhetsbilden står i en smal spalt till höger om texten. På en telefon hamnar spalten under texten.
- Ovanför namnet står vägen dit: registret och den avdelning av registret begreppet hör till.
- Längst ned står föregående och nästa begrepp i registret.

Sidhuvudet ställs upp så här:

- Ordmärket står till vänster och leder till startsidan.
- Sökfältet står i mitten och är brett.
- Menyn står till höger som vanliga ord utan ram. Sidan läsaren är på har ett streck i accentfärgen under sig.

## Ordmärket och ikonen

**GestaltaDet** skrivs i ett ord med G och D versala. Logotypen är ordmärket i antikva, i textens färg och utan understrykning, i sidhuvudet. Till vänster om ordmärket står ikonen, lika hög som ordet.

Ikonen finns i två bilder:

- `ikon.svg` är illustrationen: sex punkter som en linje binder ihop till ett G. Punkterna är begrepp och linjen relationer. Punkterna har textens färg och linjen accentfärgen. Den står i sidhuvudet på varje sida och är tänkt också för startsidan och för artiklar. Stilmallen har en egen kopia av teckningen, eftersom en stilmall inte kan bära filer; ändras den ena ändras den andra.
- `flikikon.svg` är flikikonen, den lilla bilden i webbläsarens flik: en platta med rundade hörn och bokstaven G. Den är vald för att synas i 16 punkter. Plattan är svart med ljust G i ljust läge och ljus med mörkt G i mörkt läge.

Publiceringen lägger flikikonen i sajtens rot som `favicon.svg` och skriver in en rad på varje sida som pekar ut den. Filen `.github/pages/favicon.ico` är samma bild, alltid svart, för webbläsare som inte läser en flikikon i formatet SVG. Raden skrivs in av arbetsflödet och inte av interlingua, som inte kan peka ut en flikikon än ([interlingua #1771](https://github.com/nickdin/interlingua/issues/1771)).

## Gränsen mot interlingua

Profilen sätter färgerna, typsnitten, textens storlek och radavstånd, rubrikerna, sidhuvudets ordmärke och accenten. Allt annat, tabeller, listor, formulär, bildvisning, är interlinguas sida som den är, så att interlinguas förbättringar kommer katalogen till godo utan att profilen ändras. Stilmallen ska vara kort, och ett värde som inte gör skillnad för GestaltaDet står inte i den.

## Hur profilen når sidorna

`settings.yaml` pekar på stilmallen med nyckeln `theme` ([interlingua #915](https://github.com/nickdin/interlingua/issues/915), inkopplad i #18). interlinguas `publish` skriver stilmallen som `katalog/static/theme.css` och länkar den efter interlinguas egen, `page.css`, på varje sida. Läsarens webbläsare läser dem i den ordningen, så profilen vinner där båda säger något. Startsidan (#16) och ritningssidan länkar samma två filer, så utseendet finns i ett exemplar.

Stilmallen sätter i första hand interlinguas egna variabler, som `--color-text` och `--font-size`, från profilens värden. Då byter katalogen utseende utan att interlinguas regler skrivs om. Egna regler har stilmallen bara för det variablerna inte når: rubrikerna, sidhuvudet med ordmärket och ikonen, ett begrepps id, länken under pekaren, versionsväljarens etikett och kryssrutelistans ram.
