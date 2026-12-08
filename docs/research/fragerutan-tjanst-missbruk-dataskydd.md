# Frågerutan: var tjänsten kan köras, hur den skyddas och vad dataskyddet kräver

## Sammanfattning

**Rättelse 8 december 2026:** TypeSafes hjälpsidor säger att lagring utan sparande (zero data retention) finns för alla organisationer på begäran, inte bara för storkunder som dokumentationen på docs.typesafe.ai anger. Hjälpsidorna bekräftar också att allt behandlas i USA och att TypeSafe inte är anslutet till EU:s och USA:s dataskyddsramverk. Det som står nedan om att TypeSafe sparar texten utan fast tidsgräns gäller alltså ett konto där inställningen inte är påslagen. Hjälpsidorna lästes av sajtens ägare och är inte sparade som kopia.

Frågerutan kan byggas utan månadskostnad för själva tjänsten och utan att din hemserver öppnas mot internet. Ett litet program hos Cloudflare tar emot läsarens fråga, lägger till nyckeln och skickar frågan vidare till TypeSafe; Cloudflares gratisnivå räcker. Det du betalar är TypeSafes avgift, omkring 0,004 dollar per fråga, och den kan du begränsa själv genom att köpa en fast summa i förväg och stänga av automatisk påfyllning. Det som inte är avgjort är juridiskt: TypeSafe finns inte med i EU:s och USA:s dataskyddsramverk, så överföringen till USA vilar på standardavtalsklausuler, och TypeSafe sparar texten utan fast tidsgräns. Om dataskyddsförordningen alls gäller för en privatperson med en sådan ruta, och vilken rättslig grund som passar, avgör ingen källa.

Undersökningen hör till ärende #162 och gjordes 8 december 2026. Den bygger vidare på det som redan står i ärendet och i `fragerutan-matning.md`. Frågerutan betyder här rutan på gestaltadet.se där läsaren skriver en fråga och får fem begrepp ur katalogen. Tjänsten betyder det lilla programmet mellan sajten och TypeSafe som håller nyckeln.

## 1. Var tjänsten kan köras

**Slutsats:** Cloudflare Workers på gratisnivån är det alternativ som kostar minst i pengar och underhåll och som inte öppnar något hemma hos dig. GitHub Pages kan inte köra tjänsten. Hemservern går att använda, men bara om du flyttar domänens namnserver till Cloudflare och tar på dig att hålla servern uppdaterad och igång.

### GitHub Pages kör ingen kod

