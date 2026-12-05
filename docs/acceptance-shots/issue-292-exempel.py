"""Prov för ärende #292: exempelorganisationerna följer utfallet av grillningen i #67, kört från lagrets rot.

    python3 docs/acceptance-shots/issue-292-exempel.py [ROT]
    python3 docs/acceptance-shots/issue-292-exempel.py --kopior

Provet läser de två exempelfilerna i docs/exempel/ och begreppen i concepts/. Det slutar med slutkod 1 och raden
FALLER om något av detta inte stämmer:

1. Namnet. Ordet kontonummer står inte i docs/exempel/ eller concepts/, varken med stor eller liten bokstav, och
   Bankkonto står som informationsobjekt i listan hos Myndigheten för föreningsstöd.
2. Listor och rapporter. Ingen punkt i listan under rubriken Informationsobjekt i en exempelfil namnger en förteckning
   eller en rapport, och Personnummer är ingen punkt där. Ingen mening som nämner en förteckning eller en rapport har
   ordet objekt, objektet eller informationsobjekt, om den inte säger inget informationsobjekt. Ingen mening säger att
   funktionen upprättar objekt i flertal.
3. Delarna. Ingen exempelfil klassar en del av ett informationsobjekt för sig: Hyresgäst är Känslig som helhet, Mätvärde
   är förbrukningen per lägenhet och Känslig, och orden "i delar", "känsligare än" och "klassas för sig" står inte.
   Varje klassord, Öppen, Intern eller Känslig med stor eller liten bokstav, står om ett helt informationsobjekt eller
   om raden för en rapport. Funktionen class_wrong säger på vilka fyra sätt det får stå.
4. Ärendets meningar. Raderna för de två besluten, förteckningarna, rapporterna och ägarna säger det ärendet säger.
5. Begreppens exempel. Det som står under rubriken Exempel i Sammanställning (C-162), Informationsområde (C-198),
   Resursdata (C-202), Informationsägare (C-167) och Informationstillgång (C-166) står också i exempelfilerna: varje ord
   med stor bokstav, varje informationsobjekt, varje område med sina objekt, varje ägare med sina objekt och varje
   förteckning och rapport. Varje område som Informationsområde (C-198) säger hör hemma i en förmåga hör hemma i samma
   förmåga i exempelfilen. Varje förteckning och rapport i Sammanställning (C-162) prövas mot exempelfilen för den
   organisation begreppet nämner: filen kallar saken för rapport, förteckning eller representation, och saken är ingen
   punkt under Informationsobjekt. Varje tillgång i första stycket i Informationstillgång (C-166) står i sin
   organisations exempelfil och är inget informationsobjekt där. Den löpande texten i Informationstillgång (C-166), allt efter första stycket, står mening
   för mening ordagrant i en exempelfil, sedan orden "hos bostadsbolaget" och "hos myndigheten" är strukna.
6. Paret i har åtkomst till (C-101). Begreppet nämner inte Personnummer, och det par det säger att aggregerar (C-100)
   gäller står i en exempelfil.

Med --kopior gör provet de felaktiga kopiorna i COPIES av lagret i en tillfällig mapp och kör sig självt på var och
en. Varje kopia ska falla i den kontroll som kopian gäller och i ingen annan. Tre kopior faller i två kontroller. Kopian
med Kontonummer i Resursdata (C-202) faller i 1 och 5, eftersom Kontonummer inte heller är en punkt i exempelfilen.
Kopian där Utbetalningar per kommun kallas informationsobjekt faller i 2 och 5, eftersom exempelfilen då inte längre
säger det Sammanställning (C-162) säger om rapporten. Kopian där Hyresgäst är Känslig i delar faller i 3 och 4, eftersom
ärendets mening om Hyresgäst då också saknas.

Provet har tre gränser. Det känner igen en förteckning och en rapport på orden förteckning, rapport och de fyra namnen
i REPORTS, så en lista med ett annat namn går igenom. Det känner igen ett klassord i grundformen, så böjda former som
känsliga går igenom när inget klassord i grundform står i samma mening. Det ser inte vad ett pronomen syftar på, så
"Den är ett objekt" om en rapport går igenom.
"""
import pathlib
import re
import shutil
import sys
import tempfile

