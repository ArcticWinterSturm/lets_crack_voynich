# Analysis of today's wheel VM (`wheel_vm.c` + `wheel_vm.py`)

The first session according to the [VM2 brief](wheel_vm2_zadani_2026-10-29.md), point "For the first session": what today's machine does exactly, where it has hidden holes, where the interpretation of the alphabet leaks into it, and a proposal of a small general instruction set. Read over `main` 0455ff33 (30 Oct 2026). References like `wheel_vm.c:315` are lines of files in `scripts/`; `geo:1380` is `scripts/bruteforcers/geo_readback/geo_readback.py`. The code was not changed in this session.

## In short

- The interpreter is small (about 250 lines of 1,505, `wheel_vm.c:238–491`), the rest is scoring (about 1,000 lines). **Compilation into a table already exists today:** `compile_letter` (`wheel_vm.c:404–456`) runs the LETTER block for every (state, letter) and stores (view, column W, next state). That is the finite transducer of the brief, just without a name. VM2 generalizes it, does not invent it.
- The **state** is four registers P, R, G, C, budget `MAXS = 1,088` (68 × 16, `wheel_vm.c:36`), not 4,352 as the brief says. Programs of the human space take at most 816 (68 × 3 × 4).
- 10 opcodes (+ `END`) and 5 "sign operations" in the header (`jmpq`, `view`, `beak`, `shift`, `graph`), which run inside `find`.
- **The alphabet leaks in nine places, not three** (list in section 3). The biggest is outside the instructions: in the unit `letter` the VM reads from every word of f66r **only one reading**, selected by the alphabet of signs (`sh` → `d e e`, bench → `e e t`), against the canon "alternatives per occurrence".
- The tables run on the fixed canon `CANON`. The switch is prepared in `box.sources` (`wheel.glyphs(ring, alphabet)`, `f66r.lines(reading, alphabet)`), but `geo_readback` does not pass it and `Machine` has no alphabet parameter.
- Proposal: **8 instructions** (`MOV`, `ADD`, `TAB`, `BR`, `CHOOSE`, `FAIL`, `READ`, `PUT`) over registers with a declared kind (hole / state / auxiliary) and range; every opcode of today is composed of them as a macro. Agreement is verified by comparing transition tables, not the score.

## 1. State and holes today

### Registers

The model of state in three levels (Fable 26 Oct), `wheel_vm.c:55–62`, description `wheel_vm.py:13–22`. All are integers with no declared range; the range follows only from `mod` at the place of use.

| register | level | range in practice | who changes it | state / hole |
|---|---|---|---|---|
| `D1` | page | 0–67 | `set` | hole (all programs leave it at 0) |
| `D2` | page | 0–67 | `set D2 page 1` (only discs 1\|2\|3\|4) | hole, the turn of ring 3's own disc |
| `D3` | page | 0–67 | `set` | **dead**: read only by disc 2 (`wheel_vm.c:307`), and that has no view (`wheel_vm.py:332–339`) |
| `ORIGIN` | page | 0–16 | `set ORIGIN page 0`, `colkey` | hole: where on the row the alphabet starts |
| `DIR` | page | ±1 | `set DIR` (a constant in the program text) | hole: direction of the alphabet |
| `RING` | page | 0–3 | `set` | hole: the output ring, when R is not a state |
| `E`, `I`, `KT` | page | – | only `reset` | **dead**: no instruction reads them |
| `B` | line | 0–67 | `set B search 0` | hole per line: the beak at the start of a line |
| `D2L`, `ORIGINL` | line | – | `set` | read (`wheel_vm.c:274`, `:306`), but no generator sets them |
| `P` | cursor | 0–67 | `find`(shift), `step`, `align`, `mark turn/back`, `colkey`, `reset cursor` | **state** |
| `R` | cursor | 0–nR−1 | `graph_step`, `mark ring`, `reset cursor` | **state**, when `dynamic R=n` |
| `G` | cursor | 0–3 | `graph_step`, `find` (op `graph`) | **state**, when `dynamic G=n` |
| `C` | cursor | 0–nC−1 | `inc` | **state**, when `dynamic C=n` (no generator uses it) |
| `Q`, `L`, `LAST`, `VIEW`, `CELL`, `OVR`, `EMITS`, `BAD`, `NW`, `CL`, `CC`, `MK`, `QU` | auxiliary | – | inside a block | neither state nor hole; `QU` unused |

### What is state

The state that goes through Viterbi is only the cursor: `s = ((C·nG + G)·nR + R)·68 + P` (`pack`/`unpack`, `wheel_vm.c:240–256`). The number of states is `S = 68 · nR · nG · nC` and a program with `S > 1,088` is rejected by `setup` (`wheel_vm.c:657–658`, error −2). The buffers are `S × 17` (state × class of letter), because the language model is a bigram over 17 classes: the real width of Viterbi is thus up to 18,496 cells.

