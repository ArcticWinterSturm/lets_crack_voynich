# 2026-10-12 quarter_graph_walk

```toml
jmeno = "quarter_graph_walk"
datum = 2026-10-12
datum_zdroj = "git: commit 998d344b, which added the oldest file"
rodina = ""
co = "Is the transition graph of the centre a step of the device, and is the word an output of the transition, or of the state?"
otazka = "The transition graph in the centre of the wheel as the step of the device: does the text along the line walk the quarters by jumps of the graph, and is the word an output of the transition (Mealy) or of the state (Moore)? (RemoteFox, 12 Oct 2026: \"maybe it jumps over those quarters and at the same time over the angles of the turns\"; \"my theory originally was that a state machine does it, a Mealy machine\".)"
mira = "not written"
nula = "not written"
kontrola = "not written"
skript = "scripts/archive/analysis/quarter_graph_walk.py"
skripty = ["scripts/archive/analysis/quarter_graph_walk.py"]
commit = "998d344b"
verdikt = "no"
vysledek = "no. The kinds of steps differ from the null by 1 to 2 points. Class 0.19 to 0.24 bit, seam 0.11 to 0.23, class + seam 0.28 to 0.46; the class of the word before adds nothing over the seam. The word is an output of the state and of the last sign of the word before, not of the transition. `t` grows with the place in the line (0.29 → 0.39), with the place in the run of a class it does not."
zdroj_vysledku = "remotefox/remotefox_analyza_kola_pokusy.md: Is the transition graph of the centre a step of the device, and is the word an output of the transition, or of the state?"
fakta = []
soubory = ["quarter_graph_walk_run.txt"]
data_v_gitu = true
vyplneno = "auto"
```

Is the transition graph of the centre a step of the device, and is the word an output of the transition, or of the state?

Header filled in by machine when the data was moved (29 Oct 2026, phase D1): question, measure, null and check from the script docstring, result and verdict from the FAKTA lines and experiment records that the files name, date and commit from git.

Files: [quarter_graph_walk_run.txt](quarter_graph_walk_run.txt).
