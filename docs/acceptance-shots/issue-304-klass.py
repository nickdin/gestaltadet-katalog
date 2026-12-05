#!/usr/bin/env python3
"""Prov för ärende #304: meningarna om klassen, nivån och sekretessen i concepts/ jämförs med en förväntad text.

Körs från lagrets rot, eller med lagrets rot som argument:

    python3 docs/acceptance-shots/issue-304-klass.py [rot]

Provet rättar provet för #289, `issue-289-klass.py`. Det provet letade efter de gamla
formuleringarna av felet och undantog varje mening med "inte" eller "aldrig". En ny
formulering av samma fel gick därför igenom.

Det här provet letar inte efter fel formuleringar. Det läser ut varje mening som
handlar om saken och kräver att meningen står ord för ord i listan EXPECTED nedan.
En mening handlar om saken när den innehåller något av orden i TOPICS. Ingen mening
undantas för att den innehåller "inte" eller "aldrig".

Provet läser två saker och slutar med slutkod 1 och raden FALLER om någon är fel:

1. Meningarna om att bryta ut, om sekretessen och om personnumret, i alla filer i
   concepts/. Varje sådan mening ska stå i EXPECTED för sitt begrepp, och varje mening
   i EXPECTED ska stå i begreppet.
2. Meningarna om klassen, raden och rutan i de nio begrepp som #289 ändrade. Samma krav.

Ett undantag finns, och det är utskrivet i KNOWN_WRONG: har åtkomst till (C-101) säger
kvar att Företrädare aggregerar Personnummer. Den meningen hör till #292.

Provet har en gräns. En mening som säger emot regeln utan att använda något av orden
i TOPICS går igenom.
"""
import collections
import pathlib
import re
import sys

ROOT = pathlib.Path(sys.argv[1] if len(sys.argv) > 1 else ".")
CONCEPTS = ROOT / "concepts"

# De nio begrepp som #289 ändrade anmärkningen i.
NINE = ("C-060", "C-085", "C-161", "C-162", "C-166", "C-168", "C-197", "C-199", "C-203")

BREAK_OUT = "att bryta ut, sekretessen och personnumret"
CLASS = "klassen, raden och rutan"

# Orden som gör att en mening handlar om saken: gruppen, vad orden gäller, mönstret
# och om mönstret gäller alla begrepp eller bara de nio.
TOPICS = (
    (BREAK_OUT, "något klassas, ägs eller regleras för sig",
     re.compile(r"\b(klass\w*|regler\w*|ägs)\b.*\bför sig\b|\bför sig\b.*\b(klass\w*|regler\w*|ägs)\b", re.I), "alla"),
    (BREAK_OUT, "något bryts ut", re.compile(r"\bbryt\w* ut\b|\butbrut\w*", re.I), "alla"),
    (BREAK_OUT, "ett eget objekt", re.compile(r"\beg(et|na) (informations)?objekt", re.I), "alla"),
    (BREAK_OUT, "golvet", re.compile(r"\bgolv", re.I), "alla"),
    (BREAK_OUT, "sekretessen", re.compile(r"sekretess", re.I), "alla"),
    (BREAK_OUT, "paragrafen", re.compile(r"paragraf", re.I), "alla"),
    (BREAK_OUT, "personnumret", re.compile(r"personnum", re.I), "alla"),
    (BREAK_OUT, "hur nivån väljs", re.compile(r"\bnivån väljs\b", re.I), "alla"),
    (CLASS, "var klassen sätts", re.compile(r"\bklassas\b|\bsätt\w* (klassen|nivån)\b|\bklassen (sätts|gäller)\b|\bklassen hos\b", re.I), "nio"),
    (CLASS, "raden i klassningsförteckningen", re.compile(r"\b(egen|högre|lägre) rad\b|\braden\b", re.I), "nio"),
    (CLASS, "det som höjer klassen", re.compile(r"\bhöjer\b", re.I), "nio"),
    (CLASS, "rutan", re.compile(r"\brutan?\b", re.I), "nio"),
    (CLASS, "värdena som informationsobjekt", re.compile(r"\bvars förekomster\b|\bfår ett informationsobjekt\b", re.I), "nio"),
)

# Meningar som är kända som fel och hör till ett annat ärende. De räknas inte.
KNOWN_WRONG = {
    "C-101": (
        "Åtkomst till Företrädare ger ingen åtkomst till Personnummer, som Företrädare aggregerar, "
        "så en ritad åtkomst till Personnummer är inte överflödig.",
    ),
}