The static registers (the first 12) are guarded by the interpreter: a LETTER or WORD block that changes a static register is rejected (`wheel_vm.c:422`, `:487`, error −13). A LETTER block must on every path emit exactly one `emit` (−12). A word may have at most 40 units (`MAXLEN`, −14).

### Where the holes are filled

| hole | where | how many values | who searches |
|---|---|---|---|
| shape of the program (view: ring, piece, line shape; step; table of sign operations; `markring`, `markrun`; `sense`; `unit`; `slip`) | program text | every combination = another program | pool (human space `HUMAN_AXES`: 769,824 combinations including dead ones, `wheel_vm.py:918–931`) |
| `DIR` | program text (`set DIR 1`) | 2 | ditto, it is the axis `direction` |
| `ORIGIN` | `page_in[0]` | 17 | Python, the loop `STARTS` (`wheel_vm.py:1061`, `:1125`) |
| `B` per line | vector of settings `search`, slot 0 | 68 per line | C, `n_set = 68` (`LINE_SETTINGS`, `wheel_vm.py:1062`), mode 2 |
| `D2` (1\|2\|3\|4) | `page_in[1]` | 68 | Python (dropped from the measurement today, it would multiply the search 17×) |
| events of the f66r column (wave 1) | `colkey`, arrays `ev_reset/ev_turn/ev_origin` from `Page.events` (`geo:1384–1431`) | member of wave 1: setting block/line, rule place/order/ring4, lone sign reset/next | wave 1 (10,368 machines) |

### Implicit holes (fixed, declared nowhere)

1. **`SRC_SEARCH` changes meaning by mode.** `set REG search K` reads `u->search[K]` (`wheel_vm.c:325`). In mode 0 and 1 and in `vm_decode` without `per_line` both PAGE and LINE get the same vector, so B is the same on all lines. In mode 2 and 3 with a PAGE block `search = NULL` (`page_start`, `wheel_vm.c:1133`) and `set X search K` in a PAGE block gives **silently 0**.
2. **Lines are independent in mode 2.** Every line starts in a single state (`P = D1 + B`, `R = RING`, `G = C = 0`) with the distribution of classes by the unigram (`wheel_vm.c:1182–1186`, `start_alpha :869`). The state is not carried from line to line. In mode 0 and 1 it is carried, but `reset cursor` in LINE collapses it into one point anyway.
3. **B acts only once, at the start of a line.** The batch mode zeroes B after computing the start (`wheel_vm.c:1187`), so that the settings can be counted by sixteens. It works only because `batchable` forbids `reset` inside a line (`:1090–1097`).
4. **`n_set` is the only loop over a hole that C does**, and only over one vector of 4 slots (`NSLOT`). ORIGIN, D2 and everything else is searched in Python or by the pool.
5. **`page_in`/`line_in` are by the docstring inputs from the text** (the column sign, the counts of `e` and `i` of the page, `wheel_vm.py:19–20`), but in `ReadBack` they serve as the loop over ORIGIN. One channel for two different things.
6. **Read-back is looser than writing.** The column W of every cell contains the piece and the piece with the glyph of ring 4 in front (`wheel_vm.py:382–383`), even if the program has no `emit … glyph`. Writing (`vm_forward`) writes only the piece.
7. **A ray in a gap takes the nearest piece** (`PieceTable.pick_index`, `geo:1736–1743`) and pieces up to the tolerance `TOL = 1` click go into the column W too (`geo:114`). In the example below it happens three times of 11 steps.
8. **The noise is fixed:** scribe error `ERR = 0.04`, foreign units `FOREIGN = 0.1`, span length at most `FOREIGN_SPAN · |piece| + 2` (`geo:115–121`). Nobody searches these holes.
9. **The static registers from WORD0 are taken from the last run** of the loop over states (`wheel_vm.c:485–486`): the assumption that `colkey` gives the same ORIGIN from all states. It holds today because ORIGIN from an event does not depend on the state.

## 2. Opcodes one by one

Instructions have 4 ints `[op, a, b, v]`, a block has at most 16 instructions, five blocks: PAGE (start of a page), LINE (start of a line), WORD0 (before every word), LETTER (every letter of the plaintext), WORD (after every word) (`wheel_vm.c:45`, assembler `wheel_vm.py:142–249`). The dispatch is a chain of `if` in `run_block` (`wheel_vm.c:315–379`). Writing (`vm_forward`) and read-back (`compile_letter`, `word_map`) run through the same `run_block`, differing only in whether `out` is non-null.

The line **Alphabet:** at an instruction means a place where the instruction or its table assumes a concrete interpretation of the signs of the manuscript or of the wheel.

### `reset all|page|line|cursor` (`wheel_vm.c:258–271`)

