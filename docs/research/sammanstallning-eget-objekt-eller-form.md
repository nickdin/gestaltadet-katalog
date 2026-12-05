# Sammanställning: eget informationsobjekt, härlett objekt eller form

Skriven av AI, inte granskad. 2026-12-05.

Underlaget är skrivet inför en grillning om Sammanställning (C-162). Frågan är om det är vedertaget att se en sammanställning som ett eget informationsobjekt, skilt från sin representation, eller om källorna ser det sammansatta som en vy, ett derivat eller en form av de underliggande objekten. Med sammanställning menas här en lista, ett registerutdrag, en rapport eller en summering som satts samman av uppgifter ur andra informationsobjekt för ett ändamål. Underlaget ger fynd och möjliga vägar, inget beslut. Det varken försvarar katalogens nuläge eller underkänner det.

Varje påstående har sin källa i parentes. Källorna är av tre slag, och underlaget märker vilket: **primärkälla** (standard, lag, föreskrift, dom), **myndighetens vägledning** (inte bindande, men från den som äger regeln) och **praxis eller andrahandskälla** (metodlitteratur, branschpraxis, kursmaterial). Underlagets egna slutsatser är märkta *(slutsats i underlaget)*. Det som inte gick att läsa står under rubriken Det som inte gick att bekräfta.

## Slutsatsen

1. **I informationsmodellering är det inte vedertaget att en sammanställning är ett eget informationsobjekt.** Modellspråken och praxis ser det sammansatta som en form eller ett derivat av de underliggande objekten. ArchiMate 3.2 ritar en summering som en representation. UML säger att det härledda kan räknas fram och är logiskt överflödigt. Kimball kallar aggregatet en prestandakopia, och kursmaterialet i informationsarkitektur håller rapporterna utanför modellen.
2. **I rätten om handlingar är det vedertaget.** Tryckfrihetsförordningen gör en sammanställning till en egen handling, också innan den tagits fram. Riksarkivet bevarar en sammanställning för sig, längre än delarna. Men handlingen är ett innehåll fixerat i en form, och reglerna gäller den enskilda listan, inte en typ.
3. **Alla källor som tar ställning drar samma gräns.** Ett urval eller en kopia av befintliga uppgifter är samma information i ny form. En härledning, en summa, en bedömning eller en ny koppling, är ny information. Säkerhetspolisen, artikel 29-gruppen, UML, Codd och metodstödet säger det med var sina ord. EU-domstolen säger att registerutdraget gäller uppgifterna, inte handlingen.
4. **Källorna går isär om det härledda ska ha en egen ägare.** Data mesh ger det en ägare och ett ändamål. Säkerhetspolisen och dataskyddet ger det en egen klass och en egen ansvarig. Kimball och Codd ser det som redundans utan eget liv. Ingen källa ger ett rent urval, som förteckningen över alla företrädare, en egen ägare.
5. **Primärkällor och praxis pekar åt samma håll i modelleringen.** Både standarderna och praxis säger derivat eller form. Det som skiljer sig är rätten om handlingar, som gäller förekomster och därför ser varje fixerad lista som något eget.
6. **Katalogen går längre än någon läst modelleringskälla.** Den gör varje sammanställning som verksamheten hanterar som en enhet till ett informationsobjekt, också ett rent urval *(slutsats i underlaget)*. Det närmaste stödet är rätten om handlingar och ett motexempel i kursmaterialet. Alternativ A nedan, urval är form och härledning är ett objekt, är det som följer flest källor.

## Katalogens nuläge

Sammanställning (C-162) är ett begrepp utan elementtyp: "informationsobjekt som satts samman av uppgifter ur ett eller flera andra informationsobjekt för ett bestämt ändamål". Den registreras som ett Informationsobjekt (C-060) som aggregerar (C-100) de objekt den är gjord av. Den klassas för sig, och dess informationsägare är processägaren för beteendet som upprättade den. Representation (C-085) är formen: Excelfilen, utskriften, mejlet. Samma sammanställning kan ha flera representationer. Informationsområde (C-198) samlar hela objekt utan egen representation; får det som samlats en representation är det en sammanställning (beslut 18, 30, 31 och 58).

Underlaget hittade två ställen där katalogen säger olika saker om samma sak *(slutsats i underlaget)*:

- **Registerutdraget.** Sammanställning (C-162) säger att ett registerutdrag och en fil för dataportabilitet "är sammanställningar myndigheten upprättar på begäran". Representation (C-085) säger att samma utdrag "är en representation myndigheten upprättar på begäran, av en sammanställning". Beslut 31 säger det första.
- **Förbrukningen per byggnad.** Exemplet Brinkstadsbostäder har ett enda informationsobjekt, Mätvärde, för förbrukning "per byggnad och lägenhet", och säger att värdena per lägenhet är känsligare. Enligt Sammanställning (C-162) borde summan per byggnad vara en sammanställning med lägre klass, skild från Mätvärde.

## Källorna en och en

Tabellen svarar på fråga 1: hur varje källa behandlar det sammansatta. Kolumnen svar har tre lägen. **Eget objekt** betyder att källan ger det sammansatta en egen identitet: egen typ, egen handling, egen klass. **Vy eller derivat** betyder att källan ser det som något som räknas fram ur de underliggande och inte finns för sig. **Form** betyder att källan ser det som en representation av de underliggande.

