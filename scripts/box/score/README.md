# Skóre hledání: `box.score`

Co jedno hledání přes stroje rodiny našlo, jak se to zapíše a s jakou tolerancí, a floor verdiktu vln. Fáze 1b refaktoringu sem přenesla jména, která živý kód bere z `geo_readback.py`, `wheel_e_inverse.py` a `lamac_view.py`; fáze 2 (30. 10.) sem sloučila stroj tří floorů vln (`geo_readback_floor`, `geo_readback2_floor`, `geo_readback3_floor`) do `floor`.

## Jak to zavolat

```python
from box.score import search_result

search_result.save(Path(args.checkpoint), record, push=True)   # na disk přes .tmp, při běhu v poolu i do store (box.job)
print(search_result.fmt(0.1234))                               # 0.123; celé číslo a text beze změny
```

Floor vlny (vstupní skript vlny drží registraci, rozpis fází a tabulky síly; počítá box):

```python
from box.score import floor

space = floor.Space(name="3aq4", label="", used_size=g3.used_size, shard_machines=g3.shard_machines, machine_at=g3.machine_at,
                    machine_index=g3.machine_index, decode=g3.decode, null_wheel=g3.null_wheel,
                    timm_data=lambda found, timm_floor: (found, None, timm_floor, None, math.nan), word_joiner=".")
found = floor.assemble(space, "manuscript", searches["manuscript"], limit=0)        # díly checkpointů -> celé vektory
timm_floor, null_max = floor.anchor_floor(box, space, searches, 0, g3.TIMMS)        # floor stroje = max Timm, held-out
stats = floor.statistic(found["real"], found["wheel"], timm_floor)                  # G, null G, margin, rank
power = floor.class_power(plants, threshold, timm_floor)                            # síla po třídách
```

## Floor (`floor`)

| co | význam |
|---|---|
| `statistic(real, nulls, floor)` | exces každého stroje nad průměrem tahů nuly minus jeho floor; G = největší; null G každého tahu proti ostatním (leave one out); margin = G − max null G; rank mezi tahy |
| `anchor_floor` | floor stroje = jeho největší exces nad rozdanými koly na Timmových semínkách pod kotvou; každé semínko držené stranou proti flooru ostatních (negativní kontrola); null G Timma pro práh T |
| `class_power`, `class_word`, `floor_at` | síla třídy = podíl jejích rostlin síly nad prahem po odečtení flooru stroje; slovo třídy (`candidate` / `no` / `below` / `?`) |
| `assemble`, `Space` | vektory jednoho textu z dílů checkpointů; `Space` = jak vlna mapuje díly na stroje a jak stroj vypíše |
| `require_sources`, `described`, `require_finite` | checkpoint pod jinými zdroji odmítnut (`box.sources.fingerprint`); nekonečné G nahlas |
| `top_table`, `languages_report`, `structure_report`, `reading_report`, `feeders` | výpisy verdiktu (řádek po řádku jako floory před sloučením) |
| `gather`, `readable`, `measure_readable`, `measure_unreadable`, `readable_top_table` | vlna 1: jeden Timm, floor = jeho margin (jeden bod) |

Parita: `tests/box/score/test_score_floor_parity.py` (integration) pustí floor 2e a 3d s otiskem čtecí vrstvy připnutým na hodnotu z checkpointů (`tools.refaktor.floor_parity`) a porovná výpis s výpisem z 29. 10. kromě času a sha registrace. 30. 10.: 2e 1312 řádků, 3d 1161 řádků shodných, 0 rozdílných; vlna 1 proti dnešnímu kódu 151 shodných (jediný rozdíl: jméno měřidla v registraci, přesunulo se sem).

## Moduly

| modul | co | odkud |
|---|---|---|
| `search_result` | `SearchResult`, `TOL` (tolerance čtení, stupně), `save`, `fmt` | `geo_readback.py`, doslova |
| `sigma_bands` | pásma sigma počtu `e` a `i` na slovo po stránkách: `HANDS`, `manuscript_tokens`, `manuscript_sigmas`, `hand_lengths`, `grid_sigmas`, `latin_stream`, `in_band` | `wheel_e_inverse.py` |
| `page_sigma` | `page_sigma`, `i_item`, `MIN_PAGE_ITEMS` | `f66r_column_e.py` |
| `piece_verdict` | `piece_verdict` (část žíhacího lamače proti nulám) | `lamac_view.py` |
| `floor` | floor verdiktu vln 1–3 (výše) | `geo_readback_floor.py`, `geo_readback2_floor.py`, `geo_readback3_floor.py`, `geo_readback2.statistic` |
