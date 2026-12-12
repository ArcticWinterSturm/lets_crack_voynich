# VM2: the wheel machine, layers 2 to 4

Brief: [wheel_vm2_zadani_2026-10-29.md](../../docs/distributed/vm/wheel_vm2_zadani_2026-10-29.md) (chapter "Requirements of 1 Nov 2026 (conversation with RemoteFox)" first), analysis of the old VM: [vm1_rozbor.md](../../docs/distributed/vm/vm1_rozbor.md) (chapter 6 "Proposal of a minimal set": eight instructions, macros and "How to verify that the old hypothesis gives the same reading through the macros"). The old VM (`scripts/wheel_vm.c`, `wheel_vm.py`) is not changed; the new one stands next to it here.

**This is how I understood it:** a program with holes is compiled for each assignment of the holes into a finite transducer, a table (state, letter, choice) → (cell of a wheel view, next state); reading backward (Viterbi) and writing both run only over that table, the language weights and the column W are given to the core from outside and it knows nothing about Latin or about the alphabet. **Example on the real wheel** (Program 0 from the brief, [examples/program0.vm2](examples/program0.vm2), test `test_program_0_on_the_drawn_wheel`): a letter at place 2 of the row (`d`, quadrant 1) → the same sign in the next quadrant (place 19) → the thread in the drawing → ring 1 `sh`, ring 3 `dkedar`, ring 4 `x`, i.e. the example from the brief.

**Layer 3, this is how I understood it:** a section (a page, paragraph, line or a list of places, settable per page) is one path of the machine through all its words, the state passes across word boundaries and at the beginning of a section goes to 0; a word of the manuscript enters as a graph of its readings from the envelope (pieces that stand on the wheel), not as pieces produced in advance; `sh` and `ch` are signs of the wheel. **Example:** `dsheol` (f66r.56) has in the graph the pieces `d`, `dsh`, `sh`, `she`, `e`, `eol`, `o`, `ol`, `l` (its `d` + `sh` + `eol` and `dsh` + `eol`); Program 0 in the drawing (r4, whole item) reads `dar` on f66r.53 as `g`: row place 7 (`k`, ORIGIN 0), Q 1 → 2, place 41, the thread crosses r4:27 `dar`, since 2 Nov 2026 at that place `d` and after it `as` (trace `data/results/2026-11-02_vm2_l34/program0_trace.jsonl`).

**Layer 4, this is how I understood it:** each of his conjectures about what the scribe additionally does with the wheel is a switch of the program, off = Program 0 exactly as he said it; on it adds holes (axes for the pool) or scribe choices (`CHOOSE`, the dimension of the table) and the lattice weights them. **Example:** the bench as an exception: a line on ring 4 falls into a gap → the scribe takes the sign through which the line passes on ring BRING and writes it into the bench `[X]`; without the switch such words cannot be read at all (plant 0.75 vs 0.02).

## How it is run

```
cd data
PYTHONPATH=../scripts ~/voynich_venv/bin/python3 -m vm2 build                                  # vm2.c -> vm2_lib.py (x86_64_fma, x86_64, aarch64; box.native)
PYTHONPATH=../scripts ~/voynich_venv/bin/python3 -m vm2 show --file ../scripts/vm2/examples/program0.vm2
PYTHONPATH=../scripts ~/voynich_venv/bin/python3 -m vm2 show --human 13000                       # the old program as a VM2 program (profile legacy)
PYTHONPATH=../scripts ~/voynich_venv/bin/python3 -m vm2 decode --human 13000 --trace trace.jsonl # f66r read backward, words/s, trace
PYTHONPATH=../scripts ~/voynich_venv/bin/python3 -m vm2 forward --wave1 77 --trace trace.jsonl   # planted text written in the word lengths of f66r
PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../scripts/vm2/gate.py all --workers 12          # gate (chapter "Gate")
PYTHONPATH=../scripts ~/voynich_venv/bin/python3 -m vm2 program0 --pages f66r,f58r --gap bench+next --trace program0.jsonl  # Program 0 over his reading
PYTHONPATH=../scripts ~/voynich_venv/bin/python3 -m vm2 program0 --pages f66r,f58r --gap bench+next --search                 # + holes at a turn against null
```

`--human K` = the K-th combination of `wheel_vm.HUMAN_AXES` in the order of `wheel_vm.human_space()`, `--wave1 K` = the K-th machine of wave 1 (`readback.MACHINES`). `--trace` is a run switch: fast runs emit the path, trace runs it through the slow twin of the interpreter (chapter Trace). From Python:

