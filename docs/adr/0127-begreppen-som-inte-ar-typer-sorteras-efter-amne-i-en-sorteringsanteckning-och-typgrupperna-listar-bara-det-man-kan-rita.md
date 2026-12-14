# Begreppen som inte är typer sorteras efter ämne i en sorteringsanteckning, och typgrupperna listar bara det man kan rita

Beslutat av Nicklas 27 november 2026, i grillningen av #230, eftersom 110 av katalogens 209 begrepp stod i en enda lista under Övriga begrepp, och den listan var för lång för att läsa och sa inget om vad begreppen är. Formen beslutades 1 december 2026, i grillningen av nickdin/interlingua#1474 och #1476, eftersom programmet inte kunde läsa ämnesgrupper och listade perspektiven efter id.

## Sammanhang

Första sidan och sidan Register delar katalogens begrepp i grupper. Under Övriga begrepp hamnade varje begrepp som inte är något av detta: en typ man kan rita, en relationstyp, en typ av styrande element, en aspekt eller en datakategori. Dit hörde över hälften av begreppen, från Styrning (`C-002`) till Gallring (`C-200`), i bokstavsordning.

Perspektiven stod i idnas ordning, med Informationsperspektiv (`C-066`) först.

## Beslut

- **Grupperna med typer är rena listor över det man kan rita.** Allt annat sorteras efter ämne. Effektmål (`C-170`) står därför i en ämnesgrupp och inte hos Mål (`C-017`).
- **Sorteringen har två nivåer:** en ämnesgrupp, och under den namngivna underrubriker.
- **Varje begrepp står på ett enda ställe.**
- **Sorteringen står i sorteringsanteckningen `docs/sortering.md`.** Den är en vanlig Markdown-anteckning som `settings.yaml` pekar ut med `sorting_note`. En `##`-rubrik med vanliga ord är en ämnesgrupp och en `###`-rubrik under den en underrubrik. Under dem står en länk per begrepp, i den ordning begreppen visas.
- **Samma anteckning säger perspektivens ordning:** Strategiperspektiv (`C-108`), Verksamhetsperspektiv (`C-109`), Informationsperspektiv (`C-066`), Applikationsperspektiv (`C-110`), Teknikperspektiv (`C-111`) och Upplevelseperspektiv (`C-144`). Ordningen gäller på fyra ställen: i begreppslistan, i grafens kryssrutor, i bildens teckenförklaring och för färgerna på sajten. Ritningarna har en egen ordning för perspektiven, och den säger notationen.
- **Tre slags begrepp står överst i en grupp som redan fanns.** Aspekt (`C-004`) öppnar gruppen Aspekter och Datakategori (`C-201`) gruppen Datakategorier. Vart och ett av de sex perspektiven öppnar sin egen grupp med typer.

## Ämnesgrupperna

Antalen är de som gällde 27 november 2026. Vilka begrepp som står under varje underrubrik säger sorteringsanteckningen.

- **Styrning** (44): Grunden, Styrformer, Mandat och ansvar, Mål och omvärld, Val och följder, Livskraft.
- **Arkitekturarbete** (20): Arkitekturen, Beskrivningen, Språket, Arbetet.
- **Gemensamma överbegrepp** (12): Beteende, Det som utför och möter.
- **Verksamhet** (10): Produkter och resultat, Arbetssätt och kunnande.
- **Informationshantering** (10): Informationens delar, Behandling och dataskydd, Arkiv och offentlighet, Skydd.
- **Värde** (3), utan underrubriker.
- **Förändring** (3), utan underrubriker.

Gruppernas och underrubrikernas namn är godtagna som indelning. Orden får ändras.

## Så avgjordes de osäkra placeringarna

Varje placering avgjordes på ett fall ur de två exempelorganisationerna.

- **Linjechef (`C-207`), Organisationsenhet (`C-121`) och Team (`C-123`) står under Mandat och ansvar.** Chefen för Bidragsenheten svarar som linjechef för varje enskilt bifall.
- **Arkitekturansvar (`C-117`) står också där, bredvid Ansvar (`C-209`) och Team (`C-123`).** Ett team i Verksamhetsstöd bär informationsperspektivet för bidragsgivningen.
- **Arkitekturobjekt (`C-032`) står under Arkitekturarbete,** fast det är en sorts Styrobjekt (`C-003`).
- **Arkitekturperspektiv (`C-036`) står kvar under Arkitekturarbete.** De sex perspektiven står överst i den grupp de förklarar, och underrubriken Perspektiven föll därmed bort.
- **Överbegreppen till typer har en egen grupp, Gemensamma överbegrepp.** Process (`C-070`) gäller både Åtgärda en felanmälan och det fastighetssystemet gör.
- **Arbetssätt (`C-196`), Disciplin (`C-124`) och Tjänstedesign (`C-150`) står under Verksamhet.** Handboken för handläggning av stöd är något verksamheten följer.
- **Kompetens (`C-125`) står under Arbetssätt och kunnande.**
- **Informationstillgång (`C-166`) står under Informationshantering, under Skydd,** och inte hos Resurs (`C-122`).
- **Värde och Förändring är två grupper,** inte en.

## Övervägda alternativ

- **Fem ämnesgrupper utan underrubriker.** Förslaget som grillningen utgick från hade grupperna Styrning, Arkitekturarbete, Informationshantering, Verksamhet och beteende samt Värde och förändring. Underrubrikerna löste flera av de osäkra placeringarna: Livskraft och Mål och omvärld fick var sin underrubrik under Styrning i stället för att tävla om att bli egna grupper.
- **Effektmål (`C-170`) och de andra begreppen under Mål och omvärld står i grupperna med typer,** hos sina överbegrepp. Avvisat: grupperna med typer listar bara det man kan rita.
- **Linjechef (`C-207`), Organisationsenhet (`C-121`) och Team (`C-123`) står under Verksamhet och beteende,** som i förslaget. Avvisat: mandat och ansvar följer dem.
- **Aspekt (`C-004`) och Datakategori (`C-201`) står under Styrning och Informationshantering.** Avvisat: de står överst i den grupp de förklarar.

## Konsekvenser

- **Två begrepp i sorteringen har blivit typer sedan 27 november.** Informationsområde (`C-198`) stod under Informationens delar och Leverabel (`C-171`) under Förändring. Båda går nu att rita och står i sitt perspektivs grupp med typer. Sorteringsanteckningen nämner dem inte.
- **Detaljeringsgrad heter nu Abstraktionsgrad (`C-038`).** Begreppet står kvar under Beskrivningen.
- **Begrepp som kommit till efter 27 november har ingen plats i sorteringen.** De som inte är typer står kvar under Övriga begrepp tills de har sorterats.
- **Förändringsperspektiv (`C-235`) och Begreppsperspektiv (`C-240`) är nyare än ordningen.** Sorteringsanteckningen nämner dem inte. De följer efter anteckningens grupper i idnas ordning, och `interlingua check` nämner dem i var sin rad tills de har fått en plats.
- **Två saker är inte avgjorda:** vad en grupp säger om sig själv överst, och en text om perspektiven tillsammans.
- **Ett nytt begrepp som inte är en typ hamnar under Övriga begrepp** tills någon skriver in det i sorteringsanteckningen.
