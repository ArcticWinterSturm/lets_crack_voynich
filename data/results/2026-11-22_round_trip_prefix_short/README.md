# 2026-11-22 round_trip_prefix_short

```toml
jmeno = "round_trip_prefix_short"
datum = 2026-11-22
co = "Kontroly tří podob „krátké slovo jedním kusem“ pod zbytkem `pair` rodiny round_trip_prefix: `pairone`, `pairsecond`, `pairgap`"
otazka = "`pair` (každé další písmeno dva kusy) nenapíše krátká slova `ol`, `or`, `al`, `chy`. Která podoba, kde krátké slovo stojí jedním kusem, vrátí zasazenou latinu, aby šla pustit na rukopis?"
mira = "Kontrola rodiny: back ≥ 0,95, rozebraná slova tvaru jeho stránek ≥ 0,95, baterie C a E z ≥ 5 nad 10 losy nuly, přeházený text nestojí."
nula = "V baterii slova řádku v jiném pořadí (`words`, 10 losů); tentýž zasazený text se slovy každé stránky přeházenými."
kontrola = "Tohle jsou kontroly samy: `pairgap` (značka b v mezeře → písmeno je jen kus a) prošla, back 0,998, C z +21,2, E z +10,1; `pairone` (back 0,883, E z +4,8) a `pairsecond` (back 0,928) NEPROŠLY."
skript = "scripts/bruteforcers/short_programs/round_trip_prefix.py"
commit = "viz git log"
verdikt = "kontrola: jen `pairgap` je použitelná; `pairone` a `pairsecond` mají díru (jednoznakový kus se čte jako začátek páru) a na rukopis nešly. `pairgap` na rukopisu: `2026-11-22_envelope_turns_dealt/` (ne, strop 0,344)"
vysledek = "pairgap back 0,998, C z +21,2, E z +10,1 (prošla); pairone back 0,883, C z +14,2, E z +4,8; pairsecond back 0,928, C z +14,8, E z +6,7 (neprošly)."
fakta = ["I362"]
soubory = ["control_pairgap_run.txt", "control_pairone_run.txt", "control_pairsecond_run.txt"]
data_v_gitu = true
vyplneno = "ručně (zápis, 23. 11. 2026)"
```

**Otázka.** Pokračování `pair` na jeho slovo z 22. 11. 2026 (chat agentky kola, ~04:05), na návrh jít po tvaru se dvěma kusy na písmeno: „okay, pokracuj, kod asi slej ne?“. Tři podoby krátkého slova jsou osy agentky.

**Verdikt (kontrola).** Prošla jen `pairgap`: písmeno, u kterého značka b stojí v mezeře, je jen kus a, takže čtenář pozná, kde písmeno končí. U `pairone` a `pairsecond` se jednoznakový kus čte jako začátek páru a čtenář latinu nevrátí (back 0,883 a 0,928 proti prahu 0,95).

`pairgap` na rukopisu (90 bází, 18 900 členů, nejlíp 0,344 slov jeho stránek) a proti rozdanému kolu je v `2026-11-22_envelope_turns_dealt/` a `2026-11-22_pair_readable/`.

**Meze.** Jen kontroly se zasazeným textem; o rukopisu tahle složka nic neříká.

**Příkaz** (z `data/`):

```
PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../scripts/bruteforcers/short_programs/round_trip_prefix.py control --branch two.pairgap > results/2026-11-22_round_trip_prefix_short/control_pairgap_run.txt
```