```python
from vm2 import asm, core, views
from box.wheel import geometry_vm

program = asm.parse(text)                                  # or asm.Program() and Block.mov/add/.../read instruction by instruction
compiled = asm.compile_program(program)                    # checks, budget; compiled.describe() = sizes
world, tabs = views.geometry_world(geometry_vm.build_tables("12|34"))
machine = core.Machine(compiled, world)
table = machine.tables[machine.table("letter", holes)]     # transducer of one block under one assignment of holes
written = core.forward(machine, text_, plain, lengths=lengths)
decoded = core.decode(machine, lattice, text_)             # lattice = input from the scorer (chapter Backward and forward run)

from vm2 import segments, lattices, program0 as p0, check  # layers 3 and 4
lay = segments.layout(["f66r", "f58r"], segments.DEFAULT)  # sections: f66r by line, otherwise by paragraph
built = lattices.build([lattices.chains_of(w) for w in lay.words], world)   # envelope as input, profile wheel
best = core.sections(machine, built.lattice, lay.text(holes), "best")      # best path through each section
total = core.sections(machine, built.lattice, lay.text(holes), "sum")      # sum over paths (score of the section)
world, tabs = p0.world(p0.Options(gap="bench+next", ops=True))            # Program 0 with the switches of layer 4
```

## Registers, holes, state, budget

| kind | what | who writes it |
|---|---|---|
| `hole` | fixed per section, the assignment gives the setting (a vector per line: `Text.holes`); range = number of values for the number of runs | nobody inside a block (the compiler rejects a write) |
| `state` | what changes inside a section and is carried by Viterbi; range = number of values `0 .. n-1` | the program; a value out of range is an error (−3), not a silent modulo |
| `aux` (auxiliary) | lives once during a block, 0 at the start | the program |
| `ZERO`, `ONE` | constants 0 and 1 | nobody |
| inputs `letter` (IN0), IN1..IN7 | the letter and the inputs of the block (named by the directive `input`; several names may share one slot) | nobody |

State = the product of the ranges of the state registers, packed from the first declared (that one changes fastest). **Budget** (`asm.DEFAULT_STATE_BUDGET` = 1,285 states): the table LETTER (state × 17 letters × 12 B) fits into half of L2 (512 KiB per core on Cortex-A76; the other half for the input). Over the budget the compiler rejects the program and the message always states the size of the table in bytes (`--budget` or `compile_program(budget=…)` moves it); `Compiled.describe()` always prints the states and bytes of each table. Profile legacy: wave 1 has 1,156 states (P 68 × ORIGIN 17, ORIGIN is set by column events word by word), the human space at most 816 (P 68 × R 3 × G 4). The input (W) does not fit into L2: on f66r 2.8 to 3.5 MB for all views, but one word reads only its own rows of W (tens of kB).

## Eight instructions

An instruction has 8 bytes: `op` (the low 4 bits the code, `0x10` = immediate operand, `0x20` = multiplier from a register), `d`, `a`, `b` (registers), `k`, `m` (int16). Dispatch is computed goto, a block ends with `END` (not an instruction, just the end).

| instruction | text | what |
|---|---|---|
| `MOV` | `MOV d, s` | d = register or `#imm` |
| `ADD` | `ADD d, a, b, k, m` | d = (a + k × b) mod m; k = `#imm` or register (direction ±1), m = 0 without modulus |
| `TAB` | `TAB d, T, a` | d = T[a] (a table from the program, profile or wheel; an index outside the table = error −2) |
| `BR` | `BR a op b, label` | `==` `!=` `<` `>=`, b register or `#imm`; **forward only** (the compiler rejects a backward jump), so a block is a finite graph |
| `CHOOSE` | `CHOOSE d, n` | scribe's choice 0..n−1 = the dimension of the table; backward Viterbi takes all of them, forward the input supplies it |
| `FAIL` | `FAIL` | this path does not exist |
| `READ` | `READ v, rho, q [, glyph]` | wheel: view v, line (rho, q) → cell; forward a piece, backward the column W; `glyph` = forward first the glyph of ring 4 |
| `PUT` | `PUT s` | a symbol that is not from the wheel (a unit of a mark), at most 3, only in the block WORD |

The compiler also checks: the block LETTER reads the wheel exactly once on every path, PUT only in WORD, READ only in LETTER, event blocks (PAGE, SEGMENT, LINE, WORD0) do not see the letter, at most 64 registers.

## Blocks as events, section

`page` (the beginning of a page), `segment` (the beginning of a section: a page, paragraph, line or a list of places; data `Text.seg_start`, at the beginning of a section the state goes to 0 and the value of the letter to `log_start`), `line` (the beginning of a line), `word0` (before a word, inputs = events of the word), `letter` (each letter), `word` (after a word, inputs = the length of the written word, the place and class of the last unit according to the profile, writing a mark through PUT), `slip` (a word that the scribe skipped; `slip exact` = k hidden letters through the table LETTER, `slip block` = one transition of the block `slip` with input k). The order at the beginning of a word: PAGE (only word 0), SEGMENT, LINE, WORD0.

## Program format (text)

