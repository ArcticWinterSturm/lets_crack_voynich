#!/usr/bin/env bash
# Run from a working directory containing graph files and the three binaries.
set -eu
cd "$1"
shift
for src in "$@"
do
    for fold in 0 1
    do
        name=$src-$fold
        timeout -s KILL 120 ./pairs latin17 "$fold" 4 <"$src" >"$name.pairs" 2>"$name.err"
        timeout -s KILL 120 ./search2 triples 48 5000 <"$name.pairs" >"circle-$name"
        key=$(cut -d' ' -f1 "circle-$name")
        eps=$(tail -1 "$name.err" | cut -d' ' -f3)
        timeout -s KILL 120 ./absread latin17 "$fold" "$key" "$eps" <"$src" >"reading-$name"
        timeout -s KILL 120 ./absread latin17 "$fold" - "$eps" <"$src" >"uniform-$name"
    done
done
