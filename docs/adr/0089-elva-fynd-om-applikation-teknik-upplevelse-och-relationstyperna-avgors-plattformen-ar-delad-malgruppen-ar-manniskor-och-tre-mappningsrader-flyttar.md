# Elva fynd om applikation, teknik, upplevelse och relationstyperna avgörs: plattformen är delad, målgruppen är människor och tre mappningsrader flyttar

Beslutat av Nicklas 4 december 2026, när granskningen av katalogens texter hade lämnat elva fynd där två texter sade emot varandra om applikationen, tekniken, upplevelseperspektivet och relationstyperna (ärende #68).

## Sammanhang

Granskningen läste varje begrepp tillsammans med sina grannar och de beslut som ligger bakom. Elva fynd gällde applikationen och applikationsperspektivet, plattformen och noden, målgruppen, leverantörens överenskommelse och relationstyperna flödar till, tilldelas och fastställs av. I varje fynd stod två texter mot varandra: en definition mot en anmärkning, en anmärkning mot en relation, eller ett beslut mot ett senare beslut.

Grillningen gick två rundor (12 + 1 frågor). Varje fråga avgjordes enligt rekommendationen. Business Motivation Model (BMM) 1.3 lästes i källan för frågan om vem som ansvarar för en process.

## Beslut

- **Provet för ett snitt gäller applikationen.** Lösning (`C-055`) sade att resurser korsar lösningens gräns fritt, och Applikation (`C-071`) är ett slags Resurs (`C-122`). Ekonomisystemet hos Myndigheten för föreningsstöd ingår i både Betalningshanteringen och Bokföringen. Det är en komponent, och provet gäller den. Fritt korsar bara personerna som bemannar lösningen och deras kompetens.
- **En applikation ses på två sätt, som en person.** Ekonomisystemet som det är utformat är en komponent i lösningen. Det fungerande Ekonomisystemet, som IT håller igång, är resursen i produktionen. De tretton typer som är slag av Resurs (`C-122`) står kvar som det. Meningen att resurserna inte ingår i lösningen gäller det som fyller utformningen i produktionen: personen, det fungerande systemet, rummet.
- **Applikationsperspektiv (`C-110`) avser också var informationen förvaras.** Ny definition: "arkitekturperspektiv som avser verksamhetens applikationer, deras gränssnitt, vad de gör för verksamheten och var informationen förvaras". Lagringsyta (`C-165`) stannar i perspektivet, också när ytan är fysisk, som pärmen med jourlistan på bostadsbolagets områdeskontor.
- **Plattform (`C-072`) är delad.** Ny definition: "teknisk infrastruktur som flera lösningar körs på". Teknisk infrastruktur som bär en enda lösning är en Nod (`C-079`). Myndighetens gemensamma plattform i datahallen är en plattform. Leverantörens driftmiljö, som bara bär Föreningsportalen, är en nod.
- **Överenskommelse (`C-084`) ingås med en Aktör (`C-073`).** Begreppet får relationen, och lagret ritar den med associeras med (`C-099`). Så kan en ritning visa att driftavtalet för Föreningsportalen är slutet med leverantören. är leverantör till (`C-155`) säger nu ingås med.
- **Två steg får pilar åt båda hållen när båda läser och skriver objektet.** flödar till (`C-097`) sade "båda skriver". Två steg som bara skriver får ingen pil, för pilen går från det som skriver till det som läser.
- **BMM:s is responsible for Business Process är omappad.** BMM säger att processen är en organisationsenhets ansvar och kallar enheten processägare. Vem som utför stegen ligger utanför BMM. Raden stod på tilldelas (`C-096`), som bara säger vem som utför. Ägandet skrivs med ansvarar för (`C-208`) från rollen Processägare (`C-206`), och ingen relation går från en enhet till en process den äger.
- **Nyckeln `decided_by` står kvar på båda ställena.** På fastställs av (`C-183`) är den relationens namn i lagret. På Princip (`C-018`) och Arkitekturprincip (`C-040`) är den en spärr. fastställs av får en mening om skillnaden.
- **BACM:s Outcome-kopplingar mellan aktiviteter är har åtkomst till (`C-101`).** Outcome är Tillstånd (`C-182`), ett element, och ett element flödar aldrig som text. Ärendet i läget beslutat går från Pröva en ansökan till Betala ut ett bidrag: det första beteendet skriver Ärende, och det andra läser det.
- **BACM:s kundpaket landar i tre perspektiv.** Målgrupp (`C-145`), Behov (`C-146`) och Resa (`C-147`) hör till upplevelseperspektivet. Verksamhetsgränssnitt (`C-138`) hör till verksamhetsperspektivet och Värdeerbjudande (`C-148`) till strategiperspektivet. Ingen mappning ändras.
- **VDML:s OrgUnit provides CapabilityOffer är omappad.** Raden stod på tilldelas (`C-096`). En lösning är varken ett beteende eller en roll. Lösningen hör hemma i en verksamhetsdomän, och den som har mandatet äger den.
- **Målgrupp (`C-145`) är människor, och definitionen står kvar.** Myndighetens målgrupp är de människor som företräder ideella föreningar. Föreningen Norrsken ansöker, skriver under och tar emot pengarna, och är en aktör.

## Övervägda alternativ

- **Ta bort Resurs (`C-122`) som överbegrepp från de tretton typerna.** Det rör fler begrepp än fynden gällde. Avvisat här; frågan får ett eget ärende om den kommer upp igen.
- **Flytta Lagringsyta (`C-165`) till informationsperspektivet**, bredvid Representation (`C-085`). Frågan var lagras informationen besvaras nästan alltid med ett system, och behörighet och säkerhetskopiering är applikationsfrågor. Avvisat.
- **Behålla Plattforms definition och stryka orden efter definitionen ur regeln.** Då hade en driftmiljö för en enda lösning varit både plattform och nod. Avvisat.
- **Bara skriva om meningen i är leverantör till (`C-155`)**, utan relation på Överenskommelse. Definitionen säger redan samförstånd mellan parter, och en ritning ska kunna visa parten. Avvisat.
- **Byta namn på en av de två nycklarna `decided_by`.** Det kräver en ändring i programmet och i varje lager som använder det, och ingen läsare av sajten ser nycklarna. Avvisat.
- **Vidga Målgrupp till människor eller organisationer**, så att ett bostadsbolags lokalhyresgäster kan vara en målgrupp. Behovet är människornas, och organisationen är aktören som produkten levereras till. Avvisat.

## Konsekvenser

- Nya definitioner i `C-110` och `C-072`. `C-084` får en associativ relation till `C-073` och en anmärkning. Meningar ändras eller läggs till i `C-055`, `C-071`, `C-072`, `C-097`, `C-110`, `C-122`, `C-148`, `C-155` och `C-183`.
- Exemplet Myndigheten för föreningsstöd säger att målgruppen är de människor som företräder ideella föreningar.
- `mapping/bmm.yaml`: raden Organization Unit is responsible for Business Process är omappad. `mapping/bacm.yaml`: de två Outcome-raderna pekar på `C-101`, och kommentaren överst säger tre perspektiv. `mapping/vdml.yaml`: raden OrgUnit provides CapabilityOffer är omappad.
- Beslut 23, 25, 27 och 28 får en not överst om det som inte gäller längre.
- Mallen körs inte om: inga nya elementtyper.