MYND = "docs/exempel/myndigheten-for-foreningsstod.md"
BRINK = "docs/exempel/brinkstadsbostader.md"
EXAMPLE_CONCEPTS = {
    "C-162": "concepts/C-162 Sammanställning.md",
    "C-198": "concepts/C-198 Informationsområde.md",
    "C-202": "concepts/C-202 Resursdata.md",
    "C-167": "concepts/C-167 Informationsägare.md",
    "C-166": "concepts/C-166 Informationstillgång.md",
}
C101 = "concepts/C-101 har åtkomst till.md"
REPORTS = re.compile(
    r"[Ff]örteckning(en)? över|[Rr]apport|Utbetalningar per kommun|Förbrukning per byggnad|Hyresfordringar per område"
)
ORGS = {"Myndigheten för föreningsstöd": MYND, "Brinkstadsbostäder": BRINK}
F119 = "Öppen när det är fattat. Beslutsbrevet, dess representation, är allmän handling när det har expedierats."

# Ärendets meningar: (fil, det som ska stå, vad raden gäller).
REQUIRED = (
    (MYND, "- **Beslut om bidrag**: bifall, delvis bifall, avslag. " + F119, "raden för Beslut om bidrag"),
    (MYND, "- **Beslut om återkrav**: beslutet att föreningen ska betala tillbaka. " + F119, "raden för Beslut om återkrav"),
    (MYND, "Personnumret är en uppgift i Företrädare och inget eget informationsobjekt.", "Personnummer"),
    (MYND, "Bankkonto är ett eget informationsobjekt, eftersom utbetalningen hänvisar till det och en förening kan byta konto.", "Bankkonto"),
    (MYND, "Förteckningen över alla föreningars företrädare är en representation av Företrädare och Förening", "förteckningen över företrädare"),
    (MYND, "Utbetalningar per kommun är en rapport", "Utbetalningar per kommun"),
    (MYND, "Chefen för Analysenheten svarar för rapporten som linjechef", "linjechefen och rapporten"),
    (MYND, "Chefen för Bidragsenheten är fortfarande informationsägare för Utbetalning.", "ägaren till Utbetalning"),
    (MYND, "Chefen för Analysenheten är det för Riskindikator per förening.", "ägaren till Riskindikator per förening"),
    (BRINK, "Känslig som helhet. Kontaktuppgifterna, inkomstuppgifterna och betalningshistoriken gör den känslig.", "Hyresgäst"),
    (BRINK, "Förteckningen över utsatta roller är en Excelfil som visar Utsatt roll.", "förteckningen över utsatta roller"),
    (BRINK, "Den är inget informationsobjekt och aggregerar ingenting.", "förteckningen över utsatta roller"),
    (BRINK, "Utsatt roll står kvar som informationsobjekt, eftersom bolaget hanterar de rollerna för sig.", "Utsatt roll"),
    (BRINK, "Rapporten har därför en egen rad i klassningsförteckningen: öppen, fast Mätvärde är känslig.", "Förbrukning per byggnad"),
)

