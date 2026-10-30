# Paměť úlohy: `box.memory`

Kolik paměti úloha v poolu bere a s jakým odhadem ji runner (`lamac_queue.py`) pustí na stroj. Runner drží jen provoz (čtení a zápis špiček ve store, místo na stroji, tlak); měření, rodina a odhad jsou tady (fáze 2 refaktoringu, 30. 10. 2026).

## Jak to zavolat

```python
from box import memory

rss, hwm = memory.tree_memory_mb(pid)                  # VmRSS a VmHWM stromu procesů úlohy v MB
family = memory.family("geo_readback3d_3aq_power_qq_05")   # geo_readback3d_3aq_power_qq_N
need = memory.estimate(name, peak_mb, memory.trusted(samples, jobs), memory.inherited_mb(family, stored, programs))
```

## Co a proč

| jméno | co |
|---|---|
| `tree_memory_mb(pid)` | (VmRSS, VmHWM) procesu a jeho potomků v MB; VmHWM = špička, kterou úloha kdy držela (krátká špička mezi dvěma koly runneru se neztratí) |
| `available_mb()` | MemAvailable z `/proc/meminfo` |
| `family(name)` | rodina paměti: úlohy se zhruba stejnou pamětí; hvězdička za číslo dílu (`NofM`, koncové `_05`), fázi a semínko kusu; kostra podle floru, síto l2xd podle prostoru a režimu |
| `program_of`, `relative_key` | program (prefix runneru), štítek vlny (`3d`, `2b2`) a role (`3aq_power_qq_N`); příbuzná rodina = stejná role téhož programu v jiné vlně |
| `inherited_mb(family, stored, programs)` | největší špička příbuzných rodin ve store (i starých klíčů téže rodiny po dílech, před 30. 10.) |
| `trusted(samples, jobs)` | rodina je důvěryhodná po `MEM_MIN_SAMPLES` vzorcích nebo `MEM_MIN_JOBS` změřených úlohách, které doběhly |
| `estimate(...)` | odhad: důvěryhodná rodina = její špička; jinak špička příbuzných × `RELATIVE_MARGIN`; jinak `MEM_UNTRUSTED_FAMILY_MB` podle prefixu nebo `MEM_DEFAULT_MB`; nikdy pod tím, co rodina už ukázala; úloha zastavená tlakem `MEMNEED_GROWTH` × co držela |

**Dědění od příbuzné (30. 10.):** do 30. 10. byla rodinou úlohy vlny celé jméno i s číslem dílu, takže každý díl byl nová rodina a startoval na 600 MB; ve store bylo 20 492 rodin, z toho 4 578 vlnových. Díly vln přitom braly 160 až 2 760 MB (síla 3d až 2 764 MB, síla 2e až 1 349 MB). Teď je číslo dílu pod hvězdičkou a nová rodina bere špičku stejné role v dřívější vlně × 1,25. Stejná role ve dvou a více vlnách (324 rolí ve store 30. 10.) měla poměr největší a nejmenší špičky medián 1,11, 90. percentil 1,41, maximum 1,99: rezerva 1,25 pokryje typický případ, ocas chytí hlídač tlaku runneru (zastaví úlohu nad odhadem a zvedne její rodinu).

**Nikdy špička cizí rodiny** (20. 10.: paměť hrubé síly šla s korpusem jazyka, 155 MB latina až 1 150 MB kastilština, a jedna špička programu nutila každou novou rodinu počítat s kastilštinou): příbuzná je jen stejná role téhož programu, jiný program, prostor ani role ne.

## Testy

`tests/box/memory/test_memory.py`; chování runneru (`need_mb`, čtení příbuzných jednou za `MEM_READ_EVERY` na program) `tests/test_lamac_queue.py::test_a_new_wave_inherits_its_relatives_peak_until_it_is_trusted`.
