# Envelope: the token as the outer layer

Conversation of the night of 1 Nov 2026. The concept, how decryption works today, how it could work in reverse, and what is being built for it. Words and items in the wheel alphabet. Nothing here is measured; where there is a number, it is a count on the wheel or in ZL.

![The wheel of f57v with the reading written over every item](../images/teorie/f57v_kolo_sken_s_prepisem.jpg)

*The wheel of f57v with the project's reading written over every item: four rings of writing around a centre. The second ring from the outside is the row of seventeen signs repeated four times; the other rings carry words and single signs.*

## The concept

> !! (RemoteFox, 1 Nov 2026) "If we take the text as ciphertext, then the tokens that make it up are the envelope of the cleartext -> Latin goes in, some operations, something from the wheel that forms the envelope. Outer layer."

The token of the manuscript is the outer layer: Latin goes in, passes through a procedure with the wheel and a word crawls out. The task is to take the token apart into what comes from the wheel (the wrapping) and what carries the plaintext (the payload).

## How decryption works today (VM, floor 1)

`scripts/wheel_vm.py`, `scripts/wheel_vm.c` (`vm_score`, `vm_decode`), `scripts/box/wheel/readback.py`.

- **Inputs:** the words of the page in the canon (his reading where it exists, elsewhere ZL); a program (the scribe's manual procedure with the wheel: `find`, `step`, `emit`, `mark`); a view of the wheel (ring, piece, shape of the line); the search is for the start of the alphabet on the row (17), the beak of every line (68) and the count in the mark at the end of the word; the language is a bigram of Latin folded into the 17 classes of the row.
- **Pairing a word with the wheel:** nothing is cut up beforehand. For every state of the cursor (beak, ring, node, counter) and each of the 17 classes, the block `letter` is run once: `find` finds the place of the letter on the row and the ray from the beak, `emit` takes the piece that this line cuts on the ring. The forward algorithm then sums over all divisions of the word into sections, every section must be a piece that the wheel yields for that letter in that state; one section per letter, a mark at the end (`a + c × i + n` or a run of `e`). Before every unit of a piece "foreign" units may stand (scribe's error, share ~0.1). Viterbi returns the letters.
- **It is analysis-by-synthesis:** a program and settings are guessed, the wheel is run forward and what fits is compared. The wheel itself does not say where a piece of a word comes from; only an assumption about the program decides it.

**Where the envelope is missing in this:** every unit of a token must belong to a piece of some letter, to a mark at the end, or be a scribe's error. A wrapping elsewhere than at the end of the word (the start `ot-`/`ok-`, the frame `o…od`, `dy` and `m` at the end of a line) the reading either stuffs into a false letter or pays for it as an error (about 3.3 bits per unit). The check with a planted text does not see this, because the plant is written by the same program without an extra envelope.

## In reverse: first a decomposition into pieces of the wheel

> !! (RemoteFox) "If we accept that when you encrypt you simply put the Latin onto a 2/4 circle on the wheel, then it is clear, right? You do some operations, something somehow. Here you copy `daiin`, maybe now and then you copy just one letter when the algorithm tells you to. Clear. But how do you do it the other way round?"

The inverse path (Claude's proposal, RemoteFox agrees): without Latin and without a program, decompose every token into pieces that physically stand on the wheel (items, pieces before and after a cut, standalone signs), and for each piece where it stands (ring, place, angle). A bundle of positions per word arises; that is the envelope. The letter of the plaintext is only a function of the position, the program just says how to get from the position of a piece to a place on the row. The search for the key then runs over positions, not over letters.

![The word qokeeody of f66r as two pieces of the wheel](../images/clanky/pieces_of_word.jpg)

*The inverse path on the one worked example (I290): the word `qokeeody` of f66r taken apart into two pieces that physically stand on the wheel, the start of `qokar` on ring 1 and the end of `oteeody` on ring 4. The envelope of the word is this pair of places, not its letters.*

- The decomposition is fixed and is computed once; it is independent of the program.
- What is not on the wheel even with a cut is visible at once: an error, or a wrapping from an operation.
- Ambiguity remains (homophones are built into the wheel, `daiin` stands on the wheel several times); a narrow bundle is made only by the state of the wheel.
- **How many pieces:** "fewest pieces" is only one choice (a scribe who copies the whole item where possible), not a rule. The bundle keeps all decompositions and the count of copies and cuts is only a weight (the cost for a human). Without it, with arbitrary cuts almost anything could be composed from the wheel; the row has every sign four times.

Close to this is the wheel atlas of 26 Oct (I197, I198, [experiments v2](remotefox_analyza_kola_pokusy_v2.md#wheel-atlas-and-two-rules-over-it-i197-i198)): from where on the wheel to take the pieces of the words of f66r and of the 200 most frequent words. The envelope catalog builds on it.

## Family `a`: counter, or cut

`daiin` has three readings on the wheel: the whole item (ring 3, places 0 and 26), `d` + `aiin` (`aiin` on ring 3 right next to it, place 27, and on ring 4, place 5), or `d` + the sign of the family `a` with count two (mark `a + c × i + n`).

![daiin and aiin on rings 3 and 4, straightened from the scan](../images/clanky/daiin_readings.jpg)

*`daiin` on the wheel, straightened from the scan: as a whole item of ring 3, and `aiin` standing alone right after the second `daiin` of ring 3 and among the single signs of ring 4. The third reading, `d` plus one sign of the family `a` with a count, needs nothing more from the wheel.*

`ain` is not on the wheel, only `aiin` is there; the book, however, writes `dain`, `rain` and `ain`. Counts in ZL and which forms stand on the wheel as a whole item (computed by the catalog generator):

```{obalka}
tabulka = ["rodina_a", "znaky_a"]
```

> !! (RemoteFox) "Either it is a counter / flag, or the wheel somehow cut it off weirdly." On `aiiin`: "it would come out of a cut such that only `i` is cut several times." And on the rule "the family `a` is one sign": "it can surely be a cut, that rule arose before I found out that there is e.g. `il`. That has to come from somewhere."

A standalone `i` is not on the wheel (only inside `aiin`, `daiir`, `saiin`, `opaiin`, `chedaiin`), so `il` needs a cut. A counter explains the series `ain` / `aiin` / `aiiin` by one mechanism, a cut with more cuts does too, only at a higher cost. The catalog holds both: the family `a` is one sign, a cut inside it is allowed and marked.

## Decisions (1 Nov)

- **Pages:** f49v, f58r, f85r1 in his reading, text lines of f66r from paper (without the column of signs).
- **Cut of the family `a`:** yes, marked.
- **Alternatives of the reading** (`{r|s}` and others from his notation): expand, every variant has its own decompositions.
- **Discs:** no grouping of rings is baked in. RemoteFox: "we only tried that cut on two wheels, but there can be three." Every ring keeps its own places (differences inside a disc independent of the turn), the angle in the drawn position is only an aid; how many discs there are and what offsets they have is a search parameter.
- **Format:** TSV as the source (line, word, variant, decomposition, piece, ring, place, item, cut, angle, quadrant, costs) and a readable file per page: lines of the manuscript separated by an empty line, under the word all decompositions, pieces with more signs with their position beside them, standalone signs in a legend at the top.
- **Where:** a box in `scripts/box/` prepared for analyses.

## What next

> !! (RemoteFox) "It will be something… obvious. Like it will not be a completely crazy combination. We have to take into account that people used it."

The rules are therefore sought from the cheapest for a human (few copies, few cuts, one movement that repeats), not as the best fit over arbitrary combinations.

1. **Rules of decomposition:** in the catalog look for what words are really decomposed by, one explanation of the movements that fits everywhere. RemoteFox: "rotations of the wheels are fucky in this"; hence positions in ring coordinates and offsets of the discs as unknowns.
2. **VM2:** the catalog as another input mode ("this should be another input mode"). The VM would get a precomputed bundle of positions instead of generating pieces forward; an intervention in `wheel_vm.c`, a plan, not a task.

## Catalog (1 Nov)

The box `scripts/box/wheel/envelope.py` (`decompose(word)`, `catalog(page)`), the generator `scripts/analysis/kolo/envelope_catalog.py`, results in `data/results/2026-11-01_envelope_catalog/`: a readable file per page (`f49v_envelope.txt`, `f58r_envelope.txt`, `f85r1_envelope.txt`, `f66r_envelope.txt`), TSV of decompositions and places. The numbers below come from the data; after a change of the rules they recompute themselves.

```{obalka}
tabulka = ["stranky", "kusy", "nerozlozena", "q", "nejvic"]
```

- **With cuts every word is decomposed.** So the information is not in whether a word can be composed, but in the cost (count of pieces, cuts, cuts of the family `a`) and in which places repeat.
- `q` is on the wheel, once, in `qokar` (ring 1, place 39, 222°); words with `q` go through a cut.
- The wheel atlas (I197, I198) had the family `a` as one indivisible sign, relations in the drawn position of the wheel and only the cheapest decompositions. Both its rules came out "no"; the catalog does not have these limits.
- `sh` and `ch` are signs of the wheel (RemoteFox 1 Nov: they are on the wheel, we will not deal with them). Only the benches with a gallows, which are not on the wheel, need to be explained.

```{obalka}
tabulka = ["mody", "prstenec2"]
```

### Example: line f66r.56 in all decompositions

```{obalka}
tabulka = "radek"
lokus = "f66r.56"
```

### Bench with a gallows: opener, or ligature (I250)

> !! (RemoteFox) "The c/e is also weird on the wheel. I think it could somehow be relevant to the bench. It really looks like the start of a bench." On ring 2: "I think wheel 2 is the input, but of course I am not sure about it."

Two explanations of why the benches with a sign inside are not on the wheel: (1) **opener**, `c` from place 16 of the row (on the band of quadrant 1 at 34° an open `c` with a stroke; without ring 2 only ring 4, place 8) and a gallows from anywhere; (2) **ligature**, the gallows stands on the wheel right before `ch`/`ee` (`okees`, `okeeod`, `lkeeol`, `oteeody`, `tchor`, `pchchy`, `ofchey`) and in the manuscript they are written over each other.

```{obalka}
tabulka = "lavice"
```

**Result:** ligature on four pages **no**: the bench does not continue into the letters that stand on the wheel around the ligature more than chance; check passed (planted ligature seen 38 and 39 of 40). Opener **undecided**: against a dealt wheel it cannot be recognized even when planted (the gallows on the wheel continue into the most frequent letters); the manuscript of the book goes against the bench continuing with the rest of the item from the gallows. Ring 2 as the output does not change the verdicts. **Limits:** a bare ligature and a lone gallows the letters do not recognize at all; against the wheel the test has a ceiling (9 ligatures). Numbers: [result](../data/results/2026-11-01_bench_ligature_opener/README.md), FAKTA I250.