```
page:   D1..KT = 0; DIR = 1
line:   B, D2L, ORIGINL = 0
cursor: P = (D1 + B) mod 68; R = (nR > 1) ? 0 : RING; G = 0; C = 0
```

Drawn position: the beaks on one ray (308.55°), `o` = place 1. Hole: the cursor always starts at `D1 + B`, never elsewhere.

### `set REG VALUE | search K | page K | line K` (`wheel_vm.c:323–328`)

```
REG = const | search[K] | page_in[K] | line_in[line][K]
```

Hole: the meaning of `search` by mode (implicit hole 1).

### `colkey` (`wheel_vm.c:329–332`)

```
if ev_reset[t] >= 0: P = ev_reset[t]
P = (P + ev_turn[t]) mod 68
ORIGIN = ev_origin[t]
```

Events of the f66r column by words for wave 1 (`Page.events`, `geo:1384`): the first sign of the block sets the beak, the second the start of the alphabet, the third the line. It works only on a page with a column of signs; the choice "sign → place of the row" is fixed too (`mark_key`, `p` read as `f`, `geo:1434–1440`).

### `find [ring4]` (`wheel_vm.c:283–301`)

```
place = (ORIGIN + ORIGINL + DIR · L) mod 17                  # letter → place of the row
if ring4:      j = find4[place]; if j < 0: BAD; Q = P + j     # first copy of the sign on ring 4
elif quarter[G] >= 0:  Q = 17 · quarter[G] + place            # quadrant by the node of the graph
else:          Q = P + ((place − P) mod 17)                   # first occurrence of the place in the direction from the beak
op, arg = OPT[place]                                          # sign operation from the header
  jmpq k:  Q += 17 k
  view v:  OVR = v                                            # this sign writes from another view
  beak:    Q = P
  shift k: P += sense · k; find again (depth ≤ 3)
  graph:   graph_step
```

What it depends on: the plaintext is folded into 17 classes (`LETTERS17 = "abcdefghilmnorstu"`, `fold`: `p`=`f`, `q k c`=`c`, `j y`=`i`, `v w`=`u`, `x z`=`s`, `geo:122`, `:1877`) and a class is laid on the row linearly (`ORIGIN + DIR·L`). That is an assumption about the alphabet of the plaintext, not of the manuscript, but it is hard-wired.
Implicit holes: "first occurrence in the direction" (never the second), the recursion of `shift` at most to depth 3, `find ring4` dead (ring 4 has no places 9 and 16, `dead()`, `wheel_vm.py:942–943`).
**Alphabet:** `find4` and place 16 of the row. Place 16 is `c` (in the first quadrant `I`), which `f57v_reading.READ` reads firmly as `e` (`scripts/f57v_reading.py:44`). That fixes that `place_of("e") = 16` and that on ring 4 `e` is looked for. This is exactly the question from the addendum: is there an `e` on the wheel, or the `c` of `ch`, which says "the sign goes into a bench".

### `step K | letter | run | length | cipherlast | cipherclass | wordlast` (`wheel_vm.c:336–344`)

```
m = K | L+1 | running[P] | NW | CL | CC | place(LAST)
P = (P + sense · m) mod 68
```

`NW`, `CL`, `CC` are features of the cipher word just written (length, place of the row of the last unit, 1 when the last unit is `o l r k t`); in read-back C takes them from `type_feat` (`wheel_vm.py:620–635`), in writing from the output (`wheel_vm.c:1483–1485`).
**Alphabet, four times:**
- `run`: `running[P]` = the number of units of the item of ring 1 under the beak (`geo:1536–1555`). The bench `ch` is here **one** unit, the family `a` one unit.
- `length`: the number of units of the reading of the word, where `ch` is **two** units `e e`. The same word of the wheel thus has a different "length" for `run` and for `length`.
- `cipherlast`: the place of the row of the last unit through the glyph key; a unit that is not on the row (`aiin`, `al`, `s`) silently gets place 1 (`or 0`, `wheel_vm.py:627`, in C `:1484`). `r` always gets place 4, never 12 (the row has `r` twice, the first is taken).
- `cipherclass`: `STEP_CLASS = "olrkt"` (`geo:162`). A word ending in `al` or `ar` has class 0, because the family `a` is one unit.

### `align last` (`wheel_vm.c:345–349`)

```
target = place(LAST)
sense +1: P = P + ((target − P) mod 17)      # keep turning until the beak stands on the place of the last letter
sense −1: P = P − ((P − target) mod 17)
```

Hole: only the last letter (`wheel_vm.py:241–242`, RemoteFox: not the second to last).

### `emit VIEW|R [+34] [glyph]` (`wheel_vm.c:350–365`)

