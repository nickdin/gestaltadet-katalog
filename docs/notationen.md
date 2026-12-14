# Notationen: så ritas katalogens ritningar

Katalogen har en egen notation, Notation (C-212). Den här sidan säger hur en ritning i den notationen ser ut. Reglerna gäller katalogens egna ritningar och dig som ritar med katalogens typer.

Notationen är klarspråk för ritningar. Läsaren är den i verksamheten som ritningen handlar om, inte den som har ritat. Läsaren ska kunna läsa ritningen utan att kunna katalogen.

Exemplen på sidan kommer från Myndigheten för föreningsstöd, som är påhittad.

## Reglerna är beslutade men inte införda än

Reglerna beslutades 11 december 2026. Ikonerna är inte ritade än, och formbiblioteket har fortfarande rutor utan ikon. Ritningarna på sajten ritas om en i taget.

## En ritning svarar på en fråga

Varje ritning svarar på en enda fråga. Rubriken säger frågan eller svaret.

Exempel: en ritning har rubriken Var hanteras informationen i Ta fram statistik fel? Det som inte hjälper till att svara på den frågan tas bort eller gråas ned.

En ritning som vill visa två saker blir två ritningar.

## Rutan visar namnet, typen och en ikon

Varje arkitekturelement ritas som samma rundade rektangel. Rutan har tre delar:

- Elementets namn står störst, i fetstil.
- Typens namn står i ord ovanför namnet.
- En ikon för typen sitter uppe till vänster.

Exempel: rutan för Ärendesystemet bär ordet Applikation, namnet Ärendesystemet och ikonen för Applikation (C-071).

Typens id står inte i rutan. Det står i teckenförklaringen, en gång per typ.

## Ikonen skiljer typer i samma perspektiv

Ikonen är ritad i tunn linje, utan färg. Två regler styr vilka typer som delar ikon:

- Två typer i samma perspektiv delar aldrig ikon. Handläggning (C-160) och Verksamhetsaktivitet (C-175) har var sin.
- Typer med samma ord i olika perspektiv delar ikon. Verksamhetsprocess (C-130), Applikationsprocess (C-131) och Teknikprocess (C-132) har samma.

Du behöver inte kunna ikonerna utantill. Teckenförklaringen säger vad varje ikon står för, och typens namn står alltid i ord i rutan.

## Det som rymmer annat ritas som en ram

Fem typer rymmer andra element: Verksamhet (C-007), Verksamhetsdomän (C-008), Lösning (C-055), Informationsområde (C-198) och Portfölj (C-011). En sådan typ ritas som en ram runt det den rymmer. Ramen har tunn linje och vit botten, med namnet och typen uppe till vänster.

Ramen står för en relation från ramen till rutan inuti. Du ritar därför ingen linje för den relationen. Typen på ramen avgör vilken relation det är:

- Ramen för Verksamhet (C-007), Verksamhetsdomän (C-008) och Informationsområde (C-198) står för består av (C-062).
- Ramen för Lösning (C-055) och Portfölj (C-011) står för aggregerar (C-100).

Exempel: informationsområdet Bidragsinformation är en ram runt informationsobjekten Ansökan och Beslut. Ingen pil behövs för att säga att de ligger i området.

Exempel: domänen Bidragsgivning är en ram runt lösningarna Ansökningshandläggningen och Betalningshanteringen. Ramen säger att Bidragsgivning består av de två lösningarna.

En plattform, Plattform (C-072), ritas som en vanlig ruta. En applikation använder (C-095) plattformen och är ingen del av den. Exempel: Ekonomisystemet står bredvid rutan för plattformen i datahallen, och på linjen mellan dem står använder.

Ett informationsobjekt, Informationsobjekt (C-060), ritas också som en vanlig ruta.

## Områdena delar in ritningen efter en sak

Ett område är en ljus grå yta med ett namn. Du väljer vad områdena delar in efter, och det valet följer frågan ritningen svarar på. Alla områden i en ritning delar in efter samma sak.

Exempel: en ritning delar in myndighetens arbete i områdena Möter föreningen, Arbetar utan kontakt med föreningen och Stöder arbetet. En annan ritning delar in samma arbete efter perspektiv.

När områdena är perspektiv står de i fast ordning uppifrån och ned:

1. Upplevelse
2. Strategi
3. Verksamhet
4. Information
5. Applikation
6. Teknik

Förändring står som en spalt till höger, över hela höjden. Ett perspektiv som ritningen inte använder ritas inte.

Begreppen har inget område. Du ritar dem i en begreppsmodell, som alltid är en egen ritning. Rutan för ett begrepp bär ordet begrepp och begreppets ikon, som varje annat element bär sin typs ord och ikon.

## Grundritningen har ingen färg

Rutor, ramar och linjer ritas utan färg. Färg läggs ovanpå för att peka ut något: ett element, en relation eller flera tillsammans.

En färg står aldrig ensam. Den står ihop med en markering eller en anteckning som säger i ord vad färgen betyder. En ritning har högst två färger.

## En markering är en numrerad cirkel

En markering pekar ut ett ställe i ritningen. Den är en cirkel med ett nummer. Under ritningen står en rad med samma nummer, och raden säger i ord vad markeringen gäller.

Raden börjar med ett av tre ord: avvikelse, bedömning eller ingen anmärkning.

Exempel: markering 1 sitter vid Excelfilen i Analysenhetens grupprum. Raden under ritningen säger: Informationssäkerhet: en avvikelse. En analytiker har exporterat Riskindikator per förening till en Excelfil i grupprummet.

## Relationen står i ord på linjen

Varje relation bär sitt namn i ord, och ordet står på linjen. Exempel: ordet läser står på linjen från Analysfunktionen till Ansökan.

Alla relationer har samma tunna pil. Två relationer har ett eget pilhuvud:

- Aggregerar (C-100) har en romb vid helheten.
- Specialiserar (C-063) har en ofylld pil vid den allmänna typen.

Linjerna dras i räta vinklar med rundade hörn.

## Teckenförklaringen tar bara upp det ritningen använder

Varje ritning har en teckenförklaring. Den tar upp de ikoner, markeringar och färger som just den ritningen använder, och inget annat.

## Texten står i ett typsnitt

All text i en ritning står i ett och samma typsnitt, med gemener. Fetstil används bara för elementets namn och områdets namn.

## Notationen lånar inga symboler

Katalogens notation lånar ingen symbol ur andra notationer. Du som kan en annan notation får rita med den. Ett diagram, Diagram (C-106), får ritas med vilken notation som helst.

## Formbiblioteket ger dig rutorna

Rutorna hämtar du som ett formbibliotek för ditt ritverktyg. Sidan [[formbibliotek|Formbibliotek]] säger hur.