```
program name
reg P state 68           ; pointer on the row of ring 2
reg ORIGIN hole 17
reg t aux
input len 1              ; IN1 is called len in the block word
table RUNNING 1 3 3 5 ...
slip exact
profile legacy 3c...     ; name and sha of the alphabet profile (goes to trace)
letter:
  ADD t, ORIGIN, letter, #1, 17
  BR t == #3, pryc
  READ V, P, t
  ADD P, P, ONE, #1, 68
  BR ZERO == #0, konec
pryc:
  FAIL
konec:
```

`;` begins a comment, `#5` is an immediate value, inside a block `name:` is a label. **Macros** are Python functions over `asm.Block` ([macros.py](macros.py)): today's opcodes (`find`, `emit`, `step`, `align`, `mark`, `graph_step`, `colkey`, `reset_cursor`, `inc`, the slip of wave 1) and the pointer clock `tick` (RemoteFox 1 Nov: "stepping of the ruler and the thread like a program counter … along row 2": the pointer = a state register over the 68 places of the row, a step by a constant or by the value of a register, e.g. by the count k from `a + k × i + n`; the kind of pointer thread / ruler is a hole, the side of the line goes into `q` of the view of layer 1).

## Table format (transducer)

The table of one block under one assignment of holes and one vector of inputs, index `((state × 17) + letter) × choices + choice`:

| block | record | bytes |
|---|---|---|
| LETTER | `Step`: `cell` u32, `next` u16 (`0xFFFF` = the path does not exist), `col` u16 (column W of the cell), `view` u8, `flags` u8 (`glyph`), padding | 12 |
| others | `Move`: `next` i32 (−1 does not exist), `put` 3 × i16, `nput` u8, padding | 12 |

The key of a table = the values of the holes that the block actually reads (`Compiled.reads`) and its inputs; `core.Machine.table` builds it once and holds it. Sizes: `Compiled.sizes()`.

## Backward and forward run

- **Backward (`core.decode`, `vm2_decode`)**: Viterbi over the tables. The input from the scorer (`core.Lattice`): each word type has spans of units `[a, b)`, each span is a row of W; `logW` (log2 of weights, float32) per view; `log_bigram` and `log_start` over 17 classes (the VM only adds); the cost and number of hidden letters of a slip; **word-end paths** (path 0 = all units are letters; path k = the letters end at `way_end`, the rest must be given by WORD through PUT; WORD inputs for that path). Output: the letters of the word, the state at the beginning of the word and after WORD, the value of the word end (log2, cumulative in the section: for the last word of a section it is the score of the best path), the path by letters (state before and after, span, choice, value). The tie rule and "every word at its best end" are from the old VM (the gate holds them bit by bit).
- **Forward (`core.forward`, `vm2_forward`)**: letters through the same table LETTER, word ends according to the word boundaries of the plaintext or the word lengths of the manuscript (the same rule as the old VM), event blocks and WORD run on a concrete state (one record of the same table). The scribe's choice comes as an input (`word_choice`, `letter_choice`). What backward reading cannot do is not written (−6, −7).

## Trace

`--trace FILE` (or `vm2.trace.decode_records` / `forward_records`): JSONL, one step per line. The first line `{"step": "run", …}` carries the program, the alphabet profile (name, sha), the state registers, the sizes of the tables and the names of the views; for `program0` additionally the switches of layer 4 (`switches`), the sections (`sections`), the holes (`holes`), the pages and the first signs of the sections. Reading `core.sections` goes through the same function; a piece of a word from the envelope graph is given by `span_units` (`lattices.Built.span_letters`). Then:

| `step` | fields |
|---|---|
| `letter` | `segment`, `line`, `word`, `piece` (which piece of the word), `letter`, `view`, `cell`, `rho` + `d` (a view around the row) or `rho` + `q` (the grid of layer 1), `angle` (the angle of the line on the ring where the world knows it), `written` (a piece from the wheel), `units` + `span` (backward: the units of the word that the piece covered), `place` (the place of the row, register `pl`), `choice`, `value` and `cost` (backward), `state_before`, `state_after` (registers by name) |
| `op` | `block`, `pc`, `op` (the text of the instruction), `reg` (the register written), `value` (the value written; for BR 1 = it jumped) |
| `word` | backward `read` (`null` = slip), `way` (−1 slip), `value`, `section_value` (for `core.sections`), `written` (the word as it stands, with `word_text`); forward `written`, `taken`; states |
| `event` | forward PAGE / SEGMENT / LINE / WORD0 before a word, states |

The fast and the slow loop of the interpreter come from one source (the macro `DEFINE_EXEC` in `vm2.c`: `exec_fast` without records, `exec_trace` with a record after each instruction); in the fast loop there is no `if (trace)`. Drawing over the trace is a layer above it.

## Gate (profile legacy)