GitHub beskriver Pages som en tjänst som publicerar färdiga filer: HTML, CSS och JavaScript ur ett repo ([GitHub: About GitHub Pages](https://docs.github.com/en/pages/getting-started-with-github-pages/about-github-pages)). Det finns alltså ingen plats där nyckeln kan ligga dold. Det närmaste GitHub har är att en sida startar ett arbetsflöde i GitHub Actions. Det kräver en nyckel med rätt att skriva i repot ([GitHub: Create a repository dispatch event](https://docs.github.com/en/rest/repos/repos#create-a-repository-dispatch-event)), och den nyckeln får inte heller ligga i sidan. Ingen GitHub-tjänst fungerar därför som tjänsten.

### Jämförelse

Alla uppgifter är lästa på säljarnas egna sidor 8 december 2026. Frågan till TypeSafe är omkring 100 000 ord-delar, alltså några hundra kilobyte, och svaret kan dröja några sekunder. Kolumnen om tid och storlek säger om tjänsten klarar det.

| Alternativ | Pris och gratisnivå | Var koden körs | Var nyckeln ligger | Tid och storlek | Ditt underhåll | Vad som blir öppet mot internet |
|---|---|---|---|---|---|---|
| Cloudflare Workers, gratisnivån | 0 kr. 100 000 anrop per dygn och 10 millisekunder processortid per anrop. Väntan på TypeSafe räknas inte som processortid. Över gränsen svarar tjänsten med fel; inget faktureras ([pris](https://developers.cloudflare.com/workers/platform/pricing/), [gränser](https://developers.cloudflare.com/workers/platform/limits/)). | I det datacenter som ligger närmast den som frågar ([placering](https://developers.cloudflare.com/workers/configuration/placement/)). | Som en hemlighet hos Cloudflare: krypterad och inte synlig igen efter att den sparats ([hemligheter](https://developers.cloudflare.com/workers/configuration/secrets/)). | Ingen tidsgräns så länge läsaren väntar kvar. Inkommande fråga högst 100 MB, minne 128 MB ([gränser](https://developers.cloudflare.com/workers/platform/limits/)). | Ett konto hos Cloudflare och ett litet program som sällan behöver ändras. | En adress under Cloudflares egen domän `workers.dev`. Ingen ändring av din domän och inget hemma ([workers.dev](https://developers.cloudflare.com/workers/configuration/routing/workers-dev/)). |
| Vercel Functions, gratisnivån Hobby | 0 kr. 1 miljon anrop och 4 timmar aktiv processortid per månad. Över gränsen pausas funktionen, oftast i 30 dagar ([Hobby](https://vercel.com/docs/plans/hobby)). Hobby får bara användas för personligt eller icke-kommersiellt bruk ([villkor](https://vercel.com/legal/terms)). | I en region som du väljer, till exempel Stockholm (`arn1`). Utan val körs den i Washington ([regioner](https://vercel.com/docs/functions/configuring-functions/region)). | Som miljövariabel i projektet. Hur den skyddas är inte kontrollerat. | Högst 300 sekunder per anrop och 4,5 MB inkommande fråga ([begränsningar](https://vercel.com/docs/functions/limitations)). | Ett konto hos Vercel och samma lilla program. | En adress under Vercels domän. Inget hemma. |
| Netlify Functions, gratisnivån | 0 kr. 300 krediter per månad; körtid kostar 10 krediter per gigabytetimme och anrop 2 krediter per 10 000. När krediterna tar slut pausas alla projekt på kontot till nästa månad ([pris](https://www.netlify.com/pricing/), [fakturering](https://docs.netlify.com/build/functions/usage-and-billing/)). | Ohio i USA. Att välja region, till exempel Frankfurt, kräver betalnivån Pro ([inställningar](https://docs.netlify.com/build/functions/configuration/)). | Som miljövariabel. Hur den skyddas är inte kontrollerat. | Högst 60 sekunder och 6 MB ([inställningar](https://docs.netlify.com/build/functions/configuration/)). | Ett konto hos Netlify och samma lilla program. | En adress under Netlifys domän. Inget hemma. |
| Deno Deploy, gratisnivån | 0 kr. 1 miljon anrop och 10 timmar aktiv processortid per månad; väntan på svar räknas inte ([pris](https://deno.com/deploy/pricing)). | I flera regioner, både i USA och Europa ([körmiljö](https://docs.deno.com/deploy/reference/runtime/)). Vilka regioner gick inte att läsa. | Som hemlighet, inte synlig efter att den sparats ([miljövariabler](https://docs.deno.com/deploy/reference/env_vars_and_contexts/)). | Inte bekräftat. | Ett konto hos Deno och samma lilla program. | En adress under Denos domän. Inget hemma. |
| Hemservern bakom Cloudflare Tunnel | 0 kr i avgifter. | Hemma hos dig. Programmet `cloudflared` öppnar en förbindelse inifrån och ut till Cloudflare, så ingen port behöver öppnas i routern ([Tunnel](https://developers.cloudflare.com/cloudflare-one/connections/connect-networks/)). | På hemservern. | Inte bundet av en säljares gräns. | Servern, uppdateringar av system och `cloudflared`, och att hemuppkopplingen och strömmen är igång. | En publik adress som leder in till ett program på din hemserver. Din hemadress syns inte, men all trafik går genom Cloudflare. Gestaltadet.se måste flytta sin namnserver från Loopia till Cloudflare, eftersom den andra varianten bara finns för betalnivåerna Business och Enterprise ([Tunnel och delad DNS](https://developers.cloudflare.com/cloudflare-one/faq/cloudflare-tunnels-faq/), [delad DNS](https://developers.cloudflare.com/dns/zone-setups/partial-setup/)). |

### Rekommenderat alternativ: Cloudflare Workers på gratisnivån

Cloudflare Workers kostar dig 0 kr för tjänsten. Du betalar bara TypeSafe, omkring 0,004 dollar per fråga enligt mätningen, alltså omkring 4 dollar för tusen frågor. Underhållet är ett konto hos Cloudflare, ett program på några tiotal rader och att du ser till saldot hos TypeSafe. Tjänsten får adressen `<ditt-namn>.workers.dev`, så gestaltadet.se behöver inte ändras. En egen adress som `fraga.gestaltadet.se` kräver däremot att domänen flyttas till Cloudflare ([egna domäner](https://developers.cloudflare.com/workers/configuration/routing/custom-domains/)).

En risk ska prövas innan rutan byggs. Gratisnivån ger 10 millisekunder processortid per anrop. Programmet ska bara foga in läsarens fråga i en färdig text om katalogen och vänta på svaret, och det borde rymmas. Det är en slutsats, inte ett mätt värde. Räcker tiden inte kostar betalnivån 5 dollar i månaden ([pris](https://developers.cloudflare.com/workers/platform/pricing/)).

Cloudflare sparar som standard en logg över varje anrop i sju dagar, med uppgifter om frågan och svaret, och loggen kan stängas av ([Workers Logs](https://developers.cloudflare.com/workers/observability/logs/workers-logs/)). Villkoret i ärendet att tjänsten inte sparar någon text betyder att loggen ska stängas av, eller att informationen till läsaren säger att den finns.

### Vercels AI Gateway når Jev, men bara med kort text

Det stämmer att Jev nås genom Vercels AI Gateway som `typesafe-ai/jev`. Vercel tar TypeSafes pris, 0,042 dollar per miljon ord-delar, utan påslag ([modellsidan](https://vercel.com/ai-gateway/models/jev), [pris](https://vercel.com/docs/ai-gateway/pricing)). Vägen ändrar två saker:

- **Texten sparas inte.** Med köpta krediter kan varje anrop märkas med nolllagring (zero data retention), utan extra kostnad. Vercel återger då TypeSafes löfte att inte spara frågor längre än vad som behövs för att ge svaret ([Vercel: ZDR](https://vercel.com/docs/ai-gateway/security-and-compliance/zdr)). Direkt hos TypeSafe erbjuds nolllagring bara till storkunder ([TypeSafe: Legal](https://docs.typesafe.ai/legal)).
- **Frågan får inte vara lång.** Vercel anger att Jev tar emot 32 000 ord-delar ([modellsidan](https://vercel.com/ai-gateway/models/jev)). Frågan med anmärkning och exempel är omkring 100 000 och kräver TypeSafes särskilda inställning för lång text ([TypeSafe: Models](https://docs.typesafe.ai/models)). Om den inställningen går igenom Vercel står inte i Vercels dokumentation. Den korta varianten, med bara term och definition, är omkring 10 000 ord-delar och ryms. Den hade rätt på 28 av 35 och 10 av 13 frågor i mätningen och nådde inte gränsen.

Vägen genom Vercel ersätter inte tjänsten. Nyckeln till Vercel får inte heller ligga i sidan.

### TypeSafe har ingen lagring av katalogtexten mellan frågor

TypeSafes dokumentation nämner ingen möjlighet att spara katalogtexten hos TypeSafe och slippa betala för den vid varje fråga. Ordet cache förekommer bara i ett kodexempel som sparar svar på den egna datorn ([TypeSafes fullständiga dokumentation](https://docs.typesafe.ai/llms-full.txt)). Varje fråga kostar alltså hela katalogtexten. TypeSafe tar emot komprimerade frågor ([Request rules](https://docs.typesafe.ai/api/errors)), men det minskar bara hur mycket som skickas, inte priset. Priset räknas per ord-del.

## 2. Skydd mot missbruk

**Slutsats:** Det enda skydd som sätter ett tak på räkningen är att köpa krediter hos TypeSafe i förväg och stänga av automatisk påfyllning. De andra skydden minskar hur fort krediterna går åt. En främling kan inte använda nyckeln till annat, om tjänsten själv bygger hela frågan till TypeSafe och bara tar emot läsarens text.

### Varför räkningen kan växa

Varje fråga kostar nästan lika mycket oavsett hur kort läsarens text är, eftersom katalogtexten är 100 000 ord-delar. Utan skydd tar Cloudflares gratisnivå emot 100 000 anrop per dygn. Det ger i värsta fall omkring 400 dollar per dygn hos TypeSafe. Siffran är räknad på mätningens pris per fråga.

### Det här skyddar, i ordning efter verkan

- **Förbetalda krediter utan påfyllning.** TypeSafes avtal säger att Jev används med krediter som köps i förväg. När krediterna är slut och automatisk påfyllning är avstängd ”may decline” TypeSafe att svara ([MCA 8.2 a](https://typesafe.ai/legal/mca)). Avtalet säger ”får vägra”, inte ”vägrar”. Om konsolen också har en budgetgräns gick inte att läsa: varken prissidan eller dokumentationen nämner någon ([pris](https://typesafe.ai/pricing)). Tio dollar räcker till omkring 2 500 frågor.
- **Ett tak per dygn i tjänsten.** Tjänsten kan räkna alla frågor under dygnet och sluta svara vid till exempel 250. Det kräver en exakt räknare. Cloudflares Durable Objects ger det och finns på gratisnivån ([pris](https://developers.cloudflare.com/workers/platform/pricing/)). Taket 250 ger högst omkring 1 dollar per dygn.
- **Gräns per besökare.** Cloudflares inbyggda hastighetsgräns räknar anrop per nyckel under 10 eller 60 sekunder. Den är ungefärlig och räknas för sig i varje datacenter ([Rate Limiting](https://developers.cloudflare.com/workers/runtime-apis/bindings/rate-limit/)). Cloudflare avråder från att räkna per IP-adress, eftersom många kan dela samma adress. Sidan säger inget om pris eller vilka nivåer som har funktionen.
- **Robotkontroll med Cloudflare Turnstile.** Turnstile skiljer människor från program utan att visa en bildgåta, och kan användas på en sida som inte ligger hos Cloudflare. Gratisnivån har obegränsat antal kontroller och upp till 20 rutor ([Turnstile](https://developers.cloudflare.com/turnstile/), [planer](https://developers.cloudflare.com/turnstile/plans/)). Turnstile skickar besökarens IP-adress, ett kännetecken för webbläsarens förbindelse, webbläsarens namn och sajtens adress till Cloudflare. Den läser inte det läsaren skriver. Cloudflare är biträde när uppgifterna skyddar sajten och personuppgiftsansvarig när de används för att förbättra Turnstile ([Turnstiles integritetstillägg](https://www.cloudflare.com/turnstile-privacy-policy/)).
- **Längdgräns på frågan.** Tjänsten avvisar en fråga över till exempel 500 tecken. Gränsen gör lite för räkningen men begränsar hur mycket styrande text och hur många personuppgifter en fråga kan bära.
- **Kontroll av vilken sida anropet kommer från.** Webbläsaren talar om vilken sajt ett anrop kommer från, och tjänsten kan vägra andra. Ett program utanför en webbläsare kan skriva vad som helst i den uppgiften. Kontrollen stoppar alltså andra sajter som bäddar in tjänsten, men inte den som skriver ett eget program. Det är en slutsats, inte en källa.

Cloudflares egen utgiftsgräns finns bara på betalnivån och är ingen exakt gräns ([Spending limits](https://developers.cloudflare.com/workers/platform/spend-management/)). På gratisnivån behövs den inte, eftersom Cloudflare inte fakturerar.

### Vad en angripare når genom att skriva instruktioner i frågan

TypeSafe skriver att Jev inte behandlar texten som fientlig och att text som skrivits för att styra modellen kan flytta svaret ([Model jaggedness](https://docs.typesafe.ai/model-jaggedness)). Svaret från Jev är ett av de svar som frågan räknar upp i förväg, med en sannolikhet för varje ([Choice](https://docs.typesafe.ai/primitives/choice)). Jev skriver ingen egen text.

Av det följer, som slutsats:

- **Det som kan styras är vilka av katalogens begrepp som visas.** En angripare kan få rutan att visa vilket begrepp som helst. Svaret visas bara för den som frågade.
- **Ingen text, länk eller kod från modellen når sidan.** Det gäller om sidan hämtar definition och länk ur katalogen och bara godtar svar som är katalogens egna id.
- **Nyckeln kan inte användas till annat.** Det gäller om tjänsten bygger hela frågan till TypeSafe själv, med fast modell, fasta svarsalternativ och läsarens text på en enda plats. Tjänsten får aldrig skicka vidare en fråga som läsaren har byggt.

Den kvarvarande risken är kostnaden, och den hanteras av skydden ovan.

## 3. Dataskydd

**Slutsats:** Om dataskyddsförordningen gäller behöver du en informationstext, en vald och dokumenterad rättslig grund och en bedömning av överföringen till USA. TypeSafe finns inte med i EU:s och USA:s dataskyddsramverk, och ramverket gäller fortfarande. TypeSafe sparar texten utan fast tid och får använda den för egna ändamål som missbrukskontroll och statistik utan tidsgräns. AI-förordningens krav på att tala om att man möter AI träffar troligen inte en ruta som bara söker fram begrepp, enligt kommissionens riktlinjer.

### TypeSafe finns inte i dataskyddsramverket

Listan över företag i EU:s och USA:s dataskyddsramverk (Data Privacy Framework) gav ingen träff på TypeSafe 8 december 2026. Sökningen gjordes med samma tjänst som den officiella listsidan använder, på ”TypeSafe”, ”Type Safe” och ”typesafe.ai”, bland både aktiva och inaktiva deltagare. Cloudflare och Vercel finns med som aktiva ([dataprivacyframework.gov/list](https://www.dataprivacyframework.gov/list)). Företaget bakom avtalen heter TypeSafe AI, Inc. ([MCA](https://typesafe.ai/legal/mca)).

Du kan kontrollera det själv. Öppna https://www.dataprivacyframework.gov/list i en vanlig webbläsare, skriv ”TypeSafe” i sökrutan och välj både aktiva och inaktiva deltagare. Ingen rad betyder att företaget inte är anslutet.

Integritetsskyddsmyndigheten (IMY) säger att en överföring till ett företag utanför ramverket kan ske med standardavtalsklausuler, men att den som för över då ska bedöma om klausulerna skyddar i praktiken. IMY skriver också att USA:s skyddsåtgärder gäller all överföring till företag i USA, oavsett verktyg, och att kommissionens bedömning kan vägas in ([IMY: Överföringar till USA](https://www.imy.se/verksamhet/dataskydd/det-har-galler-enligt-gdpr/overforing-till-tredje-land/overforingar-till-usa/)). TypeSafes avtal om personuppgiftsbiträde tar in kommissionens standardavtalsklausuler, modul 2, med kunden som den som för över ([DPA 6.2](https://typesafe.ai/legal/data-processing)).

### Dataskyddsramverket gäller i dag

Kommissionens beslut om ramverket (EU) 2023/1795 är i kraft enligt EU:s publikationsbyrå ([CELEX 32023D1795](https://publications.europa.eu/resource/celex/32023D1795)). Tribunalen ogillade Latombes talan mot beslutet 3 september 2025 ([dom T-553/23](https://publications.europa.eu/resource/celex/62023TJ0553)). Latombe överklagade 31 oktober 2025 och yrkar att beslutet ska ogiltigförklaras ([överklagandet C-703/25 P, EUT C/2025/6610](https://publications.europa.eu/resource/oj/C_202506610)). EU:s publikationsbyrå har ingen dom, inget förslag till avgörande och inget beslut registrerat i målet 8 december 2026. Målet är alltså troligen öppet. Om domstolen ogiltigförklarar beslutet påverkar det överföringen till Cloudflare och Vercel, inte till TypeSafe, som redan står utanför ramverket.

### Lagringstiden hos TypeSafe

TypeSafes avtal om personuppgiftsbiträde säger att uppgifterna sparas ”for as long as necessary taking into account the purpose of the Processing”, med hänsyn till lag och preskriptionstider ([DPA, bilaga, punkt 8](https://typesafe.ai/legal/data-processing)). Huvudavtalet ger dessutom TypeSafe rätt att utan tidsgräns använda allt som skickas för att ta fram statistik och tekniska data, för att upptäcka bedrägeri och missbruk och för att följa lag. Den statistiken får TypeSafe använda fritt, även för att förbättra sina tjänster ([MCA 4.1 och definitionen av Telemetry](https://typesafe.ai/legal/mca)). TypeSafe lovar att inte träna modeller på texten ([MCA 4.1](https://typesafe.ai/legal/mca)). Nolllagring finns direkt hos TypeSafe bara för storkunder ([TypeSafe: Legal](https://docs.typesafe.ai/legal)).

IMY skriver att en leverantör som har egna ändamål med uppgifterna kan bli personuppgiftsansvarig för dem, och nämner utveckling av modellen som exempel ([IMY: GDPR vid användning av generativ AI, s. 14](https://www.imy.se/globalassets/dokument/rapporter/gdpr-vid-anvandning-av-generativ-ai_imy-2024-9162.pdf)). Om missbrukskontroll och statistik gör TypeSafe ansvarigt för en del av behandlingen är en bedömning.

Artikel 13.2 a kräver att läsaren får veta hur länge uppgifterna sparas eller, om det inte går, vilka kriterier som avgör tiden ([dataskyddsförordningen](https://publications.europa.eu/resource/celex/32016R0679)). När biträdet inte anger en tid kan du alltså ange kriteriet: så länge TypeSafe behöver uppgifterna för tjänsten, för att upptäcka missbruk och för att följa lag. Standardavtalsklausulerna kräver att TypeSafe raderar eller lämnar tillbaka uppgifterna när tjänsten upphör, om du väljer det ([kommissionens beslut (EU) 2021/914, modul 2, klausul 8.5](https://publications.europa.eu/resource/celex/32021D0914)).

### Rättslig grund: samtycke eller intresseavvägning

IMY skriver att samtycke ofta inte är lämpligt och att andra grunder bör prövas först. Ett samtycke ska vara frivilligt, ges aktivt och kunna återkallas lika lätt som det gavs. Att bara använda en tjänst är inte ett samtycke ([IMY: Rättslig grund](https://www.imy.se/verksamhet/dataskydd/det-har-galler-enligt-gdpr/rattslig-grund/), [IMY: Samtycke](https://www.imy.se/verksamhet/dataskydd/det-har-galler-enligt-gdpr/rattslig-grund/samtycke/)). För rutan betyder det en kryssruta före frågan, och att den som inte kryssar ändå kan läsa katalogen.

Intresseavvägning kräver tre saker: ett berättigat intresse, att behandlingen är nödvändig för det, och att läsarens intressen inte väger tyngre ([EDPB:s riktlinjer 1/2024, version 2.0, punkt 6](https://www.edpb.europa.eu/system/files/2026-11/edpb_guidelines_202401_legitimateinterest_v2_en.pdf)). Europeiska dataskyddsstyrelsen (EDPB) skriver att intresseavvägning varken är en reservgrund eller en grund att välja först, och att vad läsaren rimligen kan vänta sig väger tungt. Att information har getts räcker inte ensamt för att läsaren ska anses vänta sig behandlingen (punkterna 9, 49 och 50). IMY säger samma sak om förväntningarna och att avvägningen ska dokumenteras ([IMY: Intresseavvägning](https://www.imy.se/verksamhet/dataskydd/det-har-galler-enligt-gdpr/rattslig-grund/intresseavvagning/)). Grunden ska väljas innan rutan öppnas, och du får inte byta till intresseavvägning om ett samtycke visar sig ogiltigt ([IMY: Rättslig grund](https://www.imy.se/verksamhet/dataskydd/det-har-galler-enligt-gdpr/rattslig-grund/)).

### Känsliga uppgifter i en fri text

IMY skriver att EU-domstolen tolkar känsliga personuppgifter brett. Den som använder AI kan därför behöva bedöma om det finns stöd för att behandla känsliga uppgifter, även när avsikten inte är att behandla sådana ([IMY: GDPR vid användning av generativ AI, s. 17](https://www.imy.se/globalassets/dokument/rapporter/gdpr-vid-anvandning-av-generativ-ai_imy-2024-9162.pdf)). EDPB skriver att en mängd uppgifter som innehåller en enda känslig uppgift räknas som känslig i sin helhet, om uppgifterna samlas in tillsammans och inte kan skiljas åt. Frågan är om det objektivt går att utläsa något känsligt, inte vad den ansvarige avsåg ([EDPB:s riktlinjer 1/2024, version 2.0, punkt 36](https://www.edpb.europa.eu/system/files/2026-11/edpb_guidelines_202401_legitimateinterest_v2_en.pdf)). Av undantagen i artikel 9.2 är uttryckligt samtycke det enda som ligger nära en ruta som denna ([dataskyddsförordningen, artikel 9.2 a](https://publications.europa.eu/resource/celex/32016R0679)). Ingen av källorna gäller en ruta som ber läsaren att inte skriva sådant.

### Platsen för tjänsten ändrar inte överföringen till TypeSafe

EDPB räknar något som en överföring när tre villkor är uppfyllda: den som skickar omfattas av förordningen, uppgifterna lämnas till någon annan, och mottagaren finns utanför EU ([EDPB:s riktlinjer 05/2021, sammanfattningen](https://www.edpb.europa.eu/system/files/documents/2023-02/edpb_guidelines_05-2021_interplay_between_the_application_of_art3-chapter_v_of_the_gdpr_v2_en_0.pdf)). TypeSafe lagrar i USA ([Vercels uppgifter om Jev](https://vercel.com/ai-gateway/models/jev)). Frågan förs alltså över till USA var tjänsten än körs. Platsen avgör bara om det blir en överföring till också den som driver tjänsten. Cloudflare och Vercel är amerikanska företag i dataskyddsramverket, så den delen har stöd i kommissionens beslut även om ramverket skulle falla senare. Det är en slutsats.

### AI-förordningen träffar troligen inte rutan

Artikel 50.1 riktar sig till den som tillhandahåller ett AI-system, inte till den som använder det. Den som tillhandahåller ska se till att den som samspelar direkt med systemet får veta att det är AI, om det inte är uppenbart ([AI-förordningen, artikel 50.1](https://publications.europa.eu/resource/celex/32024R1689)). Artikeln gäller sedan 2 augusti 2026 (artikel 113). Ändringen genom förordning (EU) 2026/1744 ger bara artikel 50.2 en övergångstid ([förordning (EU) 2026/1744](https://publications.europa.eu/resource/celex/32026R1744)).

Den som utvecklar ett AI-system och tar det i bruk under eget namn, gratis eller mot betalning, är den som tillhandahåller det (artikel 3.3). Du blir alltså den som tillhandahåller rutan, och TypeSafe den som tillhandahåller modellen. Undantaget för rent personlig verksamhet gäller bara den som använder ett system, inte den som tillhandahåller det (artikel 2.10 och kommissionens riktlinjer, punkt 20).

Kommissionens riktlinjer räknar upp vad som faller utanför artikel 50.1. Där står bland annat AI-stödd sökning och hämtning av information som inte skapar eller ändrar innehåll, och system som rekommenderar ([kommissionens riktlinjer om artikel 50, EUT C/2026/6005, avsnitt 3.1.1](https://publications.europa.eu/resource/oj/C_202606005)). Rutan hämtar katalogens egna texter och skriver inget eget. Den liknar därför sökning mer än en chattbot. En mening vid rutan om att den använder en AI-modell kostar ändå lite och täcker dataskyddets krav på information.

### IMY:s vägledning om generativ AI gäller myndigheter

IMY:s vägledning GDPR vid användning av generativ AI är skriven för offentlig förvaltning ([IMY-2024-9162](https://www.imy.se/globalassets/dokument/rapporter/gdpr-vid-anvandning-av-generativ-ai_imy-2024-9162.pdf)). Jev är inte heller en generativ modell. Vägledningens principer gäller ändå rutan: leverantören är som utgångspunkt biträde, leverantören ska anges som mottagare i informationen, och en överföring till USA ska ha stöd (s. 14, 19 och 20). IMY skriver i en annan vägledning att en privatperson som publicerar något på internet för en stor eller obegränsad publik inte längre omfattas av privatundantaget ([IMY: Vägledning om streaming av barn- och ungdomsidrott, 26 juni 2026](https://www.imy.se/globalassets/dokument/vagledningar/vagledning-om-streaming-av-barn--och-ungdomsidrott.pdf)). Någon vägledning från IMY om en privatperson som driver en publik webbplats med en frågeruta hittades inte.

### Det här måste finnas på plats

Listan gäller om dataskyddsförordningen gäller för rutan.

- En informationstext vid rutan, före inmatningen, med allt som artikel 13 kräver. Ett utkast står nedan.
- En vald rättslig grund, bestämd före start och dokumenterad. Vid intresseavvägning en skriftlig avvägning.
- Ett avtal om personuppgiftsbiträde med varje biträde: TypeSafe, och Cloudflare eller den som driver tjänsten (artikel 28.3). TypeSafes avtal gäller när du godtar villkoren ([DPA](https://typesafe.ai/legal/data-processing)). Cloudflares avtal är inte läst.
- En bedömning av överföringen till TypeSafe, eftersom den vilar på standardavtalsklausuler. IMY säger att kommissionens bedömning av USA kan vägas in.
- Tjänstens logg hos Cloudflare avstängd, eller nämnd i informationen med sin lagringstid på sju dagar.
- En uppmaning vid rutan att inte skriva namn, hälsa eller annat känsligt, och en längdgräns på frågan.
- Ett sätt för läsaren att nå dig, till exempel en e-postadress.

### Det här avgör ingen källa

- **Om förordningen gäller.** Privatundantaget gäller bara rent privat verksamhet. IMY och EU-domstolen har sagt att publicering för en obestämd krets inte är det, men ingen källa gäller en ruta som tar emot besökares text.
- **Om läsarens fråga alls är en personuppgift.** En fråga om hur en kundtjänst kan beskrivas handlar inte om en person. Tjänsten och Turnstile behandlar ändå IP-adressen. Om den räknas som personuppgift för dig är en bedömning.
- **Samtycke eller intresseavvägning.** IMY och EDPB beskriver villkoren för båda. Vilken som passar en frivillig ruta på en publik sajt avgör ingen av dem.
- **Känsliga uppgifter som läsaren skriver mot uppmaningen.** Ingen källa säger om en uppmaning att inte skriva sådant räcker, eller om ett uttryckligt samtycke behövs.
- **Om TypeSafe blir personuppgiftsansvarig** för det avtalet låter TypeSafe använda utan tidsgräns, alltså missbrukskontroll och statistik.
- **Om rutan samspelar med läsaren** i AI-förordningens mening. Riktlinjerna pekar mot nej för sökning, men rutan svarar på en fråga i fri text.
- **Om rutan är personligt eller icke-kommersiellt bruk** enligt Vercels villkor, om Vercel väljs.

### Utkast till informationstext

*Utkast skrivet av AI, inte granskat. Det är inte juridisk rådgivning.* Hakparenteserna fylls i av dig. Utkastet räknar med intresseavvägning; vid samtycke byts stycket om grund ut mot raden längst ned.

> **Så hanteras din fråga**
>
> Frågerutan skickar din fråga till TypeSafe AI, Inc. i USA. Företagets AI-modell väljer de fem begrepp i katalogen som passar bäst. Skriv inte namn på personer, uppgifter om hälsa eller något annat känsligt.
>
> **Ansvarig:** [Namn], [e-postadress].
>
> **Varför:** För att visa vilka av katalogens begrepp som passar din fråga. Grunden är mitt berättigade intresse av att göra katalogen lättare att hitta i (artikel 6.1 f i dataskyddsförordningen). Du har rätt att invända.
>
> **Vem som får frågan:** Cloudflare, Inc., som driver tjänsten mellan sajten och modellen och kontrollerar att du inte är ett program, och TypeSafe AI, Inc., som svarar. Cloudflare använder också uppgifterna från kontrollen, som din IP-adress, för att förbättra den. Båda finns i USA.
>
> **Överföring till USA:** Cloudflare omfattas av EU:s och USA:s dataskyddsramverk. TypeSafe gör det inte, och överföringen dit vilar på EU-kommissionens standardavtalsklausuler i TypeSafes avtal om personuppgiftsbiträde, https://typesafe.ai/legal/data-processing.
>
> **Hur länge:** Tjänsten mellan sajten och modellen sparar inte din fråga. TypeSafe sparar den så länge företaget behöver den för att svara, upptäcka missbruk och följa lag. Ingen fast tid är angiven.
>
> **Dina rättigheter:** Du kan begära att få veta vad som finns om dig, få det rättat eller raderat, begränsa behandlingen och invända mot den. Jag sparar inget som kan knyta en fråga till dig och kan därför oftast inte hitta den (artikel 11). Du kan klaga hos Integritetsskyddsmyndigheten, imy.se.
>
> **Frivilligt:** Du behöver inte använda rutan för att läsa katalogen. Rutan fattar inga beslut om dig.
>
> *Vid samtycke:* ”Grunden är ditt samtycke (artikel 6.1 a). Du kan när som helst återkalla det genom att sluta använda rutan; det påverkar inte frågor du redan har ställt.”

Utkastet täcker artikel 13 så här: ansvarig och kontakt (13.1 a), dataskyddsombud finns inte (13.1 b), ändamål och grund (13.1 c), intresset (13.1 d), mottagare (13.1 e), överföring och skydd (13.1 f), tid eller kriterier (13.2 a), rättigheter (13.2 b), återkallelse vid samtycke (13.2 c), klagomål (13.2 d), frivillighet (13.2 e) och att inget automatiserat beslut fattas (13.2 f).

## Inte bekräftat

- **Om TypeSafes konsol har en budget- eller utgiftsgräns.** Prissidan och dokumentationen nämner ingen. Konsolen kräver inloggning och lästes inte. Avtalet säger att TypeSafe ”may decline” att svara när förbetalda krediter är slut.
- **Om Vercels väg till Jev tar emot 100 000 ord-delar.** Vercel anger 32 000. Om TypeSafes inställning för lång text går igenom står inte i Vercels dokumentation.
- **Var TypeSafe har sina servrar och vilka underbiträden företaget använder.** Sidan https://trust.typesafe.ai/subprocessors kräver JavaScript och gick inte att läsa. Vercel anger USA.
- **Hur lång tid en fråga om 100 000 ord-delar tar hos TypeSafe.** TypeSafe anger omkring 100 millisekunder för vanliga anrop och att längre frågor är långsammare. Mätningen sparade ingen tid.
- **Om 10 millisekunder processortid räcker** hos Cloudflare. Det är en slutsats som ska prövas.
- **Pris och nivå för Cloudflares hastighetsgräns.** Sidan om funktionen säger inget om det.
- **Hur Vercel och Netlify skyddar miljövariabler.** Inte läst.
- **Deno Deploys regioner, tidsgränser och utgiftsgräns.** Dokumentationen om utgiftsgränsen talar om en funktion som skulle komma före 1 oktober 2025 och är inte uppdaterad.
- **Målet C-703/25 P.** Domstolens webbplats curia.europa.eu kräver JavaScript och gick inte att läsa. Läget är läst i Europeiska unionens officiella tidning och i publikationsbyråns databas, som kan ligga efter.
- **Cloudflares avtal om personuppgiftsbiträde.** Inte läst.

## Källor

Alla lästa 8 december 2026.

- Cloudflare Workers, pris: https://developers.cloudflare.com/workers/platform/pricing/
- Cloudflare Workers, gränser: https://developers.cloudflare.com/workers/platform/limits/
- Cloudflare Workers, hemligheter: https://developers.cloudflare.com/workers/configuration/secrets/
- Cloudflare Workers, Rate Limiting: https://developers.cloudflare.com/workers/runtime-apis/bindings/rate-limit/
- Cloudflare Workers, placering: https://developers.cloudflare.com/workers/configuration/placement/
- Cloudflare Workers, Spending limits: https://developers.cloudflare.com/workers/platform/spend-management/
- Cloudflare Workers, workers.dev: https://developers.cloudflare.com/workers/configuration/routing/workers-dev/
- Cloudflare Workers, egna domäner: https://developers.cloudflare.com/workers/configuration/routing/custom-domains/
- Cloudflare Workers Logs: https://developers.cloudflare.com/workers/observability/logs/workers-logs/
- Cloudflare Turnstile: https://developers.cloudflare.com/turnstile/ och https://developers.cloudflare.com/turnstile/plans/
- Cloudflare Turnstile, integritetstillägg: https://www.cloudflare.com/turnstile-privacy-policy/
- Cloudflare Tunnel: https://developers.cloudflare.com/cloudflare-one/connections/connect-networks/
- Cloudflare Tunnel, vanliga frågor: https://developers.cloudflare.com/cloudflare-one/faq/cloudflare-tunnels-faq/
- Cloudflare DNS, delad uppsättning: https://developers.cloudflare.com/dns/zone-setups/partial-setup/
- GitHub Pages: https://docs.github.com/en/pages/getting-started-with-github-pages/about-github-pages
- GitHub, repository dispatch: https://docs.github.com/en/rest/repos/repos#create-a-repository-dispatch-event
- Vercel, pris: https://vercel.com/pricing
- Vercel, Hobby: https://vercel.com/docs/plans/hobby
- Vercel, funktionernas begränsningar: https://vercel.com/docs/functions/limitations
- Vercel, regioner: https://vercel.com/docs/functions/configuring-functions/region
- Vercel, villkor: https://vercel.com/legal/terms
- Vercel AI Gateway, Jev: https://vercel.com/ai-gateway/models/jev
- Vercel AI Gateway, pris: https://vercel.com/docs/ai-gateway/pricing
- Vercel AI Gateway, nolllagring: https://vercel.com/docs/ai-gateway/security-and-compliance/zdr
- Vercel AI Gateway, TypeSafe API: https://vercel.com/docs/ai-gateway/sdks-and-apis/typesafe
- Netlify, pris: https://www.netlify.com/pricing/
- Netlify Functions, inställningar: https://docs.netlify.com/build/functions/configuration/
- Netlify Functions, fakturering: https://docs.netlify.com/build/functions/usage-and-billing/
- Deno Deploy, pris: https://deno.com/deploy/pricing
- Deno Deploy, körmiljö: https://docs.deno.com/deploy/reference/runtime/
- Deno Deploy, miljövariabler: https://docs.deno.com/deploy/reference/env_vars_and_contexts/
- Deno Deploy, användning: https://docs.deno.com/deploy/usage/
- TypeSafe, Models: https://docs.typesafe.ai/models
- TypeSafe, Request rules and errors: https://docs.typesafe.ai/api/errors
- TypeSafe, Choice: https://docs.typesafe.ai/primitives/choice
- TypeSafe, Model jaggedness: https://docs.typesafe.ai/model-jaggedness
- TypeSafe, Legal: https://docs.typesafe.ai/legal
- TypeSafe, fullständig dokumentation: https://docs.typesafe.ai/llms-full.txt
- TypeSafe, pris: https://typesafe.ai/pricing
- TypeSafe, avtal om personuppgiftsbiträde: https://typesafe.ai/legal/data-processing
- TypeSafe, huvudavtal: https://typesafe.ai/legal/mca
- TypeSafe, integritetspolicy: https://typesafe.ai/legal/privacy-policy
- Data Privacy Framework, deltagarlistan: https://www.dataprivacyframework.gov/list (sökt genom listans egen tjänst https://dpfapi.azurewebsites.net/api/participants)
- Dataskyddsförordningen (EU) 2016/679: https://publications.europa.eu/resource/celex/32016R0679
- AI-förordningen (EU) 2024/1689: https://publications.europa.eu/resource/celex/32024R1689
- Förordning (EU) 2026/1744 om ändring av AI-förordningen: https://publications.europa.eu/resource/celex/32026R1744
- Kommissionens riktlinjer om artikel 50 i AI-förordningen, C/2026/6005: https://publications.europa.eu/resource/oj/C_202606005
- Kommissionens beslut (EU) 2023/1795 om dataskyddsramverket: https://publications.europa.eu/resource/celex/32023D1795
- Kommissionens beslut (EU) 2021/914 om standardavtalsklausuler: https://publications.europa.eu/resource/celex/32021D0914
- Tribunalens dom T-553/23, Latombe mot kommissionen: https://publications.europa.eu/resource/celex/62023TJ0553
- Överklagandet C-703/25 P, EUT C/2025/6610: https://publications.europa.eu/resource/oj/C_202506610
- EU:s publikationsbyrå, sökning efter handlingar i C-703/25: https://publications.europa.eu/webapi/rdf/sparql
- IMY, Överföringar till USA: https://www.imy.se/verksamhet/dataskydd/det-har-galler-enligt-gdpr/overforing-till-tredje-land/overforingar-till-usa/
- IMY, Rättslig grund: https://www.imy.se/verksamhet/dataskydd/det-har-galler-enligt-gdpr/rattslig-grund/
- IMY, Samtycke: https://www.imy.se/verksamhet/dataskydd/det-har-galler-enligt-gdpr/rattslig-grund/samtycke/
- IMY, Intresseavvägning: https://www.imy.se/verksamhet/dataskydd/det-har-galler-enligt-gdpr/rattslig-grund/intresseavvagning/
- IMY, GDPR vid användning av generativ AI (IMY-2024-9162): https://www.imy.se/globalassets/dokument/rapporter/gdpr-vid-anvandning-av-generativ-ai_imy-2024-9162.pdf
- IMY, Vägledning om streaming av barn- och ungdomsidrott (IMY-2026-9401): https://www.imy.se/globalassets/dokument/vagledningar/vagledning-om-streaming-av-barn--och-ungdomsidrott.pdf
- EDPB, riktlinjer 1/2024 om intresseavvägning, version 2.0: https://www.edpb.europa.eu/system/files/2026-11/edpb_guidelines_202401_legitimateinterest_v2_en.pdf
- EDPB, riktlinjer 05/2021 om artikel 3 och kapitel V: https://www.edpb.europa.eu/system/files/documents/2023-02/edpb_guidelines_05-2021_interplay_between_the_application_of_art3-chapter_v_of_the_gdpr_v2_en_0.pdf
