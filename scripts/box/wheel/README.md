# The wheel as discs that turn by angles: `box.wheel`

The foundation on which hypotheses about the f57v wheel are tested (RemoteFox 26 Oct 2026: "position-aware buffers in memory … rotate those buffers by shifts, only not by cells but by angles"; "a thread to the centre of the wheel, or a ruler, and copy what is on the other side, and half of that word"). A ring is a buffer of items and every unit in them carries a measured arc (`box.sources.wheel.glyphs`, measurement `scripts/f57v_glyph_angles.py`). A disc is a connected group of rings that turns as one piece.

## What to import for what

| I want | import | note |
|---|---|---|
| what lies under the line on one ring (an item or a gap, the sign under the line) | `cut.cross(ring, angle, atom)` | the angle in the drawn frame of the ring; from a turned wheel it is given by `Wheel.frame(ring, theta, side)` |
| what the line cuts out of an item | `cut.pieces(crossing, rule)`, `cut.split(crossing, rule)` | the rule `cut.Rule(atom, under)` is always named, there is no default |
| where the line must stand to cut out a given piece | `cut.where(ring, rule)` | derived from `cross` and `pieces`, no formula of its own |
| a wheel with turned discs, thread, ruler | `disc.Wheel(discs).rotate(d, degrees)`, `.thread(theta)`, `.ruler(theta)` | cuts by units of the canon |
| a word from the pieces of one line and at what turn | `compose.pieces(wheel, sides, rule)`, `compose.placements(...)` | |
| beaks, aiming, runs of marks, tables for the C core of VM2 | `geometry_vm` (`aim`, `Rotation`, `pointer`, `build_tables(..., under=…)`) | table = `cut` precomputed for all turns; a test guards the agreement |
| intersection, shift and merging of arcs | `arcs` | the only place |
| an angle as a human setting ("beak at `170 q4`") | `thread.point_at`, `thread.row_place`, `thread.row_place_named`, `thread.beak`, `thread.turn_of` | the beak is the tip of the bare `v` of a disc (`thread.beak_tip`, `thread.beak_ring`: for disc 34 the `v` of ring 3), not the line of the start of the disc `ROW_ZERO` 308.55° (since 23 Nov 2026; that stays only as a coordinate of the turn) |

## Cut: one place (`cut`, 10 Nov 2026)

What a line crosses and what it cuts out is told only by `box.wheel.cut`; `disc`, `compose`, `geometry_vm` and `thread` stand on it (until 10 Nov each computed it its own way and with a different rule for the sign under the line).

- **Fact** (`cross`): the item under the line or the gap between two, the atoms of the item, the atom the line passes through, how many centres of atoms it has already passed. No choice of the scribe.
- **Atom** = what the line does not divide: `GLYPH` (a glyph as measured on the scan), `SIGN` (a sign of the wheel: `ch`, `sh`, `169v` one sign), `UNIT` (a unit of the canon: `aiin` whole).
- **Rule for the atom under the line** (`under`): `BEFORE` goes to the piece before the line, `AFTER` to the piece after the line, `NEARER` to the side where more of it lies, `BOTH` both options as alternatives, `SKIP` it is omitted from both pieces (RemoteFox 8 Nov: "if yes, then you skip the sign").
- **Before the line / after the line** is in the reading direction of the item, not left / right, so it means the same on both sides of the ruler.
- **Line:** the thread (`THREAD`) goes from the centre outwards, the ruler (`RULER`) across the whole wheel; the back side of the ruler is the same line 180° further (`cut.frame(theta, turn, BACK)`).
- **Example** (f66r l. 5, I290): a thread through the centre of the `d` of the fourth quadrant of the row passes on ring 1 through the glyph `a` of the word `qokar`. Under `AFTER` and `NEARER` it cuts `qok` | `ar`, under `BEFORE` `qoka` | `r`, under `SKIP` `qok` + `r`.
- Tests `tests/box/wheel/test_cut.py`: invented sections with round numbers, facts read by eye from the scan (strips `images/teorie/f57v_strips_q*.jpg`), properties over every glyph, gap and rule, turned discs, a beak on a sign of the row, the ruler, agreement of the tables for the VM with the core.

## How to call it

`scripts/` on `sys.path` as for every script of the project (from the root `PYTHONPATH=scripts`, from `data/` `PYTHONPATH=../scripts`).

```python
from box import wheel

state = wheel.Wheel(discs="12|34", stacked=False)   # rings 1, 2 (+ dairal) stand, 3, 4 (+ centre) one disc
state = state.rotate(1, 5.3)                        # the inner disc by 5.3° clockwise; returns a new state
print(state.ruler(202.3).describe())                # ruler: what lies at 202.3° and 22.3° on every ring
state.thread(202.3)                                 # thread from the centre outwards: only 202.3°
state.at(202.3)                                     # cuts on one side
found = wheel.placements(word.readings(), wheel.pieces(state), most=2)   # where one line composes the word
```

