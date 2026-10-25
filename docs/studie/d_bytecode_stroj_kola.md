# Studie (d): bytecode stroj kola a Kolo-assembly

Nápad RemoteFox 16. 10. 2026 ~05:00 (TODO, bod d). Jen studie, nic se nepouští. Profil `cProfile` na aarch64 16. 10. ráno při zátěži 1,7× nad počtem jader: wall 2,4 až 5× nad CPU, proto **podíly z profilu, absolutní časy ze záznamů fronty** (613 811 záznamů síta v `data/checkpoints/sito*.json`).

## 1. Kam jde čas dnes

| script, jednotka | funkce | podíl |
|---|---|---|
| `lamac_sito.py`, program s mírami (61 % programů, medián 4,1 s) | `metrics.measured` ×2 (program + nula) | 68 % |
| | ↳ `lm_gain.evaluate` (`word_bigram_gain` + `core_gain.gain`) | 30 % |
| | ↳ `topic_locality.locality` / `cipher_family.traces` / ostatních ~30 měr | 11 / 7 / 20 % |
| | `encipher` ×4 (3 klíče + nula), z toho `Wheel.run` | 30 %, 27 % |
| | `count_kinds`, `keys_for`, ukládání (push 1× za minutu) | 2 %, 0,5 %, ~0 |
| `lamac_sito.py`, program vyřazený branou (39 %, medián 1,4 s) | `encipher` ×3 → `Wheel.run` | ~90 % |
| **síto vážené, 3,05 s / program** | kolo (`Wheel.run`) / míry / zbytek | **39 / 56 / 5 %** |
| `lamac_hruba.py`, 1 program (392 s, 3 žíhání × 20 000 tahů; profil `--moves 3000`) | `Scorer.term` (`before` 125 s, `logp`) | 62 % |
| | `Scorer.touched` | 21 % |
| | ostatní `try_changes`/`try_positions` (sum, genexpr) | 7 % |
| | návrhy tahů, `render`, evidence | 6 % |
| | `Language.__init__` (1× na proces) / kolo (`table_key`, `map`) | 3 % / **0,2 %** |
| `lamac_teorie.py`, `lamac.py` (~300 tahů/s) | stejný `lamac.Scorer` přes `kolo.WheelJob`; neprofilováno zvlášť | jako hruba |
| `reverzni_solver.py --ladder` (323 až 970 s / běh) | stavba poolu receptů (`Wheel.run` přes seznam) 69 až 108 s, větve 43 až 58 s, `decompose` už na big-int bitsetech | kolo ~35 až 55 % |

Cena jednoho `Wheel.run` (CPU, bez profileru): `k2 · whole` 0,6 µs, `k4 facing prev whole` 12,5 µs (`nearest` je lineární `min`), `k2 below proj_below` 25,8 µs, `k1 below proj_above` 49,3 µs (proj prochází celý prstenec glyf po glyfu). Různých výsledků na program je jen položky × otočení: ≤ 68 × 17 = 1 156 (řez 2/3), ≤ 68 × 289 = 19 652 (dva řezy); `encipher` jich volá ~12 700 na text, síto ~51 000 na program.

Žíhání: tah = přepočet ~650 trigramových termů (`touched` × 2), každý ~7 µs CPU v Pythonu (procházení `out[j]` zpět v `before`).

## 2. Co by kompilované jádro pokrylo

- **Geometrie kola** (`wheel_programs.Wheel`): všechno je předpočitatelné do tabulek `move[tah][prstenec][položka][otočení] → položka` a `emit[výpis][prstenec][položka][otočení] → glyfy` (prstence 51 / 68 / 31 / 35 položek, 17 nebo 289 otočení, 8 tahů, 10 výpisů: desítky kB). „Bytecode stroj“ je pak tabulkový interpret, `nearest`, `at_angle`, proj se nepočítají za běhu.
- Aplikace klíče, volba homofonu (`choose_item`: cycle / prev / pos), přepisy (`rewrite`: glyf, reverse, swap, začátek/koncovka), stavové instrukce assembly (`rotate_after`, `rotate_by`, `counter`): všechno O(1) nad tabulkami a polem glyf-id.
- **Skóre žíhání** (`lamac.Scorer`, `kolo.WheelScorer`, smyčka `anneal_wheel`): ploché pole písmen + tabulka `logp` z `Language.prob` (~30³ floatů); samostatné, ~400 řádků Pythonu. Tady je 90 % času hruby/teorie.
- **Ne**: 36 měr síta. Leží v ~5 000 řádcích (`facts` 255, `lm_gain` 128, `topic_locality` 208, `cipher_family` 281, `core_gain` 85, `machines_synthesis` 769, `machines_grille` 550, `machines_labels` 1 882, `machines_appended` 715) a každá potřebuje vlastní orákulum.
- V Pythonu zůstává: míry, nuly (stavba zamíchaného kola), `Language` (trénink, export tabulky), fronta, checkpointy, výpisy.

## 3. Varianty a cena

