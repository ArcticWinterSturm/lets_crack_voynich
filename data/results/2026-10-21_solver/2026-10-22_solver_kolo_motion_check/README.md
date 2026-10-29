# 2026-10-22 solver_kolo_motion_check

```toml
jmeno = "solver_kolo_motion_check"
datum = 2026-10-22
datum_zdroj = "git: commit 4f332110, který přidal nejstarší soubor"
rodina = "solver"
co = "Solver s naučeným pohybem kola (I156)"
otazka = "How does the position on the wheel move from one word to the next? (M1) one learned distribution of the shift, the same after every word; (M2) a learned distribution of the shift for every last unit of the word before (RemoteFox: the turn by the last letter of the word before). Which shifts dominate, and does the last unit choose them?"
mira = "bits per word; gain = bits of the free model (every word a jump, solver_kolo's) - bits of the motion model."
nula = "solver_kolo's: (d) 19 shuffled wheels (the 17 places permuted alike in every quarter, rings 1, 3, 4 dealt), (b) the seam held, (c) the place in the line held, (a) words dealt in the line. A standing wheel is the same on a shuffled wheel (a permutation of places keeps \"the same place\"), so standing can never beat (d). For M2 null (b) keeps the pair \"last unit -> next first unit\" exactly: what the seam table alone carries is the same on (b), only the accumulation of shifts along the line is broken; so M2's verdict rests on the shuffled wheels and (b) says only whether more than the pair is there."
kontrola = "(check) the lines of the manuscript, the first unit of a share F of the words (0.3, 0.5) rewritten by the sign of the row at the position of the machine, with slips of the scribe (shift - 1 or + 1, SLIP each; a word left out, OMIT; a wrong unit, COPY); the line starts at PLANT_START for START_SHARE of the lines. Mechanisms: step (k = 1 a word), table (the shift a random function of the last unit of the word before), stand (k = 0). M1 and M2 must read the planted motion off their table, the real wheel must beat the shuffled ones (not possible for stand, see Nulls). The prediction is printed before any number."
skript = "scripts/archive/solver_kolo_motion.py"
skripty = ["scripts/archive/solver_kolo_motion.py"]
commit = "4f332110"
verdikt = "slabé / s výhradou"
vysledek = "slabé. Pohyb mezi slovy jednou tabulkou posunů (M1) nad zamíchanými koly i nulami švu a místa ve 3 z 18 (ruka 1 0 ze 6, ruka 2 1, ruka 3 2; zisk 0,037 až 0,040 bitu na slovo, nejbližší nula o 0,0002 až 0,0024 níž). Tabulka podle poslední jednotky předchozího slova (M2) má všechny řádky stejné jako sloučená tabulka (ruka 2 written: každý řádek nahoře posun 7, sloučená 7 při 0,70), takže konec předchozího slova pohyb neřídí; nad zamíchanými koly ruka 2 v 5 ze 6, ale nad nulou švu jen v 1, ruka 3 ve 4 ze 6 nad všemi nulami. Krok po znaku (M3a): ruka 3 nad nulami ve 3 ze 6 podob s mezerou 0,007 až 0,020 bitu při zisku ~0,8, ruce 1 a 2 nic; nahoře posun 6 (0,42 až 0,46 v ruce 3), to je dvojice `o`→`k` (I157). · I156: Solver s naučeným pohybem kola (M1 tabulka posunů mezi slovy, M2 podle poslední jednotky slova před, M3a krok po znaku): slabé; konec předchozího slova pohyb neřídí (M1 nad koly, švem i místem 3 z 18 (ruka 1 0, ruka 2 1, ruka 3 2; zisk 0,037 až 0,040, nula o 0,0002 až 0,0024 níž); M2 řádky = sloučená tabulka, nad nulou švu ruka 2 1 ze 6, ruka 3 4 ze 6; M3a ruka 3 3 ze 6, mezera 0,007 až 0,020 při zisku ~0,8, nahoře posun 6 = `o`→`k`)"
zdroj_vysledku = "docs/archiv/EXPERIMENTY_do_2026-10-29.md: Solver s naučeným pohybem kola (I156); docs/fakta/fakta.toml I156"
fakta = ["I156"]
soubory = ["solver_kolo_motion_check_run.txt"]
data_v_gitu = true
vyplneno = "auto"
```

Solver s naučeným pohybem kola (I156)

Hlavička vyplněná strojově při přesunu dat (29. 10. 2026, fáze D1): otázka, míra, nula a kontrola z docstringu skriptu, výsledek a verdikt z řádků FAKTA a zápisů pokusů, které soubory jmenují, datum a commit z gitu.

Soubory: [solver_kolo_motion_check_run.txt](solver_kolo_motion_check_run.txt).