```
PYTHONPATH=scripts ~/voynich_venv/bin/python3 -m box.wheel ruler 202.3 [--discs "1|2|34"] [--stacked] [--turn 1=5.3]
PYTHONPATH=scripts ~/voynich_venv/bin/python3 -m box.wheel thread 202.3
PYTHONPATH=scripts ~/voynich_venv/bin/python3 -m box.wheel word qokey [--most 3] [--thread]
PYTHONPATH=scripts ~/voynich_venv/bin/python3 -m box.sources wheel ruler 202.3      # the same through the door to the data
```

## Discs and turns

- **The layout** is a parameter, one of `LAYOUTS`: `1234`, `1|234`, `12|34`, `123|4`, `1|2|34`, `1|23|4`, `12|3|4`, `1|2|3|4` (rings from the outside inwards, `|` between discs; RemoteFox 26 Oct: "maybe there are 3 of those discs … we don't know which rotate together and which don't"). `dairal` (ring 5, outside ring 1) goes with the outermost disc, the centre (ring 0) with the innermost. The default is `12|34`.
- **Disc 0 (the outer) is the reference and stands**; `rotate(0, …)` is an error. The others turn against it by any angle, positive clockwise.
- **`stacked=False`**: every disc turns by itself. **`stacked=True`**: the discs of the parchment on top of each other (RemoteFox 6 Oct: "turning the bottom disc also turns all the discs above it"); the bottom one is the outer, larger one, so turning a disc also turns all the discs inside it. `turn(ring)` returns the resulting turn of a ring.
- The state is immutable (`frozen`); `rotate` returns a new one.

## Cut, ruler, thread

- `Cut`: ring, side (`front` θ, `back` θ+180), item (in a gap `None` and `neighbours` = the items before and after the line), the units **before** the line, **on** it and **after** it in reading order; `angle` = where the line crosses the ring as drawn; `fraction` = where in the unit on the line; `halves()` = the two halves of the item, the unit on the line once on the left and once on the right.
- Along a ring and along an arc (inscriptions of the centre, `dairal`) units are ordered by angle, clockwise. The **ray of the centre** (`aralarar`, `okeely`, `ocfhor okear`, `arkaldy`) is read from the centre outwards: the line runs along it and "on the line" are all the units whose angular extent contains it (near the centre a letter is many degrees wide).
- Rings 1 to 4 always give one cut (an item or a gap), the centre as many as the inscriptions the line crosses (from the outside inwards), `dairal` only when the line crosses it.

## A word from the pieces of one line (`compose`)

- **Piece** (`Piece`) = what the line cuts out of one item: the whole item, the half before the line, the half after it (the unit on the line to one or the other), for a ray also the units on the line. Every piece carries the arcs ψ where the line cuts it out; ψ = θ − the turn of its disc (for disc 0 ψ = θ).
- **Placement** (`Placement`) = a reading of a word composed of 1 to `most` pieces of different items of one line; for every disc it takes from, the arc ψ (the intersection of the arcs of its pieces). A disc it takes nothing from is free. Exactly, without a grid: the arcs come from the ends of units.
- The ruler at θ is the same ruler at θ+180 with the sides swapped; `placements` keeps only the half where the first arc starts below 180°.
- **Step** `step_between(a, b, discs)` = the smallest movement from a line that composes one word to a line that composes the next: |change of θ| + the sum of |changes of the turns of discs| (the turn absolute against the reference).

## Precision (from `data/results/2026-10-26_f57v_glyph_angles/f57v_glyph_angles_run.txt`)

- The ends of items of rings 1–4 are from the table of rings (`box.sources.wheel.rings`). On the ink they fit with a median of 0.05–0.10° and in 90 % within 0.2–1.15°.
- Cuts inside items of rings (the half-width of the valley of ink around a cut): median ±0.10–0.15°, 90 % within ±0.35°, at most ±0.8°. About 40 % of the cuts lie in a gap between glyphs, the rest on a join (bench, a gallows with a loop above a neighbour). At a join the estimate of glyph widths also decides. The check images `data/f57v_glyph_angles_ring*.png` show a shift of up to ~0.5° there (e.g. `e|e` in `okeeod`), so more than the width of the valley. The inscriptions of the centre are worse: median ±0.4°, 90 % within ±1.6°.
- In addition the centre of the angles: the circles of the scan have centres within 4 points of `SCAN_CENTRE`, which makes up to 0.25° on the rings and around 1° near the centre.

## Geometry for VM2 (`geometry_vm`)

