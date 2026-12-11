# Begrepp är en elementtyp i ett eget, åttonde perspektiv, elementet står för posten i ordlistan, och posten bär definitionen som gäller

Beslutat av Nicklas 11 december 2026, i grillningen av #385, eftersom en verksamhets begreppsmodell inte hade någon typ att rita sina rutor med.

## Sammanhang

[[0125-katalogens-notation-ar-en-ruta-med-ikon-per-typord-utan-farg-i-grundritningen-omradena-foljer-ritningens-fraga-och-relationen-star-i-ord-pa-linjen|Beslut 125]] sa att katalogens notation, Notation (`C-212`), också gäller begreppsmodeller, och att Begrepp blir en egen elementtyp. Vad typen är sa beslutet inte.

[[0023-regeln-anger-vad-som-ska-galla-kravet-ar-en-sorts-regel-katalogen-ar-organisationens-ordlista-och-sbvr-tas-in-med-faststalls-av-som-relationstyp|Beslut 23]] hade redan sagt att katalogen är organisationens ordlista. Varje organisation som använder interlingua har sin egen. Ett verksamhets- eller informationsobjekt pekar på begreppet det är namngivet efter.

Grillningen prövade först om rutan i begreppsmodellen är posten i ordlistan själv, utan element. Det föll på en iakttagelse: begreppsmodellen görs i arbetet med en arkitekturbeskrivning, Arkitekturbeskrivning (`C-035`), och den ska antas. Det som ligger i en beskrivning, står för ett begrepp och antas med den är ett element.

Varje fråga avgjordes på ett fall hos Myndigheten för föreningsstöd.

## Beslut

- **Begrepp (`C-239`) är en elementtyp.** Definitionen är "kunskapsenhet som verksamheten använder för att förstå och sortera det den möter, avgränsad med en definition". Kunskapsenhet är ordet i ISO 1087, som SBVR hämtar sin definition av concept ur.
- **Begreppet finns före ordet.** Myndigheten märker på en arbetsträff att Lokalavdelning saknas, innan någon har enats om vad det ska heta. Definitionen säger därför inget om ordet.
- **Elementet står för posten i ordlistan, och posten bär definitionen som gäller.** Rutan Förening i begreppsmodellen pekar på posten förening och säger inget eget.
- **Elementet bär det beskrivningen föreslår.** Målarkitekturen för Bidragsgivning har det nya begreppet Lokalavdelning och en vidare lydelse för Företrädare. Ett nytt begrepp är en kandidat tills beskrivningen antas, och det får sakna fastställd term så länge.
- **När beskrivningen antas skrivs definitionen och sambanden in i ordlistan.** Ordlistan har ingen egen ordning för att anta begrepp.
- **Ordlistan har en lydelse per begrepp, den som gäller nu.** Den nya lydelsen för Företrädare står i målarkitekturen tills den antas.
- **Ett begrepp finns när verksamheten behöver förstå något på samma sätt. Ett informationsobjekt, Informationsobjekt (`C-060`), finns bara när verksamheten hanterar informationen som en enhet.** Firmatecknare är ett begrepp utan informationsobjekt. Där båda finns, som för Förening, är de två element.
- **Informationsobjektet har ingen egen definition.** Det pekar på begreppet, som beslut 23 sa.
- **Begreppen får ett eget perspektiv, Begreppsperspektiv (`C-240`).** Definitionen är "arkitekturperspektiv som avser verksamhetens begrepp och sambanden mellan dem". Perspektiven är åtta. Regeln att varje typ hör till exakt ett perspektiv står kvar.
- **Begreppsperspektivet hör till alla arkitekturdiscipliner gemensamt.** Att utveckla begrepp är en del av varje arkitekts arbete. Regeln i Arkitekturdisciplin (`C-116`), att varje perspektiv hör till en disciplin, får det undantaget.
- **Informationsperspektiv (`C-066`) säger inte längre "deras begrepp".** Definitionen är "arkitekturperspektiv som avser den information och de data verksamheten hanterar och sambanden mellan dem".
- **Mellan två begrepp går tre relationer:** specialiserar (`C-063`), består av (`C-062`) och associeras med (`C-099`) med sambandets egna ord. De svarar mot ordlistans tre sorters samband.
- **Linjen mellan två begrepp bär inget antal.** Att en förening alltid har minst en företrädare står på relationen mellan informationsobjekten, i informationsmodellen.
- **Ingen relation går mellan ett begrepp och ett element av en annan typ.** Informationsobjektet pekar på posten.
- **Rutan bär ordet begrepp och begreppets ikon.** Det gäller också när begreppet är en av katalogens typer: rutan Handläggning i myndighetens begreppsmodell ser ut som rutan Tillsyn.
- **Begreppsmodellen är alltid en egen ritning.** Begreppsperspektivet har inget område i ritningar som delar in efter perspektiv.
- **Katalogens egna begreppsmodeller ritas direkt ur posterna, med samma ruta.** Styrning (`C-002`) gäller redan, och ingen beskrivning föreslår något om det.

