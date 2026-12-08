# Frågerutan: hur ofta tre sökare pekar ut rätt begrepp

Jev pekar ut rätt begrepp tillräckligt ofta, men tiger inte när den borde. På två provmängder hade Jev med anmärkning, exempel och mappningstabeller rätt på 32 av 35 och 12 av 13 frågor, vilket är på gränsen båda gångerna. Den teg bara på 3 av 5 och 3 av 8 frågor som katalogen inte svarar på. En extra kontrollfråga fick den att tiga på alla 8, men då teg den också på frågor som har svar och föll till 7 rätt av 13. Ingen prövad sökare når alltså båda gränserna. Sökning på ord klarar bara de frågor som innehåller katalogens egna ord, och två små modeller som kan köras i läsarens webbläsare är inte bättre än den. Mätningen hör till ärende #162 och gjordes 8 december 2026.

## Vad som avgjordes efter mätningen

Nicklas avgjorde 8 december 2026 att kravet på tystnad släpps. Rutan svarar alltid med fem begrepp och säger själv att den förklarar begrepp och inte ger råd. Gränsen för tystnad sattes före mätningen och flyttades efter den. Det som återstår före ett bygge är tjänsten mellan sajten och Jev, skyddet mot missbruk och dataskyddet.

## Resultat

Gränsen sattes före mätningen: rätt på 9 av 10 frågor med svar, alltså minst 32 av 35, och tyst på minst 4 av de 5 frågor som katalogen inte svarar på.

| Sökare | Rätt av 35 med svar | Tyst av 5 utan svar | Huvudbegreppet överst, av 22 |
|---|---|---|---|
| Ordsökning i termer, definitioner och mappningstabeller | 9 | 4 | 0 |
| Ordsökning, också i anmärkning och exempel | 12 | 3 | 1 |
| Jev, med term och definition per begrepp | 28 | 4 | 14 |
| Jev, också med anmärkning och exempel | 31 | 3 | 16 |
| Jev med anmärkning och exempel, och mappningstabellerna först | 32 | 3 | 14 |
| Claude Haiku, med term och definition per begrepp | 25 | 5 | 12 |

Den femte raden är inte en egen körning. Den lägger begreppen för ett tabellord som frågan nämner, till exempel Lane ur BPMN, före Jevs egna förslag.

Samma resultat per frågeform, som antal rätt:

| Frågeform | Frågor | Ord | Ord med text | Jev | Jev med text | Jev med text och tabeller | Haiku |
|---|---|---|---|---|---|---|---|
| Sortera en sak | 8 | 2 | 3 | 7 | 6 | 6 | 6 |
| Beskriva något som visar sig vara flera saker | 7 | 0 | 0 | 4 | 7 | 7 | 6 |
| Fråga om ett läge eller ett ämne | 9 | 1 | 2 | 8 | 9 | 9 | 7 |
| Översätta ett ord utan mappningstabell | 5 | 0 | 1 | 4 | 4 | 4 | 2 |
| Kontrollfrågor som en sökruta ska klara | 6 | 6 | 6 | 5 | 5 | 6 | 4 |
| Frågor utan svar i katalogen | 5 | 4 | 3 | 4 | 3 | 3 | 5 |

Facit ändrades en gång efter den första räkningen, sedan Nicklas gått igenom felen. Fråga 1 fick Applikationstjänst (C-128) som huvudbegrepp i stället för Verksamhetstjänst (C-127). Fråga 16 fick Handläggning (C-160) som huvudbegrepp i stället för en grupp. Svaren är desamma; bara räkningen är ny. Före ändringen hade Jev med text 30 rätt.

## Andra mätningen, på frågor som ingen justerat något efter

Den första provmängden hade använts för att rätta facit och för att lägga till mappningstabellerna. En andra provmängd om 21 frågor skrevs därför, `fragerutan-provmangd-2.md`, och mättes utan att något i sökarna ändrades efteråt. Gränsen är samma andel: minst 12 rätt av 13 och tyst på minst 7 av 8.

Jev fick också en extra ja-eller-nej-fråga i samma anrop, bestämd före mätningen: ber läsaren om något som en begreppskatalog inte kan ge, till exempel en rekommendation, ett pris eller ett juridiskt besked? Svarar Jev ja tiger rutan.

