# Decryption battery: `box.battery`

RemoteFox 2 Nov 2026: "we want two evaluators … then a decryption evaluator; we'll try to decrypt the real voynich text, we test whether what falls out of it is some european language"; "if that battery of tests scores a result for too long, it's unusable for bruteforce". Assignment: [wheel_vm2_zadani_2026-10-29.md](../../../docs/distributed/vm/wheel_vm2_zadani_2026-10-29.md), section "Requirements 2 Nov 2026". The encryption evaluator (output of the VM forward against the manuscript) does not belong here, another agent is building it.

**This is how I understood it:** reading the VM backwards gives each word of the manuscript a sequence of places of the row (17 signs of wheel 2); the battery asks whether a medieval European language is behind it, first cheaply (languages in 17 classes with the alphabet laid from a start), then at greater cost (free swap sign → Latin letter, dictionary, splitting into words). Every stage has a null by the same code and a time per candidate; the next stage runs only on the top-k of the previous one.

```python
from box.battery import decrypt
reading = decrypt.Reading(sections)        # paragraph -> word -> places of the row 0..16, None = slip (word not read)
values, ways = decrypt.languages(reading)  # A: [paragraphs, languages] log ratio against the common model, the best of 34 alphabets
solution = decrypt.solve(reading)          # B: swap place -> Latin letter + start of the row per paragraph
battery = decrypt.measure(reading)         # everything against the nulls; decrypt.run(reading) = box.result.Result
```

## Tests

The input of all: places of the row (0 = `o`, place 1 of the row, …, 16) by words and paragraphs. The null of all: **the places of a paragraph dealt among its read words** (`Reading.dealt`: lengths of words, slips and paragraphs hold), the same code. z = (value − median of nulls) / (1.4826 × MAD of the differences of pairs of nulls), as `lang_power`.

| test | input | measure | null | invariant against | time per candidate (f58r ~500 letters, one x86 core) | k for the first wave |
|---|---|---|---|---|---|---|
| 0 (in the VM) | words of the manuscript | Viterbi of VM2 with the weights of 17 classes (common bigram of the selected languages) | units dealt by the same code | | see the cracker | all settings |
| A bigram | places | log₂ P_L / P_common in 17 classes, alphabet from a start in 34 positions (start × direction), the best per paragraph, sum | dealt places | start and direction of the alphabet per paragraph | 1.3 ms | all candidates of stage 0 |
| A trigram | places | the same with a trigram (start unigram, first pair bigram, then trigram) | dealt places (`LANGUAGE_NULLS` = 40) | ditto | 2.2 ms | all candidates of stage 0 |
| B solver | places | free swap place → Latin letter (23 letters, letters may repeat) + start of the row per paragraph; score log₂ P(Latin) + log₂ P(place \| letter) (homophone channel 1/n), trigram of the full alphabet without spaces; coordinate output over all 23 letters at once, 20 perturbations of 3 places, 4 restarts | the same solver on dealt places | the swap (that is its point) | 2.2 s | 50 |
| C Latin | output of B | bits per letter of a Latin text | C of the nulls of B | | 0 (part of B) | 50 |
| d1 isomorphs | places | share of words (≥ 3 places) whose repetition pattern (`ille` = 0 1 1 2) has the Latin form of the dictionary (folded into 17 classes); mean log₁₀ of the number of forms | dealt places | the swap | 1.4 ms (with d3) | all candidates of A, as a sieve before B |
| d2 anagrams | output of B | share of words whose sorted letters (17 classes) are an anagram of a Latin form | B on the nulls | rearranging the letters within a word | 0.3 ms | 50 |
| d3 repetition counts | places | share of words whose sorted repetition counts (`ille` = 2 1 1) have a Latin form | dealt places | the swap and the rearrangement | (with d1) | only in the printout: on f58r and on noise 1.00, does not distinguish |
| E words | output of B merged per paragraph | splitting continuous Latin into forms of the dictionary by dynamic programming (log₂ of the share of the form, a letter outside a form −10 bits): share of letters in forms of ≥ 3 letters, bits per letter | B on the nulls | the spaces of the manuscript | 3 to 8 ms | 50 |
| F word pairs | split E | share of neighbouring forms (both ≥ 3 letters) that the corpus has as a pair | E on the nulls | | 0.3 ms (+ 1.7 s once for loading the corpus; only locally) | finalists; sparse on the ~100 words of f58r |

