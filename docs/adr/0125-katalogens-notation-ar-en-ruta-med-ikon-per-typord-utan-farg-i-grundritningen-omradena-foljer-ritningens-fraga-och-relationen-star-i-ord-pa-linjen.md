# Katalogens notation är en ruta med ikon per typord, utan färg i grundritningen, områdena följer ritningens fråga och relationen står i ord på linjen

Beslutat av Nicklas 11 december 2026, i grillningen av #149, eftersom ingen hade avgjort hur rutorna i katalogens notation ska se ut. Ramtyperna beslutades 14 december 2026, i grillningen av #404, eftersom programmet bara ritar en ram för en typ som anger vilken relation ramen står för.

## Sammanhang

[[0042-metamodellen-definierar-typer-notationen-ar-ett-eget-begrepp-en-beskrivning-foljer-en-metamodell-och-lagret-rymmer-bara-katalogens|Beslut 42]] säger att katalogens egen notation, Notation (`C-212`), är rutorna i draw.io-mallen. Hur rutorna ser ut sa beslutet inget om. I formbiblioteket var varje ruta en rektangel med typens namn, och bara namnet skilde en typ från en annan.

Katalogen har klarspråk för text. Frågan i #149 var vad som motsvarar klarspråk i ett diagram, Diagram (`C-106`).

Grillningen avgjorde varje fråga på ett fall hos Myndigheten för föreningsstöd. Tre frågor avgjordes på provritningar: samma ritning i flera varianter bredvid varandra. Provritningarna ligger i `docs/research/notation-provritningar/`.

Katalogen har 61 elementtyper, räknade ur de sju perspektivens listor.

## Beslut

- **Notationen gäller ritningar av arkitekturelement och begreppsmodeller.** Ett begrepp är något en verksamhet vill rita. Begrepp blir därför en egen elementtyp, i ett eget ärende med egen grillning.
- **Läsaren är den i verksamheten som ritningen handlar om.** Chefen för Analysenheten läser kartan över Ta fram statistik utan att kunna katalogen. Efteråt kan hon säga vad hennes funktion läser och skriver, och peka ut var något är fel.
- **Varje ritning svarar på en fråga, och rubriken säger frågan eller svaret.** Det som inte hjälper till att svara tas bort eller gråas ned. En ritning som vill visa två saker blir två ritningar.
- **Alla arkitekturelement ritas som samma rundade rektangel.** Elementets namn står störst. Typens namn står i ord ovanför. Typens id står bara i teckenförklaringen, en gång per typ.
- **Rutan bär en ikon uppe till vänster, ritad i tunn linje utan färg.** Två typer i samma perspektiv delar aldrig ikon. Typer med samma ord i olika perspektiv delar ikon: Verksamhetsprocess (`C-130`), Applikationsprocess (`C-131`) och Teknikprocess (`C-132`) har samma. Katalogen ritar ikonerna själv.
- **En typ som rymmer annat ritas som en ram runt innehållet.** Det gäller fem typer. Ramen för Verksamhet (`C-007`), Verksamhetsdomän (`C-008`) och Informationsområde (`C-198`) står för består av (`C-062`). Ramen för Lösning (`C-055`) och Portfölj (`C-011`) står för aggregerar (`C-100`). Relationen går från ramen till rutan inuti. Varje typ anger sin relation på sitt begrepp, med `nesting_relation_type`. Ramen har tunn linje och vit botten, med namnet och typen uppe till vänster.
- **Plattform (`C-072`) och Informationsobjekt (`C-060`) ritas som rutor.** En applikation använder (`C-095`) plattformen den körs på och är ingen del av den. Informationsobjekt angav består av (`C-062`) för sin ram sedan beslut 30, då Informationsområde ännu inte var en egen typ. Den raden är borttagen. En handritad ram runt ett informationsobjekt läses nu som aggregerar (`C-100`), efter `settings.yaml`.
- **Grundritningen har ingen färg.** Färg är ett överlägg. Ett element, en relation eller flera tillsammans får färgas för att stärka något. Färgen står alltid ihop med en markering eller en anteckning som säger i ord vad den betyder. En ritning bär högst två färger.
- **Markeringar hör till notationen.** En markering är en numrerad cirkel, och en rad under ritningen säger i ord vad den gäller. Orden är avvikelse, bedömning och ingen anmärkning. De ersätter Fynd och Inget fynd, som [[0054-fynd-blir-inget-begrepp-ett-hinder-for-livskraften-ar-en-avvikelse-dar-en-princip-ar-faststalld-och-en-bedomning-dar-ingen-ar-det|beslut 54]] tog bort.
- **Områdena betyder en sak per ritning.** Den som ritar väljer vad områdena delar in efter, till exempel perspektiv eller kontakt med föreningen. Alla områden i en ritning delar in efter samma sak, och varje område bär sitt namn i ord. Ett område har ljus grå botten och ingen typ.
- **När områdena är perspektiv står de i fast ordning.** Uppifrån och ned: Upplevelse, Strategi, Verksamhet, Information, Applikation, Teknik. Förändring är en spalt till höger över hela höjden. Ett perspektiv som ritningen inte använder ritas inte.
- **Relationen står i ord på linjen.** Alla relationer har samma tunna pil. Två har ett eget pilhuvud: romben för aggregerar (`C-100`) och den ofyllda pilen för specialiserar (`C-063`). Linjerna dras i räta vinklar med rundade hörn.
- **Teckenförklaringen tar bara upp det ritningen använder:** dess ikoner, markeringar och färger.
- **All text i en ritning står i ett typsnitt, med gemener.** Fetstil används bara för elementets namn och områdets namn.
- **Notationen lånar ingen symbol ur andra notationer.** Den som kan en annan notation ritar med den, som beslut 42 redan tillåter.
- **Grannskapsbilden på begreppens sidor följer notationen.** Den har ingen färg per perspektiv. Rutan för en elementtyp bär typens ikon.

