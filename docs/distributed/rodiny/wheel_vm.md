# Interpreter of the wheel in C (`wheel_vm`)

## The idea

RemoteFox 26 Oct: the wheel as bytecode for an interpreter in C ("we feed it a program, look at what comes out, quickly throw it away"). The program says how the scribe works with the wheel by hand, letter by letter, word by word, line by line. The interpreter runs it forward (Latin → cipher, for plants and the sieve) and backward (the cipher read back into the 17 classes of the row under a Latin bigram, the setting searched per page or line; this is tier 1). Brute force with the interpreter is of any use only when tier 1 finds and reads a planted text.

## How

- **Space** (`scripts/wheel_vm.py`, `scripts/wheel_vm.c`): the state in three levels (page: shifts of the discs, start and direction of the alphabet, output ring; line; letter). Human space: phase A without a step, B a step by letter or word, C alignment.
- **Dead programs:** `find` on a ring (P-B, no ring has all 17 signs of the row, I236); from 27 Oct programs that do not write `q` (P-C). Ring 1 turns under 1|2|34 with a pointer as in wave 2 (T2). In the read-back there is a mask of `q` anchors (a word with `q` only from a piece with `q`, without slipping), off by default.
- **Agreement with wave 1:** all 10,368 machines of wave 1 on f66r give in the interpreter the same as in Python, score 10,368 of 10,368, read-back 432 of 432, forward 432 of 432 ([printout](../../../data/results/2026-10-26_wheel_vm_check/wheel_vm_check_run.txt)).
- **Ranking of tier 1:** the excess over a page of random words (ReadBack), not the raw score.

## Check

- **Known answer** (`scripts/wheel_vm_known.py`): Pater noster and John 1 enciphered by a drawn program of each phase in the shape of f66r, search backwards over a restricted space; nulls the shuffled wheel and random words (passed).
- **Power over many draws** (`scripts/wheel_vm_power.py`, merger `scripts/wheel_vm_power_merge.py`): draw = a fresh Latin excerpt that the model has not seen, the true program from the live space of the phase, a drawn setting, scribe 4% + F 0.1; search space = the true program + all neighbours by an axis + a random selection of the phase. Success = the winner reads ≥ 0.3 of the letters and ≥ 2× chance (a twin counts).

## What came out

- **Two defects fixed, remeasurement weak** ([I230](../../archiv/EXPERIMENTY_do_2026-10-29.md#interpret-wheel-vm-se-znamou-odpovedi-i230)): a header overflow overwrote the registers of rings 2 and 3 (phase A then reads back 0.70 instead of 0.37); holes of ring 4 silently wrote the previous piece, hence `find` out (132,192 of 347,004 live programs of tier 1, 38.1%). On one draw the true program A 3rd, B 7th, C 4th.
- **Power, draw 0** ([printout](../../../data/results/2026-10-27_wheel_vm_power_try/wheel_vm_power_try_run.txt)): reads 1 of 3 draws. A: a twin one axis away wins, reads back 0.069 at chance 0.061 (true program 0.208, ceiling 0.356). B: a twin wins, 0.209 at chance 0.067 (true 0.383, ceiling 0.535). C: the true program wins, 0.520 at chance 0.060.
- **Power, draws 1 to 10** ([printout](../../../data/results/2026-10-27_wheel_vm_power/wheel_vm_power_run.txt)): the winner reads in A 6 of 10, in B 3 of 10, in C 6 of 10; merger: undecided (power not declared). Not yet written up.
- **Re-ranking of tier 1 by read-back on one page does not carry** (probe c089d1f4, [printout](../../../data/results/2026-10-27_wheel_vm_power_rerank_probe/wheel_vm_power_rerank_probe_run.txt), [bound](../../../data/results/2026-10-27_wheel_vm_power_rerank_probe_bound/wheel_vm_power_rerank_probe_bound_run.txt)): a Viterbi decode under a bigram is "Latin" by construction on every page, even on random words. A trigram, the gain of the trigram over the bigram and a flat decode do not even see the ceiling; a Latin dictionary sees the ceiling (from 3.99), but puts a twin above the true program (worst −3.30). On f66r (525 to 746 letters) no score sees a reading with half the letters wrong (from at most 2.1). Twins are told apart only by another text of the same setting: ≥ 4 pages per draw.
- **`q` anchors** ([printout](../../../data/results/2026-10-27_q_anchor_sieve/q_anchor_sieve_run.txt)): `q` is not written by 134,028 of 214,812 programs of the human space (62.4%), with ring 1 turned under 1|2|34 170,748 (79.5%). After P-C was introduced the interpreter reports 61,812 live programs (commit eb984d00).

## Limits

- One draw per phase is noise; the power of tier 1 is decided only from draws 1 to 10 (and possibly 11 to 20).
- The plant has F 0.1; the manuscript mode (82 to 89% foreign pieces by I140) the interpreter does not try yet.
- The axis "beak of ring 1 as a pointer" is missing in the interpreter; the form "beak" takes the formula of wave 1 for all rings.

## Files and codes

- Scripts: `scripts/wheel_vm.py`, `scripts/wheel_vm.c`, `scripts/wheel_vm_lib.py`, `scripts/wheel_vm_known.py`, `scripts/wheel_vm_known_scribe.py`, `scripts/wheel_vm_power.py`, `scripts/wheel_vm_power_merge.py`, `scripts/wheel_vm_power_rerank_probe.py`, `scripts/analysis/q/q_anchor_sieve.py`.
- FAKTA I230, I236; task family `wheel_vm_power` in `rodiny.toml`.

Status: **awaiting write-up** (the power of tier 1 over draws 1 to 10 has finished; draws 11 to 20 are not being run); brute force with the interpreter awaits the telling apart of twins. From Friday 30 Oct a rewrite of the interpreter to the backward run (RemoteFox 29 Oct: the forward run "we've been trying for a month and it doesn't lead much anywhere"; hypothesis = a program with holes, a finite transducer, Viterbi backwards, scoring outside the VM; [brief](../vm/wheel_vm2_zadani_2026-10-29.md), TODO T129).
