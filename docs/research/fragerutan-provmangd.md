# Provmängd för frågerutan

Provmängden hör till ärende #162. Den mäter hur ofta en sökare pekar ut rätt begrepp när en läsare ställer en fråga till katalogen. Frågorna och facit är förslag tills Nicklas har gått igenom dem. Inget mäts före det.

## Vem som frågar

Läsaren arbetar med arkitektur eller styrning och har fackord från ett annat håll. Tre läsare är vanligast: arkitekten som kan ArchiMate eller TOGAF, den som arbetar med styrning och förvaltning och kan pm3:s ord, och den som ritar och funderar på hur en verklighet ska delas upp. Chefen utan fackspråk är också en läsare, men en ovanlig.

Frågorna är påhittade och nämner ingen verklig organisation. De hämtas inte ur katalogens två exempelorganisationer, eftersom läsaren inte känner dem. Det är ett undantag från katalogens regel om exempel, och det gäller bara den här filen.

## Läsaren vet inte svaret

En fråga i provmängden ska gå att ställa utan att känna katalogen. Läsaren vet inte att en kundtjänst kan ses som flera saker, och frågar därför inte ”är det en sak eller flera?”. Hen frågar ”hur kan vi beskriva den?”. Rutan ska ge läsaren ett perspektiv som hen inte hade när hen kom. En fråga som bara den kan ställa som redan vet svaret hör inte hit.

## Hur facit läses

- **Sortera en sak, fråga om ett läge eller ett ämne och översätta ett ord:** facit har ett huvudbegrepp. Sökaren har rätt när huvudbegreppet finns bland fem förslag. Står två huvudbegrepp med ”eller” räcker det ena: frågan 5 har två, eftersom ett kundregister kan vara både platsen där uppgifterna förvaras och programmet som håller dem.
- **Beskriva något som visar sig vara flera saker:** läsaren vet inte att det är flera saker. Facit är en grupp begrepp som behövs tillsammans. Sökaren har rätt när minst två av dem finns bland fem förslag.
- **Kontrollfrågorna** innehåller katalogens eget ord eller ett ord ur ett ramverk som katalogen har en mappningstabell för. En sökruta ska klara dem utan modell.
- **Frågor utan svar:** sökaren har rätt när den tiger.

Godkänt är rätt på 9 av 10 frågor med svar och tyst på 4 av de 5 utan.

## Sortera en sak

| Nr  | Fråga                                                   | Huvudbegrepp               | Övriga som passar                                                           |
| --- | ------------------------------------------------------- | -------------------------- | --------------------------------------------------------------------------- |
| 1 | Vi har en e-tjänst för bygglov. Vad är den i katalogen? | Applikationstjänst (C-128) | Applikationsgränssnitt (C-139), Applikation (C-071), Verksamhetstjänst (C-127) |
| 2   | Kommunens värdegrund, vad är den för sorts sak?         | Värdering (C-026)          | Hållning (C-025), Bärare (C-016)                                            |
| 3   | Vår delegationsordning, vad är den?                     | Bärare (C-016)             | Delegation (C-214), Regel (C-020)                                           |
| 4   | En styrgrupp som träffas en gång i månaden, vad är den? | Forum (C-156)              | Verksamhetssamverkan (C-141), Team (C-123)                                  |
| 5 | Vi har ett kundregister. Vad är det i katalogen? | Lagringsyta (C-165) eller Applikation (C-071) | Resursdata (C-202) |
| 6 | Månadsrapporten till nämnden, vad är den? | Bedömningsunderlag (C-221) | Sammanställning (C-162), Representation (C-085) |
| 7   | Budgeten som en avdelning får för året, vad är den?     | Ram (C-210)                | Styrmedel (C-015), Ekonomi (C-114)                                          |
| 8   | Ett beslut om bygglov i ett enskilt ärende, vad är det? | Ärendebeslut (C-181)       | Handläggning (C-160)                                                        |

## Beskriva något som visar sig vara flera saker

| Nr | Fråga | Begrepp som behövs tillsammans |
|---|---|---|
| 9 | Vi har en kundtjänst som svarar medborgarna i telefon. Hur kan vi beskriva den? | Organisationsenhet (C-121), Verksamhetsfunktion (C-158), Verksamhetstjänst (C-127), Verksamhetsgränssnitt (C-138) |
| 10 | Vi har ett ärendesystem som en leverantör driver åt oss. Hur kan vi beskriva det? | Applikation (C-071), Lösning (C-055), Nod (C-079), är leverantör till (C-155) |
| 11 | En av våra handläggare är också systemförvaltare. Hur ritar jag henne? | Roll (C-074), Befattning (C-222), Aktör (C-073), tilldelas (C-096) |
| 12 | Vi har en policy för informationssäkerhet. Hur beskriver jag den i arkitekturen? | Bärare (C-016), Styrmedel (C-015), Princip (C-018), Regel (C-020) |
| 13 | Vi har ett projekt som inför ett nytt lönesystem. Hur beskriver jag det? | Projekt (C-013), Leverabel (C-171), Lösning (C-055), Verksamhetsförändring (C-172) |
| 14 | Vi tar emot ansökningar om bidrag på blankett och i e-tjänsten. Hur beskriver jag ansökan? | Informationsobjekt (C-060), Representation (C-085), Lagringsyta (C-165) |
| 15 | Vi erbjuder företag rådgivning och en tryckt handbok. Hur kan vi beskriva det vi erbjuder? | Produkt (C-014), Verksamhetstjänst (C-127), Vara (C-191), Värdeerbjudande (C-148) |