| Källa | Slag | Svar | Det avgörande stället |
|---|---|---|---|
| ArchiMate 3.2 | primärkälla | form | Exemplet ger "Claim File Summary" som representation av affärsobjektet Claim (8.4.4) |
| ArchiMate 4 | primärkälla | inget svar; Representation borttagen | Representation "can be replaced by a (specialization of) data object, artifact, or material" (bilaga E.4) |
| UML 2.5.1 | primärkälla | vy eller derivat | «Derive»: klienten "may be computed from the supplier" och är "logically redundant" (22.3, standardprofilen) |
| SDMN 1.0 | primärkälla | inget svar | isCollection är multiplicitet; Document är ett slags DataItem (10.1.1, tabell 7) |
| ISO/IEC 11179 | primärkälla | inte läst | licensspärr |
| Dataskyddsförordningen | primärkälla | sammanförandet är en behandling; utdraget är en kopia av uppgifterna | art. 4.2 och 15.3 |
| EU-domstolen, C-487/21 | primärkälla | form | kopian gäller "not … a document as such, but … the personal data which it contains" (p. 32) |
| Artikel 29-gruppen, WP242 | myndighetens vägledning | härledd data är ny data | "inferred data and derived data are created by the data controller" (avsnitt III) |
| Tryckfrihetsförordningen | primärkälla | eget objekt: en egen handling | 2 kap. 6 § andra stycket och 10 § andra stycket 1 |
| Prop. 2001/02:70 | förarbete | eget objekt först när innehållet fixerats | "potentiella handlingar … inte utgör på förhand fixerade informationsmängder" (s. 14) |
| Offentlighets- och sekretesslagen | primärkälla | sammanställningen kan ge en ny sekretess | 22 kap. 1 c § |
| RA-FS 1991:1 | primärkälla | både och: möjliga sammanställningar hör till källan, uttagna sammanställningar arkiveras för sig | 2 kap. 1 § och 3 kap. 5 § allmänt råd |
| RA-FS 2021:6 | primärkälla | eget objekt | enkätsammanställningar undantas från gallringen av enkätsvaren (bilagan) |
| MSBFS 2020:6 och metodstödet | primärkälla och myndighetens vägledning | samlingen höjer systemets skydd; informationsmängden är skild från sin form | allmänt råd till 6 §; metodstödet, Klassning av information |
| Säkerhetspolisen | myndighetens vägledning | bara en ny uppgift klassas för sig | Vägledning i säkerhetsskydd: Informationssäkerhet, avsnitt 2.4 |
| Kimball | praxis | vy eller derivat | aggregat "should behave like database indexes" (Aggregate Fact Tables or Cubes) |
| Codd 1970 | praxis, grundtext | vy eller derivat, kan ha namn | härledbarhet, avsnitt 2.2 |
| Data mesh | praxis | eget objekt i analyslagret, återskapbart | "newly reified domain dataset" (Dehghani 2019) |
| Data Vault | andrahandskälla | derivat med egen plats | Business Vault (Graziano 2015) |
| DIGG och Lantmäteriet | myndighetens vägledning | utsnitt av modellen; sammanställningar nämns inte | DIGG bilaga informationsarkitektur; Lantmäteriet 3.0 |
| Kursmaterial i informationsarkitektur | praxis, får inte delas | utanför modellen; ett motexempel | metodbeskrivningen s. 3; presentationerna dag 5 och 10 |

### ArchiMate 3.2 och 4

**ArchiMate 3.2 skiljer innehåll från form, och lägger en summering på formens sida.** Affärsobjektet (Business Object) "represents a concept used within a particular business domain". En representation "represents a perceptible form of the information carried by a business object", och ett affärsobjekt kan ha flera representationer (avsnitt 8.4.1 och 8.4.3). Exemplet i 8.4.4 ger tre representationer av affärsobjektet Claim: en blankett, "Claim File Summary" och ett brev. Där är summeringen alltså en form av objektet, inget eget objekt. Exemplet gäller en summering av ett enda objekt, inte en sammanställning ur flera. Verifierat i specifikationen.

**Ett dataobjekt ska ha betydelse för verksamheten.** Data Object "represents data structured for automated processing" och "should be a self-contained piece of information with a clear meaning to the business, not just to the application level" (9.4.1). En artefakt är det fysiska: "source files, executables, scripts, database tables, messages, documents" (10.4.1). ArchiMate har inget begrepp för härledd eller sammanställd information. Ordet derivation gäller bara relationer: härledda relationer är "summaries of detailed models" (5.7). Aggregation "does not imply an existence dependency" (5.1.2). Verifierat.

**En typ med en enda förekomst är tillåten.** Affärsobjekt modellerar typer, men "Only occasionally, business objects represent actual instances … This is in particular the case for singleton types" (8.4.1). Katalogens regel om en förteckning i ett exemplar (beslut 40) har alltså stöd i ArchiMate. Verifierat.

**En rapport bär samma betydelse som andra dokument.** I avsnittet om Meaning bär "various different documents (a web document, a filled-in paper form, a 'client contact' report from the call center)" samma betydelse (6.4.1). Rapporten står där bland formerna. Verifierat.

**ArchiMate 4 har tagit bort Representation.** Bilagan om ändringar säger att constraint, contract, gap och representation "have been removed", och att representation kan ersättas av en specialisering av "data object, artifact, or material" (ArchiMate 4, bilaga E.4). Representation finns kvar bara som exempel på en specialisering av material (tabell 14-5). Dataobjektet "can be seen as a representation of a business object for use by IT applications" (9.3). Verifierat. Katalogens Representation (C-085) säger att den motsvarar ArchiMates Representation, och den raden gäller bara 3.2 *(slutsats i underlaget)*.

ArchiMate-specifikationerna får inte delas, så underlaget citerar dem bara kort (`docs/kallor/README.md`).

### UML 2.5.1

**UML har härledda egenskaper och härledda beroenden, men ingen härledd klass.** En egenskap med isDerived = true "may be computed from other information" (9.5.3). Samma flagga finns på associationen. Klassen har ingen sådan flagga. Verifierat genom sökning i hela specifikationen.

**Det härledda är logiskt överflödigt.** Stereotypen «Derive» "Specifies a derivation relationship among model elements that are usually, but not necessarily, of the same type. A derived dependency specifies that the client may be computed from the supplier. … The client may be implemented for design reasons, such as efficiency, even though it is logically redundant" (kapitel 22, standardprofilen). Det sammansatta är i UML alltså ett eget modellelement som pekar på sina källor, men det är överflödigt i logisk mening. Verifierat.

**UML säger inget om rapporter.** Ordet report förekommer inte som modellbegrepp. Om en rapport är en klass avgör modelleraren. Inte belagt.

