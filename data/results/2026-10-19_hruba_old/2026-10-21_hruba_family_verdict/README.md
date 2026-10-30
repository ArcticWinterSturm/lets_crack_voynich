# 2026-10-21 hruba_family_verdict

```toml
jmeno = "hruba_family_verdict"
datum = 2026-10-21
datum_zdroj = "mtime nejstaršího souboru (neverzovaný)"
rodina = "hruba_old"
co = "Verdikt s3b pro page a prevword: nic nečte (I148)"
otazka = "A (read): does a top program of a family read the manuscript as the language clearly better than it reads the same text with the words shuffled across the lines, by more than that difference varies among the family's top programs? B (perm, prevword only): does a top program read the text better at the true places of the row than at every one of 20 permutations of them?"
mira = "A: d = lexicon(text) - lexicon(shuffled), lexicon = share of the output's letters in lexicon words of 5 letters or more, after the second-stage anneal (1e6 moves, 2 chains) of each; bits per letter beside it. A program is READABLE when d > max(D_FLOOR, median + 3 x 1.4826 MAD) of the d of the family x language's programs (the threshold). B: gain_k = bits per piece at permutation k - at the true places, the key annealed anew each time (20000 moves); PASS when every gain_k > 0 (p < 1/21)."
nula = "nezapsáno"
kontrola = "the plants in the manuscript's shape with 80 % insert nulls (lamac_hruba msh ins80; prevword with 4 % of the scribe's errors): plant A (k2 opposite prev proj_above + prev prev proj_below) for every family, plant k3 (k3 prev whole + next next proj_above) for prevword, in every language. A: the plant's d must clear the threshold of its family x language; B: the plant must PASS. Prediction (written before the run) A: the manuscript's d within +-0.03 of 0 and no program READABLE; plant A d +0.05 to +0.3. B: the plants PASS with min gain over +0.01; the manuscript's programs better than about half of the permutations."
skript = "scripts/archive/analysis/hruba_family_verdict.py"
skripty = ["scripts/archive/analysis/hruba_family_verdict.py"]
commit = "nezapsáno"
verdikt = "ne / s výhradou"
vysledek = "ne. Čtení proti zamíchaným slovům (A): z top 20 podle ranku v 27 buňkách rodina × jazyk 13 z 540 nad prahem a čtou běhy jednotlivých písmen; z programů nových v top 20 podle zisku 0 z 93. π-nula míst (B, 20 permutací): planty 36 z 36, rukopis 22 ze 180 a 27 z 244 (11 až 12 %, jak dá výběr programů na pravém kole), zisky 0,0005 až 0,014 proti 0,004 až 0,07 u plantů. · I148: Nerozhodnuto (26. 10., I199: kontrola v režimu rukopisu by od F 0,4 neprošla; „nic nečte“ není informace o kole): Hrubá síla s3b, otočení na stránku (page) a z předchozího slova (prevword k0, k1, km1): žádný program nečte, ani podle ranku, ani podle zisku (A (čtení proti zamíchaným slovům): top 20 podle ranku 13 z 540 programů nad prahem, čtou běhy jednotlivých písmen; nových v top 20 podle zisku 0 z 93; B (π-nula, 20 permutací míst): plánty 36 z 36, rukopis 22 ze 180 (ranní výběr) a 27 z 244 (nové podle zisku), 11 až 12 %, jak dá výběr na pravém kole, zisky 0,0005 až 0,014 proti 0,004 až 0,07 u plantů)"
zdroj_vysledku = "docs/archiv/EXPERIMENTY_do_2026-10-29.md: Verdikt s3b pro page a prevword: nic nečte (I148); docs/fakta/fakta.toml I148"
fakta = ["I148"]
soubory = ["hruba_family_verdict_jobs.txt", "hruba_family_verdict_run.txt"]
data_v_gitu = true
vyplneno = "auto"
```

Verdikt s3b pro page a prevword: nic nečte (I148)

Hlavička vyplněná strojově při přesunu dat (29. 10. 2026, fáze D1): otázka, míra, nula a kontrola z docstringu skriptu, výsledek a verdikt z řádků FAKTA a zápisů pokusů, které soubory jmenují, datum a commit z gitu.

Soubory: [hruba_family_verdict_jobs.txt](hruba_family_verdict_jobs.txt), [hruba_family_verdict_run.txt](hruba_family_verdict_run.txt).