```
view = OVR >= 0 ? OVR : (VIEW >= 0 ? VIEW : ringview[R mod 4])
rho  = by the disc of the view: 0 → P, 1 → D2 + D2L, 2 → D3, 3 → 0     # rho() :303–309
d    = (Q + (34 if +34) − rho) mod 68;  if d >= ndelta: BAD        # view .d68 has ndelta 68, otherwise 17
cell = rho · ndelta + d
writing:     [glyph of ring 4 in the cell, when glyph] + piece pick_core[cell]
read-back:   VIEW, CELL → column W (the set of pieces near the line)
```

The only geometric instruction; there are no angles in C, everything is in the tables of the view (section 3). `+34` = the opposite side (counter-sign).
**Alphabet:** the view `.bench` wraps every piece in a bench `e` + piece + `e` (`View.dress`, `wheel_vm.py:394–395`), so only the order `ete`, and the canon has `tee`/`ete`/`eet` as alternatives. It is used by the axis `place16 bench` (`op 15 view r3….bench`, `wheel_vm.py:1033–1034`): the letter at place 16 (the `c`/`e` above) is written as a piece of ring 3 written into a bench. The hypothesis of T128 is thus hard-wired as a view.
**Alphabet:** writing writes a piece always in the **first** reading (`pick` = `readings[0]`, `geo:1732–1734`). So `shes` on ring 3 comes out as `s e e | e | s` (bench `sh` = `see`, order `tee`, sign `s`), whereas read-back takes all 12 readings of `sh`.

### `graph_step` (`wheel_vm.c:277–281`)

```
G = next[G mod 4]
if gring[G] >= 0: R = gring[G]
```

The graph of the centre has firmly 4 nodes; the edges are read from RemoteFox's reading of the hands (`GRAPH_HANDS = "1,3,3,2"`, `wheel_vm.py:933`). One `graph_step` = one edge, always the first.

### `mark free|p3|c3  none|turn|back|ring  [e]` (`wheel_vm.c:367–376`, reading ways `marker_ways :386–396`)

```
c = free: MK (the scribe chooses; writing from marks[t], read-back from the end of the word)
    p3:   1 + P mod 3
    c3:   1 + C mod 3
read-back: c must be MK, otherwise BAD
writing: kind a+c×i+n → one unit (ain | aiin | aiiin)
         kind e       → c × the unit e
effect: turn: P += sense·c | back: P −= sense·c | ring: R = markring[c]
```

The kind of mark is one for the whole program (`H_MARKKIND` is set by the assembler when any `mark` has the flag `e`, `wheel_vm.py:217–219`).
**Alphabet, three times (the addendum names it):**
- `a+c×i+n`: the mark exists only when the family `a` is one unit (`A_FAMILY_N = {1: ain, 2: aiin, 3: aiiin}`, `wheel_vm.py:113`, `:629`, `:684`). With a profile that decomposes `aiin` it would never be found.
- run of `e`: counts the final `e` of the reading of the word (`trail`, `wheel_vm.py:631–633`). How many `e` a word has at the end depends on how the profile reads `ch` (`e e` or `e`) and in what order the bench (`ckh` as `e e k` ends in `k`, as `k e e` in two `e`).
- `markrun shared|whole` (`wheel_vm.c:392`): whether the piece before the mark may keep part of the final run of `e`. This is an interpretation of what the run of `e` at the end of a word is (a separate `e`, or a piece of a bench), written as a switch of the mark.

### `inc` (`wheel_vm.c:377`)

```
C = (C + 1) mod nC
```

With `nC = 1` the program fails the static check (−13). No generator uses it.

### Header (switches, not instructions)

`unit letter|verbose` (piece = letter, or a whole cipher word = a letter), `slip exact|wave1 …` (the model of skipped letters), `sense ±1`, `dynamic R= G= C=`, `ringview`, `graph next= ring= quarter=`, `op PLACE …` (the table of sign operations, 17 × 2 ints), `markring`, `markrun` (`wheel_vm.py:50–54`, layout of 72 ints `wheel_vm.c:64–68`). Slots 11, 62–63 and 68–71 are free.

## 3. Tables from Python

`Machine` (`wheel_vm.py:526–688`) builds for one page, one wheel, one unit and a list of views everything that C reads. C sees neither angles nor letters.