**InformationItem är en abstraktion utan förekomster.** InformationItem "cannot be instantiated and do not themselves have features, generalizations, or associations". Ett syfte är "to abstract portions of complex models in less precise, but perhaps more general and communicable, ways" (20.2.2). Det gäller inte sammanställningen, men den parallella frågan om Informationsområde (C-198) *(slutsats i underlaget)*. Verifierat.

### SDMN 1.0

**SDMN skiljer inte innehåll från form.** Ett DataItem kan vara "a folder or document stored with CMIS, an entire folder hierarchy … or simply an XML document" (10.1). Attributet itemKind säger vad det är: Information, Document, Folder, Physical eller Conceptual (tabell 7). Ett dokument är alltså ett DataItem av ett annat slag, inget eget element. Verifierat.

**isCollection är multiplicitet.** Attributet "Defines if the DataItem represents a collection of elements", och "BPMN and DMN both use an isCollection attribute to determine multiplicity" (10.1.1 och 10.2.1). SDMN har inget begrepp för härledd eller sammanställd information. Verifierat. Katalogens rad i Sammanställning (C-162), att isCollection är en sammanställning först när verksamheten hanterar samlingen som en enhet, är katalogens egen tolkning, inte SDMN:s.

### Dataskyddsförordningen och EU-domstolen

**Sammanförandet är en behandling, inte ett objekt.** Behandling är bland annat "justering eller sammanförande" av personuppgifter (art. 4.2, engelska "alignment or combination"). Ett register är "en strukturerad samling av personuppgifter som är tillgänglig enligt särskilda kriterier" (art. 4.6). Förordningen ger alltså samlingen ett namn, men ansvaret och ändamålet hänger på behandlingen. Verifierat i förordningens text.

**Registerutdraget är en kopia av uppgifterna.** Den personuppgiftsansvarige ska ge den registrerade "en kopia av de personuppgifter som är under behandling", och i elektroniskt format "som är allmänt använt" om begäran kom elektroniskt (art. 15.3). Portabiliteten gäller uppgifter den registrerade har tillhandahållit, "i ett strukturerat, allmänt använt och maskinläsbart format" (art. 20.1). Verifierat.

**EU-domstolen säger att kopian gäller uppgifterna, inte handlingen.** Kopian ska vara "a faithful and intelligible reproduction of all those data" (domslutet, punkt 1). Begreppet kopia gäller "not … a document as such, but … the personal data which it contains" (punkt 32). Utdrag ur handlingar eller databaser ska lämnas när det behövs för att uppgifterna ska bli begripliga (punkt 41). Verifierat på EUR-Lex genom ett hämtverktyg som sammanfattar sidan; citaten är kontrollerade mot den sammanfattningen, inte mot den svenska språkversionen.

**Härledd data är något annat än tillhandahållen data.** Artikel 29-gruppens riktlinjer om dataportabilitet säger att "inferred data and derived data are created by the data controller on the basis of the data 'provided by the data subject'", till exempel en kreditbedömning. Sådana uppgifter omfattas inte av portabiliteten (WP242 rev.01, avsnitt III). Riktlinjerna är vägledning, inte lag. Verifierat i riktlinjerna.

Dataskyddet skiljer alltså på två saker *(slutsats i underlaget)*. Ett urval eller en kopia av uppgifter är samma uppgifter i ny form. En härledning ger nya uppgifter, som den ansvarige själv har skapat.

### Tryckfrihetsförordningen, förarbetena och offentlighets- och sekretesslagen

**En handling är en form.** "Med handling avses en framställning i skrift eller bild samt en upptagning som endast med tekniska hjälpmedel kan läsas" (TF 2 kap. 3 §). Verifierat.

**Sammanställningen är en egen handling, också innan den tagits fram.** "En sammanställning av uppgifter ur en upptagning för automatiserad behandling anses dock förvarad hos myndigheten endast om myndigheten kan göra sammanställningen tillgänglig med rutinbetonade åtgärder" (TF 2 kap. 6 § andra stycket). Sammanställningen anses inte förvarad om den innehåller personuppgifter och myndigheten saknar befogenhet att göra den tillgänglig (7 §). Den potentiella handlingen är alltså en egen handling, skild från databasen den tas ur. Verifierat.

**En förteckning som förs fortlöpande är en egen handling.** "Diarier, journaler samt sådana register eller andra förteckningar som förs fortlöpande anses ha upprättats när de har färdigställts för anteckning eller införing" (TF 2 kap. 10 § andra stycket 1). Verifierat.

**Förarbetena skiljer den fixerade handlingen från den möjliga.** En handling i elektronisk form är "ett visst informationsinnehåll som har fixerats på ett medium". Potentiella handlingar är "sammanställningar av uppgifter, som alltså inte utgör på förhand fixerade informationsmängder" (prop. 2001/02:70 s. 14–15). Sammanställningar ur stora register där uppgifterna skiftar "är i stället ett typexempel på vad som brukar benämnas potentiella handlingar" (s. 22). Verifierat i propositionen.

Tryckfrihetsförordningens handling är alltså varken katalogens Informationsobjekt (C-060) eller Representation (C-085) rakt av *(slutsats i underlaget)*. Den är ett innehåll fixerat i en form. Den potentiella handlingen är ett innehåll som ännu saknar form men som lagen ändå behandlar som en handling. Katalogens mening att den potentiella handlingen är "en sammanställning utan representation ännu" stämmer med förarbetena.

**Sekretessen kan sitta på uppgiften i sammanställningen.** Hos Skatteverket gäller sekretess "för uppgift i en sammanställning ur en upptagning för automatiserad behandling, om sammanställningen grundar sig på uppgift om födelseort, födelseland, inflyttning från utlandet, medborgarskap eller uppehållsrätt" (OSL 22 kap. 1 c §). Det är det enda stället i lagen där ordet sammanställning står. Lagen fäster alltså sekretessen på uppgiften men låter sammanställningen avgöra den. Verifierat. Paragrafen gäller en enda myndighet och visar bara att lagstiftaren kan göra så.