`legacy.py` translates the old program (the image of `wheel_vm.assemble`) through the macros: the static registers (D1 D2 D3 ORIGIN DIR RING B D2L ORIGINL) are holes with values that the old page and line set (`resolve_holes`), P (and R, G, C, where the program makes them dynamic, ORIGIN with column events) is the state; the world, the page and the scorer are fields of the old `Machine` (one reading of a word `Page.canonical`, the first reading of a piece, the old views). [gate.py](gate.py) compares three tiers against the old VM translated unchanged ([oracle_vm1.c](oracle_vm1.c) only `#include`s it and exports the tables):

1. the tables LETTER and WORD (for wave 1 also WORD0) for all programs and assignments of holes: wave 1 = 216 batches × 4 programs × 17 origins (WORD0 for all 10,368 machines), the human space = all 384,912 combinations of axes with the unit `letter` (also the dead ones; the twin `verbose` has the same tables, the unit only changes the page sections) × 17 origins, `1|2|3|4` × D2 ∈ {0, 5, 34, 67};
2. writing on f66r: all 10,368 machines of wave 1 (planted Latin in the word lengths of f66r, also word by word; verbose a letter per word) and all 61,812 live programs of the human space at a drawn setting;
3. backward reading: the letters and states of each word identical, the value of the word end within 1e−9 (relative) against the copy of `vm_decode` in the oracle, every 25th program also against the old VM's own `decode`; f66r (wave 1 and the live human space) and the plants of `wheel_vm_known` (its seed, three phases, the space of the true program, text and random words).

Result: [data/results/2026-11-01_vm2_gate](../../data/results/2026-11-01_vm2_gate/) (numbers in the report and in the README of the result). After layers 3 and 4 (2 Nov, `vm2_decode`, `vm2_table`, `vm2_forward` unchanged, `vm2_lib.py` rebuilt): a sample locally (`--stride 499 --limit 432` tables and writing, `--stride 2999 --limit 108` backward reading, 2 processes) 11,140 programs / 1,093,326,304 table entries, 10,492 programs / 3,322,244 written words, 5,763 programs / 1,653,981 words of backward reading, 0 differences ([data/results/2026-11-02_vm2_l34](../../data/results/2026-11-02_vm2_l34/)); the full gate waits for the deploy of `scripts/vm2/` to the pool.

## Layer 3

- **Sections** ([segments.py](segments.py); RemoteFox 1 Nov: "it should be somehow specifiable. for the whole page, or something that gives you a division. like by paragraphs", "on pages like 66 you want to change it by line"): `Spec` = the default kind and a kind or a list of places per page (`page`, `paragraph`, `line`, or `f58r.5+f58r.20:3` = lines and the k-th word of the line); the text `paragraph,f66r=line,f58r=page`. At the beginning of a section the state goes to 0 and the first letter is weighted by `log_start` (`Text.seg_start`, block SEGMENT). The text from `box.sources` (his reading where there is one; f66r from the paper `f66r.lines("paper")`, paragraphs by the locus of the line). The paragraphs of `box.sources` are paragraphs of ZL loci; on f49v, f58r, f85r1, f85r2 and f66r they are exactly the empty lines of his reading (verified on 1 Nov for the text of the paragraphs, other differences are labels and the column, kind L and C). **Default:** f66r by line, the others by paragraph (`segments.DEFAULT`).
- **Best path through a section and the sum over paths** (`vm2_segments`, `core.sections(machine, lattice, text, "best" | "sum")`): Viterbi through all words of a section with the state across word boundaries; the sum (the forward algorithm, log2) over the same paths as the score of the section. `vm2_decode` (word by word at its best end, the gate) stays unchanged next to it. Best path: the first pass carries per word only the map "state after the word → state after the previous word", the end of the section is backed out through them, the letters of a word are taken from the trace of the word; the traces of all words of a section are kept if they fit into `core.KEEP_BYTES` (64 MB), otherwise a second pass recomputes the section (both ways give the same, test). The sum adds linearly under a shift by the maximum (one `exp2` per table entry, `log2` once per state and piece), with its own `exp2`/`log2` (the core is without libc), precision 1e−9 against enumeration of all paths. A **slip** (a word read as k unseen letters) runs the block WORD with *any* choice (nobody read the end of the word); layer 2 runs only WORD without PUT, for a program with a mark WORD it skips (hence the values of the two differ for programs with a mark, without it they are identical).
- **Envelope as input** ([lattices.py](lattices.py); RemoteFox 1 Nov: "this should be another input mode"): a word = the graph of its readings: a chain of units per spelling (its `{a|b}`), each unit with all readings side by side (`box.wheel.envelope.unit_options`), so twelve readings of `sh` cost twelve short branches, not twelve copies of the word (bench mode `shekyotodal` 34 nodes instead of 906 of the prefix tree). A span of the graph = a row of W; W of a view is finite only where the piece of the cell = the letters of the span. Spans = the pieces of the envelope on the output rings (default 1, 3, 4) and the runs of neighbouring marks of layer 1 (`r{k}.*.joined`; the envelope holds pieces inside an item, he wanted both: "dol" and three separate signs); the ligature of the envelope holds the letters together. `pieces="world"` = every span that is a piece of the world (plants).
- **Profile `wheel`** (T139, RemoteFox 1 Nov: "they are on the wheel so we won't deal with them and they won't be ee and so on"): `sh` and `ch` are signs of the wheel, one letter each, a bench with a gallows is one letter as it is written (9 Nov) that no piece of the wheel has, so the VM reads a word with it only by a slip (`bench_units` adds `[X]` of the bench view), the family `a` spelled out by glyphs (a piece may end inside), `r`/`s`, `k`/`t`, `p`/`f` separately. `lattices.PROFILE` = the name and sha of the switches, goes into the program and the trace. The profiles `wheel_before_9nov` (bench canon / opener / ligature) and `bench` (the canon before 1 Nov: `ch` = `e e`, `sh` bench) remain as envelope modes (reproduction, `bench` negative control), the profile legacy is `legacy.py`.

