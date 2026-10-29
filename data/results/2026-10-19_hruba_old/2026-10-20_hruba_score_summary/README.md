# 2026-10-20 hruba_score_summary

```toml
jmeno = "hruba_score_summary"
datum = 2026-10-20
datum_zdroj = "git: commit 216e7c8e, který přidal nejstarší soubor"
rodina = "hruba_old"
co = "Skóre s2 hrubé síly nevidí částečnou šifru (I140)"
otazka = "does the score find a plant that the program writes only in part (foreign pieces), and how large is the manuscript's statistic against the null text under s3?"
mira = "per control section: the planted program's rank among the annealed programs by lamac_hruba.ranking_score (s2: min(gain, vs single); s3: gain per written piece; nsh: the smaller of that gain and that gain less the same program's gain on the shuffled text), recomputed from the rows, so runs cut by the time limit get a rank too. Per manuscript section: the distribution of the ranking statistic over its annealed programs."
nula = "s3: the regrouped null of each program; nsh: the same program on the text with its words shuffled across the lines; \"s3 null\" section: the s6 sample's words shuffled across its pages."
kontrola = "the plant sections themselves (program A = k2 opposite prev proj_above + prev prev proj_below)."
skript = "scripts/archive/hruba_score_summary.py"
skripty = ["scripts/archive/hruba_score_summary.py"]
commit = "216e7c8e"
verdikt = "platí"
vysledek = "platí, s2 je na částečnou šifru slepé. Replace F 0,4: A rank 1 z 60 (vs single +0,164, 10/16 písmen klíče); F 0,5: rank 5 z 59 a 4 z 61 (prevword); F 0,7: rank 20 z 62 (otočení na stránku), 38 z 60 (prevword), indikátor useknutý limitem (z řádků 32 z 63), druhý stupeň vrátí 6/16 písmen a nic nečte. Insert F 0,7 (useknuto po 7 200 s): z řádků rank 2 z 47 a 2 z 62; v podobě rukopisu s2 rank 2 z 48 (zisk +0,062, vs single +0,339), s3 rank 1 z 16 (zisk +0,297). Proč: zahozený kus stojí D = 3,919 bitu; A píše v otočení 0,185 kusů a má 3,898 bitu na kus (nula 3,921), tabulkový `k2 quarter proj_above` píše 0,837 kusů a má 3,715 (nula 3,797), protože krátký pokrytý kus s volným klíčem stojí jen o ~0,2 bitu míň než D. Pravý program, který píše méně než (D − 3,715) / (D − 3,289) ≈ 0,32 kusů v otočení, tedy nevyhraje ani s pravým klíčem (3,289 = písmena na napsaný kus s pravým klíčem); A na rukopisu píše v otočení 0,112 (stránka) a 0,181 (prevword) kusů. Žíhání řídký signál nedohledá: pravý klíč 3,924 bitu na kus, žíhaný 3,898 (lepší skóre než pravda), 10/16 písmen, 20 000 i 200 000 tahů stejně. Plant měl navíc špatný tvar: jedno latinské slovo na slovo rukopisu dává 18,68 glyfu na slovo proti 4,61 v rukopisu (4,52 u prevword); v podobě rukopisu (délky slov v kusech, jeden latinský proud přes hranice slov) 7,64 při F 0 a 5,91 při F 0,7."
zdroj_vysledku = "docs/archiv/EXPERIMENTY_do_2026-10-29.md: Skóre s2 hrubé síly nevidí částečnou šifru (I140)"
fakta = []
soubory = ["hruba_score_summary_run.txt"]
data_v_gitu = true
vyplneno = "auto"
```

Skóre s2 hrubé síly nevidí částečnou šifru (I140)

Hlavička vyplněná strojově při přesunu dat (29. 10. 2026, fáze D1): otázka, míra, nula a kontrola z docstringu skriptu, výsledek a verdikt z řádků FAKTA a zápisů pokusů, které soubory jmenují, datum a commit z gitu.

Soubory: [hruba_score_summary_run.txt](hruba_score_summary_run.txt).