| varianta | na co | zrychlení (Amdahl z profilu) | build / deploy na 8 strojů | riziko |
|---|---|---|---|---|
| (0) Python: memo `Wheel.run` + `findall` per (položka, otočení) v `encipher`/`keys_for` | síto, solver | kolo 39 % → ~1 %: síto **1,6×**; solver pool ~10× | nic, bundle `.py` | žádné, táž funkce |
| (i) NumPy: mřížka μ/λ v `lm_gain.evaluate` jako matice (dnes 49 Python průchodů přes události) | síto | s (0): 3,05 → ~1,25 s, **2,4×** | nic, numpy 2.5.3 už je | argmin μ může při shodě přeskočit: diferenciální test hodnot |
| (ii) C přes `ctypes` (cffi netřeba, volání ~1 µs, proto celé žíhání v jednom volání) | žíhání, interpret asm | scorer sám: 1/(0,10 + 0,90/100) ≈ **9×**; celá smyčka `anneal_wheel`: odhad **50 až 100×** (392 → 4 až 8 s/program) | bundle nese jen `scripts/*.py`: C zdroj jako řetězec v `.py`, kompilace `cc -O3 -shared` při prvním běhu do cache podle sha256; gcc 14 na aarch64 je, **na x86 ověřit** | ruční paměť; jiný float pořadí sčítání (tolerance 1e-9) |
| (iii) Rust, PyO3 + maturin | totéž | jako (ii) | na Pi není `cargo`/`rustc`; wheel per arch (aarch64 + x86_64), instalace přes `uv sync` z path/git závislosti, mimo `lamac_api.py deploy` | nejdražší build, nejbezpečnější kód |
| (iv) Numba | totéž | ~jako (ii), JIT ~s na proces (`cache=True`) | deploy jako dnes (čistý `.py`), závislost přes `uv sync`; numba v venv není | **numba drží horní mez numpy; projekt chce `numpy>=2.5.3`: ověřit `uv add numba` (hypotéza: dnes nejde)**; llvmlite aarch64 + py3.13 ověřit |

Kompilace jen kola (doslova nápad d) dá na sítu nejvýš 1/(1 − 0,39) = 1,6×, tolik co (0) zadarmo; na hrubě 0,2 % = nic.

Testy: Python zůstává orákulem. Kolo: vyčerpávající porovnání `move`/`emit` pro všechny prstence × položky × 17 i 289 otočení × 8 tahů × 10 výpisů (~250 tisíc případů, sekundy) a tabulek `Wheel.table` pro vzorek 10 000 programů z `wheel_programs_list_v2.jsonl`. Scorer: náhodné klíče a sekvence změn, `total_bits` a delta proti `Scorer.set_keys` (1e-9). Žíhání (jiné RNG): kontrola musí vrátit 13 až 15 ze 17 písmen jako Python; konečný klíč přepočítat Pythonem. Asm: programy přeložené z rodiny `Program` musí dát bit po bitu tytéž tabulky.

## 4. Assembly

- Jedna sada nad tabulkami z bodu 2 (~15 instrukcí z položky TODO „Kolo-assembly“), program ≤ 10 řádků, interpret: na písmeno ≤ 10 instrukcí. Python nad tabulkami ~0,3 µs/instrukci → `encipher` ~45 ms; C ~10 ns → ~1,5 ms.
- Hodnocení = dopředná míra síta (36 měr, Python): po (0)+(i) ~1,2 s / text; brána druhů v C ~1 ms. **Strop je míra, ne kolo.**
- Pool-den = 1 300 jádro-hodin = 4,68 M jádro-s.

| hodnocení | s / program | programů za pool-den |
|---|---|---|
| síto dnes | 3,05 | 1,5 M (celá rodina v1 + v2, 743 tisíc, = 0,5 pool-dne) |
| asm, Python míry po (0)+(i) | ~1,3 | ~3,6 M |
| asm, C brána + Python míry jen na přeživší | ~0,8 | ~6 M |
| asm, celé hodnocení v C (podmnožina měr + trigramové bity) | ~0,01 | ~470 M |
| hruba dnes / se žíháním v C | 392 / 4 až 8 | 12 tisíc / 0,6 až 1,2 M |

Prostor (předpoklad ~60 voleb na řádek = 15 instrukcí × ~4 operandy, před slučováním podle tabulky, které dnes dává 2 až 10×): 3 řádky 2,2e5, 4 řádky 1,3e7, 5 řádků 7,8e8, 10 řádků 6e17. S Python mírami: vyčerpávající do 3 řádků za hodiny, 4 řádky ~2 až 4 pool-dny; 5 řádků jen s hodnocením v C (~1,7 pool-dne). Delší programy jen žíhání/mutace: řetěz 1e5 hodnocení = ~36 řetězů za pool-den s Python mírami, ~4 700 s C hodnocením. Každé hledání nejdřív musí najít zasazený asm program (brána), dokud síto nemá bránu proti rukopisu (TODO, oprava 2), verdikt asm nad dopřednou mírou říká jen „žádný program z N“.

## 5. Verdikt

Stojí za to, ale **ne kolo**: kolo je 39 % síta (memo to srazí na ~1 % v Pythonu) a 0,2 % hruby. Hot spot je trigramové skóre žíhání (90 % hruby, teorie, jádra) a v sítu míra `lm_gain` (25 %).
Pořadí: (1) memo `Wheel.run` + NumPy `lm_gain` (síto 2,4×, žádný deploy); (2) žíhání v C přes `ctypes` (nebo Numba, když projde numpy 2.5), hruba 50 až 100×: 29 298 programů nad nulou z 3 190 jádro-h na 30 až 65; (3) tabulky geometrie + interpret asm v Pythonu, C až když hodnocení přestane být Python.
Minimální PoC: `WheelScorer.try_positions` + key/turn tahy `anneal_wheel` v C, diferenciální test `total_bits` proti `lamac.Scorer`, kontrola 13 až 15/17, změřit tahy/s na programu `k1 below proj_above` (`--shards 29298 --shard 7`, dnes ~140 tahů/s CPU).
