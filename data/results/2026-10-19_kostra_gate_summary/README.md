# 2026-10-19 kostra_gate_summary

```toml
jmeno = "kostra_gate_summary"
datum = 2026-10-19
datum_zdroj = "git: commit f93d88c0, který přidal nejstarší soubor"
rodina = ""
co = "Dopředná brána kostry nepustí žádné zařízení (I135)"
otazka = "The parts of a kostra_gate.py run (the outputs of `--all --part i/n`, one file per part) joined into one summary: how many device runs are IN and OUT, the coverage bands, the IN devices with their coverage, threshold and shape, which copied piece the IN devices share, and the best shape counts of the whole run against the manuscript's ceiling. No measurement of its own: a reading of the parts."
mira = "nezapsáno"
nula = "nezapsáno"
kontrola = "nezapsáno"
skript = "scripts/archive/kostra_gate_summary.py"
skripty = ["scripts/archive/kostra_gate_summary.py"]
commit = "f93d88c0"
verdikt = "ne"
vysledek = "ne. IN 0 z 1 536 běhů, 0 z 384 zařízení. 280 běhů nemá dost píšících položek pro 20 písmen; 1 202 nenapíše 16,2 až 100,0 % slov rukopisu (pokrytí pod prahem); 54 projde pokrytím (0,760 až 0,969), ale tvar má 4 až 9 z 36 při nulách 2 až 10 a stropu rukopisu 36/36. Všech 54 je průmět sousedního prstence (`proj_above`/`proj_below`, řez 3/4): krátký libovolný kus, který napíše cokoli; z nich 26 s pokrytím 0,902 až 0,969 (tvar 4 až 8). Nejlepší tvar vůbec 20/36 (`k4c34copy3last2`, podoba B, sloučeno, nuly 11 a 12) při pokrytí 0,135; tvar ≥ 18 má 8 běhů, všechny s pokrytím nejvýš 0,174. Nad oběma nulami je tvarem 478 z 1 256 běhů se zasazením. Patra 1 až 3 nad těmito zařízeními nemají co měřit; I133 a I134 zůstávají neměřitelné (pokrytí patra 2 nejvýš 0,479). Pokrytí slov je přitom vlastnost tvaru kostry (skupina 2 až 4, kusy, které zařízení píše): u nejlepších zařízení je na zamíchaném kole přesně stejné (I133, přepočet 19. 10.), takže z něj o obsahu kola nic neplyne; uzavřené jsou tyto tvary kostry, ne kolo."
zdroj_vysledku = "docs/archiv/EXPERIMENTY_do_2026-10-29.md: Dopředná brána kostry nepustí žádné zařízení (I135)"
fakta = []
soubory = ["kostra_gate_summary_run.txt"]
data_v_gitu = true
vyplneno = "auto"
```

Dopředná brána kostry nepustí žádné zařízení (I135)

Hlavička vyplněná strojově při přesunu dat (29. 10. 2026, fáze D1): otázka, míra, nula a kontrola z docstringu skriptu, výsledek a verdikt z řádků FAKTA a zápisů pokusů, které soubory jmenují, datum a commit z gitu.

Soubory: [kostra_gate_summary_run.txt](kostra_gate_summary_run.txt).
