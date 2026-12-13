#!/usr/bin/env bash
set -eu
cd "$1"
for h in 15 32 52
do
    for fold in 0 1
    do
        name=blind-$h-$fold
        timeout -s KILL 120 ./pairs latin17 "$fold" 4 <"blind-$h" >"$name.pairs" 2>"$name.err"
        timeout -s KILL 120 ./search2 triples 48 5000 <"$name.pairs" >"guess-$name"
    done
done