| table | what it is | from where |
|---|---|---|
| `view_*`, `cell_col`, `pick_core`, `pick_glyph` | for every view and cell (turn ρ 0–67, distance d 0–ndelta): the column = the set of pieces near the line (for read-back) and the piece that the line crosses (for writing) | `View.__init__` (`wheel_vm.py:350–392`): the ray angle `rowmid[ρ+d] − rowmid[ρ] + beak4`, pieces of the ring from `PieceTable` (whole / before / after / glyph), tolerance `TOL` |
| `W`, `logW`, `nz_off`, `nz_col` | for every line (= span of word units) and column: the best `P(span \| piece) / P(span \| units of the book)` | `View.weights` (`:397–424`) via `Reader.span_ratio` (`geo:1128`); sparse index of nonzeros |
| `span_off/a/b/row`, `row_views` | every word of the page chopped into all spans `[a, b)` up to the length `longest` (unit `letter`); in `verbose` the whole word in all readings | `_page` (`:579–618`) |
| `type_len`, `type_feat` | 16 features of a word: length, place and class of the last unit, number of `i` of the mark, final `e`, the same without the last 1–3 units, anchor `q` | `features` (`:620–635`) |
| `running`, `unit_place`, `unit_class`, `mark_unit`, `find4` | the key under the beak, place and class of every unit, units of marks (`e`, `ain`, `aiin`, `aiiin`), where ring 4 has a copy of the sign of the row | `_wheel` (`:682–688`), `find4_table` (`:770–782`) |
| `unigram`, `bigram`, `powers`, `slip_*`, `err` | language: a Latin bigram over 17 classes, powers for skipped letters | `_language` (`:559–571`), `geo.LatinModel` from `box.sources.corpora` |

Geometry of the wheel: `geo.WheelTable.real()` (`geo:1508–1524`) from `box.sources.wheel.glyphs(ring)` (the angles of every glyph and unit measured on the scan), rings 1, 3, 4 as items, ring 2 as the row, beaks: `v` of ring 4 (307.12°), `v` of ring 3 (293.98°), `v` of ring 1 nearest to 308.25° (309.15°). Text: `geo.Page.of_f66r()` (`geo:1308–1334`) from `box.sources.f66r` (his reading, pairing on the paper).

### Do the views get an alphabet switch? No.

- `box.sources` has the switch: `wheel.glyphs(ring, alphabet=CANON)` (`scripts/box/sources/wheel.py:124`), `f66r.lines(reading, alphabet=CANON)` (`f66r.py:54`), the fingerprint `fingerprint(alphabet)` (`provenance.py:77`).
- `geo_readback` does not pass it: `WheelTable.real()` calls `wheel_data.glyphs(ring)` (`geo:1510`), `Page.of_f66r()` calls `f66r.lines()` (`geo:1315`). Both run on the default `CANON`.
- `Machine.__init__` (`wheel_vm.py:535`) has no alphabet parameter; into the printout goes only `sources.banner(*page.provenance)`.
- `Alphabet` (`box/sources/alphabet.py:34–55`) has no name or sha, only `describe()`. The addendum wants a profile with a name and sha.

### Where the interpretation of the alphabet leaks into the VM (all places)

| # | place | what it assumes | code |
|---|---|---|---|
| 1 | **one reading of the word in the unit `letter`** | of all the readings of the word it takes `Page.canonical` = the shortest, then alphabetically first. A bench thus always comes out as `eet` (`e` < `t`), `sh` as `d e e` (`d` < `e` < `r` < `s` < `y`). On f66r 85 words of 287 have more readings. | `geo:1380–1382`, `wheel_vm.py:584`, `:600` |
| 2 | mark `e` (`mark … e`) | the unit `e` and the number of final `e` of the reading of the word | `wheel_vm.py:631–633`, `:684`; `wheel_vm.c:371–373` |
| 3 | `markrun shared\|whole` | what the run of `e` at the end of a word is | `wheel_vm.c:392` |
| 4 | mark `a+c×i+n` | the family `a` is one unit (`ain`, `aiin`, `aiiin`) | `wheel_vm.py:113`, `:629` |
| 5 | view `.bench` | bench = `e` + piece + `e`, only the order `ete` | `wheel_vm.py:394–395`, `:1033–1034` |
| 6 | writing a piece | the first reading of the piece of the wheel (`sh` = `see`) | `geo:1732–1734` |
| 7 | `step run` against `step length` | `ch` one unit in the key of ring 1, two in the length of the word | `geo:1536–1555`, `wheel_vm.py:620–635` |
| 8 | `cipherlast`, `cipherclass` | unit → place of the row via the glyph key, outside the row place 1; class `olrkt` | `wheel_vm.py:626–627`, `:686–687`; `geo:162` |
| 9 | place 16 of the row, `c` of ring 4 | `c`/`I` of the wheel read firmly as `e` (the reading of the wheel, not a profile of the alphabet) | `scripts/f57v_reading.py:44` |

Outside the alphabet of the manuscript, but also hard-wired: the folding of Latin into 17 classes and their linear order on the row (`geo:122`, `:1877`), the anchor `q` (`wheel_vm.py:415`, `:635`).

## 4. Scoring inside the VM

What in `wheel_vm.c` is scoring and according to the brief goes out:

