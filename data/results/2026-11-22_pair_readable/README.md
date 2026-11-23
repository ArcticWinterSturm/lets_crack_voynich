# 2026-11-22 pair_readable

```toml
jmeno = "pair_readable"
datum = 2026-11-22
co = "Všichni členové bází `pair` a `pairgap` (míření na otevřené písmeno) na nakresleném kole a na rozdaných kolech: kolik jich vrátí latinu; šířky znaků položek na každém kole; nová nula `matched` (položka jen na místo položky se stejným počtem znaků) a obálka `pair` a `pairgap` proti ní"
otazka = "Vrací na nakresleném kole latinu víc členů `pair` než na rozdaném, když se počítají všichni členové týchž bází na každém kole (dřív jen ti, které vybralo nakreslené kolo)? A drží odstup obálky `pair` proti rozdanému kolu, když nula nenatahuje znaky?"
mira = "(A) Podíl členů s `back` ≥ 0,95 (kód round_trip_prefix), medián a horní decil `back`, kolik písmen člen ztratí, podíl kolizí v knize (dvě písmena týž kus při témže T). Šířka znaku položky ve znacích řady (oblouk znaku / průměrný oblouk znaku prstence 2). Obálka jako `envelope_turns rank`."
nula = "Kolo rozdané volně (`dealt`, 10 losů), prstence 3 a 4 dohromady (`pooled`, 3), a `matched` (`box.wheel.dealt_items`, `matched`: položka jen na místo položky se stejným počtem znaků, znaky si drží nakreslenou šířku; 6 losů u `pair`, 5 u `pairgap`, 10 u obálky)."
kontrola = "`back` je kód round_trip_prefix (jeho testy); táž cesta na všech kolech. Zasazený text tu nový není (kontroly `pair` a `pairgap` v `2026-11-21_round_trip_prefix_two/` a `2026-11-22_round_trip_prefix_short/`)."
skript = "scripts/analysis/kolo/pair_readable.py"
commit = "viz git log"
verdikt = "nula `dealt` natahovala znaky a dělala z poloviny artefakt; proti `matched` jednoznačnost ne (latinu vrátí 0,111 členů na nakresleném kole, 0,076 až 0,126 na `matched`, pod nakresleným 4 losy z 6), obálka `pair` jen z poloviny (nad všemi losy u 50 z 96 bází, +0,042; proti `dealt` bylo 92, +0,079), `pairgap` padá (5 z 96, +0,002)"
vysledek = "pair (40 bází, 4 260 členů): latinu vrátí na nakresleném 473 (0,111), na dealt 0 až 0,012 (10 z 10 pod), na pooled nejvýš 0,002, na matched 0,076 až 0,126 (průměr 0,096; pod nakresleným 4 losy z 6). pairgap (5 bází, 1 050 členů): nakreslené 0,166, matched 0,133 až 0,177 (pod nakresleným 2 losy z 5). Šířky: dealt položí jednoznakové `l`, `s`, `y` prstence 4 přes 6 až 7 znaků řady; matched drží nakreslené (prstenec 4 medián 1,18 proti 1,16)."
fakta = ["I364"]
soubory = ["pair_run.txt", "pairgap_run.txt", "widths_run.txt", "rank_matched_run.txt", "rank_pairgap_matched_run.txt"]
data_v_gitu = true
vyplneno = "ručně (zápis, 23. 11. 2026)"
```

**Otázka.** Dvě anomálie z `2026-11-22_envelope_turns_dealt/`, zadané agentkou kola 22. 11. 2026 07:25: na nakresleném kole vrací latinu ~11 % členů, na rozdaném ~2 % losů, ale měřeno jen na členech vybraných nakresleným kolem; a co dělá rozdané kolo se znaky.

**Verdikt: nula `dealt` byla vadná; proti férové nule `matched` jednoznačnost ne a obálka `pair` z poloviny.**

- **Past nuly** (`widths_run.txt`): `dealt_items` bez `matched` položí položku na oblouk cizího místa a natáhne její znaky. Šířka znaku prstence 4 ve znacích řady: nakreslené medián 1,16 (široké nad 1,5 u 0,217 znaků, úzké pod 0,67 u 0,083), `dealt` 0,96 (p90 2,69; úzké 0,428), `matched` 1,18 (široké 0,208, úzké 0,092). Na `dealt.22110` zabere jednoznakové `l` prstence 4 7,0 znaků řady, `s` 6,7, `y` 6,3; sousední písmena pak dostanou týž kus a čtenář je nerozliší.
- **(A) Jednoznačnost, `pair`** (`pair_run.txt`, 40 bází: `pair` 38, `next` 2; 4 260 členů, tíž na každém kole):

| kolo | vrátí latinu | podíl | medián `back` | písmen pod 0,9 `back` na člena |
|---|---|---|---|---|
| nakreslené | 473 | 0,111 | 0,889 | 6,78 |
| `dealt`, 10 losů | 0 až 50 | 0 až 0,012 | 0,792 | 12,07 |
| `pooled`, 3 losy | 0 až 8 | nejvýš 0,002 | 0,815 | 11,06 |
| `matched`, 6 losů | 323 až 537 | 0,076 až 0,126 (průměr 0,096) | 0,875 | 7,47 |

  Proti `matched` leží pod nakresleným kolem 4 losy z 6, dva nad ním, poměr 1,16: nakreslené kolo nečte jednoznačněji než kolo se stejně dlouhými položkami jinde.
- **`pairgap`** (`pairgap_run.txt`, 5 bází, 1 050 členů): nakreslené 0,166, `dealt` průměr 0,017, `matched` 0,133 až 0,177 (průměr 0,159; pod nakresleným 2 losy z 5).
- **Obálka proti `matched`** (`rank_matched_run.txt`, `rank_pairgap_matched_run.txt`, 10 losů): `pair` nad všemi losy u 50 z 96 bází, průměrný odstup +0,042 (proti `dealt` 92 z 96, +0,079); `next` 0 z 10; `pairgap` 5 z 96, +0,002. Dřívější „92 z 96“ a odstup `pair` 0,541 proti 0,468 (`2026-11-21_envelope_turns/`) jsou z poloviny artefakt nuly.
- **Metodické pravidlo:** každé srovnání s rozdaným kolem se dělá proti `matched`, ne proti volnému rozdání.

**Meze.**
- `matched` drží jen počet znaků položky na místě; kolo s jinak dlouhými položkami netestuje.
- Losů `matched` je 5 až 10; „pod 4 z 6“ je hrubé.
- Podíl rozebraných slov členů proti `matched` nepočítaný (jen proti `dealt` v `2026-11-22_envelope_turns_dealt/`).
- Míření jen na otevřené písmeno (`aim:plain.*`).

**Příkazy** (z `data/`):

```
PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../scripts/analysis/kolo/pair_readable.py trips --source results/2026-11-22_envelope_turns_dealt/path --store results/2026-11-22_pair_readable/pair --minutes 28 > results/2026-11-22_pair_readable/pair_run.txt
PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../scripts/analysis/kolo/pair_readable.py widths --store results/2026-11-22_pair_readable/widths > results/2026-11-22_pair_readable/widths_run.txt
```