# De felaktiga kopiorna: (namn, fil, text som byts, text som sätts in, kontrollen som ska falla).
COPIES = (
    ("Resursdata (C-202) säger Kontonummer igen", EXAMPLE_CONCEPTS["C-202"],
     "Företrädare och Bankkonto hos", "Företrädare och Kontonummer hos", "1, 5"),
    ("förteckningen över utsatta roller är åter en punkt bland informationsobjekten", BRINK,
     "- **Bostadssökande**", "- **Förteckning över utsatta roller**: en fil.\n- **Bostadssökande**", "2"),
    ("Utbetalningar per kommun kallas informationsobjekt", MYND,
     "Utbetalningar per kommun är en rapport, alltså en representation och inget informationsobjekt.",
     "Utbetalningar per kommun är en rapport och ett informationsobjekt.", "2, 5"),
    ("Hyresgäst är åter Känslig i delar", BRINK, "Känslig som helhet.", "Känslig i delar.", "3, 4"),
    ("beslutsbrevet är allmän handling när beslutet är fattat, den omvända meningen", MYND,
     "- **Beslut om återkrav**: beslutet att föreningen ska betala tillbaka. " + F119,
     "- **Beslut om återkrav**: beslutet att föreningen ska betala tillbaka. Öppen när det har expedierats. "
     "Beslutsbrevet, dess representation, är allmän handling när det är fattat.", "4"),
    ("Informationsområde (C-198) lägger Tillsynsärende i Föreningsinformation", EXAMPLE_CONCEPTS["C-198"],
     "Föreningsinformation, med Förening, Företrädare och Bankkonto,",
     "Föreningsinformation, med Förening, Företrädare, Bankkonto och Tillsynsärende,", "5"),
    ("Informationsägare (C-167) gör chefen för Analysenheten till ägare av Utbetalning", EXAMPLE_CONCEPTS["C-167"],
     "chefen för Analysenheten för Riskindikator per förening", "chefen för Analysenheten för Utbetalning", "5"),
    ("har åtkomst till (C-101) säger åter att Företrädare aggregerar Personnummer", C101,
     "Åtkomst till Förening hos Myndigheten för föreningsstöd ger ingen åtkomst till Bankkonto, som Förening aggregerar",
     "Åtkomst till Företrädare ger ingen åtkomst till Personnummer, som Företrädare aggregerar", "6"),
    ("raden om Föreningsregistret säger åter kontonummer med liten bokstav", MYND,
     "föreningar, företrädare och bankkonton;", "föreningar, företrädare och kontonummer;", "1"),
    ("Informationstillgång (C-166) nämner en kopia i en bovärds e-post, som exempelfilen inte har", EXAMPLE_CONCEPTS["C-166"],
     "Teknisk chef ställer båda kraven som processägare.",
     "Teknisk chef ställer båda kraven som processägare. I en kopia i en bovärds e-post uppfylls kravet inte alls.", "5"),
    ("Sammanställning (C-162) räknar informationsobjektet Riskindikator per förening som sammanställning", EXAMPLE_CONCEPTS["C-162"],
     "förteckningen över alla föreningars företrädare och rapporten Utbetalningar",
     "Riskindikator per förening, förteckningen över alla föreningars företrädare och rapporten Utbetalningar", "5"),
    ("Sammanställning (C-162) lägger rapporten Förbrukning per byggnad hos Myndigheten för föreningsstöd", EXAMPLE_CONCEPTS["C-162"],
     "rapporten Utbetalningar per kommun hos Myndigheten för föreningsstöd; förteckningen över utsatta roller, rapporten Förbrukning per byggnad och",
     "rapporten Utbetalningar per kommun och rapporten Förbrukning per byggnad hos Myndigheten för föreningsstöd; förteckningen över utsatta roller och", "5"),
    ("Informationstillgång (C-166) räknar informationsobjektet Bankkonto bland tillgångarna i första stycket", EXAMPLE_CONCEPTS["C-166"],
     "Föreningsregistret, förteckningen", "Föreningsregistret, Bankkonto, förteckningen", "5"),
    ("Informationstillgång (C-166) lägger Föreningsregistret och Analysenhetens grupprum hos Brinkstadsbostäder", EXAMPLE_CONCEPTS["C-166"],
     "Analysenhetens grupprum hos Myndigheten för föreningsstöd.", "Analysenhetens grupprum hos Brinkstadsbostäder.", "5"),
    ("Informationstillgång (C-166) gör uthyrningschefen till processägare i andra stycket", EXAMPLE_CONCEPTS["C-166"],
     "Teknisk chef ställer båda kraven som processägare.", "Uthyrningschefen ställer båda kraven som processägare.", "5"),
    ("personnumret i Företrädare klassas för sig hos myndigheten", MYND,
     "Personnumret är en uppgift i Företrädare och inget eget informationsobjekt.",
     "Personnumret är en uppgift i Företrädare och inget eget informationsobjekt. Personnumret är Känslig, resten av Företrädare är Öppen.", "3"),
    ("inkomstuppgifterna i Hyresgäst klassas för sig hos bostadsbolaget", BRINK,
     "Uthyrningschefen sätter konfidentialiteten och riktigheten på Hyresgäst,",
     "Inkomstuppgifterna i Hyresgäst är känsliga och resten av Hyresgäst är intern. Uthyrningschefen sätter konfidentialiteten och riktigheten på Hyresgäst,", "3"),
    ("rapporten Utbetalningar per kommun kallas objekt och får en ägare", MYND,
     "Chefen för Analysenheten svarar för rapporten som linjechef:",
     "Utbetalningar per kommun är ett objekt som chefen för Analysenheten äger. Chefen för Analysenheten svarar för rapporten som linjechef:", "2"),
    ("förteckningen över utsatta roller kallas objektet", BRINK,
     "Förteckningen har klassen hos Utsatt roll.",
     "Förteckningen har klassen hos Utsatt roll. Bolaget klassar objektet Förteckning över utsatta roller för sig.", "2"),
    ("Informationsområde (C-198) flyttar Utbetalningsinformation till förmågan Registerhållning", EXAMPLE_CONCEPTS["C-198"],
     "hör hemma i förmågan Utbetalning och återkrav.", "hör hemma i förmågan Registerhållning.", "5"),
)