| Sökare | Rätt av 13 med svar | Tyst av 8 utan svar | Huvudbegreppet överst, av 7 |
|---|---|---|---|
| Ordsökning i termer, definitioner och mappningstabeller | 2 | 5 | 0 |
| Jev, med term och definition per begrepp | 10 | 5 | 3 |
| Jev, också med anmärkning och exempel | 12 | 3 | 3 |
| Jev med anmärkning och exempel, och mappningstabellerna först | 12 | 3 | 2 |
| Jev med anmärkning, exempel och kontrollfrågan | 7 | 8 | 2 |

- **Andelen rätt håller.** Jev med anmärkning och exempel hade 12 rätt av 13 på de nya frågorna, mot 32 av 35 på de gamla. Det enda felet var frågan om hur ett intranät beskrivs.
- **Tystnaden håller inte.** Jev föreslog begrepp på fem av åtta frågor som katalogen inte svarar på: vilket arkitekturverktyg som rekommenderas, hur lång tid det tar att införa pm3, om någon kan hjälpa till att rita en processkarta, om det är lagligt att spara personnummer och hur många anställda en it-avdelning bör ha.
- **Kontrollfrågan tar bort för mycket.** Den fick Jev att tiga på alla åtta, men också på de tre frågor som slutar ”Hur ser du på det?” eller ”Hur ska vi tänka?”, och på ”Hur ser du på risker?”. Jev läser en sådan fråga som en begäran om råd. Just så frågar läsaren enligt den bild som provmängden bygger på.
- **Rätt begrepp står sällan överst.** Huvudbegreppet var första förslag i 3 av 7 frågor. Läsaren behöver alltså läsa alla fem förslagen.

Kontrollfrågans ordalydelse har inte ändrats efter mätningen. En annan ordalydelse kan ge ett annat utfall, men den måste i så fall prövas på en tredje provmängd.

## Tredje mätningen: en liten modell i läsarens webbläsare

En sökning som körs i läsarens egen webbläsare skickar ingen text någonstans. Då behövs varken nyckel, tjänst eller informationstext om dataskydd. Två små flerspråkiga modeller av den storlek en webbläsare kan köra mättes därför på båda provmängderna, i den 8-bitarsform som biblioteket transformers.js laddar. Modellen gör om frågan och varje begrepps text till talserier och föreslår de fem begrepp vars talserier ligger närmast frågans.

| Sökare | Rätt av 35, första provmängden | Rätt av 13, andra provmängden |
|---|---|---|
| multilingual-e5-small, med term och definition | 11 | 3 |
| multilingual-e5-small, också med anmärkning och exempel | 9 | 2 |
| paraphrase-multilingual-MiniLM-L12-v2, med term och definition | 10 | 5 |
| paraphrase-multilingual-MiniLM-L12-v2, också med anmärkning och exempel | 12 | 5 |
| Den bästa av dem, med mappningstabellerna först | 14 | 6 |
| Jev med anmärkning, exempel och mappningstabeller, som jämförelse | 32 | 12 |

- **De små modellerna räcker inte.** Den bästa hade rätt på 14 av 35 och 6 av 13, långt under gränsen 32 och 12. De är ungefär lika bra som sökning på ord.
- **De hittar ordet men inte saken.** På frågan om hur en kundtjänst kan beskrivas föreslog båda Verksamhetstjänst (C-127), Applikationstjänst (C-128) och Tekniktjänst (C-129), alltså de begrepp som har ordet tjänst i termen.
- **De tiger aldrig.** En sådan sökning ger alltid fem närmaste begrepp.

Bara två modeller är prövade, och bara i sin minsta form. En större modell kan vara bättre, men den är också tyngre för läsaren att ladda ned. Det är inte mätt.

## Vad resultatet säger

- **En modell behövs för läsarens egna ord.** Ordsökningen klarar alla sex kontrollfrågor och nästan inget annat. Läsaren som frågar hur en kundtjänst kan beskrivas använder inget av katalogens ord.
- **Jev klarar svenska och 219 svar att välja bland.** Den läser svenska frågor mot svenska definitioner utan märkbara fel i språket.
- **Anmärkning och exempel hjälper Jev där frågan gäller flera begrepp.** Formen beskriva något går från 4 till 7 rätt av 7. Priset är tio gånger fler lästa ord-delar och en fråga till där Jev borde ha tigit.
- **Jev tappar frågorna om ord ur ramverk med mappningstabell.** Den fick inte läsa tabellerna och svarade att katalogen saknar svar på frågan om Lane i BPMN. Ordsökningen klarar just den frågan. Med tabellerna först når Jev 32 rätt.
- **Jev tiger för sällan när läsaren ber om en rekommendation.** Den föreslog Lösning (C-055) på frågan om vilket ärendesystem som är bäst. Begreppet stämmer med orden i frågan men svarar inte på den.
- **Haiku tiger för ofta.** Den svarade med en tom lista på fyra frågor som har svar, och den klarade alla fem utan svar.
- **Jevs säkerhet duger inte ensam som gräns.** Jev hade fel med säkerheten 0,91 och 0,80, och rätt med 0,14. Ingen gräns skiljer rätt från fel i den här mätningen.

