# 2026-10-07 start_given_state

```toml
jmeno = "start_given_state"
datum = 2026-10-07
datum_zdroj = "git: commit 8879df1f, který přidal nejstarší soubor"
rodina = ""
co = "Je začátek slova plně daný koncem předchozího slova a zbytkem slova?"
otazka = "Is the start of a word fully given by the end of the word before and the rest of the word?"
mira = "Neighbouring words inside a line. Every word is its start (word_parts: qo, o, q, d, y, s, or none) and its rest. The start is guessed on the lines not learned from (every other line; both ways, the mean) as the commonest start seen in the learned lines: (a) at all, (b) after that last glyph of the word before, (c) with that rest, (d) with that rest after that last glyph; where (d) was not seen, the guess of (c), and where the rest was not seen, the guess of (b). The share guessed right. If the start is the state put on the unit, (d) is near what a rule gives; if it is a part of the word, (d) adds little to (c)."
nula = "nezapsáno"
kontrola = "nezapsáno"
skript = "scripts/archive/analysis/start_given_state.py"
skripty = ["scripts/archive/analysis/start_given_state.py"]
commit = "8879df1f"
verdikt = "ne"
vysledek = "ne. Začátek není plně daný: ruce 2 a 3 hádají začátek ze zbytku slova na 62,7 %, s koncem předchozího slova na 68,7 %, proti textu bez vazby 61,2 % (rukopis +7,5 bodu; zasazené plné pravidlo 94,0 %). Ruka 1: 68,5 → 68,8 % proti 67,3 % bez vazby, vazba slabší, ale je (+2 až +6 bodů podle podoby textu, I57). Víc o začátku říká zbytek slova sám. · I55: Začátek slova není plně daný koncem předchozího slova a zbytkem slova; u rukou 2 a 3 rozhoduje konec předchozího slova zčásti, u ruky 1 slaběji (+2 až +6 bodů nad text s částmi rozdanými znovu proti +7 až +15; I57) (podíl správně uhodnutých začátků (`word_parts`) na řádcích, ze kterých se neučilo: nejčastější začátek / podle zbytku / podle zbytku a posledního znaku předchozího slova. Ruce 2 a 3, jak je psán 47,5 / 62,7 / 68,7 %; očištěný 62,6 → 68,6, opatrný řez 62,6 → 72,2, volný řez 60,4 → 71,4, samostatná slova 63,1 → 70,3, bucket 64,0 → 69,7 %. Ruka 1: 53,5 / 68,5 / 68,8 %; ostatní podoby 68,3 → 68,5, 69,8 → 72,1, 69,2 → 70,0, 70,8 → 70,7, 67,5 → 67,0 %)"
zdroj_vysledku = "remotefox/remotefox_analyza_kola_pokusy.md: Je začátek slova plně daný koncem předchozího slova a zbytkem slova?; docs/fakta/fakta.toml I55"
fakta = ["I55"]
soubory = ["start_given_state_run.txt"]
data_v_gitu = true
vyplneno = "auto"
```

Je začátek slova plně daný koncem předchozího slova a zbytkem slova?

Hlavička vyplněná strojově při přesunu dat (29. 10. 2026, fáze D1): otázka, míra, nula a kontrola z docstringu skriptu, výsledek a verdikt z řádků FAKTA a zápisů pokusů, které soubory jmenují, datum a commit z gitu.

Soubory: [start_given_state_run.txt](start_given_state_run.txt).
