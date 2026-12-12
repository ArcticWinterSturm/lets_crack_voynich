# Brief: new wheel VM (rewrite of `scripts/wheel_vm.c`)

A handover from another Claude session (RemoteFox, 29 Oct 2026), verbatim. Work starts after the token reset on Friday 30 Oct (TODO T129).

It came out of a conversation of 28–29 Oct 2026. It is a direction, not a specification. Details will be agreed during the work.

## Why

The forward run (Latin → "does it look like Voynich?") we have been trying for a month and it doesn't lead much anywhere. Now I want to peel **backwards**: I watch the manuscript for duplicates and patterns, generate hypotheses from them, every hypothesis is compiled into a program with degrees of freedom, that is run backwards over the text (Voynich → what comes out of it) and we look at what falls out.

The goal is a standalone, small and fast binary that anyone can run on their own programs. Inspiration: Busy Beaver / bbchallenge (Polylog, "BB(5) = 47,176,870"). Deciders, trace as the history of the tape, the machine as data.

## What there is today (`scripts/wheel_vm.c`, 1,505 lines)

- There are no angles in C. `wheel_vm.py:346–379` precomputes from the geometry of the wheel the "views", tables cell (turn ρ, distance d) → piece of the wheel. C runs over 68 integer positions (`NPOS`). **Keep this principle.**
- The interpreter itself `run_block` (`:315–379`) is small: 5 fixed blocks (PAGE/LINE/WORD0/LETTER/WORD) × 16 instructions of 4 ints and a dispatch by a chain of `if`.
- Most of the file is scoring: `vm_score` and `vm_decode` (the forward algorithm and Viterbi over states × 17 classes, matrices `W` and `logW`). The performance is here and here it does not fit into the cache.
- Bit-for-bit identical with numpy (emulation of FMA, pairwise summation, own `log2`, `:23–26`). For a standalone binary **throw away**.
- Freestanding, without libc and without allocations. **Keep.**
- The instruction set is domain-specific (`FIND` with recursion via `X_SHIFT`, `MARK` with rules for e and `a+c×i+n`). It is limited because the backward run through Viterbi needs a small enumerable state (P×R×G×C ≤ 1,088, `pack`/`unpack` `:240–256`). It was limited by Viterbi, not by laziness.

## Design

### 1. State against holes
- **State** changes during the text (position, ring, node of the graph, counter). Viterbi goes through it, so it must be small.
- **Holes** (`?` in the hypothesis) are degrees of freedom that do not change during the run: the cut between rings 2/3 and 3/4, a shift by ? at e, direction of the alphabet ±. They do not multiply the state, they multiply the number of runs, and that is work for the pool.
- Hypothesis = a program with holes. The compiler produces a transducer for every filling of holes.

### 2. Program as a finite-state transducer (FST)
- More general instructions: turn a ring by an angle/step, read above/below on another ring, jump along the graph of the centre, count, compare, emit, cut a word. Today's `FIND`/`MARK` are composed of them as macros.
- Every register has a finite and small range. The program is compiled into a table (state, input) → (state, output). Backwards Viterbi runs over it, forwards it is simply run. Both directions from the same program.
- **Budget of the state:** the product of the ranges of the registers. Today around 4,352 (68×4×4×4). The compiler rejects a program when the product exceeds the limit (adjustable).

### 3. Backward run as a priority
- Output of a run: reading (letters / classes), score, the best path of states and the trace.
- Cut scoring off from the VM: the VM emits the reading and the state path, scoring can be done separately (langdetect battery, bigrams…). As a stream: generate → score → keep top-k, store nothing in bulk.

### 4. Trace as data
- One record per step (JSONL, optionally binary): instruction, turns of the rings, what was read, state.
- Drawing is a separate tool over the trace: small wheels one under another, jumps and rotations in red (like the history of the tape in the BB video). Anyone can write their own view over it.
- Two variants of the main loop from the same source (a macro): a fast one without a trace for the pool and a slow one with a trace for debugging. No `if (trace)` in the fast loop.

