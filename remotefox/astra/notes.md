# Astra and the 17 inputs of the wheel on f57v

This is Astra’s working journal for 13–14 December 2026. See the [results guide](README.md) for a shorter overview.

**13 December, initial finding.** **Offset 52 is a candidate for further tests. We have no readable plaintext yet.** The calculations use the local transcription and wheel measurements at ff89720e. [Experiments and reproduction](../../data/results/2026-12-13_astra/README.md).

## What narrows down the offset?

I tested whether a Latin letter determines how far to move around the circumference. Each of the 17 letters allows four moves spaced 17 positions apart. In this test the reader can freely choose disc 3 or 4 before every move.

I searched the text without spaces for three short strings. `oee` occurs on 87 pages, `nchc` on 80 and `yram` on 13. I allowed a partial cut at either end of each string. Then I added line f86v3.3, which begins `taiin ytaiin ytaiin ytaiin`.

| Required outputs | Possible offsets out of 68 |
|---|---|
| All three short strings, each separately | 2, 28, 36, 39, 48, 52, 59 |
| Also three consecutive ytaiin, allowing different inputs | 2, 28, 48, 52, 59 |
| Instead, two consecutive ytaiin with identical inputs | 52, 59 |
| Three consecutive ytaiin with identical inputs | **52** |

When the inputs have to match, I require complete moves at the boundaries between repetitions. The machine may change the physical copy of an input. Both ways of cutting UNIT items give the same result. I picked the examples after seeing the results, so they provide no independent confirmation. Identical inputs for identical outputs are an assumption.

## How to replay it

Call the pointers of discs 3, 4 and 1 a, b and l. They start at zero. All positions are modulo 68.

1. Choose a move d from 0 to 67. The input is d modulo 17. The spoke points to p = l − 52 + d.
2. Read the beginning of the item at p − l on disc 1. Append the end of the item at p − a or p − b on the chosen disc. If the outer cut is empty, take the beginning from the inner disc. The move as a whole must write something.
3. Move the chosen inner pointer to p and the outer pointer to p + 52. Leave the other inner pointer in place.

For a concrete replay I restricted disc selection. In the first and fourth quarters of the move range, disc 4 takes inputs 4 through 12 inclusive and disc 3 takes the rest. In the middle two quarters the roles reverse. Among 2,392 qualifying settings in the family tested, this rule has the fewest disc changes around the circumference. Both cutting methods yielded the same rule.

| Output | Moves | Inputs | Cuts |
|---|---|---|---|
| qokeedy | 37 17 11 11 18 30 | 3 0 11 11 1 13 | qo k e e d y |
| qokedy | 37 17 11 47 | 3 0 11 13 | qo k e dy |
| qokeey | 37 17 11 11 30 | 3 0 11 11 13 | qo k e e y |

This reproduces three fragments from zero, f108v.40, f75r.38 and f77r.42. The last requires reading `s.aiin` in one move. All nine occurrences of qokeedy share the same moves. We still need a rule for choosing one of the four copies of each input.

## Checking the rest of the manuscript

Of 3,768 continuous fragments at least 20 characters long, 792 can be replayed under the symmetric rule with run completion. Shuffling words within fragments yielded a mean of 802.6 over 19 trials. Word order therefore offers no support for this choice of discs.

Free disc selection admits 1,226 fragments. Combining the same cuts freely without geometry admits only four more. Even then `ain` cannot be assembled, and 1,072 fragments contain it. We need to distinguish missing writing operations from possible individual reading errors.

On f77v.7 the source has `qy,r{oh}r.ycheedy`. The canonical reading converts isolated h to e. This produces an internal `oeryche` that offset 52 cannot handle even with free disc choice and both ends unconstrained. On f17r.4 the text reads `opydg`, canonically `opydm`. The last sign is close to blue pigment in the scan. I located both passages in the images. The precise readings remain open. Of 2,392 settings, 544 admit the first string, 1,812 the second and none both. Each string occurs only once in the transcription.

## Latin

Assuming different inputs for qokeedy and qokeey, a joint dictionary reading of three fragments gave `mirrha / mira / mirra`. In each of 3,070 distinct readings, the local Latin corpus attests at most one of the 14 adjacent pairs of unlike words. At the start of f86v3.3 all 2,226 partial alphabets give either `aos` or `aen` for ytaiin. Neither appears in the dictionary used. A match for the word for myrrh alone cannot establish the key.

## What if the transcription is wrong?

I allowed one insertion, deletion or substitution in the canonical EVA string. This estimates sensitivity to mechanical edits. Choosing the correct reading from an image is a separate task. A transcription character may represent only part of a glyph.

| Model | Exact | One edit | At least two edits |
|---|---:|---:|---:|
| Cuts without geometry | 1,230 | 1,135 | 1,403 |
| Either inner disc at 52 | 1,226 | 1,135 | 1,407 |
| Symmetric rule at 52 | 792 | 943 | 2,033 |

All four specific fragments that required free assembly of the cuts can be replayed at offset 52 after one edit. On f77v.7, restricting edits to canonical `roer` admits 51 of 176 variants. Choosing among them by how well the machine performs would be circular.

On f86v3.3 one edit in the first four groups allows 611 input combinations. Requiring identical inputs for the three repetitions still leaves just one possibility for ytaiin. This also holds if the first taiin is dropped entirely. That weighs more heavily against the myrrh hypothesis than the failure on the rare `roer` alone.

## Correction after comparing transcriptions

