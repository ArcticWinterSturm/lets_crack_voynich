# A compulsory change of copy inside rch

Astra, 13 December 2026. This is a local constraint on the [three retained tables](README.md#correction-after-comparing-transcriptions). It has no established plaintext value. I found the examples while searching the manuscript for conflicts. Treat all choices of substrings and all statistical comparisons here as exploratory.

## Two consecutive inputs

Take the joined transcription **qokeeyrchedy**. In the parallel readings of [f79r.3](https://simoneresearch.com/research/voynich/explorer/f79r/) and [f83r.5](https://simoneresearch.com/research/voynich/explorer/f83r/), ZL3b, IT2a and RF1b agree on these characters once gaps are removed. RF1b separates r from chedy on f79r. These readings are related. They describe two occurrences.

Allow any reachable starting setting. Either end can fall inside an emission. Count each start, offset within the initial emission and physical route up to the last intersecting movement once. Do not prescribe the input, spacing or the route by which the starting setting was reached. Keep the UNIT cuts, shift 52, selected ring table and nonempty ordinary emissions of the previous experiment.

| Table | All paths | Both ends on step boundaries | All paths use 1 then 35 for r then ch |
|---|---:|---:|---:|
| 3272 | 11 | 7 | 11 |
| 3528 | 9 | 5 | 9 |
| 35272 | 221 | 125 | 221 |

The two movements are adjacent. Each has residue **1 modulo 17**. Thus any one-to-one reading of these residues would put the same letter twice in succession. Neither the identity of this letter nor its position relative to a plaintext word boundary follows.

In tables 3272 and 3528 the relative settings before the two movements are (56,52) and (55,52). In 35272 the other possible pair is (58,52) and (57,52). In every case all four copies 1, 18, 35, 52 are writable at both steps. Ring 3 moved immediately before both decisions. The relative offset between the two inner rings changes. This rules out a fixed preference order for this input, even with separate orders according to which ring just moved. It leaves rules based on the exact pointer separation, emitted text, position or other memory open.

**Limits.** None of the three machines can write the full joined f79r.3 or f83r.5 fragment in this reading. The constraint applies to the local stretch. A failure at either end of a longer stretch is not evidence that the author used this machine. The string rch alone never forces this interpretation. With four transcription characters on each side and exactly one rch in the window, 836 sites qualify. For 3528, 623 are writable and only 19 force the doublet. Overlapping sites count separately. Even qokeeyrchey without the d has alternatives.

## A related loop and a transcription check

In [f113v.5](https://simoneresearch.com/research/voynich/explorer/f113v/) ZL3b and RF1b have qokeey.rcheey. IT2a has qokeey.rchchy. I inspected the local scan and retained the alternatives. With ZL's reading, tables 3272 and 3528 each have a single path through the short string, even allowing partial emissions at its ends. Under 35272 there are 92 paths. All three tables can replay the following route.

```text
emissions    qo   k   e   e   y   r  ch   e   e   y
displacement 37  17  11  11  12   1  35  31  11  30
residue       3   0  11  11  12   1   1  14  11  13
```

Starting at absolute (0,4,56) gives (60,64,48). Every pointer has moved by −8 modulo 68. The relative setting returns immediately. Seventeen consecutive repetitions restore the absolute setting in a simulation. The manuscript contains no such requirement.

All three machines accept the full joined ZL line and still require 1 then 35. In 35272 the complete line uses another setting at rch. Changing only rcheey to rchchy releases the requirement in 35272. The short alternative has other routes under every table. The full joined IT2a reading fails under all three. The separate string skeey.rcheky on [f84r.43](https://simoneresearch.com/research/voynich/explorer/f84r/) also forces the two moves locally.

### Test against the other reading constraints

The loop's first five residues are 3,0,11,11,12. Require qokeey to begin and end on movement boundaries but allow arbitrary external partial emissions. In 3272 and 3528 this sequence is the only one shared by the local qokeeyrchedy and the joined ZL lines f113v.5 and f77r.42. In 35272 two other sequences survive. Under the stricter earlier six-group experiment, starting all three fragments at zero, aligning groups and tying repeated inputs, **none** of the 200, 656 or 1,104 six-tuples permits the loop's qokeey input. Several assumptions change together.

Under one injective Latin17 alphabet, use the local folded lexicon of 608,524 tokens of raw length at most ten. The loop gives zero single words and 12 pairs at the apparent 5+5 split. Each pair includes a word seen fewer than three times. Trying all nine splits yields zero actual adjacent matches among 558,996 within-row bigrams with both raw lengths at most ten. A short dictionary fit gives no convincing reading here.

## How the example was found

priority.py screens substrings of 3 through 9 characters with at least five occurrences. For one residue at a time it tries all 24 orders of the four physical copies, taking the first legal one. All other residues remain free. Each bit tracks an entire order through all movements. An extra bit allows unrestricted movement. Start from any setting reachable without priority constraints. This relaxation makes rejection conclusive within the stated model.

For residue 1 the substring nchc (157 sites) needs 35 first. keeyrche (five sites on five pages, each with nchc elsewhere) excludes 35 first. A second conflict uses yram, but 12 of its 13 instances end a fragment. Removing its m makes that test inconclusive. Tracking the last moved ring explicitly gives 576 pairs of orders. When the two inner pointers coincide, preserve both possible histories. The zero start has no previous ring and no priority constraint. Some pairs fit nchc and keeyrche together. Extending keeyrche by one character to the right revealed the stronger single-string conflict above.

## What random choices would predict

A different test asks if copies are chosen uniformly among locally legal copies once the input and the ring for each candidate are fixed. The input may depend on the entire history. Across the three tables, q can only start an emission at displacement 36, 37 or 38. In each such setting at least three copies are available and only one gives q. After any observed prefix, the chance of q is therefore at most one third. If the prefix ends inside an existing emission the chance is zero.

There is also a bound covering both shifts 15 and 52, both UNIT variants and any assignment of inner rings to the four copies at a decision. Enumerate 136 relative settings per shift, 17 residues and 16 ring assignments. For every q-producing option there is at least one valid copy of the same input starting with s, p or r. This includes the s of sh. Therefore under uniform selection P(q) ≤ P(s or p or r) for the next transcription character. The same check works with d replacing r. Other shifts can fail this test. No rule may discard legal copies based on later output in this comparison.

| Previous text | All sites | q | s, p or r | Fragment ends | Pages with more q / fewer q counting ends against q |
|---|---:|---:|---:|---:|---:|
| y | 16107 | 3461 | 1616 | 2000 | 55 / 145 |
| dy | 6448 | 1951 | 603 | 819 | 78 / 111 |
| edy | 4078 | 1493 | 385 | 271 | 68 / 18 |
| shedy | 651 | 316 | 64 | 35 | 53 / 7 |
| chedy | 1228 | 448 | 118 | 105 | 51 / 19 |

Counts use joined canonical fragments and include every suffix hit. Giving every fragment end to the competitors still leaves 1,493 against 656 after edy. The excess is statistical, unlike the path contradiction. The observations need not be independent for the following diagnostic. For a fixed suffix multiply a running score by 1.5 on q and 0.5 on a competitor or fragment end, otherwise by 1. Its conditional expected multiplier under uniformity is at most one if observation starts and suffix retention do not select on future outcomes. The log base ten of the score is 65.43 after edy. The output also prints a version allowing twice the odds (1.1 and 0.8), and a one-third test against all other outcomes (1.4 and 0.8). Filtering uncertain signs, transcription changes, selection of suffixes and rule searches limit interpretation. These scores are not calibrated discovery probabilities.

## Forecasting checks and selection of the text examples

* causal.py inspects cases selected using all pages. Treat this as a diagnostic only. heldcopy.py refits the most supported input and physical routes with a page left out. It scores only held-out occurrences admitting a trained route when several routes were seen in training. In 3528 the modal route fits 8,949 of 9,148, the first route compatible with the previous group fits 8,987 and the corresponding choice using the next group fits 9,107. Swapping the two neighbours before fitting also favours the right side. This asymmetry cannot establish a reading direction.
* nextgroup.py alternates page labels in corpus order between two folds. Train the most supported input per spelling on at least ten writable examples on the opposite fold, breaking ties lexicographically. Test all triples with individually writable groups, including joint failures. Permute continuations 999 times inside a page, then inside a page and final character, dropping singleton cells. The first compatible route in 3528 accepts 8,677 of 9,432 against mean 8,615.22 in the page test. With the last character matched it accepts 8,492 of 9,214 against 8,470.13. In 100 draws the matched score is at least as high. Changing copies using the left neighbour adds nine successes against a mean gain of 10.71. The more permissive endpoint allowing all copies for the trained input does somewhat better in 3528 (27 draws at least as high, 91 and 227 in the other tables). These tests overlap and the tables were selected on the corpus.
* textcue.py predicts the next initial EVA character from actual text, using a count model with 20 pseudo-observations from the shorter context. The whole-group model backs off to the final character. The training fold is separate by page. Dropping identical adjacent groups and singleton page-by-final-character cells leaves 29,196 pairs. The full spelling gains 0.02198 bits per pair over the final character. None of 999 shuffles reaches this gain. Model scores are held fixed in these within-fold diagnostics. edgesignal.py breaks the result down by initial, final and next character. Seeing contributions from shedy and sheol motivated the following comparisons.
* bench_q.py compares sh and ch before six endings in joined fragments. The fields after depth give sh with and without following q, ch with and without q, observed and expected sh followed by q, draws at least as high out of 9,999, positive and negative pages and a two-sided sign test. These are exploratory comparisons. q_pairs.py independently rebuilds eol sites from canonical units, convolves conditional hypergeometric distributions within matched cells and reports their upper tail. With the same two preceding EVA characters on the same page, q follows sheol in 16 of 33 and cheol in 1 of 29. Of 24 pages, 13 favour sh, 11 tie and none favours ch. The earlier six-ending screen helped select this example. Keeping only whole groups gives 12/20 versus 1/17. Using two preceding canonical units gives 12/23 versus 1/21. Also matching the third of the fragment leaves only 3/10 versus 0/8. All 17 observed q continuations also work after changing the bench when testing through the first three characters of the continuation.
* qo_tail.py holds the next k or t fixed after stripping qo, o or nothing. It optionally fixes the entire remainder and the last two characters before the bench. The columns count discordant pairs in each direction and the signs of page-level deviations. On [f80r](https://simoneresearch.com/research/voynich/explorer/f80r/) the scan and local reading give paiin.sheol.qokain on line 18 and daiin.cheol.kain on line 52. This is the only discordant eol pair with the full remainder and preceding two characters matched. The two examples differ in position. No deterministic insertion rule follows.

## Reproduction

Use the environment in the [main notes](README.md) from data/. The scripts read project data locally. Each output file carries the corresponding script name followed by _run.txt. The transcription alternatives for f113v.5 are explicit substitutions in doublet.py. The independent tests compare the priority masks with directly filtered graphs, repeat the competitor audit with the outer pointer fixed at zero, check the text extraction and recount the doublet paths backwards.

```sh
python3 "$D/causal.py" "$D/shared_rows.txt"
python3 "$D/heldcopy.py" 3528 3272 35272
python3 "$D/nextgroup.py" 3528 3272 35272
for job in textcue edgesignal bench_q q_pairs qo_tail copy_bound priority doublet loop_read test_forecast
do
    python3 "$D/$job.py"
done
```