## Layer 4: Program 0 with switches

[program0.py](program0.py), `Options` (everything off = `PROGRAM0` = [examples/program0.vm2](examples/program0.vm2), test). Whose is what: RemoteFox = his words, addition = my interpretation (an axis, not a fixed choice).

| switch | what | whose |
|---|---|---|
| `gap` | the chain of steps when a line falls into a gap (28% of the lines on rings 1, 3, 4 in the drawing): `fail` (no path, Program 0 as he said it), `next` (the same sign in the next quadrant where the line crosses an item), `bench` (the sign through which the line passes on ring BRING, then on the others, in the bench `[X]`), `shift` (the beak is shifted by the place of the gallows of row X, the scribe chooses X, writes `[X]` and the item there; the shift is held by the state OFF), joined with `+` (`bench+next`) | `next` addition ("a jump to the next quadrant allowed"), `bench` RemoteFox ("you copy the sign from the next circle and write it into the bench"), `shift` his variant 5 ("I moved the beak to t") in my interpretation |
| `bench_signs` | what may go into the bench: `any` (his words) or `gallows` (only `k t f p`, as the bench looks in the book; the answer of the wheel to his "why only a few letters") | `any` RemoteFox, `gallows` addition |
| `ops` | a sign of the row on which a letter falls carries an operation (a hole on the sign `v` `169v` `170` `171` `172`, `OPS`): `above` (ring 1), `below` (ring 3), `opposite` (the other side of the ruler), `right` (the item on the right), `above_right`, `joined` (a run), `cut` (the half before the line); the default assignment of his variant (`HIS_OPS`: `v` above, `169v` right up, `170` join, `171` opposite, `172` nothing) | RemoteFox ("right now I'm pulling graphical meanings out of thin air"), the moves are an addition |
| `hit` | the beak under the line on the output (`v`, `vs`, `vo`): what stands above it (r4 → r3, r3 → r1, on r1 there is no path) | RemoteFox ("if it's a beak, it happens above it"), the direction is an addition |
| `errors` | a scribe's error as `CHOOSE`: the pointer slips by one place of the row for one letter, reads the twin of the view `.err` for `Errors.slip` (6 bits); in addition the tolerance of W: a piece one letter off for `Errors.substitution` (8 bits) | addition (canon: only local errors) |
| `piece` | `hole` (the piece says V) or `choose` (the scribe chooses whole / before / after the line, weight `HumanCost`) | RemoteFox ("the cost for a human is a weight, not a filter") |
| `HumanCost` | the weight in the lattice: a cut 3 bits, a run 1, a whole item 0.5, a single sign 0 | RemoteFox ("cut expensive, sign cheap"), the numbers an addition |
| the first sign of a section | `setting_choices`: sign X → the turn that aims the beak (default `v` of the row, quadrant 1) at the item of ring 4 beginning with X (the geometry of layer 1, not a free table); X is removed from the word (`run0 --first-sign`, `check.with_first_signs`) | RemoteFox ("the first sign of a paragraph is actually the setting of the wheel"), "move the beak to X" an addition |
| word = step | `word_step`: the prefix (A4 `qo o q d y s`, input WORD0, the driver subtracts it) = a quadrant (holes `PQ_k`), the core = one piece = a letter, the ending = the scribe chooses by how much the pointer P moves (WORD: `CHOOSE`, `PUT` of its units, P += e); state P 68 × Q 4 | RemoteFox ("prefix, middle, end"), the meaning of the slots an addition (hypothesis) |

**A sign under the line as a program choice (10 Nov 2026):** besides the pieces `before` and `after` (a cut by the rule with which the tables were built) `views.geometry_world(tables, pieces=…)` has pieces that themselves say what happens with the sign under the line: `before.with`, `before.without`, `after.with`, `after.without` (views `r{k}.before.with` etc.). The rule `box.wheel.cut` is then a choice of views, `views.pieces_under("skip")` lists them, and the program may choose it according to the state (RemoteFox 8 Nov: "if yes, then you skip the sign"): the fields `FIRST{k}`, `LAST{k}`, `THROUGH{k}` are tables for `TAB`. An example on the wheel: the thread through the centre of `d` of the fourth quadrant passes through the `a` of the word `qokar`; `r1.before.without` reads `qok`, `r1.before.with` `qoka`, `r1.after.without` `r`, `r1.after.with` `ar`. Test `tests/vm2/test_views.py` (views against `cut.split` for each rule).

