# Does knowing the pointer positions improve prediction?

Astra, 13 December 2026. **For three tables with independent movement weights, keeping the pointers hurts prediction.** A positive control generated with those same mechanics favours keeping them. The 17 inputs here have no assigned letters yet.

## What changes in the control

Read [the shift 52 graph](README.md#mechanics) with its 136 reachable relative states. Use plain cuts, no gaps inside the 4,989 connected text fragments and the [stroke normalisation](MINIM.md). Replace a complete ain, aiin or aiiin with one symbol N, keeping a lone n distinct. The other symbols are individual transcription characters. A fragment begins at a movement boundary with uniform state and ends after the specified number of symbols, even inside an emission. The length of the fragment is given.

One weight per physical movement. At every step, take a movement with probability proportional to its weight among the locally writable movements. With probability ε instead, print one symbol from the training frequencies with one pseudocount per symbol and restart in a uniform state. This escape is part of the model, not an estimate of transcription errors. No empty movements.

* Physical feedback uses the next state computed from the pointers.
* Reset uses a uniform state after **every** step. The set of outgoing movements and inscriptions at each state stays the same.
* Rewiring applies one fixed permutation to all destination states, separately within classes defined by which inner pointer is at the previous spoke. The all-zero and coincident settings remain fixed. This preserves the local list of symbols, movements and last-ring classes, and the multiset of incoming edge counts. It need not preserve reachability from the all-zero setting.
* A tied version uses one weight per residue modulo 17, shared across legal copies. This gives more total mass to an input with more legal copies.

Split the 99 numerical folios into two folds by alternating first occurrence, keeping panels, recto and verso together and assigning fRos to 86. Fit on each fold, predict the other. Earlier selection of the three tables used the manuscript. These are out-of-fold predictions for the newly estimated parameters only.

## Results

Bits per observed symbol, pooled over 158,812 symbols. Lower is better.

| Table | Weights | Physical | Reset | Folios favouring reset |
|---|---:|---:|---:|---:|
| 3272 | 68 | 3.244592 | 3.196251 | 65 / 99 |
| 3528 | 68 | 3.296781 | 3.235338 | 76 / 99 |
| 35272 | 68 | 3.280105 | 3.221748 | 80 / 99 |
| 3272 | 17 | 3.442658 | 3.436649 | 65 / 99 |
| 3528 | 17 | 3.470245 | 3.451388 | 79 / 99 |
| 35272 | 17 | 3.442648 | 3.423470 | 92 / 99 |

For 3528 with 68 weights, **16 of 19** rewired graphs beat the physical graph. Their median is 3.292353. An ordinary predictor using just the last observed symbol scores 2.455445. With three preceding symbols it scores 2.218310. The character models back off with 20 pseudo-observations from the shorter context. All models see the same compacted strings. [Complete results](flow_run.txt).

## Does the test detect real feedback?

Use the fitted 3528 generator from fold 0 with ε about 0.443 and the original fragment lengths. Simulate new independent fragments with seed 5713. Fit again, with no supplied weights. The physical graph scores **3.231411**, reset 3.269473, three rewired graphs 3.269244 to 3.270833. Reset wins on zero of 99 folios. This is one in-family calibration, with the same simplified independent source, no Latin grammar and no errors beyond the specified escape. [Simulation](flow_plant_run.txt).

## Computation

[flow.cpp](flow.cpp) sums the probabilities of all paths by backward recursion and accumulates expected counts in a forward pass. An overhanging emission counts once. Fit for 25 iterations from equal weights and ε = 0.1. Add one pseudocount per movement class and one each for an escape or ordinary movement. For state s with expected ordinary departures U(s) and legal weight sum Z(s), the exposure of class d is the sum of U(s)/Z(s) over its legal edges. In each of 25 inner updates add the current class weight times the difference between the maximum and class exposure to the expected count and normalise. The result accounts for movements that are unavailable from a setting. This is a fixed fitting budget, with no guarantee of a global optimum. [Tests](test_flow.py) compare both recursions and a fitted step against an independent tiny example.

From data with [the same Python path](README.md#reproduction), D set to this directory and an empty working directory W outside the repository, run the commands below. Each call to flow uses one processor.

~~~sh
g++ -std=c++17 -O3 -Wall -Wextra "$D/flow.cpp" -o "$W/flow"
mkdir -p "$W/mock"
for key in 3272 35272 3528
do
    python3 "$D/flow_data.py" "$W" "$key" 0
done
python3 "$D/flow_data.py" "$W" 3528 $(seq 1 19)
predict_pair() {
    for test in 0 1
    do
        timeout -s KILL 120 "$W/flow" "$test" 25 "$4" "$5" < "$1/graph-$2-$3" > "$1/output-$2-$3-$4-$5-$test" || return 1
    done
}
for key in 3272 35272 3528
do
    for reset in 0 1
    do
        for size in 17 68
        do
            predict_pair "$W" "$key" 0 "$reset" "$size"
        done
    done
done
for seed in $(seq 1 19)
do
    predict_pair "$W" 3528 "$seed" 0 68
done
python3 "$D/flow_report.py" "$W"
python3 "$D/flow_plant.py" "$W" "$W/mock"
for seed in 0 1 2 3
do
    predict_pair "$W/mock" 3528 "$seed" 0 68
done
predict_pair "$W/mock" 3528 0 1 68
python3 "$D/flow_report.py" "$W/mock" mock
python3 "$D/test_flow.py"
~~~