| part | lines | what it does |
|---|---|---|
| numerical agreement with numpy | `:163–236` | `fma32` (emulation of FMA), `pw32`/`pw64` (pairwise summation of numpy), `log2d` |
| forward algorithm | `forward_words :702–867` | the sum over all chopping of a word into pieces under a bigram, weights W, normalization per word |
| 16 settings at once | `:876–1087` (`forward_batched`, `ktimes`, `kmove`) | the same vectorized for mode 2 |
| skipped letters | `slip_wave1 :563–608`, `slip_exact :611–631` | a word that the wheel does not explain: k invisible letters with probability `ERR` |
| modes | `vm_score :1151–1210` | 0 parity, 1 page × setting, 2 line × setting, 3 batch check |
| Viterbi | `vm_decode :1249–1429` | the best path, letters of words, the state before and after a word |

What stays: `run_block` (the interpreter), `compile_letter` and `word_map` (compilation into a table (state, letter) → (view, column, next state)), `vm_forward` (writing).

Where it breaks: Viterbi backwards needs the weight of every edge. Today the weight = `W` (how well a piece fits a span of the manuscript) × the Latin bigram. The first is a model of the channel (wheel against manuscript), the second is the language. The brief wants the language out. But Viterbi without some weight of the language chooses nothing among 17 letters; either the weight is passed as a table from outside, or the VM emits the whole lattice and the path is searched by the scorer (question 5).

## 5. One program step by step

A program from the human space, the simplest live one: discs `12|34`, input from the row, no quadrants, direction +1, output ring 3, whole piece, thread, step +1 per letter, place 16 copy, no mark, unit `letter` (`vm.human_program`, `wheel_vm.py:1006`):

```
unit letter
slip exact
sense +1
page:
  set DIR 1
  set ORIGIN page 0
line:
  set B search 0
  reset cursor
letter:
  find
  emit r3.whole.thread.d68
  step +1
```

Holes filled: ORIGIN = 0 (the alphabet starts at `o`, class `a` = place 1), B = 0 (drawn position: beak on `o`, 309°). State only P (S = 68). Text "pater noster", folded into 17 classes (`p` → `f`). The wheel looks at the [strip of the first quadrant](../../../images/teorie/f57v_strips_q1.jpg): column = ray, at the top the place of the row, under the strips the readings.

How to read the table: letter → place of the row (`ORIGIN + l`); Q = the first position of that place in the direction from the beak; ray = the angle at which the sight line looks at ring 3 in its drawn coordinates (the ring turns with the beak, hence the angle shifts with P); piece = what the line crosses on ring 3. Column W = how many different pieces read-back admits in the same cell.

| step | letter | place of the row | P | Q | ray | item of ring 3 | piece (writing) | column W | P after the step |
|---|---|---|---|---|---|---|---|---|---|
| 1 | `f` (p) | 6 `x` | 0 | 5 | 333.30° | `ofchey` | `o f e e e y` | 2 pieces | 1 |
| 2 | `a` | 1 `o` | 1 | 17 | 40.48° | `lkeeol` | `l k e e o l` | 2 | 2 |
| 3 | `t` | 16 `e` | 2 | 15 | 23.33° | `l` | `l` | 6 | 3 |
| 4 | `e` | 5 `v` | 3 | 4 | 312.12° | `daiin` | `d aiin` | 2 | 4 |
| 5 | `r` | 14 `171` | 4 | 13 | 1.00° | gap, nearest `d` | `d` | 2 | 5 |
| 6 | `n` | 12 `r` | 5 | 11 | 341.85° | `ofchey` | `o f e e e y` | 13 | 6 |
| 7 | `o` | 13 `170` | 6 | 12 | 343.32° | gap, nearest `shes` | `s e e e s` | 13 | 7 |
| 8 | `s` | 15 `y` | 7 | 14 | 351.70° | `shes` | `s e e e s` | 13 | 8 |
| 9 | `t` | 16 `e` | 8 | 15 | 352.43° | `shes` | `s e e e s` | 13 | 9 |
| 10 | `e` | 5 `v` | 9 | 21 | 15.60° | `okeeod` | `o k e e o d` | 2 | 10 |
| 11 | `r` | 14 `171` | 10 | 13 | 327.07° | gap, nearest `otey` | `o t e y` | 4 | 11 |

On the strip it can be shown with a finger: step 1 is the column under `x` (334°) and there on ring 3 stands `ofchey`; step 2 is the beak one click on and the line at 40°, there stands `lkeeol`; step 4 goes back to the left to 312° to `daiin`.

It came out `pater` → `ofeeey·lkeeol·l·daiin·d` and `noster` → `ofeeey·seees·seees·seees·okeeod·otey` (the dot = a boundary of pieces). Python that does the same three steps by hand according to `run_block` gave the same as `vm_forward` (a probe in the scratchpad, the code was not changed).

