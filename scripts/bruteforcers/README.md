# Crackers: `bruteforcers/`

A cracker = a folder with a README and a theorem verifier; the rest (sources, wheel, check, progress, score) it takes from `box/` (plan: [docs/distributed/refaktor/plan.md](../../docs/distributed/refaktor/plan.md)). The runner on the machines launches a cracker by the prefix of the job line (`lamac_queue.SCRIPTS`, a path under `scripts/`); `try` runs the main script itself from a temporary folder, so the cracker imports its modules absolutely from the root of `scripts/` (`from bruteforcers.geo_readback import geo_readback2 as g2`).

| cracker | what it does |
|---|---|
| [geo_readback](geo_readback/README.md) | Reading the wheel back by geometry (waves 1 to 3): a machine writes a word from the steps of the wheel, a reader reads it back; pool jobs `geo_readback:`, `geo_readback2:`, `geo_readback3:`, verdicts of the waves (floors) and checks before a run. |
| [f58r_blind](f58r_blind/README.md) | Blind reading of the first paragraph of f58r on VM2: every VM2 program under every paragraph setting, all readings of a word, 75 period languages; gain of the language over the null of the same code; pool jobs `f58r_blind:`. |
| [short_programs](short_programs/README.md) | Short programs (1 to 3 steps of the scribe over the field of the wheel) over f58r: VM2 reading without an alphabet, the straightener (`straighten.py`) finds the swap, paragraph settings and reading; gain over the same pieces without order; pool jobs `short_programs:`. |
| [label_readback](label_readback/README.md) | Reading back over the labels (a label block = its line twice); pool jobs `label_readback:`. |

`wheel_vm_power` (jobs `wheel_vm_power:`) stays with the VM at the top level of `scripts/` (locked into VM2).