### Riksarkivets föreskrifter

**Möjliga sammanställningar hör till källan.** Att gallra är bland annat att vidta åtgärder som medför "förlust av möjliga sammanställningar" (RA-FS 1991:1, 2 kap. 1 §; samma definition i RA-FS 2021:6). Den potentiella sammanställningen är alltså en egenskap hos databasen den kan tas ur, och den skyddas genom att källan bevaras. Verifierat.

**En sammanställning som använts som underlag arkiveras för sig.** Handlingarna ska arkiveras så att det framgår vilket innehåll de hade när de "användes som underlag för myndighetens handläggning". Det allmänna rådet pekar särskilt på "uppgifter och uppgiftssammanställningar som hämtats ur interna och externa databaser" (RA-FS 1991:1, 3 kap. 5 §). Verifierat.

**En sammanställning gallras inte med sina delar.** Enkäter och enkätsvar får gallras när de inte behövs, men undantaget gäller "enkätsammanställningar". Kopior får gallras, men inte handlingar "med samma form och innehåll men som får ett nytt syfte och ny betydelse i en annan process" (RA-FS 2021:6, bilagan). Arkivet ser alltså sammanställningen som en egen handlingstyp med eget bevarande. Verifierat.

Arkivet skiljer två lägen *(slutsats i underlaget)*. En sammanställning som bara kan tas fram är en del av källan. En sammanställning som tagits fram och använts är en egen handling.

### Informationssäkerhet: MSBFS 2020:6, metodstödet och Säkerhetspolisen

Underlaget `informationsklassning-var-klassen-sitter.md` har läst de här källorna om klassning. Här står bara det som rör frågan om eget objekt.

**Metodstödet skiljer informationsmängden från formen.** En informationsmängd "är en gruppering av information, exempelvis i form av ett dokument, en databas eller liknande", och en pdf "ska inte delas upp i dess olika informationstyper utan ses som en informationsmängd". Samtidigt kan "samma informationsmängd förekomma i mer än en form", och klassningen "skiljer sig inte åt" mellan formerna (metodstödet, Klassning av information). Metodstödet klassar alltså den mängd som verksamheten hanterar, också ett enskilt dokument, och låter formen avgöra skyddet men inte klassen. Verifierat.

**Samlingen höjer systemets skydd, inte informationens klass.** Ett it-system kan behöva en högre skyddsnivå än informationen när "Stora mängder information lagras i systemet (ackumulering)" eller när informationsmängder "när de sammanförs skapar känsligare information" (aggregering) (metodstödet, samma sida). MSBFS 2020:6 ber myndigheten bedöma riskerna när information "ackumuleras eller aggregeras" (allmänt råd till 6 §). Verifierat i underlaget om klassning och på nytt i metodstödet.

**Säkerhetspolisen klassar bara den nya uppgiften.** Ackumulering, "många liknande uppgifter", leder normalt inte till ändrad klass. Aggregering gör det möjligt att "härleda ny information", och den nya uppgiften klassas för sig (Säkerhetspolisen, Vägledning i säkerhetsskydd: Informationssäkerhet, avsnitt 2.4). Verifierat i underlaget om klassning.

### Praxis: informationsmodellering, datalager och dataprodukter

Källorna i det här avsnittet är praxis. De är primära för sin egen metod men binder ingen. Data Vault lästes bara i andrahand.

**Kimball: aggregatet är en prestandakopia.** Aggregerade faktatabeller är "simple numeric rollups of atomic fact table data built solely to accelerate query performance". De "should behave like database indexes, which accelerate query performance but are not encountered directly by the BI applications or business users" (Kimball Group, Dimensional Modeling Techniques, Aggregate Fact Tables or Cubes). Faktatabellen bygger på den mätbara händelsen och "is not influenced by the eventual reports that may be produced" (Fact Table Structure). Kvoter och andra icke-additiva mått räknas fram ur lagrade delar, ofta i BI-lagret (Additive, Semi-Additive, and Non-Additive Facts). Undantaget är OLAP-kuben, som är härledd men ska användas direkt av verksamheten (samma sida som aggregaten). Ingen av sidorna ger ett aggregat en egen ägare. Verifierat i sparade kopior.

**Codd: det härledda kan ha namn men är redundant.** Relationsmodellen skiljer de namngivna relationerna, som användarna känner, från alla som går att uttrycka. En relation är härledbar ur andra om en följd av operationer "for all time, yields R from members of S" (Codd 1970, avsnitt 1.6 och 2.2). En härledd relation kan alltså få ett namn och användas som en egen, men den är logiskt redundant mot sina baser. Verifierat.

**Data mesh: det härledda kan bli en dataprodukt med egen ägare.** Källnära data bevaras så att man kan gå tillbaka till verksamhetens fakta och skapa nya aggregat. Konsumentnära data är aggregerade vyer som ägs av egna team, men plattformen "should be able to easily regenerate these consumer datasets from the source". En sådan vy kan bli "a shared and newly reified domain dataset" (Dehghani 2019, avsnitten Source oriented domain data och Consumer oriented and shared domain data). Analytisk data är "a temporal and aggregated view of the facts of the business" (Dehghani 2020, The great divide of data). Data mesh är den enda lästa praxisen som ger det sammansatta egen ägare och eget ändamål. Även där går det att återskapa ur källan. Verifierat.

**Data Vault: härledda data får en egen plats bredvid rådata.** Business Vault är en utvidgning av Raw Vault med affärsregler och beräkningar, och informationsmarter hämtar sina härledningar därifrån (Graziano 2015, andrahandskälla). Härledda satelliter hänger på befintliga nav, inte på nya affärsobjekt. Linstedts egen text gick inte att läsa.