Time figures from `python -m box.battery time` (2 Nov 2026, x86): plant A bigram 1.29 ms, A trigram 2.16 ms, B 2,183 ms, d1 + d3 1.41 ms, d2 0.30 ms, E 8.32 ms, F 0.29 ms; noise the same. A cheaper solver returns less (planted Latin 500 letters, 4 seeds): 4 × 20 perturbations 2.2 s 1.00 / 1.00 / 1.00 / 1.00; 2 × 8 0.53 s 0.09 to 0.85; 1 × 4 0.15 s 0.07 to 0.40. Hence B only on the top-k and d1 as a cheap sieve before it.

The second null `measure(null="words")` (`Reading.dealt_words`, since 17 Nov): the read words of a section whole, in a new order. What a word has inside stays, only what runs across word boundaries disappears. The reading of the manuscript stands above the dealt places for every program that reads words (rigid inside of words), above whole words only the language. `measure(shifts=False)`: one key for all sections, the solver does not try the start of the row per section (for a machine that has no shift, and for many sections).

The null `words` is blind to a stateless cipher that keeps a plaintext word as a cipher word: it leaves the solver all the Latin forms, so even perfectly read Latin word by word has z around zero (`data/results/2026-11-24_battery_limits/`). Two nulls that see such a cipher (since 24 Nov, `data/results/2026-11-24_wordwise_null/`): `measure(null="inside")` (`Reading.shuffled_inside`: the places inside every word in a new order; the word as a set of places and its position stay) and `measure(null="chain")` (`Reading.drawn_by_pairs`: every place drawn by the place before it, separately inside a word and across a space, from the whole reading; pairs of places stay, longer forms disappear; lengths of words, slips and sections hold). A text from a chain of pairs also stands above `inside` alone (C from 9.9, E from 4.2), judging is against both (the lower z). Noise (both uniform and the symbols of the manuscript in random order) stands above neither, even when the search of lines of symbols filters it first.

## Check (tests `tests/box/battery/test_decrypt.py`)

- Planted Latin (the text of a plant outside the models, 500 letters, 17 classes, a random permutation onto the places, three paragraphs in the proportion of the words of f58r with the start of the row 0 / 5 / 11): the solver returns 1.00 of the letters; C z > 5, d2 and E above the null; noise of the same shape does not.
- Latin laid on the row from place 4: test A finds start 4 and the language by z against the nulls is Latin (the bare ratio is won by a small sharp model, Piedmontese; I258).
- Without the homophone channel the solver merged all 17 places into `e t s r a` and the score was higher than for the true key (−3.14 against −3.41 bits per letter): P(Latin) alone rewards merging, P(place | letter) punishes it.

## Models (`models.py`, bundle `data/`)

- `languages17.json`: 75 languages from `data/period` in 17 classes of the row, unigram, bigram, trigram (loop `f58r_blind.languages.train` + trigram as `lang_power`, counts + 0.5), stored as log₂; on loading a subset is selected and computed against its common model. Default `MEDIEVAL` (27): latin, italian, italianmed, northitalian, venetian, lombard, lombardapoc, ligurianapoc, piedmontese, sicilian, sardinian, friulian, romansh, francoitalian, occitan, catalan, castilian, aragonese, leonese, navarro, portuguese, ofr, frm, mhg, enhg, mnd, mdu.
- `latin.json`: Latin of the full alphabet `abcdefghiklmnopqrstuxyz` (j → i, v w → u), letters across word boundaries (without spaces), unigram, bigram, trigram from 3,000,000 letters; dictionary of forms with occurrence ≥ 2 (29,847).
- Omitted texts: `latin_bacon_secretum_secretorum` (plant) and `enhg_bergrecht_johann_von_gelnhausen_ubersetzer`, like the models of `f58r_blind`.
- Build: `cd data && PYTHONPATH=../scripts ~/voynich_venv/bin/python3 -m box.battery build` (~2 min).

## Many-to-one key (`many_to_one.py`, since 5 Dec 2026)

A search for a key symbol → letter where several symbols (word classes, homophones) may carry the same letter of the seventeen (`box.plaintext.folded17`). Score = log₂ P(letters) by a trigram of the language + the homophone channel (a symbol by its frequency among the symbols of the letter); without the channel the key that merges everything into a few letters wins. The search has a fixed budget (`Budget`: starts, annealing one move at a time, climbing, kicks) and a core in C (`many_to_one_native.c` through `box.native`, after changing the source `many_to_one.build()`); `Stream.score` and `Stream.candidates` are the reference numpy against which the tests of the C hold. `apply(key, chains)` reads another section with the found key, `order_gain` is trigram minus unigram per letter (a many-to-one key aligns the letter frequencies with the language for free, only what stands on pairs and above may be read). The end is still the battery: the read letters as a `Reading` (word = one place) into `solve` and `segment`. Planted Latin with 34 homophones comes back at 2,000 letters with z > 0.9 (`tests/box/battery/test_many_to_one.py`).

