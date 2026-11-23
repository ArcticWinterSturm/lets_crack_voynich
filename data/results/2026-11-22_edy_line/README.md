# 2026-11-22 edy_line

```toml
jmeno = "edy_line"
datum = 2026-11-22
co = "Kde a při kolika polohách T píšou nejlepší báze `pair` a `pairgap` konce slov jeho stránek na `-eedy`, `-edy`, `-dy` (a vedle nich `-ey`, `-ol`, `-aiin`), na nakresleném kole proti rozdanému (`dealt`) a proti `matched`"
otazka = "Je `shedy` předpona `she` + `d` (začátek položky prstence 4) + `y` (konec položky prstence 1), obojí řezané při jedné poloze kola? Píše nakreslené kolo konce `-edy` při méně polohách nebo víc z nich než rozdané kolo?"
mira = "Rozklad slova cestou jeho mřížky po rolích knihy báze; konec = poslední kus s jeho T. Pokrytí: nejméně T, při kterých je konec každého slova koncovky napsaný (hladově po výskytech); kolik výskytů koncovky nakreslené kolo napíše."
nula = "Kolo rozdané volně (`dealt`) a `matched` (položka jen na místo položky se stejným počtem znaků), po 10 losech, týmž kódem."
kontrola = "Táž cesta na všech kolech; zasazený text žádný."
skript = "scripts/analysis/kolo/pair_readable.py"
commit = "viz git log"
verdikt = "slabé ne: nejlepší báze `pair` napíše 37 z 80 výskytů `-edy`, všechny jako předpona + `d` + `y` (konec `saly` prstence 1) při jednom T, `matched` 27,8 (2 z 10 losů stejně nebo výš); přes 12 bází je nakreslené kolo nad všemi nebo skoro všemi losy `matched` u 5, u ostatních uvnitř; „při jednom T“ je triviální (týž kus)"
vysledek = "Nejlepší báze pair: -edy 37 z 80 při T2 (`d`+`y`), matched 27,8, dealt 17,9. Šest bází pair: 37 až 44 proti matched 27,8 až 36,4 (losů stejně nebo výš 0, 2, 3, 3, 5, 8). Šest bází pairgap: 52 až 68 proti matched 51,8 až 60,4 (1, 1, 1, 1, 6, 6). Nenapsaných 43: `ch`/`sh` uvnitř slova, lavice, chybí předpona `chee`/`shee`."
fakta = ["I365"]
soubory = ["edy_run.txt"]
data_v_gitu = true
vyplneno = "ručně (zápis, 23. 11. 2026)"
```

**Otázka.** Hypotéza agentky kola, zadaná subagentce 22. 11. 2026 07:25: `shedy` = `she` + `d` (začátek položky prstence 4) + `y` (konec položky prstence 1), jedna čára značky přes prstence 4 a 1; ověřit, že všechna `-edy` jeho stránek jdou při týchž T, proti rozdanému kolu.

**Verdikt: slabé ne.** Kolo konec `-edy` nepreferuje tak, aby to stálo na jedné bázi; přes 12 bází je nakreslené kolo na horním okraji losů častěji, než by čekala nula, ale báze jsou si podobné a výběr je po prohlédnutí.

- **Nejlepší báze `pair`** (`two.near|pair|q3|dr3.18|hr4.1|pr3.18.head.1/r4.1.head.3/0011|ar3.18.head.4|br4.1.tail.1`): `-edy` 80 výskytů, napsaných 37 (0,463), všechny při T2 jako `d` + `y` (`y` = konec `saly` prstence 1). Rozdané kolo 17,9 (1 z 10 losů stejně nebo výš), `matched` 27,8 (2 z 10). „Při jednom T“ je triviální: jde o týž kus.
- **Všech 12 bází** (`-edy`, napsaných z 80; průměr `matched`; losů `matched` stejně nebo výš):

| báze | nakreslené | `matched` | losů výš |
|---|---|---|---|
| `pair …dr3.18\|hr4.1…/0011` | 37 | 27,8 | 2 |
| `pair …dr3.18\|hr4.7…/0011` | 44 (T45, `e`+`dy`) | 33,1 | 0 |
| `pair …dr3.30\|hr4.1…/0101` | 37 | 32,3 | 5 |
| `pair …dr4.33\|hr3.25…/1100` | 37 (T27) | 30,1 | 3 |
| `pair …dr4.14\|hr3.18…/0101` | 39 | 29,1 | 3 |
| `pair …dr4.14\|hr3.30…/0101` | 37 | 36,4 | 8 |
| `pairgap …dr3.18\|hr4.7…/0011` | 52 (T9) | 51,8 | 6 |
| `pairgap …dr3.18\|hr4.1…/0011` | 52 | 51,8 | 6 |
| `pairgap …dr3.20\|hr4.7…/1010` | 57 (T9) | 54,2 | 1 |
| `pairgap …dr3.30\|hr4.1…/1010` | 68 | 58,2 | 1 |
| `pairgap …dr3.30\|hr4.1\|pr4.1.head.3…` | 68 | 60,4 | 1 |
| `pairgap …dr4.14\|hr3.30…/0101` | 57 | 54,2 | 1 |

- **Co se nenapíše** (43 z 80 u nejlepší báze `pair`): `ch`/`sh` uvnitř slova (`otchedy`), lavice (`cphedy`, `chcthedy`), chybí předpona `chee`/`shee` (`cheedy`, `sheedy`).
- **Vedlejší koncovky** u nejlepší báze `pair`: `-dy` 58 ze 126 (T2 a T45), `-ey` 34 ze 76 (T27, `e`+`y`), `-ol` 52 z 99 (T11, `o`+`l`), `-aiin` 87 ze 104 (T42).
- **Hypotéza subagentky, neměřená:** koncovka stojí na T, kde nad místem řady leží konec položky prstence 1 (`-dy` T2 `saly`, `-ey` T27 `yty`, `-ol` T11 `l`, `-aiin` T42 `opaiin`), takže koncovka slova určuje předposlední písmeno otevřeného textu. Je v `docs/todo/todo.toml` jako úkol.

**Meze.**
- 12 bází vybraných podle odstupu obálky; 10 losů na nulu; srovnání bez zasazeného textu.
- „Nejméně T“ je hladové pokrytí, ne optimum.
- Konec slova je poslední kus jednoho rozkladu; slovo s víc rozklady se počítá, když jde aspoň jeden.

**Příkaz** (z `data/`):

```
PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../scripts/analysis/kolo/pair_readable.py ends --ranked results/2026-11-22_envelope_turns_dealt/rank/ranked.json --ranked results/2026-11-22_envelope_turns_dealt/rank_pairgap/ranked.json --store results/2026-11-22_edy_line/store > results/2026-11-22_edy_line/edy_run.txt
```
