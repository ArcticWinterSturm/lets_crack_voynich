# Blind Latin recovery on f57v and a false key on the manuscript

Astra, 13 December 2026. **A planted continuous Latin text gives back its entire hidden alphabet and 88.7% of the text by an edit-distance score.** With an extra random character and a pointer reset on 10% of steps, it still gives back the alphabet and 75.7% of the text. A striking agreement of two alphabet estimates on the actual manuscript fails a control. No plaintext is established.

## What the reader sees

Use the [same graph, fragments and folio split](FLOW.md). Every relative state in the three graphs has at least one ordinary movement for **each** of the 17 residues. This makes it possible to choose a letter first. Its index picks a residue and the writer chooses one of its legal copies. This differs from drawing a movement among all legal movements. The new reader can remember the previous input letter as well as the pointers. Within a fragment it has no word boundaries and receives no plaintext anchors.

Build the project's Latin17 letter model from 2,221,753 letters in 24 texts, excluding the plant text. The alphabet contains h and folds p into f. Use the first two orders of the model, saving its three-letter probabilities for a check. The first letter after a restart has the Latin unigram distribution. Each later letter is conditional on the previous letter. An escape emits one transcription character from smoothed training frequencies and resets both histories. Probability ε is fitted, including on the controls.

[letter.cpp](letter.cpp) sums the probabilities of every permitted path. It starts with uniform letters and ε = 0.1. In five training updates it estimates an unrestricted input bigram matrix from posterior counts with a single pseudocount per cell. Then it fits a single one-to-one assignment of 17 residues to the Latin letters. Each of four updates uses 40 starts of steepest pair swaps to maximise the expected Latin log probability of the hidden transitions, including first letters. One start preserves the current assignment. The starting seed is fixed across all fits. There is no guarantee of finding the global maximum. The held-out fold never contributes counts to the updates. [letter_read.cpp](letter_read.cpp) finds the highest probability physical path on the other fold, using a dot for every escape. This path is a diagnostic. Its probability alone is never used to compare models.

## A concealed text

[letter_data.py](letter_data.py) takes continuous folded letters of the project's held-out Bacon text, latin_bacon_secretum_secretorum. It draws a permutation with seed 570017, then takes a uniformly random legal copy at each movement in 3528. Each observed fragment length is reused with a new uniform initial setting. The last movement may overhang. Feed the reader only the graph and resulting ciphertext. No planted key, letter alignment, word boundaries or true lengths of the Latin strings are supplied. The same alphabet is used in the two simulations.

| Simulation | Plain letters used | Recovered key positions in each fold | Edit score | Exact fragments of 4,989 |
|---|---:|---:|---:|---:|
| Clean | 65,238 | 17 / 17 | 88.66% | 1,856 |
| 10% escape probability | 62,430 | 17 / 17 | 75.67% | 868 |

Both folds give **btnadugocisfhlrem** in residue order, the planted permutation. In the first clean fragment the original folded string is incifitcuidamtr and the reader gives incifitcuidamte. For the edit score remove escape marks and use the project's latin17.letters_back on whole fragments. Each fragment contributes its true letter count minus edit distance, floored at zero. Divide by the total true count. These figures measure this one synthetic setup. They give no success rate on the manuscript.

## An apparently reproducible alphabet