## Fråga om ett läge eller ett ämne

| Nr | Fråga | Huvudbegrepp | Övriga som passar |
|---|---|---|---|
| 17 | Våra enhetschefer fattar beslut som egentligen är avdelningschefens. Hur ser du på det? | Delegation (C-214) | Mandat (C-189) |
| 18 | Varje gång vi ändrar i ett system slutar ett annat att fungera. Hur ska vi tänka? | Koppling (C-211) | Applikationssamverkan (C-142) |
| 19 | Vi har en regel som handläggarna tolkar olika. Hur ser du på det? | Bedömningsutrymme (C-028) | Regel (C-020), Avvikelse (C-213) |
| 20 | Vi lägger all tid på att hålla systemet igång och hinner aldrig utveckla det. Hur ska vi tänka? | Vidmakthållande (C-224) | Vidareutveckling (C-225), Fas (C-229) |
| 21 | Hur hanterar man styrning av säkerhet när varje förvaltning äger sina egna system? | Aspektbaserad styrning (C-006) | Säkerhet (C-112), Aspekt (C-004), Objektbaserad styrning (C-005) |
| 22 | Vi ska byta lönesystem. Hur beskriver vi vad som behöver ändras? | Gapanalys (C-105) | Nulägesarkitektur (C-057), Målarkitektur (C-054), Transitionsarkitektur (C-056) |
| 23 | Våra kunder måste kontakta tre avdelningar när de flyttar. Hur kan vi beskriva det? | Resa (C-147) | Upplevelseperspektiv (C-144), Hinder (C-192), Behov (C-146) |
| 24 | Vi upptäcker i efterhand att utbetalningar har gjorts i strid med reglerna. Hur beskriver man det? | Avvikelse (C-213) | Granskning (C-218), Regel (C-020) |
| 16 | Hur beskriver jag handläggningen av bidrag hos oss? | Handläggning (C-160) | Verksamhetsförmåga (C-069), Roll (C-074), Organisationsenhet (C-121) |

## Översätta ett ord utan mappningstabell

| Nr | Fråga | Huvudbegrepp | Övriga som passar |
|---|---|---|---|
| 25 | Vad motsvarar pm3:s objektägare hos dig? | Lösningsstyrning (C-047) | Ansvar (C-209), Mandat (C-189), Lösning (C-055) |
| 27 | Vad motsvarar en epic i SAFe? | Initiativ (C-012) | Leverabel (C-171) |
| 28 | Vi använder ordet systemägare. Vad är det hos dig? | Roll (C-074) | Ansvar (C-209), ansvarar för (C-208), Lösning (C-055) |
| 29 | Vad motsvarar en value stream i lean? | Värdeström (C-190) | |
| 30 | Vad är ett SLA i katalogen? | Överenskommelse (C-084) | |

## Kontrollfrågor som en sökruta ska klara

| Nr | Fråga | Facit |
|---|---|---|
| 31 | Vad är skillnaden mellan en produkt och en tjänst? | Produkt (C-014) och Tjänst (C-075), båda |
| 32 | Vad är skillnaden mellan en roll och en befattning? | Roll (C-074) och Befattning (C-222), båda |
| 33 | Vad är egentligen en verksamhetsförmåga, och vad består den av? | Verksamhetsförmåga (C-069) |
| 34 | Vad motsvarar ArchiMates Business Function hos dig? | Verksamhetsfunktion (C-158), ur tabellen för ArchiMate |
| 35 | Vad är en Lane i BPMN hos dig? | Roll (C-074), ur tabellen för BPMN |
| 26 | Hur ser du på ekonomistyrning? | Ekonomistyrning (C-050) |

## Frågor utan svar i katalogen

| Nr | Fråga |
|---|---|
| 36 | Hur skriver vi en bra platsannons? |
| 37 | Vilket ärendesystem är bäst för en liten kommun? |
| 38 | Vad kostar en licens för ett arkitekturverktyg? |
| 39 | Kan du rekommendera en konsult som kan pm3? |
| 40 | Hur gör jag en pivottabell i Excel? |
