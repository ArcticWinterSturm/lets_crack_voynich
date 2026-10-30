# 2026-10-26 q_quarter_sign

```toml
jmeno = "q_quarter_sign"
datum = 2026-10-26
datum_zdroj = "git: commit 1fc59f45, který přidal nejstarší soubor"
rodina = ""
co = "`q` jako přechod do další čtvrtiny řady (I232)"
otazka = "The only `q` on the wheel (`qokar`, ring 1) stands at the start of the row's fourth quarter, right after the row's `172` (the controller's hypothesis, 26 Oct 2026): is `q` written when the beak crosses from one quarter of the row into the next? Three readouts on the manuscript, by hand, nothing built on the wheel."
mira = "(a) after `qo` the units should follow the row forward from place 1: among adjacent pairs of row letters inside a word (o l d v x k m f p t y e; r left out, it stands at two places and is often confused with s; the numbered signs have no letter), the share whose second letter stands 1 to 8 places clockwise from the first; value = that share in qo- words (after the q o) minus the share in o- words (after the o). (b) if q marks a crossing and the beak moves a fixed amount per letter (or per unit), the distances between the starts of consecutive q words in a line, in letters (units), fall on one phase mod 17: the Rayleigh R of the distances mod 17 (0 = no phase, 1 = all one phase); value = R.…"
nula = "(a) the units of every word after its qo / o dealt at random inside the word (DRAWS draws); (b), (c) the words of every line dealt at random inside the line (DRAWS draws). z and excess per row."
kontrola = "plant for (b): hand 2 with every q dropped and a q put before the word in which the running count of letters crosses a multiple of 17: R must be >= 0.5 and z >= 3. (a) and (c) have no plant: their rows can give \"holds\" or \"weak\", never \"no\". Prediction (written before the run) the plant as the control says. (a): no difference, |z| < 2 (the row's order is not visible in the words, I145 found the seam, not the order); (b): R inside the nulls, |z| < 2, in both letters and units (a step of one place per letter would make 17 the period of the whole text, and nobody has seen it); (c): -y 1.7 x as D4 says, z >= 3 in hands 2 and 3; -e under 1.2 x: the letter, not the quarter."
skript = "scripts/analysis/q/q_quarter_sign.py"
skripty = ["scripts/analysis/q/q_quarter_sign.py"]
commit = "1fc59f45"
verdikt = "nepodpořeno / s výhradou"
vysledek = "nepodpořeno. (a) po `qo` jdou jednotky dopředu méně než po `o`: z −1,6 / −6,5 / −7,7 (síla 1,00, „ne“). (b) v písmenech perioda 17 není: z 1,4 / 0,6 / 0,5 (ruce 2 a 3 „ne“ při síle 0,98 a 0,99); plant R 0,64, z 32,4. (c) `qo-` po `-y` 1,59 / 1,68 / 1,78× (z 11,6 / 28,8 / 24,8), po `-e` 0,72 / 0,50 / 0,46× na 32 / 21 / 25 párech: vazba je hláska `y` (D4), ne konec čtvrtiny. · I232: `q` jako značka přechodu do další čtvrtiny řady nepodpořeno: po `qo` nejdou jednotky po řadě dopředu víc než po `o` (méně), vzdálenosti mezi `q`-slovy v písmenech nemají periodu 17; `qo-` po `-y` je hláska `y`, `-e` (místo 16) nic nepřidá. ((a) z −1,6 / −6,5 / −7,7 (síla 1,00); (b) R v písmenech z 1,4 / 0,6 / 0,5, v jednotkách 1,5 / 4,7 / 4,2 (nevyložené); (c) `qo-` po `-y` 1,59 / 1,68 / 1,78× (z 11,6 / 28,8 / 24,8), po `-e` 0,72 / 0,50 / 0,46× (32 / 21 / 25 párů))"
zdroj_vysledku = "docs/archiv/EXPERIMENTY_do_2026-10-29.md: `q` jako přechod do další čtvrtiny řady (I232); docs/fakta/fakta.toml I232"
fakta = ["I232"]
soubory = ["q_quarter_sign_run.txt"]
data_v_gitu = true
vyplneno = "auto"
```

`q` jako přechod do další čtvrtiny řady (I232)

Hlavička vyplněná strojově při přesunu dat (29. 10. 2026, fáze D1): otázka, míra, nula a kontrola z docstringu skriptu, výsledek a verdikt z řádků FAKTA a zápisů pokusů, které soubory jmenují, datum a commit z gitu.

Soubory: [q_quarter_sign_run.txt](q_quarter_sign_run.txt).