def plain(text: str) -> str:
    """Texten utan länkarna inom parentes, så att samma mening känns igen med och utan länk."""
    return re.sub(r" \(\[\[[^\]]*\]\]\)", "", text)


def sentences(text: str) -> list[str]:
    """Meningarna i filens text under front matter. En punkt efter "kap" slutar ingen mening."""
    body = text.split("\n---\n", 1)[1] if text.startswith("---\n") else text
    return [s.strip() for s in re.split(r"(?<=[.?!])(?<! kap\.)\s+|\n+", plain(body)) if s.strip()]


def group_of(concept_id: str, sentence: str) -> str | None:
    """Gruppen för den första ordgrupp i TOPICS som meningen träffar, eller None."""
    for group, _about, pattern, scope in TOPICS:
        if scope == "nio" and concept_id not in NINE:
            continue
        if pattern.search(sentence):
            return group
    return None


def read(root: pathlib.Path) -> dict[str, list[tuple[str, str]]]:
    """Per begrepp: varje mening om saken, med sin grupp, i den ordning de står."""
    found: dict[str, list[tuple[str, str]]] = {}
    for path in sorted(root.glob("*.md")):
        concept_id = path.name.split(" ", 1)[0]
        for sentence in sentences(path.read_text(encoding="utf-8")):
            if sentence in KNOWN_WRONG.get(concept_id, ()):
                continue
            group = group_of(concept_id, sentence)
            if group:
                found.setdefault(concept_id, []).append((group, sentence))
    return found


