# ArchiMate och TOGAF nämns bara som namn, och tabellen och motsvarigheterna tas bort tills The Open Group har gett lov

Beslutat av Nicklas 10 december 2026, i grillningen av #372, eftersom katalogen inte ska bygga på ett verk som The Open Group äger rätten till utan att ha lov.

## Sammanhang

Katalogen hade en mappningstabell för ArchiMate, `mapping/archimate.yaml`. 87 av 224 begrepp hade under rubriken Motsvarigheter ett stycke om vad som motsvarar begreppet i ArchiMate, och sex av dem nämnde också TOGAF. Ingen definition nämnde någon av dem.

Rättighetstexten i de två specifikationerna lästes i grillningen. ArchiMate 3.2 säger att ingen del får återges utan lov. Den säger också att den som implementerar specifikationen får använda dess namn och etiketter. Om en mappningstabell är en implementation säger den inte. ArchiMate 4 förbjuder dessutom, utan skriftligt lov, att publikationen används med AI-verktyg för att ta fram innehåll. Katalogens texter skrivs med ett sådant verktyg.

## Beslut

- **Katalogen ber The Open Group om lov.** Ett brev ber om lov för fyra saker: att publicera mappningstabellen, att skriva i ett begrepps text vad som motsvarar det i ArchiMate och TOGAF, att texterna tas fram med ett AI-verktyg och ges ut under CC BY 4.0, och att programmet interlingua läser och skriver ArchiMates filformat och ges ut under Apache 2.0. Brevet gäller ArchiMate 3.2 och 4.
- **Tabellen och motsvarigheterna tas bort medan frågan väntar.** De tas bort ur dagens filer och därmed från gestaltadet.se. Git behåller dem i historiken, och ett lov lägger tillbaka dem.
- **ArchiMate får nämnas som namn.** Metamodell (`C-039`) nämner modelleringsspråket som exempel på en annan metamodell. Notation (`C-212`) nämner det i exemplet där Myndigheten för föreningsstöd ritar handläggningen av en bidragsansökan två gånger.
- **Namnet skrivs efter The Open Groups regler för varumärken på gestaltadet.se.** Reglerna är villkoret för att nämna namnet i redaktionell text utan lov. Namnet står som bestämning till ett vanligt ord: modelleringsspråket ArchiMate. Det får ingen genitiv och inget bindestreck, och det får tecknet ® första gången på en sida. Att det vanliga ordet står före namnet är en läsning av reglerna för svenskan; de säger inget om ordföljd på andra språk.
- **De två sidorna får en rad om varumärket.** Raden står sist i anmärkningen under Metamodell (`C-039`) och Notation (`C-212`): "ArchiMate är ett registrerat varumärke som tillhör The Open Group."
- **TOGAF nämns inte på gestaltadet.se.** Posten "TOGAF:s innehållsmetamodell" stryks ur exemplen under Metamodell (`C-039`), eftersom innehållsmetamodellen är en del av ramverket och inte dess namn.
- **Inget ur ArchiMate eller TOGAF återges.** Det gäller ett typnamn, en term, en regel och en jämförelse med vad de säger. "Motsvarar ArchiMates Business Service" under Verksamhetstjänst (`C-127`) stryks. Parenteserna i `CONTEXT.md` som säger vad *architecture domain* betyder i TOGAF stryks också.
- **Stycket om ArchiMate eller TOGAF under Motsvarigheter stryks helt.** Det gäller även när stycket säger något om katalogen, som under ger form åt (`C-232`). Ett stycke om en annan standard som hänvisar till ArchiMate skrivs om så att det står själv.
- **Inget begrepp tas bort och inget byter namn.** realiseras av (`C-094`) och de andra relationstyperna behåller sina namn. Att en specifikation använder ett ord ger ingen rätt till ordet.
- **De elva andra mappningstabellerna står kvar.** De kommer från andra utgivare. Deras kommentarer som hänvisar till ArchiMate-tabellen skrivs om.
- **Besluten, proven och undersökningarna under `docs/` lämnas som de är.** De syns på GitHub men inte på gestaltadet.se. Historiken på GitHub lämnas också.
- **De två specifikationerna ligger kvar i `docs/kallor/ej-delbara/`, och raderna om dem står kvar.** ArchiMate 4-filen öppnas inte med ett AI-verktyg förrän lov finns.
- **Interlingua lämnas orört.** Programmet ligger i ett privat repo och sprider inget.
- **Tystnad räknas som nej.** Har The Open Group inte svarat 31 januari 2027 gäller borttagningen tills vidare.

## Övervägda alternativ

- **Att inte nämna ArchiMate och TOGAF alls.** Så löd beställningen i #372. Ett namn som pekar ut en standard återger inget ur den, och Metamodell (`C-039`) och Notation (`C-212`) behöver ett exempel på en annan metamodell och en annan notation. Avvisat.
- **Att byta namn på relationstyperna som har en motsvarighet i ArchiMate.** Orden är vanliga svenska ord, och ingen kan äga dem. Avvisat.
- **Att låta allt stå tills svaret kommer.** Tabellen skulle då ligga på gestaltadet.se utan lov under tiden. Avvisat.
- **Att göra repot privat tills svaret kommer.** Det gömmer också historiken, men gestaltadet.se slutar troligen fungera, eftersom sajten byggs ur repot. Avvisat.
- **Att behålla den halva av ett stycke som handlar om katalogen.** Det ger 87 omskrivningar som alla bygger på en jämförelse som inte får stå kvar. Avvisat.
- **Att byta exemplen under Metamodell (`C-039`) och Notation (`C-212`) mot BPMN och UML.** Regeln om namn gör bytet onödigt. Avvisat.
- **Raden om varumärket i sidfoten på hela gestaltadet.se.** The Open Group skulle då stå på varje sida, också på de sidor som inte nämner namnet. Avvisat så länge bara två sidor nämner det.

## Konsekvenser

- Katalogen kan inte längre läsa eller skriva ArchiMates filformat. Bostadsbolagets arkitekt, som har ritat områdeskontorens system i ett ArchiMate-verktyg, kan inte läsa in filen med katalogens tabeller.
- Godkännandet av ger form åt (`C-232`) och Förändringsperspektiv (`C-235`) står kvar. Det gäller definitionen, och ingen definition ändras.
- Raderna för ArchiMates implementationslager, som [[0118-forandring-ar-ett-sjunde-perspektiv-med-initiativ-portfolj-och-leverabel-leverabeln-ar-en-elementtyp-och-archimates-implementationslager-far-rader|beslut 118]] lade till, följer med tabellen ut. Resten av beslut 118 gäller.
- Ritningen `layout/Arkitektur/Produkt begreppsmodell.drawio.svg` rörs inte. Sökningen i #372 träffade bokstäver i filens kodade bilddata, inte en text.
- Katalogens `CLAUDE.md` får regeln om namn, så att en senare text inte återinför en motsvarighet.
- Arbetsfilerna följer inte reglerna för varumärken: besluten, ärendena och `CLAUDE.md` är inte redaktionell text på gestaltadet.se.
- Borttagningen görs i #372. #276, #294 och #371 handlar bara om ArchiMate och parkeras. #367 och #369 hoppar över ArchiMate.
- Ett lov läggs tillbaka i ett eget ärende. Vid ett nej eller ett delvis lov avgörs i en ny grillning vad som gäller besluten, proven, undersökningarna, specifikationerna och programmet.