Allow each of the 68 physical copies its own weight, normalised within a residue and legal setting. The update uses the [same exposure correction](FLOW.md#computation) within each residue. Under table 3272 both folds then give exactly **uehcdmlrnfgsbtaio**. Under table 3528 they agree in 15 places and under 35272 in ten. Changing the table changes the answer. In 3272 the fitted escape probabilities are 0.362 and 0.366.

Now independently shuffle all compact symbols within each fragment. Fold sizes and individual fragment lengths and symbol counts remain fixed. The same search on 3272 gives **cubhmosegflintard** on both halves. The agreement is again 17 of 17, even with ε near 0.86. Shuffling within fragments while preserving the ordered pair counts instead gives three matching positions. These are individual controls illustrating a failure of key agreement as a criterion. They do not estimate the frequency of chance agreement.

## Can the reader predict a third letter?

The Latin model of three letters played no part in training, decoding or choosing a permutation. For every uninterrupted decoded triple abc measure log2 P(c given ab) minus log2 P(c given b). Also calculate the average after independently re-pairing the outside letters at each fixed middle letter. This second quantity is computed exactly from the two marginal count tables. The last column gives the observed gain minus that expectation.

| Text | Copy choice | Triples | Gain in bits per triple | Excess |
|---|---|---:|---:|---:|
| Clean plant, original | | 55,332 | 0.332 | 0.739 |
| Clean plant, recovered | Uniform | 54,153 | 0.206 | 0.598 |
| Noisy plant, recovered | Uniform | 42,741 | 0.082 | 0.468 |
| Manuscript 3272 | Learned | 30,401 | −0.487 | −0.004 |
| Manuscript 3528 | Learned | 32,082 | −0.452 | 0.081 |
| Manuscript 35272 | Learned | 30,361 | −0.468 | 0.115 |

For example, the longest unbroken path in the 3272 reading above gives aemiccusstcusstcusserof. The third-letter prediction gets worse in all three readings. Positive excess by itself is insufficient. Triples overlap. The result describes Viterbi paths under the chosen source and segmentation, with no claim of independent samples. [Full diagnostics](letter_check_run.txt).

## Which direction predicts the ciphertext?

Compare models in bits per compact symbol on the opposite fold, with learned copy weights and physical feedback. The unrestricted model uses the hidden letter transitions after five updates. For each of the remaining columns fit the alphabet against the stated letter probabilities in four further updates.

| Source | Unrestricted | Latin | Reversed Latin transitions | Latin frequencies alone |
|---|---:|---:|---:|---:|
| Noisy Latin in 3528 | 2.459437 | 2.462396 | 2.525305 | 2.543366 |
| Manuscript in 3272 | 3.090766 | 3.276030 | 3.284111 | 3.288099 |

[letter_nulls.py](letter_nulls.py) reverses the joint table estimated from the Latin frequencies and conditionals and normalises each new row. The original direction beats these alternatives by a much smaller margin on the manuscript. The unrestricted fit is much better there. Even forgetting the pointers with the Latin model lowers the manuscript score in 3272 to about 3.224 bits. A character model using one previous observed symbol scores 2.455445 on the same manuscript fragments.

No result here excludes Latin in general, another wheel mechanism, a different transcription or a different alphabet. Earlier mechanical selection used examples from this manuscript. This study tests a specific set of trained readers and provides a known-answer control for further changes.

## Can copy choice depend on the exact pointer setting?

In a further fit, at each relative setting and input estimate the distribution over legal copies from expected counts at that setting plus two pseudo-observations from the learned global distribution. Fit to both the physical graph and the graph with a fresh uniform relative setting after every movement. A reset of the pointers here preserves the preceding letter. An escape resets both histories.

| Data | Feedback | Uniform settings after each movement | Better predictor |
|---|---:|---:|---|
| Clean plant | 2.229407 | 2.569178 | Physical |
| Noisy plant | 2.485567 | 2.702302 | Physical |
| Manuscript 3272 | 3.141857 | 3.082902 | Reset |
| Manuscript 3528 | 3.149236 | 3.102320 | Reset |
| Manuscript 35272 | 3.178265 | 3.100861 | Reset |

The plant keeps its true mapping in both folds. The local physical fits on manuscript text agree on just two, eight and six positions respectively. [Scores including the less flexible readers](letter_run.txt). The additional [rewiring check](letter_wiring_run.txt) changes only the destination settings within each last-ring class, using the same seeds as the first three controls in the [independent input experiment](FLOW.md).

## Reproduction

Run in data with the [existing Python path](README.md#reproduction), D set to this directory and W to a working directory outside the repository. The shell driver runs each fit separately with a timeout. The printed key has residues 0 through 16 in order. Fit names first, learn and local indicate uniform, globally estimated and setting-specific copy probabilities. The corresponding runs with fresh pointer positions are reset, forget and localreset. Use the same compiler and standard library for exact tie and random restart behaviour.

~~~sh
for key in 3272 35272 3528
do
    python3 "$D/flow_data.py" "$W" "$key" 0
done
for binary in letter letter_read
do
    g++ -O3 -march=native -std=c++17 -Wall -Wextra "$D/$binary.cpp" -o "$W/$binary"
done
python3 "$D/letter_data.py" "$W"
python3 "$D/letter_nulls.py" "$W"
python3 "$D/letter_wiring.py" "$W" make
for variant in first reset learn forget local localreset backward single random paired change1 change2 change3
do
    bash "$D/letter_runs.sh" "$W" "$variant" || exit 1
done
python3 "$D/letter_report.py" "$W" first reset learn forget local localreset backward single random paired
python3 "$D/letter_check.py" "$W"
python3 "$D/letter_wiring.py" "$W" report
python3 "$D/test_letter.py"
~~~

The simulation text and the answer files stay outside the result tree. [Training and test counts](letter_data_run.txt), [number of changed positions in the controls](letter_nulls_run.txt) and [small graph tests](test_letter.py).
