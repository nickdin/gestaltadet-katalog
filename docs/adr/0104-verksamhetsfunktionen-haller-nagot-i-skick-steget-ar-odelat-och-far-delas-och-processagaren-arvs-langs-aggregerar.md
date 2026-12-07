# Verksamhetsfunktionen håller något i skick, steget är odelat och får delas, och processägaren ärvs längs aggregerar

Beslutat av Nicklas 7 december 2026, i grillningen av #66, när elva fynd om verksamhetsbeteendet visade att definitionerna inte räckte för att skilja en funktion från en process och ett steg från ett beteende.

*Definitionen av Verksamhetsfunktion (`C-158`) står inte längre i begreppet självt. Funktion (`C-077`) bär skicket, och `C-158` säger "funktion som aktörer i verksamheten utför". Punkten under Konsekvenser om att Funktion (`C-077`) inte är ändrad gäller inte längre ([[0105-funktion-haller-nagot-i-skick-i-alla-tre-perspektiv-och-modulen-ar-applikationens-insida|beslut 105]]).*

## Sammanhang

Granskningen i #43 gav elva fynd om Verksamhetsbeteende (`C-157`) och dess grannar. Fynden gällde tre saker. Det första var hur ett beteende rymmer sina steg och andra beteenden, och vad det gör med regeln att processägaren ärvs. Det andra var regeln ur [[0014-processerna-ar-organisationens-och-kartan-delas-per-process|beslut 14]] att det som saknar egen start eller eget resultat är en aktivitet, fast Verksamhetsfunktion (`C-158`) saknar båda. Det tredje var enskilda ord och exempel.

Grillningen gick fyra rundor (10 + 4 + 4 + 1 frågor). Två svar ändrade riktningen. Regeln ur beslut 14 skulle först bara göras smalare. Svaret blev att definitionerna ska stå på egna ben: den som har något framför sig ska kunna sortera det med bara definitionen. Och funktionen är inte arbete utan början och slut, för allt arbete i den börjar och slutar. Det som utmärker den är att något hålls vid makt.

## Beslut

- **Verksamhetsfunktion (`C-158`) får en ny definition:** "verksamhetsbeteende som håller något i ett önskat skick över tid och därför aldrig blir färdigt". Arbetet i funktionen är steg, processer och handläggningar som den rymmer. Hos Myndigheten för föreningsstöd håller Hålla föreningsregistret aktuellt registret aktuellt och riktigt, och funktionen rymmer handläggningen Registrera en ny företrädare. Arbete som lämnar ett resultat varje gång är en process eller en handläggning, också när det återkommer utan slut.
- **Ordet är skick.** Tillstånd (`C-182`) är läget hos ett verksamhetsobjekt och nås genom en händelse. Värde (`C-195`) är nyttan hos en mottagare. Ett skick hålls. Initiativ (`C-012`) använder redan ordet om vidmakthållande.
- **Två exempel byter sort.** Ta fram statistik lämnar en rapport varje omgång och är en verksamhetsprocess (`C-130`). Ge säkerhetsråd ger ett svar per fråga och är ingen funktion; exemplet är struket ur `C-158`. Myndigheten får funktionen Hålla föreningsregistret aktuellt, med chefen för Register- och tillsynsenheten som processägare.
- **Process (`C-070`) får en ny definition:** "beteende med start och slut, vars steg följer en ordning som är bestämd i förväg och tillsammans ger ett resultat". Den fasta ordningen är det som skiljer processen från Handläggning (`C-160`), och nu står det i definitionen.
- **Steget är odelat.** Aktivitet (`C-126`), Verksamhetsaktivitet (`C-175`), Applikationsaktivitet (`C-176`) och Teknikaktivitet (`C-177`) säger "odelat stycke arbete" där de sade "avgränsat". Ett beteende har steg. Ett steg har inga.
- **Regeln ur beslut 14 gäller kartan.** Meningen att det som saknar egen start eller eget resultat är en aktivitet är struken ur `C-130`. Kvar står att en process som saknar egen start, eller vars resultat ingen utanför tar emot, ritas på processkartan inuti det beteende som rymmer den.
- **Steget får delas.** Ett beteende rymmer sina steg med aggregerar (`C-100`), som [[0022-aktivitet-och-beslutslogik-ar-elementtyper-bpmn-cmmn-och-dmn-tas-in-som-bestandsdelar-i-beteendet-med-egna-mappningstabeller|beslut 22]] sade. Slå upp företrädaren är ett steg, också när två handläggningar rymmer det. Det som utformas en gång ska kunna återanvändas. Helhetslänken i filhuvudet på de tre aktivitetstyperna gäller begreppet: begreppet aktivitet är en del av begreppet beteende. Den säger inget om vilken relationstyp lagret använder. Initiativ (`C-012`) har på samma sätt helhetslänk till Portfölj (`C-011`), som aggregerar sina initiativ.
- **Processägaren ärvs längs aggregerar (`C-100`).** Ett beteende utan egen Processägare (`C-206`) har ägaren till det beteende som rymmer det. Ett steg har aldrig egen ägare. Ett steg som ingår i flera beteenden med samma processägare har den ägaren. Har beteendena olika processägare lyfts arbetet ut till ett eget beteende med egen processägare, som de andra rymmer. Skälet är detsamma som för Resursdata (`C-202`): någon måste ansvara för det många använder.
- **Samma beteende i flera enheter delar ingenting.** Utformningen finns en gång och har en processägare. Varje Linjechef (`C-207`) svarar för sin enhets förekomster.
- **Tillstånd (`C-182`) får helhetslänk till Verksamhetsobjekt (`C-159`).** Länken "gäller ett" är borttagen. Filhuvudet säger nu det texten och [[0024-tillstand-ar-en-elementtyp-uppgiften-ar-informationsmodellens-attribut-och-lagret-ar-den-delade-datamodell-sdmn-beskriver|beslut 24]] redan sade: objektet består av (`C-062`) sina tillstånd.
- **En roll tilldelas steget.** Aktivitet (`C-126`) skriver "en roll tilldelas den", i den riktning tilldelas (`C-096`) har.
- **Interaktion (`C-083`):** det en samverkan utför gemensamt ritas som det beteende det är, i sitt perspektiv. Bisatsen som band process till människor och funktion till applikationer och teknik är struken.
- **Ordet ärende står för objektet.** `C-175` säger "Task i ett case", med CMMN:s eget ord. `C-157` säger "lika gärna en handläggning".
- **Ett initiativ är inget verksamhetsobjekt.** Det en process som prioriterar portföljen hanterar är initiativförslaget. Initiativet är elementet i strategiperspektivet och startar när valet är gjort. Exemplet i `C-159` säger "ett initiativförslag".
- **Ett dokument som bär styrmedel är ett och samma dokument sett från två håll.** I beteendet som tar fram det är det ett verksamhetsobjekt. Fastställt är det en Bärare (`C-016`). Verksamhetsplanen står kvar som exempel i båda begreppen.