What can be seen in it:
- `ofchey` is written `o f e e e y`: `ch` as `e e` (profile). `shes` is written `s e e e s`: `sh` as `see` (the first reading, place 6 in section 3). A manuscript word with `sh` would be taken by read-back as `d e e` (place 1). Writing and read-back thus do not use the same reading.
- Steps 5, 7 and 11 fall into a gap between items; the nearest piece is taken (implicit hole 7).
- The column W of step 1 has 2 pieces: `ofeeey` and `mofeeey`, the second with the glyph `m` of ring 4 (under `x` stands `m` on ring 4), even though the program has no `glyph` (implicit hole 6).
- Backwards: Viterbi has for every word of the manuscript 68 states × 17 letters; in every step the cell (P, letter) determines the column W and the next state P + 1, and the weight is `W[span, column]` × bigram.

## 6. Proposal of a minimal set

### Principles

1. **Registers with a declared kind and range.** `hole` (fixed per run, filled by a vector of settings, multiplies the number of runs), `state` (goes through Viterbi, the product of ranges ≤ the budget), `auxiliary` (lives inside one block, is not in the state). The compiler rejects a program that writes into a hole inside a line or exceeds the budget. Today's check −13 thus becomes a declaration.
2. **Jumps only forward.** Every block is a finite graph without loops; the compiler goes through it for every (state, input, choice) and produces a table. Today's recursion of `shift` (depth ≤ 3) is unrolled by a macro.
3. **C does not see letters, the profile does.** Instructions work with numbers; everything that is an interpretation of the alphabet (the unit of a mark, classes, the place of a unit on the row, the readings of pieces of the wheel, the order of a bench) is a table from the profile of the alphabet, built by the compiler. The trace carries the name and sha of the profile.
4. **Blocks stay** as events: PAGE, LINE, WORD0, LETTER, WORD. The features of the written word (length, last unit, its class) are inputs of the WORD block defined by the profile.

### Eight instructions

