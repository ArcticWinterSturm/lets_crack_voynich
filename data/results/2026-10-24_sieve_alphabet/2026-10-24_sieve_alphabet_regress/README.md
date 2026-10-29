# 2026-10-24 sieve_alphabet_regress

```toml
jmeno = "sieve_alphabet_regress"
datum = 2026-10-24
datum_zdroj = "git: commit bd12a5a3, který přidal nejstarší soubor"
rodina = "sieve_alphabet"
co = "Osa abecedy síta (I185)"
otazka = "(check) do the plants that are lossy under fold (sieve_pool.LOSSY_PLANTS: ring 2 and sign inputs) read back under merge / drop, and do they still pass floors 2+3 against their own text; does every plant read exactly as in the check of measure 2 under fold (regress)."
mira = "readback: share of SEEDS seeds where sieve_axes.judge_readback passes (amb2 <= TAU); floors 2+3: the joint P(pass) of the kept conditions over draws as sieve_pool.check_summary (a draw passes when one of its 9 languages x 5 F texts has every kept condition inside the plant's band), DRAWS_HERE draws."
nula = "the plant's own fold readback (the same core and seeds): what the sieve does today."
kontrola = "regress: every plant of sieve_pool.plants() under fold, the 20 readback seeds and the masks of draw 1 x 9 languages x 5 F against the RESULT lines of the check parts (bit for bit)."
skript = "scripts/archive/analysis/sieve_alphabet.py"
skripty = ["scripts/archive/analysis/sieve_alphabet.py"]
commit = "bd12a5a3"
verdikt = "platí"
vysledek = "platí. Otevřená abeceda se zmenší přesně na počet buněk vstupu: merge (pevné pořadí sloučení po Albertim) nebo drop (vynechat nejvzácnější písmena). 8 z 12 vstupů gramatiky má méně buněk než 19 (řada sedmnácti 15 až 16, znaky 10 až 17). Ztrátové planty pod fold čtou zpět v 0 až 45 % losů, pod merge a drop ve 100 %, patra 2+3 všude 100 %; plant 22 (17 buněk) čte zpět ve všech třech. Fold proti měření 2 bit po bitu. · I185: Osa abecedy síta (otevřená abeceda zmenšená na počet buněk vstupu, fold / merge / drop): ztrátové planty pod merge a drop čtou zpět, fold beze změny (síto bralo 19 písmen; 8 z 12 vstupů gramatiky má méně buněk (`in1sign` 12, `in2item` 16, `in2sign` 15, `in2unit` 16, `in3sign` 10, `in3unit` 16, `in4sign` 17, `in4unit` 18); 9 ztrátových plantů čtení zpět (bez jazyka) pod fold 0 až 45 % losů, pod merge a drop 100 %, patra 2+3 všude 100 %; fold proti měření 2 bit po bitu (0 z 29 plantů se liší))"
zdroj_vysledku = "docs/archiv/EXPERIMENTY_do_2026-10-29.md: Osa abecedy síta (I185); docs/fakta/fakta.toml I185"
fakta = ["I185"]
soubory = ["sieve_alphabet_regress_run.txt"]
data_v_gitu = true
vyplneno = "auto"
```

Osa abecedy síta (I185)

Hlavička vyplněná strojově při přesunu dat (29. 10. 2026, fáze D1): otázka, míra, nula a kontrola z docstringu skriptu, výsledek a verdikt z řádků FAKTA a zápisů pokusů, které soubory jmenují, datum a commit z gitu.

Soubory: [sieve_alphabet_regress_run.txt](sieve_alphabet_regress_run.txt).
