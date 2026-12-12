# 2026-10-22 sieve_readback_survivors

```toml
jmeno = "sieve_readback_survivors"
datum = 2026-10-22
datum_zdroj = "git: commit 1fe1a020, which added the oldest file"
rodina = "sieve_readback"
co = "Readback: can the owner of the book read a machine's text back, unambiguously, with the wheel in his hand?"
otazka = "a reader who knows the wheel, the program, the key and the setting (the turn at the start of a line, the page's turn, the indicator) gets a text of the machine; does he cut every word into the pieces of the wheel and get the plain letters (the cells of the key) back in one way, deciding each piece with a short look ahead?"
mira = "amb2 = the share of written letters ambiguous at L = 2, pooled over a text; lost = the share of letters the machine cannot write at their turn (the reader never sees them; floor 1's F1w only asks for >= 50 %). Cells, not letters: when the language has more letters than the input ring cells, the rarest letters share a cell (key_of) and the reader resolves them from the language, as with u/v; that is printed as information (letters sharing), not counted. Condition a machine fails when amb2 > TAU in every one of KEYS texts (a key and language each): the true machine has one key, and the brute force picks it, so SOME key must read back. TAU = 0.10 (a letter in ten in doubt is every second or th…"
nula = "not written"
kontrola = "(check) planted machines: a machine that writes the sign of the row itself (in2sign . out2spoke, every cell one unit, a prefix code) must read back with amb2 = 0 and pass; an artificially ambiguous machine (every cell writes, at every turn, a fixed random string of 1 or 2 units over o, l, d: twelve strings for ~17 cells, collisions and cuts both) must fail. The plants of sieve_grammar.plants() are printed beside."
skript = "scripts/archive/analysis/sieve_readback.py"
skripty = ["scripts/archive/analysis/sieve_readback.py"]
commit = "1fe1a020"
verdikt = ""
vysledek = "not written"
zdroj_vysledku = ""
fakta = []
soubory = ["sieve_readback_survivors.txt"]
data_v_gitu = true
vyplneno = "auto, výsledek nezapsán"
```

Readback: can the owner of the book read a machine's text back, unambiguously, with the wheel in his hand?

Header filled in by machine when the data was moved (29 Oct 2026, phase D1): question, measure, null and check from the script docstring, result and verdict from the FAKTA lines and experiment records that the files name, date and commit from git. There is no result in FAKTA or in an experiment record that would name the files.

Files: [sieve_readback_survivors.txt](sieve_readback_survivors.txt).