## Övervägda alternativ

- **Rutan är posten i ordlistan, utan element.** Då står varje begrepp på ett ställe. Men kandidaten, den föreslagna lydelsen och antagandet måste då byggas en gång till för poster. Avvisat.
- **Elementet har en egen definition bredvid postens.** De två kan glida isär. Avvisat.
- **Typen hör till Informationsperspektiv (`C-066`).** Det var utgångsläget, och informationsarkitekten gör ofta begreppsmodellen. Men begreppet tillsyn är ingen information, och begreppen tjänar alla perspektiv. Avvisat.
- **Typen får ritas i alla perspektiv.** Då har begreppsmodellen ingen vy att ligga i, och perspektiven delar inte längre upp typerna. Avvisat.
- **Begreppen står utanför perspektiven.** Det förutsatte att rutan var posten själv. Faller.
- **Definitionen "det verksamheten menar med ett ord eller ett uttryck".** Den är enklare. Men den hänger upp begreppet på ordet, och ordet sätts på något som fanns först. Avvisat.
- **Begreppet som mental konstruktion.** En tanke i någons huvud kan en verksamhet inte anta. Avvisat.
- **Varje ruta i begreppsmodellen har ett informationsobjekt.** Då måste Firmatecknare brytas ut för att få ritas. Avvisat.
- **Antal på linjerna i begreppsmodellen.** Antalet är en verksamhetsregel och hör till informationsmodellen. Avvisat.
- **Aggregerar (`C-100`) som fjärde relation.** Ordlistan har bara en sorts del-av. Avvisat.
- **En relation mellan informationsobjektet och begreppet.** Pekaren säger redan det. Avvisat.
- **Rutan utan typord och ikon.** I en begreppsmodell är alla rutor begrepp. Men ordet och ikonen gör ritningen lättare att läsa. Avvisat.
- **Typens egen ikon när begreppet är en av katalogens typer.** Då får en ritning två sorters ikon för samma sorts ruta. Avvisat.
- **Ett eget område för begreppen i de blandade ritningarna.** Rutorna skulle stå utan linjer. Avvisat.
- **Element av katalogens egna 227 begrepp.** De gäller redan. Avvisat.
- **Ordlistan bär två lydelser, en för nuläget och en för målläget.** Då svarar den inte på vad begreppet är. Avvisat.

## Konsekvenser

- Nya begrepp: Begrepp (`C-239`) och Begreppsperspektiv (`C-240`). Ändrad definition: Informationsperspektiv (`C-066`).
- Ändrade anmärkningar: Arkitekturperspektiv (`C-036`), Arkitekturdisciplin (`C-116`), Informationsobjekt (`C-060`) och de sju äldre perspektiven, som nu säger åtta.
- Sidan Notationen säger att begreppen har inget område och hur rutan ser ut. Ordlistan i `CONTEXT.md` säger åtta perspektiv.
- Exemplet Myndigheten för föreningsstöd har ett avsnitt Begrepp.
- Begrepp (`C-239`) har en rad i tabellen mot SBVR, för concept. Raderna mot general concept, UML och ARIS prövas mot källorna i #388.
- Programmet kan ännu inte skriva in ett antaget begrepp i ordlistan, märka en kandidat eller rita en begreppsruta ur en post. Det är interlingua #1843.
- Notationen behöver en ikon till, begreppets.
- Meningen i beslut 23, att katalogen inte beskriver sin egen filmodell med begrepp för Begrepp, Term och Definition, står kvar. Begrepp (`C-239`) är typen för verksamhetens begrepp, inte för katalogens filer.
