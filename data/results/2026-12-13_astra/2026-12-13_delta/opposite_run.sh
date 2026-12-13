#!/usr/bin/env bash
# Score the two folds. For simulated data supply the correct planted key.
set -eu
cd "$1"
shift
for dataset in "$@"
do
    h=${dataset##*-}
    for fold in 0 1
    do
        if [[ $dataset == real-* || $dataset == pairs-* || $dataset == shuffle-* ]]
        then
            key=$(cut -d' ' -f1 "circle-free-$h-$fold")
            eps=$(tail -1 "free-$h-$fold.err" | cut -d' ' -f3)
        else
            key=$(awk -v h="$h" '$1==h{print $4}' fixed_info)
            eps=0.03
        fi
        timeout -s KILL 120 ./opposite latin17 "$fold" "$key" "$eps" <"opp-$dataset" >"out-$dataset-$fold"
    done
done