def sentences(text: str) -> list[str]:
    return [s.strip() for line in text.splitlines() for s in re.split(r"(?<=[.!?:;])\s+", line) if s.strip()]


def section(text: str, heading: str) -> str:
    match = re.search(rf"^## {heading}\n(.*?)(?=^## |\Z)", text, re.S | re.M)
    return match.group(1) if match else ""


def bullets(text: str) -> list[str]:
    """Punkterna i listan under rubriken Informationsobjekt."""
    return [line for line in section(text, "Informationsobjekt").splitlines() if line.startswith("- ")]


def bullet_names(text: str) -> list[str]:
    return [name for line in bullets(text) for name in re.findall(r"\*\*([^*]+)\*\*", line.split(":")[0])]


def items(text: str) -> list[str]:
    return [part.strip(" .\n") for part in re.split(r", | och ", text) if part.strip(" .\n")]


def named(names: list[str], text: str) -> set[str]:
    return {name for name in names if re.search(rf"(?<!om )\b{re.escape(name)}\b", text)}


def class_wrong(example_text: str) -> list[str]:
    """Meningarna där ett klassord står om något annat än ett helt informationsobjekt.

    Ett klassord är Öppen, Intern eller Känslig, med stor eller liten bokstav. Det står om ett helt informationsobjekt
    på fyra sätt, och varje annat sätt är ett fel:
    - först i en mening i en punkt under Informationsobjekt, där det gäller punktens objekt
    - i orden "gör den känslig" i en sådan punkt
    - direkt efter namnet på en punkt under Informationsobjekt och ordet är, som i "Utbetalning är intern"
    - direkt efter "klassningsförteckningen:", där det är raden för en rapport.
    """
    names = set(bullet_names(example_text))
    listed = set(bullets(example_text))
    wrong = []
    for paragraph in example_text.splitlines():
        # Kolon delar inte meningen här: raden för en rapport står efter "klassningsförteckningen:".
        for s in (part.strip() for part in re.split(r"(?<=[.!?;])\s+", paragraph) if part.strip()):
            for found in re.finditer(r"\b(öppen|intern(?! påverkan)|känslig)\b", s, re.I):
                before = s[:found.start()]
                subject = re.search(r"(?:^|, |: )(?:och |fast |men )?([^,:]+) är $", before)
                if paragraph in listed and (not before or before.endswith("gör den ")):
                    continue
                if subject and subject.group(1) in names:
                    continue
                if before.endswith("klassningsförteckningen: "):
                    continue
                wrong.append(s)
                break
    return wrong


