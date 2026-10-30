# 2026-10-26 neighbour_wheel_steps

```toml
jmeno = "neighbour_wheel_steps"
datum = 2026-10-26
datum_zdroj = "git: commit 0bd3d88e, který přidal nejstarší soubor"
rodina = ""
co = "Žvatlání jako krok na kole (I213)"
otazka = "Every two neighbouring words of a line whose edit distance in units of the wheel's alphabet is 1 or 2 (every reading per occurrence; the pair takes the readings and the alignment with the fewest edits and, among those, the most named steps). Every edit is one of N neighbour: a unit replaced by the unit of a neighbouring mark: two marks next to each other on one ring (the facing units, last of the one and first of the next; ring 2 is the row of seventeen, so neighbouring places of the row are in), or the two units of a two-unit mark (vs, yf, vo, @169;v); O opposite: a unit replaced by the unit of a mark opposite it on the same ring (180 degrees within 180 / items of the ring, half the mean a…"
mira = "geo = (N + O) / edits over the near pairs of a text; beside it step = (N + O + E + G) / edits, the share of every class, the share of near pairs among neighbouring pairs and of repeats (distance 0, no edit)."
nula = "(a) the wheel with its items dealt anew among the places (rings 1, 3, 4 each permuted; ring 2 one permutation of the seventeen places applied to all four copies, so the row stays four copies of one row), 20 draws: the same pairs, the same code, z of geo. Breaks the geometry, keeps the stock. E and G do not move under it. (b) the words dealt anew inside every page (as box.control's null \"words in page\"), 20 draws: the neighbourhood, or the page's vocabulary? z of the near share and of the class shares. (c) Timm's self-citation (Timm 2014, Timm and Schinner 2020; as the project's self_citation.py has it, there was no network to check their text): the second word of every near pair is the firs…"
kontrola = "box.control: the plant is Latin under plant W on the lines of hand 2 (seam start phi 0.5, 4 % local errors) with a frame unit in front of every word that walks one step on the wheel per word (a random N or O neighbour of the frame before; a line starts anywhere), so a repeated plain word gives nearly the same cipher word. Negative \"timm\": the same, the frame drawn anew at random every word (as many small changes, random). Also plant W without frame (substitution), the box's noise, the plant's words dealt across the text. The rule, the prediction and the named hypotheses are registered before anything is measured."
skript = "scripts/analysis/lavice/neighbour_wheel_steps.py"
skripty = ["scripts/analysis/lavice/neighbour_wheel_steps.py"]
commit = "0bd3d88e"
verdikt = "slabé / s výhradou"
vysledek = "slabé, kontrola neprošla (plant 2 z 5). Žvatlání je místní (blízké sousední dvojice 0,18 až 0,21, f66r 0,17, nad slovy přeházenými ve stránce z +3,4 až +11,1); geometrie kola v nich ne (z −0,7 až −1,5); záměna šibenic proti libovolným změnám z +19 až +30. „Naproti“ stojí jen na dvojici `okeey`/`okey`. · I213: Žvatlání jako krok na kole: skoro stejná sousední slova (editační vzdálenost 1 až 2) jsou místní, ne slovník stránky; jejich změny nejsou sousední ani protější položky kola víc než na přeházeném kole; záměna šibenic častá. Kontrola neprošla, slabé (blízké sousední dvojice ruce 0,207 / 0,193 / 0,184, f66r 0,169, slova přeházená ve stránce 0,174 / 0,173 / 0,145 / 0,113 (z +7,9 / +5,6 / +11,1 / +3,4), latina (plant) 0,0025; geo proti přeházenému kolu z −0,70 / −0,92 / −1,18 / −1,51; G proti Timmovým libovolným změnám z +19,2 / +27,3 / +29,5, f66r +2,9; naproti (`okeey`/`okey`) z +2,7 / +4,6 / +7,7, bez dvojic s `okey`/`okeey` −0,2 / −0,3 / +0,4; `qo` ve čtvrtině `qokar` −0,2 / −0,1 / −1,6)"
zdroj_vysledku = "docs/archiv/EXPERIMENTY_do_2026-10-29.md: Žvatlání jako krok na kole (I213); docs/fakta/fakta.toml I213"
fakta = ["I213"]
soubory = ["neighbour_wheel_steps_run.txt"]
data_v_gitu = true
vyplneno = "auto"
```

Žvatlání jako krok na kole (I213)

Hlavička vyplněná strojově při přesunu dat (29. 10. 2026, fáze D1): otázka, míra, nula a kontrola z docstringu skriptu, výsledek a verdikt z řádků FAKTA a zápisů pokusů, které soubory jmenují, datum a commit z gitu.

Soubory: [neighbour_wheel_steps_run.txt](neighbour_wheel_steps_run.txt).
