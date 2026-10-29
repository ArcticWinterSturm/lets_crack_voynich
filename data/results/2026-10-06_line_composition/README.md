# 2026-10-06 line_composition

```toml
jmeno = "line_composition"
datum = 2026-10-06
datum_zdroj = "git: commit 400b0e80, který přidal nejstarší soubor"
rodina = ""
co = "Má řádek skladbu, jakou by nechal text přeházený uvnitř řádku?"
otazka = "Does a line have a composition that a text transposed inside the line would leave?"
mira = "Inner words of a line. Every word is given a class (the word itself, or a piece of it); the counts of the TOP commonest classes per line; their covariance over the lines minus the covariance under the null, scaled by the mean counts. The smallest eigenvalue is the most balanced mix of classes there is (-1 would be a mix whose count per line never varies), the largest the mix that goes together most (the colour of the line). z against the same of the shuffled texts. A mix is balanced when its classes take turns (vowels and consonants) and also when two classes always come together and the mix is their difference (q and u; the two halves of a word written with a space), so for the words of th…"
nula = "The words permuted among the inner places of the page: the page and the lengths of the lines stay, what a line is made of goes. A second null permutes only among places whose word has the same number of glyphs: a line is filled to the margin, long words leave room for fewer, and that balance is no cipher."
kontrola = "nezapsáno"
skript = "scripts/archive/analysis/line_composition.py"
skripty = ["scripts/archive/analysis/line_composition.py"]
commit = "400b0e80"
verdikt = ""
vysledek = "Kus slova s málo třídami (koncovka, začátek, druhý znak) písmeno nenese při žádném pořadí slov v řádku, u žádné ruky: nejmenší vlastní číslo rukopisu −0,07 až −0,27 (od −4,6 do +1,2 odchylky), zasazená tabulka −0,42 až −0,69. O tabulce přes celá slova míra nerozhodne: obarvená tabulka dá −0,459 (3,7 odchylky), tolik co rukopis (−0,432; 2,8). · Trasa přes 17 poloh a 4 čtvrtiny padá; prohazování po dvou, po čtyřech a obrácený řádek padají pro tabulku „písmeno na slovo“ do 45 % nul; volné přeházení slov v řádku je otevřené a od postupu bez paměti ho měření neodliší. Měří se pořadí slov, čtení středu jako úpravy slova (krok 2) tím změřené není. · F28: Skladba řádku: kus slova s málo třídami (koncovka, začátek, druhý znak) není v řádku vyvážený tak, jak by ho nechala písmena, u žádné ruky a při jakémkoli pořadí slov v řádku; o tabulce přes celá slova míra nerozhodne (nejmenší vlastní číslo kovariance počtů tříd na řádek nad nulou, která slova prohazuje mezi vnitřními místy stránky (odchylky), ruce 2 a 3 / 1 / 2 / 3, text, jak je psán: koncovka −0,172 (−2,0) / −0,168 (0,4) / −0,230 (−1,9) / −0,165 (1,1); začátek −0,095 (−0,7) / −0,092 (0,7) / −0,146 (−1,5) / −0,074 (1,2); druhý znak −0,199 (−4,6) / −0,200 (−1,1) / −0,265 (−3,7) / −0,195 (−0,8); jádro −0,314 (−1,5) / −0,315 (−0,4) / −0,340 (−1,4) / −0,332 (0,6); celá slova −0,432 (−2,8) / −0,397 (0,0) / −0,462 (−3,0) / −0,475 (−2,6), pod nulou hlídající délku slov −0,466 (−6,0) u rukou 2 a 3 (směs `qokain` proti `chckhy`, `chey`, `…"
zdroj_vysledku = "docs/archiv/EXPERIMENTY_do_2026-10-29.md: Má řádek skladbu, jakou by nechal text přeházený uvnitř řádku?; remotefox/remotefox_analyza_kola_pokusy.md: Je střed kola návod k přeskládání slov?; docs/fakta/fakta.toml F28"
fakta = ["F28"]
soubory = ["line_composition_run.txt"]
data_v_gitu = true
vyplneno = "auto"
```

Má řádek skladbu, jakou by nechal text přeházený uvnitř řádku?

Hlavička vyplněná strojově při přesunu dat (29. 10. 2026, fáze D1): otázka, míra, nula a kontrola z docstringu skriptu, výsledek a verdikt z řádků FAKTA a zápisů pokusů, které soubory jmenují, datum a commit z gitu.

Soubory: [line_composition_run.txt](line_composition_run.txt).