The views for the switches are built by `views.geometry_world(..., neighbours, bench, shift, twins)`; off by default, the world is then view by view the world of layer 2 (test). A row of W carries the mask of views in 64 bits: 18 main + 18 extra + 18 twins.

## Step without a letter: the VM for the outer layer (10 Nov 2026)

[outer.py](outer.py), tests [tests/vm2/test_outer.py](../../tests/vm2/test_outer.py). **This is how I understood it:** the scribe's last step copies pieces from the wheel; which letter of the plaintext stood behind a piece is a question of the steps before it. The program of the last step therefore has no letter: the block `letter` means "take the next piece" and is driven only by the state of the wheel (and `CHOOSE`, where the scribe has a choice). Nothing changes in the core, the alphabet is its parameter: here it has one symbol with zero cost, so a path exists exactly when the program writes the word from the wheel. There is one program and it is read unchanged over all lines (RemoteFox 10 Nov: "those encryption procedures will always be the same. they can have some if conditions"); the branches are `BR` over the state and over the tables of the wheel (`ITEM{k}`, `THROUGH{k}`, `FIRST{k}`, `LAST{k}`, index rho × 136 + q), which `outer.machine` hands to the program.

**Where it breaks:** `outer.read` reads a section as long as the program has a path, marks a word that it does not write, and after it starts again as at the beginning of the section (state 0). Nothing is assumed about the state of the wheel after an unexplained word. The slip of the core is off: under a program with a state it can mostly not get through and then it brings down the whole section. A new start is a gift to the program (state 0 may be a position where the scribe would not be, or a comparison for free), so the number of written words does not say that the program holds across a line: what holds is a run of words without a break (`outer.longest_run`, the last line of the printout), each word carries which start of the section wrote it (`WordRead.start`, in the printout `//` before a new start), and `read(restart=False)` / `--no-restart` ends the section at the first break (`-word` = not read).

**An example on the real wheel** ([examples/two_pieces.vm2](examples/two_pieces.vm2), a demonstration of writing, not a claim about the scribe):

```
cd data
PYTHONPATH=../scripts ~/voynich_venv/bin/python3 -m vm2 outer --file ../scripts/vm2/examples/two_pieces.vm2 --pages f66r --lines f66r.54 --holes P=53,T=228,A=r1.before.without,B=r4.after.with,C=r4.after.without
```

The thread on `d` of the fourth quadrant (place 53), the inner disc turned so that the thread lies on the first `e` of `ee` in `oteeody`. Fifth line of f66r: `qokeeody` = `qok` + `eeody` (the sign under the thread taken), `qokeody` = `qok` + `eody` (the sign under the thread left out), twice, then a break at `qokar` and `sheky`, again `qokeeody`, a break at `okedy` and `kodary`; 4 words of 8, the longest run without a break 3, one word only after a new start. The test checks that the VM writes the word exactly at those turns where `box.wheel.cut` cuts out those two pieces.

From Python: `m = outer.machine(text, world, tabs)`, `built = outer.lattice(words, world)`, `reads = outer.read(m, built, text_)` (per word: written or not, pieces with the view, the place of the row, the side and the index of the turn, the state before and after), `outer.describe(reads, …)` for humans. The world with all kinds of pieces: `views.geometry_world(tables, pieces=outer.EVERY_PIECE)`.

## Check (plants)

[check.py](check.py), tests [tests/vm2/test_layer34.py](../../tests/vm2/test_layer34.py): the plant's Latin (`latin17.PLANT_TEXT`, outside the language model), 160 words of at most 9 letters, lines of 8 words, a section of 4 lines, 4% of words with a local scribe error (a wrong piece = the pointer one place of the row off, or a copying error of one unit; the state goes on as it was written). It is read by the same machine; null = words shuffled inside the sections, the same code. The settings are those where the function changes most of the written words (calibration of 1 Nov: operation r4 / T 300 / ORIGIN 0 changes 133 of 160 words, beak r3 / T 200 / ORIGIN 10 93, bench r4 / T 300 / ORIGIN 8 and shift r4 / T 100 / ORIGIN 0 all).