## Additive key (`additive_key.py`, since 7 Dec 2026)

A special case of the many-to-one key: a word is a short row of parameters (stem and edit; or stem, prefix, runs of `e`, ending), the place of the word on the row of seventeen is the sum of the values of its parameters mod 17 and the letter is the one the alphabet has at that place. There are as many parameters as there are stems and edits, not as there are word classes, so the key also reads a pair (stem, edit) that it did not see in learning; a word with an unseen parameter is returned by `apply` as −1. A parameter has a reach (`spans`: value −reach to +reach, 8 = any).

- The score is the same as for `many_to_one` (trigram of the language over the letters + homophone channel over classes = different rows of parameters).
- **The order of the alphabet on the row is searched together with the values** (move = swapping two places). The score is a language model over the letters, so some order must be held in the search; with a limited reach the order is moreover part of the hypothesis (which letters lie within the reach of a stem) and relabelling a finished reading does not bring it back. The battery solver then relabels the seventeen letters of the finished reading freely as after `many_to_one`.
- **The search has three stages** (`Stages`): the free key `many_to_one` over all classes, fitting the additive key to its letters (C, exact single moves from thousands of starts), climbing on the full score with kicks. Annealing of the additive key from a random start does not find a planted key (a move of one value shifts hundreds of words, the search freezes in a mixture); test `test_a_planted_key_comes_back_and_reads_pairs_it_never_saw`.
- The core `additive_key_native.c` through `box.native` (after changing the source `additive_key.build()`), `Stream.score` and `agreement` are numpy references for the tests (`tests/box/battery/test_additive_key.py`).


## Setting of a section with a frozen key (`section_key.py`, since 7 Dec 2026)

Next to `additive_key`: a reader that has the key but does not know the setting of the paragraph (the shift of the row, one of several tables) tries every one and keeps the one under which the section reads best.

- `settled(chains, groups, count, model)`: every group of words (a section, or sections of the same sign) takes one of K settings; the input is the letters of the words under every setting (K rows, −1 an unread word), the value is the trigram of the language over runs of read words, an unread word costs `UNREAD` (two letters drawn from the seventeen; at the price of one a setting that reads nothing won on the plants). Start per group separately, then sweeps until it settles.
- `language_bits(letters, model)`: that value for one chain.
- `aligned(counts)`: a first estimate of the shifts of the groups by turning the frequencies of places against the sum of the others. On the frequencies of the anchors of the wheel it does not find planted shifts (the anchors stand on nine places of the row and the turn catches onto that pattern); it holds on the frequencies of real places.
- `polished(stream, key, model, budget, rng)`: the third stage of `additive_key.search` itself, from a key in hand (climbing and kicks).

Tests `tests/box/battery/test_section_key.py`. Used by the probe `workbench/b0/2026-12-07_usek/`.

## Limits

- The dictionary and the solver are only Latin; other languages are seen only by test A.
- d3 distinguishes nothing (Latin has all the forms of repetition counts of short words).
- The null deal keeps the composition of the places of a paragraph, so what carries only the composition (frequency of signs) the null subtracts.

## Many-to-one key by groups of symbols (`many_to_one_groups.py`, since 8 Dec 2026)

The same search for a stream whose symbols are written separately by groups: a word that carries two letters (the first by the class of the stem, the second by the class of the edit) is two symbols of two groups and the letter has its homophones among the stems and separately among the edits.

- **The homophone channel is per group.** With the common channel of `many_to_one` a letter written half by stems and half by edits costs a bit per occurrence more than a letter written by one group only, so the search is pulled to a key where every letter belongs to one half of the word (a test holds the difference above 0.9 bits per symbol).
- **`many_to_one.py` and its C do not change** (finished runs carry their fingerprints); the new core is `many_to_one_groups_native.c`. With one group it gives the score, the gains and the found key of `many_to_one` to the digit (test, also with the fingerprint of the old source).
- **`staged_search`** for a stream with a long tail of rare symbols (hundreds of stems): first `many_to_one.search` only over the `top` most frequent symbols (the others break the chain), then the whole stream from that key with annealing from `warm` bits, climbing and kicks. Annealing all symbols at once does not find a planted key on twelve pages, although it has a higher score than what it finds.
- **Start of annealing in order of symbol frequency.** A move of a symbol seen three hundred times costs hundreds of bits; `Budget.hot` by a few bits leaves the frequent symbols frozen where the random start put them. The probe of 8 Dec takes `hot=300`.

