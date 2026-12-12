# How the wheel was used: f66r as a practical example (4 Nov 2026)

RemoteFox's assignment (4 Nov): look at the wheel and f66r as a practical example of use, work out how it was done, form hypotheses or find errors in the thinking, ideally with something for the pool. The hypotheses in this write-up are **mine (the agent's)** unless said otherwise; his questions and theses are marked with his name. None of it is fact, no FAKTA line came out of it.

Sources: the scan of the wheel with transcription, the scan of f66r (`data/scans/f66r.jpg`, crops of the column and of signs 172 and 195), his transcription of f66r from paper (`box.sources.f66r.lines("paper")`), wheel angles from `box.sources.wheel`, the envelope `box.wheel.envelope`, short programs `scripts/bruteforcers/short_programs/` (VM, only one rotating disc). The quick scripts lie outside the repo (`/tmp/kolo_pouziti.*`), are not registered and have no planted check: all numbers below are indicative.

## 1. What can be seen

**172 and 195 are one sign.** Crops of both at fourfold magnification: both a "fork", the left arm short, the right rising into a drop; 195 is only paler, 172 has a small run-in on the left. I agree with him (the wheel analysis already says the same, "Numbered signs on the folio and on the wheel"). From here on I read 195 as 172.

**`saiin` lies in ring 1 above a single sign of the row, namely above 172.** `saiin` 297.6–306.1°, 172 of the fourth copy 297.3–300.0°, nothing else from the row lies under it. The column next to `saiin` has 195 (= 172) and `l`. That `saiin` stands above the seam of the row was already visible on 8 Oct (document merge, "Where something sits", point 1); what is new is only that the first sign of the block is exactly the sign under it.

**`saly` lies above `l d` (313°, 318°), the column next to `saly` has `d` and `sh`. And the only standalone `sh` of ring 1 (55.4–58.5°) lies exactly above the `d` of the second quadrant (55.9–57.8°).** Both signs of the block `saly` are thus tied to `d`: `saly` above the `d` of the first quadrant, `sh` above the `d` of the second, 98° further on, which is the length of quadrant 1 (97.7°). One place, chosen after inspection.

**Three-sign blocks end with a sign from the seam of the row.** `qor` (`y d o`), `fary` (`f y o`), `doly` (`x t o`), `ykaly` (`f e 172`): the last sign is `o` (place 1) or 172 (place 17), and these are neighbours across the start line (172 at 297°, `o` at 309°). That a triple ends in `o` has been in the theory since 26 Oct; 172 as the same thing from the other side of the seam is my reading. Naively (7 seam signs out of 34) it is (7/34)⁴ ≈ 0.2%, but chosen after inspection.

**Two `o` stand next to lines without text** (after l. 17 and after l. 24) and a third next to the short last line of the first paragraph ("wtf with that o"). A sign that has no line cannot be a setting of the line; it is an instruction. After the second empty `o` comes the block `saiin`, that is, the word that stands on the start line, with the sign 172 that stands on the start line.

**`x` stands in the column three times and each time right after 169, 172 or `o`** (`f 169 | x air`, `f e 172 | x t o`, `o x`). On the row `x` is place 6, right after the beak `v` (place 5).

**`f` and `p` in the column say which half of the wheel.** Place 9 of the row is `f` only in quadrants 1 and 2, `p` only in 3 and 4. The column has `f` four times (`dary`, `salf`, `fary`, `ykaly`) and `p` once, in the last block (`raral`). Whoever writes `f` or `p` thereby also says the half of the wheel; the other signs of the row do not divide the position.

**The arrow under the inscription in the corner of f66r is an inverted `v` with a foot.** On the page where the wheel is explained, `v` is used as a pointer "this means this". It supports his reading of `v` as an arrow; on the wheel three `v` stand by the start line.

**Why rare words if it is a manual** (his question). The words of the column are not words of the text but labels made of pieces of the wheel: families `sal` + {`s`, `y`, `f`}, {`r`, `d`, `f`} + `ary`, `qo` + {`r`, `tesy`, `kal`, `lsa`}; the variation is always a sign of the row (known: the template of seven words, the last glyph among signs 5 of 15, I77). To that, mine: `q` is on the wheel only in `qokar` (222°) and under `qokar` lies `l d r` of the row; `qo-r`, `qo-l-sa`, `qo-kal` carry exactly those signs and `qokal` is literally `qokar` + `okal`, two neighbouring items. An address label made of pieces of the wheel must be a rare word, because no sentence would say it.

