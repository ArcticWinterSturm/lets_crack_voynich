# 2026-10-25 wheel_coverage_bound

```toml
jmeno = "wheel_coverage_bound"
datum = 2026-10-25
datum_zdroj = "git: commit 6a6909af, který přidal nejstarší soubor"
rodina = ""
co = "Horní mez pokrytí rukopisu kolem (I188)"
otazka = "I140 says the best brute-force programs write 0.11 to 0.18 of the manuscript's pieces at one turn. Is that the turn model (one turn per page or word, one emit per program), or the wheel's inventory itself? Here every freedom is granted: any item, any turn, any contiguous substring of an item's text, chosen anew for every piece. What is left uncovered no program of the wheel can write; what is covered is only a ceiling."
mira = "share of units covered (a word takes the reading of the canon that leaves the fewest units uncovered, then the fewest pieces), share of words written whole, pieces per written word, the uncovered units by count. Inventories: single-sign items of ring 4 / of any ring, the row of 17, whole items, substrings of items up to length 1 / 2 / 3 / any, substrings per ring."
nula = "two kinds, 20 draws each: 'dealt' = the items' units dealt anew over items of the same lengths (breaks the word shape of the items, so it only shows that the items are words of the book, I88); 'book words' = every item replaced by a random word of hands 1 to 3 of the same length in units (keeps the shape, loses the wheel's own words): the fair null for \"does the wheel carry the text's longer pieces\"."
kontrola = "of the measure, not of the wheel: the wheel's own text (rings 1 and 3) under whole items must be 100 %; hand 2 with the units of every word shuffled must need more pieces than hand 2 as written."
skript = "scripts/analysis/kolo/wheel_coverage_bound.py"
skripty = ["scripts/analysis/kolo/wheel_coverage_bound.py"]
commit = "6a6909af"
verdikt = "platí"
vysledek = "inventář jednotek kola pokryje 98 až 99 % jednotek textu; delší kusy kolo nedává líp než náhodná slova knihy. Pět stránek / ruce 1 / 2 / 3 s libovolným podřetězcem: jednotky 98,9 / 98,3 / 98,1 / 97,4 %, celá slova 95,1 / 93,9 / 92,1 / 88,9 %; nepokryté jsou skoro jen varianty rodiny `a` (`ain`, `air`, `an`, `aiiin`; s rodinou `a` jako jedním znakem zbývá 0,2 až 0,8 %). Jednoznakové položky prstence 4 samy pokryjí 89 až 94 % jednotek, všechny jednoznakové položky 91 až 95 %, řada sedmnácti 84 až 88 %, celé položky 92 až 95 % jednotek a 67 až 81 % celých slov. Celé slovo se složí v průměru ze 2,02 / 1,82 / 1,93 / 1,96 kusů, nejdelší kus 3,06 až 3,12 jednotky. Proti kolu, kde je každá položka nahrazená náhodným slovem rukou 1 až 3 stejné délky (20 losů), kolo f57v nevyčnívá: pět stránek z +0,7 (kusů na slovo) a −0,9 (nejdelší kus), ruka 2 z +4,8 a −3,7, tedy kolo je horší (jeho slova jsou v knize vzácná, I84, I182). Nula s rozdanými jednotkami dává z −7,0 a +8,6, ale měří jen to, že položky kola jsou stavěné jako slova knihy (I88). · I188: Horní mez pokrytí rukopisu kolem při volné volbě položky, otočení a podřetězce: inventář jednotek kola pokryje 98 až 99 % jednotek textu, delší kusy kolo nedává líp než náhodná slova knihy; pokrytí programů 0,11 až 0,18 (I140) je model otočení a výstupu, ne inventář (pět stránek / ruce 1 / 2 / 3: jednotky 98,9 / 98,3 / 98,1 / 97,4 %, celá slova 95,1 / 93,9 / 92,1 / 88,9 %; nepokryté skoro jen `ain`, `air`, `an`, `aiiin` (s rodinou `a` jako je…"
zdroj_vysledku = "docs/archiv/EXPERIMENTY_do_2026-10-29.md: Horní mez pokrytí rukopisu kolem (I188); docs/fakta/fakta.toml I188"
fakta = ["I188"]
soubory = ["wheel_coverage_bound_run.txt"]
data_v_gitu = true
vyplneno = "auto"
```

Horní mez pokrytí rukopisu kolem (I188)

Hlavička vyplněná strojově při přesunu dat (29. 10. 2026, fáze D1): otázka, míra, nula a kontrola z docstringu skriptu, výsledek a verdikt z řádků FAKTA a zápisů pokusů, které soubory jmenují, datum a commit z gitu.

Soubory: [wheel_coverage_bound_run.txt](wheel_coverage_bound_run.txt).