Assignment `docs/distributed/vm/wheel_vm2_zadani_2026-10-29.md`, "Requirements 1 Nov 2026". The scribe takes a sign of the row, by one geometric move goes to the output ring and copies an item, a cut or a sign; the wheel is turned by beaks (RemoteFox 1 Nov: "you take the beak on 2 and point it at the next letter on 3. It's not a table, it was never a table. It's a wheel.").

- **Data:** items of rings 1–4 and the measured arcs of their glyphs from `box.sources.wheel.glyphs`. **Sign of the wheel** = a glyph, only `ch`, `sh` and `169v` are one sign (`pchchy` = `p ch ch y`); the reading `units` is not used for the cut.
- **Pointer** (RemoteFox 1 Nov: "two kinds of pointers … ruler and thread. and stepping the ruler and thread like a program counter", "it would be stepped along row 2"): stands on a place of the row (ring 2, places 0–67) and goes through the centre; the **thread** crosses the rings on its side (`front`), the **ruler** also on the opposite (`back`, +180°). It turns with the disc of ring 2.
- **Point of the item** the line passes through: `point` = a fraction of the arc, default 0.5 = **middle** (RemoteFox 1 Nov: "by default i'd go to the middle of the sign. like not the start or the end."), 0 start, 1 end. It applies to the pointer (the thread / ruler goes through the middle of the sign of the row) and to the aiming (the middle of the target is placed under the tip of the beak); a choice in Python, on the command line (`--point`) and in building the tables, `meta.point` carries the point used. The strips `images/teorie/f57v_strips_q*.jpg` draw the columns at the starts of the signs of the row (point 0): there above 169v in quadrants 2 and 4 there is a gap, in the middle `yty` (`y|ty`) and `shkeal` (`sh|keal`); in quadrant 3 the middle falls 0.025° behind the end of `dal` into the gap `dal` | `karody` (below the precision of the arcs).
- **Turn**: the layout of discs from `disc.LAYOUTS` (default `12|34`, at most three discs by the assignment; the code can also do four). Between every two neighbouring discs there is a **pair**; its turn is a choice: 0 = the drawing, otherwise the **aiming** of the anchor of one disc at an item of the other (`aim`). The turn of the inner disc of a pair against the outer = the angle of the tip of the anchor − the angle of the point of the target (the target is placed under the tip), in the range (−180, 180]. **Tip of the anchor** = the middle of its glyph `v` (measured). No grid of 68 steps. `Rotation.zero(layout)` = the wheel as drawn; `Rotation.of(layout, *aims)` = at most one aiming per pair; `Rotation.wheel()` gives the same position as `disc.Wheel`.
- **Runs** (RemoteFox 1 Nov: "v + r is not vr, but a separate sign v and a separate sign r.", "this applies to all pairs of signs on the wheel. there's e.g. 'd o l'. it should be able to do both options 'dol' and three separate signs"): a **run** = the longest sequence of at least two neighbouring items with `kind == "mark"` (from `box.sources.wheel`) on one ring, between which the gap is at most `RunRule.gap` **glyph heights** of the ring (the median outer − inner radius of its glyphs; one rule for rings of different radii). Default threshold 1.2: all gaps between the items of rings 1, 3, 4 are at most 0.91 of a height except two seams at the null (r3 `v`|`daiin` 1.47, r4 `l`|`o` 1.50), so a run never joins the end and the start of a ring. Ring 2 (the row, the ring of the pointer) has no runs in the default state (`RunRule.rings` = 1, 3, 4). `runs(ring, rule)` → `Run` (places, text, arc from the start of the first to the end of the last item, signs, gaps). Default runs (`python -m box.wheel.geometry_vm runs`): r1 `vsar` (3–4), `od` (6–7), `lm` (9–10), `fo` (14–15), `sy` (22–23), `ar` (30–31), `vr` (35–36), `dol` (42–44), `ok` (47–48); r3 `od` (4–5), `lo` (7–8), `sy` (13–14); r4 `ovlrm` (0–4), `efsylkxlr` (8–16), `orytlsdy` (19–26), `xsl` (32–34).
- **Mode** `separate` / `joined` / `both` (default `both`): `separate` every item separately, `joined` a run as one item (text joined, the cut inside by signs of the wheel as for a word, the gap between two items of a run is inside the run), `both` both readings as alternatives. Every crossing carries both: `Crossing.joined` (`RunCrossing` with the run, `cut`, `through`, `clearance`, `margin`; `None` outside a run) and `Crossing.readings(mode)`. The line is on a run when the separate reading falls on its item (also by the tolerance taken) or into the gap between two of its items; a word next to a run is never taken for a run. The aiming in `joined` targets items outside runs and runs, in `both` all items and runs (`targets`); `step(crossing, k, joined=True)` counts a run as one item. The anchor stays an item (`v` r1:35 aims with the tip of its `v`, `vr` is at the same time a run).
- **Anchors** `ANCHORS` (configuration, default by the assignment): the bare `v` at the null r1:0 (308°), r4:1 (305°), r3:30 (292°); `vs` r1:3 (332°), `v` next to `r` r1:35 (195°), `vo` r3:20 (173°); the `v` of the row r2:4, 21, 38, 55. An anchor aims only at the neighbouring disc; targets = items and runs of the rings `target_rings` of the second disc by the mode (`targets`; default rings 1–4, mode `both`).
- **Crossing** (`Crossing`): an item (a place on the ring from 0) or a **gap** (`GAP` = −1, with items to the left and right of the line); `clearance` in degrees: positive inside an item (to the nearer end), negative in a gap (to the nearer item). `tolerance` (default 0) allows a gap narrower than that to be taken as the nearer item; the crossing nevertheless keeps the negative `clearance` (`is_gap`), so the gap stays recognizable (the failure condition for the bench), never silently the nearest item.
- **Cut** (RemoteFox 1 Nov: "stepping through sign positions with the thread would give you a good plan of what word to cut above/below the row and how"): `cut` = the number of signs of the wheel to the left of the line (before it clockwise); where the sign the line passes through goes is told by the parameter `under` (default `nearer` = to the side where there is more of it; `before`, `after`; `meta.under` in the tables). `through` = the index of the sign the line passes through (−1 = in a gap of ink between signs, a clean cut), `margin` = degrees to the nearest centre of a sign where the cut would flip (the precision of the cuts ±0.1 to 0.35°, section Precision). `Crossing.halves()` gives both halves.
- **Moves** from any item (ring, place): `thread` (the same angle on ring k, `side=BACK` opposite across the centre), `above` / `below` (the neighbouring ring outwards / inwards, on the strips above / below), `opposite`, `step(crossing, k, joined)` (the k-th item to the right, k < 0 to the left; from a gap +1 = the item to the right of the line, −1 to the left; `joined` a run as one item, represented by its first place), `find_sign(text, ring, fold)` (items of the same sign, `fold` e.g. `{"p": "f"}`, default without merging). A step along the input ring does not exist (RemoteFox: "no rot1").
- **Centre**: the angles are polar around `SCAN_CENTRE`; eight circles fitted to the scan have a centre 0.6 to 4 points aside, which shifts an angle by at most 0.25° (ring 4), less than the precision of the cuts. The line goes straight through `SCAN_CENTRE`.
- **Edges**: angles are rounded to 1e-9° so that a line exactly at the start of an item (aiming the target under the tip, a pointer on its own item) falls deterministically inside.

