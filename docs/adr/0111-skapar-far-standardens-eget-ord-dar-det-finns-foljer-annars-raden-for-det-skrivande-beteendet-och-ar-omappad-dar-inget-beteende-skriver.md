# Skapar får standardens eget ord där det finns, följer annars raden för det skrivande beteendet och är omappad där inget beteende skriver

Beslutat av Nicklas 8 december 2026, i grillningen av #279, när relationstypen skapar (`C-223`) hade lästs mot källan till var och en av de elva mappningstabellerna.

## Sammanhang

[[0097-beteendet-skapar-objektet-med-en-egen-relationstyp-och-atkomsten-foljer-av-den|Beslut 97]] gav katalogen relationstypen skapar (`C-223`). Tabellerna mot ArchiMate, ARIS och UML sa sedan dess att den var omappad, eftersom ingen hade läst den mot källorna. De åtta andra tabellerna nämnde den inte. Ärende #279 frågade vilken rad i varje tabell som motsvarar relationen.

Beslut 97 säger också att den som skapar ett objekt skriver i det, och att den åtkomsten inte ritas dessutom. En tabell där skapar (`C-223`) är omappad tappar därför hela pilen, också skrivandet. Hos Myndigheten för föreningsstöd skapar handläggningen Pröva en ansökan Ärendebeslutet. Utan rad i tabellen ser läsaren av den andra notationen ingen pil alls mellan de två.

Källorna visade tre lägen. UML har ett eget ord för att skapa. ArchiMate, BPMN, VDML och BACM har bara en pil för det ett beteende lämnar ifrån sig eller skriver. ARIS, CMMN, BMM, DMN, SDMN och SBVR har inget skrivande beteende som tabellen kan låta relationen följa.

## Beslut

- **Regeln har tre steg.** Skapar (`C-223`) får standardens eget ord för att skapa, där standarden har ett. Annars följer den raden där det skrivande beteendet redan står. Den är omappad där tabellen inte har något skrivande beteende att följa.
- **UML: Usage med stereotypen «Create», från aktiviteten till klassen.** UML säger om det beroendet att klienten skapar förekomster av leverantören, och det är katalogens definition. Aktiviteten Pröva en ansökan får ett «Create»-beroende till klassen Ärendebeslut. Raden ObjectFlow bär fortfarande bara har åtkomst till (`C-101`). Ett aktivitetsdiagram visar därför inget flöde till det objekt aktiviteten skapar. Det läses i klassdiagrammet.
- **ArchiMate: Access, bredvid har åtkomst till (`C-101`).** Access täcker att skapa, läsa, ändra och ta bort. Pröva en ansökan skapar Ärendebeslutet och skriver i Ärende, och båda blir en skrivande Access.
- **BPMN: Data Association, bredvid har åtkomst till (`C-101`).** BPMN säger bara att aktivitetens utdata kopieras till dataobjektet.
- **VDML: DeliverableFlow från aktivitet till aktivitet, bredvid har åtkomst till (`C-101`).** Processen Ta fram statistik skapar Riskindikator per förening, som tillsynen använder. Det blir ett flöde mellan de två aktiviteterna.
- **BACM: raden där processen lämnar ett utfall, bredvid har åtkomst till (`C-101`).** BACM låter processen peka på ett utfall, ett tillstånd hos objektet, och aldrig på objektet.
- **En rad med två begrepp läses som har åtkomst till (`C-101`) när filen kommer från ett annat verktyg.** Filen säger inte vilket av de två som menas. Det är samma lösning som Association har för associeras med (`C-099`) och ansvarar för (`C-208`).
- **ARIS: omappad.** ARIS-manualen kopplar en funktion till data med ord som säger att funktionen lämnar något ifrån sig, inte att den skapar förekomsterna. Tabellen saknar dessutom rad för både Verksamhetsobjekt (`C-159`) och Informationsobjekt (`C-060`), tills en riktig export är läst.
- **CMMN: omappad.** CMMN har ordet create, men som en händelse på objektet. Pilen går från objektet till den uppgift som händelsen utlöser. Att Ärendebeslutet skapas kan utlösa uppgiften Expediera beslutet, men CMMN säger inte vilken uppgift som skapade det.
- **BMM: omappad.** BMM säger att en process levererar ett erbjudande, och erbjudandet är en Produkt (`C-014`). Skapar (`C-223`) slutar i ett verksamhetsobjekt eller ett informationsobjekt, och BMM har inget av dem.
- **DMN, SDMN och SBVR: omappad.** Ett beslut i DMN räknar fram ett värde och skriver ingenting. SDMN har bara dataobjekt, och varje pil går mellan två av dem. SBVR beskriver vad som är känt och inte vad som görs.

## Det som går förlorat

- **Läsaren ser inte vilket objekt beteendet skapar.** Det gäller ArchiMate, BPMN, VDML och BACM. Pilen till Ärendebeslutet, som handläggningen skapar, ser ut som pilen till Ärende, som den bara ändrar i.
- **VDML kan inte visa ett objekt som aldrig lämnar beteendet.** Ett flöde kräver en mottagare. Anta att Pröva en ansökan skapar Kompletteringsbegäran, som bara används inne i handläggningen. Den går inte att rita i VDML.
- **I BACM slutar pilen i ett tillstånd.** Utfallet Ärendebeslut finns ser ut som utfallet Ärende avgjort.

Varje delad rad säger sin förlust i tabellen.

## Övervägda alternativ

- **Omappad överallt där standarden saknar ett eget ord för att skapa.** Tabellerna hade då inte påstått mer än källan säger. Men åtkomsten ritas inte bredvid skapar (`C-223`), så läsaren av ArchiMate eller BPMN hade inte fått någon pil alls till Ärendebeslutet. Avvisat.
- **UML: CreateObjectAction.** Det är ett steg inne i aktiviteten och ingen relation, och det skapar enligt UML en tom förekomst utan värden. Avvisat.
- **UML: «Instantiate».** Det talar om klassens operationer och inte om beteendet. Avvisat.
- **UML: ObjectFlow bär också skapar (`C-223`).** Objektet hade då synts i aktivitetsdiagrammet. Men samma relation hade ritats på två sätt i samma standard. Avvisat.
- **ARIS: en rad för has as output, märkt som osäker.** Ordet säger utdata och inte skapande, och relationen hade inte haft något objekt att sluta i. Avvisat.
- **CMMN: Case File Item On-Part med händelsen create.** Pilen går åt fel håll och pekar på den som reagerar, inte på den som skapar. Avvisat.
- **BMM: business process delivers offering.** Den slutar i en produkt och säger levererar. Avvisat.

## Konsekvenser

- De elva mappningstabellerna säger var skapar (`C-223`) står. I UML-tabellen är raden för Usage «create» delad i två: från en aktivitet till en klass är den skapar (`C-223`), och mellan andra klasser är den som förut omappad, eftersom den då hör till programvarans insida.
- Källorna är lästa och sparade i mappen som inte delas, med var sin rad i `docs/kallor/README.md`. Villkoren förbjuder att de läggs ut.
- Beslut 97 har fått en not.
- Programmet skriver ännu inte skapar (`C-223`) som en skrivande pil vid export, och känner inte igen sin egen relation när filen kommer tillbaka. Det har ärende #1648 hos interlingua.
- Läsningen gav tre sidofynd, som har var sitt ärende. DMN-tabellen säger version 1.7, som bara finns som betaversion (#353). CMMN-tabellens rad för har åtkomst till (`C-101`) pekar på en utlösare som går från objektet (#354). BMM-tabellen saknar rad för två av standardens samband (#355).
- #279 stängs.
