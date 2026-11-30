"""issue-175-begrepp.py: prov för ärende #175, kört från lagrets rot.

Rutan: "Sidan finns på gestaltadet.se och länkar till varje begrepp den använder."
Provet gäller den andra halvan: sidan Informationskartläggning länkar varje begrepp som den använder.

Kör: python3 docs/acceptance-shots/issue-175-begrepp.py [rot]
Utan argument läser provet lagret som skriptet ligger i. Med en mapp som argument läser det den mappens
concepts/ och docs/informationskartlaggning.md, så att samma skript kan köras mot en kopia.

Provet läser varje term ur concepts/: raden term och varje rad term under terms i filens huvud.
Sedan läser det sidans källtext och letar efter varje term utanför länkarna.
Ett begrepp vars term står på sidan utanför en länk ska ha minst en länk på sidan. Annars faller provet (slutkod 1).

Så räknar provet:

- En term står på sidan när den står som ett helt ord, med stor eller liten bokstav. Ordet får ha en böjningsändelse:
  processägaren räknas som Processägare och lagringsytorna som Lagringsyta.
- En term inuti ett längre ord räknas inte. Riskindikator är inte Risk, och behandlingsändamålet är inte Behandling.
  Ett sammansatt ord är ett annat ord än sina delar.
- En rubrik är text på sidan. En term i en rubrik räknas, och länken får stå var som helst på sidan.
- En länk räknas inte som text, varken adressen eller orden som läsaren ser. Det gäller länkar till begrepp,
  länkar till beslut och bilder. Ordet beslut i länken "beslut 55" är alltså inget bruk av en term.
- Ett begrepp räknas som länkat när sidan har minst en länk till det. Sidan länkar ett begrepp första gången
  det nämns och skriver sedan ordet utan länk. Provet kräver därför inte en länk vid varje träff.
  Har ett begrepp två länkar faller provet först när båda är borta.
- Länkar sidan ett ord till ett begrepp har sidan sagt vad ordet betyder där. Sidan länkar ordet process till
  Verksamhetsprocess (C-130). Ordet process räknas då inte som Process (C-070).
- Listan EVERYDAY_WORDS räknar upp de termer som sidan i dag använder som vanliga ord och inte som begrepp,
  till exempel verbet vara, som också är termen för Vara (C-191). Provet skriver ut listan vid varje körning.
  Ett ord som inte står i listan fäller provet. Listan är provets egen läsning av sidan den 30 november 2026.
  Den som anser att sidan använder ett av orden som begrepp tar bort ordet ur listan och länkar begreppet på sidan.

- Listan PAGE_WORDS räknar upp de kortord som sidan använder för ett begrepp och som inte är en term i katalogen.
  Sidan skriver beteende för Verksamhetsbeteende (C-157). Provet räknar kortordet som en term för begreppet.
  Utan listan skulle provet hålla när länken till Verksamhetsbeteende (C-157) tas bort.

Provet faller också när en begreppslänk på sidan leder till ett begrepp som inte finns i concepts/,
och när ett ord i EVERYDAY_WORDS inte längre är en term för det begrepp som listan anger.
"""
import re
import sys
from collections import Counter
from pathlib import Path

HERE = Path(__file__).resolve().parent
PAGE = 'docs/informationskartlaggning.md'

# Termer som sidan använder som vanliga ord: termen med små bokstäver, och begreppets id.
EVERYDAY_WORDS = {
    'verksamhet': 'C-007',        # "hur en verksamhet hanterar sin information": organisationens arbete i allmänhet
    'härleds ur': 'C-064',        # "återställningstiden, som härleds ur kontinuitetskravet": verbet, inte relationen
    'beskriver': 'C-065',         # "de beskriver vad de gör": verbet, inte relationen
    'enhet': 'C-080',             # "enhetens grupprum": kortform för Analysenheten i exemplet
    'använder': 'C-095',          # "en fil som ingen längre använder": verbet, inte relationen
    'har åtkomst till': 'C-101',  # "Ta fram statistik har åtkomst till datalagret": sidan säger vad kartan visar
    'resurs': 'C-122',            # "beteendet och alla dess resurser: personal, lokaler"
    'behov': 'C-146',             # "information med behov av utökat skydd": föreskriftens ord
    'uppdrag': 'C-149',           # "det är inte deras uppdrag"
    'uppgift': 'C-161',           # "koppla ihop till en ny uppgift": en upplysning, inte en arbetsuppgift
    'vara': 'C-191',              # "måste vara i bruk igen": verbet
    'hjälp': 'C-194',             # "följdfrågor som hjälper": verbet
    'svar': 'C-194',              # "myndigheten har inget svar"
    'chef': 'C-207',              # "Chefen för Analysenheten": en roll i exemplet
    'ansvar': 'C-209',            # "lägger ansvaret för dem på den personuppgiftsansvarige": lagens ord
}

# Kortord som sidan använder för ett begrepp och som inte är en term i katalogen: begreppets id, och kortorden.
PAGE_WORDS = {
    'C-157': ['beteende'],  # "Ett varv gäller ett beteende": sidan länkar ordet till Verksamhetsbeteende (C-157)
}

ENDING = r'(?:n|en|et|t|ar|er|or|r|na|arna|erna|orna|ena|a)?s?'
CONCEPT_LINK = re.compile(r'(?<!!)\[\[(C-\d+)([^\]|]*)(?:\|([^\]]*))?\]\]')
ANY_LINK = re.compile(r'!?\[\[[^\]]*\]\]|!?\[[^\]]*\]\([^)]*\)')
HEAD_LINE = re.compile(r'\s*(?:- )?(id|term):\s*(.*)$')


