# 2026-10-20 hruba_s2_family_best

```toml
jmeno = "hruba_s2_family_best"
datum = 2026-10-20
datum_zdroj = "git: commit 216e7c8e, který přidal nejstarší soubor"
rodina = "hruba_old"
co = "Skóre s2 hrubé síly nevidí částečnou šifru (I140)"
otazka = "how far does the best program of each s2 family get above reading without the wheel, and does any reach the reading threshold +0.40?"
mira = "per annealed program: vs single (bits per piece without the wheel less with it) and the ranking score of s2, min(gain over the null, vs single); programs whose output does not depend on the turn (turn_matters false, a fixed table) are dropped first, as lamac_hruba_rank does."
nula = "the s2 null of each program (the same program on the wheel with each ring's texts shuffled)."
kontrola = "none here; the plants of these families are the hruba_plant_* checkpoints, which are skipped. Score s2 does not see a plant the program writes only in part (data/results/2026-10-19_hruba_old/2026-10-20_hruba_score_summary/hruba_score_summary_run.txt), so these numbers rule nothing out."
skript = "scripts/archive/hruba_s2_family_best.py"
skripty = ["scripts/archive/hruba_s2_family_best.py"]
commit = "216e7c8e"
verdikt = "platí"
vysledek = "platí, s2 je na částečnou šifru slepé. Replace F 0,4: A rank 1 z 60 (vs single +0,164, 10/16 písmen klíče); F 0,5: rank 5 z 59 a 4 z 61 (prevword); F 0,7: rank 20 z 62 (otočení na stránku), 38 z 60 (prevword), indikátor useknutý limitem (z řádků 32 z 63), druhý stupeň vrátí 6/16 písmen a nic nečte. Insert F 0,7 (useknuto po 7 200 s): z řádků rank 2 z 47 a 2 z 62; v podobě rukopisu s2 rank 2 z 48 (zisk +0,062, vs single +0,339), s3 rank 1 z 16 (zisk +0,297). Proč: zahozený kus stojí D = 3,919 bitu; A píše v otočení 0,185 kusů a má 3,898 bitu na kus (nula 3,921), tabulkový `k2 quarter proj_above` píše 0,837 kusů a má 3,715 (nula 3,797), protože krátký pokrytý kus s volným klíčem stojí jen o ~0,2 bitu míň než D. Pravý program, který píše méně než (D − 3,715) / (D − 3,289) ≈ 0,32 kusů v otočení, tedy nevyhraje ani s pravým klíčem (3,289 = písmena na napsaný kus s pravým klíčem); A na rukopisu píše v otočení 0,112 (stránka) a 0,181 (prevword) kusů. Žíhání řídký signál nedohledá: pravý klíč 3,924 bitu na kus, žíhaný 3,898 (lepší skóre než pravda), 10/16 písmen, 20 000 i 200 000 tahů stejně. Plant měl navíc špatný tvar: jedno latinské slovo na slovo rukopisu dává 18,68 glyfu na slovo proti 4,61 v rukopisu (4,52 u prevword); v podobě rukopisu (délky slov v kusech, jeden latinský proud přes hranice slov) 7,64 při F 0 a 5,91 při F 0,7. · I140: Skóre s2 hrubé síly nevidí částečnou šifru: zasazený program, který píše jen část kusů, prohraje s tabulkou, která pokrytý kus dostane skoro za…"
zdroj_vysledku = "docs/archiv/EXPERIMENTY_do_2026-10-29.md: Skóre s2 hrubé síly nevidí částečnou šifru (I140); docs/fakta/fakta.toml I140"
fakta = ["I140"]
soubory = ["hruba_s2_family_best_run.txt"]
data_v_gitu = true
vyplneno = "auto"
```

Skóre s2 hrubé síly nevidí částečnou šifru (I140)

Hlavička vyplněná strojově při přesunu dat (29. 10. 2026, fáze D1): otázka, míra, nula a kontrola z docstringu skriptu, výsledek a verdikt z řádků FAKTA a zápisů pokusů, které soubory jmenují, datum a commit z gitu.

Soubory: [hruba_s2_family_best_run.txt](hruba_s2_family_best_run.txt).