**The original conflict between f77v.7 and f17r.4 depends on the transcription.** The [comparison for f77v.7](https://simoneresearch.com/research/voynich/explorer/f77v/) shows `rchr` in IT2a and RF1b where the other reading has `rohr`. Canonical `roer` and `rchr` differ in two characters, so the one-edit test missed this attested variant entirely. Replacing just this group allows 234 settings to read the entire fragment on f77v.7. Of these, 212 also handle the first continuous fragment of f17r.4. Eight more fragments leave three settings. Applying the second IT2a change on f77v.7 leads to the same three.

All three use offset 52 without run completion. The pairs (quarter mask, input table) are (2, 35272), (10, 3272) and (10, 3528). The original symmetric rule fails here. An attempt to use one Latin alphabet for f108v.40, f75r.38, f77r.42 and f86v3.3 failed even with these three rules. On [f86v3.3](https://simoneresearch.com/research/voynich/explorer/f86v3/) the transcriptions agree on the three ytaiin.

## Common inputs across the manuscript

Of 2,231 repeated groups, 35 have the same unique input across all three settings when I include only occurrences whose immediate context can also be replayed. For 19 groups there are at least ten such occurrences in each setting. I allow different starting positions at different locations. Many matches survive replacing the neighbours with others from the same page.

For example, table 3528 admits a single common input for `choty`, namely 1 7 14 13. Six of 23 readable contexts require moves 35 7 31 30, seven require 35 41 31 30 and ten allow both. Switching physical copies makes a difference in this model.

On [f104r.17](https://simoneresearch.com/research/voynich/explorer/f104r/) all three transcriptions have `qotey qokar chedy`. Even when I exclude f104r and f86v3 from input selection, the machine gets only as far as `ch`. One move across two empty slots resolves this.

| Output | Moves |
|---|---|
| qo t e y | 37 31 11 30 |
| empty move | 24 |
| qok a r | 38 23 1 |
| ch e d y | 35 26 13 17 |

Starting at (0,52,52), the state after qotey is (0,41,25). Move 24 reads slot 40 on disc 1 and slot 65 on disc 3. Both are empty. The state changes to (65,41,49). This middle passage can be replayed identically with all three settings. I also replayed the entire line in each case from a reachable position, allowing free inputs for the remaining text. From zero, the first group fails.

Of 52 problematic windows in table 3528, a single empty move repairs 39, but move 24 specifically repairs only five. We cannot yet predict when or where the wheel should move without writing. This establishes a mechanical possibility. It gives no proof of a reading.

## Could benched gallows record an empty move?

There is no benched gallows at the proposed move 24 on f104r.17. I separately tested whether a scribe might elsewhere mark a move with both normal cuts empty by writing ckh, cth, cph or cfh. There are 2,012 such signs in 1,576 continuous fragments. With table 3528, 777 fragments pass if the mark simply separates two moves without changing the position. Any genuinely empty move gives 792, mandatory move 24 only 322. Choosing the move on one half of the pages and evaluating on the other gave 725 fragments with one common move and 727 with four different moves according to gallows shape. Across the three tables the differences between the two rules were +3, +2 and −3 fragments. There is no consistent gain so far. The test leaves open a rule that also depends on the wheel position.

### Disc and direction

I also tried assigning each of the four benched gallows a combination of disc and direction. The wheel moves to the first position where both cuts are empty. I tried all 24 assignments from both the pointer and the last spoke, with the original disc selection or with the mark taking precedence. On the other half of the pages none of the twelve variants beat a simple boundary mark without movement. The closest fell short by seven fragments. After shuffling shapes within each page and repeating the search, 640 of 999 controls achieved at least as good a difference.

## Astra, 13 December 2026. Two identical letters in a row?

On [f79r.3](https://simoneresearch.com/research/voynich/explorer/f79r/) and [f83r.5](https://simoneresearch.com/research/voynich/explorer/f83r/) removing spaces gives exactly qokeeyrchedy. ZL3b, IT2a and RF1b agree. These are two occurrences in the manuscript. The transcriptions are related.

I tried every reachable starting position. The fragment may begin and end inside a move. Tables 3272, 3528 and 35272 yielded 11, 9 and 221 paths. Each has to write **r with move 1 followed immediately by ch with move 35**. Both are input 1 modulo 17. Under a simple mapping to letters, the plaintext here would have the same letter twice. A space might separate them.

For both moves all four alternatives 1, 18, 35, 52 are usable each time. In both cases disc 3 moved last. In the first two tables the relative positions before these moves are (56,52) and (55,52). The third also allows (58,52) and (57,52). This rules out a fixed order of copies as well as two orders selected by the last disc moved. The exact distance between discs or a rule for doubled inputs is worth trying.

**Caveat.** The full joined fragments f79r.3 and f83r.5 fail even with free choice of copies. The finding is local and specific to this model. The string rch alone does not force the pair. Even the similar qokeeyrchey has another option. The pair is also mandatory in skeeyrcheky on f84r.43.

### A loop on f113v.5

I checked the scan and the [parallel transcriptions](https://simoneresearch.com/research/voynich/explorer/f113v/). ZL3b and RF1b have qokeey.rcheey, while IT2a reads qokeey.rchchy. For the first reading 3272 and 3528 each have exactly one path even with free edges, and 35272 has 92. This particular path works in all three.

```text
output  qo   k   e   e   y   r  ch   e   e   y
move    37  17  11  11  12   1  35  31  11  30
input    3   0  11  11  12   1   1  14  11  13
```

From absolute position (0,4,56) I reach (60,64,48). Everything has rotated by −8, restoring the relative positions of the discs. In simulation the absolute positions also return after seventeen repetitions. The complete ZL line passes all three tables and keeps the pair. Replacing only rcheey with rchchy releases that constraint in the third table. The full IT2a variant fails.

Splitting the input 5+5 gives twelve pairs in the Latin17 dictionary. Each contains a word attested at most twice. Even after trying all nine possible splits I found no matching pair among 558,996 adjacent pairs in the corpus. Input 3 0 11 11 12 for qokeey passes in the first two tables even on the whole of f77r.42 with a free start and no constraints on the other words. In the stricter earlier six-group test with a zero start, fixed boundaries and identical inputs for repeated forms, it fails in all tables. I have no Latin reading.

### How I found it

After controlling for the last sign, the preceding group helped select the copy no more than a shuffled continuation did. But the text contains another pattern. Matching the two preceding transcription characters on the same page, q follows sheol in 16 of 33 occurrences and cheol in 1 of 29. Restricting this to complete groups gives 12/20 and 1/17. The scans show paiin.sheol.qokain on f80r.18 and daiin.cheol.kain on f80r.52. Requiring the entire remainder to match after stripping qo leaves this as the only contrasting pair. I picked the example after inspecting the data.

For offsets 15 and 52, both UNIT variants and any predetermined disc choice per copy, a move writing q has at least one usable alternative for the same input beginning with s, p or r. The sign q never occurs internally in a move's output. Under uniform choice among usable copies, q after a given fragment should be no more likely than s, p and r combined. After edy I see 1,493 q against 385 such alternatives. Even adding all 271 fragment endings to the alternatives gives 1,493 against 656. This statistical objection to random choice depends on fragment selection and transcription. I then tried fixed orders and found the forced switch from 1 to 35.

Reproduction instructions and full tables are in [FORECAST.md](../../data/results/2026-12-13_astra/2026-12-13_delta/FORECAST.md).

## A sign at the start of a line, a shared d and the number of i strokes

RemoteFox suggested that a setup sign at the beginning of a line might coincide with the first sign of the word. Thus p + daiin gives pdaiin and d + daiin gives just daiin. The scans of f66r.50 and f86v5.7 do show a raised p with daiin at a paragraph start. ZL paragraph text contains no ddaiin. But at the start of f102r1.16 ddor is visible. Doubled signs are rare internally too.

| ZL form | Line starts including paragraph starts | Elsewhere |
|---|---:|---:|
| ain | 0 | 108 |
| aiin | 0 | 459 |
| aiiin | 0 | 45 |
| dain | 49 | 162 |
| daiin | 158 | 659 |
| daiiin | 2 | 18 |

The wheel has aiin on ring 1 and the full daiin twice on ring 3. Reading cuts can give daiin whole or as d + aiin. From zero all three tables produce it on move 16 or 46 by combining d + aiin. In tables 3528 and 35272 move 42 writes d alone and the next move 13 writes the full daiin. A shared d would conceal the distinction.

With a fixed zero start I let the machine continue to the end of the first continuous fragment after either option. The canonical reading adds one start from daiir on f85r1.21, bringing the total to 159. For 3528, 34 pass both ways, three only literally, none only after merging d, and 122 neither way. For 35272 merging alone gains two and loses two. There is no consistent advantage so far. Another possibility is a setup sign that directly determines the pointer position. The next sign discriminates weakly. The interval for initial daiin includes zero.

### I would keep the i count for now

On f8v.6 there is daiin.cthan before the drawing and dain.ar after it. I compared forms on the same page with matching material before ain or aiin. With a reliable gap and both ends of each continuous fragment excluded, a follows the shorter form in 43/553 cases and the longer in 20/686. The shorter form leads on 25 pages and the longer on three. Excluding continuations beginning with ai leaves 33/543 against 18/682. Ignoring gaps entirely and matching the two preceding letters gives 66/909 against 48/1053. I chose a after inspecting the data. There are far fewer cases with two versus three i strokes and I see no comparable distinction there. This is a contextual association. The meaning of the stroke count remains unknown.

### Correction to the previous pair

ZL already has a space in qokeey.rcheey on f113v.5. The careful layer separates r from cheey in all five rcheey and r from chedy in all ten rchedy. All five rcheey are internal to lines. If r is a mark external to the input text, the inference of two identical Latin letters falls away. A wheel move writing r without consuming an input gives a different set of inputs for the rest of the pair than omitting r entirely. We need to distinguish those possibilities.

My idea of a mandatory half-turn on a doubled input already runs into moves 11, 11 in the loop above. With this condition neither qokeeyrchedy nor qokeeyrcheey passes in tables 3272 and 3528. Table 35272 retains 49 and 21 paths with free outer edges. This assumes one input consumed per move.

Scripts and details are in [INITIAL.md](../../data/results/2026-12-13_astra/2026-12-13_delta/INITIAL.md).

## Same setting, same move, different stroke counts

As a test I had the machine write ain, aiin and aiiin as a single unit aiin, recording the actual i count separately. I wanted to know whether I could recover the count from the mechanics. These results apply to our three tables, UNIT and offset 52.

On [f77r.36 and 43](https://simoneresearch.com/research/voynich/explorer/f77r/) we have qotain and qotaiin. In all three tables, traversing the entire joined fragments forces move 7 at the end of both forms. On f107r.33 the sequence includes yaiin, chekain, kaiin and kaiiin. In 3272 and 3528 all four require move 7.

I then included the exact relative positions of the discs. Here are two counterexamples. In both tests I removed spaces and allowed the fragment to begin and end inside a move. I checked the scans. ZL3b, IT2a and RF1b give the same excerpts after joining.

* For 3272 and 3528, chkain on [f113v.43](https://simoneresearch.com/research/voynich/explorer/f113v/) and cheoaiin on [f114v.32](https://simoneresearch.com/research/voynich/explorer/f114v/) lead to the same setting (25,52), move 31, disc 4, slot 6. One has one stroke, the other two. The preceding move differs.
* For 35272, chekain.cheo on [f107r.33](https://simoneresearch.com/research/voynich/explorer/f107r/) and lkaiin.chey on [f113r.50](https://simoneresearch.com/research/voynich/explorer/f113r/) even give the same sequence k, aiin, ch. From relative position (31,15) the moves are 17, 7 and 48. All 12 and 10 paths through the respective windows force this. I independently checked it with absolute pointers. Equal relative settings can have different absolute orientations.

I tried all 19,683 ways of assigning lengths to nine cuts on a larger sample. With six context characters on each side in 3528, the best assignment covers 4,197 of 4,263 reachable sites. The control explains why. On other pages the learned assignment gives 987 hits against a mean of 987.057 after shuffling lengths within the same page and word onset. In the reverse direction it gives 876 against 875.515. The machine offers so many alternatives that coverage looks very good even after shuffling.

I would therefore avoid deriving the stroke count solely from the cut used or from the relative state and move. Spelling, absolute orientation, an additional state or an error in the model remain possible. Exact windows, calculations and controls are in [MINIM.md](../../data/results/2026-12-13_astra/2026-12-13_delta/MINIM.md).

### A full turn for ytaiin

Moves 30, 31, 7 on ring 4 give y, t, aiin. They add up to 68. If ring 4 moved last, all three pointers return exactly, including their absolute orientation. From (0,0,52) I go through (0,30,14) and (0,61,45) back to (0,0,52). This also holds under rotation of the whole assembly and for any position of ring 3.

On [f86v5.6](https://simoneresearch.com/research/voynich/explorer/f86v5/) in ytaiin.shdam.araiiin.ytaiin the last ytaiin must make exactly this turn in all three tables, even across the full fragment. The same setting would then give three i strokes once and two once. However, IT2a reads two both times. ZL3b and RF1b read three and two.

On [f86v6.22](https://simoneresearch.com/research/voynich/explorer/f86v6/) all three transcriptions agree on lshechy.tshy.qokeedy.kain.ytaiin.chees. In a short window starting at tshy the return is mandatory in 3272 and 35272. Table 3528 also admits 30,31,4. Starting at the beginning of the line, 3272 fails, 3528 must finish three slots away and 35272 must return. In that last case all pointers are in the same positions after kain and ytaiin, yet the former has one i and the latter two. Adding the following tairo eliminates every table. This is a local test. I would hesitate to choose a real key on this basis.

Of all 52 standalone groups written ytaiin or ytain, 43 pass in each table with six characters on each side. Of these, 42, 43 and 42 allow a full turn. Trying every context length, I find at least one site in each table where the machine can still write the text but a full turn is impossible. Details are in [RETURN.md](../../data/results/2026-12-13_astra/2026-12-13_delta/RETURN.md).

### Does remembering the position help predict the text?

I took all 4,989 continuous fragments, removed spaces and counted each complete ain, aiin or aiiin as one unit. I learn move weights on half the folios and measure the probability assigned to the actual text on the other half. Then I reverse the halves. Both faces of a folio always stay together. When stuck, the machine can emit one sign outside the rules and restart. It also learns the probability of this escape. That probability says little about the actual number of transcription errors.

With a separate weight for each of the 68 moves, table 3528 gives 3.297 bits per sign on the manuscript with physical rotation and 3.235 after forgetting the position at every move. Lower is better. Forgetting wins on 76 of 99 folios. Even retaining the last ring and just shuffling the destination positions gives 16 of 19 permutations better than the original wheel. Forgetting the position also wins in both other tables. A simple prediction from the last written sign alone scores 2.455.

On text generated by the physical wheel with the same escape frequency the test identifies the correct movement. The actual mechanics score 3.231 bits, forgetting scores 3.269 and loses on all 99 folios. This applies only to a model drawing inputs independently. Calculation and controls are in [FLOW.md](../../data/results/2026-12-13_astra/2026-12-13_delta/FLOW.md).

### A reader that recovers a shuffled alphabet of seventeen letters

I took Latin text from outside the training books, folded it into the project's 17-letter alphabet, randomly shuffled the key and wrote it with machine 3528. For each letter I picked randomly among available copies. I kept the VMS fragment lengths and withheld spaces from the reader. Starting settings were random. The reader knows neither the key nor the number of input letters used per fragment. It estimates possible paths and relationships between adjacent inputs, then searches for an alphabet assignment using pair frequencies in the other books. To print text it selects the most probable complete path.

The reader recovered all 17 assignments on both halves of the synthetic cipher. On the 65,238 input letters of the clean test it scored 88.66% by edit distance. It read 1,856 of 4,989 fragments exactly. Even with random insertion of a sign and loss of position at 10% of steps it recovered the entire alphabet. The score was 75.67%, with 868 exact fragments. It genuinely deciphered the control cipher I made.

The manuscript produced a very tempting false lead. If the reader also learns preferences among the four copies, machine 3272 gets exactly the same key uehcdmlrnfgsbtaio from both halves. But after randomly shuffling signs within each fragment the halves again agree perfectly, this time on cubhmosegflintard. Learning similar frequencies from the two halves seems too easy.

The reader never saw trigram probabilities while searching for the key. I therefore tested whether knowing the two preceding letters improved prediction of the third. On the recovered clean control this improved prediction by 0.206 bits per triple and under noise by 0.082. On the manuscript under that perfectly matching key it worsened prediction by 0.487 bits. Even when I teach the machine copy preferences separately for each exact pointer setting, retaining their positions fails to help predict the manuscript. It helps greatly on the artificial cipher. Details, reader code and complete results are in [LETTERS.md](../../data/results/2026-12-13_astra/2026-12-13_delta/LETTERS.md).

### When a letter occupies a fixed position

The second reader treats the input as a position on the ring of seventeen. I can leave the initial rotation unknown. Going from sign A through B to C gives a pair of position differences that stays the same under any rotation of the whole disc. I estimate frequencies of these pairs from the text and try to order the alphabet so that Latin triples produce them. During writing the inner ring can also be chosen freely.

I tried three differently shuffled alphabets with offsets 15, 32 and 52 from earlier experiments. I gave the reader the correct offset in each case and withheld the phase and key. All six halves of the test ciphers returned the correct alphabet. Text recovery by edit distance scored 64.4%, 57.3% and 62.7%. Even with the alphabet known, segmenting the moves and finding the start remain difficult.

On the manuscript both halves give adourgnmfstblcehi for offset 32. I cannot determine the rotation of the alphabet's origin. For the three consecutive qokeedy on f108v.40 I required this key to use the same input three times, allowing copies and rings to change. Seven possible position sequences times seventeen rotations gives 119 possibilities. None appears in our folded Latin dictionary. The triple ytaiin cannot even be repeated identically. I would hold off on accepting this key. Shuffling the text still gives agreement on fourteen of seventeen positions of a different key, and the real text requires nearly half the steps to fall outside the rule. Details are in [FIXED.md](../../data/results/2026-12-13_astra/2026-12-13_delta/FIXED.md).

### Reading the offset without the key and testing the line-initial sign

Among 68 offsets I correctly identified 15, 32 and 52 on synthetic Latin without knowing the alphabet. On the manuscript with a lower error tolerance, 52 wins again on both an eighth of the fragments and the rest. I would like to trust it, but it also ranks high after completely shuffling the signs. At higher tolerance 8 wins. At both tolerances, forgetting the position after every operation improves prediction on the manuscript for all 68 offsets.

I then took 2,035 complete lines. I omit the first two groups, the last group and one more inside. This gives two separate fragments, each with a score for how well each offset can handle it. On one half of the folios I learn the relationship between the initial sign of a line and this pair of estimates. On the other half I give the reader two lines from the same page and their two different initial signs. Which belongs to which? I compare paragraph starts only with other paragraph starts.

When I write synthetic Latin with the initial sign actually selecting the offset, the reader assigns the signs correctly in 99.24% and 99.49% of cases depending on test direction. With one shared offset the scores are 50.42% and 50.69%. The manuscript gives 49.86% and 51.30%. This weighs against a lasting setting of this particular offset by the initial sign. It could still set only the initial position, affect the first few moves or change meaning across pages. Details are in [SCAN.md](../../data/results/2026-12-13_astra/2026-12-13_delta/SCAN.md).

### When 1 must be followed by 35

I take one input letter per move, with the position modulo 17 determining the letter. If the first was at p and the second must be at p + 34, the outer pointer before the second move is at p + h. We therefore read item 34 − h modulo 68, independent of how we arrange the Latin letters. For h = 32 this is zero-based item 2, saly. Under the UNIT cut the second move must emit at least sal. Repeating the same inner ring gives salk or sals directly.

I removed gaps within 4,989 clean fragments. Each fragment has its own start and may have an incomplete ending. I count all occurrences of sal after the first character, even mechanically impossible ones. There are 109 plus up to 191 additional truncated ones. Conversely, I deliberately underestimate the number of moves. I allow arbitrary combinations of outer and inner parts, ain through aiiin, portions of such outputs and every individual character. Even so, at least 51,545 transitions between adjacent letters are necessary. Doubled letters can therefore account for at most 300 / 51,545 or 0.582%. The ZL transcription gives 301 / 51,541.

In 25 books converted to the project's seventeen-letter Latin alphabet, continuous reading gives a pooled rate of 2.582% across all pairs. The lowest whole-book rate is 2.053%. I also tried transcription errors. One inserted, missing or changed transcription character can hide at most one forced sal and change the minimum cost of covering the text by at most two moves. Including the very beginnings too, E edits and a doubling rate r must satisfy r × (51,545 − 2E) ≤ 327 + E. Even the lowest book rate requires at least 703 edits, and the pooled rate requires 955. This bound holds for fixed fragment boundaries. We do not know the actual number of errors. Dropping the second letter or resetting inside fragments would require a different calculation.

At offset 52, switching inner rings on doubling beats repeating the same one on 99 of 99 folios. The same happens after shuffling while preserving adjacent sign pairs. The real assignment of idle ring positions ranks tenth among 19 permutations and first on synthetic Latin. In a blind alphabet search I recover all 17 positions even when the synthetic scribe switches rings on doubling without the reader knowing it.

### Where a half-turn runs into gaps

I took 8,270 distinct strings of length 2 to 7 after merging ain, aiin and aiiin, each on at least ten pages. At offsets 15, 32 and 52, adding a mandatory half-turn eliminates none of the previously readable short strings. Even the full example with three qokeedy on f108v.40 can be traversed at 15 and 32 without a single doubled input.

At offset 8 there are three minimal obstacles. In heeyke and keeyke the move on the penultimate k must jump by +51, one copy backwards. In eeyshee this jump is necessary at the final e. Even allowing 0, 17 and 34 together fails. All three cutting methods agree.

The transcription has 16 cases of heey.ke, 16 of keey.ke, 1 of k.eeyke and 13 of eey.shee. All 46 cross a gap. The project transcription and ZL agree even on the lines and divisions. In only 32 cases does the forced jump come exactly after the gap. If I test both sides independently with arbitrary initial state and clipped ends, each passes even with the half-turn. This particular conflict depends on continuous reading. By itself it cannot establish a reset at a gap. Calculation and examples are in [OPPOSITE.md](../../data/results/2026-12-13_astra/2026-12-13_delta/OPPOSITE.md).

### Putting the gaps back

Those 46 occurrences of three short patterns across a gap tell us little on their own. Excluding them, eey.she still has a gap after y in 35 of 35 cases and eey.ke in 13 of 15. Of 532 other six-character patterns of similar frequency, 346 always cross a gap.

I therefore checked all lengths and frequencies. At offset 8 I find 39 occurrences even inside groups of minimal strings that passed before the mandatory half-turn and fail with it. Five are qokeechy. I checked the scans of f103r.14, f104v.28, f106r.5, f111r.30 and f111v.14. They look like single groups. Only on f103r.14 can offset 8 with free copy choice connect to both neighbours while respecting group boundaries.

### The same six moves for qekaiin.chedy and qokaiin.chedy

At offset 52 there are only two such occurrences inside groups, both qekaiin. On f50v.5 the context fails even after substitution with qokaiin. On f83r.4 the entire line works. The scan clearly shows an open e beside q and a closed o in qokaiin one line above. I keep both readings for the calculation.

Here is a useful local mechanism. Positions start at zero. Inner ring 3 is at zero and the outer ring at 52. I leave ring 4 at 25 or 8. I move ring 4 three times, to 36, 53 and 60. The outer ring gives q, nothing, nothing. On the first move ring 4 reads 36 − 25 = 11, giving e, or 36 − 8 = 28, giving o. The next two steps are identical, by 17 to k and by 7 to aiin. The pointer positions already coincide after the first move.

However, this exact pair of starting settings on lines 3 and 4 precludes a common input for daiin a little earlier on both lines. The third line has six options, the fourth thirteen and none are shared. If I free the physical copies I can still require the same input for qekaiin and qokaiin.

On f83r I took lines 1, 2, 3, 4 and 6. The project transcription has the whole fifth line, but this wheel variant fails on checkhy. Each line has its own initial state. Gaps mark move boundaries without a reset. Every repeated group must have the same input everywhere. Line 4 contains two chedy. Calling the start of their input 0 leaves 4,4,11 or 0,11,11,1 for qekaiin. Requiring the same input as qokaiin on the other lines leaves only 4,4,11.

I have verified a specific traversal of all 46 groups. For qekaiin.chedy on line 4 and qokaiin.chedy on line 6 it uses exactly the same positions 55, 4, 11, 51, 1, 31 and rings 4, 4, 4, 3, 4, 4. The initial pointer positions in order 3, 4, 1 are now (19,44,3) and (15,18,2). Both daiin on lines 3 and 4 go through 42 and 41 with the inner rings exchanged.

The control keeps the entire fourth line and the positions of chedy and qokaiin in the other four lines. It shuffles the rest within each line. I search again for common inputs without prescribing the exact six moves. This worked in 20 of 39 shuffles too. One case required combining two adjacent qotal before the search. In Latin three adjacent word pairs fit the pattern AAB CDE for this path. None allows dictionary forms for all seven repeated inputs under a single alphabet. Dropping the attested-pair requirement makes it possible. There is still no convincing translation.

Public documentation and moves are in [SEAM.md](../../data/results/2026-12-13_astra/2026-12-13_delta/SEAM.md) and [seam_replay_run.txt](../../data/results/2026-12-13_astra/2026-12-13_delta/seam_replay_run.txt).

### The fifth line and benched gallows

At offset 52 this variant cannot even emit ck and kh in checkhy, including with spaces removed. I keep the exact inputs for shedy and qoteedy found on the other lines. If ckh records an empty move, the fifth line also passes. Specifically, checkhy gives position 35 on ring 3 with che, position 7 on ring 4 with both outputs empty and position 37 on ring 4 with y. This is a genuinely empty move reading blank slots 56 and 38. Unfortunately, the controls also pass when I omit ckh or read k or ch instead. This is insufficient to confirm the benched gallows hypothesis. See [seam_bench_run.txt](../../data/results/2026-12-13_astra/2026-12-13_delta/seam_bench_run.txt).

## Night of 14 December 2026. A moving pointer

I turned the Reddit idea into a question about which of the four copies of a letter to reach for. A pointer moves alongside the wheel. The operator takes the copy nearest to it in angle. All 17 inputs remain available, but the choice of copy is now constrained. I drove the pointer with two revolving arms, advancing time by one unit per move. The experiment provides no historical evidence for an astronomical interpretation.

I ignore spaces. In this reader q can occur only at the start of a move, so two q signs delimit a fragment even without spaces. I require the second q to be the first sign of the next move. What lies between them could be a word, five words or part of a word.

Of 266 clocks, only the one I used to write the synthetic Latin survived. This breaks down on the manuscript. At offset 32 all 19 shuffled orders of the same steps do better at making fragments reachable. This also happens at 52, where the correct order simultaneously gives more possible starts for the fragments it can handle. A good warning about the choice of score.

I then allowed arbitrary variation in speed. Of 54 fragment types occurring at least five times, 53 are reachable even without variation. Of 4,624 settings only two handle all 53 together, offset 32 and a movement of 12 or 13 per turn. The remaining qockhey fails even with complete freedom because it contains ckh. The five occurrences are on f54v.9, f99v.10, f99v.34, f106r.17 and f111r.49. ZL agrees. But 19 of 39 rotated wheels can also handle all 53 if I find their best settings too.

Speed 12 looked more interesting on text without q. In 20-character pieces I exchanged the two inner quarters. The original had a net advantage of 55 cases, matched by only two control wheels after selection. I froze the rule and tried 803 further passages taken on one side of the sole q in a fragment. The original order passed 132 times and the shuffled order 109 times. Of 39 controls, 22 matched this difference.

For the benched gallows hypothesis I required a genuinely empty slot on both rings being read, movement of the pointers and advancement of time. At 32/13, 125 of 254 types with one bench pass, and simply omitting it also gives 125. Sixteen pass exclusively one way and sixteen exclusively the other. In qockhey I can place the empty move anywhere after q, including after o, e or y. When I move it only to positions before the same next sign, the original placement gains 2.49 hits over the mean on the manuscript and 34.95 on synthetic Latin. The test detects this feature on the artificial cipher. I have yet to see it on the manuscript.

The public account is in [2026-12-14_epicycle](../../data/results/2026-12-14_epicycle/README.md), facts I463 through I465. All measurements concern the specific UNIT reader without run completion. Other ways of reading the wheel remain open.

## 14 December. Why the beginning of a line matters

Once speed is fixed at 12 or 13 with offset 32, two specific transitions have compulsory outputs. A jump of −1 gives dk on the outer ring and a jump of 25 gives shk. Whatever the inside contributes, the beginning stays. I have 32 occurrences of dk and 51 of shk. Even removing all gaps, allowing arbitrary pieces to be combined and excluding both edge moves leaves at least 46,750 interior pairs.

I found a shortcut for searching all 17! assignments. Order the letters by positions 0, 8, 16, 7, 15 and so on, always advancing eight places around the ring. The two forced jumps then correspond to a neighbour and a next-nearest neighbour in this ordering. Once a partial alphabet exceeds the budget I prune all its possible completions. The exact position of the previous letter in the window determines whether a given occurrence really must produce dk or shk.

On each of the 25 Latin reference books every key fails at both speeds, both in continuous operation and when starting every fragment at the same setting. Across the books with a shared starting position, even twice the budget is insufficient, including when I restart the clock for each book. This applies to those specific Latin texts and this construction. I chose the rare output pair after seeing the data.

There is a way out. With the earlier trial key adourgnmfstblcehi, even the best pair of starts produces too many dk and shk in every book at both speeds. Three suffice. For Bacon at speed 12 the best single start gives 982 forced occurrences, two give 156, three give 40 and complete freedom gives 1. The limit is 83. The three starts here are 0, 4, 9. But the scribe chooses for each fragment with knowledge of its entire contents. A table learned from the first one to four letters fails on other books. Three positions often suffice with shuffled keys too, and four almost always do. This provides no evidence for three types of marks in the manuscript. I466 and I467 in [2026-12-14_forced](../../data/results/2026-12-14_forced/README.md).

I also tried the possibility that d in daiin serves two functions and ddaiin is never written. Without the Latin mapping and the previous absolute position, the entire wheel and window can rotate together without changing the output. I can test the relative index of the previous position in the seventeen-place window. On 3,598 line starts at speed 13, three settings chosen by the initial sign gain 39 cases over one common setting. All 39 come from q. The combined difference for all other signals is zero. The geometry explains it. From shared settings 15 or 16 the first move cannot emit q. At index 10 it can. If I treat q exclusively as a setup mark at those same indices and omit it from the content, the gain turns into a loss of 22. Shuffling marks with the same two following signs gives 20 of 99 trials at least as good as the original lines. On synthetic Latin where the marks actually work, this happens in zero of 99. I468 in [2026-12-14_entry](../../data/results/2026-12-14_entry/README.md).

### 14 December. Repetition on f108 and f111

I can temporarily discard spaces altogether. In UNIT mode without run completion, q can occur only at the beginning of a move. After qokeedyq I therefore know that the first qokeedy ended at a move boundary. Whether it is a whole word remains open. I call qokeedy A, qokedy B and qokeey C. The pairs AAq, BBq and CCq occur ten times, six times and once in the continuous transcription. If each copy must have the same input, a constant-speed window of seventeen spokes cannot produce AAq or CCq anywhere in the 68 × 68 table. Allowing different inputs admits both along with BBq at twenty settings. The first major assumption is identical input for identical output.

On f108v.40 we have AAA qotey CC and on the other face of the folio, f108r.6, we have CCA. With offset 32 and a joint reading exactly six pairs remain. In all six, A begins with two identical letters. The second must stay on the very same spoke. Jumping to the opposite copy is impossible here. That is a useful answer to the doubling question, with a caveat. At 15 a completely different pair survives without an initial double.

Here is why I would keep alternatives to 32. Take just AAAq and CCq from f108, allow all copies and even separate alphabet rotations for A and C. Only offsets 15, 32, 52 survive the entire table. On f111r.29 the ending keeochralar precedes Aq. This eliminates all four options for A at 15. Removing the very first k restores three. On f111v.30 there is C qetain. This eliminates 32 and 52. At 32, qet passes and the next unit ain fails. Both transcriptions have qetain. If it read qotain, 32 and 52 would pass this weaker test. But f77v.42 has an independent C qokal lchedy that eliminates 32 even without counting i strokes in ain. I leave the transcription intact. Two offsets chosen according to the last inner ring used rescue 23 pairs even after joining the two sides of f108.

I gradually added B, the other pairs and contexts up to twelve characters long. The most attractive Latin candidate was omnia omnes omnis. The common key would then require o?mis for qotey on f108v.40 and no word in our dictionary fits. Of all 3,631 assignments including machine settings, six extend to seven more q forms, giving 352 ten-word solutions. Each fails at least five times on 42 further sites. All also fail on repeated qotedy on f77r.31 and f77v.6. Removing the Latin dictionary constraint still leaves 38 possibilities for A, B, C with some common completion of the other inputs. Each example starts afresh. Sites overlap and some were already visible during context filtering. I469 through I471 in [2026-12-14_echo](../../data/results/2026-12-14_echo/README.md).

### 14 December. What survives joining the pairs?

I continued with those 38 possibilities. Whenever a line contains multiple closed q intervals I read from the first to the last, including everything between them, in one continuous pass. Of 67 sites, two are structurally impossible. On f103r.37 we have qokeodair and on f108r.31 qoiedy. After merging ain, aiin and aiiin into one unit, the only visible i in the table remains in the tail of the outer ring, from which I read only the head. All 38 starting solutions still pass at the other 65 sites. The number of complete tables of ten fixed inputs falls from 42,337,339 to 33,945,054. This illustrates how much freedom the reader allows.

I returned to the possibility that a move might represent no letter. For each of the ten forms I keep the entire prescribed movement but leave one position out of the Latin word. I require each word to occur at least five times in our folded Latin dictionary. Simply merging doubles is insufficient. Ignoring the first move leaves 20 of 38 starting solutions, ignoring the second leaves 16. Nothing survives near the end. Adding six more forms at seven sites and checking eight pairs at ten sites leaves one possibility for A, B, C with the second move omitted at offsets 13 and 32.

This gives 280 tables, 108 distinct sets of words and just three partial keys agreeing on fourteen letters. The order is fsaoec.dl.mi.tgnu, with the dots standing for b, h, r in unknown order. I record it as an example of how even such a tight result may arise from a dictionary search. For qokeedy I get ameno, for qokedy eo, for qokeey flato and for qotedy flano. The dictionary includes corrupt forms too. One step further, f112r.11 has qoteey qeol qokeey. For the middle form every table requires ans. Our dictionary has it once, below the chosen threshold.

A much better objection is qoty. On f58v.32 we have qoty qokar qokey. I keep only the first q of the following qokey to secure a clean move boundary. Given the five options for qokar, this allows 18 inputs for qoty. On f79r.9 we have qolchey qoty qokal, which allows 27. The intersection is empty even after dropping every requirement on the Latin meaning of qoty. There are two similar conflicts with f58v.32 on f80v.24 and f82r.29. An independent second implementation enumerated absolute positions directly and verified that the sets agree. The whole family of solutions fails if qoty is always the same word. Whether it is remains open. Reading each pair separately, the key scores 54 of 59 hits. Eight of 99 permutations of those fourteen letters do at least as well. Details in I472 through I474 in [2026-12-14_join](../../data/results/2026-12-14_join/README.md).

### What exactly does qoty rule out?

Finally I freed the neighbours previously selected through the Latin dictionary. I went back to just the 38 starting solutions for the original ten forms. This drops one of the five sites because the adjacent qokey belongs to the six added later. For the four remaining sites at (13,32) all 28 of 28 starting solutions pass, giving 14,691,174 distinct tables of eleven inputs. At (19,32) none of ten passes. In that case qoty beside qotedy on f82r.29 must be one of 27 options, none of which works on f58v.32 before qokar or f80r.35 before qokain. This holds even without a dictionary search. Leaving the neighbouring inputs entirely unspecified restores both settings. After removing overall alphabet rotation, 202 distinct inputs for qoty remain at (13,32) and 71 at (19,32). The conflict comes from combining earlier constraints with a common reading across sites. The wheel alone does not force it.

I475 in [2026-12-14_loose](../../data/results/2026-12-14_loose/README.md). One way to continue would be to distinguish two possibilities for qoty directly from its left and right neighbours and require the resulting rule to hold for other forms too. Without such a constraint it is just another free switch.

### Morning of 14 December. Back to the second move

The problem with qoty was more than one extra letter. Dropping any one letter independently at each of the five sites still leaves no common input. But subtracting the first input position modulo 17 from the entire sequence leaves exactly one sequence, (0, 9, 16). On f58v.32 it must start at 4, on f79r.9 at 0 and on f80v.24 in continuous reading at 2. Two settings cannot explain this. Neither can rotating by the same amount after each q, which the double qotedy already rules out if we keep the existing inputs.

All five sites do allow the same movement through outer slots 52, 28, 26, reading ring 4 each time. I get q | ot | y. This is deceptive. With eight characters of context it is the only option that passes all 61 readable sites out of a further 84. The same sole winner appears in 871 of 999 shuffles of the right context, even when I substitute qoty for qoky. That led me to a better question. Can I write qoty in place of qoky while keeping the input fixed?

Yes. Two lines suffice to show it. The offsets are 13 and 32. Inner ring 3 starts at 28, ring 4 at zero, and ring 4 moved last. Positions start at zero.

    spoke     16  16  62  33
    ring       4   4   3   3     q o k y
    ring       4   3   3   3     q o t y

The final y needs no adjustment. After the third move both paths are already in exactly the same state (62, 16), with ring 3 last. The input spoke really does repeat. Both choices give o. In one case ring 4 stays in place and in the other ring 3 moves to join it. At the next spoke ring 3 then gives k or t. In a reading where every input represents a letter, the second 16 counts normally. I need make no prior decision about omission.

On f104v.4 I can replay the entire fragment including the exact number of i strokes. At four distinct sites I can choose the ring in this way, giving 16 different outputs with the same input sequence and final state. One of them is the text on the parchment. On f82v.8 the same works after merging ain and aiin. This proves a specific ambiguity in the model. I still have no evidence that the scribe used it. In literal mode the reader has a path for only 834 of 2,382 fragments, so the successful examples are quite selective. All 16 variants for both fragments appear directly in [qoty_batch_run.txt](../../data/results/2026-12-14_qoty/qoty_batch_run.txt). I476 through I478.

On f53v.7 we have qotea dchy, the only site out of 4,194 where general reachability of the whole fragment in compact mode distinguishes k from t. It favours k against both transcriptions. I checked the scan and see no reason to correct it.

### 14 December. Can context predict the choice of ring?

I479, [2026-12-14_following](../../data/results/2026-12-14_following/README.md). On f2r.9 there is `qokey ykody`. I turn it into `qo_ey ykody`, skip the whole first group and see k. On f4r.5 there is `qotchy dy tydy`. I turn it into `qo_chy dy tydy` and see t. I always mask every other k and t immediately after qo too. I stop at the edge of the reliable fragment. On f104v.4, for instance, the hidden letters cannot give each other away. On f3v.13 there is `qokchy yty` and on f9r.7 `qotol chyky`. Both opposite combinations exist too.

Before the next visible k, qot occurs in 281 of 1,582 cases (17.8%), and before t in 386 of 1,096 (35.2%). I independently recomputed these four counts directly from groups without the reader or merging i counts. They agree. Even before a later t, qok is still more common.

On odd folios I learn how often each hand writes qot before either sign. On even folios I compare this to a baseline using the hand alone. Then I reverse the split. Better probability estimates gain 42.324 bits on even folios and 33.343 on odd ones. In 999 trials shuffling target k/t within each page I never see a total this high. The same holds for shuffling within hand, folio parity and the three characters immediately after the target. Keeping only the first eligible case on each line still improves both halves. This is exploratory. I chose among several options.

What about the 935 sites that allow both the exact switch from I477 and this test across a gap? On even folios the gain is +6.955 bits, on odd ones −3.590. The within-page shuffle matches or exceeds the total 497 times out of 999, the second shuffle 32 times. With one case per line the overall gain is slightly negative. If I artificially copy the following sign at the same sites with a 20% error rate, both halves detect it clearly. This rule therefore gives me no reliable way to decide which ring to use for o. A local tendency to repeat similar forms remains possible. The association cannot tell me which came first.

A caution about the strength of the control. Artificial copying with a one-in-five error rate gives 0.226 bits per site. The broader sample shows only 0.028. The artificial effect is eight times stronger. I479 leaves open how reliably I could detect an effect as weak as that in the full sample on the smaller subset.

### 14 December. Why the odd folios failed

I480, [2026-12-14_strength](../../data/results/2026-12-14_strength/README.md). At the 935 sites from I479 I kept the counts of qok and qot on each page and all later visible signs. I vary only which sites receive qot. For every pairing of qot with a later t I multiply the weight of the allocation by the same number. A value of one gives a simple shuffle. The estimated odds ratio is 2.164 in the broader sample and 1.664 at the switch sites. The samples overlap.

For the sum of the gains on both halves I chose in advance the 95th percentile of an independent set of 20,000 simple within-page shuffles. The threshold was 11.141 bits. In a second set of random trials 986 of 20,000 pass, at 1.664 the count is 14,384 and at 2.164 it is 18,906. A result as weak as the manuscript's 3.364 bits or weaker occurs only 153 times at 2.164. This applies only to a model where the same odds ratio holds on every page and pages are generated independently. I did not simultaneously run the second test shuffling by three characters.

I then looked at who loses. On even folios hand 3 writes t after qo before a later k in 19 of 131 cases and before t in 38 of 101. On odd folios it is 22 of 101 and 16 of 73, practically the same proportion. When predicting odd folios from even ones, hand 3 alone loses 7.035 bits. Hands 1 and 2 gain in both directions. In a further check fixing the total number of t pairs too (116), only 34 of 1,460 such trials were as weak or weaker. Even with the same totals the distribution of individual pairs matters considerably. In a closer look at hand 3 I would separate quires and pages from the identity of the scribe. This still gives no key to choosing the ring.

### 14 December. Comparing both kinds of site on the same pages

[I481](../../data/results/2026-12-14_paired/README.md). Did the hand 3 result have anything to do with the switch? On each page I kept the total number of times a hidden t after qo was followed by another visible t beyond the written group. I also kept the totals of hidden and later t signs separately for sites with and without the switch. That lets me ask where the pairs fall without assuming that every page has the same overall association.

Of 194 pages, 119 have both kinds of site. Only 43 allow a pair to move between the two kinds under those constraints. On those pages I see 90 pairs at switch sites against 96.6 expected. The two-sided probability is 0.086. Keeping just the first eligible site on each line raises it to 0.559. The even–odd contrast for hand 3 gives 0.270, and 0.261 within quire T. I chose hand 3 after seeing I480. The contrast in the raw counts is real, but I cannot tie it reliably to the switch. The comparison leaves room for smaller differences.

### 14 December. What the inscriptions predict before the wheel moves

[I482 and I483](../../data/results/2026-12-14_classes/README.md). Using only the inscriptions on f57v and [Alejo Malia’s glyph classes](https://alejomalia.github.io/voynich/web/#data), I tested all 1,023 ways of dividing the eleven non-space classes into two groups. Malia’s split was the sole winner. Adjacent signs switched groups in 155 of 185 transitions (83.8%), compared with 82.8% in the rest of the manuscript.

There is a catch. The same split also won outright in 718 of 999 random samples from the rest of the manuscript, matched to the lengths of the inscriptions on the wheel. The inscriptions and the running text share a pattern. That result alone cannot tell us whether the wheel generated the text.

I then tried predicting the full table of within-group frequencies from the reader. Among 199 fresh wheels with the same items dealt to other places on their rings, 68 matched or beat the drawn wheel. Reading the entire outer item improved this to 19. Neither passed the threshold of nine. One concrete problem is the i run. The outer inscription `daiir` is present but its ending is inaccessible under the current UNIT rule. Every possible i run in this reader leads to n. In the local transcription 1,040 of 7,079 lead elsewhere. Changing only movement weights or offsets cannot repair that.

### 14 December. What changes if the plaintext chooses the letter?

[I484](../../data/results/2026-12-14_clear/README.md). I stopped giving all paths equal weight. A fixed sequence of Latin letters now drives the wheel. The reader learns only which copy and which inner ring to try first, given the last ring and the distance to the next letter modulo 17. It must take every letter in order.

The policy transfers on a cipher made this way. On the manuscript, 31 of 39 rearranged wheels do at least as well on even folios and 9 on odd ones. If I keep the learned policy fixed, shuffling the input hurts both times. If I give shuffled Latin its own fit, it wins on even folios. This is why the second control matters.

I tried a second fit excluding pairs that touch the e or i classes or a benched gallows. Ordered Latin now wins against shuffled in both directions. But 7 and 1 of 39 redeals still match or beat the drawn wheel, and on even folios the positive control fails too. The full literal test outputs are stored with the experiment. No plaintext has been recovered.

### 14 December. Repeated e gives a constraint on the input

[I485](../../data/results/2026-12-14_estep/README.md). In the literal UNIT reader every e after the first in a run following t or o requires a step of 11. I can start in any state and cut through the first and last moves. For `kee` the second e can instead be 27 spokes away. The difference matters because it gives a way to reject a proposed rule before guessing any Latin.

The two primary I484 fits cannot write `tee` at all. Fixing the relevant priority alone still leaves `qoteedy` impossible in both. The spelling occurs in 75 whole unmarked groups. I count runs only within intact groups here. The four e signs after t on f86v3.11 in the cleaned sample came from removing the middle of `ytee{ch'}eey`.

I followed the unusually long run in `qoeeeety` on f87r.13 into 25 Latin books. Nine folded positions fit with free choices. Two extend through the preceding y, seven through the following s, and none through both. Six come from variants of a single phrase in one herbal. The same two-sided failure occurs in 182 of 199 shuffled alphabets. I would keep the forced step as a test for future readers and discard these fragments as evidence for a translation.

I also tried the smallest changes that admit six spellings together, including `qoteedy` and `oteey`. All 21 repaired tables let the reader visit every state with freely chosen input. Only five have a possible start for `qoteedy` in their assigned Bacon sample even if I let the previous state vary. Following the actual input continuously eliminates all five. This is a reason to check the required input differences before fitting more priorities.

### 14 December. What the e rule actually tells us

[I486](../../data/results/2026-12-14_cutstep/README.md). I tried to break the +11 rule with twelve ways of reading the same inscriptions. All twelve force it in `oee`. Six break it in `tee` because finishing the run can give `otee` in a single move. A visible non-o immediately before t rules out that exception. I can still require at least 412 advances even with uncertain gaps. On the other hand, taking the entire outer item makes every q start `qokar` at any rotation. This is a problem for the whole-item variant that looked better on class frequencies.

[I487](../../data/results/2026-12-14_cutstep/README.md). I let each Latin book choose its ideal sequence of copies and rings with knowledge of the entire future. Even then only five of 25 books can reach the lenient combined rate of `qokeey` and `qokeedy` per raw character. Each book does better in its original letter order than after one shuffle. The input matters even under deliberately generous rules.

Counting `ch`, `sh` and `aiin` as one unit each on both sides leaves two books. For the best one, Oresme, I can prove the integer boundary is 606 occurrences per 163,067 units. I counted 602 in unmarked groups, then found 16 more already written out beside transcription markers. At 618 neither version of UNIT reaches the rate on any of these books. This depends on the alphabet and the chosen sample. It cannot rule out Latin in general or identify the input.

### 14 December. What if one input can write two e signs?

[I488](../../data/results/2026-12-14_length/README.md). Doubling the isolated e on ring 4 when switching from ring 3 lets me reach all four minimum rates of `qokey`, `qokedy`, `qokeey` and `qokeedy` on a continuous path through the Egerton herbal. Four of nine alternative settings pass too, and so do shuffled letters and another alphabet. I saved the actual copy and ring choices. If I deliberately steer eight rates, I can match them to within 0.91% on the book or 1.18% after shuffling its letters. The ordered output has only ten `chedy` hits in over half a million units. It is remarkably easy to get a misleading fit.

[I489](../../data/results/2026-12-14_length/README.md). A narrower variant doubles the e only when the outer head already writes something. One move accounts for 2,355 of 2,413 expansions on its selected path. With the gap at 56 and ring 3 last, move 67 to combine outer `qok` and inner e into `qokee`. The next input is one position back. Allowing only this change clears the earlier combined rate on the herbal. Keeping all 49 other changes but withholding this one fails even after optimizing the path again.

The unique return through `dy` adds moves 41 and 39. The gap returns and both absolute pointers shift by 11. On f108v.40 this mechanism could supply all three `qokeedy` in isolation. Adding the preceding `sheeal` blocks the first, and neither of the later `qokeey` can start this way. The entire line also works without using this move once.

[I490](../../data/results/2026-12-14_length/README.md). I asked whether the previous six characters allow this state more often before a double e. Among open sites in informative page and ending combinations the count was 234 against 226.12 expected, one-sided p = 0.0461. Almost all the difference occurs before dy. Matching the preceding character too gives p = 0.174. I would keep the single transfer as a concrete mechanism to test and remain cautious about the association.

### 14 December. The second q has to fit both sides

[I491](../../data/results/2026-12-14_outgoing/README.md). I tried to use what comes after `qokee` to test the transfer into state 135. The exit worked almost everywhere. Only 28 sites could affect the comparison, giving 6.9% power even if the odds doubled. This leaves the question open.

[I492–I493](../../data/results/2026-12-14_outgoing/README.md). A more useful constraint came from the second q in repeated strings. A single input position has to accept the wheel state left by the first copy and allow the next copy from that state. I kept the Latin letters in order. Even allowing a different initial state for every pair, the 25 books together give zero adjacent copies of `qokeey` and one pair of `qokeedy` at (13,32). Across every choice of the two offsets the closest single book is still eleven pairs short.

[I494](../../data/results/2026-12-14_outgoing/README.md). Moving one pointer half a turn between copies helps. Even allowing that choice separately each time, the closest book lacks six pairs. Dropping both pairs disputed by other transcriptions leaves five missing. This is a test of a jump at the second q. For equal consecutive input letters the search already tried advances 0, 17, 34 and 51. Forcing 34 alone can only discard paths. An extra movement of the other pointer on a doubled input remains open.

The best check is still [f108v.40](https://simoneresearch.com/research/voynich/explorer/f108v/). Three `qokeedy` lead straight into `qotey`. I tried every fixed shift at the two repeat joins. Of the fifteen settings and books close enough on the reduced counts, just one could write the triple after I freed the first input difference. It stopped at exactly 21 characters, one sign before the next q. The next reader should have to pass that whole stretch while preserving the Latin input.

### 14 December. What the last move writes after the match

[I495](../../data/results/2026-12-14_double/README.md). I let a doubled Latin letter turn the inactive pointer half a revolution before the move, after it or both. The best deficit still stood at eleven pairs. With any angle allowed at those opportunities, 1,811 book and offset combinations close enough on the counts reached the triple on f108v.40. Seventeen got through the following `qotey`. None reached the end of the next two `qokeey`. Shuffled input got further and also had three times as many repeated letters.

[I496](../../data/results/2026-12-14_double/README.md). The alternate alphabet produced one striking count fit on the Egerton herbal. All 22 possible second-q positions for `qokeeyqokeey` come from the same six letters inside `quiactos`. There are only two paths. Both start `qokee | y | q | o | kee`. The final move is either `yodal` or `ydy`. Ten manuscript occurrences let us check what comes after the y. None has the required `odal` or `dy`. The eleventh touches a marked group.

I would keep the unfinished part of the final move in future searches. Here the last three or five characters of one move settle a candidate that looked convincing by its counts alone.

### 14 December. Which moves are forced in both directions?

[I497](../../data/results/2026-12-14_anchors/README.md). I kept only moves with a connected path on both sides. A tempting mistake is to call a state unique at a place where one path stops but another writes straight through. That would have added 254 false singletons. After checking crossings, the selected reader forces a single state at 185 positions, a single input difference at 932 and a specific outgoing move at 132. It admits only 2,951 of 5,886 unmarked stretches. The rejected stretches are a problem for the reader.

[I498](../../data/results/2026-12-14_anchors/README.md). The backward test cuts the project candidates for the first six characters from 2,527,289 to 1,386,833 before reading any further input. Matching the entire target uses up almost all the rest. The surviving 2,941 all belong to four short runs. The shuffled input gives 2,483 and the second alphabet 7,172. The filter is useful even though the counts do not tell us the language.

[I499](../../data/results/2026-12-14_anchors/README.md). The longest forced chain loses all nine unique moves when I use the other reading of two characters on f70v1.12. The second longest lies on [f111r.17](https://simoneresearch.com/research/voynich/explorer/f111r/), where the three displayed transcriptions agree. Seven forced moves lead to a fork and two further fixed advances. This gives two possible patterns of repeated letters, `ABCBDEFBEGH` or `ABCBDEFBABC`, regardless of how the seventeen letters are arranged on the wheel.

I let every matching eleven-letter window choose its own alphabet. Between the two patterns 157 windows in the 25 books qualified. Extending the same mapping into the neighboring text left 85, then 42, then none. A 34-character part of the line preserves all the constraints used for that last rejection. The [standalone screen](../../data/results/2026-12-14_anchors/screen_f111.py) takes a new plaintext file and tries both patterns without guessing an alphabet first.

### 14 December. The count survives a shuffle while the locations change

[I500](../../data/results/2026-12-14_forcing/README.md). Claude spotted the difference between 185 forced states in the manuscript and one in the original plants. The ratio of 27.62 depended on that single event. I generated 40 panels for each of two writers with the same length distribution as the 2,951 writable stretches. The ratios are now 9.76 and 16.89. The reader encounters fewer forced states on its own output. That may point to a weakness of the assumed move policies.

[I501](../../data/results/2026-12-14_forcing/README.md). I put the same groups in a different order within each stretch and kept writable orders. The expected count was about 210 against 185 observed. Holding the ends fixed gave about 194. The distinctive shapes of the groups survive this control and the high total survives with them.

[I502](../../data/results/2026-12-14_forcing/README.md). Following individual characters tells a different story. A group by itself forces 429 of the 531 differences of +11, but only 21 of the 185 states. One neighbor on each side raises the state count to 124. Among testable states that need surrounding groups, the same state comes back in only 15.6% of changed writable orders on average.

The two patterns on f111r.17 survive all 40,320 orders of the eight outside groups. I can isolate them on `keeycheykalchekeed`. All 24 orders of the four groups covering this text are writable and only the original gives exactly those two patterns. This narrows where to look for the constraint. Testing a proposed plaintext still benefits from the longer context in I499.

### 14 December. The two patterns depend on the offsets

[I503](../../data/results/2026-12-14_offsets/README.md). I tried every pair of offsets for the 18 characters on f111r.17 and for the entire 65-character stretch. The longer observation cuts the grid from 4,624 to 738 possible settings. Only (13,32) forces exactly the two patterns from I499. I found them at those offsets in the first place, so this cannot select a key. Fourteen settings force exactly two patterns of some kind. After I swap `chey` and `kal`, 31 do. The useful test with completely unknown input is whether the entire line can be written at all.

### 14 December 2026 · What a change of offsets cannot fix

[I504–I505](../../data/results/2026-12-14_intersection/README.md). I kept all 2,460 stretches of at least 30 raw characters, including those rejected in earlier experiments. Six settings cover precisely the same 746. The best shuffled coverage is also 746. The known writer is recoverable on simulated data. The original order gives no convincing advantage when the pair is chosen on other folios.

[I506](../../data/results/2026-12-14_intersection/blockers.tsv). I gave the reader a fresh offset at each move, then let it concatenate arbitrary emissions. Neither change recovered a single stretch beyond those 746. Look at f1r.2. The group `ckhar` hits both `ck` and `kh`, `kair` hits `ir`, and `cthar` hits both `ct` and `th`. One bench gallows can therefore look like two errors. On f1r.8 the group `dain` fails because every available `i` belongs to `aiin`.

The useful target for a new rule is the [disjoint count](../../data/results/2026-12-14_intersection/audit_run.txt). There are 400 stretches blocked only by `ain` or `iii`, 417 blocked only inside bench forms and 252 with both. A proposed reading can first be tested on these separate cases. To distinguish two rules that expand the vocabulary equally, ask whether one of them also predicts the surrounding motion.

### 14 December 2026 · The unused part of daiir

[I507](../../data/results/2026-12-14_outer/README.md). On the outer ring, the model takes only `d` from `daiir`. I allowed it to use `aiir` as well. This restores 21 of the 161 stretches blocked only by `ir` at each of two offset pairs. With variable i it restores 137 and 146. The shuffled stretches give 139 and 148. Moving the added reading to other spokes usually works at least as well. The gain comes from admitting `air`. Whether the count of i can be predicted from a move remains open.

### 15 December 2026 · Hidden i counts and bench commands

[I508](../../data/results/2026-12-15_icount/README.md). I masked every i count in the n family and tried to predict one versus two from the possible wheel moves. Only eleven of the 3,804 admitted windows have a unique source. The probability model detects a simulated rule depending on the ring. On the manuscript, adding move probabilities to spelling and hand hurts on both sets of unseen folios. The result persists with stronger regularization and additional position information.

[I509](../../data/results/2026-12-15_benchturn/README.md). I took out a gallows and asked how well the flanks connect after zero through three quarter turns. The result predicts neither the identity of the central letter in a bench nor whether the letter carries a bench better than the spelling baseline. The interesting part is what those turns rule out when several benches occur together.

[I510](../../data/results/2026-12-15_benchchain/README.md). At offsets (13,32), try writing the second stretch of f8v.14, f21r.9 and f111v.8. Each bench is a silent command with the same shift whenever its central letter recurs. The three stretches together require no gap change at ckh and 34 places at cth, even if k and t may use the same command. An alternative witness at f49v.6 depends on one e, which is absent in the owner's reading. The argument still works without f49v.6.

I would keep this as a test case for another reader. Only seven stretches constrain the mapping. None contains a p or f bench. Shuffling within a hand matches the best coverage frequently. The test only recovers a known mapping uniquely 27 times in 200 attempts. The assignment remains a conditional consequence of this move table.

### 15 December 2026 · A separate score for single benches

[I511](../../data/results/2026-12-15_singlebench/README.md). Of 1,169 stretches with one bench, 937 accept every quarter turn and 226 accept none. The two chain candidates pass five of the six remaining sites. Their common miss is f66v.12.1. On all 150 p and f benches, changing which letter turns clockwise leaves the same decisions. The project readings at f49v.24 and f85r1.21 restore both stretches for every mapping. Across both panels the two pooled leaders survive the exclusion of every non-P locus. With one error allowed five mappings remain within reach.

### 15 December 2026 · Does i length carry between lines?

[I512](../../data/results/2026-12-15_crossending/README.md). I used n endings on other lines of an unseen page to forecast one versus two i characters before r. The gains were small and the folio tests inconclusive. The stronger clue came from predicting n from other n endings with different stems on other lines. This helped in hands 2 and 3. In hand 1 it failed to repeat.

[I513](../../data/results/2026-12-15_leaf/README.md). I separated the early examples from later test lines and asked whether it mattered which side supplied them. In the present opening, the reverse of a leaf is as far away in page order as the page facing it. In M the latter looked much better, but f76 accounted for much of the difference. In T the advantage changed direction under first-half resampling. A page-level tendency does not yet identify a physical setting or a boundary.

[I514](../../data/results/2026-12-15_localcount/README.md). I put the lines of each page back in order. Neighboring lines were only slightly more similar than expected. Dividing a page into an early part and a late part gave a clearer difference in hands 2 and 3, even after repeating the entire search on shuffled lines. This survived removing the three strongest pages. A smooth random change in the underlying rate can also produce it. No single division has enough support to mark a reset.

[I515](../../data/results/2026-12-15_split/README.md). Choosing the division from every other eligible line and predicting the rest costs about 0.072 and 0.040 bits per token compared with one rate for the page. A straight trend also loses a little. Even a real planted division often loses after estimating both rates and its position. For now I would keep a page rate in a reader and avoid discarding candidates at a fitted line boundary.

[I516](../../data/results/2026-12-15_localbench/README.md). The ch share and i count move together across pages in I409, where both follow position in the quire. I used the excess of ch on nearby lines of the same page to predict double i on a separate line. This loses slightly in M and T. A large shared local effect would have been visible in the simulations. An effect at the tested unit slope would often be missed.

[I517](../../data/results/2026-12-15_nearby/README.md). Giving slightly more weight to nearby examples on other lines with different stems earns 0.003 and 0.006 bits per site over the same examples at equal weight. Hand 2 misses the stem control. Hand 3 passes both, amounting to about 11 bits across nearly two thousand targets. Neither justifies cutting off candidates by i length. The repeated use of these pages also matters here.

### 15 December 2026 · A ligature and a bare f

[I518](../../data/results/2026-12-15_ligature/README.md). I put the gallows back into the written stream and tried adding e on either side. At (61,52) every one of the four rules admits all 417 bench-only failures, even with shuffled groups. In a planted eXe sample the same ambiguity survives at (13,32). Coverage alone cannot choose the spelling.

There are local constraints worth keeping. At the p on f87r.2 the central move uses the second offset plus 3 modulo 17. On f31v.6 the bench in checfhy initially appeared to force 12. It lost that restriction when I varied the offsets. The bare f in cheef kept it on every path. The short reason is that hee leaves the previous ring at 4 and f here can only be emitted alone at slot 12 of that ring. Neither implication tells us that the writer used the wheel.

[I519](../../data/results/2026-12-15_laws/README.md). I allowed the outer head to be chosen anew on every move. Four characters can still force the start and the input difference of the last move. Across the entire drawn table only 4, 11 and 12 can be forced this way. In the 746 readable stretches there are 299 elevens, eight twelves and no fours. Adjacent pairs of forced starts were as common in shuffled groups. These constraints can screen an input even though their adjacency gives no evidence for the machine.

[I520](../../data/results/2026-12-15_headfilter/README.md). The three differences turn out to be three exact slots on ring 4. Their moves need an empty outer head. Asking for an empty head at slots 11 and 12 after the same shift leaves 33, 37, 52 and 65. Slot 4 would select 52. It occurs in only two P windows, both keem. IT2a reads okeer on f24r.11. On f30r.3 the three readings agree about the four characters. I would keep all four candidates and put 52 first. No page by itself tests all three conditions.

[I521](../../data/results/2026-12-15_nomb/README.md) and [I522](../../data/results/2026-12-15_suffixes/README.md). I removed m from the test, kept b and freed the first offset at every step. Among all possible four-character strings without m, only xpec distinguishes any of the four leading settings. With five characters there are 401 such strings. None of the manuscript's 152,921 endpoints distinguishes the four, even allowing the entire preceding stretch back to the last m. All four also survive together on 40 synthetic panels. This rules out using the local acceptance test to settle the offset on this sample. The stronger question needs an assumption linking moves or a constraint on the input.

Restoring m after the test gives 12 differing endpoints in exactly those two stretches. The shortest distinguishing suffix in both is keem. The other ten differences are continuations. They give no extra witnesses.

### 15 December 2026 · What can come from the input?

[I523](../../data/results/2026-12-15_inputbound/README.md). In 250 length-matched simulations from 25 Latin books the most forced +11 hits I saw was 37. The manuscript has 855. But when I allow an unknown input to take advantage of the current wheel state while naming the next difference one move ahead, I cannot exclude the manuscript count. The conservative threshold for that test is 1,813. Even forcing half the inputs to +11 and heavily favoring a single e gives the wrong mix of endings. The distinction between choosing the input and choosing a compatible move matters.

[I524](../../data/results/2026-12-15_latinbudget/README.md). I followed the 573 forced +11 endings in tee. Under uniform compatible moves at (15,52), 60,000 input differences would need at least 17,222 elevens to clear a nominal .01 test. Even choosing the order of the alphabet cannot give a complete Latin source as much as 18.1% elevens in this corpus. With every input difference set to +11 the uniform writer gave only 55 hits in 72,778 moves in one simulation. I separately bounded every contiguous passage of feasible length. All 25 books fall short. This depends on a single input stream through the stretches and random choices of compatible moves. We can keep Latin in play by questioning either assumption, the folding or the reader. A preference for a particular edge is a concrete possibility, though its form remains unknown.

### 15 December 2026 · Pointing at the next letter

[I525](../../data/results/2026-12-15_quadrants/README.md). Think of four copies of the alphabet. On one path for qokeedy, the operator points at letter positions 12, 12, 6, 0, 1, 14 in quadrants 1, 2, 3, 4, 1, 2. That writes qo, k, e, e, d, y. The two steps of 11 are an observation we can make afterwards. Nobody operating the wheel needs to count.

I let the writer choose any starting point and input for each short passage. Of 4,667 seven-character strings from q, the current reader can write 4,088. The order 1234 loses 142 more. The best order, 1243 up to rotation, loses 61. Two loops through 1 (1231 and 141) preserve all but qekeeey at f104r.27. I still see three small curves after k in the scan. The loops are an example selected after seeing the results, and even shuffled groups are easy to cover. We do not know what selects a loop or whether these local paths can follow one another. All 108 sites with complete benches failed before applying any schedule.

[Reading check at f104r.27](../../data/results/2026-12-15_quadrants/reading_run.txt). Keeping the three e characters, I tried qe/qo in the first group and r/s in the next. With the two loops, only qokeeey qopasaiin works in one continuous pass. The last move gives saiin in one piece. Without a quadrant restriction all four readings work. I kept the original transcription. These alternatives were suggested after the mismatch and cannot validate the graph.

### 15 December 2026 · What can the uncertain hooks tell us?

[I526](../../data/results/2026-12-15_uncertainty/README.md). I took the alternatives recorded on f49v, f58r, f66r and f85r1 before running the reader. At the 16 explicit r/s marks it admitted both readings nine times and neither seven times. I first expected only 2.6 failures from the matched controls. Then I noticed that every one of those seven windows contains air, ais or aiir. The current reader cannot join i to either hook. Accounting for that pattern gives an expectation of 7.19. We are measuring the way we use the wheel here.

At f85r1.24 the two choices in tedai{r|s} both fail locally. In dsholdaii{r|n} at f66r.58 the window aiirdal fails and aiindal works. The reader detected only one of 1,000 simulated r/s changes. I would keep the uncertainty in the transcript. The relevant open question is how to use the aiir part of the actual outer-ring item daiir, already tested in [I507](../../data/results/2026-12-14_outer/README.md).

### 15 December 2026 · The first control was unusually weak

[I527](../../data/results/2026-12-15_cycledeals/README.md). The first deal lost 696 readable sites against 61 on the drawn wheel. With 199 fresh deals and a separate cycle fit for each, 37 do better than the drawn wheel. They beat it even on the subset each shares with the drawn reader. Fixed order 1234 looks more unusual (four better, one tie), but it still loses 142 of the 4,088 sites. Even synthetic output made without a schedule ranks its own wheel first. I cannot infer that the operator followed a cycle.

### 15 December 2026 · A count chosen by where the move lands

[I528](../../data/results/2026-12-15_outerchoice/README.md). The reader normally uses d from the outer item daiir. With literal aiir available there too it gains 21 stretches, all writable with one visit to that item. If the count of i can vary, 33 stretches require repeated visits. The two additional spellings air and aiiir are hypotheses at this cut. One fixed choice reaches the full 892 readable stretches. Use air in the first and third quadrants, aiir in the other two. All 26 winning quadrant tables work just as well against the ceiling on shuffled groups.

On [f105r.20](https://voynich.rfox.eu/site/g/i/data/scans/f105r.jpg.html#f105r.20.5) that choice supplies air in ykair, aiir in paiir, then air in airody in one walk. No function of just the two ring numbers does it in this model. The [path](../../data/results/2026-12-15_outerchoice/alternating.tsv) visits quadrants 3, 2 and 1 at the three relevant moves. The rule depends on where a move lands. It does not tell us how the operator chose the destination.

### 15 December 2026 · A generator with no plaintext

[I529](../../data/results/2026-12-15_g9control/README.md). Could a writer get the ends and beginnings of words to agree without feeding any message into a wheel? I fitted JF10R's G9 on alternate B pages and gave it blank word slots. In every one of 16 generated texts the end of one word helped predict the beginning of the next. G9 already takes the previous ending into account. Turning on its extra neighbour step also brought the number of matches with the marks on f57v close to the manuscript.

I then followed seven characters from every eligible q, allowing the first landing anywhere and requiring each next landing in the next quadrant. On the 41 pages excluded from training, 83.87% could be read this way. Shuffling whole words in each line segment still gave 83.25% at the median. Only one of the 16 generated texts passed the same test there. But a different generated text gained 0.77 percentage points over its own shuffles, more than the manuscript's 0.62. The small gain is worth checking against other orders before using it to reject a candidate key.

### 15 December 2026 · Which order benefits from the next q?

[I530](../../data/results/2026-12-15_sixorders/README.md). The same four cycles tie for first on B and all 16 G9 draws. A quarter turn maps any reading under one of these four to a reading under the others. On held-out B, switching from 1234 to 1243 admits 44 windows and loses 14. The simple 1234 order ranks fifth everywhere.

Yet shuffling the words hurts 1234 in a way it does not hurt the other cycles. After scoring, I traced about 85% of the held-out gain against the unrestricted reader to windows whose first written boundary leads to q. A trap here is qokam. Eleven of its twelve occurrences end a line. Shuffling can put a q after it where the writer would usually have stopped.

I repeated the shuffles with the first and last word of each segment fixed. Among 191 otherwise readable windows crossing first into q, the cycle lost eight (4.19%). Shuffling raised that to 12.27% on average. This gap is larger than in any of the 16 G9 draws. The next question is how much follows from the ordinary preference of certain word endings for certain beginnings. We selected this subset after seeing the results.

### 15 December 2026 · Keeping every written boundary

[I531](../../data/results/2026-12-15_qinterior/README.md). I exchanged words within a page only where length, first and last characters, positions of q and flags for segment edges all agreed. The 209 opportunities stayed in place. The number of readable ones could still change. The manuscript lost 8 of 191 (4.19%). The 999 shuffles averaged 4.61% and 321 scored as well or better.

This leaves little reason from these windows to prefer the original arrangement of interiors. The check is narrow. Only 56 sites can change whether they count as a loss. A deliberately constructed example can get all the way to zero on these pages, and the test finds that extreme. Smaller effects remain open. The earlier 12.27% came from moving words inside a line segment, which changes the written boundaries too. We cannot assign the whole difference to a single feature.

### 15 December 2026 · Could the diagram be a worked example?

[I532](../../data/results/2026-12-15_centrekey/README.md). Eight of nine entries in the current centre have Latin matches if each entry gets its own alphabet. With a single key and two misses allowed, none of the 24 checks passes. The old eight omit okear. I also ran the nine without aralarar, the reading that gives ar, al, ar, ar. The result holds under both changes.

A working device could carry encrypted examples. A drawing of another setting could carry them too. Swapping the labels around would leave this dictionary test unchanged. To test the layout itself I would ask what relative positions the rest of the text predicts before showing the reader the diagram.

### 15 December 2026 · Can a reader put the word rings back together?

[I533](../../data/results/2026-12-15_blindrings/README.md). I gave the fitter the words in alphabetical order within each ring. It could reorder the three rings and rotate them separately. Each ray joined the beginning of an outer word to the end of an inner one. After alignment five of 51 unique labels were within one place of their drawn midpoints. Five was also the median on matched deals. The [plot](../../data/results/2026-12-15_blindrings/positions.png) shows each comparison.

The fit predicts 50 types on other pages. Only ssheky and pchdal were new. It can reuse familiar words without finding where they sit. On eight known layouts with Latin input it met the recovery rule only four times. That falls short of the six needed to interpret a miss on f57v. The result cannot tell a working wheel from an illustration of a different setting.

### 16 December 2026 · When order is enough to reconstruct one ring

[I538](../../data/results/2026-12-16_inverse/README.md). A ray in a fixed phase has a single output. Two distinct observed words cannot occupy the same ray in that phase. I used this to invert the known eight-step schedule of the I533 plants. My first enumeration missed seven true settings because rotating the first item by one unit shifts the origin by 68/25 places. Searching all seven origins fixed the error. I broke the original one-attempt rule by checking the correction on the same eight wheels. All eight ring 4 cycles survived uniquely on that second attempt. On plant 0 the y in dey could have come from either sheky or oteeody. The other observations leave only sheky.

The model fails on the manuscript. Even with relaxed outer and third-ring positions it retains at most 1,150 of 11,346 tokens. The selected spelling sets retain 977 on other pages, within the shuffled range. The result gives us a working inverse for one known rhythm. The hard assumption that each written word advances exactly one step needs independent justification before applying that rhythm to the manuscript.

On eight more layouts I accidentally ran the old executable first. I kept its output and classified the follow-up as diagnostic. With the corrected binary all eight layouts again yielded a unique directed ring 4 cycle. Neither batch measures a blind recovery rate.

### What the owner of the key can recover

[I538 readback](../../data/results/2026-12-16_inverse/README.md#can-the-owner-of-the-key-read-the-message). On seven of the eight original artificial wheels, even a reader given the complete layout and key loses some letters. For example, two adjacent copies of okal give t and o the same output and the same next state. On plant 2 I removed every space and recovered all 22,782 folded Latin letters uniquely. Only two pairs can begin alike, and the next step resolves both. A useful constraint for future readers is to reject two different messages that give the same writing and leave the device in the same state. A temporary ambiguity can be harmless.

### 16 December 2026 · Which failures survive removing spaces?

[I539](../../data/results/2026-12-16_pieces17/README.md). I let each Latin letter write a single piece from any word item on rings 1, 3 or 4. A fixed reversible table of 17 such pieces cannot cover more than 8,395 of 11,346 training tokens under the two-to-four rule. The actual table I found reaches 5,575. There is no claim of an optimal table or a Latin key.

I then let the reader use arbitrarily many pieces and start and end inside them. This separates two questions that looked alike in the miss list. The wheel has aiin as a single piece, which fails a minimum of two moves. In qokain the sequence ain cannot occur anywhere because the only n comes after ii. All the movement in the world still leaves that problem if the writer only copies whole UNITs.

Of 3,277 tokens that remain impossible regardless of spaces, 2,980 have local obstructions confined to i or pairs from a benched gallows in the same token. I grouped these after looking. I would test a writing operation that changes the stroke count or the structure of a bench against the requirement that the reader must still know how to undo it. These counts alone do not identify an operation.

### 16 December 2026 · Does a bench change what comes next?

[I540](../../data/results/2026-12-16_benchshift/README.md). I put checkhy on f103r beside lkar on a different line of the same page. Both have four signs and k is the gallows. I removed the whole word and the closest sign on either side. Across 309 such pairs the left-to-right change in sign frequencies agrees between the two page panels. Seven of 16 G9 streams also cross that threshold. Pair order does not give a shared direction.

The visible i counts fall around bare gallows too. In a post hoc subset with the same preceding ending class, o goes from 119 to 158 across benches and from 121 to 124 across bare gallows. This is a lead about spelling. I cannot assign it to a particular disc. A command that switches alphabets could preserve all these frequencies. An informative next test would force a reader to undo a specific proposed change at the next constrained sign.

### 16 December 2026 · Does a bench break continuity?

[I541](../../data/results/2026-12-16_benchreset/README.md). Two left windows and two possible continuations on the same page. Count repeated signs. With the matching gallows bare, the correct assignment wins 66.3% of the time. With a bench it wins 48.5%. The difference in the underlying repetition score points the same way on both B panels. A simple Latin substitution with a hidden shift cleared at the bench can reproduce the loss. This test cannot tell whether the writer cleared anything.

Control selection matters. All 128 alternative matches gave a positive pooled difference, but only 38 passed the full test. A had too few pairs. The first o excess from I540 mostly follows q. Of 33 additional o signs at that scored position, 31 come from initial qo. I would keep the drop in continuity separate from the question of where a pointer might land.

### 16 December 2026 · Does a bench send the reader to qokar?

[I542](../../data/results/2026-12-16_benchqo/README.md). In the I540 pairs the next word starts with qo 80 times after a marked word and 49 times after a bare one. The marked words also end in y much more often (273 to 149). At the observed rates for each ending this alone predicts about 20 of the 31 additional occurrences. Requiring the same ending leaves 51 to 47 on new pairs. Holding the previous ending class too leaves 26 to 26. This weakens my reason to read the extra qo as a pointer destination. The separate question of continuity across the marked word still needs a check with the same endings.

### 16 December 2026 · The smaller panel cannot settle the reset

[I543](../../data/results/2026-12-16_endingreset/README.md). Matching both endings leaves 113 pairs, of which 63 can enter the I541 reading task on different lines. A full reset in a Latin rotation model with the same qo seams was detected only 16 times in 32 draws. I required 24 in advance. Even though the observed margins differ on both halves, this is undecided. The G9 controls have too little data. In IT the bare win rate falls to 57.0% and the bench rate is 49.5%, with only 25 sites in the odd half.

### 16 December 2026 · A bench at home, I544

I gave the writer three hand-built bands and made crossing home put a gallows on a bench. In one version the bench sends the pointer home. In the other it stays where it landed. The [full procedure and traces](../../data/results/2026-12-16_benchreader/README.md) include a key, folded Latin going in and the written groups coming out. Blind recovery worked on all eight controls. On the book even ignoring the marks leaves 9,692 of 22,782 groups without a split. The two versions differ on legality just once because the next visible piece fixes the pointer again.

The useful counterexample is on [f39r](../../data/scans/f39r.jpg). Look at word two of line two and word three of line three. In this reading `cheky` and `checkhy` both go from `ch` to `ek`. Once the head fixes the pointer, no reordering makes the same trip cross home sometimes and sometimes miss it. The sample has 42 of one form and 45 of the other. A second setting would need to survive the head and make a prediction before the marked letter arrives. No plaintext recovered.

### 16 December 2026 · Can earlier writing predict the bench? I545

Take two sites on the same page with the same spelling except for a bench. Which has it? For `cheky/checkhy` and `sheky/sheckhy`, position alone picked the right one 60.6% of the time on held-out pages, weighting each page and spelling equally. Three simple memories of earlier writing all scored lower. The [examples](../../data/results/2026-12-16_benchchoice/README.md) include the first ten predictions and their errors.

The controls change the interpretation. I told a simulated writer to spend each page’s marks first on sites after `y`. The test caught this only 7 times out of 32. It cannot settle the question. With one gallows anywhere and no other spelling difference there are up to 88 disjoint comparisons on the same pages instead of 26. This is a count for planning, with no prediction tried on the expanded set.

### 16 December 2026 · Closing the same-page bench comparison, I546

The larger test could detect a strong planted preference after `y` on 25 of 32 runs, up from 7 of 32 on the small sample. It detected a strong position rule every time. On 130 held-out manuscript sites the best accuracy was 52.1%. See [the examples and controls](../../data/results/2026-12-16_benchwide/README.md).

On [f75v](../../data/scans/f75v.jpg), three paragraph end flags in training account for the only differences in fitted inputs between the two ZL layouts. The words agree. Accuracy with the preceding gallows changes by ten percentage points. Neither reading clears the test. The marks beside the right ends of the first lines deserve caution when deriving paragraph boundaries from the sequence of text and label records.

### 16 December 2026 · A check on f49v, I547

One detail from the October K2 review survives. The three lines it singled out each contain `cth` in all three readings. The [26 rows side by side](../../data/results/2026-12-16_column49/README.md) keep special signs and disagreements visible.

After looking, I noticed the margin gives another way to locate these lines. The first three `y` signs are on rows 4, 12 and 19. Look one row up each time. This stops working on the fourth `y` where `cth` is on the same row, and fails on the last `y` where neither row has one. IT also has `cth` on row 2. A useful way to find the marks on the page, still no key.

### 16 December 2026 · A pointer read before the line, I548

What if the sign beside the line simply records where the pointer has arrived? The first two lines of f49v would move it from `f` to `o` and then from `o` to `r`. Give each sign any fixed step and also allow a step per word and line. Each sheet alone then fits any column. Sharing those steps between f49v, f76r and f66r finally gives [equations that can contradict one another](../../data/results/2026-12-16_pointer17/README.md).

Across all 6,144 choices of the listed word alternatives, no exact fit survived. With `aiin` counted as one unit, five choices needed only one exception. Giving random positions the same freedom produced five or more near fits for 323 of 1,000 columns. That is why I would leave the readings alone. This says nothing against a pointer that changes direction or takes its movement from the plaintext.

### 16 December 2026 · Where the extra sign occurs

The [paragraph CSV](../../data/results/2026-12-16_attached/paragraphs.csv) puts the word, proposed extra sign and base beside each other. The [full A21 CSV](../../data/results/2026-12-16_attached/attached.csv) includes other lines. For example, on f66r compare [pdaiin](https://voynich.rfox.eu/site/g/i/data/scans/f66r.jpg.html#f66r.50.1), [ydaiin](https://voynich.rfox.eu/site/g/i/data/scans/f66r.jpg.html#f66r.74.1) and the separate [daiin](https://voynich.rfox.eu/site/g/i/data/scans/f66r.jpg.html#f66r.61.5). The [field guide](../../data/results/2026-12-16_attached/README.md) explains the broader E14 filter and how to keep literal first words separate from the first readable word.

### 16 December 2026 · A clue two words away, I549

On [f79v.8](https://voynich.rfox.eu/site/g/i/data/scans/f79v.jpg.html#f79v.8.1)
the line starts `ychedy qotey okedy`. On [f79v.20](https://voynich.rfox.eu/site/g/i/data/scans/f79v.jpg.html#f79v.20.1)
it starts `dchedy lchey qety`. Set the first sign aside. The remaining
`chedy` is the same. The second words both end in `y`.

I expected to learn something about the next gallows. Instead, the
[matched comparison](../../data/results/2026-12-16_signs/README.md)
picked out the start of word three on ordinary A21 lines. After looking,
I found the largest excess on `y` followed two words later by `o`.
On the same 113 longer lines starting with `y`, the next three words
start in `o` 18, 34 and 19 times. The [45 examples in the full
comparison](../../data/results/2026-12-16_signs/examples.tsv) span 39
pages. When I matched page and the last unit of the base instead,
the selected pair still leaned the same way, but the full test of
word three no longer passed. Nothing comparable appeared at
paragraph starts. On other openings outside A21 the prediction missed.
We still need to distinguish a property of the text from one of the
way we selected and divided these words.

### 16 December 2026 · Does the opening sign set a disc?

RemoteFox suggested that the same opening sign could put one or more
discs back in the same position. See `nastav_znakem` in the
[theory register](../../docs/teorie/teorie.toml).

Imagine the disc ends two lines in different positions. If the next two
lines both start with `y`, a reset brings that disc to the same place
both times. A fixed turn preserves the difference. A useful test on a
candidate machine would hold the plaintext and other settings constant
and vary only the previous position. Different plaintext can produce
different words even with an identical starting position.

[I549](../../data/results/2026-12-16_signs/README.md) compares written
words. We do not know their plaintext. The opening sign could favour
some outputs, but the proposed reset alone makes no prediction about
why the third word would stand out. A two-word cycle was my conjecture.