# Den förväntade texten: per begrepp varje mening om saken, ord för ord och utan länkarna inom parentes.
EXPECTED = {
    # Lösning
    "C-055": (
        "Delning: det flera använder, och som har eget ändamål och egna användare, bryts ut som egen lösning med egen ägare.",
    ),
    # Informationsobjekt
    "C-060": (
        "Uppgifterna ritas inuti rutan, inte som egna element, och varje uppgift som ritas har sitt begrepp i katalogen, som objektet självt.",
        "Nivån väljs efter vad verksamheten behöver hålla reda på och hur den hanterar informationen.",
        "Att något klassas eller regleras för sig är aldrig ensamt ett skäl att bryta ut det.",
        "Personnumret hos Myndigheten för föreningsstöd regleras för sig och är ändå en uppgift i Företrädare.",
        "Informationsägaren sätter klassen på informationsobjektet, inte på uppgiften eller lagringsytan, och klassen gäller alla förekomster, var de än ligger.",
        "Lagret ritar typer, och informationsägaren sätter klassen på typen.",
        "Informationsägaren sätter nivån så att den håller för de utsatta rollerna.",
        "Utsatt roll är då ett eget informationsobjekt som specialiserar Yrkesroll.",
        "Skälet är att bolaget hanterar de rollerna för sig, inte att de klassas för sig.",
        "En uppgift blir aldrig ett eget element för att den ska kunna klassas.",
        "En representation har klassen hos de informationsobjekt den visar, den högsta av dem.",
        "Den får en egen rad i klassningsförteckningen när den visar mindre eller mer än objekten gör.",
        "Rapporten Förbrukning per byggnad visar bara summor och får en egen rad, öppen.",
        "Linjechefen för enheten som tar fram representationen beslutar raden.",
        "Mängden ensam höjer aldrig klassen.",
        "En lista får en högre rad bara när den visar något som ingen enskild förekomst visar och som inte är modellerat.",
        "Sekretessparagrafen står i organisationens förteckning utanför lagret.",
        "Sekretessparagrafen står alltså inte i informationsobjektets beskrivning.",
    ),
    # Representation
    "C-085": (
        "En representation får en egen rad i informationshanteringsplanen när den har ett nytt syfte i ett annat beteende: tabellen med ansökningar i ett datalager, och också ansökningsblanketten som tillsynen lägger i ett tillsynsärende.",
        "Utan nytt syfte är representationen en kopia, och raden för den första representationen säger vad som gäller för den.",
        "Klassen sätts på informationsobjektet och gäller alla förekomster, var de än ligger.",
        "En representation har klassen hos de informationsobjekt den visar, den högsta av dem.",
        "Den får en egen rad i klassningsförteckningen när den visar mindre eller mer än objekten gör.",
        "Rapporten Förbrukning per byggnad visar bara summor och får en egen rad, öppen.",
        "Linjechefen för enheten som tar fram representationen beslutar raden.",
        "Mängden ensam höjer aldrig klassen.",
        "En lista får en högre rad bara när den visar något som ingen enskild förekomst visar och som inte är modellerat.",
        "Sekretessparagrafen står i organisationens förteckning utanför lagret.",
        "Sekretessparagrafen står alltså inte i representationens beskrivning.",
        "Informationsägaren sätter nivån på objektet, men den som håller dokumentet ser inte objektet.",
    ),
    # flödar till
    "C-097": (
        "Relationen går från det avsändande elementet till mottagaren, och det som går står i relationens beskrivning: ett meddelande, en signal, en överlämning utan eget objekt.",
    ),
    # Uppgift
    "C-161": (
        "Den registreras inte som eget element och ritas inte som egen ruta.",
        "Den står i informationsobjektets lista över uppgifter och ritas inuti dess ruta, som attributen i en entitetstyp.",
        "Raden i listan pekar på begreppet, kötid i Bostadssökande på begreppet Kötid, och det som återanvänds mellan två informationsobjekt är begreppet, definitionen, inget element.",
        "Att en uppgift klassas eller regleras för sig är aldrig ensamt ett skäl att bryta ut den till ett eget informationsobjekt.",
        "Personnumret hos Myndigheten för föreningsstöd är en uppgift i Företrädare.",
        "Uppgift är förvaltningens och lagens ord, det personuppgiften, sekretessen och uppgiftsskyldigheten gäller, och därför det föredragna.",
        "Offentlighets- och sekretesslagen fäster sekretessen på uppgiften, ofta i ett sammanhang, \"i ärende om bidrag, för uppgift om enskilds personliga förhållanden\".",
        "En uppgift som omfattas av sekretess är ändå en vanlig uppgift i sitt informationsobjekt.",
        "Sekretessparagrafen står i organisationens förteckning utanför lagret.",
        "Sekretessen följer uppgiften vart den tar vägen och gäller inte handlingen; sekretessmarkeringen på handlingen är representationens märkning.",
        "En uppgift klassas inte för sig.",
        "Klassen sätts på informationsobjektet och gäller alla förekomster, var de än ligger.",
        "En representation har klassen hos de informationsobjekt den visar, den högsta av dem.",
        "Den får en egen rad i klassningsförteckningen när den visar mindre eller mer än objekten gör.",
        "Den får raden öppen, fast Mätvärde är känslig.",
    ),
    # Sammanställning
    "C-162": (
        "Den nya sammanställningen har klassen hos de informationsobjekt den visar, den högsta av dem.",
        "Klassen sätts på informationsobjektet och gäller alla förekomster, var de än ligger.",
        "En representation har klassen hos de informationsobjekt den visar, den högsta av dem.",
        "Den får en egen rad i klassningsförteckningen när den visar mindre eller mer än objekten gör.",
        "Linjechefen för enheten som tar fram sammanställningen beslutar raden.",
        "Mängden ensam höjer aldrig klassen.",
        "Den har samma konfidentialitet som Företrädare och får ingen egen rad.",
        "Att uppgifterna är många höjer i stället kravet på lagringsytan där förteckningen ligger.",
        "En lägre rad får sammanställningen när den visar mindre än objekten.",
        "Rapporten Förbrukning per byggnad visar bara summor och får en egen rad, öppen.",
        "En lista får en högre rad bara när den visar något som ingen enskild förekomst visar och som inte är modellerat.",
        "Förteckningen har därför klassen hos Utsatt roll.",
        "Källornas klass är ingång till deras klass, som sätts för sig.",
    ),
    # Informationstillgång
    "C-166": (
        "En myndighets riktlinje för informationsklassning använder ofta ordet för allt som ska klassas och skyddas: information, program, tjänster, fysiska tillgångar, människor med deras kompetens, och immateriella tillgångar som rykte.",
        "Klassen sätts på informationsobjektet och gäller alla förekomster, var de än ligger.",
        "En representation har klassen hos de informationsobjekt den visar, den högsta av dem.",
        "Den får en egen rad i klassningsförteckningen när den visar mindre eller mer än objekten gör.",
        "Linjechefen för enheten som tar fram representationen beslutar raden.",
        "Mängden ensam höjer aldrig klassen.",
        "Den har samma konfidentialitet som Företrädare och får ingen egen rad.",
        "En lista får en högre rad bara när den visar något som ingen enskild förekomst visar och som inte är modellerat.",
        "En lägre rad får representationen när den visar mindre än objekten.",
        "Rapporten Förbrukning per byggnad visar bara summor och får en egen rad, öppen.",
        "Objektet får sin nivå genom en egen rad eller genom områdets rad.",
        "Representationen får en egen rad bara när den visar mindre eller mer än objekten gör.",
        "Sekretessparagrafen står i organisationens förteckning utanför lagret.",
    ),
    # Informationsägare
    "C-167": (
        "Den tredje är det beteendet självt skapar, som är ett eget objekt med egen klass.",
    ),
    # Behandling
    "C-168": (
        "Behandlingen \"samla in företrädarens personnummer\" läses ur beteendets åtkomst till Företrädare, där personnumret är en uppgift.",
        "En representation har klassen hos de informationsobjekt den visar, den högsta av dem.",
        "Den får en egen rad i klassningsförteckningen när den visar mindre eller mer än objekten gör.",
        "Klassen sätts på informationsobjektet och gäller alla förekomster, var de än ligger.",
    ),
    # Värdemängd
    "C-197": (
        "Värdemängden ritas aldrig som ruta.",
        "Referensdata är informationsobjektet vars förekomster är värdena, som Stödform hos Myndigheten för föreningsstöd.",
        "Rutan som ritas är då informationsobjektet Stödform, inte värdemängden.",
        "Värdena får ett informationsobjekt när verksamheten behöver hålla reda på dem och hanterar dem för sig: Stödform har namn, villkor och giltighetstid.",
    ),
    # Allmän handling
    "C-199": (
        "Sekretessen gäller uppgiften, inte handlingen; sekretessmarkeringen på handlingen är representationens märkning.",
        "Sekretessparagrafen står i organisationens förteckning utanför lagret.",
        "Ett kommunalt bostadsbolag omfattas av offentlighetsprincipen som en myndighet (offentlighets- och sekretesslagen 2 kap. 3 §).",
    ),
    # Referensdata
    "C-203": (
        "**Definition:** informationsobjekt vars förekomster är fastställda standardvärden som andra objekts uppgifter hänvisar till",
        "Referensdata är informationsobjektet vars förekomster är värdena, som Stödform hos Myndigheten för föreningsstöd.",
        "Värdemängden ritas aldrig som ruta.",
        "Rutan som ritas är informationsobjektet Stödform.",
        "Värdena får ett informationsobjekt efter samma regel som all annan information.",
        "Nivån väljs efter vad verksamheten behöver hålla reda på och hur den hanterar informationen.",
        "Informationsarkitektens bidrag är fastställda standardförekomster och bred användning: ett informationsobjekt vars förekomster ger alla tillåtna värden i en värdemängd, och som andra objekts uppgifter hänvisar till.",
    ),
}

