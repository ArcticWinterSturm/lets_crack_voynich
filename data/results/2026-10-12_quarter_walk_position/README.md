# 2026-10-12 quarter_walk_position

```toml
jmeno = "quarter_walk_position"
datum = 2026-10-12
datum_zdroj = "git: commit e3166345, který přidal nejstarší soubor"
rodina = ""
co = "Jde čtvrtina kola po řádku dopředu?"
otazka = "Place or state: does the forward drift of the classes E -> EA -> A along the line (scripts/archive/analysis/quarter_walk.py) survive a null that keeps the place of every word in its line? Words are exchanged between lines of the same hand only at the same position (counted from the start, positions 1..5, the first word left out; separately from the end, positions -6..-2), 100 draws; the measure is the share of forward steps among the steps where the class changes. If the drift vanishes, the class depends on the place in the line and not on the words written before. Lines of seven words and more, hands 1, 2, 3 and all, label_pages as written, e = the glyph `e` only."
mira = "nezapsáno"
nula = "nezapsáno"
kontrola = "nezapsáno"
skript = "scripts/archive/analysis/quarter_walk_position.py"
skripty = ["scripts/archive/analysis/quarter_walk_position.py"]
commit = "e3166345"
verdikt = "slabě ano"
vysledek = "slabě ano, ale je to místo v řádku, ne stav: z kroků, kde se třída mění, jde dopředu 53,4 % (nula 50,0 ± 0,3 %, z +11; ruka 1 56 %, ruka 2 52,5 %, ruka 3 53 %), proti nule držící šev z +13,5, kontrola 92 %. S nulou držící místo v řádku náklon zmizí (z −2,0 až +0,9), třída slova závisí na jeho místě v řádku, ne na slovech před ním."
zdroj_vysledku = "remotefox/remotefox_analyza_kola_pokusy.md: Jde čtvrtina kola po řádku dopředu?"
fakta = []
soubory = ["quarter_walk_position_run.txt"]
data_v_gitu = true
vyplneno = "auto"
```

Jde čtvrtina kola po řádku dopředu?

Hlavička vyplněná strojově při přesunu dat (29. 10. 2026, fáze D1): otázka, míra, nula a kontrola z docstringu skriptu, výsledek a verdikt z řádků FAKTA a zápisů pokusů, které soubory jmenují, datum a commit z gitu.

Soubory: [quarter_walk_position_run.txt](quarter_walk_position_run.txt).
