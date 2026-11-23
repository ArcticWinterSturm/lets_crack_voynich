# 2026-11-22 envelope_turns_dealt

```toml
jmeno = "envelope_turns_dealt"
datum = 2026-11-22
co = "Obálka všech 106 bází `pair`/`next`, které prošly sítem 0, proti kolu s rozdanými položkami; tytéž členové s mířením na otevřené písmeno na nakresleném a rozdaném kole; `pairgap` na rukopisu (90 bází) a proti rozdanému kolu"
otazka = "Je `pair` jediná báze, kde uspořádání kola něco dělá: složí víc jeho slov na nakresleném kole než na rozdaném, a čtou její členové na nakresleném kole víc? Čte `pairgap` (krátké slovo jedním kusem) rukopis líp?"
mira = "(5) Obálka (podíl slov jeho čtyř stránek s otočením volným u každého písmene), nakreslené minus průměr 10 losů rozdaného kola. (6) Síta 1 a 2 round_trip_prefix týmž kódem na obou kolech: `back` latiny, podíl rozebraných slov jeho stránek, A, B; los se u člena počítá, jen když člen na rozdaném kole svou latinu vrátí."
nula = "Kolo s položkami rozdanými v prstenci (`box.wheel.dealt_items`, volné rozdání `dealt`; značky stojí), 10 losů. POZOR: tahle nula natahuje znaky krátkých položek přes oblouk cizího místa (`2026-11-22_pair_readable/widths_run.txt`); férová nula je `matched` (tamtéž)."
kontrola = "`pairgap` má prošlou kontrolu (`2026-11-22_round_trip_prefix_short/control_pairgap_run.txt`: back 0,998, C z +21,2, E z +10,1); `pair` a `next` kontrolu z `2026-11-21_round_trip_prefix_two/`. Obálka a cesta jsou týž kód na obou kolech."
skript = "scripts/analysis/kolo/envelope_turns.py"
commit = "viz git log"
verdikt = "proti nule `dealt`: obálka ano (92 ze 106 bází nad všemi 10 losy, všech 92 `pair`), čtení ne (nakreslené minus rozdané +0,008 slov, 54 z 86 členů nad); proti férové nule `matched` je obálka `pair` jen z poloviny (50 z 96, +0,042; `2026-11-22_pair_readable/`). `pairgap` na rukopisu ne: 90 bází, 18 900 členů, latinu vrátí 2 493, nejlíp 0,344 slov jeho stránek, proti rozdanému +0,005"
vysledek = "Obálka: 92 ze 106 bází nad všemi losy rozdaného kola, všech 92 `pair` (z 96), průměrný odstup +0,079, největší +0,125; z 10 bází `next` žádná. Cesta `pair`: 86 srovnatelných členů, nakreslené minus rozdané +0,008 slov stránek (sd 0,027, nad 54 z 86). `pairgap`: obálka nad všemi losy u 43 z 96; 90 bází, 18 900 členů, latinu vrátí 2 493, nejlepší 0,344, u 19 bází člen aspoň 0,3; proti rozdanému +0,005 (108 členů, nad 54)."
fakta = ["I362", "I364"]
soubory = ["rank_run.txt", "rank/ranked.json", "path_run.txt", "rank_pairgap_run.txt", "rank_pairgap/ranked.json", "path_pairgap_run.txt", "path_pairgap_funnel_run.txt"]
data_v_gitu = true
vyplneno = "ručně (zápis, 23. 11. 2026)"
```

**Otázka.** RemoteFox 22. 11. 2026 (chat agentky kola, ~04:05), na návrh jít po tvaru se dvěma kusy na písmeno: „okay, pokracuj, kod asi slej ne?“. Navazuje na nulu obálky (`2026-11-21_envelope_turns/`), kde jediná báze s odstupem od rozdaného kola byla `pair`.

**Verdikt: obálka `pair` nad rozdaným kolem (z poloviny artefakt nuly), čtení ne; `pairgap` ne, strop 0,344.**