**The line by `saly`** (his question whether it suddenly goes from a quadrant). The pieces of l. 12–13 (`daly daiin dal(sh)edy`, `daiir`, `daiin`, `lkarol`) resemble ring 3 across the start line (`dal 172 daiin aiin otal daro v | daiin otey`) and the `daiir` of ring 1 (105°). By the measurement below (H5), however, a line does not concentrate into one quadrant more than words shuffled among lines.

## 2. Hypotheses on how it was used

Each as a procedure for a person with a candle, with what it predicts on f66r, what quickly came out, and a verdict.

### H1 (agent): the column is a coordinate on the outer disc

**Procedure:** find the word of the block in ring 1 (it selects the quadrant, because the row is there four times and the sign alone is not enough), the sign by the line is the sign of the row under it; point the beak of the rotating disc at that sign. **Prediction:** l. 12 = `d` of quadrant 1 (318°), l. 25 = 172 of quadrant 4 (297°). **Check** (`addr.py`): each word of the column laid on the nearest stretch of ring 1 (1–3 items, edit distance), the signs of the row under it; hits 5 of 34 (null: groups of signs dealt among words, 20,000×, p 0.85), with a margin of one item 14 (p 0.63). Literally, only `saly` and `saiin` are on the wheel and both fit; a pair by chance roughly 5%, chosen after inspection. **Verdict:** as a rule for the whole column it fails; two points (`saly` → `d`, `saiin` → 172) weak.

### H2 (agent, on top of his three parts): the column turns ring 1 against ring 2

**Procedure:** "word over sign": lay an item of ring 1 over a sign of the row. This makes sense only if rings 1 and 2 are two discs (his block and the two circles from f66r, split `1|2|34` or `1|23|4`). The row repeated four times then gives four positions for each "word over sign" and the second sign of the block decides: `saly` over `d` and `sh` over `d` are two positions a quadrant apart. **Prediction:** both blocks with literal words describe exactly the drawn position (turn 0); the block `saly` shifts by a quadrant between l. 12 and 13. **Check:** cannot be done, the short programs in `main` have only one rotating disc and with the cut `12|34` rings 1 and 2 are one piece (demonstration: `any+thread1+item` writes the same under all 273 settings). **Verdict:** hypothesis, untested; goes into the two-turn wave (section 4).

### H3 (agent): the column is a sequence of instructions, `o` (and 172) is a return to zero

**Procedure:** one instruction per line; `o` = return the disc to the drawn position (beaks on the start line), may stand even by a line without text; the block starts again from zero. **Prediction:** triples end in the seam (4 of 4, not visible in advance); the line after a reset (l. 8, 18, 25) reads ring 3 from `daiin`. **Check** (`zeroalign.py`, monotonic alignment of the first 6 words against 10 items from every start): l. 18 and 25 have start 0 of ring 3 in 1st place of 18, but start 0 leads (rank ≤ 3) also for 12 of 29 other lines, and l. 27 and 31, which begin with `daiin`, have a higher score (2.78 and 3.18 against 2.88 for l. 25). It is the first word `daiin`, not a reset. **Verdict:** "the line after a reset reads from zero" fails; "`o` is an instruction, not a line setting" remains a hypothesis (I cannot explain the empty lines otherwise).

### H4 (agent, on his P-B and the next family): numbered signs and `o` are wheel instructions, `x` goes with them

**Procedure:** a sign that the book does not write (169, 170, 171, 172, `v`) is an instruction at writing time (turn by a click, jump by a quadrant, return to zero, switch ring), which is why the text never contains it; f66r writes it into the column because it is a manual. `x` after 169 / 172 / `o` is the second half of the instruction or a confirmation. **Prediction:** 169 at l. 9, 172 at l. 22, 195 at l. 25 are places where the state of the block changes. **Check:** none; three occurrences cannot be measured. **Verdict:** hypothesis; f66r gives brute force one fixed guide for the assignment sign → operation: `o` = reset (section 4).

### H5 (his question): does a line go from one quadrant? Does it turn by a letter, by a word?

