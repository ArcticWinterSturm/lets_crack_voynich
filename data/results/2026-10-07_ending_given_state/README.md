# 2026-10-07 ending_given_state

```toml
jmeno = "ending_given_state"
datum = 2026-10-07
datum_zdroj = "git: commit 70fb9844, který přidal nejstarší soubor"
rodina = ""
co = "Je koncovka slova daná zbytkem slova a stavem?"
otazka = "Is the ending of a word given by the rest of the word, and does the word before add to it?"
mira = "As start_given_state.py, with the ending (word_parts, one of 16 or none) in the place of the start and the word without its ending (start and core) in the place of the rest: the share of endings guessed right on lines not learned from, (a) as the commonest ending, (b) by the last glyph of the word before, (c) by the word without its ending, (d) by both."
nula = "nezapsáno"
kontrola = "nezapsáno"
skript = "scripts/archive/analysis/ending_given_state.py"
skripty = ["scripts/archive/analysis/ending_given_state.py"]
commit = "70fb9844"
verdikt = ""
vysledek = "Koncovku neurčuje ani zbytek slova, ani konec předchozího slova: ze slova bez koncovky jde uhodnout třetina (ruce 2 a 3 35,3 %, ruka 1 40,3 %; prosté hádání 14,4 a 18,4 %), s koncem předchozího slova 33,7 % proti 33,5 % u rozdaných znovu, tedy nic. Začátek jde ze zbytku uhodnout v 63 %, koncovka v 35 %. · I56: Koncovku slova neurčuje zbytek slova ani konec předchozího slova (podíl správně uhodnutých koncovek na řádcích, ze kterých se neučilo: nejčastější / podle slova bez koncovky / k tomu poslední znak předchozího slova. Ruce 2 a 3, jak je psán 14,4 / 35,3 / 33,7 %; očištěný 35,2 → 33,6, opatrný řez 40,7 → 40,0, volný řez 41,1 → 41,3, samostatná slova 37,3 → 35,9, bucket 36,3 → 34,6 %. Ruka 1: 18,4 / 40,3 / 38,3 %; ostatní 40,3 → 38,5, 44,6 → 43,2, 42,5 → 41,5, 42,2 → 40,5, 40,5 → 38,5 %)"
zdroj_vysledku = "remotefox/remotefox_analyza_kola_pokusy.md: Je koncovka slova daná zbytkem slova a stavem?; docs/fakta/fakta.toml I56"
fakta = ["I56"]
soubory = ["ending_given_state_run.txt"]
data_v_gitu = true
vyplneno = "auto"
```

Je koncovka slova daná zbytkem slova a stavem?

Hlavička vyplněná strojově při přesunu dat (29. 10. 2026, fáze D1): otázka, míra, nula a kontrola z docstringu skriptu, výsledek a verdikt z řádků FAKTA a zápisů pokusů, které soubory jmenují, datum a commit z gitu.

Soubory: [ending_given_state_run.txt](ending_given_state_run.txt).
