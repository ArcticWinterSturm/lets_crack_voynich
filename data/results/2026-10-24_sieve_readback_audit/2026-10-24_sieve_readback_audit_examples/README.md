# 2026-10-24 sieve_readback_audit_examples

```toml
jmeno = "sieve_readback_audit_examples"
datum = 2026-10-24
datum_zdroj = "git: commit 9f1e2b8c, který přidal nejstarší soubor"
rodina = "sieve_readback_audit"
co = "Is the readback cut of the sieve (sieve_axes.judge_readback, measure 2) a property of the machines or of the way the measure is built?"
otazka = "where does the ambiguity amb2 come from, letter by letter, on real cut cores; and does a reader who also knows the language (as the owner of the book did) read the cut cores back? Decompose at the true cut of every letter, the candidates (cell, end) that survive the look ahead (exactly sieve_axes.Reader.ambiguous) fall in one class: clear (one candidate, one letter); key (one cell, one end, but the key put several letters of the text on that cell); seg (one cell, several ends: the letter is known, only where its piece ends is not); cell (several cells: pieces of different cells look alike within the look ahead). amb2 counts key + seg + cell."
mira = "amb2 sieve_axes as it is (L = 2 units at the true cut, letters per cell counted). amb2let the same survivors, ambiguous only when they hold more than one LETTER (seg is not). wordamb whole word: every cut of the cipher word into codebook pieces (contexts as amb2: the true context of the n-th piece, generous as amb2); the share of letters in words whose cuts give more than one letter string. lmcer a reader with the language: per line, a beam (BEAM) over the letter strings of every word's cuts, scored by a letter trigram of the text's language (trained on the language's words, the letters run on without spaces, as the plain stream does); the share of letters of the best reading that differ fr…"
nula = "nezapsáno"
kontrola = "the plants of sieve_pool.plants() must pass the new measure (all 29, the lossy ones are printed), the garbled machine of sieve_pool (every cell a fixed random string over o, l, d) and a blind machine (every cell writes the same piece at every turn) must fail."
skript = "scripts/archive/analysis/sieve_readback_audit.py"
skripty = ["scripts/archive/analysis/sieve_readback_audit.py"]
commit = "9f1e2b8c"
verdikt = ""
vysledek = "nezapsáno"
zdroj_vysledku = ""
fakta = []
soubory = ["sieve_readback_audit_examples_run.txt"]
data_v_gitu = true
vyplneno = "auto, výsledek nezapsán"
```

Is the readback cut of the sieve (sieve_axes.judge_readback, measure 2) a property of the machines or of the way the measure is built?

Hlavička vyplněná strojově při přesunu dat (29. 10. 2026, fáze D1): otázka, míra, nula a kontrola z docstringu skriptu, výsledek a verdikt z řádků FAKTA a zápisů pokusů, které soubory jmenují, datum a commit z gitu. Výsledek ve FAKTA ani v zápisu pokusu, který by soubory jmenoval, není.

Soubory: [sieve_readback_audit_examples_run.txt](sieve_readback_audit_examples_run.txt).