files = sorted(CONCEPTS.glob("*.md"))
found = read(CONCEPTS)
faults: list[str] = []
counts = {BREAK_OUT: [0, 0, 0], CLASS: [0, 0, 0]}  # lästa, oväntade, saknade

for concept_id in sorted(set(found) | set(EXPECTED)):
    have = collections.Counter(found.get(concept_id, []))
    want = collections.Counter(
        (group_of(concept_id, sentence), sentence) for sentence in EXPECTED.get(concept_id, ())
    )
    for (group, sentence), times in sorted(have.items(), key=str):
        counts[group][0] += times
        extra = times - want.get((group, sentence), 0)
        if extra > 0:
            counts[group][1] += extra
            faults.append(f"{concept_id}: oväntad mening om {group}: {sentence}")
    for (group, sentence), times in sorted(want.items(), key=str):
        if group is None:
            faults.append(f"{concept_id}: EXPECTED bär en mening som inget ord i TOPICS träffar: {sentence}")
            continue
        missing = times - have.get((group, sentence), 0)
        if missing > 0:
            counts[group][2] += missing
            faults.append(f"{concept_id}: saknad mening om {group}: {sentence}")

for number, (group, where) in enumerate(
    ((BREAK_OUT, f"alla {len(files)} filer i concepts/"), (CLASS, f"de {len(NINE)} begreppen")), start=1
):
    read_count, unexpected, missing = counts[group]
    print(f"{number}. Meningar om {group} i {where}: {read_count} lästa, {unexpected} oväntade, {missing} saknade")

if faults:
    print("FALLER:")
    for fault in faults:
        print(f"- {fault}")
    sys.exit(1)
print("GÅR IGENOM")