| function | plant with it | without it | shuffled |
|---|---|---|---|
| `gap=next` against Program 0 as he said it | 0.784 | 0.028 | 0.561 |
| operations of signs (`ops`) | 0.822 | 0.126 | 0.539 |
| hit of the beak (`hit`) | 0.787 | 0.308 | 0.536 |
| bench as an exception (`bench+next`) | 0.748 | 0.020 | 0.171 |
| shift of the beak (`shift`) | 0.606 | 0.001 | 0.213 |
| sections: plant with a reset per line (shift), reading by line / by page | 0.802 | 0.449 | |
| envelope, profile `wheel` / `bench` (the EVA of the plant through the envelope) | 0.802 | 0.266 | |
| a piece as a choice + cost / only a whole item | 0.813 | 0.496 | |
| the first sign of a section as a setting / in the drawing with the sign in the word | 0.786 | 0.017 | |
| word = step / read by Program 0 | 0.617 | 0.000 | 0.058 |
| errors (30% of words): a slipped pointer through `CHOOSE` / without error handling | 0.614 | 0.456 | |
| errors: a copying error through the tolerance W / without | 0.740 | 0.065 | |

The table is from 1 Nov 2026, on the wheel before the change of reading of 2 Nov (the twelfth place of the row and the sign of ring 4 after `ar` `o` tentatively `s`, `dar` is `d` `as`); it has not been remeasured.

The score (the sum of the best paths of the sections per word) is lower for the shuffled text in all rows of the table. **Limits:** above the tolerance W, `CHOOSE` of scribe errors adds only 0.02 (0.614 / 0.596): a slipped piece tends to be one letter off from the true one, and the tolerance absorbs that. The best path of a section returns somewhat fewer letters than the word-by-word reading of layer 2 (0.775 / 0.808 on a plant of short words): one best path is not the best reading of each word separately; on the other hand it is continuous (0 breaks of the state between words, word by word 10) and its value is higher (test `test_section_path_is_one_path`). The sum over paths finds on the plant the true origin of the alphabet out of 17 (also on the shuffled one, with a smaller margin: 0.68 against 1.31 bits per word). The plants are written by the same machine by which they are read, and with known holes; the power of the search for holes is only ORIGIN out of 17.

## Program 0 on the manuscript

`python -m vm2 program0` ([run0.py](run0.py)): pages in his reading (f66r from the paper by line, f58r by paragraphs), words through the envelope in the profile `wheel`, Program 0 with the switches, per section the best path and the sum against null (words shuffled in a section), reading line by line, `--search` ORIGIN × output view × side at a turn according to the sum against null, `--trace`. The run of 2 Nov (`--gap bench+next --view r4.whole`, [data/results/2026-11-02_vm2_l34](../../data/results/2026-11-02_vm2_l34/)): 660 words, 35 sections, a lattice of 151 rows, at most 23 nodes per word; Program 0 in the drawing does not read the manuscript (almost every word a slip, gain against null −0.02 bits per word); search of 170 settings: the highest gain of 0.14 bits per word (out of 3.4) is had by all settings r4 / whole item / side 1 regardless of ORIGIN, i.e. a property of the view against null, not a key.

## Parameters I decided (the brief left them open)

| parameter | default | why |
|---|---|---|
| sections | f66r by line, otherwise by paragraph | the brief: "f66r by line, f49v, f58r, f85r1 by page or paragraph" |
| output rings of the envelope | 1, 3, 4 | ring 2 is the input (output only by a switch) |
| cost of a slip | −30 bits | a word that the machine does not explain must not be cheaper than its reading; under that a plant is read worse |
| `gap` | `fail` | Program 0 as he said it; `next` / `bench` / `shift` are axes |
| content of the bench | `any` | his words; `gallows` is my restriction |
| shift of the beak | by the place of the gallows of the row (k +6, f/p +8, t +10), held until the next shift | "I moved the beak to t" in my interpretation |
| operations of signs on | his variants (`HIS_OPS`), a hole per sign | 172 "really don't know" = none |
| hit of the beak | above it: r4 → r3, r3 → r1 | r3 → r2 would be a row (output only by a switch) |
| scribe error | ±1 place of the row, 6 bits; a letter swap 8 bits | local errors (canon), costs below the cost of a slip |
| cost for a human | cut 3, run 1, whole 0.5, sign 0 bits | "cut expensive, sign cheap" |
| first sign → turn | `v` of the row, quadrant 1, at the item of ring 4 beginning with that sign (the first in the order of the ring) | geometry instead of a free table; the beak and the ring are axes |
| word = step | prefixes A4, quadrant `PREFIX_QUARTER` (0 1 2 3 0 1 2), 13 endings up to 3 units, P += the order of the ending | hypothesis; MAXPUT 3 rules out `aiin` as an ending |
| language model | Latin bigram of 17 letters (`latin17`, plant outside) | the VM gets the weights from outside |
| traces of a section in memory | up to 64 MB, otherwise a second pass | speed against memory |

## Speed (f66r, one program, one x86 core)

Layer 2: a program of the human space (68 states) 4,409 words/s (65 ms per 287 words), the old VM on the same set 867 words/s; wave 1 (1,156 states because of ORIGIN as a state) 2,146 words/s, the old one 8,551 (68 states). Writing: 287 words in 0.07 ms. Building one table LETTER (68 states × 17 letters) ~0.3 ms.

