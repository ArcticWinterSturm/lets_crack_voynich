# 2026-10-07 line_glyph_reach

```toml
jmeno = "line_glyph_reach"
datum = 2026-10-07
datum_zdroj = "git: commit e555ee79, který přidal nejstarší soubor"
rodina = ""
co = "Sahá první znak řádku přes celý řádek, nebo jen k sousednímu slovu?"
otazka = "Does the first glyph of a line reach across the line, or only to the word next to it?"
mira = "That of parts_given_states.py for the start of the word and the state \"first glyph of the line\": the share guessed right with the state minus the same with the starts dealt anew (DEALS times), in points; the spread of the dealt ones, and how many of them come as high. Three nulls: page the starts dealt anew inside the page (as in I57), all words but the first; page, place inside the page and the place of the word in the line, for the second word alone, the third alone, and the fourth and further. The first run of this script dealt the starts over all places and picked the place afterwards, which is no fair null: the second word has starts of its own (review of 7 Oct 2026); page, seam inside…"
nula = "nezapsáno"
kontrola = "nezapsáno"
skript = "scripts/archive/analysis/line_glyph_reach.py"
skripty = ["scripts/archive/analysis/line_glyph_reach.py"]
commit = "e555ee79"
verdikt = "otevřené / s výhradou"
vysledek = "otevřené. U ruky 1 je stopa prvního znaku řádku přes všechna slova řádku mimo náhodu (+0,5 až +0,9 bodu, 2,4 až 3,2 odchylky, žádné ze čtyřiceti rozdání tak vysoko, ve všech pěti podobách) a šev ji vysvětlí jen zčásti (při drženém posledním znaku předchozího slova zbude +0,15 až +0,54, ve čtyřech podobách z pěti pořád mimo náhodu). Je velká asi jako zasazené pravidlo řádku ve čtvrtině slov (+0,27 a +0,89). Kde v řádku sedí, říct nejde (druhé slovo −0,4 až +0,3). U rukou 2 a 3 nic (−0,5 až +0,1). Dřívější závěr „sedí na druhém slově, je to řetěz přes první slovo“ je staženo. · I59: První znak řádku a začátky slov řádku: u ruky 1 otevřené, u rukou 2 a 3 nic; první závěr „řetěz přes první slovo“ stažen (začátek slova hádaný se stavem „první znak řádku“, body nad začátky rozdané znovu (40 rozdání), pět podob. Ruka 1, drží se stránka: +0,65 / +0,51 / +0,68 / +0,72 / +0,94 (2,4 až 3,2 odchylky; žádné ze 40 tak vysoko); drží se stránka a poslední znak předchozího slova: +0,42 / +0,37 / +0,43 / +0,15 / +0,54 (stejně vysoko 0 / 0 / 3 / 10 / 0). Po místech, drží se stránka a místo: druhé slovo +0,08 / +0,29 / +0,06 / +0,09 / −0,41; čtvrté a další +0,02 / +0,28 / −0,16 / +0,51 / −0,02. Ruce 2 a 3: −0,06 / −0,11 / −0,42 / −0,53 / +0,09)"
zdroj_vysledku = "remotefox/remotefox_analyza_kola_pokusy.md: Sahá první znak řádku přes celý řádek, nebo jen k sousednímu slovu?; docs/fakta/fakta.toml I59"
fakta = ["I59"]
soubory = ["line_glyph_reach_run.txt", "line_glyph_reach_run_first.txt"]
data_v_gitu = true
vyplneno = "auto"
```

Sahá první znak řádku přes celý řádek, nebo jen k sousednímu slovu?

Hlavička vyplněná strojově při přesunu dat (29. 10. 2026, fáze D1): otázka, míra, nula a kontrola z docstringu skriptu, výsledek a verdikt z řádků FAKTA a zápisů pokusů, které soubory jmenují, datum a commit z gitu.

Soubory: [line_glyph_reach_run.txt](line_glyph_reach_run.txt), [line_glyph_reach_run_first.txt](line_glyph_reach_run_first.txt).