## Digits from the edit of a word (`edit_digits.py`, since 7 Dec 2026)

Word → stem N4 and edit (prefix, count of `e`, ending without `e`), edit → a small digit, k digits of neighbouring words → one symbol for `many_to_one` (the reading "the stem is the carrier, the letter is spread over the edits of k words"). `stem`, `edit` are the rule N4 from the probe `2026-12-04_kmen` written anew so that a pool job may import it. `balanced_bins` puts the values of a component into b bins as evenly as possible by the frequencies of the text (for the count of `e` only the cuts that keep the order). `views(edits)` builds ten views (`VIEWS`: k = 2 with 4, 6, 8 states as the product of the bins of the components; k = 3 with three bins of prefix, count of `e`, ending and the sum mod 3; k = 4 in binary) from the edits of one text; a view is then a fixed function of the word. `grouped(segments, k, states, phase)` groups the digits of a section (line, paragraph, page) from the phase in k and also returns the number of words that carry nothing. Tests `tests/box/battery/test_edit_digits.py`.

## Anchor of the stem on the row and runs of neighbours (`stem_runs.py`, since 7 Dec 2026)

The stem of a word as a place on the row of seventeen of ring 2 (the reading "the scribe leaves a finger resting on the carrying stem and on the words after it only clicks the edits"). `row_places()` gives the place of every sign of the row from `box.sources.wheel.row` (`p` at the place of `f`), `anchor(stem, rule)` the place of the anchor of the stem by a rule written in advance (`tall` the first gallows of the stem, otherwise the first sign that is on the row; `first`; `last`), `BARE` for a stem without a sign of the row (`ch`, `sh`, the `a` family, bench). These are the rules of the reader anchor and shift of 7 Dec (I422), carried over from the probe so that a pool job may import them. `runs(anchors, longest)` cuts the words of one section into runs of neighbours with the same anchor (a word without an anchor is always alone, a longer run is cut at `longest`), `same_share(segments)` is the share of neighbours with the same anchor and `length_shares(segments, longest)` the share of words in runs of length 1, 2, …. Tests `tests/box/battery/test_stem_runs.py`.

## A key that reads a syllable per symbol (`syllable_key.py`, since 9 Dec 2026)

A symbol (a word of the manuscript, a code of two signs) carries one syllable of the plain text. The hypothesis is an outside reader's of 9 Dec 2026; the component is only a tool.

- **Cut into syllables** `cut(text)` over the seventeen letters of `box.plaintext.folded17`: every vowel is a nucleus, of the consonants between two nuclei the longest legal onset goes to the next syllable (one consonant, or a mute with a liquid), the rest closes the syllable before; the syllables put together are the text, letter for letter. `across` = over the spaces of the language (text without spaces, as the battery reads) / word by word. `parts(syllable)` = onset and rhyme.
- **Model** `trained(language, across, share)`: the syllables that cover `share` of the training text, one symbol for every other, the unigram and bigram of syllables (absolute discounting, backed off to the unigram). `lettered(model, letter model)` gives the same syllables with a bigram read from the letter trigram across the border of two syllables and normalised over the inventory (no learned transitions of syllables). Without the normalising a short syllable is cheaper than a long one and the key falls to syllables of one letter.
- **Key** `catalogue(model)` (one map symbol -> syllable, homophones) or `structured(model)` (two maps: stem -> onset, the empty one among them, edit -> rhyme; a syllable the language does not have is "other").
- **Score** = log2 P(syllables) by the bigram along the chains + the channel of homophones per map (as `many_to_one`).
- **Search** `search`: annealed Gibbs sampling (a symbol at a time, the exact gain of every value at once), then climbing; two stages (the `top` commonest symbols first). A structured key goes through a catalogue of its commonest pairs (`through_catalogue`): the syllables of the catalogue vote for the onset of a stem and the rhyme of an edit. Neither map can be found alone: the order of the rhymes alone carries 0.08 bit a syllable, of the onsets alone 0.10, the two together 0.81.
- `apply(key, chain, model, layout)` reads another stretch (-1 a symbol without a value), `letters_of` spells the syllables for `decrypt.Reading`, `order_gain` is bigram minus unigram per syllable: what stands on the order of the syllables across their borders. **C and E of the battery on the spelled stream do not see it by themselves**: two thirds of the letter trigrams of a text of syllables lie inside a syllable and stay when the words are shuffled.

Tests `tests/box/battery/test_syllable_key.py`. Used by the probe `workbench/b0/2026-12-09_slabiky/`.