def is_object(example_text: str, core: str) -> bool:
    """Är saken en punkt under Informationsobjekt, eller säger en mening att den är ett informationsobjekt?"""
    return (core.lower() in [name.lower() for name in bullet_names(example_text)]
            or bool(re.search(rf"{re.escape(core)} är ett (eget )?informationsobjekt", example_text, re.I)))


def called_report(example_text: str, core: str) -> bool:
    """Kallar exempelfilen saken för rapport, förteckning eller representation?

    Det gör den när en mening utanför listan under Informationsobjekt börjar med sakens namn, och stycket som meningen
    står i säger rapport, förteckning eller representation och orden inget informationsobjekt.
    """
    listed = set(bullets(example_text))
    for paragraph in example_text.splitlines():
        if paragraph in listed or "inget informationsobjekt" not in paragraph:
            continue
        if not re.search(r"rapport|förteckning|representation", paragraph, re.I):
            continue
        if any(s.lower().startswith(core.lower() + " ") for s in sentences(paragraph)):
            return True
    return False


def owns(example_text: str, owner: str, thing: str) -> bool:
    """Säger en mening i exemplet att ägaren är informationsägare för saken?"""
    for sentence in sentences(example_text):
        for found in re.finditer(re.escape(owner), sentence, re.I):
            rest = sentence[found.end():]
            marker = re.match(r" (är (fortfarande )?informationsägare för|är det för|för) ", rest)
            if marker and thing in items(re.split(r", och chefen", rest[marker.end():])[0]):
                return True
    return False