## Tables for VM2

`build_tables(layout, anchors, target_rings, rings, point, tolerance, mode, rule)` → `Tables`; `save(path)` writes one `.npz` (`np.savez_compressed`), `Tables.load(path)` loads it and rejects another `format`.

**Turn** = a tuple of choices, one per pair (pair j between disc j−1 and j, choice 0 = the drawing). The crossing on ring k depends only on the pairs between the disc of ring 2 and the disc of ring k (`meta.rings[k].pairs`), so every ring has its own table indexed only by their choices (`np.ravel_multi_index`, the first pair slowest). With two discs it is one index of a choice; rings on the disc of ring 2 have a table with one row.

| field in `.npz` | shape | type | what |
|---|---|---|---|
| `ring{k}_item` | [T_k, 68, 2] | int16 | place of the item on ring k (from 0), −1 gap |
| `ring{k}_cut` | [T_k, 68, 2] | int8 | signs of the wheel to the left of the line under the rule `meta.under` (`nearer`, `before` or `after`; for an item taken by tolerance 0 or all) |
| `ring{k}_through` | [T_k, 68, 2] | int8 | the sign the line passes through, −1 between signs or outside an item |
| `ring{k}_first`, `ring{k}_last` | [T_k, 68, 2] | int8 | facts of the cut without a rule: `first` = how many signs lie whole before the line, `last` = the same including the sign under the line (`first` = `last` between signs). Every rule of `box.wheel.cut` is a choice between them: `before` cuts at `last`, `after` at `first`, `skip` takes the piece before the line up to `first` and the piece after the line from `last`, `both` are both options |
| `ring{k}_clearance` | [T_k, 68, 2] | float32 | degrees: + inside an item, − in a gap |
| `ring{k}_margin` | [T_k, 68, 2] | float32 | degrees to the nearest centre of a sign, NaN outside an item |
| `ring{k}_left`, `ring{k}_right` | [T_k, 68, 2] | int16 | the item to the left and right of the line (inside an item it itself) |
| `ring{k}_turn` | [T_k] | float64 | the turn of the disc of ring k against the disc of ring 2 |
| `ring{k}_run` | [T_k, 68, 2] | int16 | the run the line is on (index of the run of ring k), −1 outside a run |
| `ring{k}_run_cut`, `ring{k}_run_through`, `ring{k}_run_first`, `ring{k}_run_last` | [T_k, 68, 2] | int8 | the same as `cut`, `through`, `first` and `last`, by the signs of a run (0 and −1 outside a run) |
| `ring{k}_run_clearance`, `ring{k}_run_margin` | [T_k, 68, 2] | float32 | the same as `clearance` and `margin`, to the edges of a run and the centres of its signs (NaN outside a run) |
| `ring{k}_item_run` | [N_k] | int16 | for every place of ring k its run, −1 outside a run |
| `ring{k}_runs` | [R_k, 2] | int16 | every run: the first place and the number of items (a run across place 0 continues from 0) |
| `same_sign` | [68, 4, w] | int16 | for a place of the row and ring 1–4 the places of the same sign, padded with −1 |
| `meta` | scalar | str | JSON below |

