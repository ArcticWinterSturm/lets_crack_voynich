#!/usr/bin/env bash
# Run from data/ with the project Python. The output directory must be fresh.
set -euo pipefail
D="$PWD/results/2026-12-14_length"
Z="$PWD/results/2026-12-13_astra"
export PYTHONPATH="$PWD/results/2026-12-14_cutstep:$PWD/results/2026-12-14_estep:$PWD/results/2026-12-14_clear:$PWD/results/2026-12-14_classes:$PWD/results/2026-12-14_qoty:$PWD/results/2026-12-14_join:$PWD/results/2026-12-14_echo:$PWD/results/2026-12-14_epicycle:$Z/2026-12-13_delta:$Z/2026-12-13_phase:$Z/2026-12-13_motion:$PWD/../scripts"
export OPENBLAS_NUM_THREADS=1
export PYTHONDONTWRITEBYTECODE=1
W=$(mktemp -d)
echo "Output directory $W"
g++ -std=c++17 -Wall -Wextra -O3 "$D/route.cpp" -o "$W/route"
for code in length windows line prior_e sensitivity; do
    python3 "$D/$code.py" > "$W/${code}_run.txt"
done
herb=latin_herbarium_egerton747
run_route(){
    python3 "$D/route.py" "$W/route" "$1" "$herb" "$2" "$W/$3.path"
}
{
    run_route 3 1,1,1,1 first
    run_route 3 1,1,3,1 high
    run_route 3 0,1,2,1 zero
    run_route 2 1,1,3,1 narrow2
    run_route 8 1,1,3,1 narrow8
} > "$W/route_run.txt"
{
    for mode in plain shuffle; do
        python3 "$D/control.py" "$W/route" 3 "$mode" 128 "$W/$mode.path"
    done
    for mask in 0 1 2 4 5 6 7 8 16; do
        python3 "$D/control.py" "$W/route" "$mask" plain 128 "$W/control$mask.path"
    done
} > "$W/control_run.txt"
python3 "$D/records.py" "$W" > "$W/records_run.txt"
python3 "$D/audit.py" "$W/records_run.txt" > "$W/audit_run.txt"
python3 "$D/ablate.py" "$W/route" "$W/records_run.txt" > "$W/ablate_run.txt"
{
    python3 "$D/match.py" "$W/route" 0 1 2 3 4 5
    python3 "$D/match.py" "$W/route" 6 7 8 16 shuffle second
} > "$W/match_run.txt"
for path in "$D"/*_run.txt; do cmp "$path" "$W/${path##*/}"; done
