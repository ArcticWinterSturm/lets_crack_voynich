# 2026-10-06 type_neighbours

```toml
jmeno = "type_neighbours"
datum = 2026-10-06
datum_zdroj = "git: commit bf736773, který přidal nejstarší soubor"
rodina = ""
co = "Mají časté tvary slov vlastní sousedy nad šev, a je to věc slova, nebo jeho tvaru?"
otazka = "Do common word types have neighbours of their own above the seam, and is it the word or its shape that has them?"
mira = "For the TOP commonest types u and the word v at distance d to the right inside the line (v among the TOP types or \"other\"): G = 2 * sum N(u, v) * ln(N(u, v) / E(u, v)), E the mean of the null. The tie is the excess of G over the null, in thousandths of a bit per occurrence of the TOP types; z against the sd of the null. Direction: how unequal N(u, v) and N(v, u) are, above the null."
nula = "The words permuted only among places whose word has the same key, inside the paragraph (or the page): edges first and last glyph (the seam, the null of order_beyond_seam.py) ending first glyph, the ending of word_parts and the last glyph frame beginning, first glyph of the core, ending and last glyph frame+e the same and the number of e (0, 1, 2 and more) A tie made by an arbitrary table is blind to glyphs and survives every key as far as words are still moved; a tie made by a rule on the shapes of neighbouring words dies when the null keeps the shape."
kontrola = "nezapsáno"
skript = "scripts/archive/analysis/type_neighbours.py"
skripty = ["scripts/archive/analysis/type_neighbours.py"]
commit = "bf736773"
verdikt = "slabé / s výhradou"
vysledek = "slabé. Míra vazbu nad šev ukazuje ve všech podobách textu a u všech rukou: časté tvary říkají o dalším slově 21 až 47 tisícin bitu na výskyt (3,5 až 18,7 odchylky), mezi plnými slovy 13 až 28. Z velké části ji ale dělají slova z okrajů řádku; mezi vnitřními slovy zbývá u ruky 1 18,1, ruky 2 29,8 a ruky 3 7,6 tisíciny bitu na pár. Původní tvrzení o třech čtvrtinách z tvaru neplatí. · F23: Časté tvary slov mají sousedy nad šev, ale z velké části to dělají slova z okrajů řádku, ne pořadí (150 nejčastějších tvarů, vazba na slovo o 1 / 2 / 3 místa dál nad nulou, která drží šev uvnitř odstavce, tisíciny bitu na výskyt, pět podob × ruce 1, 2, 3 a 2 s 3: 21 až 47 / −4 až 26 / 1 až 15 (u souseda 3,5 až 18,7 odchylky); mezi plnými slovy 13 až 28. Pod nulou uvnitř stránky 67,1 (ruce 2 a 3); tabulka slepá k tvaru v šesti rozdáních bez nul 124 až 145, se čtvrtinou nul 62 až 80, s polovinou 26 až 45. Pod jemnou nulou (rám a počet `e`; prohazuje 11 % míst) rukopis 6,6, tabulky 21 až 29 / 4 až 12 / 1 až 7)"
zdroj_vysledku = "docs/archiv/EXPERIMENTY_do_2026-10-29.md: Mají časté tvary slov vlastní sousedy nad šev, a je to věc slova, nebo jeho tvaru?; docs/fakta/fakta.toml F23"
fakta = ["F23"]
soubory = ["type_neighbours_run.txt"]
data_v_gitu = true
vyplneno = "auto"
```

Mají časté tvary slov vlastní sousedy nad šev, a je to věc slova, nebo jeho tvaru?

Hlavička vyplněná strojově při přesunu dat (29. 10. 2026, fáze D1): otázka, míra, nula a kontrola z docstringu skriptu, výsledek a verdikt z řádků FAKTA a zápisů pokusů, které soubory jmenují, datum a commit z gitu.

Soubory: [type_neighbours_run.txt](type_neighbours_run.txt).