The fields `ring{k}_run*`, `ring{k}_item_run` and `ring{k}_runs` are in the table only in the mode `joined` and `both`; in `separate` they are missing (`meta.runs.fields` empty). A ring without runs (the default ring 2) has `ring{k}_run` all −1 and `ring{k}_runs` of shape [0, 2].

Axes: T_k = the combination of the choices of the pairs of ring k, 68 = the place of the row the pointer stands on, 2 = the side (0 `front` = thread, 0 and 1 = ruler), N_k = the items of ring k, R_k = its runs. `meta`: `format` (`vm2_geometry/3`, since 10 Nov 2026 with the fields `first` and `last`), `layout`, `discs`, `pointer_ring`, `sides`, `pointers` (`thread` [0], `ruler` [0, 1]), `point` (the point used, default 0.5), `tolerance`, `under` (the rule of the field `cut`), `runs` (`mode`, `gap` and `gap_unit` of the glyph height, `rings`, `fields` the fields of runs, `no_run` −1), `gap`, `anchors`, `target_rings`, `pairs` (every choice: anchor, target with place, text and `run` = the index of a run or −1, turn; choice 0 `null`), `rings` (for every ring `pairs`, `shape`, items with place, text, kind, arc, signs of the wheel with arcs and the quality of the measurement and `run`, and `runs`: index, places, text, arc, gaps in glyph heights, signs), `source` (sha of the table of rings and of the glyph angles).

**How the VM reads both readings:** `separate` takes only `ring{k}_item` and the like; `joined` where `ring{k}_run` ≥ 0 takes the run (`meta.rings[k].runs[run].text`, cut `run_cut`), elsewhere the item; `both` where `ring{k}_run` ≥ 0 has two alternatives (an item or a gap, and a run). A step by items in `joined` from `ring{k}_item_run` and `ring{k}_runs` (a run = one item).

**Conversion in one step:** `Tables.dense(field)` → [rotation, 68, 2, 4] (rotation = the unrolled choices of all pairs, rings 1–4 in the last dimension); `Tables.lookup(ring, choices, place, side)` one record.

Size (default anchors, all targets, mode `both`, point 0.5; in memory all fields, the file compressed):

| cut | choices of pairs | turns | tables | in memory | file |
|---|---|---|---|---|---|
| `12\|34` | 896 | 896 | r3, r4 [896, 68, 2] | 6.9 MB | 1.30 MB |
| `1\|234` | 844 | 844 | r1 [844, 68, 2] | 3.2 MB | 0.59 MB |
| `123\|4` | 514 | 514 | r4 [514, 68, 2] | 2.0 MB | 0.46 MB |
| `1\|2\|34` | 445 × 497 | 221,165 | r1 [445, …], r3, r4 [497, …] | 5.5 MB | 1.03 MB |
| `1\|23\|4` | 667 × 337 | 224,779 | r1 [667, …], r4 [337, …] | 3.8 MB | 0.76 MB |
| `12\|3\|4` | 495 × 113 | 55,935 | r3 [495, …], r4 [55,935, …] (across both pairs) | 215 MB | 46 MB |

The table is from 1 Nov 2026, on the wheel before the change of the reading of 2 Nov (ring 4 now has 36 items, `dar` is `d` `as`), not remeasured.

The mode `separate` has choices without runs (`12|34` 820, `12|3|4` 456 × 102 = 46,512 turns, 103 MB in memory, 23 MB file) and has no fields of runs. One anchor (the bare `v` r1:0) per ring 3 for `12|34` in `separate`: 32 turns (31 + the drawing). Building the tables under 1 s, `12|3|4` in `both` 8 s and a ~340 MB peak (in pieces of 2,048 turns).

## What is not here yet

- a null for composition (turned rings, items shuffled among places, the words of a line in another order; a draft at the end of `data/results/2026-10-26_f76r_ruler_line/f76r_ruler_line_run.txt`);
- a cut inside a unit (bench `cth`, one letter of three glyphs): today a unit on the line goes whole into one half;
- pool: like `box.sources` only local for now.