def check(root: pathlib.Path) -> dict[str, list[str]]:
    """Kör kontrollerna och ger felen per kontroll."""
    fails: dict[str, list[str]] = {str(n): [] for n in range(1, 7)}
    mynd, brink = (root / MYND).read_text(encoding="utf-8"), (root / BRINK).read_text(encoding="utf-8")
    examples = {MYND: mynd, BRINK: brink}
    both = mynd + "\n" + brink
    concepts = {p: p.read_text(encoding="utf-8") for p in sorted((root / "concepts").glob("*.md"))}

    # 1. Namnet.
    hits = [f"{path}:{n}" for path, text in [(MYND, mynd), (BRINK, brink)] + [(f"concepts/{p.name}", t) for p, t in concepts.items()]
            for n, line in enumerate(text.splitlines(), 1) if re.search(r"\bkontonummer", line, re.I)]
    bank = "Bankkonto" in bullet_names(mynd)
    print(f"1. Namnet: ordet kontonummer står med stor eller liten bokstav på {len(hits)} rader i docs/exempel/ och concepts/, "
          f"Bankkonto är {'en punkt' if bank else 'ingen punkt'} bland myndighetens informationsobjekt")
    fails["1"] += [f"kontonummer står kvar: {hit}" for hit in hits]
    if not bank:
        fails["1"].append("Bankkonto är ingen punkt under Informationsobjekt hos myndigheten")

    # 2. Listor och rapporter.
    wrong_points = [name for text in (mynd, brink) for name in bullet_names(text) if REPORTS.search(name) or name == "Personnummer"]
    wrong_sentences = [s for text in (mynd, brink) for s in sentences(text)
                       if (REPORTS.search(s) and re.search(r"objekt(et)?\b", s) and "inget informationsobjekt" not in s)
                       or re.search(r"objekt (som )?funktionen upprättar", s)
                       or (re.search(r"[Ff]örteckning", s) and "aggregerar" in s and "aggregerar ingenting" not in s)]
    print(f"2. Listor och rapporter: {len(wrong_points)} punkter bland informationsobjekten namnger en förteckning, en rapport "
          f"eller Personnummer, {len(wrong_sentences)} meningar kallar en förteckning eller en rapport för ett objekt")
    fails["2"] += [f"punkt bland informationsobjekten: {name}" for name in wrong_points]
    fails["2"] += [f"mening: {s}" for s in wrong_sentences]

    # 3. Delarna.
    parts = [f"{path}: {s}" for path, text in examples.items() for s in sentences(text)
             if re.search(r"\bi delar\b|känsligare än|klassas för sig", s)]
    parts += [f"{path}: klassordet står inte om ett helt informationsobjekt: {s}" for path, text in examples.items() for s in class_wrong(text)]
    tenant = next((line for line in bullets(brink) if line.startswith("- **Hyresgäst**")), "")
    reading = next((line for line in bullets(brink) if line.startswith("- **Mätvärde**")), "")
    tenant_ok = "Känslig som helhet." in tenant
    reading_ok = "per lägenhet" in reading and "byggnad" not in reading and "Känslig" in reading
    print(f"3. Delarna: {len(parts)} meningar klassar en del för sig, Hyresgäst är {'Känslig som helhet' if tenant_ok else 'inte Känslig som helhet'}, "
          f"Mätvärde är {'förbrukningen per lägenhet och Känslig' if reading_ok else 'inte förbrukningen per lägenhet och Känslig'}")
    fails["3"] += parts
    if not tenant_ok:
        fails["3"].append(f"Hyresgäst: {tenant}")
    if not reading_ok:
        fails["3"].append(f"Mätvärde: {reading}")

    # 4. Ärendets meningar.
    missing = [(path, what, wanted) for path, wanted, what in REQUIRED if examples[path].count(wanted) != 1]
    print(f"4. Ärendets meningar: {len(REQUIRED) - len(missing)} av {len(REQUIRED)} står en gång i sin exempelfil")
    fails["4"] += [f"{path}, {what}: står inte en gång: {wanted}" for path, what, wanted in missing]

    # 5. Begreppens exempel.
    ex = {cid: section((root / path).read_text(encoding="utf-8"), "Exempel") for cid, path in EXAMPLE_CONCEPTS.items()}
    names = {MYND: bullet_names(mynd), BRINK: bullet_names(brink)}
    all_names = names[MYND] + names[BRINK]
    unknown = sorted({f"{cid}: {word}" for cid, text in ex.items() for word in re.findall(r"\b[A-ZÅÄÖ]\w+(?:-\w+)*", text)
                      if not re.search(rf"\b{re.escape(word)}\b", both)})
    fails["5"] += [f"ordet står inte i någon exempelfil: {hit}" for hit in unknown]

    resource = ex["C-202"].split(";")
    resource_wrong = []
    for part, path in zip(resource, (MYND, BRINK)):
        claimed = items(part.split(" hos ")[0])
        resource_wrong += [f"C-202: {name} är ingen punkt i {path}" for name in claimed if name not in names[path]]
    if len(resource) != 2:
        resource_wrong.append("C-202: exemplet har inte en del per organisation")
    fails["5"] += resource_wrong

    owner_pairs, owner_wrong = 0, []
    for part in ex["C-167"].split(";"):
        owner, _, things = part.strip().rpartition(" för ")
        owner = owner.replace(" i bostadsbolaget", "")
        for thing in items(things):
            owner_pairs += 1
            if not owns(both, owner, thing):
                owner_wrong.append(f"C-167: ingen exempelfil säger att {owner} är informationsägare för {thing}")
    fails["5"] += owner_wrong

    areas = {m.group(1): named(all_names, m.group(2)) for m in re.finditer(r"\*{0,2}(\w+information)\*{0,2} rymmer ([^.]*)\.", both)}
    area_count, area_wrong = 0, []
    for m in re.finditer(r"\b([A-ZÅÄÖ]\w+information)(?: hos \w+)?(?:, med| rymmer) (.*?)(?= hör hemma|, där|, som|\.)", ex["C-198"]):
        area_count += 1
        claimed = named(all_names, m.group(2))
        if areas.get(m.group(1)) != claimed:
            area_wrong.append(f"C-198: {m.group(1)} har {sorted(claimed)}, exempelfilen har {sorted(areas.get(m.group(1), []))}")
    fails["5"] += area_wrong

    # Förmågan som varje område i Informationsområde (C-198) hör hemma i, jämförd med exempelfilen.
    homes = dict(re.findall(r"\*{0,2}(\w+information)\*{0,2} rymmer [^.]*\. Den hör hemma i (?:förmågan )?([^.]*)\.", both))
    home_count, home_wrong = 0, []
    for s in sentences(ex["C-198"]):
        m = re.match(r"([A-ZÅÄÖ]\w+information)\b.* hör hemma i (?:förmågan )?(.+?)\.$", s)
        if m:
            home_count += 1
            if homes.get(m.group(1)) != m.group(2):
                home_wrong.append(f"C-198: {m.group(1)} hör hemma i {m.group(2)}, exempelfilen säger {homes.get(m.group(1), 'ingenting')}")
    fails["5"] += home_wrong

    lists, lists_wrong = 0, []
    for cid in ("C-162", "C-166"):
        first = ex[cid].strip().split("\n")[0]
        for part in first.split(";"):
            things, _, org = part.strip(" .\n").partition(" hos ")
            path = ORGS.get(org)
            for item in items(things):
                lists += 1
                core = re.sub(r"^(rapporten|månadsuppföljningen av) ", "", item)
                if path is None:
                    lists_wrong.append(f"{cid}: {item} står hos \"{org}\", som inte är någon av de två exempelorganisationerna")
                    continue
                if is_object(examples[path], core):
                    lists_wrong.append(f"{cid}: {item} är ett informationsobjekt i {path}")
                if cid == "C-162" and not called_report(examples[path], core):
                    lists_wrong.append(f"{cid}: {path} kallar inte {item} för rapport, förteckning eller representation")
                if cid == "C-166" and core.lower() not in examples[path].lower():
                    lists_wrong.append(f"{cid}: {item} står inte i {path}")
    fails["5"] += lists_wrong

    # Löpande text i Informationstillgång (C-166): varje mening efter första stycket står ordagrant i en exempelfil.
    prose = [s for paragraph in ex["C-166"].strip().split("\n")[1:] for s in sentences(paragraph)]
    prose_wrong = [f"C-166: meningen står inte i någon exempelfil: {s}" for s in prose
                   if re.sub(r" hos (bostadsbolaget|myndigheten)\b", "", s) not in both]
    fails["5"] += prose_wrong
    print(f"5. Begreppens exempel: {len(unknown)} ord med stor bokstav saknas i exempelfilerna, {len(resource_wrong)} fel i Resursdata (C-202), "
          f"{owner_pairs - len(owner_wrong)} av {owner_pairs} par av ägare och objekt i Informationsägare (C-167) står i exempelfilerna, "
          f"{area_count - len(area_wrong)} av {area_count} områden i Informationsområde (C-198) har exempelfilens objekt, "
          f"{home_count - len(home_wrong)} av {home_count} områden i Informationsområde (C-198) hör hemma i den förmåga exempelfilen säger, "
          f"{lists - len(lists_wrong)} av {lists} förteckningar, rapporter och tillgångar i Sammanställning (C-162) och Informationstillgång (C-166) står i sin organisations exempelfil som det begreppet säger, "
          f"{len(prose) - len(prose_wrong)} av {len(prose)} meningar i den löpande texten i Informationstillgång (C-166) står ordagrant i en exempelfil")
    if area_count < 5 or owner_pairs < 3 or lists < 6 or len(prose) < 2 or home_count < 3:
        fails["5"].append("exemplen i begreppen gick inte att läsa: för få områden, förmågor, ägare, förteckningar eller meningar")

    # 6. Paret i har åtkomst till (C-101).
    c101 = (root / C101).read_text(encoding="utf-8")
    person = [f"concepts/{p.name}" for p, text in concepts.items() if re.search(r"\bPersonnummer\b", text)]
    pair = re.search(r"åtkomst till (\w+), som (\w+) aggregerar", c101)
    pair_text = f"{pair.group(2)} aggregerar {pair.group(1)}" if pair else "inget par"
    pair_ok = bool(pair) and pair_text in both and pair.group(1) in all_names and pair.group(2) in all_names
    print(f"6. Paret i har åtkomst till (C-101): Personnummer med stor bokstav står i {len(person)} begrepp, paret är \"{pair_text}\" "
          f"och står {'i en exempelfil' if pair_ok else 'INTE i någon exempelfil'}")
    fails["6"] += [f"Personnummer står i {name}" for name in person]
    if not pair_ok:
        fails["6"].append(f"paret \"{pair_text}\" står inte i någon exempelfil som två informationsobjekt")
    return fails