**Svenska vägledningar skiljer modellen från utsnitt för utbyte.** Utbytesmodellen "kan representera ett utsnitt av domänmodellen", och domänmodellen beskriver inte hur information lagras (DIGG, Ramverk för nationella grunddata, bilaga informationsarkitektur, version 2.1, 2025). Lantmäteriets utbytesmodell bygger på den plattformsoberoende modellen men "kan ta bort eller lägga till information" (Lantmäteriet, Specifikation för olika typer av modeller 3.0). Ingen av dem nämner rapporter, sammanställningar eller härledd information. Verifierat.

**Läroboken: härledda attribut lagras inte.** "Derived attributes are attributes that contain values calculated from other attributes", som ålder ur födelsedatum (Watt, Database Design, 2nd ed., kapitel 8, öppen lärobok). Läroboken använder "derived entity" om beroende entiteter, inte om aggregat. Ordet betyder alltså olika saker i olika läroböcker. Verifierat.

Praxis är enig på en punkt *(slutsats i underlaget)*. Den logiska modellen bygger på verksamhetens händelser och objekt, inte på rapporterna. Det sammansatta är ett derivat som går att återskapa. Bara data mesh ger det en egen ägare, och då i lagret för analys, inte i verksamhetens modell. Ingen läst praxis modellerar en rapport eller ett utdrag som en egen entitet.

### Kursmaterial i informationsarkitektur och ägarens anteckningar

Kursmaterialet och ägarens anteckningar är praxis och får inte delas. Underlaget återger dem med egna ord. Kursmaterialet är samma underlag som beslut 30 byggde på. Det säger mer om grupperna än om sammanställningen.

**Kursmaterialet håller det sammansatta utanför informationsmodellen.** Informationsmodellen beskriver de företeelser som verksamheten behöver hålla reda på förekomsterna av. Hur informationen används beskrivs i andra modeller (metodbeskrivningen för informationsmodellering, s. 3). Rapporter, analysunderlag och "annan sammansatt information" nämns som något att granska modellen mot, inte som objekt i den (presentationen om informationsmodellering, dag 1–2). En blankett bryts ned i de entiteter den hämtar ur, och blanketten blir ingen entitet. Ett beräknat totalpris står ändå kvar som kolumn i tabellexemplet, utan förklaring.

**Kursmaterialet skiljer informationen från formen.** En bild ställer den logiska informationen (grupp, entitet, attribut) bredvid informationen i sitt sammanhang, och en egen kolumn för handling, dokument och rapport (presentationen dag 9). Ett gästpass skiljer innehållet från formuläret som visar det. Verifierat i underlagets läsning av presentationerna.

**Kursmaterialet ser datalagret som en härledning.** Informationsmodellen ska definiera verksamhetens begrepp och mätvärden och ligga till grund för lagringen. Dimensionsmodellen och Data Vault är lagringsformer; förståelsen behövs oavsett form. Data förädlas i steg, och nya datamängder som uppstår vid sammanslagning kan få en ägare längre fram i kedjan (presentationen dag 10). Ett gästfall bygger stjärnmodellerna som analysperspektivet på verksamhetsmodellen.

**Ett motexempel finns i kursmaterialet.** I en övning om en lagstadgad klimatredovisning står sammanställd och framräknad information som egna informationsområden, var och en skapad av en egen förmåga: sammanställd energiåtgång, uträknad klimatpåverkan och själva redovisningen (presentationen dag 5). På förmågenivå behandlas alltså en sammanställning som en informationsmängd med ett hem. Det är kursmaterialets enda ställe där det sammansatta får en egen plats.

**Ägarens anteckningar säger att modellen är till för att förstå.** Dimensionsmodellering lagrar samma information två gånger för att svaren ska gå fort, och modellens syfte är att förstå något, inte att lagra det (anteckningar från block 5). I en egen förklaring håller ägaren isär fyra saker: informationen, hanteringen, platsen och formen. Formen är fil, papper eller mejl, och det är formen lagen kallar handling. Att sammanställa räknas där som en hantering, och vem som svarar för en sammanställning av någon annans information står som en öppen fråga.

**Om grupperna: gruppen är en gruppering, inte en entitet.** Det gäller den parallella frågan om Informationsområde (C-198). Kursmaterialet ritar ämnesområden som ramar runt entiteter och har en egen symbol för informationsgrupp bredvid entitet och attribut. Ingenstans har gruppen förekomster (metodbeskrivningen, s. 14–15). Termerna glider: ämnesområde, objektgrupp, informationsgrupp, informationsområde och domän används om samma sak (presentationen dag 3).

**Om ordningen: entiteten först, gruppen som skiss.** Gruppering görs bara när den behövs, och en första gissning om grupperna är bra som översikt innan modelleringen börjar. Själva modellen börjar med en entitet, gärna en konkret (metodbeskrivningen, s. 15 och 22). Ägarens egen förklaring går åt andra hållet: dag ett kan ett helt område vara en ruta med en ägare och en klass, och det som behöver ett eget svar läggs under området. Det är katalogens regel i beslut 30.

**Om gränsen: en stark central entitet och ett hem.** Gruppen ringas in kring de mest centrala entiteterna. Entiteter som inte kan leva utan varandra, hör ihop i en transaktion eller har samma livscykel hör ihop. En relation hör till sidan med många-änden. Varje grupp hör till den enda förmåga som skapar förekomsterna (metodbeskrivningen, s. 15–16; presentationerna dag 3 och 4). Ägarens anteckningar har samma regel om hemmet. Katalogen har tagit in reglerna i Informationsområde (C-198).

UML:s InformationItem är en primärkälla till samma fråga. Det är en abstraktion som "cannot be instantiated" och som används för att sammanfatta delar av en modell (UML 2.5.1, 20.2.2). Både kursmaterialet och UML ser alltså gruppen som något annat än ett objekt med förekomster *(slutsats i underlaget)*.

## Skälen för och emot ett eget objekt

Fråga 2: vilka skäl källorna själva ger.

**Skäl för ett eget objekt**

