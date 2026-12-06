# Köra om äldre prov

Lagret har inget kommando som kör om alla prov under `docs/acceptance-shots/`. Ett prov är ett daterat utfall: det visar vad som gällde när ärendet stängdes.

## Varför det inte görs

Många prov låser ordalydelser, celler i en ritning eller en jämförelse med en bestämd commit. De faller därför när ett senare ärende ändrar katalogen som beställt. Provet för #205 kräver till exempel orden "beslut 68" i Representation (C-085), och #260 strök varje hänvisning till ett beslut.

Den 6 december 2026 kördes alla 89 skript (`.py` och `.sh`) på `4370243`. 47 höll, 34 föll och 8 var hjälpskript som inte prövar något. De sju fynd som låg bakom förslaget gällde alla prov som blivit inaktuella, inte fel i katalogen.

Ett kommando som kör alla prov skulle behöva en lista över ersatta prov. Listan skulle börja med ungefär 34 prov och växa när en text eller ritning som ett prov låser ändras.

Ett äldre prov körs om när ett ärendes ruta namnger det. Regeln står i `CLAUDE.md` § Kontroll.

## Tidigare förslag

- #339: Äldre prov körs inte när ett senare ärende ändrar det de läser
- #323: Två äldre ritningsprov faller på ritningen Bidragsprövning förmåga och lösning sedan rutan heter Beloppsuträkningen, Lösning (C-055)
