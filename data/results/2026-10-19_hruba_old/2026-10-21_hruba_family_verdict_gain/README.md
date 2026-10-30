# 2026-10-21 hruba_family_verdict_gain

```toml
jmeno = "hruba_family_verdict_gain"
datum = 2026-10-21
datum_zdroj = "git: commit c61e1d9e, který přidal nejstarší soubor"
rodina = "hruba_old"
co = "Verdikt s3b pro page a prevword: nic nečte (I148)"
otazka = "rerank: per family x language, which programs enter the top 20 by gain that were not in the top 20 by the old rank min(gain, gain_diff) (gain_diff = gain - gain_shuffled), and does every plant of hruba_s3 (lamac_hruba --plant) stay rank 1 by gain? verdict: does any of those new programs read (page: test A) or read better at the true places of the row (prevword: test B)?"
mira = "A and B as in hruba_family_verdict (scripts/archive/lamac_verdict.py, same arguments, same code): A d = lexicon(text) - lexicon(shuffled words), READABLE when d > max(D_FLOOR, median + 3 x 1.4826 MAD) of the family x language's programs, here the morning's 20 by the old rank and the new ones together; B PASS when the true places beat all 20 permutations."
nula = "nezapsáno"
kontrola = "rerank: the s3b plants (k3 msh, A msh ins80) rank 1 by gain. verdict: the morning's plant checkpoints (verdict_*_plant*) for page, prevword_k0, prevword_k1; new plant jobs (verdictg_B_*_plant*) for the families the morning did not read. Prediction (written before the run) rerank: every plant rank 1 by gain too (plant gain 0.24 to 0.8 against rivals at most ~0.07); 10 to 15 of the top 20 by gain new in every cell, as the s3b null's one draw (sd 0.07 to 0.088) is as wide as the spread of the top gains; the new ones carry a gain_shuffled of about half their gain or more (gain the shuffling of the words does not take away). verdict: the new programs mostly noise: page A at most one READABLE per…"
skript = "scripts/archive/analysis/hruba_family_verdict_gain.py"
skripty = ["scripts/archive/analysis/hruba_family_verdict_gain.py"]
commit = "c61e1d9e"
verdikt = "ne / s výhradou"
vysledek = "ne. Čtení proti zamíchaným slovům (A): z top 20 podle ranku v 27 buňkách rodina × jazyk 13 z 540 nad prahem a čtou běhy jednotlivých písmen; z programů nových v top 20 podle zisku 0 z 93. π-nula míst (B, 20 permutací): planty 36 z 36, rukopis 22 ze 180 a 27 z 244 (11 až 12 %, jak dá výběr programů na pravém kole), zisky 0,0005 až 0,014 proti 0,004 až 0,07 u plantů. · I148: Nerozhodnuto (26. 10., I199: kontrola v režimu rukopisu by od F 0,4 neprošla; „nic nečte“ není informace o kole): Hrubá síla s3b, otočení na stránku (page) a z předchozího slova (prevword k0, k1, km1): žádný program nečte, ani podle ranku, ani podle zisku (A (čtení proti zamíchaným slovům): top 20 podle ranku 13 z 540 programů nad prahem, čtou běhy jednotlivých písmen; nových v top 20 podle zisku 0 z 93; B (π-nula, 20 permutací míst): plánty 36 z 36, rukopis 22 ze 180 (ranní výběr) a 27 z 244 (nové podle zisku), 11 až 12 %, jak dá výběr na pravém kole, zisky 0,0005 až 0,014 proti 0,004 až 0,07 u plantů)"
zdroj_vysledku = "docs/archiv/EXPERIMENTY_do_2026-10-29.md: Verdikt s3b pro page a prevword: nic nečte (I148); docs/fakta/fakta.toml I148"
fakta = ["I148"]
soubory = ["hruba_family_verdict_gain_jobs.txt", "hruba_family_verdict_gain_run.txt"]
data_v_gitu = true
vyplneno = "auto"
```

Verdikt s3b pro page a prevword: nic nečte (I148)

Hlavička vyplněná strojově při přesunu dat (29. 10. 2026, fáze D1): otázka, míra, nula a kontrola z docstringu skriptu, výsledek a verdikt z řádků FAKTA a zápisů pokusů, které soubory jmenují, datum a commit z gitu.

Soubory: [hruba_family_verdict_gain_jobs.txt](hruba_family_verdict_gain_jobs.txt), [hruba_family_verdict_gain_run.txt](hruba_family_verdict_gain_run.txt).
