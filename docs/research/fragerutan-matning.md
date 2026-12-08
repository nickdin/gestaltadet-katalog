# Frågerutan: hur ofta tre sökare pekar ut rätt begrepp

Ingen av sökarna når gränsen för godkänt. Närmast kommer modellen Jev när den får läsa anmärkning och exempel: rätt på 30 av 35 frågor med svar, mot gränsen 32. Sökning på ord klarar bara de frågor som innehåller katalogens egna ord. Mätningen hör till ärende #162 och gjordes 8 december 2026.

## Resultat

Gränsen sattes före mätningen: rätt på 9 av 10 frågor med svar, alltså minst 32 av 35, och tyst på minst 4 av de 5 frågor som katalogen inte svarar på.

| Sökare | Rätt av 35 med svar | Tyst av 5 utan svar | Huvudbegreppet överst, av 21 |
|---|---|---|---|
| Ordsökning i termer, definitioner och mappningstabeller | 8 | 4 | 0 |
| Ordsökning, också i anmärkning och exempel | 12 | 3 | 1 |
| Jev, med term och definition per begrepp | 27 | 4 | 12 |
| Jev, också med anmärkning och exempel | 30 | 3 | 15 |
| Claude Haiku, med term och definition per begrepp | 25 | 5 | 13 |

Samma resultat per frågeform, som antal rätt:

| Frågeform | Frågor | Ord | Ord med text | Jev | Jev med text | Haiku |
|---|---|---|---|---|---|---|
| Sortera en sak | 8 | 2 | 3 | 7 | 6 | 6 |
| Beskriva något som visar sig vara flera saker | 8 | 0 | 1 | 4 | 7 | 6 |
| Fråga om ett läge eller ett ämne | 8 | 0 | 1 | 7 | 8 | 7 |
| Översätta ett ord utan mappningstabell | 5 | 0 | 1 | 4 | 4 | 2 |
| Kontrollfrågor som en sökruta ska klara | 6 | 6 | 6 | 5 | 5 | 4 |
| Frågor utan svar i katalogen | 5 | 4 | 3 | 4 | 3 | 5 |

## Vad resultatet säger

- **En modell behövs för läsarens egna ord.** Ordsökningen klarar alla sex kontrollfrågor och nästan inget annat. Läsaren som frågar hur en kundtjänst kan beskrivas använder inget av katalogens ord.
- **Jev klarar svenska och 219 svar att välja bland.** Den läser svenska frågor mot svenska definitioner utan märkbara fel i språket.
- **Anmärkning och exempel hjälper Jev där frågan gäller flera begrepp.** Formen beskriva något går från 4 till 7 rätt. Priset är tio gånger fler lästa ord-delar och en fråga till där Jev borde ha tigit.
- **Jev tappar frågorna om ord ur ramverk med mappningstabell.** Den fick inte läsa tabellerna och svarade att katalogen saknar svar på frågan om Lane i BPMN. Ordsökningen klarar just den frågan. De två sökarna kompletterar alltså varandra.
- **Haiku tiger för ofta.** Den svarade med en tom lista på fyra frågor som har svar, och den klarade alla fem utan svar.
- **Jevs säkerhet duger inte ensam som gräns.** Jev hade fel med säkerheten 0,91 och 0,80, och rätt med 0,14. Ingen gräns skiljer rätt från fel i den här mätningen.

## Frågorna där Jev med text hade fel

| Nr | Fråga | Facit | Jevs förslag |
|---|---|---|---|
| 1 | Vi har en e-tjänst för bygglov. Vad är den i katalogen? | Verksamhetstjänst (C-127) | tiger; närmast Lösning (C-055), Verksamhetsgränssnitt (C-138) |
| 5 | Vi har ett kundregister. Vad är det i katalogen? | Lagringsyta (C-165) eller Applikation (C-071) | Informationsobjekt (C-060), Resursdata (C-202) |
| 16 | Hur beskriver jag handläggningen av bidrag hos oss? | minst två av Verksamhetsförmåga (C-069), Handläggning (C-160), Roll (C-074), Organisationsenhet (C-121) | Handläggning (C-160) med säkerheten 0,82, och bara den ur gruppen |
| 27 | Vad motsvarar en epic i SAFe? | Initiativ (C-012) | tiger; Initiativ (C-012) är närmast med 0,19 |
| 35 | Vad är en Lane i BPMN hos dig? | Roll (C-074) | tiger |
| 37 | Vilket ärendesystem är bäst för en liten kommun? | inget svar | Lösning (C-055), Applikation (C-071) |
| 39 | Kan du rekommendera en konsult som kan pm3? | inget svar | Arbetssätt (C-196), Aktör (C-073) |

## Vad mätningen inte säger

- Provmängden är 40 frågor, skrivna av Claude. Nicklas har rättat formen och en del av facit, inte varje rad. En fråga väger nästan tre procentenheter.
- Varje sökare har frågats en gång. Hur mycket svaren skiftar mellan två körningar är inte mätt.
- Haiku frågades genom kommandot `claude`, inte genom Anthropics tjänst direkt, och fick inte läsa anmärkning och exempel.
- Ordsökningen är en enkel sökning skriven för mätningen. Den säger vad ordmatchning ger, inte vad en genomarbetad sökmotor ger.
- Jev fick svaren i en ordning som blandats en gång. TypeSafe skriver att Jev lutar åt det första svaret. En annan ordning kan ge andra fel.

## Kostnad och gränser

- Jev med term och definition läste omkring 10 000 ord-delar per fråga. Det kostar 0,0004 dollar per fråga, och hela mätningen kostade 0,017 dollar.
- Jev med anmärkning och exempel läste omkring 100 000 ord-delar per fråga. Det kostar 0,004 dollar per fråga, och hela mätningen kostade 0,17 dollar. Tusen frågor i månaden kostar då omkring 4 dollar.
- Jev väljer bland högst 255 svar. Katalogen har 219 begrepp, och ett svar går åt till ”inget begrepp”. När katalogen passerar 254 begrepp måste frågan delas i två, eller begrepp som en läsare aldrig frågar efter, som relationstyperna, lämnas utanför.

## Inte undersökt än

Ärendet frågar också var tjänsten mellan sajten och modellen kan köras och hur rutan skyddas mot missbruk. Det är inte undersökt, eftersom ingen sökare nådde gränsen. Vad lag och vägledning kräver när en läsares text skickas till TypeSafe står i ärendet.

## Så gjordes mätningen

Frågorna och facit står i `fragerutan-provmangd.md`. Programmet `fragerutan-matning.py` ställer varje fråga till varje sökare och sparar alla svar i `fragerutan-matning-resultat.json`. Jev var version 1.14.0. Jev och Haiku fick frågan och katalogens publika text, inget annat.

## Källor

- TypeSafes dokumentation, läst 8 december 2026: https://docs.typesafe.ai/primitives/choice, https://docs.typesafe.ai/models, https://typesafe.ai/pricing
- Katalogen vid commit `206bc2c`, 219 begrepp.