| instruction | what it does |
|---|---|
| `MOV d, s` | d = constant \| hole[k] \| input (letter, feature of a word, event of a word) \| register |
| `ADD d, a, b·k mod m` | d = (a + k·b) mod m; k is a constant or a register ±1 (covers `sense` and `DIR`) |
| `TAB d, T, a` | d = T[a]; a table from the configuration or profile, value −1 = "none" |
| `BR a op b, label` | conditional jump forward (`==`, `!=`, `<`) |
| `CHOOSE d, n` | the scribe's choice 0…n−1: backwards Viterbi branches over it, forwards the input supplies it |
| `FAIL` | this path does not work (today's `BAD`) |
| `READ v, ρ, q` | wheel: from view v in the cell (ρ, q − ρ) emits a piece (forwards writes, backwards the column of weights) |
| `PUT s` | emits a symbol of the profile that is not from the wheel (the unit of a mark: `e`, `aiin` …) |

### Today's opcodes as macros

| opcode | macro |
|---|---|
| `reset cursor` | `ADD P, D1, B·1 mod 68`; `MOV R, RING`; `MOV G, 0`; `MOV C, 0` |
| `reset page/line/all` | a series of `MOV` of constants |
| `set REG …` | `MOV REG, s` |
| `colkey` | `MOV e, ev.reset`; `BR e < 0, x`; `MOV P, e`; `x: MOV t, ev.turn`; `ADD P, P, t·1 mod 68`; `MOV ORIGIN, ev.origin` |
| `find` | `ADD pl, ORIGIN, ORIGINL·1 mod 17`; `ADD pl, pl, L·DIR mod 17`; `ADD t, pl, P·(−1) mod 17`; `ADD Q, P, t·1 mod 68`; then a branch by `TAB op, OPT, pl` (below) |
| `find` with a quadrant | `TAB qq, QUARTER, G`; `BR qq < 0, obyč`; `ADD Q, pl, qq·17 mod 68` |
| `find ring4` | `TAB j, FIND4, pl`; `BR j < 0, chyba`; `ADD Q, P, j·1 mod 68`; `chyba: FAIL` |
| sign operation | `jmpq k`: `ADD Q, Q, 17k`; `view v`: `MOV OVR, v`; `beak`: `MOV Q, P`; `shift k`: `ADD P, P, k·sense mod 68` + another copy of `find` (≤ 3); `graph`: macro `graph_step` |
| `step K` | `ADD P, P, K·sense mod 68` |
| `step letter / run / length / cipherlast / cipherclass / wordlast` | `ADD t, L, 1` / `TAB t, RUNNING, P` / `MOV t, in.len` / `MOV t, in.last` / `MOV t, in.lastclass` / the place of the last letter as in `find`; then `ADD P, P, t·sense mod 68` |
| `align last` | the place of the last letter `pl`; `ADD t, pl, P·(−1) mod 17`; `ADD P, P, t·1 mod 68` (for sense −1 mirrored) |
| `emit V [+34] [glyph]` | `BR OVR >= 0 …`; `TAB v, RINGVIEW, R` (when `R`); ρ by the disc (`MOV ρ, P` / `ADD ρ, D2, D2L·1` / `MOV ρ, 0`); `ADD q, Q, 34`; [`READ v4glyf, ρ, q`]; `READ v, ρ, q` |
| `graph_step` | `TAB G, NEXT, G`; `TAB r, GRING, G`; `BR r < 0, x`; `MOV R, r`; `x:` |
| `mark free` | `CHOOSE c, 3`; `ADD c, c, 1` |
| `mark p3` / `c3` | `TAB c, MOD3PLUS1, P` / `… C` (backwards additionally equality with the end of the word, otherwise `FAIL`) |
| writing a mark | `a+c×i+n`: `TAB s, MARKUNIT, c`; `PUT s` · run of `e`: `PUT e` c times (unrolled for c = 1, 2, 3) |
| effect of a mark | `turn`: `ADD P, P, c·sense`; `back`: `ADD P, P, c·(−sense)`; `ring`: `TAB R, MARKRING, c` |
| `markrun whole` | in WORD: `BR in.last_before_mark != e, ok`; `FAIL` (the piece before the mark must not end in `e`); the unit `e` is supplied by the profile |
| `inc` | `ADD C, C, 1 mod nC` |

Skipped letters (`slip`) are not instructions: today they are scoring noise. In VM2 either a rule of the scorer, or an explicit branch of the program (`CHOOSE` "the scribe skipped here"), depending on whether RemoteFox takes it as a hypothesis about the scribe, or as a tolerance of the measurement.

The budget of the state does not depend on the set: it is computed from the state registers. Today's programs fit unchanged (P, R, G, C with the same ranges).

### How to verify that the old hypothesis gives the same reading through the macros

Three tiers, from the cheapest and strongest:

1. **Transition tables (no scoring).** For every program and every filling of holes compare the table of the old VM with the table from the macros: LETTER (state, letter) → (view, cell, next state) and WORD (state, last letter, features of the word, mark) → next state. The old side is `w->vw/col/nx` from `compile_letter` and the output of `word_map`; this needs a small debug export from the old C, or a Python mirror of `run_block` (three opcodes already have it in the probe for section 5). **Identical tables = identical readings under any scorer.** This is the main test.
2. **Writing bit by bit.** `vm_forward` old against new: the same units and word boundaries for Latin in the shape of f66r and by words (as `build_wheel_vm.py check` does today against `geo_readback`).
3. **Read-back.** `vm_decode`: the same letters of every word and the same state before and after a word on f66r and on the plants of `wheel_vm_known` (Pater noster and John 1, three phases, drawn settings), with the old scorer passed from outside and the same tie rule (the first index). The score not bit by bit (agreement with numpy fails), but within a tolerance of 1e−9 relative.

The set of programs: all 10,368 machines of wave 1 (`wave1_program`), all live programs of the human space (769,824 combinations of axes including dead ones; tier 1 is cheap, goes whole), the programs of `wheel_vm_known` and `wheel_vm_known_scribe`. The alphabet in the test: the profile "legacy", which repeats today's `Page.canonical` and the first reading of a piece (places 1 and 6 in the table of leaks), so that the same thing is compared. Gate: 0 differences; a difference is fixed by the macro, not the reference.

## 7. Questions for RemoteFox

1. **State against hole at the start of a line.** Today B is a hole per line (68 values, every line separately, the state is not carried between lines). Should VM2 also be able to do a variant where a line starts where the previous one ended (B only a shift, the state goes across the line boundary)? *Recommendation:* yes, as a switch of the program; the default today's behaviour, so that comparison is possible.
2. **Budget of the state.** The code today lets through at most 1,088 states (68 × 16), the brief counts on 4,352 (68 × 4 × 4 × 4). How many? *Recommendation:* default 4,352, adjustable; today's programs need at most 816.
3. **Profile of the alphabet on the wheel.** Do the text and the items of the wheel go through the same profile? And is place 16 of the row (`c`/`I`, today firmly `e` in `f57v_reading`) an axis of the profile (`e` / a begun bench / its own sign)? *Recommendation:* one profile for the text and the wheel, place 16 and the `c` of ring 4 as its axis with three values; the other readings of the wheel (`saly`, `m` instead of `g` …) stay a reading of the wheel.
4. **Alternatives per occurrence in the unit `letter`.** Today the VM reads from every word one reading, selected by the alphabet of signs (`sh` = `dee`, bench = `eet`). Should VM2 take all readings of a word (as `verbose` does today)? *Recommendation:* yes, a lattice over all readings; a fixed reading only as the profile "legacy" for verifying agreement with the old VM.
5. **Where the VM ends.** Viterbi without a weight of the language does not choose among 17 letters. Should the VM get the weights as a table from outside (bigram 17 × 17 and columns W as input data, the VM knows nothing about Latin), or should it emit only the transition table and the lattice and Viterbi belongs to the scorer? *Recommendation:* the weights as an input table; the VM does Viterbi and the forward run over anything it gets, and the scorer is just whoever produces the table.
