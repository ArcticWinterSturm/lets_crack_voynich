# 2026-10-24 sieve_fix_impact_cost

```toml
jmeno = "sieve_fix_impact_cost"
datum = 2026-10-24
datum_zdroj = "git: commit 59f74055, který přidal nejstarší soubor"
rodina = ""
co = "Dvě vady síta a měření 2 (I180)"
otazka = "how many of today's survivors each fix cuts, and how many new survivors the neutral nulls could bring."
mira = "nezapsáno"
nula = "a sample of the records that reached floors 2+3 (survivors of some hand, and cores cut for every hand): sieve_pool.evaluate again (readback mark, so floors 2+3 run whatever the readback says) with the record's seed and stream (class records: their split streams), the neutral nulls of measure 2; the verdict per hand against the record's. A new survivor = cut for the hand before, passes now."
kontrola = "a record re-run under measure 1 reproduces its verdicts (checked apart, the code of HEAD before the fix)."
skript = "scripts/archive/analysis/sieve_fix_impact.py"
skripty = ["scripts/archive/analysis/sieve_fix_impact.py"]
commit = "59f74055"
verdikt = "platí"
vysledek = "platí; měření 1 přeživší nadsazovalo. (1) Čtení zpět porovnávalo buňky, takže klíč 19 písmen složený na méně buněk četl zpět s 0,0; čtenář teď rozlišuje písmena (víc písmen na jedné buňce je víceznačných). (2) Výplně byly slova rukou 2+3, takže při F 0,3 až 0,5 byla polovina „šifry“ rukopis; výplň je teď kus, který kolo napíše pro náhodné písmeno (pravidlo švu volí jen první symbol). Dopad na 13 856 záznamů měření 1, které došly do pater 2+3: čtení zpět na písmenech nechá z přeživších ruky 1 297 z 1 081, ruky 2 732 z 1 638, ruky 3 108 z 215. Neutrální výplně na vzorku přeživších: patra 2+3 projde dál ruka 1 0 z 31, ruka 2 8 z 31 (z toho 5 čte zpět na písmenech), ruka 3 2 ze 3 (0); z jader dřív vyříznutých u všech rukou projde nově ruka 2 11 z 60 (2 čtou zpět). Cena měření 2: řez ~0,4 dne poolu (638 jádro-hodin), doplněk ~21 dní (30 266 jádro-hodin). · I180: Dvě vady síta (čtení zpět na buňkách místo písmen, výplně ze slov rukopisu): měření 1 přeživší nadsazovalo, měření 2 je opravuje (13 856 záznamů měření 1: čtení zpět na písmenech nechá z přeživších ruky 1 / 2 / 3 297 z 1 081, 732 z 1 638, 108 z 215; neutrální výplně (vzorek): patra 2+3 projde dál 0 z 31 / 8 z 31 / 2 ze 3; cena měření 2: řez ~0,4 dne, doplněk ~21 dní)"
zdroj_vysledku = "docs/archiv/EXPERIMENTY_do_2026-10-29.md: Dvě vady síta a měření 2 (I180); docs/fakta/fakta.toml I180"
fakta = ["I180"]
soubory = ["sieve_fix_impact_cost_run.txt"]
data_v_gitu = true
vyplneno = "auto"
```

Dvě vady síta a měření 2 (I180)

Hlavička vyplněná strojově při přesunu dat (29. 10. 2026, fáze D1): otázka, míra, nula a kontrola z docstringu skriptu, výsledek a verdikt z řádků FAKTA a zápisů pokusů, které soubory jmenují, datum a commit z gitu.

Soubory: [sieve_fix_impact_cost_run.txt](sieve_fix_impact_cost_run.txt).
