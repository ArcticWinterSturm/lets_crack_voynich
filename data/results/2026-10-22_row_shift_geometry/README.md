# 2026-10-22 row_shift_geometry

```toml
jmeno = "row_shift_geometry"
datum = 2026-10-22
datum_zdroj = "git: commit d1564fd7, který přidal nejstarší soubor"
rodina = ""
co = "Geometrie řady: `o l r k t` na místech 0, 1, 3, 6, 10 (I157)"
otazka = "(A) geometry of the row x the pairs of the text: is the distribution of place(next) - place(this) mod 17 over neighbouring glyphs inside a word peaked on {1, 3, 6, 10} (or the complements {16, 14, 11, 7}) on the real row, above the shuffled rows? Which sign pairs carry each shift? (B) a growing step from the start of the word: is place(glyph k) - place(glyph 0) mod 17 = 1, 3, 6, 10 for k = 1, 2, 3, 4 (the triangular sequence), above the shuffled rows? B1 counts glyph positions as written (pairs with an off-row glyph at 0 or k dropped), B2 drops the off-row glyphs first. Variant from the start of the line: L1 the stream of glyphs of the line (the canonical reading of every word), L2 the firs…"
mira = "the share of every shift d in 0..16 (weighted pairs); for (A) the share of the set {1,3,6,10} and of its complements; for (B) the share of T_k at k. z = (real - mean of shuffled) / sd of shuffled, rank among them."
nula = "19 shuffled rows: one permutation of the 17 places, solver_kolo.text_of(\"wheel<i>\") with solver_kolo.SEED, the very wheels of the motion solver. The text stays the same, so the null keeps every pair of the text."
kontrola = "planted texts on the real row, half of the words of the manuscript (hands 1-3, clean) replaced by machine words of the same glyph length, scribe errors local (4 % a glyph a wrong sign of the row, 2 % a glyph left out): plant_grow (glyph k at start + T_k, start random a word: the step grows +1, +2, +3 ...) must be found by (B) at every k and shows (A) as the increments 1, 2, 3, 4, not as 1, 3, 6, 10; plant_pairs (the next place = this place + D[sign], D a fixed random table from {2, 4, 5, 9, 12, 13}) must be found by (A) on its D values and not by (B) beyond k = 1. An empty place of the row writes an off-row placeholder."
skript = "scripts/archive/analysis/row_shift_geometry.py"
skripty = ["scripts/archive/analysis/row_shift_geometry.py"]
commit = "d1564fd7"
verdikt = "vlastnost kola, ne textu / platí"
vysledek = "vlastnost kola, ne textu. Posuny 1, 3, 6, 10, které se solver M3a naučil, nesou dvojice `ol` (90 až 98 %), `or` (91 až 99 %), `ok` (96 až 99 %), `ot` (86 až 96 %): `o` stojí v řadě na místě 0, `l`, `r`, `k`, `t` na 1, 3, 6, 10 (trojúhelníková čísla). Sada posunů {1, 3, 6, 10} na pravé řadě nevyčnívá nad 19 zamíchanými řadami (0,173 až 0,206 proti mediánu 0,148 až 0,182, z −0,1 až +0,2) a rostoucí krok od začátku slova text nemá (z −1,2 až +1,8). Otázka, zda je to záměr: analýza kola, řada sedmnácti. · I157: Řada sedmnácti: `o l r k t` na místech 0, 1, 3, 6, 10 (trojúhelníková čísla) je vlastnost kola, ne textu; posuny 1, 3, 6, 10 solveru jsou dvojice `ol`, `or`, `ok`, `ot` (posun 1 nese `ol` 90 až 98 %, 3 `or` 91 až 99 %, 6 `ok` 96 až 99 %, 10 `ot` 86 až 96 %; sada {1, 3, 6, 10} 0,173 až 0,206 proti mediánu 19 zamíchaných řad 0,148 až 0,182 (z −0,1 až +0,2); rostoucí krok od začátku slova z −1,2 až +1,8)"
zdroj_vysledku = "docs/archiv/EXPERIMENTY_do_2026-10-29.md: Geometrie řady: `o l r k t` na místech 0, 1, 3, 6, 10 (I157); docs/fakta/fakta.toml I157"
fakta = ["I157"]
soubory = ["row_shift_geometry_run.txt"]
data_v_gitu = true
vyplneno = "auto"
```

Geometrie řady: `o l r k t` na místech 0, 1, 3, 6, 10 (I157)

Hlavička vyplněná strojově při přesunu dat (29. 10. 2026, fáze D1): otázka, míra, nula a kontrola z docstringu skriptu, výsledek a verdikt z řádků FAKTA a zápisů pokusů, které soubory jmenují, datum a commit z gitu.

Soubory: [row_shift_geometry_run.txt](row_shift_geometry_run.txt).
