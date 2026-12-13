#!/usr/bin/env bash
# Launch one sequential set of fits. See LETTERS.md for graph preparation.
set -eu
cd "$1"
case=$2
case "$case" in
    first) reset=0; learn=0 ;;
    reset) reset=1; learn=0 ;;
    learn) reset=0; learn=1 ;;
    local) reset=0; learn=2 ;;
    localreset) reset=1; learn=2 ;;
    change[123]) reset=0; learn=2 ;;
    forget) reset=1; learn=1 ;;
    backward|single|random|paired) reset=0; learn=1 ;;
    *) echo "Unknown set of fits" >&2; exit 1 ;;
esac
inputs="graph-3528-0 graph-3272-0 graph-35272-0 plant-10 plant-0"
language=latin17
case "$case" in
    backward|single) inputs="graph-3272-0 plant-10"; language=$case ;;
    random|paired|change[123]) inputs="graph-3272-0 plant-10" ;;
esac
for src in $inputs
do
    graph=$src
    case "$case" in
        random|paired) graph=$case-$src ;;
        change[123]) graph=rewired-${case#change}-$src ;;
    esac
    for fold in 0 1
    do
        file=$case-$src-$fold
        timeout -s KILL 120 "${LETTER_BIN:-.}/letter" "$language" "$fold" 5 4 "$reset" "$learn" < "$graph" > "$file"
        if [[ $case == first || $case == learn || $case == local ]]
        then
            timeout -s KILL 120 "${LETTER_BIN:-.}/letter_read" latin17 "$fold" "$file" < "$src" > "decoded-$file"
        fi
    done
done
