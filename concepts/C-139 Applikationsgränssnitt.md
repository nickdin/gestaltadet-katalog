---
id: C-139
term: Applikationsgränssnitt
terms:
  - term: Applikationsgränssnitt
    language: sv
    source: catalogue
definition: "gränssnitt där en applikation gör sina tjänster tillgängliga"
kind: element-type
generic: "[[C-076 Gränssnitt]]"
---
# C-139 Applikationsgränssnitt

**Definition:** gränssnitt där en applikation gör sina tjänster tillgängliga

## Anmärkning

En applikation ([[C-071 Applikation]]) består av ([[C-062 består av]]) sina gränssnitt, och varje gränssnitt hör till exakt en applikation. Anta att Föreningsregistret hos Myndigheten för föreningsstöd har ett API för andra system och en sökbild för handläggare. Avvecklar myndigheten Föreningsregistret försvinner båda.

En applikationstjänst ([[C-128 Applikationstjänst]]) nås genom ([[C-230 nås genom]]) de gränssnitt där den finns. Slå upp förening nås genom både API:et och sökbilden.

Den som använder ([[C-095 använder]]) tjänsten får också använda ett av gränssnitten, men bara när tjänsten har flera. Ärendesystemet använder Slå upp förening och API:et. Handläggningen Pröva en ansökan använder Slå upp förening och sökbilden. Vill myndigheten stänga API:et visar lagret att Ärendesystemet drabbas. Har tjänsten ett enda gränssnitt följer vägen av tjänsten och ritas inte.

Är ingen applikationstjänst namngiven ritas användningen mot applikationen, aldrig mot gränssnittet. Fastighetssystemet hos Brinkstadsbostäder använder Ekonomisystemet, inte Ekonomisystemets API.

Gränssnittet är frivilligt att rita. Den som inte behöver det ritar bara applikationen och tjänsten.

## Motsvarigheter

Motsvarar ArchiMates Application Interface.

Motsvarar Interface och Port i Unified Modeling Language (UML) när en komponent ger dem: kontraktet som ritas som klubban, och punkten det sitter på; operationerna är de tjänster gränssnittet gör tillgängliga. En tjänst som är ett eget element nås genom ([[C-230 nås genom]]) gränssnittet, och de övriga är text.