def word_pattern(word):
    """Ett ord i en term, med de ändelser ordet kan ha i löpande text."""
    forms = [re.escape(word) + ENDING]
    if len(word) > 2 and word[-1] == 'a':
        forms.append(re.escape(word[:-1]) + r'(?:or|orna)s?')
    if len(word) > 2 and word[-1] == 'e':
        forms.append(re.escape(word[:-1]) + r'(?:ar|arna)s?')
    return '(?:' + '|'.join(forms) + ')'


def term_pattern(term):
    """Termen som hela ord: varken bokstav, siffra eller bindestreck får stå direkt före eller efter."""
    words = r'\s+'.join(word_pattern(word) for word in term.split())
    return re.compile(r'(?<![\w-])' + words + r'(?![\w-])', re.IGNORECASE)


def read_concepts(folder):
    """Ger {id: (filens namn utan .md, termerna)} för varje begrepp i mappen."""
    concepts = {}
    for path in sorted(folder.glob('C-*.md')):
        lines = path.read_text(encoding='utf-8').splitlines()
        if not lines or lines[0] != '---' or '---' not in lines[1:]:
            raise SystemExit(f'FALLER: {path.name} börjar inte med ett huvud mellan två rader ---')
        concept_id, terms = None, []
        for line in lines[1:lines.index('---', 1)]:
            found = HEAD_LINE.match(line)
            if not found:
                continue
            value = found.group(2).strip()
            if len(value) >= 2 and value[0] == value[-1] and value[0] in '"\'':
                value = value[1:-1]
            if found.group(1) == 'id':
                concept_id = value
            elif value and value not in terms:
                terms.append(value)
        if not concept_id or not terms:
            raise SystemExit(f'FALLER: {path.name} saknar id eller term i huvudet')
        concepts[concept_id] = (path.stem, terms)
    return concepts


def name(concepts, concept_id):
    """Begreppet som det skrivs i text: termen och id:t, "Team (C-123)"."""
    return f'{concepts[concept_id][0].split(" ", 1)[1]} ({concept_id})'


def main():
    root = Path(sys.argv[1]).resolve() if len(sys.argv) > 1 else HERE.parents[1]
    concepts = read_concepts(root / 'concepts')
    catalogue_terms = sum(len(terms) for _, terms in concepts.values())
    for concept_id, words in PAGE_WORDS.items():
        if concept_id not in concepts:
            raise SystemExit(f'FALLER: {concept_id} i PAGE_WORDS finns inte i concepts/')
        concepts[concept_id][1].extend(word for word in words if word not in concepts[concept_id][1])
    page = (root / PAGE).read_text(encoding='utf-8')
    failures = []

    links = CONCEPT_LINK.findall(page)
    linked = Counter(concept_id for concept_id, _, _ in links)
    text = ANY_LINK.sub('\n', page)
    print(f'Begrepp i concepts/: {len(concepts)}, med {catalogue_terms} termer')
    print(f'Kortord ur listan PAGE_WORDS: {sum(len(words) for words in PAGE_WORDS.values())}')
    print(f'Begreppslänkar på sidan {PAGE}: {len(links)}, till {len(linked)} begrepp')

    for concept_id, rest, _ in links:
        if concept_id not in concepts or concepts[concept_id][0] != concept_id + rest:
            failures.append(f'länken [[{concept_id}{rest}]] leder till ett begrepp som inte finns i concepts/')
    for word, concept_id in EVERYDAY_WORDS.items():
        if concept_id not in concepts or word not in [term.lower() for term in concepts[concept_id][1]]:
            failures.append(f'ordet {word} i EVERYDAY_WORDS är ingen term för {concept_id}')

    used_and_linked, given_by_link, everyday, missing = [], [], [], []
    for concept_id, (_, terms) in concepts.items():
        for term in terms:
            pattern = term_pattern(term)
            hits = len(pattern.findall(text))
            if not hits:
                continue
            if linked[concept_id]:
                used_and_linked.append(f'- {term} ({concept_id}): antal utanför länk {hits}, antal länkar {linked[concept_id]}')
                continue
            meaning = [other for other, _, shown in links if other != concept_id and pattern.fullmatch(shown.strip())]
            if meaning:
                given_by_link.append(
                    f'- {term.lower()}: antal {hits}, sidan länkar ordet till {name(concepts, meaning[0])}, '
                    f'och det räknas inte som {name(concepts, concept_id)}'
                )
            elif EVERYDAY_WORDS.get(term.lower()) == concept_id:
                everyday.append(f'- {term.lower()}: antal {hits}, räknas inte som {name(concepts, concept_id)}')
            else:
                missing.append(f'- {term} står på sidan utanför länk, antal {hits}, och sidan har ingen länk till {name(concepts, concept_id)}')

    print(f'Termer utanför länk vars begrepp sidan länkar: {len(used_and_linked)}')
    print('\n'.join(used_and_linked))
    print(f'Ord som en länk på sidan har gett en annan betydelse: {len(given_by_link)}')
    print('\n'.join(given_by_link))
    print(f'Ord ur listan EVERYDAY_WORDS som står på sidan: {len(everyday)}')
    print('\n'.join(everyday))
    print(f'Termer utanför länk vars begrepp sidan inte länkar: {len(missing)}')
    if missing:
        print('\n'.join(missing))
        failures.append('sidan använder begrepp som den inte länkar')

    if failures:
        print('FALLER: ' + '; '.join(failures))
        return 1
    print('HÅLLER: sidan länkar varje begrepp vars term står på sidan utanför en länk.')
    return 0


if __name__ == '__main__':
    sys.exit(main())