Layer 3 against layer 2 on the same lattice (f66r, 287 words, words/s of the native call, best of five, one x86 core, 2 Nov):

| program | states | layer 2 word by word | section = page, best path | section = line, best path | sum over paths (page) |
|---|---|---|---|---|---|
| human #13000 | 68 | 5,063 | 1,564 | 3,193 | 1,162 |
| human #5000 | 68 | 22,810 | 4,090 | 8,085 | 9,769 |
| wave1 #77 | 1156 | 2,443 | 712 | 1,258 | 1,675 |
| Program 0, `bench+next`, f66r + f58r (660 words, envelope) | 4 | 237,791 | | 137,571 (f66r by line, f58r by paragraph) | 23,645 |

The best path of a section is 1.6× to 3.6× slower than word by word: it holds the traces of all words of a section (by line they fit into `KEEP_BYTES`, a whole page with 68 or more states does not, then the section runs twice). Before the rewrite into the linear domain the sum was 4,074 words/s for Program 0 (a log2-sum per every entry), now 23,645.

**State budget and L2:** `asm.DEFAULT_STATE_BUDGET` 1,285 states (the table LETTER up to half of L2 512 KiB); `Compiled.describe()` now also reports the sum of the tables of all blocks against L2 (`OVER L2`). Program 0: 4 states (table LETTER 816 B; with errors or the choice of a piece 2,448 B, with everything 7.3 kB), the shift of the beak 16 states (9.8 kB); word = step 272 states, LETTER 55 kB, WORD 721 kB (13 choices of the ending) = **over L2** (reported). The data of the program's tables (the fields of layer 1 for `TAB`, `ITEM` / `BENCHCELL`) 1 to 2 MB, read only when the tables are built, not in the reading loop. W of the envelope lattice for f66r + f58r 3.5 MB (rows × pieces of the world × views, float32); a word reads only its own rows.

## What is missing

- a search of holes at scale (turn × ORIGIN × view × switches) as a family for the pool; here only `--search` at one turn;
- further scribe moves from the requirements (find the same sign on ring 4 as input, under it and k to the right as a move with a parameter), two kinds of pointer as a hole of the program above Program 0 (today the side SIDE), the anchors of the beaks as a list in the configuration (today `geometry_vm.ANCHORS`);
- ring 2 as an output (a switch), the family `a` as a counter (`a + k × i + n` in a program above the envelope);
- W as a sparse table (today dense rows × 533 pieces × views);
- `CHOOSE` of scribe errors above the tolerance W adds almost nothing; the costs of errors and slips are chosen by hand.

## Files

| file | what |
|---|---|
| `vm2.c` | the core (freestanding, no allocations): interpreter ×2, `vm2_table`, `vm2_decode`, `vm2_forward`, `vm2_exec_trace`; layer 3 `vm2_segments` (best path through a section, sum over paths) |
| `vm2_lib.py` | the built core (generated by `python -m vm2 build`) |
| `asm.py` | the program model, text form, compiler and checks, budget and sizes (also against L2) |
| `core.py` | ctypes door, `World`, `Machine` (tables in a cache), `Lattice`, `Text`, `decode`, `forward`, `sections` |
| `macros.py` | today's opcodes from the eight instructions, `tick` |
| `legacy.py` | profile legacy: the old program → VM2, holes from the old blocks, world and lattice from the old `Machine` |
| `views.py` | views from the tables of layer 1; the views of the switches (neighbours, bench, shift, twins) |
| `segments.py` | sections (layer 3) |
| `lattices.py` | envelope as input, the graph of readings of a word, profile `wheel`, weights (cost for a human, errors) |
| `program0.py` | Program 0 and the switches of layer 4, word = step, first sign → turn |
| `check.py` | plants with local scribe errors, backward reading, null |
| `run0.py` | Program 0 over the manuscript (`python -m vm2 program0`) |
| `outer.py` | step without a letter: a program of the outer layer over the manuscript (`python -m vm2 outer`), reading with breaks, a printout in positions of the wheel |
| `trace.py` | JSONL |
| `gate.py`, `oracle_vm1.c` | the gate |
| `examples/program0.vm2` | Program 0 from the brief (without switches) |
| `examples/two_pieces.vm2` | a demonstration of a program without a letter: two pieces per word at one position of the thread |

Tests: `tests/vm2/` (`timeout -s KILL 300 ~/voynich_venv/bin/python3 -m pytest tests/vm2 -q`, about 50 s): `test_sections.py` (layer 3 against enumeration of all paths), `test_layer34.py` (plants of each function, negative control, null, sections from his reading).

`scripts/vm2/` goes to the pool since 2 Nov (`pool/lamac_bootstrap.BUNDLE_SUBDIRS`; `.py` and `.json`, the core in `vm2_lib.py`, `vm2.c` and `examples/*.vm2` stay at home).
