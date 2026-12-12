# Word order in the Voynich manuscript: a word says nothing to its neighbour

*Writeup, 30 Sep 2026. Transcription ZL3b (EVA, free variants merged), period corpora in `data/period`. Scripts: `lexical_share.py`, `order_null.py`, `lm_gain.py`, `lm_scan.py`, `class_search.py`. Numbers in `log.md`, literature in `word_order_literature.md`.*

## Summary

A language model trained on half of the text and tested on the other: when to the class of the previous word (its last sign and the first sign after the prefix) we add also **which** word it was, the prediction of the next word improves for the Voynich by 0.003–0.005 bit. For 412 period texts it is 0.031–0.67 bit, median 0.24. The Voynich is thus ten times below the lowest real text.

It is not a new discovery: similar measurements were made by [Reddy & Knight (2011)](../reserse/word_order_literature.md#reddy-knight-2011-v) and [Rozanova & Temerev (2026)](../reserse/word_order_literature.md#rozanova-temerev-2026-the-closest-a-practically-identical-finding-v). We add a stricter execution and above all calibrations that say **what follows from it and what does not**.

## 1. Decomposition of neighbour coupling

The mutual information of the previous word and the next word can be decomposed into two parts. One is information about how the next word begins. The other is information about which word it is. The second one we clean of the topic (words two apart):

| | word coupling above topic (mbit) | boundary last→first sign |
|---|---|---|
| Voynich B / A | 14 / 21 | 245 / 132 |
| languages (samples) | 57–195 | 19–85 |
| languages without function words | −10–33 | 11–33 |
| individual texts (herbals, cookbooks, verse, Hebrew, Arabic) | 43–376 | |

Voynich B has almost the whole neighbour coupling at the boundary. The rule `qo-/ok-` explains a quarter of it. The rest is a choice of the class of the word according to the end of the previous one: after `-n` comes `ch-`, after `-y` rather not.

## 2. Held-out language model

[Gain of the word bigram](../archiv/EXPERIMENTY_do_2026-10-29.md#pomaha-predchozi-slovo-hadat-dalsi-zisk-slova) over the class bigram (bits per word):

- Voynich B 0.005, A 0.003. When the previous word is reduced to the core and ending, it comes out 0.008 / 0.005. When the target is reduced to cores as well, 0.001.
- 412 period texts (≥ 12k words): minimum 0.031 (the Latin *Philobiblon*). Lowest lie early New High German verses with a fluctuating spelling. Among texts with an equally poor vocabulary (unigram < 10 bits) the minimum is 0.054.
- Consonant skeletons of individual texts: 0.13–0.32.
- The sample size does not explain it: *Aldobrandino* has as small a training set as Voynich A and a gain of 0.62.

## 3. What follows from it: calibration

| model | word gain |
|---|---|
| [copying generator (Timm & Schinner)](../archiv/EXPERIMENTY_do_2026-10-29.md#opisovani-s-obmenou-timm-schinner) | 0.000 |
| **a letter of an Italian text → a randomly chosen Voynich word from "its" set** | **0.011** |
| the same with shuffled letters | 0.000 |
| Italian text, every word in k random spellings (k = 2 / 4 / 8) | 0.19 / 0.055 / 0.012 |

**Conclusion:** the Voynich word is **not a word of the plaintext**. That excludes a natural language written in its own script and every cipher that preserves words: letter substitution, a code book, abbreviations and syllables written 1:1. Rescue through free spelling variants would need about 8 spellings per word. The source language would then have about 6.8 bits per word, which is poorer than any real text.

**It does not distinguish:** nonsense from a cipher where a word carries a smaller unit (a letter) plus random filler. [A search for the best division of words into classes](../archiv/EXPERIMENTY_do_2026-10-29.md#hledani-skrytych-trid-slov) (exchange algorithm) has so little power on such a cipher that the simulation (0.045) and Voynich B (0.046) come out the same.

## 3b. A direct attack on the "letter per word" cipher

An HMM with hidden states = letters, with transitions fixed from the letter bigrams of six languages (with the space as a letter and without it). Emissions P(word | letter) are learned by EM on even paragraphs, evaluated on odd ones. Compared with the same text shuffled across paragraphs.

| text | real − shuffled (bits/word) |
|---|---|
| simulated cipher, Italian underneath | Italian **+0.28**, other languages +0.11 to +0.21 |
| Voynich B | +0.01 to +0.07 (no language leads) |
| Voynich A | −0.02 to +0.08 |

On the simulation the attack finds the right language. In the Voynich there is no hidden chain of letters with the strength of a natural language, not even for a wrong language. Variant (b) with a letter per word is thereby strongly weakened.

## 4. Repetition every other word

Voynich B [repeats a word every other word](../archiv/EXPERIMENTY_do_2026-10-29.md#opakovani-slova-ob-jedno-aba) (`chedy qokain chedy`) 2.6× more often than a first-order chain would give. For A it is 1.9×. Languages have 0.5–1.15, the simulated cipher 0.8 and the copying generator 49. The copying generator is thereby excluded from the other side as well (aligned repetitions 4–6× at all distances, Voynich only at distance 2).

## 5. Labels

[87 % of 1,029 labels are single-word](../archiv/EXPERIMENTY_do_2026-10-29.md#jsou-popisky-jedno-slovo). If a word carried a syllable, the name of a plant or star would have one syllable. If it carried a letter, labels would have to be key letters pointing into the text.

## Impact on the hypothesis so far

[The Italian analogue of phonetic joining](hranice_slov.md#6-the-italian-counterpart) (`writeup_sandhi.md`) assumed that the Voynich words are words. This result excludes it. The rule at the word boundary is thus either a convention of the spelling (of a cipher or a generator), or joining across the boundaries of units that are not words of a language. As evidence for a specific language it loses weight.

## Literature

- Reddy, S. & Knight, K. (2011): What we know about the Voynich manuscript. ACL LaTeCH workshop. The context of the previous word improves the prediction of VMS B by 8.85 %, of English by 151 %.
- Rozanova, L. & Temerev, A. (2026): arXiv 2608.17096. Token→token MI approximately zero, the edge last→first 0.197 bit.
- Gaskell, D. & Bowern, C. (2022): human "gibberish" (CEUR 3313). They did not measure word bigrams and their samples are short for this test.
