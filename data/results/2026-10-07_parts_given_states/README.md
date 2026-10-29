# 2026-10-07 parts_given_states

```toml
jmeno = "parts_given_states"
datum = 2026-10-07
datum_zdroj = "git: commit 66c65098, který přidal nejstarší soubor"
rodina = ""
co = "Který stav říká něco o začátku a o koncovce slova?"
otazka = "Which state tells of the start and of the ending of a word, beyond the word itself?"
mira = "A part of the word (its start, or its ending; word_parts) is guessed on lines not learned from (every other line, both ways) as the commonest one seen in the learned lines with that rest of the word in that state; where that was not seen, with that rest; where the rest was not seen, the commonest at all. The share guessed right, next to the same share when the parts are dealt anew among the words with the same rest (DEALS times): what the state seems to add by the thinness of the counts alone. The difference is what the state tells. It is not a gain of the guess: with a state of many values (the page) the guess is no better than by the rest alone, and the number says that the state carries…"
nula = "nezapsáno"
kontrola = "nezapsáno"
skript = "scripts/archive/analysis/parts_given_states.py"
skripty = ["scripts/archive/analysis/parts_given_states.py"]
commit = "66c65098"
verdikt = ""
vysledek = "O začátku slova říká něco předchozí slovo (ruce 2 a 3 +7,2 bodu, při držené stránce +5,3), o koncovce stránka (+3,9 až +4,5); u začátku dělá rozdíl mezi stránkami hlavně ruka a oddíl (ruka sama +2,2). První znak řádku (−0,5 až +0,6) a místo v řádku u rukou 2 a 3 neříkají nic; u ruky 1 má první znak řádku u začátků slabou stopu +0,5 až +1,1 i při držené stránce. Stav se slovem nenese dál než o jedno slovo (začátek předchozího slova +1). Zasazená kontrola: míra nevidí pravidlo v desetině slov, v polovině jasně (+9,1 / +18,7), „nic“ tedy znamená, že stav neřídí čtvrtinu slov a víc. · I57: Ze stavů čitelných z textu říká o začátku slova něco předchozí slovo, o koncovce stránka; první znak řádku u rukou 2 a 3 nic, u ruky 1 slabá stopa (rozdíl hádání části slova se stavem proti témuž hádání na textu s částmi rozdanými znovu, v bodech (není to zisk hádání: se stránkou se hádá 63,6 → 63,7 % a 35,8 → 33,9 %); ruce 2 a 3, jak je psán, začátek / koncovka: poslední znak předchozího slova +7,2 / −0,3; koncovka předchozího slova +7,1 / +0,4; začátek předchozího slova +1,1 / +0,4; místo v řádku +0,3 / +0,1; první znak řádku +0,6 / +0,2; líc nebo rub +0,2 / +0,4; stránka +3,5 / +3,9; arch +3,2 / +1,7; složka +3,3 / +1,2. Ruka 1: poslední znak +2,9 / +0,4; první znak řádku +0,8 / +0,9; stránka +1,1 / +3,1. První znak řádku přes pět podob a obě skupiny rukou −0,3 až +0,9. Ruka jako stav (ruce 2 a 3) u začátku +2,2 / +2,0 / +2,0 / +2,1 / +2,3. Při částech rozdaných jen uvnitř stránky (drží obl…"
zdroj_vysledku = "remotefox/remotefox_analyza_kola_pokusy.md: Který stav říká něco o začátku a o koncovce slova?; docs/fakta/fakta.toml I57"
fakta = ["I57"]
soubory = ["parts_given_states_run.txt"]
data_v_gitu = true
vyplneno = "auto"
```

Který stav říká něco o začátku a o koncovce slova?

Hlavička vyplněná strojově při přesunu dat (29. 10. 2026, fáze D1): otázka, míra, nula a kontrola z docstringu skriptu, výsledek a verdikt z řádků FAKTA a zápisů pokusů, které soubory jmenují, datum a commit z gitu.

Soubory: [parts_given_states_run.txt](parts_given_states_run.txt).