- **En egen handling.** Tryckfrihetsförordningen gör sammanställningen till en egen handling, med egen prövning av om den är förvarad och allmän (TF 2 kap. 6, 7 och 10 §§).
- **Eget bevarande.** Riksarkivet låter sammanställningen leva längre än sina delar: enkätsammanställningen bevaras fast enkätsvaren gallras, och en sammanställning som var underlag arkiveras med det innehåll den hade då (RA-FS 2021:6; RA-FS 1991:1, 3 kap. 5 §).
- **En ny uppgift med egen klass.** När sammanställningen ger något som ingen del visar klassas det nya för sig (Säkerhetspolisen; OSL 22 kap. 1 c §).
- **Ny data med ny ansvarig.** Härledd data är skapad av den ansvarige, inte tillhandahållen (WP242).
- **Ett fixerat innehåll som kan återskapas.** Förarbetena knyter handlingen till ett innehåll som är fixerat och kan återskapas gång på gång (prop. 2001/02:70 s. 14).
- **Egen ägare och eget ändamål.** Data mesh låter en aggregerad vy bli en egen dataprodukt med eget team (Dehghani 2019). Kursmaterialet säger att en ny datamängd ur en sammanslagning kan få en ägare längre fram i kedjan.

**Skäl emot ett eget objekt**

- **Formen bär sammanfattningen.** ArchiMate 3.2 ritar en summering som en representation av objektet (8.4.4), och metodstödet låter samma informationsmängd ha flera former med samma klass.
- **Kopian gäller uppgifterna.** EU-domstolen säger att utdraget gäller uppgifterna, inte handlingen (C-487/21 p. 32).
- **Det härledda är logiskt överflödigt.** UML:s «Derive» säger att det härledda kan räknas fram och finns av praktiska skäl.
- **Mängden ger ingen ny klass.** Ackumulering ändrar normalt inte klassen; skyddet höjs i stället på systemet (Säkerhetspolisen; metodstödet).
- **Den möjliga sammanställningen hör till källan.** Arkivet skyddar den genom att bevara källan (RA-FS 1991:1, 2 kap. 1 §).
- **Sammanförandet är en behandling.** Dataskyddet fäster ändamål och ansvar på behandlingen, inte på samlingen (art. 4.2). Ägarens anteckningar räknar på samma sätt att sammanställa som en hantering.
- **Modellen bygger på händelserna, inte på rapporterna.** Kimball låter rapporterna stå utanför faktatabellens utformning, och aggregatet är en kopia för fart. Kursmaterialet granskar modellen mot rapporterna men tar inte in dem.

Bara data mesh och kursmaterialet ger det sammansatta en egen ägare, och båda gäller härledda datamängder i kedjan mot analys. Ingen läst källa ger ett rent urval en egen ägare. Katalogens regel att processägaren för beteendet som upprättade sammanställningen är informationsägare (beslut 35) liknar data mesh, där teamet som bygger vyn äger den *(slutsats i underlaget)*.

## Var källorna går isär, och var de möts

Källorna går isär efter vad de har för uppgift *(slutsats i underlaget)*. Modellspråken, ArchiMate, UML och SDMN, ser det sammansatta som en form eller ett derivat av typerna. De har inget begrepp för en sammanställning. Praxis säger detsamma: Kimball, Codd, de svenska vägledningarna och kursmaterialet. Primärkällorna och praxis pekar alltså åt samma håll i modelleringen. Rättsreglerna om handlingar, tryckfrihetsförordningen och arkivet, ser varje fixerad sammanställning som en egen handling med eget öde. Det beror på att de reglerar förekomster: den här listan, den här dagen. Informationssäkerheten och dataskyddet står mittemellan. De klassar och skyddar det verksamheten hanterar, men de skiljer det nya från det samlade.

Alla källor som tar ställning möts i en gräns *(slutsats i underlaget)*. Ett urval, en sortering eller en kopia av befintliga uppgifter är samma information i ny form. En härledning, en summa, en bedömning eller en ny koppling, är ny information. Säkerhetspolisen, artikel 29-gruppen, UML och metodstödet säger det med var sina ord. Rättsreglerna om handlingar gör inte den skillnaden: för dem är också ett rent urval en egen handling.

## Tre enklare alternativ

Fråga 3. Varje alternativ prövas på fyra fall ur exempelorganisationerna, efter nuläget.

1. **Förteckningen över alla föreningars företrädare.** Register- och tillsynsenheten hos Myndigheten för föreningsstöd hanterar den som en enhet. Den ger ingen ny uppgift.
2. **Registerutdraget till en enskild.** En företrädare begär ut sina personuppgifter enligt artikel 15. Utdraget hämtar uppgifter ur Företrädare och Förening, och ur ärenden där personen förekommer.
3. **Månadsuppföljningen av hyresfordringar per område.** Brinkstadsbostäder summerar obetalda Hyresfordringar per område och månad. Exemplet säger inte vem som gör den; underlaget antar uthyrningen.
4. **Förbrukning per byggnad.** Brinkstadsbostäder summerar Mätvärde per lägenhet till förbrukning per byggnad. Värdena per lägenhet visar när någon är hemma; summan per byggnad gör det inte.

### Nuläget

Varje sammanställning som verksamheten hanterar som en enhet är ett eget informationsobjekt som aggregerar sina källor.

| Fall | Utfall |
|---|---|
| 1. Företrädarförteckningen | Ett eget objekt med samma klass som Företrädare och en egen ägare. Objektet bär inget nytt; det säger bara att listan finns. |
| 2. Registerutdraget | Oklart: Sammanställning (C-162) säger sammanställning, Representation (C-085) säger representation av en sammanställning. En typ för alla utdrag aggregerar varje objekt med personuppgifter, och innehållet skiftar från person till person. |
| 3. Hyresfordringar per område | Ett eget objekt med nya uppgifter, summorna, och en egen klass. Fungerar. |
| 4. Förbrukning per byggnad | Ett eget objekt med lägre klass än Mätvärde. Fungerar, men exemplet har i dag summan inuti Mätvärde. |

Kostnad: ett objekt per lista, också där listan inte bär något nytt. Gränsen mot Representation (C-085) och Informationsområde (C-198) måste förklaras i tre begrepp. Det är den gränsen som upplevs som oklar.

