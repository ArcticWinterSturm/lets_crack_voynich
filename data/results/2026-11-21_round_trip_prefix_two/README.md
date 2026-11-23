# 2026-11-21 round_trip_prefix_two

```toml
jmeno = "round_trip_prefix_two"
datum = 2026-11-21
co = "Větev `two` rodiny round_trip_prefix: zbytek slova ze dvou kusů (`one`, `next`, `pair`), předpona z prstence 1, 3 nebo obou, síto 0 = obálka (kniha báze s otočením volným u každého písmene); várky `two3one` a čtyři levné várky s `pair` a `next` (rodina pro pool)"
otazka = "Napíše zbytek slova ze dvou kusů a předpona `ch`/`sh` z prstence 3 slova, na kterých se `marknear2` lámal (`-edy`, začátek `ch`/`sh`), a vrátí takový postup svou latinu?"
mira = "Síto 0: podíl slov jeho čtyř stránek, který báze složí s otočením volným u každého písmene (obálka; pod 0,5 se báze nepouští). Pak jako round_trip: `back` ≥ 0,95, podíl rozebraných slov, baterie nad 0,5. Zbytek `one` (jeden kus), `next` (druhý kus nese další písmeno), `pair` (každé další písmeno dva kusy); řezy jen značkami disku písmene a disku stavu."
nula = "V baterii slova řádku v jiném pořadí (`words`, 10 losů). Obálka tu nulu nemá (doplněno v `2026-11-21_envelope_turns/`)."
kontrola = "Zasazený `two.pair`: back 1,000, C z +16,4, E z +7,4; `two.next`: back 0,953, C z +19,6, E z +7,3; přeházené nestojí (`control_pair_run.txt`, `control_next_run.txt`). `two3one` vlastního zasazeného nemá (žádná z 500 náhodných bází latinu nevrátila, nejlíp 0,923), díly nesou zasazeného z větve `mark`: drží ve 100 dílech ze 100 a ve 36 z 36."
skript = "scripts/bruteforcers/short_programs/round_trip_prefix.py"
commit = "viz git log"
verdikt = "ne: z 598 044 členů `two3one` vrátí latinu 18, nejlíp 0,322 slov jeho stránek, baterií nikdo; z 34 228 členů levných várek vrátí latinu 1 946, aspoň 0,3 nikdo (nejlíp 0,23); obálky složí až 0,77 slov, ale báze, které rukopis složí, nejdou jednoznačně číst"
vysledek = "two3one (100 dílů): obálkou projde 1 056 z 1 728 bází, nejlepší obálky 0,770; 598 044 členů, latinu vrátí 18, aspoň 0,3 dva, nejlepší 0,322. Levné várky two1next, two1pair, two3pair, two13pair (36 dílů): obálkou projde 106 ze 147 960 bází; 34 228 členů, latinu vrátí 1 946, aspoň 0,3 nikdo. `pair` nečte krátká slova `ol` 38, `or` 35, `chy` 18, `al` 15."
fakta = ["I362", "I363"]
soubory = ["control_pair_run.txt", "control_next_run.txt", "envelope_run.txt", "list_run.txt", "part_two3one_0000_run.txt", "probe_two3one_run.txt", "probe_two3next_run.txt", "summary_probe_run.txt", "summary_two3one_run.txt", "summary_pair_run.txt"]
data_v_gitu = true
vyplneno = "ručně (zápis, 23. 11. 2026)"
```

**Otázka.** RemoteFox 21. 11. 2026 (chat agentky kola, 17:36), na návrh agentky kola (zbytek ze dvou kusů + předpona `ch`/`sh` z prstence 3): „no, zkus no“. Osy (`one` / `next` / `pair`, zdroj předpony 1 / 3 / oba) doplnila agentka; žádná není jeho volba.

**Verdikt: ne.**

| várka | bází | obálkou projde | členů | vrátí latinu | aspoň 0,3 stránek | nejlepší |
|---|---|---|---|---|---|---|
| `two3one` (`summary_two3one_run.txt`) | 1 728 | 1 056 | 598 044 | 18 | 2 | 0,322 |
| `two1next`, `two1pair`, `two3pair`, `two13pair` (`summary_pair_run.txt`) | 147 960 | 106 | 34 228 | 1 946 | 0 | 0,23 |

- **`two3one`.** Nejlepší obálky složí 0,770 slov jeho stránek (bez `q` 0,686). Nejlepší člen `two.near|one|q1|dr3.18|hr4.1|pr4.1.head.3|ar4.1.head.3|b-|turn:word:67,aim:plain.q4,q:qok|page` 0,322 (q-slova 0,457), `…dr4.1|hr3.25…|turn:word:1,aim:plain.q3,q:qok|page` 0,314 (q-slova 0,480). Nikdo nečte 1 548 z 3 269 slov (v `marknear2` 2 131): `shol` 34 (ač ho složí všech 1 728 obálek), `qokeedy` 15, `sheol` 14, `saiin` 14, `dain` 13, lavice s vysokým znakem (`chckhy`, `cthy`, `cthol`).
- **Levné várky.** Obálkou projde 106 ze 147 960 bází (vzorek 60 bází v `envelope_run.txt` říkal nula u `two1pair`, bylo to pod rozlišením vzorku). Nejlepší člen 0,23 slov. `shedy` čte 88 členů, `qokedy` 46, `chol` 654, `shol` 1 100; nečtou se krátká slova `ol` 38, `or` 35, `chy` 18, `al` 15 (u `pair` je každé písmeno dva kusy), `saiin`, `dain`, `ain`, lavice s vysokým znakem, `qokain`.
- **Mezera obálka–člen.** Obálka (otočení volné u každého písmene) složí 0,77, nejlepší člen s pravidlem otočení 0,32. Čtení agentky kola „kusy stačí, chybí pravidlo otočení“ neobstálo: obálka 0,77 složí i kolo s položkami rozdanými v prstenci (I363, `2026-11-21_envelope_turns/`).

**Meze.**
- Nepuštěné várky: `two3next` (odhad ~450 jádro-hodin), `two13one` (~160), `two13next` (~1 900) a `mark_rest`; stejná pravidla otočení.
- Nepostaveno: `next` přes tři písmena, značky stojících prstenců, varianty bez `near`.
- Členové se soudí jen tam, kde obálka projde 0,5 jeho stránek.
- Autoklíč na otevřené písmeno s neznámým pořadím abecedy nepokrytý.

**Příkazy** (z `data/`):

```
PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../scripts/bruteforcers/short_programs/round_trip_prefix.py control --branch two.pair > results/2026-11-21_round_trip_prefix_two/control_pair_run.txt
PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../scripts/bruteforcers/short_programs/round_trip_prefix.py envelope --batch two3one --batch two1pair --bases 60 > results/2026-11-21_round_trip_prefix_two/envelope_run.txt
PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../scripts/bruteforcers/short_programs/round_trip_prefix.py summary pool/round_trip_prefix_*.json
```