## Övervägda alternativ

- **Två sorteringsfrågor i stället för nya definitioner**, rekommendationen i andra rundan: är arbetet delat i steg, och hur är stegen ordnade? Avvisat. Frågor får hjälpa, men de ersätter inte en definition som står på egna ben.
- **Behålla "utan början och slut" för funktionen.** Avvisat: allt arbete i en funktion börjar och slutar någonstans.
- **Tillstånd eller värde som ord för det funktionen håller.** Avvisat: båda orden är upptagna i katalogen.
- **Steget som beteendets egen del, med består av (`C-062`).** Då blir samma uppslag i två handläggningar två steg med samma namn, och utformningen kan inte återanvändas. En ram i en ritning läses dessutom som aggregerar, och en processram med både steg och delprocesser hade behövt läsas på två sätt. Avvisat.
- **Ett delat steg svarar under ägaren till det beteende det läses i**, rekommendationen i första rundan. Avvisat: då ansvarar ingen för hur det delade arbetet går till.
- **Bara verktyget delas, applikationstjänsten, inte arbetssättet**, ett av tre lägen i andra rundan. Avvisat: det som återanvänds är hela utformningen, med arbetssätt, roller och information. Det som inte återanvänds är människorna, och de hör till linjen.
- **Initiativet självt som verksamhetsobjekt.** Då hör samma sak till två perspektiv. Avvisat.
- **Stryka verksamhetsplanen ur exemplen i `C-159`.** Då har processen som tar fram en plan eller en riktlinje inget resultat att peka på. Avvisat.

## Konsekvenser

- Definitionerna i `C-070`, `C-126`, `C-158`, `C-175`, `C-176` och `C-177` är ändrade. `C-182` har helhetslänk till `C-159`. Anmärkningar eller exempel är ändrade i `C-083`, `C-126`, `C-130`, `C-157`, `C-158`, `C-159`, `C-175` och `C-206`.
- Ta fram statistik kallas process i `C-014`, `C-069`, `C-162`, `C-206` och `C-223`, i exempelfilen om Myndigheten för föreningsstöd och i dokumentet om informationskartläggning. `C-069` säger "ett grovt verksamhetsbeteende" där den sade "en grov verksamhetsfunktion".
- Ritningen Ta fram statistik karta har rutan märkt som verksamhetsfunktion. Ritningen är inte ändrad, och ett frågeärende bär saken.
- `mapping/archimate.yaml`: raden Business Function mot `C-158` är märkt tveksam. ArchiMate grupperar beteendet efter kompetens eller resurs, och katalogen säger vad funktionen håller i skick.
- Funktion (`C-077`), familjebegreppet som också täcker applikationer och teknik, är inte ändrat. Det säger fortfarande "gruppering" och "löpande". Om familjen ska följa efter är en egen fråga.
- Fyndet F124 om exempelfilen var löst före grillningen: filen säger redan Pröva ett återkrav och Granska en förening i tillsyn om beteendena.
- Beslut 14, 15, 16, 22, 24, 35 och 73 får en not som pekar hit.