## Files

| file | what it does |
|---|---|
| `cut.py` | the core of the cut: `cross`, `Rule`, `split`, `pieces`, `where`, `frame`; vectorized `cross_many` over `Layout` (for the tables) |
| `arcs.py` | arcs: `arc`, `holds`, `meet`, `shifted`, `gap`, `merged` |
| `disc.py` | `Wheel` (layout, `stacked`, `rotate`, `turn`, `frame`, `at`, `ruler`, `thread`), `Cut`, `Ruler`, `LAYOUTS` |
| `compose.py` | `pieces`, `placements`, `step_between`; `Piece`, `Placement` |
| `envelope.py` | the envelope (RemoteFox 1 Nov): `index(mode, rings)` every continuous run of letters of every reading of every item of the output rings (default 1–4; without ring 2 = the row only an input) → `Location` (ring, place of the ring from 0, item, letters and glyphs in the item, whole / cut, cut of the `a` family, numbered sign, angle and quadrant only as an aid, opener); `decompose(word, mode, rings)`, `decompose_spellings(...)` → `Envelope` with `Variant` (a lattice of pieces, readings of benches, joined sections of ligatures, `count()`, `fewest()`, `decompositions()` starting from the cheapest for a human); `catalog(page, mode, rings)` for f49v, f58r, f85r1, f66r (paper). A word and an item by the same function `unit_options` in the mode `wheel` (default: `sh`, `ch` and bench gallows as signs, as written; no output ring has a bench, a word with it does not decompose and `Variant.off_wheel()` / `Envelope.off_wheel` name that sign), `wheel_before_9nov` (`SPLIT_MODE`, for reproduction: a bench as the canon `e` X `e`, opener `c` = place 16 of the row + X, ligature X `ee` / X `ch` in one piece; a bare `c` also as an opener) or `bench` (canon up to 1 Nov: `ch` = `ee`, `sh` = bench); the `a` family one sign, but a cut inside allowed and counted; no discs or turns. Tests `tests/box/wheel/test_envelope.py` |
| `geometry_vm.py` | the geometry of the wheel as data for VM2, layer 1 (sections "Geometry for VM2" and "Tables for VM2" below): anchors `ANCHORS`, `aim`, `Rotation`, `pair_choices`, `rotation_count`; moves `thread`, `above`, `below`, `opposite`, `step`, `find_sign`, `pointer` (thread / ruler on a place of the row, default point middle); `Crossing` (an item or a gap, cut by signs of the wheel, `joined` reading of a run, `readings(mode)`); runs `RunRule`, `runs`, `Run`, `RunCrossing`, `targets`; `build_tables` → `Tables` (`save`, `load`, `lookup`, `dense`). Command line `python -m box.wheel.geometry_vm pointer 2 --point 0`, `runs`, `count --layout 1\|2\|34 --mode joined`, `tables out.npz --layout 12\|34 --run-gap 1.2`. Tests `tests/box/wheel/test_geometry_vm.py` |
| `thread.py` | pieces under one thread (`Spot`, `spots`), a word from one thread with exact turns of discs (`compositions`, `one_thread_turns`), an angle as a human setting (`point_at`, `row_place`); geometry, no choice of the scribe |
| `ways.py` | ways and striking out (10 Nov 2026): `wirings(layout)` (which disc carries the mark that cuts which ring), `Wired(layout, wiring, rule).ways(word, most)` (every way in which a wheel of three discs writes a word from one to `most` pieces at one position), `left(rows, turning)` (what remains of the ways when at most one disc is turned between neighbouring words, and where the row tears), `describe(way)` (what lies under each cut). Tests `tests/box/wheel/test_ways.py` |
| `windows.py` | a window along a ring (16 Nov 2026): a continuous run of signs between two lines that does not care about the end of an item. `ring_items(ring)`, `runs(items, longest)` (every run with the item where it starts and the number of borders it crosses), `ways(word, found, windows)` (a word as one to several windows), `kind` (`INSIDE`: also inside items, `OVER`: only across a border), `borders` (which neighbourings the word needs). Tests `tests/box/wheel/test_windows.py` |
| `blocks.py` | a ring as blocks around the circle (16 Nov 2026): an item with a gap before it and signs with angles, so the items can be dealt in a new order and the ring laid out again with angles. `blocks_of(ring)`, `origin_of(ring)` (the angle of the wheel from which the ring is counted: the end of the last item), `dealt(wheel, rng)`, `laid(blocks)` (signs, arcs, the block of each sign), `runs_of(laid, ending)` (every run of signs across the ends of items with the arc where a thread may stand: before the first sign, or after the last), `borders_of(blocks)` (borders of neighbouring items as pairs of signs with the arc of the gap), `turns_of(first, second)` (turns of the second ring against the first at which one thread stands in both arcs). Tests `tests/box/wheel/test_blocks.py` |
| `dealt_items.py` | a null of a dealt wheel at the level of `cut` (21 Nov 2026), so everything above `cut.items` cuts it (dialing, knife, compose, disc): `dealt_rings(rings, rng, kept, pooled)` the items of every ring dealt among its places (with `pooled` among the places of all given rings), glyphs and units stretched onto the arc of the place, items with a mark (`knife.SPECIAL`) stand; `laid_onto`, `holds_mark`; `install(seed, rings, kept, pooled, matched)` replaces `cut.items` for the whole process and rejects a process that has already cut (the wheel then holds caches); with `matched` (22 Nov 2026) an item goes only onto the place of an item with the same number of signs (`of_one_length`), so the signs keep their drawn width: a freely dealt wheel puts a one-sign item over a long place and its sign then takes up to 7 signs of the row (`pair_readable widths`). A counterpart of `angle_rings.dealt` for the wheel by angle. Tests `tests/box/wheel/test_dealt_items.py` |
| `rays.py` | what lies on a ray of the wheel in the drawn position (7 Dec 2026; the reading "the stem gives the ray, the edit the ring"): a ray goes through the middle of an item of the row on ring 2 (quarter 0 to 3, place 0 to 16), `ray_angles()` are their angles, `under(items, angle)` the unit of the canon of a ring whose arc holds the angle (in a gap the one with the nearer edge), `table(rings)` the sign at every (quarter, place, ring); ring 2 is the row itself, rings 1, 3, 4 are read under the ray, with the rings from `dealt_items.dealt_rings` the same rays across a dealt wheel (null: the fixed position of the discs is just a fixed table). `drawn_rings()` gives the rings in the shape for `dealt_rings`. Tests `tests/box/wheel/test_rays.py` |
| `knife.py` | a mark of the wheel as a knife, without a thread (10 Nov 2026): `markers` (the sign of an item as a line; `SPECIAL` = beaks and signs that the text does not write), `knives(layout, …)` (a mark and a ring on another disc), `under(wheel, knife, atom)` (what lies under the mark, how the wheel stands), `reach(knife, rule)` (for every piece the arcs of the mutual turn of the two discs, from `cut.where`), `turns` and `writes(layout, program, word, rule)` (at which turn of the inner disc the program writes the word; a wheel of two discs). A wheel of three discs: `stands(layout, program, word, rule)` (positions as arcs of three mutual turns, `Stand`), `standing` and `stood` (one position as a turn of discs for `disc.Wheel`), `chains` (words in a row, at most one disc moves between neighbours), `most_held` (the setting of two discs at which the most words of a row come out, the third carries); `reach(…, moved)` shifts the items of a ring (null). At the place of the mark on its own disc it does not matter there. Tests `tests/box/wheel/test_knife.py` |
| `dialing.py` | a disc set by a mark onto a sign of the row (13 Nov 2026; RemoteFox 10 Nov: "they're definitely not set to an angle, but to a sign"): `place_angles` (68 places of the row, place 0 = `o` on the line of the start), `turns(dial)` (the turn of a disc when its mark lies on every place), `table(knife, kind, rule, marker_dial, ring_dial)` (the piece that the knife cuts off at every pair of places; kinds `whole`, `before`, `after`, `on`; the rule `both` is rejected), `crossed` (the same as a fact, with memory); wheel `12\|3\|4`, the row stands |
| `two_discs.py` | a wheel of two discs read along the rays of the row (7 Dec 2026; a hypothesis of the outer reader, an axis, not a fact): rings 1 and 2 stand, the inner disc (3 + 4) is set by a mark (`drawn`, `v3`, `v4`) onto a sign of the row (`turn` 0..67) and stands. `Discs.drawn()` / `Discs.dealt(seed)` (a null `matched` as data, several wheels in one process, nothing is installed), `standing(turn, dial, reach)` → `Standing`: for each of the 68 places of the row, what its ray meets on ring 1 and on rings 3 and 4 (`Lying`: the item, the sign under the ray, the number of signs of the row above the item up to the ray and from it; `reach` = the nest, also neighbouring items). `Shape(outer, inner, ring)` says what is copied (the whole item, head / end measured by the count on the row or by the sign under the ray, the sign of the row itself), `Standing.table(shape)` → `Table`: the encipherer `write(letter, quarter)` and the decipherer `read(word)` (a set of letters: one = read, more = ambiguous), `ways_at` (from which item the word is). Tests `tests/box/wheel/test_two_discs.py` Since 8 Dec 2026: the omission step `Skip(what, when)` on the inner piece (`under`, `first`, `o`, `beak`, `row`; `always` or by the state `on1 on3 on4 off1 off3 off4`), `Standing.table(shape, skip)`; axes of the width of the ray in `standing(turn, dial, reach, slack, nest, count)`: `count` = how a neighbour of the nest is counted (`item` across the whole item as 7 Dec, `edge` one sign of the row), `nest` = nest / tolerance on `both`, `outer`, `inner`, `slack` = the tolerance of the ray in a fraction of a place of the row (0.5 = ± half a place); nulls that move `oteeody`: `Discs.dealt(seed, matched=False)` and `Discs.dealt(seed, slip=True)` |
| `two_beats.py` | two beats and two pointers over `two_discs` (8 Dec 2026; a composition of the pieces of 4 to 8 Dec, a proposal of the outer reader, an axis, not a fact): the beat of the outer stem is the table `two_discs` at a turn (`Cipher.outer(setting)`: word → letters of the row), the beat of the window is a second pointer standing on a place of the row (`Window(anchor, width, bare)`) that on the inner disc sees 1 to 3 neighbouring items of rings 3 and 4, and the word is `ch` / `sh` (with `bare` also nothing) + the end of an item cut anywhere (`Cipher.inner(setting)`: word → `Cut(prefix, ring, off, at)`); `Setting(turn, skip)` is the state of a section (turn, omission of `o`), `Bench(kind, steps)` + `settings_along` a step of the turn at a bench (`step` one for the book, `sign` by the gallows, `skip` toggles the omission, `none`), `beats_along` the order of beats along the words of a line (a bench may turn it); the pair `Cipher.write(beat, symbol, setting)` / `read(beat, word, setting)`, `ambiguous`, `shown(discs, turn, anchor, width)`. `two_discs.py` does not change (its fingerprint is in finished registrations). Tests `tests/box/wheel/test_two_beats.py` |
| `readers.py` | **hypotheses about the scribe, not facts about the wheel:** a greedy reader (`greedy`, tie rules), the fewest positions of the thread (`fewest_positions`, `line_walk`, `movement_walk`); moved from `thread.py` on 10 Nov without a change of code |
| `moves.py` | **hypotheses about the scribe, not facts about the wheel:** four turning discs between the words of a line (RemoteFox 8 Nov: "we'll have to assume that all 4 or three rotate"), the thread stands, the discs turn: `shapes_of` / `inner_shapes` (shapes of a word from one position under a grouping, pruned), `solve_free` (the fewest moves per line, then pieces; `holds` what holds in all solutions), `Step` + `solve_step` (a step prescribes the moves and the choice of the shape by the state of the wheel; the setting that writes the most words, and for the others `breaks`: which disc and by how much), `wheel_state` (what lies under the thread on every ring, where the beaks aim), plant `plant_word` / `plant_line`. Exactly on intervals, intervals numbered by discs (`DiscArcs`). Tests `tests/box/wheel/test_moves.py` |
| `__main__.py` | command line `ruler`, `thread`, `word` |