**Check a** (`linequad.py`): pieces of the words of a line (at least 2 letters, cheapest decompositions of the envelope) in the drawn position, the largest share in a 90° sector, against words shuffled among the lines of the page (300×). f66r ring 1 z +1.95, rings 3 and 4 z −0.97; f58r +1.15 / +1.99; f49v +0.94 / −0.12. A line is a hair more concentrated than a shuffled one on every page, which is done by babble (neighbouring words resemble each other), not by the quadrant of f66r. Moreover all lines of f66r aim at the same sector 185–275° (`qokar`, `okal`: `qo` is nowhere else on the wheel) and the lines of one block are no more similar to each other than neighbouring lines across a block boundary (cosine 0.547 against 0.552). **Check b** (`drift.py`): the angle of the pieces from the start line by the order of the word in the line (Spearman, null: words shuffled within the line): f66r ring 1 z −0.79, rings 3 and 4 −1.67 (rather against the direction), f58r +1.00 / +1.94, f49v nothing. **Verdict:** "a line from one quadrant" by this measure fails, "a line goes along the wheel" is not visible in the angles of pieces on f66r. Both only for the drawn position and pieces without a program: with a rotating disc the angles of the pieces of rings 3 and 4 mean nothing, so nothing follows from this for turning by a letter or a word. What follows from f66r: one sign per line = the state changes at least per line; I read it as resynchronisation at the start of each line (like Alberti's index), so a scribe's error dies at the end of the line, which fits his "errors only local".

### H6 (agent): the sign by the line is the turn of a beak, tested in the VM

**Procedure:** the beak of the rotating disc (cut `12|34` or `123|4`, any beak) to the place of the row with the sign of the column, quadrant free. **Check** (`vmcol2.py`): 600 random short programs up to two steps (output item, sign, run, `before`, `after`, `unit`), of 321 live ones: how many words of a line can be written under a setting, the best of the "column" settings minus the expected maximum of an equally large random set; null signs dealt among lines (100×). p ≤ 0.05 for 10 programs (3.1%, 5% expected), differences around 0.01 word. **Verdict:** weak, not no: coverage hardly reacts to the setting (demonstration on l. 12: `any+below+item` 0.11 to 0.22 under all settings, `any+thread3+unit` 0.78 under almost every one), the check with a planted column did not run.

## 3. Errors in the thinking so far

1. **The cracker cannot do what the column most likely describes.** Two literal words of the column describe the relation of ring 1 and ring 2 (`saly` over `d`, `saiin` over 172, `sh` over `d`). With the cut `12|34` (his bet since 10 Oct and the only cut of the cracker where ring 3 turns) this relation is fixed and a "setting" sets nothing from it; `thread1` and `find1` are blind to settings under it. If the column sets anything, it speaks rather for `1|2|34` or `1|23|4` (his three parts), which are only now being built.
2. **The model "sign = absolute setting of the line" has the wrong shape.** I245 (δ = ±(place − place of `y`) + 17k) and my H1 and H6 all take each sign as a position for its line. Two `o` by lines without text contradict this: at least part of the column are instructions (a relative step, a reset), not positions. The axis should be "sign = operation" with `o` = reset, not "sign = place".
3. **A setting cannot be measured by coverage.** Coverage is a property of shape (the README of the short programs already knows that), and yet my H6 and some of the older waves on f66r stand on it; their "nothing" is weak. A setting is recognised only by reading back with a key, where the key is common to the lines (an equal-key reader).
4. **The angle of a piece is not a state.** `qo` stands on the wheel only in `qokar`, so every line with `q` "points" to quadrant 4, however the wheel turns. Every angular measure must take `q` separately (like I242 the jump to `qokar`), otherwise it measures the vocabulary of the page.
5. **Pareidolia on the first word.** I nearly read l. 25 as ring 3 from zero (`ydaiin` ≈ `daiin`, `ot(ch)edy` ≈ `otey`); every line that begins with `daiin` does the same (l. 27, 31). The resemblance of the line by `saly` to ring 3 (`dal 172 daiin aiin`) has the same origin: `dal` and `daiin` are common. Such a resemblance needs a null from lines with the same first word.
6. **`f`/`p` as a source of the quadrant is not used.** The VM keeps `f` and `p` as different signs of different quadrants, but the interpretation of the column did not count on it: `f` by a line excludes quadrants 3 and 4.

## 4. What goes into the pool

I have not scheduled anything. Three proposals, from the cheapest.

**A. Agreement of the f66r column with the setting that the reading chooses (the language does not decide).** Read every program of wave 1 (`scripts/short_programs_w1.json`, 11,498) on f66r once with a free setting **per line** (lines as sections, `reading.page_of` takes them), the key common to the page (an equal-key reader as today). From the chosen settings then, without further computation: how many lines have the chosen row place = place of the column sign + k (mod 17) for the best k, and the same with the column dealt among lines (thousands of nulls for free), for `f`/`p` also the half of the wheel. The true program and the true interpretation of the column give agreement above null without anything being read in Latin; it is the second independent measure next to V. Cost: estimate one reading of f66r (319 tokens) ~70 to 110 s, that is ~250 to 350 core-hours for the whole of wave 1. Before the pool a practical test: a plant encrypted with a planted column (shift k, reset at `o`) must show the agreement. Missing: verify reading per line instead of per paragraph on a round trip. **Refinement in the evening (section 5):** the round trip per line works (plant 20 of 32 settings back), but the agreement with the column has little power (p ~0.01 even in the favourable case) and a per-line setting makes sense only for a program where the tables really differ between places (up to two steps at most 38 of 68 places). The cost changed to 1,563 programs up to two steps with fixed cuts, ~50 to 75 s with a quick equal-key reader, ~25 to 30 core-hours.

**B. Two-turn wave tied to f66r** (once the two-turn agent delivers `two_turns.py` into `blind_v2`). Splits `1|2|34` and `1|23|4`, the turn of ring 1 against 2 as the second register; for l. 12–13 and 25–26 fixed zero (H2), for l. 13 also a shift by a quadrant. As a restriction it is cheap: it narrows the second register from 68 to 1 to 2 values on four lines. The size is derived from the cost of their wave, it adds nothing by itself.

**C. Signs as instructions (the next family on the table) with a guide from f66r.** Assignment {169, 170, 171, 172, `v`} → operations {click +1, click −1, next quadrant, previous quadrant, switch output ring, reset}: 6⁵ = 7,776 assignments; when `o` = reset is taken from f66r and 172 ≡ the other side of the seam (also reset), 6⁴ = 1,296 remain over each program. On f66r additionally read the column as a sequence of the same operations (H3, H4) and ask whether a program with planted operations reads f66r better than with a shuffled column.

## 5. Continuation, 4 Nov evening: the column as a sequence of operations (H3, H4) by reading back

After the write-up above (on the controller's instruction: keep playing with H3/H4, I may `try`, not to touch `steps.py`, `geometry_vm` and the two turns).

**Test without a rule** (`colops.py`). The lines of f66r as sections of the equal-key reader: each line gets its own setting, the key (a swap place → letter) is common to the page, `exact` decides as in the waves. From the chosen settings it is computed, nothing is read in Latin:
- `rel`: pairs of lines with the same column sign (not `o`) where the shift of the beak from the previous line is the same (mod 68; across an empty line `o` the shift is not counted);
- `o`: pairs of lines with the sign `o` (l. 2, 7, 29) with the same setting (a reset to the same position);
- `abs` alongside: pairs with the same sign and the same place of the row mod 17 (the form of H1 and I245, absolute position).
Null: column signs dealt among the 32 lines of text (empty lines `o` stay), 2,000×, the same chosen settings. The rule which sign makes which shift is not guessed: it is enough that the same sign does the same thing each time.

**Check:** a plant from Latin written by a program per line of f66r, the setting driven by the column (`o` = default position p0, an empty line `o` too; every other sign = one fixed shift, different for different signs, drawn so that each line loses at most 0.2 letters); against that a plant with a random setting per line. The gate program (`q1+next2+thread4+item`) has only 13 valid places of 68 in the family of settings and the shifts do not fit into them, so the check runs on programs with all 68 places valid and the output on a rotating ring (`q4+thread3+opposite+item` …).

**Prediction (written before the numbers):** on the plant driven by the column `rel` + `o` high above null (p < 0.01), on the random plant around null. On f66r: if the column were a sequence of operations and the program were close to the true one, I expect for a few programs `rel` + `o` above null and `abs` not; but I rather expect nothing, because programs up to two steps are probably not the true program and a reading with a free key on 32 short sections chooses the setting with little certainty. A result of "nothing" without a passed check will be weak.

**Check, what came out** (one draw, seed 1, plant of 32 lines in the shape of f66r, null 2,000 deals):
- **First my error:** the first check (`q4+thread3+opposite+item`) drew a family of settings in which a disc turns that the program does not use (the true table was identical for 71 of 273 settings). The equal-key reader then "did not hit" even one setting (0 of 32), but there was nothing to hit. The plant now takes only the family where the tables differ between valid places (at least 90%). For programs without `find` at most 38 places of 68 meet this (`q1+below+bench2+item`, `12|34`, beak `v` of ring 3); with all 68 valid and different there is no program up to two steps.
- **Plant driven by the column**, `q1+below+bench2+item`: true settings `rel` 18 (null 0.93), `o` 3 (0.09), `abs` 3 (2.36, nothing, as it should be). Read: correct 20 of 32 lines, `rel` 2 (null 0.15, p 0.009), `o` 0, `rel+o` 2 (0.20, p 0.015).
- **Plant with a random setting per line**: read correctly 21 of 32, `rel+o` 0 (p 1.0).
- **What it means:** the measure recognises a true column and not a false one, but the power is small. A shift is correct only when both neighbouring lines come out, so of 21 true pairs 2 remain, and the three resets `o` are all lost. Even in the favourable case (the program the plant was written with and a clean reading) it is p ~0.01; with scribe errors, a foreign program or cuts it will be less. The check passed only on the edge.

**Checks on the pool** (`try` `…_af757a`, draws 1 to 3, two programs; draw 3 with the column did not find shifts under which every line would stay valid):
- **Plant driven by the column, 4 of 4 recognised:** `q1+below+bench2+item` `rel+o` p 0.015 and 0.0015 (back 20 and 19 of 32 settings); with a fixed cut `q1+below+bench2+unit` p 0.0005 and 0.0005 (back 29 and 32 of 32, in draw 2 the whole column returned: `rel` 18, `o` 3).
- **Random plant, 0 of 6 falsely:** p 1.0 in all.
- `abs` (same sign → same place) never pops up on a plant driven by shifts, as it should.
- **Check passed.** With a cut the measure is strong, because a cut reads more words and the equal-key reader then hits almost all settings.

**f66r, sample of 121 programs** (`try` `…_7f3c6c` and `…_d3b47b`, parts 0 and 13 of 26 of the list of 1,563 programs up to two steps with output item, sign and five fixed cuts; quick equal-key reader; his reading from paper):
- **They read little:** median 0.18 words, at most 0.59. No program reads f66r so that it would count as a reading.
- **`rel+o` (column as operations):** p ≤ 0.05 for 4 of 121 (3.3%, 5% expected), p ≤ 0.01 for 3. Those three are one and the same reading under three names (`q1+prev2+find4+before`, `q4+find4+find4+before`, `q4+thread3+find4+unitbefore`, V −8,971, 0.19 words), that is, one reading, not three. There are 8 programs reading at least half of the words and none has p ≤ 0.05.
- **`abs` (same sign → same place, the form of H1 and I245):** p ≤ 0.05 for 8 of 121, p ≤ 0.01 for 4. The same reading has `abs` 10 against null 3.9 (p 0.004): **all four lines with the sign `d` (l. 6, 12, 18, 32) got the same setting (beak at place 37) and three of the four lines with `f` (8, 16, 20) another common one (18).** Setting 37, however, has 6 lines of 32 and each line reads 1 to 4 words of 8 to 11. The probability that four `d` fall on the same six is 15 to 35,960 (0.04%), but it is the best of 16 signs and ~40 different readings, chosen after inspection: after correction about a quarter.
- **Stability, fails.** The same reading by the full equal-key reader (not the quick one), draws 2 and 3: the same V −8,971 but different settings (`d` lines 38, 19, 38, 38; `abs` p 0.28, `rel+o` p 0.21). A line that reads 1 to 4 words has a tie between settings and the equal-key reader chooses one of the equivalent ones. The agreement of the `d` lines was a tie, not the column.

**Verdict of section 5:**
- **The measure of the agreement of the column with a per-line setting works.** The check passed (with a cut 2 of 2 plants with p 0.0005, random 0 of 6).
- **On f66r in a sample of 121 programs up to two steps nothing above chance.** The only candidate fell apart on a tie.
- **Weak, not no:** programs read f66r at 18% (median). The setting of a line that reads almost nothing is not a setting, so the measure is strong only for a program that reads the page. H3 and H4 remain hypotheses; this way they will be tested only by a program that really reads f66r.

**What from it into the pool (refines A in section 4):**
- The measure is done and cheap, it goes as **an extra column to any wave on f66r**, not as a wave of its own. From the record the per-line setting is enough. Lines as sections change the reading only in that the setting is chosen per line, not per paragraph.
- **A separate wave of all 1,563 programs** (~25 to 30 core-hours) would by the sample give the same as the sample: programs that do not read f66r. I do not recommend it until there is a program that reads at least half of f66r.
- **Exclude or weight lines with a small reading:** count the setting of a line only when the line reads at least 3 words, and take ties (several settings with the same value) as "undetermined". Otherwise the measure catches ties, as in the candidate above.

## 6. H2 on two turns (4 Nov late evening)

The two turns are in `main` (`two_turns.py`, I276). Variant `1|2|34q`: pair 1 = ring 1 against the row only 0 or ± a quadrant, pair 2 = inner disc, 204 beaks.

**Test** (`~/.cache/kolo_pouziti_save/h2_quarter.py`, local, without a check):
- **Programs:** 634 programs up to two steps over another ring whose book depends on pair 1 (`two_turns.angles_of` = `pair 1` or `two`).
- **Measure:** for each line of f66r the coverage (how many words can be written) with pair 1 = 0 minus the best with a quadrant, always with the best pair 2. Statistic: the mean over the lines of the blocks `saly` and `saiin` (12, 13, 25, 26) minus the mean over the other lines.
- **Null:** random quadruples of lines (5,000).
- **Prediction before the run:** under H2 more than 5% of programs with p ≤ 0.05.

**What came out:** p ≤ 0.05 for 28 of 634 (4.4%), p ≤ 0.01 for none. Even the best programs do not give the lines `saly`/`saiin` zero consistently (`[-0.11; 0; -0.11; 0]`); the excess is carried by the other lines, which prefer a quadrant. **Weak:** coverage is a coarse measure and the programs do not read f66r (median 18% of words, section 5). Reading back with a key under `1|2|34q` awaits the deploy of the prefix `short_programs_tworot:` (controller, after wave e/i).

**Reading back, 5 Nov** (`scripts/analysis/f66r/h2_tworot.py`, output `data/results/2026-11-05_h2_tworot/`):
- **Setting:** f66r per lines under `1|2|34q`, 24 programs with the highest coverage, lines below 3 read words undetermined.
- **Check passed:** plant H2 4 of 4, p 0.0002; pair 1 drawn at random nothing.
- **f66r:** H2 nothing. The best program 2 of 4 (p 0.046), but one such p out of 24 is expected by chance.
- **Null with the same freedom:** a program that reads f66r at 53% reads equally a text with units scattered within words (0.52 to 0.55). Those 53% are thus more tables, not a reading. Words on their own lines give 0.05 more than dealt among lines, which is babble.
- **Verdict:** H2 weak, nothing.

## 7. Two sharp traces of the wheel rules (5 Nov)

The rules probe (I278) sees nothing above null with the same freedom. Hence two narrow predictions, each with a plant written by the same machine with the rule and without (`data/results/2026-11-05_rules_fingerprints/`):

1. **Doubled words when turning by a quadrant per word** (his anti-letters). f58r has 0.6% identical neighbouring words (2 of ~330). Plants with and without the rule jump between 0 and 5.7% depending on the draw. Indistinguishable.
2. **Tails of `q`-words at the jump under `qokar`** should be less varied than the tails of other words. On f58r there are 28 `q`-words, entropy ratio 0.91 / 0.83. A plant with the jump gives 0.75 to 0.99, a plant with only a cut-off prefix 0.79 to 1.12, so they overlap. The check failed; moreover an entropy from 28 occurrences is shifted downwards.

**Verdict:** on a single page both traces are below resolution, "no" does not follow from this.

**By pages of hand 2** (44 pages; on the controller's instruction): the check failed because the prediction was wrong, not because of low power. A jump under `qokar` is a fixed swap, so it does not narrow the tails (the plant with the jump came out rather more varied). In the manuscript the tails after `qok` are nearly the same as the tails after `ok` for words without `q` (−0.1 / −0.2 bit per page): `q` looks like a prefix on an ordinary ok-word.

Scripts: `addr.py`, `linequad.py`, `drift.py`, `zeroalign.py`, `vmcol2.py`, `salydemo.py`, `colops.py` (modes `plant`, `controls`, `batch`, `page`; on the pool as `try_colops.py`) in `/tmp/kolo_pouziti.oqFD/`; `try` outputs in `data/try/try_try-colops_20261104T19400*` (temporary, tmpfs); listings likewise. If any of it is to become a measurement, it belongs in `scripts/analysis/f66r/` with registration and a check.