- **Obálka proti rozdanému kolu** (`rank_run.txt`): 106 bází, 92 nad všemi 10 losy, všech 92 je `pair` (kus b z konce položky prstence 1 pod značkou drženého disku), průměrný odstup +0,079, největší +0,125 (`two.near|pair|q3|dr3.18|hr4.1|pr3.18.head.1/r4.1.head.3/0011|ar3.18.head.4|br4.1.tail.1`: 0,503 proti 0,378). Z 10 bází `next` nad všemi losy žádná. Nejvíc odstupu mají čtvrtina 3 a předpona ze dvou kusů.
- **Plná cesta `pair`** (`path_run.txt`): 86 členů se srovnatelným losem; nakreslené minus rozdané +0,0077 slov jeho stránek (sd 0,027; nad 54 z 86), A +0,015, B +0,012. Jen nakreslené kolo čte `shey` (268 proti 42), `dair` (207 proti 0), `cheol`, `cheal`, `chedy`, `okees`, `cheky`; rozdané čte víc `daiin`, `dar`, `daly`, `otal`, `chol`, `saiin`. `ol`, `or`, `al`, `chy` nečte nikdo. Na rozdaném kole většina losů vypadne (člen tam svou latinu nevrátí).
- **`pairgap` na rukopisu** (`path_pairgap_funnel_run.txt`, 90 bází po 210 členech): 18 900 členů, latinu vrátí 2 493, nejlepší člen 0,344 slov jeho stránek (`two.near|pairgap|q1|dr4.33|hr3.18|pr4.33.head.3|ar3.18.head.4|br3.18.tail.1`), u 19 bází má některý člen aspoň 0,3, aspoň 0,5 nikdo. Krátká slova `ol`, `or`, `al`, `chy` se čtou. Obálka proti rozdanému: 43 z 96 nad všemi losy, +0,021 (`rank_pairgap_run.txt`); cesta: +0,0052 slov (sd 0,039; 54 ze 108 nad), nejlepší dvanáctka 0,24 až 0,31 proti rozdanému 0,17 až 0,28 (`path_pairgap_run.txt`).

**Meze.**
- Nula `dealt` je vadná: položí krátkou položku na oblouk cizího místa a natáhne její znaky (jednoznakové `l`, `s`, `y` prstence 4 zaberou 6 až 7 znaků řady), sousední písmena pak dostanou týž kus. Proti nule `matched` je obálka `pair` nad všemi losy jen u 50 z 96 bází, +0,042, a `pairgap` u 5 z 96, +0,002 (`2026-11-22_pair_readable/`). Podíl rozebraných slov členů (+0,008, +0,005) je změřený jen proti `dealt`, proti `matched` ne; stará nula rozdanému kolu škodila a nakreslené ho přesto neporazilo, obrat se nečeká, ale změřený není.
- Členové jen s mířením na otevřené písmeno (`aim:plain.*`); los se počítá jen tam, kde člen na rozdaném kole vrátí latinu, takže srovnání je na výběru.
- `path_pairgap_funnel_run.txt`: 6 kol nezačalo (časový limit), čísla jsou z toho, co ve store leží; souhrny slov tam prázdné.
- Čísla z hlášení agentky „aspoň 0,3 slov 41 členů“ a „nikdo nečte 258 z 1 137 slov“ výpis neobsahuje; tady stojí jen to, co z výpisu jde spočítat.

**Příkazy** (z `data/`):

```
PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../scripts/analysis/kolo/envelope_turns.py rank --store results/2026-11-22_envelope_turns_dealt/rank checkpoints/round_trip_prefix_two*pair_*.json checkpoints/round_trip_prefix_two1next_*.json > results/2026-11-22_envelope_turns_dealt/rank_run.txt
PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../scripts/analysis/kolo/envelope_turns.py path --ranked results/2026-11-22_envelope_turns_dealt/rank/ranked.json --top 5 --store results/2026-11-22_envelope_turns_dealt/path --minutes 25 > results/2026-11-22_envelope_turns_dealt/path_run.txt
```
