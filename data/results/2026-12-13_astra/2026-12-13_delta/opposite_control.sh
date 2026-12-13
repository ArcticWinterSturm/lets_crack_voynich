#!/usr/bin/env bash
# Four fits per batch. Seed zero leaves the assignment unchanged.
set -eu
cd "$1"
shift
for dataset in "$@"
do
    h=${dataset##*-}
    for fold in 0 1
    do
        if [[ $dataset == switch-* || $dataset == free-* ]]
        then
            key=$(awk -v h="$h" '$1==h{print $4}' fixed_info)
            eps=0.03
        else
            key=$(cut -d' ' -f1 "circle-free-$h-$fold")
            eps=$(tail -1 "free-$h-$fold.err" | cut -d' ' -f3)
        fi
        for seed in 0 4 8 12 16
        do
            timeout -s KILL 120 ./opposite latin17 "$fold" "$key" "$eps" "$seed" <"opp-$dataset" >"null-$dataset-$fold-$seed"
        done
    done
done