def report(fails: dict[str, list[str]]) -> int:
    total = sum(len(v) for v in fails.values())
    for number, found in fails.items():
        for line in found:
            print(f"   [{number}] {line}")
    if total:
        print(f"\nFALLER: {total} fel, i kontroll {', '.join(n for n, v in fails.items() if v)}")
        return 1
    print("\nHÅLLER: ordet kontonummer står inte kvar med stor eller liten bokstav, ingen förteckning eller rapport är ett informationsobjekt, ingen del klassas för sig, "
          "ärendets meningar står i exempelfilerna, och begreppens exempel stämmer med dem.")
    return 0


def copies(root: pathlib.Path) -> int:
    wrong = 0
    with tempfile.TemporaryDirectory() as tmp:
        for number, (name, path, old, new, expected) in enumerate(COPIES, 1):
            copy = pathlib.Path(tmp) / f"kopia-{number}"
            shutil.copytree(root / "concepts", copy / "concepts")
            shutil.copytree(root / "docs/exempel", copy / "docs/exempel")
            text = (copy / path).read_text(encoding="utf-8")
            if text.count(old) != 1:
                print(f"\nKopia {number}: {name}\n   GICK INTE ATT GÖRA: texten som ska bytas står {text.count(old)} gånger i {path}")
                wrong += 1
                continue
            (copy / path).write_text(text.replace(old, new), encoding="utf-8")
            print(f"\nKopia {number}: {name} ({path})")
            fails = check(copy)
            fell = [n for n, v in fails.items() if v]
            for number_ in expected.split(", "):
                for line in fails[number_][:2]:
                    print(f"   [{number_}] {line}")
            print(f"   föll i kontroll {', '.join(fell) if fell else 'ingen'}, ska falla i kontroll {expected}")
            if ", ".join(fell) != expected:
                wrong += 1
    if wrong:
        print(f"\nFALLER: {wrong} av {len(COPIES)} felaktiga kopior föll inte i just sin kontroll")
        return 1
    print(f"\nHÅLLER: provet faller på alla {len(COPIES)} felaktiga kopior, var och en i den kontroll som kopian gäller")
    return 0


if __name__ == "__main__":
    args = sys.argv[1:]
    if "--kopior" in args:
        args.remove("--kopior")
        sys.exit(copies(pathlib.Path(args[0] if args else ".")))
    sys.exit(report(check(pathlib.Path(args[0] if args else "."))))
