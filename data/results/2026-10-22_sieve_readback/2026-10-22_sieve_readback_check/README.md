# 2026-10-22 sieve_readback_check

```toml
jmeno = "sieve_readback_check"
datum = 2026-10-22
datum_zdroj = "git: commit 1fe1a020, který přidal nejstarší soubor"
rodina = "sieve_readback"
co = "Čtení zpět jako podmínka síta (I158)"
otazka = "a reader who knows the wheel, the program, the key and the setting (the turn at the start of a line, the page's turn, the indicator) gets a text of the machine; does he cut every word into the pieces of the wheel and get the plain letters (the cells of the key) back in one way, deciding each piece with a short look ahead?"
mira = "amb2 = the share of written letters ambiguous at L = 2, pooled over a text; lost = the share of letters the machine cannot write at their turn (the reader never sees them; floor 1's F1w only asks for >= 50 %). Cells, not letters: when the language has more letters than the input ring cells, the rarest letters share a cell (key_of) and the reader resolves them from the language, as with u/v; that is printed as information (letters sharing), not counted. Condition a machine fails when amb2 > TAU in every one of KEYS texts (a key and language each): the true machine has one key, and the brute force picks it, so SOME key must read back. TAU = 0.10 (a letter in ten in doubt is every second or th…"
nula = "nezapsáno"
kontrola = "(check) planted machines: a machine that writes the sign of the row itself (in2sign . out2spoke, every cell one unit, a prefix code) must read back with amb2 = 0 and pass; an artificially ambiguous machine (every cell writes, at every turn, a fixed random string of 1 or 2 units over o, l, d: twelve strings for ~17 cells, collisions and cuts both) must fail. The plants of sieve_grammar.plants() are printed beside."
skript = "scripts/archive/analysis/sieve_readback.py"
skripty = ["scripts/archive/analysis/sieve_readback.py"]
commit = "1fe1a020"
verdikt = "řeže silně / s výhradou"
vysledek = "řeže silně. Čtenář s kolem, klíčem a nastavením rozseká text na kusy; stroj, jehož text nejde jednoznačně přečíst zpět (víc čtení na 2 jednotky dopředu nad 0,10 ve všech 3 klíčích), padá. Ze 15 přeživších pater 1 až 3 vyřízne 13, z přeživších patra 1 344 z 381 (90,3 %). Aritmetika z pilotu: zbytek gramatiky 2,42e5 až 3,32e5 strojů, ~18 až 25 dní výpočtu místo 188. · I158: Čtení zpět jako podmínka síta (čtenář s kolem, klíčem a nastavením musí text rozsekat jednoznačně): řeže 13 z 15 přeživších pater 1 až 3 (přeživší patra 1: 344 z 381 (90,3 %); aritmetika z pilotu: zbytek 2,42e5 až 3,32e5 strojů, ~18 až 25 dní místo 188)"
zdroj_vysledku = "docs/archiv/EXPERIMENTY_do_2026-10-29.md: Čtení zpět jako podmínka síta (I158); docs/fakta/fakta.toml I158"
fakta = ["I158"]
soubory = ["sieve_readback_check_run.txt"]
data_v_gitu = true
vyplneno = "auto"
```

Čtení zpět jako podmínka síta (I158)

Hlavička vyplněná strojově při přesunu dat (29. 10. 2026, fáze D1): otázka, míra, nula a kontrola z docstringu skriptu, výsledek a verdikt z řádků FAKTA a zápisů pokusů, které soubory jmenují, datum a commit z gitu.

Soubory: [sieve_readback_check_run.txt](sieve_readback_check_run.txt).
