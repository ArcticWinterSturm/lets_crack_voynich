# Search score: `box.score`

What one search over the machines of a family found, how it is recorded and with what tolerance, and the floor of the verdict of the waves. Phase 1b of the refactoring brought here the names that live code takes from `geo_readback.py`, `wheel_e_inverse.py` and `lamac_view.py`; phase 2 (30 Oct) merged here the machinery of the three floors of the waves (`geo_readback_floor`, `geo_readback2_floor`, `geo_readback3_floor`) into `floor`.

## How to call it

```python
from box.score import search_result

search_result.save(Path(args.checkpoint), record, push=True)   # to disk through .tmp, in a pool run also to the store (box.job)
print(search_result.fmt(0.1234))                               # 0.123; an integer and text unchanged
```

The floor of a wave (the entry script of the wave keeps the registration, the breakdown of phases and the power tables; the box computes):

```python
from box.score import floor

space = floor.Space(name="3aq4", label="", used_size=g3.used_size, shard_machines=g3.shard_machines, machine_at=g3.machine_at,
                    machine_index=g3.machine_index, decode=g3.decode, null_wheel=g3.null_wheel,
                    timm_data=lambda found, timm_floor: (found, None, timm_floor, None, math.nan), word_joiner=".")
found = floor.assemble(space, "manuscript", searches["manuscript"], limit=0)        # parts of checkpoints -> whole vectors
timm_floor, null_max = floor.anchor_floor(box, space, searches, 0, g3.TIMMS)        # floor of a machine = max Timm, held-out
stats = floor.statistic(found["real"], found["wheel"], timm_floor)                  # G, null G, margin, rank
power = floor.class_power(plants, threshold, timm_floor)                            # power by class
```

## Floor (`floor`)

| what | meaning |
|---|---|
| `statistic(real, nulls, floor)` | the excess of each machine over the mean of the draws of the null minus its floor; G = the largest; null G of each draw against the others (leave one out); margin = G − max null G; rank among the draws |
| `anchor_floor` | floor of a machine = its largest excess over the dealt wheels on the Timm seeds under the anchor; each seed held aside against the floor of the others (negative check); null G of Timm for the threshold T |
| `class_power`, `class_word`, `floor_at` | power of a class = the share of its power plants above the threshold after subtracting the floor of the machine; the word of a class (`candidate` / `no` / `below` / `?`) |
| `assemble`, `Space` | vectors of one text from the parts of checkpoints; `Space` = how a wave maps the parts to machines and how a machine prints |
| `require_sources`, `described`, `require_finite` | a checkpoint under different sources is rejected (`box.sources.fingerprint`); an infinite G loudly |
| `top_table`, `languages_report`, `structure_report`, `reading_report`, `feeders` | printouts of the verdict (line by line like the floors before the merge) |
| `gather`, `readable`, `measure_readable`, `measure_unreadable`, `readable_top_table` | wave 1: one Timm, floor = its margin (one point) |

Parity: `tests/box/score/test_score_floor_parity.py` (integration) runs floors 2e and 3d with the fingerprint of the reading layer pinned to the value from the checkpoints (`tools.refaktor.floor_parity`) and compares the printout with the printout of 29 Oct except for the time and the sha of the registration. 30 Oct: 2e 1,312 lines, 3d 1,161 lines identical, 0 different; wave 1 against today's code 151 identical (the only difference: the name of the measure in the registration, it moved here).

## Modules

| module | what | from |
|---|---|---|
| `search_result` | `SearchResult`, `TOL` (tolerance of reading, degrees), `save`, `fmt` | `geo_readback.py`, verbatim |
| `sigma_bands` | sigma bands of the count of `e` and `i` per word by pages: `HANDS`, `manuscript_tokens`, `manuscript_sigmas`, `hand_lengths`, `grid_sigmas`, `latin_stream`, `in_band` | `wheel_e_inverse.py` |
| `page_sigma` | `page_sigma`, `i_item`, `MIN_PAGE_ITEMS` | `f66r_column_e.py` |
| `piece_verdict` | `piece_verdict` (a part of the annealing cracker against the nulls) | `lamac_view.py` |
| `floor` | floor of the verdict of waves 1–3 (above) | `geo_readback_floor.py`, `geo_readback2_floor.py`, `geo_readback3_floor.py`, `geo_readback2.statistic` |
