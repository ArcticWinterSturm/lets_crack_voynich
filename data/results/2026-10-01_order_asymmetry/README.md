# 2026-10-01 order_asymmetry

```toml
jmeno = "order_asymmetry"
datum = 2026-10-01
datum_zdroj = "mtime nejstaršího souboru (v gitu až od počátečního importu 3c3488a4)"
rodina = ""
co = "Má pořadí slov směr?"
otazka = "Does the order of neighbouring words have a direction?"
mira = "inside lines, on words without their prefix (the prefix follows the previous word's end, which would fake a direction): - order asymmetry: over all unordered pairs {u, v} of different words seen together at least MINIMUM times, sum |n(u,v) - n(v,u)| / sum (n(u,v) + n(v,u)), minus the value expected when every pair is a fair coin, - the same for pairs within one edit of each other, - direction of single-glyph changes: for neighbours that differ by one inserted, deleted or replaced glyph, the same asymmetry over the kind of change (e.g. \"e inserted\" against \"e deleted\")."
nula = "nezapsáno"
kontrola = "nezapsáno"
skript = "scripts/archive/analysis/order_asymmetry.py"
skripty = ["scripts/archive/analysis/order_asymmetry.py"]
commit = "3c3488a4"
verdikt = "platí"
vysledek = "platí. Asymetrie B 0,176, A 0,138; 503 textů nejméně 0,37, medián 0,59. · F14: Pořadí slov má slabý směr, z poloviny daný švem (asymetrie pořadí dvojic (bez předpon): B 0,176, A 0,138; zamíchané v řádku −0,01 až −0,02; `gen_a` 0,095; 503 textů nejméně 0,37, medián 0,59. Nejjednosměrnější dvojice jsou rozdělené kousky (`or ain` 64/3, `s ain` 41/3), dvojice podle švu (`ol chedy` 46/11) a v A `X dain` (`chol dain` 49/13). Změny o jeden znak mezi sousedy směr skoro nemají (0,06–0,09; +`e` 112 / −`e` 91))"
zdroj_vysledku = "docs/archiv/EXPERIMENTY_do_2026-10-29.md: Má pořadí slov směr?; docs/fakta/fakta.toml F14"
fakta = ["F14"]
soubory = ["order_asymmetry.tsv"]
data_v_gitu = true
vyplneno = "auto"
```

Má pořadí slov směr?

Hlavička vyplněná strojově při přesunu dat (29. 10. 2026, fáze D1): otázka, míra, nula a kontrola z docstringu skriptu, výsledek a verdikt z řádků FAKTA a zápisů pokusů, které soubory jmenují, datum a commit z gitu.

Soubory: [order_asymmetry.tsv](order_asymmetry.tsv).
