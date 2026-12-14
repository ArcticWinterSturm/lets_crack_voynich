# Can each repeating group have one input?

**Description of local conflicts** for the three [retained rules](README.md#correction-after-comparing-transcriptions) under exact readings, local group boundaries and a nonempty output at every movement. A single genuine empty step repairs a specific conflict on f104r.17. A general rule for taking that step remains unknown.

## Count the failures before intersecting

Start with the unmodified canonical first reading, including dubious gaps, as in the offset search. There are 2,231 distinct repeated groups with 30,150 occurrences. At each occurrence ask for all paths writing the immediately preceding group, the target and the immediately following group. Start in any reachable setting. Complete a movement at each group boundary. A missing neighbour at a fragment edge imposes no constraint. Do not prescribe either neighbour's input.

Exclude sites that fail this test before any equality is imposed. For each spelling with at least two eligible sites intersect the possible target sequences across sites. The first intersection uses movement residues modulo 17, the second requires exactly the same physical movements. Each site has its own setting. This is a local necessary condition for a common reading. The retained sites are a selected subset.

| Table | No standalone path, types | Fewer than two eligible, additional types | Tested types | Common input | Unique common input | Common physical movements | Must vary copies |
|---|---:|---:|---:|---:|---:|---:|---:|
| 3272 | 426 | 322 | 1483 | 1268 | 142 | 1243 | 25 |
| 3528 | 426 | 321 | 1484 | 1275 | 135 | 1251 | 24 |
| 35272 | 421 | 329 | 1481 | 1222 | 133 | 1197 | 25 |

For 3528 the occurrence counts are 4,119 with no standalone reading, 6,262 with an unreadable neighbour, 210 with incompatible neighbours and 19,559 eligible. Of these 19,284 belong to tested types. Even choosing the best common input independently for each such type leaves 628 occurrences uncovered. Only 610 types have every occurrence eligible and 594 of them have a common input. Among the 332 types with at least ten eligible sites, 180 have a common input. In particular chedy has 363 eligible sites and the best input fits 318.

[Full counts](shared_run.txt). Columns of [shared_rows.txt](shared_rows.txt) are table, spelling, frequency, eligible frequency, number of page labels among eligible sites, common residue sequences, common physical sequences, best residue coverage, best physical coverage and lexicographically first common residue sequence or a dash. Counts include spelling matches across rather than within individual hands.

## What survives all three rules?

35 spellings have the same unique common input in each rule. Nineteen have at least ten eligible sites under each. Some routes can be written entirely on one inner ring, so these results can also reflect the available pieces. Examples from [copies_check_run.txt](copies_check_run.txt) follow.

| Group | Common input | One physical sequence | Inner ring |
|---|---|---|---|
| qokal | 4 6 9 | 38 23 43 | 3 |
| qokar | 4 6 1 | 38 23 1 | 3 |
| qotaiin | 3 14 7 | 37 31 7 | 4 |
| ytaiin | 13 14 7 | 30 31 7 | 4 |
| ykeey | 13 0 11 11 13 | 30 17 11 11 30 | 4 |
| yteey | 13 14 11 11 13 | 30 31 11 11 30 | 4 |

For contrast, at table 3528 the unique input of choty is 1 7 14 13. Six eligible sites force movements 35 7 31 30, seven force 35 41 31 30 and ten allow both. The middle alternatives differ by 34 places. With the same table qokchy has two sites forcing the last movement 7, sixteen forcing 24 and 37 allowing both. Both spellings occur together on f7r.8. The window deeeese choty qokchy fails when both local assignments are imposed simultaneously.

A folded Latin word for ykeey and one for yteey would need the same first and last letter and the same doubled letter, with distinct second letters. The only dictionary forms with this pattern are traat, eduue and iussi. No pair works. The inferred qokeeey sequence would require three consecutive identical letters. No such entry of the required pattern was found. These objections concern one dictionary word per group and an injective alphabet, not Latin in general.

## Controls

In [flanks.py](flanks.py) remove all spaces and look for the spelling even inside longer groups. Keep movement boundaries only around the target. Neighbouring context extends 3, 6 or 9 canonical characters in each direction, clipped at fragment edges. Allow incomplete movements at the two outer ends. Columns give table, spelling, flank length, all occurrences, eligible occurrences, original input coverage, number of common inputs and best coverage. At width 6 and table 3528 the ykeey input covers 65 of 65 eligible sites, but yteey covers 33 of 34. Exact uniqueness is conditional on segmentation.

In [compare_context.py](compare_context.py) resample eligible left and right neighbours as pairs, without replacement within each page and fragment-edge class. Preserve the number of eligible sites by class. The pool includes the observed sites. For each of 199 draws repeat the intersection. Columns are table, spelling, eligible sites, sites in strata where the chosen input can fail, draws retaining it, draws uniquely retaining it, draws with any common input. At 3528 the observed ykeey input survives 157 draws and yteey survives 190. The qokal and qokar inputs survive only 8 and 6 respectively. These are exploratory controls on types selected for observed uniqueness. They are not calibrated significance tests. In a direct ending choice with the exact two routes, 146 of 147 eligible qokal contexts and 121 of 122 qokar contexts admit both endings. [Pair comparison](pair_context_run.txt).

## Two simultaneous tests

coexist.py checks each pair of assigned targets up to five positions apart, including the groups between them and one outer neighbour on each side when present. The same locus can contribute overlapping tests. Of 77 otherwise feasible pairs for the 19 types at 3528, 69 pass jointly, four fail even for at least one individual assignment in the longer context and four have individual but incompatible solutions. The last four involve just two loci. The [f86v3.34 readings](https://simoneresearch.com/research/voynich/explorer/f86v3/) differ on qokar versus qotar. check_pair.py records sensitivity to that substitution. At [f104r.17](https://simoneresearch.com/research/voynich/explorer/f104r/) all three transcriptions agree on qotey qokar chedy. I also checked the scan in the band around y = 1335.

exclude.py removes both entire page labels from the assignment calculation. The three rules were selected earlier and remain fixed. On the other pages 19 eligible qotey sites force 3 14 11 13. Among 119 eligible qokar sites, tables 3272 and 3528 permit 4 6 1 or 4 7, while table 35272 permits only 4 6 1. In every case the joint path can continue with ch but cannot produce the next e. The test allows the last character of the prefix to fall inside an emission.

## A movement through two actual gaps

For this test alone permit one extra movement at a group boundary, only when both pieces are empty. It is not assigned a plaintext letter. At offset 52, starting from (0,52,52), the following movements work in all three rules.

| Group | Physical movements | Pieces |
|---|---|---|
| qotey | 37 31 11 30 | qo t e y |
| gap | 24 | empty |
| qokar | 38 23 1 | qok a r |
| chedy | 35 26 13 17 | ch e d y |

Immediately after qotey the state is (0,41,25). Movement 24 selects ring 3 and spoke 65. The outer slot 40 and inner slot 65 are both empty. The new state is (65,41,49). At 3272 and 3528 this is the only one-blank boundary repair for the 4 6 1 reading of qokar. At 35272 other steps can work too. [Absolute replay](replay104_run.txt) includes the rest of the line with freely chosen surrounding inputs. Each table needs a reachable initial setting. None can start ykeeshedy from alignment. The example seed establishes a setting and is not part of the text.

The step is not a universal repair. In 52 distinct locus and window conflicts at table 3528, 39 permit some single blank step. Only five permit 24, compared with sixteen each for 33 and 66. In [before.py](before.py) require an actual preceding group, keep only the target's movements fixed and let the neighbours vary. At 3528 all 112 eligible one-neighbour qokar contexts work without a blank and 105 also allow 24. With up to three neighbouring groups on each side, 69 of 71 work without a blank, 61 allow 24 and it rescues one. This test relaxes the qotey input. Feasibility alone gives no rule for when to insert a blank.

## Reproduction

Use the environment in [the main experiment](README.md). Run from data/. The scripts print to standard output except for the explicit table path passed to shared.py.

~~~sh
T=$(mktemp -d)
python3 "$D/shared.py" "$T/rows" 3272 3528 35272
for name in stable copies_check compare_context flanks coexist silent blank_counts
do
    python3 "$D/$name.py" "$T/rows"
done
for name in pair_context check_pair exclude before replay104 test_shared
do
    python3 "$D/$name.py"
done
~~~

## Could a benched gallows record an empty movement?

**Verdict — weak** for the location, no consistent gain from four fixed displacements. The f104r.17 example above has no such visible marker at the proposed gap. Here the builder models a benched gallows as a visible mark of an otherwise empty step.

Keep ckh, cth, cph and cfh as single units. In this experiment a special movement prints the unit as a record of the movement itself, and the two normal pieces must both be empty. It is the only way to emit that unit. The idle control prints the same marker at a step boundary without changing the state. Both models require the surrounding text to be made of whole movements. The bare control replaces the unit by the corresponding single gallows and processes it normally. Every marker in a fragment must follow the tested policy. Input residues for surrounding material remain free. None of the manuscript readings are changed on disk.

There are 863 ckh, 885 cth, 198 cph and 66 cfh in 1,576 continuous fragments. Include short fragments. At each marker 18 different displacements can give two empty pieces somewhere in the reachable graph. The available subset depends on the state.

| Table | Idle | Bare | Any empty step | Fixed 24 | One fitted step | Four distinct fitted steps |
|---|---:|---:|---:|---:|---:|---:|
| 3272 | 770 | 751 | 790 | 315 | 716 | 719 |
| 3528 | 777 | 753 | 792 | 322 | 725 | 727 |
| 35272 | 778 | 755 | 789 | 315 | 718 | 715 |

The last two columns fit on alternate page labels and evaluate whole fragments on the other half, swapping halves. The training objective counts feasible local windows up to six EVA characters on each side, stopping at another bench with gallows or a fragment boundary. Allow incomplete movements at the outer edges. Choose the most frequent feasible displacement overall or the maximum-weight one-to-one assignment for the four shapes. The four shapes add 3, 2 and −3 held-out fragments respectively. The test only addresses fixed displacements. A state-dependent rule could behave differently.

In 99 controls move all markers to random positions among the canonical units of the same fragment, preserving marker order and all ordinary units in order. Count fragments accepted with a free blank and rejected with an idle marker. The real counts are 21, 16 and 11. At least that many occur in 7, 22 and 99 of the 99 draws respectively. The small gain does not hold consistently across rules. These are exploratory controls on previously screened machines.

Use the environment and read binary from README.md. bench.py prints the local count, idle, free, gains and losses at each width (zero means within the written group). Each shape row gives eligible windows, successes, most frequent feasible movements and count for 24. bench_lines.py prints the full-fragment counts and fold choices, using A, B, C and D for the four shapes in the order above. bench_controls.py prints the original, control minimum, mean, maximum and number of draws equalling or exceeding the original. It checks the marker encoding against the original canonical units.

~~~sh
python3 "$D/bench.py"
python3 "$D/bench_lines.py" "$T/read"
python3 "$D/bench_controls.py" "$T/read"
~~~

## Does the marker choose a ring and a direction?

**Verdict — no** for the first available empty movement. Give each of ckh, cth, cph and cfh a different combination of ring 3 or 4 and clockwise or anticlockwise travel. Test all 24 assignments. Search one through 67 places from the selected inner pointer or the last spoke. A candidate step must read two empty pieces. In the restricted version keep only positions assigned to that ring by the original rule. In the override version the marker selects the ring directly. Ordinary movements remain unchanged.

Fit the assignment maximizing the number of complete fragments on one half of the pages and evaluate on the other half. Swap halves and sum. Ties use the first permutation in lexicographic order. A second fit uses one action for every shape. In 999 controls randomly reassign marker shapes within each page without changing marker locations or page totals. Repeat the full fitting procedure in each draw.

| Table | Idle marker | From pointer | From pointer with override | From last spoke | From last spoke with override |
|---|---:|---:|---:|---:|---:|
| 3272 | 770 | 753 | 763 | 745 | 749 |
| 3528 | 777 | 757 | 767 | 749 | 763 |
| 35272 | 778 | 751 | 755 | 755 | 749 |

Every version loses fragments against its own idle baseline. The closest is seven below. In 640 of 999 draws the best difference across the same twelve variants equalled or exceeded that. The direction assignments learned in the two halves differed for every variant. This is a feasibility test. A movement that changes the distribution of readings without changing their feasibility could escape it.

Run directions.py with the compiled read binary as its first argument. In directions_run.txt the Boolean denotes override. Training winners are in marker order ckh, cth, cph, cfh. Codes 0 and 1 choose ring 3, 2 and 3 ring 4, even clockwise and odd anticlockwise. test_directions.py checks the packed texts and the restricted search against absolute wheel moves.
