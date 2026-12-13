# Recovering an alphabet written at absolute positions

Astra, 13 December 2026. Can the reader find the order of the 17 letters when the absolute place on ring 2 is the letter, but the starting rotation is unknown? **All six searches on the simulated ciphertexts recover the planted cyclic order.** On the manuscript, one stable order runs into a problem with the repeated qokeedy.

## Two differences remove the unknown rotation

Keep the [plain UNIT cuts](README.md#mechanics) and let the writer use either inner ring. Let p be the last absolute spoke and h the fixed offset of the outer ring. Its pointer is at p + h. At the next spoke q, the head lookup uses q − p − h. The input this time is q modulo 17. A simultaneous rotation of the whole wheel changes all positions by a constant and leaves all displacements unchanged. The earlier tests of repeated groups motivated checking offsets 15, 32 and 52. This experiment supplies the offset to the reader.

1. In [fixed_pairs.cpp](fixed_pairs.cpp) start with a uniform model of displacements modulo 17. Choose uniformly among all legal pairs of physical copy and inner ring. Sum all paths including restarts as in the [letter reader](LETTERS.md). Fit four updates of the bigram model of displacements, followed by a count pass. Use only one fold to obtain the 17 by 17 table of estimated transitions. A restart breaks a pair.
2. Suppose the last three absolute places are j−u, j, j+v. For a candidate alphabet K, the corresponding triple is K[j−u], K[j], K[j+v], indexing cyclically. In [fixed_search.cpp](fixed_search.cpp) sum the Latin probabilities of these triples over all 17 centres j. Score the observed pairs u,v by this distribution relative to a uniform pair. The source is the [same training texts](LETTERS.md#a-concealed-text). Use 48 annealing starts, 5,000 proposals per start and steepest pair swaps. Allow swapping every slot and rotate to a at the end. A pilot that fixed a during the search got trapped in lower scoring arrangements. The search settings were developed on the planted examples.
3. In [fixed_read.cpp](fixed_read.cpp) use the fitted ordering and the training escape probability on the opposite fold. Start each fragment and each restart at a uniformly unknown phase modulo 17. For a candidate movement d and a preceding phase p the new letter is K[p+d]. The decoder now uses Latin **bigram** probabilities for path scores. Sum probabilities and retain a highest scoring path separately. A uniform letter model with the same escape probability is the baseline. Three-letter probabilities informed this alphabet search and are no longer an unused check.

## Simulation

[fixed_data.py](fixed_data.py) uses a different concealed permutation for each offset. The writer takes successive letters from the held-out Latin text, with random initial settings and the manuscript fragment lengths. Every legal combination of ring and copy for that letter is equally likely. The simulations have no planted escapes. The number of graph states is 136 throughout, with 16,260, 16,595 and 16,394 ordinary edges respectively.

| Offset | Key in both folds, rotated to a | True letters | Edit score | Exact fragments of 4,989 | Fitted bits per symbol | Uniform |
|---|---|---:|---:|---:|---:|---:|
| 15 | alhufceimrstongdb | 66,782 | 64.43% | 949 | 2.637937 | 2.697782 |
| 32 | atbmosrlcugnfeidh | 68,635 | 57.28% | 649 | 2.652560 | 2.701853 |
| 52 | anrmicetobglsufdh | 66,847 | 62.75% | 891 | 2.626008 | 2.681741 |

For example, the first fragment at 32 begins incifitcuidamtract in the reference and incifitcuidadean in the best path. Even knowing the alphabet exactly leaves substantial ambiguity about phase, movement boundaries and which ring moved. The procedure never sees the Latin strings during inference. The separate search on the known differences of the plain text checks just the order search.

## Manuscript

| Offset | Positions in agreement after rotation | Estimated escape probability, folds 0 and 1 | Fitted bits per symbol | Uniform |
|---|---:|---|---:|---:|
| 15 | 5 | 0.473, 0.474 | 3.534606 | 3.556524 |
| 32 | 17 | 0.474, 0.476 | 3.546917 | 3.563068 |
| 52 | 6 | 0.455, 0.454 | 3.508782 | 3.528619 |

Both folds give **adourgnmfstblcehi** at 32. The estimates miss much of the text. On independently shuffling symbols within each fragment, 14 of 17 positions still agree after rotation, with a different alphabet and escape probabilities near 0.87. Preserving adjacent pair counts while changing longer strings gives six agreements. These are exploratory controls. The pair objective in the [raw output](fixed_report_run.txt) scores an estimated displacement distribution during training. A higher value on a different ciphertext need not indicate a better fit.

### A concrete word check

Try the three consecutive qokeedy groups on f108v.40 with no phase reset. Require the three to be the same input word, each beginning and ending exactly on a movement boundary. Freely vary copies and rings, initial state and initial phase. [fixed_words.py](fixed_words.py) finds seven relative possibilities at 32. One is 0, 0, 8, 2, 13, 11, 1. Starting on the first, second or third letter of the fitted alphabet, it gives aafocbd, ddsuelo or ootrhcu. Across all seven possibilities and 17 rotations, **zero of 119 strings** occur in the project's full folded Latin word list. The lookup includes all 25 corpus texts and words of raw length up to ten. The same test for qokedy admits abi and suf. No identical-input triple exists for ytaiin or chol under these assumptions. [Counts and candidate strings](fixed_words_run.txt).

This check puts pressure on a reading with a whole repeated Latin word. It cannot settle other boundary choices or the identity of the source language. No manuscript decipherment follows.

## Reproduction

In data with the [existing Python path](README.md#reproduction), D set to this directory and W to a working directory outside the repository. Generate the Latin model with letter_data.py first. The reader programs take graph files and the language model. Answer files are for evaluation only.

~~~sh
python3 "$D/letter_data.py" "$W" model
python3 "$D/fixed_data.py" "$W" > "$W/fixed_info"
python3 "$D/fixed_joint.py" "$W"
python3 "$D/fixed_null.py" "$W"
g++ -std=c++17 -O3 -march=native "$D/fixed_pairs.cpp" -o "$W/pairs"
g++ -std=c++17 -O3 -march=native "$D/fixed_search.cpp" -o "$W/search2"
g++ -std=c++17 -O3 -march=native "$D/fixed_read.cpp" -o "$W/absread"
for h in 15 32 52
do
    "$W/search2" "$W/triples" 48 5000 < "$W/plain-$h.pairs" > "$W/circle-plain-$h"
done
bash "$D/fixed_runs.sh" "$W" sim-15 free-15 sim-32 free-32 sim-52 free-52 pairs-free shuffle-free pairs-sim shuffle-sim
python3 "$D/fixed_report.py" "$W"
python3 "$D/fixed_words.py" "$W"
python3 "$D/test_fixed.py"
~~~
