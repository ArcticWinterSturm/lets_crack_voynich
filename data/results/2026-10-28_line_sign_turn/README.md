# 2026-10-28 line_sign_turn

```toml
jmeno = "line_sign_turn"
datum = 2026-10-28
datum_zdroj = "git: commit b1954848, který přidal nejstarší soubor"
rodina = ""
co = "Otočení disku podle znaku u řádku f66r (I245)"
otazka = "does the sign beside a line of f66r set how far the inner disc of the wheel f57v is turned against the outer one while the line is written? RemoteFox 28 Oct 2026 (TODO T122): \"on other lines it maybe does not come out because another letter before the line turns the wheel differently\"; line f66r.54 (sign y, qor 1) is built from the ray of qokar on the wheel as drawn, so y should mean turn 0."
mira = "(b), the verdict: the turn predicted by the sign's place on the row of seventeen (ring 2): delta = s * (place(sign) - place(y)) + 17 k (mod 68), s = +-1 the direction, k = 0..3 one quarter for the whole page (8 models; the max over them in the statistic and in its null); y -> 17 k, so the line with y stands as drawn at k 0; signs off the row (sh, air, s, @195) give no prediction; r stands on places 4 and 12 (the line takes the better). P = sum over lines of g at the predicted delta. Null: the signs permuted among the 32 lines, PERMUTATIONS draws, same code; z = (P - mean) / sd. A best score per line over 68 deltas is no verdict (it rises by chance); the permuted signs keep every freedom of…"
nula = "the permuted signs (above); the dealt wheels: qokar swapped with BOARDS items of ring 1 far from it (as qline_moves null a), the same consistency on the same lines with the real signs (rows beside). Control (box.control, registered before any measurement): plants = f66r-shaped texts (the 32 lines, their lengths, their signs) written by this grammar from Latin reduced to the 17 letters of f57v_device.fold with the turn of every line set by a fixed map sign -> delta (row signs by their place, k 0, s +; signs off the row a fixed random delta per plant; y -> 0), 4 % local scribal errors of the box (control.write); a keyed table picks q (about a fifth of the words), moves and pieces (qline_moves…"
kontrola = "nezapsáno"
skript = "scripts/analysis/f66r/line_sign_turn.py"
skripty = ["scripts/analysis/f66r/line_sign_turn.py"]
commit = "b1954848"
verdikt = "slabé / s výhradou"
vysledek = "slabé, v praxi ne. f66r 12|34 z −0,23 (síla 0,05), 1|234 +0,09, 123|4 +1,44. Kontrola prošla: plant (latina, mapa znak → δ, 4 % lokálních chyb) z ≥ 3 v 10 z 10 (medián 5,58), negativ (δ znovu na každý řádek) v 0 z 10. Čtyři řádky se znakem `y` nemají společné otočení (nejlepší δ 49 / 64 / 58 / 0); ř. 5 (f66r.54) sedí nejlíp při δ 64 = −21°, to je artefakt skórování (`oteeody` pod `qokar`). RemoteFox 29. 10. k tomu: „čtyři řádky se znakem y chtějí čtyři různá otočení; tohle jsou data … velmi zajímavý je, co jsou ty slova na 66 před těma znakama“ → slovo sloupce jako nastavení bloku: řádky s `y` leží ve čtyřech blocích (`qor`, `rary`, `salf`, `fary`); nejlepší δ řádků téhož bloku jsou si blíž než při blocích rozdaných jen náznakem (průměrná vzdálenost 10,9 proti 12,8 ± 2,0 místa, z −0,95 až −0,98 podle losu nuly; dopočet z tabulky po řádcích, ne registrované měření). · I245: Znak u řádku f66r jako otočení vnitřního disku: slabé, v praxi ne (RemoteFox 28. 10.: „jiný písmeno před řádkem otočí kolo jinak“). Nad gramatikou nit + skok 2 z I242 model polohy znaku na řadě (δ = ±(místo − místo `y`) + 17k) nepředpoví otočení líp než znaky permutované mezi řádky; čtyři řádky se znakem `y` nemají společné otočení. RemoteFox 29. 10.: slovo sloupce jako nastavení bloku; natočení uvnitř bloku si jsou blíž než náhodně jen náznakem. (f66r 12|34 z −0,23 (síla 0,05), 1|234 +0,09, 123|4 +1,44; plant medián z 5,58 (3,45 až 6,72), negativ 0,09; nejlepší δ řádků s `y` 49 / 64 / 58 / 0 (z 68); ř. 5…"
zdroj_vysledku = "docs/archiv/EXPERIMENTY_do_2026-10-29.md: Otočení disku podle znaku u řádku f66r (I245); docs/fakta/fakta.toml I245"
fakta = ["I245"]
soubory = ["line_sign_turn_run.txt"]
data_v_gitu = true
vyplneno = "auto"
```

Otočení disku podle znaku u řádku f66r (I245)

Hlavička vyplněná strojově při přesunu dat (29. 10. 2026, fáze D1): otázka, míra, nula a kontrola z docstringu skriptu, výsledek a verdikt z řádků FAKTA a zápisů pokusů, které soubory jmenují, datum a commit z gitu.

Soubory: [line_sign_turn_run.txt](line_sign_turn_run.txt).