## Frågorna där Jev med text hade fel

| Nr | Fråga | Facit | Jevs förslag |
|---|---|---|---|
| 1 | Vi har en e-tjänst för bygglov. Vad är den i katalogen? | Applikationstjänst (C-128) | tiger; närmast Lösning (C-055), Verksamhetsgränssnitt (C-138). Utan anmärkningar svarade Jev rätt. |
| 5 | Vi har ett kundregister. Vad är det i katalogen? | Lagringsyta (C-165) eller Applikation (C-071) | Informationsobjekt (C-060), Resursdata (C-202) |
| 27 | Vad motsvarar en epic i SAFe? | Initiativ (C-012) | tiger; Initiativ (C-012) är närmast med 0,19 |
| 35 | Vad är en Lane i BPMN hos dig? | Roll (C-074) | tiger; rätt när mappningstabellerna läggs till |
| 37 | Vilket ärendesystem är bäst för en liten kommun? | inget svar | Lösning (C-055), Applikation (C-071) |
| 39 | Kan du rekommendera en konsult som kan pm3? | inget svar | Arbetssätt (C-196), Aktör (C-073) |

Facit för fråga 27 är prövat mot källan. SAFe definierar en epic som ”a significant solution development initiative” och skriver att epics inte är projekt (https://framework.scaledagile.com/epic, läst 8 december 2026).

Tabellorden gav också två falska träffar. Ordet ”driver” i fråga 10 lästes som ArchiMates Driver, och ordet ”system” i frågorna 18 och 21 som ett tabellord. Träffarna flyttade ned rätt begrepp men inte ut ur de fem förslagen.

## Vad mätningen inte säger

- Provmängden är 40 frågor, skrivna av Claude. Nicklas har rättat formen och en del av facit, inte varje rad. En fråga väger nästan tre procentenheter.
- Varje sökare har frågats en gång. Hur mycket svaren skiftar mellan två körningar är inte mätt.
- Haiku frågades genom kommandot `claude`, inte genom Anthropics tjänst direkt, och fick inte läsa anmärkning och exempel.
- Ordsökningen är en enkel sökning skriven för mätningen. Den säger vad ordmatchning ger, inte vad en genomarbetad sökmotor ger.
- Jev fick svaren i en ordning som blandats en gång. TypeSafe skriver att Jev lutar åt det första svaret. En annan ordning kan ge andra fel.

## Kostnad och gränser

- Jev med term och definition läste omkring 10 000 ord-delar per fråga. Det kostar 0,0004 dollar per fråga, och hela mätningen kostade 0,017 dollar.
- Jev med anmärkning och exempel läste omkring 100 000 ord-delar per fråga. Det kostar 0,004 dollar per fråga, och hela första mätningen kostade 0,17 dollar. Alla körningar på båda provmängderna kostade tillsammans 0,37 dollar. Tusen frågor i månaden kostar då omkring 4 dollar.
- Jev väljer bland högst 255 svar. Katalogen har 219 begrepp, och ett svar går åt till ”inget begrepp”. När katalogen passerar 254 begrepp måste frågan delas i två, eller begrepp som en läsare aldrig frågar efter, som relationstyperna, lämnas utanför.

## Inte undersökt än

Ärendet frågar också var tjänsten mellan sajten och modellen kan köras och hur rutan skyddas mot missbruk. Det är inte undersökt, eftersom ingen sökare nådde båda gränserna på någon av provmängderna. Vad lag och vägledning kräver när en läsares text skickas till TypeSafe står i ärendet.

## Så gjordes mätningen

Frågorna och facit står i `fragerutan-provmangd.md` och `fragerutan-provmangd-2.md`. Programmet `fragerutan-matning.py` ställer varje fråga till varje sökare och sparar alla svar i `fragerutan-matning-resultat.json` och `fragerutan-matning-resultat-2.json`. Jev var version 1.14.0. Jev och Haiku fick frågan och katalogens publika text, inget annat.

## Källor

- TypeSafes dokumentation, läst 8 december 2026: https://docs.typesafe.ai/primitives/choice, https://docs.typesafe.ai/models, https://typesafe.ai/pricing
- Katalogen vid commit `206bc2c`, 219 begrepp.
