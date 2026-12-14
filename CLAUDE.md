# CLAUDE.md: gestaltadet-katalog

GestaltaDets begreppskatalog: begreppen, mappningstabellerna, besluten bakom dem och de två exempelorganisationerna. Publik, CC BY 4.0. Programmet som läser lagret är interlingua (`~/Devbox/interlingua`, `nickdin/interlingua`); dess README säger hur det används. Filen är på svenska som allt annat här, eftersom läsaren är svensk och data aldrig översätts.

## Svenska

Data och samtal här är svenska. Översätt aldrig data för att kod eller text ska läsas lättare. Engelska ord som är termer i sig (EDGY:s *journey*) står kvar som främmande ord.

## Katalogens enda hem

En definition ändras här och ingen annanstans. Element, relationer, beskrivningar och vyer skrivs med `interlingua`-kommandona, inte för hand; text under rubrikerna i en fil får läggas till.

## Ingen verklig organisation

Katalogen är allmän och nämner ingen verklig arbetsgivare, enhet, system eller internt dokument, varken i filerna, i commit-meddelandena eller i ärendena. Varje exempel hämtas ur de två påhittade organisationerna i `docs/exempel/`: Myndigheten för föreningsstöd och bostadsbolaget. Lag och allmänna ramverk nämns fritt: förvaltningslagen, myndighetsförordningen, pm3, ArchiMate, BPMN, DMN, SBVR. ArchiMate och TOGAF nämns bara som namn. Inget ur dem återges: inget typnamn, ingen term, ingen jämförelse med vad de säger, så länge tillstånd saknas (#372). I en text på gestaltadet.se står namnet som bestämning till ett vanligt ord, modelleringsspråket ArchiMate, utan genitiv och bindestreck och med ® första gången på sidan, och TOGAF nämns inte där. Namnen på OMG:s standarder skrivs efter OMG:s regler för varumärken i begreppens texter, de publicerade dokumenten och mappningstabellerna (#376). Namnet står aldrig i genitiv: Task i notationen BPMN, the BPMN Task. Namnet står alltid efter ett vanligt ord: notationen BPMN, CMMN, DMN och SDMN, språket UML och VDML, metamodellen BACM och SMM, modellen BMM, standarden SBVR. Bara inom parentes efter det utskrivna namnet står förkortningen ensam (#380). Första gången på en sida får UML tecknet ® och BMM, BPMN, CMMN, DMN, SBVR, SMM och VDML tecknet ™. BACM och SDMN får inget tecken. Raden om att namnen är varumärken som tillhör Object Management Group, Inc. står i sidfoten, `footer` i `settings.yaml`. Sidan Historik får inget tecken, eftersom den visar gamla commit-meddelanden som inte går att ändra (interlingua #1772). Ett behov som en verklig organisations dokument gav upphov till skrivs som ett allmänt behov. Arbete som kräver att en verklig organisation nämns hör till ett privat repo, inte hit.

## Skriv ut termen

Ett id säger Nicklas ingenting ensamt: skriv alltid termen vid det, "Uppdrag (C-149)", i samtal, frågor, ärenden och commit-meddelanden.

## Klarspråk

All text som skrivs här, anmärkningar, beslut, exempel och ordlistan, skrivs i klarspråk med `klarsprak`-skillen: det viktigaste först, ett ämne per stycke, en tanke per mening, aktören utsatt, samma ord för samma sak. Nivån är Lösning (C-055) efter #42. En text som skrivs under en grillning skrivs om innan den checkas in; definitionerna rörs inte utan egen grillning.

En definition står på egna ben: den som har något framför sig ska kunna sortera det med bara definitionen. En regel i anmärkningen eller en sorteringsfråga får hjälpa, men den ersätter aldrig det definitionen ska säga (Nicklas, 2026-12-07, i grillningen av #66).

## Vem som skrivit texten

Varje text på gestaltadet.se har ett av fyra lägen (ADR 0039): skriven av Nicklas; skriven av Nicklas, redigerad av AI och godkänd; skriven av AI, granskad och godkänd av Nicklas; skriven av AI, inte granskad.

- Bara Nicklas godkänner, en namngiven text i taget. Skriv in godkännandet med datum när han pekat ut texten. Märk aldrig något som godkänt på eget initiativ.
- Ny text från Claude är alltid "skriven av AI, inte granskad".
- Så länge `settings.yaml` inte namnger någon ägare (`owner`) är märkningen avstängd, och interlingua visar inget läge; en ny text utan märkning är då inget fel.
- Varje ordändring av Claude i en godkänd text tar bort godkännandet, även ett kommatecken. Säg det innan du ändrar i en godkänd text. Två ändringar tar inte bort det: att texten flyttas eller får en ändrad länk, och ett exakt byte av ett ord mot ett annat som Nicklas beställt.
- Besluten i `docs/adr/` är arbetsanteckningar och publiceras inte på gestaltadet.se (beslut 82). Ingen text på sajten hänvisar till ett beslut; beslutet nämner i stället begreppets id. Ordet är beslut, inte ADR. Ett nytt besluts första rad säger vem som beslutade, när och varför.
- Ingen text på sajten talar om Nicklas i tredje person. Vem som skrivit en text visas av märkningen. I ett beslut i `docs/adr/` är första raden, om vem som beslutade, den enda som nämner honom; resten skrivs utan namn, "avvisat" och inte "avvisat av Nicklas" (Nicklas, 2026-12-02). De äldre beslut som bryter mot det skrivs om i #255.

## Första utkastet

Nicklas skriver första utkastet. Claude skriver inget utkast till en definition och föreslår ingen lydelse förrän utkastet finns. Sedan prövar Claude utkastet mot exempel och klarspråksreglerna och säger var det brister; den nya lydelsen skriver Nicklas. Undantag gäller bara när Nicklas säger "skriv ändå" om en namngiven text (Nicklas, 2026-12-08, på prov).

## Grillningar

Varje fråga i en grillning bär ett konkret exempel i själva dialogen, hämtat ur de två exempelorganisationerna. Nicklas avgör frågan på fallet, inte på principen. Exemplen skrivs in i filerna först när svaret är givet.

Varje fråga står för sig själv. Den säger exakt vilken sorts sak den gäller, informationsobjektet, representationen eller förekomsten, lösningen eller leveransen, och vad som ändras till vad. En fråga som bara går att förstå med en annan frågas text är inte färdig; Nicklas bad om en tydligare fråga i sju sessioner mellan 2026-11-12 och 2026-11-20.

Det en fråga påstår om en lag, en föreskrift eller en standard läses i källan innan frågan ställs, aldrig ur minnet. Två sådana påståenden var fel i sak i november 2026, och en omläsning av en föreskrift hittade en skyldighet som frågan hade missat.

## Källor

En källa som hämtas hem för katalogen sparas i `docs/kallor/` och får en rad i `docs/kallor/README.md`. Läs källans villkor först. En källa som inte får delas, eller vars villkor inte säger något om delning, läggs i `docs/kallor/ej-delbara/`. Git hoppar över den mappen, så filen når varken GitHub eller gestaltadet.se. Av en sådan källa skrivs inga längre citat in i katalogen.

## Ritningar

En pil i en ritning i `layout/` som saknar relation i lagret tas inte bort. Lämna pilen och lägg ett `question`-ärende; Nicklas värderar om lagret eller ritningen har rätt.

En ritning läggs i sitt ämnes mapp under `layout/`. Ritningssidan skriver `publish` själv ur de mappar som `drawings:` i `settings.yaml` räknar upp, och en ny ämnesmapp läggs till där.

## Frågor in, ändringar hans

Katalogen är hur Nicklas ser på saker. Frågor, invändningar och förslag från läsare är välkomna som ärenden och besvaras; en ändring i en definition gör Nicklas, eller Claude på hans ord. Arbete på programmet, en funktion, ett fel, ett kommando som beter sig fel, hör till interlinguas tracker, `nickdin/interlingua`, även när det upptäcks här.

## Valvanteckningen

En session här får bocka av och skriva i valvanteckningen `2. Områden/GestaltaDet/GestaltaDet.md` (Nicklas, 2026-11-01 och 2026-11-11). Resten av valvet läser den bara.

## Kontroll

`~/Devbox/interlingua/.venv/bin/interlingua check .` kontrollerar lagret och ska sluta `no violations`.

`check` går igenom även före en ändring. Den bevisar därför aldrig ensam att en ruta om något som ändrats är uppfylld. En sådan ruta får ett prov som ger ett annat svar på basen än på grenen, sparat under `docs/acceptance-shots/`. Provet ska också falla på en felaktig kopia av grenen: gör minst en kopia där det rutan handlar om är fel – en omvänd mening, en länk till fel ritning, en felritad romb – och skriv i provets .txt hur provet föll på den.

Ett prov under `docs/acceptance-shots/` är ett daterat utfall: det visar vad som gällde när ärendet stängdes. Att det faller efter ett senare ärende är inget fynd, om katalogen är rätt. Ett äldre prov körs om bara när ett ärendes ruta namnger det.

Interlinguas skrivande kommandon vägrar köra när arbetskopian har ändringar som inte är committade. Committa därför varje steg innan nästa kommando (sett i tre sessioner, 2026-11-02 till 2026-11-05).

## Synk och publicering

Git, remote `nickdin/gestaltadet-katalog`. Commit och push utan att fråga; `main` är enda grenen tills Nicklas säger annat.

Varje push till `main` publicerar. Arbetsflödet `Publicera katalogen` (`.github/workflows/publicera.yml`) bygger då om gestaltadet.se, och bygget tar flera minuter. Kontrollera det efter push med `gh run list --workflow publicera.yml -L 1`, och säg i svaret om sajten är uppdaterad. Sajtens sidor ligger under https://gestaltadet.se/katalog/; utan `katalog/` svarar de 404. Sajten publicerar bara det `settings.yaml` räknar upp under `documents` och `drawings`; `docs/exempel/` och `docs/research/` når den inte, så en ändring där gör inte sajten uppdaterad.

## Agent skills

### Issue tracker

Ärendena bor i GitHub Issues i `nickdin/gestaltadet-katalog`, publikt. De tar katalogens arbete och sajtens: ritningarna, startsidan och den grafiska profilen. Programmets arbete går till `nickdin/interlingua`. Tavlan är https://github.com/users/nickdin/projects/22. Se `docs/agents/issue-tracker.md`.

### Triage labels

Två etiketter per öppet ärende: en typ (`bug`, `enhancement`, `question`) och en status (de fem standardrollerna plus `parked`), samt ämnesetiketten `needs-grilling`. Se `docs/agents/triage-labels.md`.

### Domain docs

Single-context: en `CONTEXT.md` i roten, ordlistan, och en `docs/adr/` i roten; begreppen definieras bara i `concepts/`. Se `docs/agents/domain.md`.
