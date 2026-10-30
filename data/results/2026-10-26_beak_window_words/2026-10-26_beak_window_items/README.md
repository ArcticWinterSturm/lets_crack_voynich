# 2026-10-26 beak_window_items

```toml
jmeno = "beak_window_items"
datum = 2026-10-26
datum_zdroj = "git: commit b8fbd7b4, který přidal nejstarší soubor"
rodina = "beak_window_words"
co = "Zobáčky prstence 1 jako výstupní sekce knihy (I231)"
otazka = "Ring 1 carries three `v`: at 308.2 degrees (the start, `v saly soeos`), at 332.4 (`vs ar okees ... karody`) and at 195.5 (`v r okeey daram qokar okal okal d o l shkeal dydas o k sher saiin`); `qokar` after the third is the only `q` on the whole wheel and stands at the start of the row's fourth quarter. RemoteFox (26 Oct 2026): \"maybe the beaks separate output sections ... that is why so unusually much qo comes out there\". Does every section of the book (herbal A, herbal B, astro, baths, pharma, recipes) read as pieces of one stretch of the wheel between two beaks more than of the others?"
mira = "for a section and a stretch: the share of word tokens (canon readings with every alternative; a leading q dropped, q taken as a sign, not a piece; words under MIN_UNITS units out) that read as 1 or 2 pieces of the stretch. A piece is a run of MIN_RUN or more units of an item of rings 1, 3, 4 (the whole item or a part of it) lying inside the stretch's arc, in every reading of its units; one-unit items (`o`, `l`, `r`, `d` ...) are not pieces. With --pieces whole a piece is a whole item (every reading of its units; one-unit items in), so a word is one item or two items one after the other: rarer and more specific (U3 holds `okeey`, `okal`, `qokar`: the baths' qokeey x78, qokal x102, qokar x45)…"
nula = "(a) the same arc width at every shift of STEP degrees round the wheel: the value at each, z and rank of the real stretch among them; (b) the words dealt between the sections at the real stretch (DEALS deals, the sizes held): z deal of the share."
kontrola = "plant: herbal B with PLANT_SHARE of its tokens replaced by random words of 1 or 2 pieces of U3, against the other sections; at U3 it must be first among the shifts with z >= 3, at U1 and U2 inside them (z < 2)."
skript = "scripts/analysis/kolo/beak_window_words.py"
skripty = ["scripts/analysis/kolo/beak_window_words.py"]
commit = "b8fbd7b4"
verdikt = "nerozhodnuto / s výhradou"
vysledek = "nerozhodnuto, kontrola neprošla v žádné podobě. Kusy: plant z 1,95 (rank 2), lázně U3 z 1,41, recepty U3 z 1,51. Celé položky: plant z 2,63, první ze 73 posunů (práh z 3); recepty U3 z 2,24 (rank 1), lázně U3 z 0,94. Vedle: slova `qo-` lázní (bez `q`) z celých položek U3 0,21 proti 0,12 ± 0,04 posunů, první ze 73 (z +2,06); ostatní slova lázní z +0,85. Sedí na RemoteFoxovo „`qo` z U3“, pod neprošlou kontrolou to ale nic neváží. · I231: Zobáčky prstence 1 jako hranice výstupních sekcí knihy: nerozhodnuto. Tři `v` (308,25°, 332,35°, 195,5°) dělí kolo na úseky U1 až U3; že sekce knihy bere kusy hlavně z jednoho úseku, test nerozliší. Slova `qo-` lázní z celých položek úseku U3 (`qokar`, `okeey`, `okal`) jsou první ze 73 posunů, pod neprošlou kontrolou. (kusy: plant z 1,95 (rank 2), lázně U3 z 1,41; celé položky: plant z 2,63 (rank 1, práh 3), recepty U3 z 2,24 (rank 1), lázně U3 z 0,94; `qo-` slova lázní 0,21 proti 0,12 ± 0,04 posunů (z +2,06), ostatní slova z +0,85)"
zdroj_vysledku = "docs/archiv/EXPERIMENTY_do_2026-10-29.md: Zobáčky prstence 1 jako výstupní sekce knihy (I231); docs/fakta/fakta.toml I231"
fakta = ["I231"]
soubory = ["beak_window_items_run.txt"]
data_v_gitu = true
vyplneno = "auto"
```

Zobáčky prstence 1 jako výstupní sekce knihy (I231)

Hlavička vyplněná strojově při přesunu dat (29. 10. 2026, fáze D1): otázka, míra, nula a kontrola z docstringu skriptu, výsledek a verdikt z řádků FAKTA a zápisů pokusů, které soubory jmenují, datum a commit z gitu.

Soubory: [beak_window_items_run.txt](beak_window_items_run.txt).