### Alternativ A: urval är form, härledning är ett objekt

Det som bara väljer, sorterar eller kopierar befintliga uppgifter är en representation av källobjekten. Det som räknar fram något nytt, en summa, en indikator eller en ny koppling, är ett vanligt informationsobjekt med härledda uppgifter. Det relateras till sina källor med en härledningsrelation. Sammanställning (C-162) försvinner som begrepp eller blir tillåten term för det härledda objektet.

| Fall | Utfall |
|---|---|
| 1. Företrädarförteckningen | En representation som ger form åt Företrädare och Förening. Ingen ny ruta i informationsmodellen. Klassen är Företrädares. Den egna handlingstypen står i informationshanteringsplanen, som redan i dag. |
| 2. Registerutdraget | En representation, upprättad på begäran, av personens uppgifter. Stämmer med EU-domstolen. |
| 3. Hyresfordringar per område | Ett eget objekt, Hyresfordringar per område, härlett ur Hyresfordran. Egen klass. |
| 4. Förbrukning per byggnad | Ett eget objekt, härlett ur Mätvärde, med lägre klass. Mätvärde i exemplet delas. |

Stöd: Säkerhetspolisen, WP242, UML «Derive», ArchiMate 3.2:s exempel, EU-domstolen; i praxis Codd, data mesh och kursmaterialets datalager. Kostnad: en lista som verksamheten talar om men som bara är ett urval syns inte som ruta i informationsmodellen. Förteckningen över utsatta roller ger en ny uppgift och blir därför ett härlett objekt, som i dag. Gränsen "ger den en ny uppgift?" är redan katalogens andra prov (beslut 58), så frågan flyttas inte, den får en ny följd. Katalogen behöver en relation för härledning: härleds ur (C-064) betyder i dag "motiveras av" och avvisades för detta i beslut 18.

### Alternativ B: allt sammansatt är form

En sammanställning är aldrig ett informationsobjekt. Varje lista, rapport och utdrag är en representation av de objekt den hämtar ur. Det som räknas fram står som härledda uppgifter i den representation som bär dem. Klassen sätts på informationsmängden, som metodstödet tillåter.

| Fall | Utfall |
|---|---|
| 1. Företrädarförteckningen | En representation. Som i alternativ A. |
| 2. Registerutdraget | En representation. Som i alternativ A. |
| 3. Hyresfordringar per område | En representation av Hyresfordran. Summorna har ingen typ i informationsmodellen, och klassen kan inte sättas på ett objekt; den måste sättas på representationen. |
| 4. Förbrukning per byggnad | En representation av Mätvärde. Att summan är mindre känslig än delarna går inte att säga med katalogens regel att klassen sitter på objektet. |

Stöd: ArchiMate 3.2, metodstödets informationsmängd, EU-domstolen. Kostnad: katalogen måste låta klassen sitta på representationen, vilket beslut 58 avvisar. Begreppen för det verksamheten räknar fram och följer upp hamnar utanför informationsmodellen. Alternativet passar dåligt med ArchiMate 4, som har tagit bort Representation.

### Alternativ C: bara det fixerade är något

Katalogen behåller informationsobjektet för det som verksamheten hanterar som en enhet, men sammanställningen behandlas som arkivet och tryckfrihetsförordningen gör: den möjliga sammanställningen är en del av källan, och först den fixerade, den som tagits fram och används, är något eget. Den är då en representation med ett eget syfte, regeln i beslut 68, och får en rad i informationshanteringsplanen. Härledda uppgifter i den räknas till källobjekten som härledda uppgifter.

| Fall | Utfall |
|---|---|
| 1. Företrädarförteckningen | En representation med eget syfte och egen rad i planen. Klassen är Företrädares. |
| 2. Registerutdraget | En representation, upprättad på begäran. |
| 3. Hyresfordringar per område | Månadens rapport är en representation med eget syfte. Summan per område har ingen egen typ, och dess klass och ägare måste läsas ur källan. |
| 4. Förbrukning per byggnad | Samma som fall 3. Den lägre klassen går inte att uttrycka. |

Stöd: TF 2 kap. 6 §, prop. 2001/02:70, RA-FS 1991:1 och 2021:6, beslut 68. Kostnad: samma lucka som alternativ B för det som räknas fram. Alternativet följer handlingsreglerna men inte informationssäkerheten.

### Alternativen sida vid sida

| | Nuläget | A | B | C |
|---|---|---|---|---|
| Företrädarförteckningen | eget objekt | form | form | form med eget syfte |
| Registerutdraget | oklart | form | form | form |
| Hyresfordringar per område | eget objekt | härlett objekt | form, klass på formen | form, klass oklar |
| Förbrukning per byggnad | eget objekt | härlett objekt | form, klass på formen | form, klass oklar |
| Antal begrepp för det sammansatta | tre: Sammanställning, Representation, Informationsområde | två plus en relation | två | två |

Bara nuläget och alternativ A kan ge summan per byggnad en lägre klass med katalogens regel att klassen sitter på objektet *(slutsats i underlaget)*. Bara alternativ A skiljer de fyra fallen efter samma gräns som Säkerhetspolisen och artikel 29-gruppen drar.

## Det som inte gick att bekräfta

- **ISO/IEC 11179.** Delarna 1 och 3 ligger bland ISO:s fritt tillgängliga standarder, men hämtningen kräver att en licens för personligt bruk godkänns. Underlaget godkände den inte, och standarden är inte läst. Om 11179 har begrepp för härledda dataelement (derivation rule) är alltså inte bekräftat.
- **EU-domstolens dom C-487/21 på svenska.** EUR-Lex svarade inte på direkt hämtning. Domen lästes på engelska genom ett hämtverktyg som återger sidan i sammandrag; punkterna 21, 28, 32, 39 och 41 till 44 är kontrollerade så, inte i den fullständiga texten.
- **Praxis i rättstillämpningen om potentiella handlingar.** Domar som RÅ 1988 ref. 84 och HFD:s mål om arbetsinsatsens storlek nämns i kommunala riktlinjer men lästes inte i original.
- **Riksarkivets vägledningar om databaser.** Underlaget letade inte efter vägledningar om uttag ur databaser utöver de två föreskrifterna.
- **UML om rapporter.** UML säger inget om rapporter eller vyer som modellbegrepp. Det är en frånvaro i sökningen, inte ett belagt påstående.
- **Vem som äger en sammanställning.** Ingen läst källa säger det. Se ovan.

