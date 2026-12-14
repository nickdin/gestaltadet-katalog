---
id: C-239
term: Begrepp
terms:
  - term: Begrepp
    language: sv
    status: preferred
    source: concept new
definition: kunskapsenhet som verksamheten använder för att förstå och sortera det den möter, avgränsad med en definition
kind: element-type
---
# C-239 Begrepp

**Definition:** kunskapsenhet som verksamheten använder för att förstå och sortera det den möter, avgränsad med en definition

## Anmärkning

Ett begrepp är det verksamheten sorterar med. Hos Myndigheten för föreningsstöd får en handläggare in en person som tecknar föreningens firma. Hon sorterar personen som firmatecknare. Begreppet firmatecknare säger vad som gör någon till det. Det är vad ordet kunskapsenhet betyder här.

Begreppet finns före ordet. På en arbetsträff om föreningsregistret märker myndigheten att lokalavdelning saknas, innan någon har enats om vad det ska heta. Ordet, termen, sätts på begreppet efteråt. Två ord för samma sak är ett begrepp med två termer. Ordet självt är alltså inget begrepp. Ett enskilt fall är det inte heller: ärende 2026-00123 är något begreppet ärende sorterar.

Organisationens ordlista bär definitionen som gäller. Varje begrepp har en post där, med en definition. Elementet av typen Begrepp är rutan i en begreppsmodell, och det står för posten. I en nulägesbeskrivning säger elementet inget eget. I en målarkitektur bär det också det som beskrivningen föreslår: ett nytt begrepp eller en ny lydelse. Ett nytt begrepp är en kandidat tills beskrivningen antas, och det får sakna fastställd term så länge. När beskrivningen antas skrivs definitionen och sambanden in i ordlistan. Ordlistan har en lydelse per begrepp, den som gäller nu.

Exempel: Målarkitekturen för domänen Bidragsgivning har begreppen Förening, Företrädare och Lokalavdelning. Förening står för sin post och säger inget eget. Lokalavdelning är en kandidat. Företrädare bär en ny, vidare lydelse, som räknar också firmatecknare utanför styrelsen. När chefen för Bidragsenheten antar beskrivningen går Lokalavdelning in i ordlistan, och Företrädare får den nya lydelsen där.

Ett begrepp är inget informationsobjekt ([[C-060 Informationsobjekt]]). Begreppet finns när verksamheten behöver förstå något på ett och samma sätt. Informationsobjektet finns bara när verksamheten hanterar informationen som en enhet. Myndigheten har begreppen Företrädare, Styrelseledamot och Firmatecknare, men bara informationsobjektet Företrädare. Firmatecknarna är rader i det. En begreppsmodell har därför fler rutor än informationsmodellen. Där båda finns, som för Förening, är de två element. Informationsobjektet har ingen egen definition. Det pekar på begreppet, och definitionen står en gång, i ordlistan.

Mellan två begrepp går tre relationer. Styrelseledamot specialiserar ([[C-063 specialiserar]]) Företrädare. Förening består av ([[C-062 består av]]) Lokalavdelning. Allt annat är associeras med ([[C-099 associeras med]]), med sambandets egna ord på linjen: Förening företräds av Företrädare. Linjen bär inget antal. Att en förening alltid har minst en företrädare står på relationen mellan informationsobjekten Förening och Företrädare, i informationsmodellen. Ingen relation går mellan ett begrepp och ett element av en annan typ.

Begreppen ritas i en begreppsmodell, som alltid är en egen ritning. Rutan bär ordet begrepp och begreppets ikon. Det gäller också när begreppet är en av katalogens typer: i myndighetens begreppsmodell över tillsynen bär rutan Handläggning samma ikon som rutan Tillsyn. Katalogens egna begreppsmodeller ritas direkt ur posterna, med samma ruta, eftersom begreppen där redan gäller.

Typen hör till begreppsperspektivet ([[C-240 Begreppsperspektiv]]).

## Motsvarigheter

Motsvarar concept i SBVR™ (Semantics of Business Vocabulary and Business Rules), som hämtar sin definition ur ISO 1087: en kunskapsenhet som skapas av en unik kombination av kännetecken. Motsvarar närmast general concept i SBVR, det slag av concept som sorterar saker efter vad de har gemensamt.

## Exempel

Hos Myndigheten för föreningsstöd: förening, företrädare, styrelseledamot, firmatecknare, lokalavdelning och tillsyn.