Tests: `tests/box/test_wheel_ruler.py` (angles grow inside an item, the ruler at 202.3° crosses `okeey` and at 22.3° `okey`, `dairal` above `v`, turning and composing against the ruler).

## Pulled out in phase 1b of the refactoring (30 Oct 2026)

Modules with the names that live code took from crackers and analyses; bodies verbatim, imported as `from box.wheel import readback` and the like (the package does not re-export them, `box.wheel.Wheel` stays the disc by angles).

| module | what | from |
|---|---|---|
| `readback` | the world of wave 1: `World`, `Page`, `WheelTable`, `PieceTable`, `Batch`, `Member`, `Machine` (`BATCHES`, `MEMBERS`, `MACHINES`), `make_text`, `forward`, `word_move`, `Reader`, `decode`, `measure`, `null_draw`, `reading_report`, `top_table`, language models of reading | `geo_readback.py` |
| `machine_spaces` | machines of wave 2: `SPACES`, `space_batches`, `space_members`, `Batch`, `Member`, `Machine`, `Wheel`, `real_wheel`, `r1beak_angles`, `events`, `write` | `geo_readback2.py` |
| `atlas` | atlas of the wheel: `load_wheel`, `RINGS`, `word_readings`, `PieceIndex`, `PathTable` (reads the table of rings and the reading itself, not through `box.sources`) | `wheel_atlas.py` |
| `icount` | the count of `i` as an instruction: `DISCS`, `codes`, `groups`, `Fit`, `Shim`, `within`, `plug_in_mi` | `icount_instruction.py` |
| `programs` | `Wheel` of programs of brute force (`Program`, `cut_turn`) | `wheel_programs.py` (archive) |
| `device_letters` | `fold` of a text into the letters of the row (`FOLD`, `LETTERS`) | `f57v_device.py` (archive) |

Example: `from box.wheel import readback; world = readback.World.build(); page = readback.Page.of_f66r()`.