## Övervägda alternativ

- **En ljus färg per perspektiv i varje ruta.** Sju färger går att lära sig. Men då är färgen förbrukad när något ska pekas ut, och placeringen kan säga samma sak utan bläck. Avvisat.
- **En form per elementtyp.** 61 former går inte att hitta på utan att de liknar symbolerna i andra notationer. Avvisat.
- **Ingen ikon.** Provritningen visade fem likadana rutor i rad i verksamhetens område. Ögat fick inget stöd. Avvisat.
- **En ikon per slag av sak:** den som gör, det som görs, det som hanteras och fyra till. Sju ikoner går att lära sig på en ritning. Men på provritningen fick Handläggning och Verksamhetsaktivitet samma ikon, och Handläggaren och Ärendesystemet likaså. Ikonen sa bara det som området och ordet redan sa. Avvisat.
- **Ikon bara för de typer som ritas oftast.** Exemplens ritningar ritar åtta av de 61 typerna. Underlaget är för tunt för att välja på. Avvisat.
- **Plattform som en ram som står för består av (`C-062`).** Då ligger bara plattformens teknikgränssnitt inuti ramen. Den som ritar Ekonomisystemet inuti plattformen i datahallen får i lagret att plattformen består av Ekonomisystemet. Avvisat.
- **Ramen för Verksamhet och Verksamhetsdomän står för aggregerar (`C-100`).** Då säger ramen Bidragsgivning att Ansökningshandläggningen också får vara del av en annan domän. Men varje lösning hör hemma i exakt en domän, och varje domän ligger direkt i exakt en. Avvisat.
- **Perspektiven som enda indelning i områden.** Då kan en ritning inte visa vilka beteenden som möter föreningen och vilka som inte gör det. Avvisat.
- **Bara ord på linjen, utan särskilda pilhuvuden.** Enklast för läsaren. Men del och helhet sticker då inte ut, och ritningarna som redan har romben ritas om. Avvisat.
- **Ett pilhuvud eller en linjestil per relationstyp, utan ord.** Läsaren måste då kunna tecknen. Katalogen har fler relationer än det finns tydliga linjer. Avvisat.
- **Ordet bredvid linjen.** Provritningen ritade det så. Ordet ska stå på linjen. Avvisat.
- **Begreppsmodellens rutor ritas som Informationsobjekt (`C-060`).** Då behövs ingen ny typ. Men ett begrepp är inget informationsobjekt. Avvisat.

## Konsekvenser

- Notationen kräver ungefär 25 till 30 ikoner. Läsaren behöver teckenförklaringen på varje ritning.
- I en ritning där områdena inte är perspektiv syns perspektivet bara i typens namn.
- En lösning som ritas ensam, utan innehåll, är en tom ram.
- Sidan Notationen i `docs/notationen.md` säger reglerna för den som ritar.
- Ikonerna ritas på ett ark som godkänns innan de går in i formbiblioteket.
- De 24 ritningarna i `layout/` ritas om, med kartan över Ta fram statistik först.
- Formbiblioteket, områdena, ramarna och grannskapsbilden är arbete i programmet och går till interlinguas ärendelista.
