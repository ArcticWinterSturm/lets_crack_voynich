# 2026-10-19 kostra_canon_sh

```toml
jmeno = "kostra_canon_sh"
datum = 2026-10-19
datum_zdroj = "git: commit e3111cad, který přidal nejstarší soubor"
rodina = ""
co = "Patro 2 kostry, zařízení spojené z kusů (I133)"
otazka = "1. How much of the manuscript do the best devices of floor 2 (the first TOP rows of data/kostra_p2v2_coverage_run.txt, forms A and B) parse under each reading, and is it still the same as on a shuffled wheel? 2. Where by word length does it change? 3. How many words with sh parse now? 4. Does the forward gate (kostra_gate.judge) change its verdict on a sample of SAMPLE device runs?"
mira = "coverage = share of the manuscript's words that the unwinder parses (kostra.Unwinder.unwind: every page at its best setting), turn vword, step 1, seam none, empty no, q strip, no folds (the setting of the 0.468 of k2c34copy4wholernearest g2-4 A); per word length (the length in the old reading, so the bins are the same words under both readings)."
nula = "the same device on a shuffled wheel (kostra.shuffled_device: the texts of every ring shuffled among its arcs), NULLS seeds, the same reading; the mean and the range of the seeds."
kontrola = "tests/test_bench_reading.py: a plant whose items write e s e, written in the book as sh, parses wholly under the new reading."
skript = "scripts/archive/kostra_canon_sh.py"
skripty = ["scripts/archive/kostra_canon_sh.py"]
commit = "e3111cad"
verdikt = "neměřitelné / ne"
vysledek = "neměřitelné. Míra v2 dává nerozsekanému slovu pevnou pokutu a zařízení rozseká nejvýš 0,173 slov rukopisu (medián konfigurací 0,061), takže bity jsou z většiny konstanta stejná na pravém i zamíchaném kole a p i odstup měří šum; kontroly mají pokrytí 1,000 jen proto, že zasazený text šifruje samo zařízení (`data/kostra_p2v2_coverage_run.txt`). Čísla: 336 kusů, 6 032 konfigurací, 58 kroků, žádná nechybí ani není dvakrát. Bez kroku 0: nejlepší konfigurace rukopisu 4,985 bitu na písmeno, nejlepší nuly 4,904 až 5,021, 11 z 19 nul ≤ rukopis, p 0,60, odstup −0,081; s krokem 0 p 0,55, odstup −0,269. Jednotlivě pod všemi svými nulami 30 z 6 032 konfigurací, náhodou se čeká kolem 302. Kontroly 13 ze 13, nejmenší odstup 1,537 bitu, síla 1,00. · ne. IN 0 z 1 536 běhů, 0 z 384 zařízení. 280 běhů nemá dost píšících položek pro 20 písmen; 1 202 nenapíše 16,2 až 100,0 % slov rukopisu (pokrytí pod prahem); 54 projde pokrytím (0,760 až 0,969), ale tvar má 4 až 9 z 36 při nulách 2 až 10 a stropu rukopisu 36/36. Všech 54 je průmět sousedního prstence (`proj_above`/`proj_below`, řez 3/4): krátký libovolný kus, který napíše cokoli; z nich 26 s pokrytím 0,902 až 0,969 (tvar 4 až 8). Nejlepší tvar vůbec 20/36 (`k4c34copy3last2`, podoba B, sloučeno, nuly 11 a 12) při pokrytí 0,135; tvar ≥ 18 má 8 běhů, všechny s pokrytím nejvýš 0,174. Nad oběma nulami je tvarem 478 z 1 256 běhů se zasazením. Patra 1 až 3 nad těmito zařízeními nemají co měřit; I133 a I134 zůstávají neměřitelné (pokrytí patra 2 nejvýš…"
zdroj_vysledku = "docs/archiv/EXPERIMENTY_do_2026-10-29.md: Patro 2 kostry, zařízení spojené z kusů (I133); docs/archiv/EXPERIMENTY_do_2026-10-29.md: Dopředná brána kostry nepustí žádné zařízení (I135)"
fakta = []
soubory = ["kostra_canon_sh_run.txt"]
data_v_gitu = true
vyplneno = "auto"
```

Patro 2 kostry, zařízení spojené z kusů (I133)

Hlavička vyplněná strojově při přesunu dat (29. 10. 2026, fáze D1): otázka, míra, nula a kontrola z docstringu skriptu, výsledek a verdikt z řádků FAKTA a zápisů pokusů, které soubory jmenují, datum a commit z gitu.

Soubory: [kostra_canon_sh_run.txt](kostra_canon_sh_run.txt).
