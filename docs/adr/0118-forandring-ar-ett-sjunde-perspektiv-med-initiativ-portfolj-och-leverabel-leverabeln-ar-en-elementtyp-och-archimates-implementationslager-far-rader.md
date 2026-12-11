# Förändring är ett sjunde perspektiv med initiativ, portfölj och leverabel, leverabeln är en elementtyp, och ArchiMates implementationslager får rader

*Perspektiven är åtta sedan [[0126-begrepp-ar-en-elementtyp-i-ett-eget-attonde-perspektiv-elementet-star-for-posten-i-ordlistan-och-posten-bar-definitionen-som-galler|beslut 126]], som lade till Begreppsperspektiv (`C-240`).*

Beslutat av Nicklas 9 december 2026, i grillningen av #12, när mappningstabellen för ArchiMate lämnade hela implementations- och migrationslagret utanför och en export därför tappade varje initiativ.

## Sammanhang

ArchiMate 3.2:s implementations- och migrationslager har fem element: Work Package, Deliverable, Implementation Event, Plateau och Gap. Tabellen `mapping/archimate.yaml` täckte bara kärnan och några motivationselement. Initiativ (`C-012`) stod under `unmapped-concepts`, så en ArchiMate-fil ur lagret saknade initiativen.

Katalogen hade tagit ställning till lagret styckevis. [[0010-initiativ-ar-en-elementtyp-i-strategiperspektivet|Beslut 10]] lade initiativet i strategiperspektivet (`C-108`) och avfärdade ett sjunde perspektiv utan att pröva det. [[0019-malet-forblir-styrmedel-och-ritas-som-styrmedelselement-portfolj-ar-en-elementtyp|Beslut 19]] gjorde Leverabel (`C-171`) och Verksamhetsförändring (`C-172`) till begrepp utan typ och lade Portfölj (`C-011`) i strategiperspektivet.

Kapitel 12 i ArchiMate 3.2 lästes i källan. Ett Work Package är en serie handlingar som ska ge bestämda resultat inom bestämd tid och med bestämda resurser. Det kan vara en uppgift, en sprint, ett delprojekt, ett projekt, ett program eller en projektportfölj, och det kan bestå av andra Work Package. Ett Plateau är ett relativt stabilt läge hos arkitekturen under en begränsad tid, och ArchiMate nämner TOGAF:s baseline-, transitions- och målarkitektur som exempel. En Gap konstaterar skillnaden mellan två Plateau. En Implementation Event markerar en tidpunkt i genomförandet.