- **DAMA-DMBOK.** DAMA:s webbplats har bara en beställningssida. Boken är inte läst.
- **Data Vault i Linstedts egna ord.** Sökningen på hans webbplats gav inga träffar, och boken finns bara att köpa. Data Vault är läst i andrahand.
- **Svenska vägledningar om sammanställningar i informationsmodeller.** SKR:s material om begreppsmodeller gav ett felsvar, Socialstyrelsens tillämpningsanvisningar för nationell informationsstruktur gick inte att hämta som pdf, och eSam och Boverket hade inget om sammanställningar.
- **Kursmaterialets bilder lästes som text.** Bilderna i presentationerna är inte sedda; där en bild bär poängen kan återgivningen vara ofullständig.

## Källor

### Modellspråk

- The Open Group, ArchiMate 3.2 Specification, C226, oktober 2022. Får inte delas; se `docs/kallor/README.md`.
- The Open Group, ArchiMate 4 Specification, C260, april 2026. Får inte delas; se `docs/kallor/README.md`.
- Object Management Group, Unified Modeling Language 2.5.1, formal/17-12-05, december 2017. https://www.omg.org/spec/UML/2.5.1/PDF
- Object Management Group, Shared Data Model and Notation (SDMN) 1.0, formal/25-12-04. https://www.omg.org/spec/SDMN/1.0/PDF

### Dataskydd

- Europaparlamentets och rådets förordning (EU) 2016/679 (dataskyddsförordningen), svensk och engelsk språkversion. https://eur-lex.europa.eu/legal-content/SV/TXT/HTML/?uri=CELEX:32016R0679
- EU-domstolens dom den 4 maj 2023, Österreichische Datenschutzbehörde, C-487/21, EU:C:2023:369. https://eur-lex.europa.eu/legal-content/EN/TXT/HTML/?uri=CELEX:62021CJ0487
- Artikel 29-gruppen, Guidelines on the right to data portability, WP242 rev.01, senast reviderade 5 april 2017. https://ec.europa.eu/newsroom/dae/redirection/document/44099

### Offentlighet och arkiv

- Tryckfrihetsförordning (1949:105). https://data.riksdagen.se/dokument/sfs-1949-105.text
- Prop. 2001/02:70, Offentlighetsprincipen och informationstekniken. https://regeringen.se/contentassets/e407349afe1e486ab4a9f8187c3403bc/offentlighetsprincipen-och-informationstekniken
- Offentlighets- och sekretesslag (2009:400). https://data.riksdagen.se/dokument/sfs-2009-400.text
- RA-FS 1991:1, Riksarkivets föreskrifter och allmänna råd om arkiv hos statliga myndigheter, konsoliderad till och med RA-FS 2024:1. https://riksarkivet.se/files/2024/09/rafs_konsoliderad-ra-fs-1991-1.pdf
- RA-FS 2021:6, gallring av handlingar av uppenbart ringa betydelse och handlingar som är generiska, konsoliderad till och med RA-FS 2024:6. https://riksarkivet.se/files/2024/09/konsoliderad-version-ra-fs-2021-6.pdf

### Informationssäkerhet

- MSBFS 2020:6. https://www.mcf.se/sv/regler/gallande-regler/msbfs-20206/
- Metodstöd för systematiskt informationssäkerhetsarbete, Klassning av information. https://www.informationssakerhet.se/sv/anvanda/klassning-av-information/
- Säkerhetspolisen, Vägledning i säkerhetsskydd: Informationssäkerhet, oktober 2023, läst i underlaget `informationsklassning-var-klassen-sitter.md`.

### Praxis

- Kimball Group, Dimensional Modeling Techniques: Aggregate Fact Tables or Cubes; Fact Table Structure; Additive, Semi-Additive, and Non-Additive Facts; Star Schema and OLAP Cube. https://www.kimballgroup.com/data-warehouse-business-intelligence-resources/kimball-techniques/dimensional-modeling-techniques/
- Codd, E. F. (1970). A Relational Model of Data for Large Shared Data Banks. *Communications of the ACM*, 13(6), 377–387. Läst i kopian https://www.seas.upenn.edu/~zives/03f/cis550/codd.pdf
- Dehghani, Z. (2019). How to Move Beyond a Monolithic Data Lake to a Distributed Data Mesh. https://martinfowler.com/articles/data-monolith-to-mesh.html
- Dehghani, Z. (2020). Data Mesh Principles and Logical Architecture. https://martinfowler.com/articles/data-mesh-principles.html
- Graziano, K. (2015). The Business Data Vault. Andrahandskälla. https://www.red-gate.com/blog/data-vault-series-the-business-data-vault/
- DIGG, Ramverk för nationella grunddata, bilaga informationsarkitektur, version 2.1, 2025. https://www.digg.se/download/18.2dd51e93198d379bb5e1a2a/1757683717687/Ramverk%20f%C3%B6r%20nationella%20grunddata%20-%20bilaga%20informationsarkitektur.pdf
- Lantmäteriet, Specifikation för olika typer av modeller 3.0. https://www.lantmateriet.se/globalassets/temawebbar/ngp/specifikation-for-olika-typer-av-modeller-3-0.pdf
- Watt, A. Database Design, 2nd ed., kapitel 8, Entity Relationship Model. Öppen lärobok. https://opentextbc.ca/dbdesign01/chapter/chapter-8-entity-relationship-model/
- Kursmaterial i informationsarkitektur och ägarens anteckningar. Får inte delas och finns inte i repot.