### 5. Speed and cache
- The state of the wheel is a few hundred bytes, the bytecode small, the whole thing fits into L1.
- Rotation is an offset, not a move of data. The angle as an integer in a fixed resolution with a table angle → index (or stay with today's 68 positions and precomputed views, if enough). Replace modulo by a mask or a table where possible.
- Dispatch through computed goto.

### 6. Configuration
- Hypotheses about the rings (cuts, splitting a ring in two with its own phase, variants of reading like `kolo_dve_nastaveni`, `kolo_cteni_sev`) as configuration and tables, not as code.
- There are no other wheels in the manuscript (the rest is probably astrology), so the wheel as a general input format is not a priority. It is enough that the geometry and the cuts are data.

## What not to do
- Do not maintain bit agreement with numpy.
- Do not leave scoring inside the VM.
- Do not make the registers unbounded numbers. The backward run would stop working.

## For the first session
1. Read `scripts/wheel_vm.c` and `scripts/wheel_vm.py` and write down what exactly today's opcodes do and what implicit holes they have (`SRC_SEARCH`, `n_set`, setting per page/line).
2. Propose a minimal general instruction set from which today's opcodes can be composed as macros, and verify that the old hypothesis gives the same reading through it.
3. Only then the compiler into a transducer, the budget of the state and the trace.

## Addendum 29 Oct (RemoteFox, after the handover)

- "the vm must thus be able to switch + all sources according to how we interpret the alphabet, specifically ee / ch, and whether there is an 'e' on the wheel or it is the 'c' of ch that marks that the sign goes into a bench".
- What the scribe does with a bench on the wheel, "is an open question for now … there should just be an option for the case that once we find out, something fits in. or an option to test various hypotheses" (TODO T128).
- From this for the VM (controller): the alphabet is a profile with a name and sha (`box.sources.alphabet.Alphabet` today handles both the text and the items of the wheel: `ee`/`ch`, order of the bench, `sh`, `r`/`s`, a bare `c` before a gallows as `e` or as a begun bench). C does not see letters, the tables are built by the compiler from the profile. Today it leaks into the instructions in three places (`MARK` and the run of `e`, `markrun`, view `.bench`); in VM2 take it from the profile. The trace carries the name of the profile.

## Requirements of 1 Nov 2026 (conversation with RemoteFox)

They hold in preference to the sections above. For each point, whose it is: "RemoteFox" = his words, "addendum" = a proposal of Claude, a hypothesis to confirm during the work. The questions from the [analysis of VM1](vm1_rozbor.md#7-questions-for-remotefox) are thereby answered.

### Section, state, budget

- **Section** (RemoteFox: "it should be somehow specifiable. for the whole page, or something that gives you a split. say by paragraphs"; on f66r by line, on text pages not): at the boundary of a section the state is reset / reconfigured. The split is data: page, paragraph, line, or a list of places. Default: f66r by line, f49v, f58r, f85r1 by page or paragraph. Verify that his readings (`remotefox/cteni/`) carry the paragraph boundaries.
- **State** is only what changes inside a section: where the beak points (the index of the item on the second disc; two discs ~31–35 values, three ~1,100), the node of the graph of the centre, a counter. Fixed per section are the holes.
- **Budget of the state** (RemoteFox on question 5: "vm2 so that it is small and fits into the processor cache … if it fits there with the input data too"): adjustable, default such that the transition table together with the input fits into L2; the compiler prints the size of the program. The weights of the language (bigram 17 × 17) the VM gets from outside as a table (addendum).
- **Alphabet profile:** one for the text and the wheel; place 16 of the row (`c`) as an optional axis `e` / start of a bench / own sign (RemoteFox: "yeah. optional"). A lattice over all readings of a word, a fixed reading only as the profile legacy (RemoteFox: "i agree with the recommendation"). `sh` and `ch` are signs of the wheel (T139).
- **Scribe errors:** postponed (RemoteFox: "i'd shit on this right now"), today's tolerance in the scoring stays.
- **A rare, cleanly written form is not an error** (RemoteFox: "don't count errors in the logic. it's written very cleanly, let's assume it's not an error. the error is our theory."): a form like `dait` (f21v.5, scan confirmed) must be produced by the program; the error tolerance in the scoring must not swallow it. A scribe error only where the writing on the scan is uncertain or corrected.

### Model of the scribe (RemoteFox 1 Nov)

> "The scribe stares at it geometrically. Maybe he turns the wheel. Jumps somehow between the rings. Picks the word under it, or opposite through the centre, or jumps under it and two to the right … take the letter on 2, find the same letter on 4, copy the word above it cut off to the right, or: take the letter on 2, find with a ruler what is opposite on 4 through the centre … when from 2, then with a bench … What i would leave out are steps on the same input ring. No rot1 … What we on the other hand must be able to count are rotations of the wheel in various cuts. Max. 3 wheels rotating, by default only a cut into two. It should also count with a zero cut, just as the wheel is drawn."

- **Input:** a letter → a sign on ring 2 (four homophones, a jump to the next quadrant allowed), or on ring 4 ("we also have to count with entering on wheel 4"); the input ring is a hole.
- **One geometric move per output ring** 1 / 3 / 4, exceptionally 2: under it, above it, opposite through the centre, under it and k to the right, find the same sign on ring 4. No step along the input ring (today's `shift` drops out; a jump to the same sign in another quadrant stays, it is a homophone).
- **Copying:** the whole item, a cut, or just a sign (RemoteFox: "maybe you copy the whole thing under it. maybe you cut off half of the word … there are words like 'il', so it has to be taken from somewhere"; "maybe you rather always take just a piece of the word, so from soefchees you get just e"). The scribe's choice with a cost for a human; the whole item is cheapest.
- **Rotation** (RemoteFox: "almost certainly the beaks are turned, 100% not by some exact step, it's not a clockwork, it's drawn by hand … you take the beak on 2 and aim it at the next letter on 3. It's not a table, it never was a table. It's a wheel."): turn = a beak on one disc points at an item of another; angles from the drawing, no grid of 68 steps. Cut 0 (the wheel as drawn), default two discs, at most three. What the ruler sees at which aiming is computed once from the drawn angles (just a cache of the wheel).
- **Pointer as a program counter** (RemoteFox: "maybe it would make sense to support two kinds of pointers (only one for each program); ruler and thread. and stepping the ruler and the thread as a program counter"; "it would be stepped along row 2"): the kind of pointer is a hole (`thread` = a ray from the centre to one side, `ruler` = a line through the centre, sees the opposite too); the position on the row of ring 2 is the state (68); the step is an axis (+1 per letter / per word / by a value from an operation, e.g. the counter of the family `a`: shift by k, addendum). It is not the excluded `rot1` (a shift of the place from which a letter is read), it is the clock of the program.
- **The cut is determined by the thread** (RemoteFox: "row 2 is the only one that gives you a clean step, because it has only signs. the other rows give you steps by words and that will be fucky, you don't know whether to go into the middle of a word or so. on the other hand stepping by sign positions with the thread would give you a good plan of what above/below the row to cut for a word and how"): cut = the intersection of the pointer with an item of ring 1/3/4; the left / right part from the thread is a hole of the program. At turn 0 and letters evenly across the width of the item: thread on `d` r2:2 → `sal|y` (r1), `o|tey` (r3); on `f` r2:8 → `oke|es` (r1), `she|s` (r3). Verify on the envelope catalogue: do his cuts correspond to places where the thread at some turn crosses the item?
- **The thread goes through the centre of a sign** (RemoteFox: "by default i'd go to the centre of the sign. like not the start or the end"): the default point at the place of the row and at the target of the beak is the centre; start and end as an option.
- **Adjacent separate signs both singly and as a word** (RemoteFox: "this holds for all pairs of signs on the wheel. there is e.g. 'd o l'. it should be able to do both options 'dol' and three separate signs"): a run of adjacent marks (r1 `d o l` 248–255°, `v r`, `a r`, `l m`, long runs on ring 4) is read separately, joined, or both as alternatives (default both).
- **The graph of the centre** stays as a register.
- **Beaks** (RemoteFox: "beaks are something fucky … on wheel 1 i don't get what they are for. But there are other signs next to them, like vr, vs"): what is an aiming anchor is a list of items in the configuration. On the wheel: a bare `v` at zero (r1 308°, r4 305°, r3 292°), a bare `v` r1 195° above 170 of the row (followed by a separate `r`, RemoteFox: "v + r is not vr, but a separate sign v and a separate sign r"), `v` with a companion (`vs` r1 332° above the `v` of the row, `vo` r3 173° under the `p` of the row; in the data one item).

### Signs as operations (RemoteFox 1 Nov, "now i'm pulling graphical meanings out of my ass")

- A table *sign → operation*, default "none"; it holds for the input (a letter falls on a sign) and for a hit at the output (the ruler runs into a sign). A sign of the row carries a letter and optionally an operation; therefore it does not appear in the text (RemoteFox: "if, say, 169v means take the word under or above, then it explains why this sign will never be there").
- Data: 169v, 170, 171, 172 are in the text of paragraphs 0× (only the wheel and the column of f66r: 169 at line 24, 172 at line 38); `v` once (f3r `vor`, probably a typo).
- His variants: `v` on ring 2 = take above it; 169v ("the bottom of a box in which there is a circle and a beak glued on the right") = to the right up (in quadrant 1 `soefchees`); or (RemoteFox: "a theory, unconfirmed, just really random") "cut off half of the word and put there what is above it", hence the separate marks of ring 1 (above 169v at rotation 0: quadrant 1 `o d`, 4 `o l`, 3 `dal`, 2 a gap); 171 = take from the right, from above, from below, then jump opposite; 170 = merge or split; beak = ?
- Addendum: the operations are from the same geometric moves as the scribe's moves, so the instruction set gets a geometric layer (under, above, opposite, the next item to the right/left, aim the beak, find a sign on a ring) over the eight instructions of the analysis; it is compiled into tables from the drawn angles.

### A bench with a gallows and the first sign of a paragraph

- **Axis `mark`** for the bench (RemoteFox): (1) a sign from another circle ("normally it takes from 4, when it takes it from 2, it puts the sign into a bench"), (2) an unenciphered sign from the plaintext, (3) resetting the wheel, (4) the next quadrant of ring 2, (5) "the bench tells you where to move the beak … i moved the beak to t". Addendum: (6) a gallows in a bench is an operation code, not a letter.
- **Bench as a signal of an exception** (RemoteFox: "always copy from 1, then from 2, then from 3, then 4, or the other way round. Only when it doesn't work, say you'd get too long a word, or it aligns to a gap … you copy a sign from the next circle and write it into a bench so that it is clear to whoever will be deciphering it that you suddenly skipped differently"): the default rule is a hole, the fallback step an axis, the condition of failure (gap under the ray / word length / nothing fits) an axis. The bench is then not a choice, but forced by the wheel: the program must fail exactly at benches (2,017 in the book). His objection: "the bench is used only for a few letters. Why?" (answers to variants 5 and 6).
- **The first sign of a paragraph = the setting of the wheel** (RemoteFox: "i suspect that the first sign of a paragraph is actually the setting of the wheel"; E5, I44; on f66r today's VM does this with the column of signs). What is searched is a conversion sign → turn (a small table), not a turn per line. Addendum: the start of a paragraph and a bench are the same operation "move the beak to X", in the middle of the text marked by a bench.
- What is measured: I250 (a bench does not continue into the neighbours of a ligature), I251 (at a bench the wheel does not jump, only for a scribe with large pieces), I252 (a bench interrupts the linkage of units). A bare `k` : `t` in the text 9,221 : 5,163 = 1.8, on rings 1, 3, 4 it is 18 : 11 = 1.6; in a bench 864 : 888 = 1.0, in the row 4 : 4. `p`/`f` do not fit in (`p` inside items only `pchchy`, `opaiin`), probably because of paragraph starts. Counts from ZL, paragraphs.

### Input and the wheel

- **Envelope as a mode of input** (T138 b, RemoteFox: "this should be another mode of input"): a bundle of positions of pieces from the catalogue; addendum: it is an inverted table `READ`, it fits into the backward run.
- **Family `a`:** a counter and a cut (marked), both.
- **Ring 2** is the input, exceptionally the output too (RemoteFox: "nowhere does it say it can't also be used as an output"): a switch.
- **Cost for a human** is a weight, not a filter (RemoteFox: "we have to take into account that people used it").
- **A cut is expensive, a sign cheap** (RemoteFox: "for us humans it is relatively expensive to match random parts of words … i literally have the wheel printed out and in half a minute of staring i don't see at all where dsh is. where sh is i see right away"): weights cut ≫ an extra piece; a recognizable sign (`sh`, a separate glyph) cheapest, the whole item cheap, a cut in the middle of an item expensive. Example: `dsheol` = `d` + `sh` + `eol` (3 pieces, 1 cut) before `dsh` + `eol` (2 pieces, 2 cuts). Adjust the ordering of the envelope catalogue (today "the fewest pieces first") likewise.

### Way of working (a promise of 30 Oct)

Before every layer of the VM one sentence "this is how I understood you" and one example on the real wheel (a word, a program, a few steps); at every rule it is visible whose it is; his claims about the data are measured quickly first, if they are not known.

### Program 0: the first thing run on VM2 (RemoteFox 1 Nov)

> "Take a letter on row 2. Find the same letter on row 2 in the next quadrant (careful, it may somehow affect the transition graph). Move over it with the thread / ruler. Copy what is under / above it. If the letter is a pictogram like 169v, some special things happen. If it is a beak, it happens above it. If it is 170, i'm sure something is merged or split. If it is 172, then i really fucking don't know :D"

- State: quadrant (4), possibly a node of the graph of the centre; step +17 per letter (or by the graph).
- Holes: output ring (1 / 3 / 4), under / above, thread / ruler, cut / whole item by the thread, the meaning of `v` (place 5), 169v (10), 170 (13), 171 (14), 172 (17) from the table of operations.
- Example at turn 0: `d` in quadrant 1 (r2:2) → `d` in quadrant 2 (r2:19, 56°) → thread: r1 `sh`, r3 `dkedar`, r4 `x`; the ruler in addition opposite r1 `okal`, r3 172, r4 `sheky`.
- **Variant "word = step"** (RemoteFox: "something is escaping us … i'm sure that when it was deciphered, the person was sure about what to do"; "we know that words are buckets of three. prefix, middle, end"): a space is a cut, a word is one step of the reader. Addendum of Claude (hypothesis): prefix = where (quadrant / ring / operation, A49 2.06 bits ≈ 4 choices), core = letter (4.26 bits ≈ 19 choices; row 17 = 4.09 bits), ending = how much further (a shift of the pointer, counter `a` + k × `i`; 2.25 bits). The hands differ (core 22 / 14 / 25 choices). Unit of the VM: word (bucket corpus `box.sources`, A4, A14, A49).

## Requirements of 2 Nov 2026: cracker and evaluators (conversation with RemoteFox)

Core requirements for the cracker over VM2. Order: build everything below → tests → once the tests work, the pool.

### Two evaluators

> "we want two evaluators; one when we encipher, that one evaluates voynichese. it is used for the forward run, when we feed the vm / bruteforcer latin or french or whatever and look at whether the algorithm generates something like voynichese. if yes, it is a candidate algorithm. then the deciphering evaluator; we try to decipher the real text of voynich, test whether what comes out of it is some european language. … if something comes out of the encipherer and has a good score, we want to try it with the decipherer."

- **Enciphering evaluator:** plaintext (Latin, French, …) → the program forwards → how much the output looks like voynichese (against the manuscript in the same shape, with Latin and the shuffled manuscript as references). A good score = a candidate algorithm → try it with the decipherer.
- **Deciphering evaluator:** the real text of Voynich → the program backwards → is the output a medieval European language? Languages: "not one, ideally all, but realistically italy and surroundings, france, german and so on is enough. medieval" (Latin, Italian variants, Occitan, Catalan, French, Middle and Early New High German, Castilian … from `data/period`).
- **Speed:** "if that battery of tests scores a result for too long, it is unusable for brute force". The evaluator = a cascade: a cheap tier on all candidates (the score of the language in 17 classes directly in the VM's reading), a more expensive one only on top-k; for every tier a measured time per candidate. The point: "something that somehow rates that text, ideally quickly, so we know whether to look at it in more detail".
- Components in `scripts/box/battery/` (README with a table test / input / measure / null / cost). It is not `scripts/analysis/` (those are analyses of the manuscript).

### Deciphering evaluator: what is in it

1. The score of the language in 17 classes of the row (z by languages against the family, not a bare lift; I258), bigram and trigram.
2. **Latin letters to signs:** "they definitely didn't write the alphabet just like that abcdef, that is too fucky … some of that bullshit that does some hill climbing … and can shuffle the alphabet back". For each of the 17 signs of wheel 2 search for a letter freely (a substitution solver, annealing / hill climbing, restarts); the alphabet laid from the start is only a reference. A null with the same solver. New code, the archive only for inspiration ("if it's in the archive then simply no").
3. **Words are shuffled Latin:** "a latin word will be nothing. it will be a somehow shuffled latin word". A dictionary without a literal match: the shape of letter repetitions (isomorph, `ille` = ABBC; robust against substitution), alphabetically sorted letters (alphagram; against rearrangement within a word), counts of repetitions (against both).
4. **Spaces:** "it probably won't have spaces, right? so how do you want to recognize words in it". The spaces of the output are the spaces of Voynich, not necessarily of the plaintext: n-grams without spaces, splitting a continuous text into words via a dictionary (word-break), prediction of a word by a word ("whether word a predicts word b") only as the last check over finalists (sparse on one page).

### Program = 1 to 3 steps of the scribe over the wheel

> "just try programs of length 1-3 that are not completely retarded. set the wheel to some position, like align the wheel at cut 2/3 so that 3 points with the beak at say y on 2. put a letter or a unit somewhere on the wheel. do an operation like find the sign/part on 1/3/4/2 copy the sign from 4 under it, copy it. if there is a gap under it, we can throw the whole thing away. … find a sign on 4. if it is in a bench, then take it from 2. find the same sign on 2/4 in the previous quadrant. copy the sign."

- Not combinations of raw instructions of the VM, but steps of the scribe (macros over the geometry of layer 1), described in the direction of enciphering; the VM compiles them and reads backwards.
- **Setting** (per paragraph): cut 0 / 2 / 3 discs, turn by the beak (the beak of ring X points at sign S on ring 2).
- **Input:** the sign of the letter on ring 2 (a unit on wheel 4 as input: wanted, not now; T129).
- **Steps:** under / above (thread through the centre of a sign), opposite, the same sign on 2 / 4 in the next / previous quadrant, find a sign on 1 / 3 / 4, the condition "when in a bench, take from 2".
- **Output:** copy the hit; a hit into a gap = the program is invalid. **Wheel 2 also as an output:** "quite possibly it also works like this that input on 2. say find another same sign on 2, but in another quadrant. copy something. i don't know, we have to be able to".
- Programs with the same transition table are merged.

### Text: one page

"i don't want to run over more pages now. i want one page and to run it on it": f58r, three paragraphs, his reading, the key (setting) per paragraph, the program common. "i would try it first on the defined ones": the first wave only on readings without `_`. His `_` in braces = "i don't know what is there" (a fucked-up sign, a typo, two merged signs; the editor does not take `?`) = a wildcard for zero to two units of the wheel, only in the second wave.

### Gate before the pool: round trip

> "once the tests work and we know that we can find some simple algorithm like find on 2, first quadrant, jump to the same sign in the next quadrant, copy from 4, which is a really primitive algorithm that ignores all the other wheels and we verify that when we run that program in reverse, the original text comes out of it, then into the pool."

Test: a primitive program (a sign on 2 in quadrant 1 → the same sign in the next quadrant → copy from 4) enciphers a known text; the same program backwards must return the original text; and the cracker must find it in the space of programs (the deciphering evaluator puts it at the top). Only then the pool.

### Pool

"chopped into hours, those paragraphs of a real page and we have to somehow throw at every job the jobs it has to do, actually a list of programs. and then it does them": a job ≈ an hour, carries a list of programs (not one program) over the paragraphs of f58r; the result of a job = top-k candidates with the reading and the score of the evaluator.

### Speed

> "all this has to run fast and efficiently. not that we put into the pool tasks for the next 500 years. that's why we want the vm in the cache ideally, so that it really goes at the style of millions of programs per second. it's just a few strings and dumb operations. what i don't know is how expensive measuring the output is"

- Measure throughput: programs × settings per second per core over a page, separately the VM and every tier of the evaluator; the share of building the table against reading.
- State of 2 Nov (reports of layers 3 and 4): Program 0 ~240,000 words/s per core, wave 1 ~2,400; f58r (373 words) ≈ 1.6 ms per reading; the outer search of the turn (17 × 68 per paragraph) ≈ 2 s per program.
- **Goal** (RemoteFox 2 Nov: "it doesn't have to be millions of programs per second. 5-6 h of pool is totally ok"): a wave of up to ~6 h of pool (~600 core-hours).
- Speedups, only if the wave does not fit under the goal: the table of the program once for all settings and paragraphs; the turn as a free initial state of Viterbi instead of an outer loop; short programs in L1/L2. Evaluator: tier 0 free in the reading, more expensive only on top-k.

### Representation of the wheel and the program (RemoteFox 2 Nov)

> "feel free to just allocate for every lane an array of 360 cells and jump in it by angles … jumps into it are some 2*pi*r … sine cosine … modulo 360 by the register of shifts"; "360 is too little, that was just an example"; "you do this once and you never have to compute it again right? … that all programs reuse it".

- **Wheel = an array by angle:** every ring (1–4) and the band of the row as an array angle → item / sign / gap, ~3600 cells (0.1°; more makes no sense beyond the accuracy of the scan). Trigonometry once from the scan, then only indexes. It is built once, stored with a fingerprint of the geometry (when the wheel changes it fails loudly), shared by all programs.
- **Register of shifts:** one shift per disc (cut 0 / 2 / 3); lookup `ring[k][(a + off[disc(k)]) mod N]`. The turn is not a constant of the program.
- **Maps of steps** (under / above, opposite, the same sign in another quadrant, find on 1 / 3 / 4, "in a bench → from 2", a gap = invalid) are computed once over the array and shared by all programs.
- **Program** = 1–3 steps; its small table (input = sign of the row × quadrant) is just a composition of maps, ~50 lookups, no compilation. Programs with the same table are read once. The general compiler `asm.py` only as a check that the composition gives the same.
- **Output of the VM = a stream of glyphs of the row** (the 17 signs of wheel 2, as drawn). No alphabet inside the search. Only over the output the **straightener** (a substitution solver glyph → Latin letter) and the evaluator.

### What not to do (a lesson from the old VM)

RemoteFox: "that one was obviously doing a ton of completely inefficient dumb shit".
- A language baked into the search: the alphabet laid on the row from one of 17 starts → every start the whole reading again (17×) and only one fixed order of the alphabet ("they definitely didn't write the alphabet just like that abcdef"). The alphabet from the start stays only as a reference of the straightener.
- Building the plan and the table at every call (~10⁴× per program) and the turn as an outer loop instead of a shift of the index.

### Order of building and deployment

"once we have all this, tests. once the tests work … then into the pool":
1. The array of the wheel, maps of steps, composition of programs, the stream of glyphs, the straightener and the deciphering evaluator (a cascade with cost).
2. Tests, of them the main one the round trip: a primitive program enciphers a known text, returns it backwards and the cracker finds it in the space.
3. The job file: jobs of ~an hour, each with a list of programs over the paragraphs of f58r; a wave of up to ~6 h of pool.
4. Deploy, `try`, enqueueing.
