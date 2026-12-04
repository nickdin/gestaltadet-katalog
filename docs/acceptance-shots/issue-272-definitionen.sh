#!/bin/sh
# Prov för #272: definitionen av Produkt (C-014) står utan slutledet på båda ställena i filen.
# Användning: issue-272-definitionen.sh <fil med C-014 Produkt.md>
want='varaktigt erbjudande av tjänster och/eller varor som levereras som en helhet till en mottagare'
front=$(grep -m1 '^definition:' "$1" | sed 's/^definition: *//; s/^"//; s/"$//')
head=$(grep -m1 '^\*\*Definition:\*\*' "$1" | sed 's/^\*\*Definition:\*\* *//')
fail=0
[ "$front" = "$want" ] || { echo "FALLER: fältet definition lyder: $front"; fail=1; }
[ "$head" = "$want" ] || { echo "FALLER: raden Definition lyder: $head"; fail=1; }
[ $fail -eq 0 ] && echo "GÅR IGENOM: båda raderna lyder: $want"
exit $fail