Katalogen mappar mot ArchiMate 3.2 (#294). Kapitel 12 i ArchiMate 4 lästes också, för att se om skillnaderna påverkar beslutet. Version 4 behåller Work Package och Plateau med samma definitioner, och Deliverable heter där bara ett resultat av ett Work Package. Version 4 stryker Gap och Implementation Event. En Gap ersätts av en egen variant av Assessment eller Deliverable, och en Implementation Event av den allmänna Event. Skillnaderna stöder besluten om Gap och Implementation Event nedan, och inget av dem ändras av version 4.

En rad i tabellen kan bara peka på en elementtyp eller ett styrmedel, och `check` vägrar annars (interlingua #1679). Plateau och Gap kan alltså inte få en rad till ett begrepp utan typ.

## Beslut

- **Förändringsperspektiv (`C-235`) är ett sjunde perspektiv.** Definitionen är "arkitekturperspektiv som avser verksamhetens tidsbegränsade förändringsinsatser, det de lämnar ifrån sig och portföljerna där de vägs mot varandra". Perspektivet täcker Initiativ (`C-012`), Portfölj (`C-011`) och Leverabel (`C-171`). Verksamhetsarkitekturen håller det. Strategiperspektivet behåller förmåga, värdeström, värdeerbjudande och värde.
- **Perspektivet rymmer bara det tidsbegränsade arbetet.** Det löpande vidmakthållandet (`C-224`) är inget initiativ och hör inte hit. Det stannar i lösningsstyrningen (`C-047`) och betalas ur lösningens ram. Ett vidmakthållande som görs som initiativ hör hit, till exempel bytet av det uttjänta Ärendesystemet hos Myndigheten för föreningsstöd.
- **Ett initiativ kan bestå av initiativ.** En del är ett eget initiativ när den har en egen ägare och en egen ram. Automatisk beräkning av verksamhetsbidraget ändrar både Ansökningshandläggningen och Registerförvaltningen. Får delen i Registerförvaltningen en egen ägare och en egen ram är den ett initiativ i Automatisk beräkning. En sprint eller en uppgift utan egen ägare registreras inte, utan står i initiativets plan.
- **Leverabel (`C-171`) är en elementtyp.** Leverabeln realiseras av (`C-094`) initiativet, och det element leverabeln blir realiseras av leverabeln. Leverabeln Beräkningstjänsten med hämtning ur registret realiseras av Automatisk beräkning, och applikationen Beräkningstjänsten realiseras av leverabeln. Initiativet påverkar (`C-102`) fortfarande förmågan och målet direkt. Kraven (`C-021`) gäller leverabeln: kravet att Automatisk beräkning ska vara klar före nästa ansökningsomgång gäller leverabeln, inte applikationen. En leverabel behöver inte bli ett annat element, till exempel en utbildning av handläggarna.
- **Verksamhetsförändring (`C-172`) står kvar som begrepp.** Den är skillnaden mellan nuläget och målbilden och räknas fram ur beskrivningarna. Förändringsperspektivets anmärkning nämner den.
- **Tabellen får en rad för vart och ett av de fem elementen.** Work Package pekar på Initiativ (`C-012`) och Deliverable på Leverabel (`C-171`), ingen av dem tveksam. En projektportfölj som en annan modell ritar som Work Package blir ett initiativ vid inläsning och typas om för hand till Portfölj (`C-011`).
- **Plateau, Gap och Implementation Event står som omappade, med skäl.** Plateau är det läge en beskrivning med ett tidsperspektiv (`C-037`) uttrycker, och lagret håller beskrivningen, inte ett element för läget. Gap är gapanalysen (`C-105`), som står bredvid de två beskrivningar den jämför, med egen text och egna diagram. Implementation Event blir inget element: ett initiativs tidpunkter står i dess plan, och starten är ett styrbeslut (`C-019`).
- **Strategilagret får ett eget ärende.** Capability, Value Stream, Resource och Course of Action saknar rader av samma skäl som implementationslagret saknade dem.

## Övervägda alternativ

- **Initiativ och portfölj stannar i strategiperspektivet.** Strategiperspektivets definition, vad verksamheten lovar och behöver kunna, täcker inte arbetet som förändrar verksamheten. Avvisat. Skälet i beslut 10 mot ett sjunde perspektiv var att det vore tungt. Men perspektivet styr bara vilken vy en typ listas i, vem som äger den och dess färg. Relationer går mellan perspektiven, och ett diagram kan visa delar av flera vyer. Ett initiativ kan alltså stå bredvid förmågan det utvecklar fast de hör till olika perspektiv.
- **Perspektivet rymmer också det löpande arbetet med en lösning.** Det kräver en ny typ för förvaltningens arbete, och ArchiMates lager rymmer bara det tidsbegränsade. Avvisat.
- **Work Package mappas till initiativet, märkt tveksam.** En sprint och ett delprojekt är också Work Package. Avvisat till förmån för att ett initiativ kan bestå av initiativ, så att raden inte behöver märkas.
- **Beslut 19 står kvar för leverabeln.** Varje leverans blir ett element i stället för två. Men kraven, ägarens ansvar och mottagandet gäller leverabeln, och en utbildning blir inget annat element. Avvisat.
- **Plateau som ett nytt begrepp för läget.** Katalogen säger att varje arkitekturobjekt har exakt en arkitektur (`C-031`), och det avsedda läget finns bara i en beskrivning. Avvisat.
- **Gap som Verksamhetsförändring (`C-172`).** Verksamhetsförändringen är en effekt, till exempel att handläggningen går en timme fortare per ärende. ArchiMates Gap är ett konstaterande av vilka element som skiljer två lägen åt, och det är gapanalysen. Avvisat.
- **Implementation Event som Verksamhetshändelse (`C-135`), eller som en fjärde händelsetyp i förändringsperspektivet.** Starten är redan ett styrbeslut och mottagandet något som händer med leverabeln. Kvar blir bara tidpunkter. Avvisat.
- **Tabellen behåller bara kärnan.** Initiativen saknas då i varje export. Avvisat.

## Konsekvenser

- Ny `C-235 Förändringsperspektiv`, med `covers` Initiativ, Portfölj och Leverabel. Definitionen är skriven av AI och godkänd 2026-12-09. `C-108 Strategiperspektiv` täcker inte längre initiativ och portfölj.
- `C-171 Leverabel` får `kind: element-type`, med ny anmärkning, motsvarighet och nya exempel. `C-012 Initiativ` får stycket om delar och en ny motsvarighet. `C-011`, `C-017`, `C-036`, `C-066`, `C-108`, `C-109`, `C-110`, `C-111`, `C-144` och `C-190` säger sju perspektiv eller nämner förändringsperspektivet. `C-037`, `C-078` och `C-105` får motsvarigheterna för Plateau, Implementation Event och Gap.
- Ett mål som initiativen prövas mot namnger också förändringsperspektivet bland sina `perspectives`. Annars syns det inte i samma vy som initiativen.
- `mapping/archimate.yaml` får fem rader, och `C-012` lämnar `unmapped-concepts` där. I `mapping/aris.yaml` står `C-171` under `unmapped-concepts`, som initiativet.
- `CONTEXT.md` säger sju perspektiv.
- Interlingua kan inte ge ett befintligt begrepp en typ eller flytta det till ett annat perspektiv (interlingua #1549). `C-108` och `C-171` ändrades för hand.
- Leverabelns relationer behöver prövas i ett exempel med element när lagret får ett. Tabellen säger vad en export skriver, men lagret har inga element som visar det.
