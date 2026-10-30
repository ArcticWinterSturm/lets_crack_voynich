# 2026-10-22 quarter_automaton

```toml
[rodina]
id = "quarter_automaton"
datum = 2026-10-22
title = "série skriptu scripts/archive/analysis/quarter_automaton.py"
description = "The centre of the wheel as an automaton over the four quarters of the row (RemoteFox, 22 Oct 2026): the state is the quarter the scribe writes from (input, output or both: open)."
zdroj = "série běhů téhož skriptu (scripts/archive/analysis/quarter_automaton.py)"
listy = ["2026-10-23_quarter_automaton_hmm_f49v_remotefox", "2026-10-23_quarter_automaton_hmm_f66r_seeded_remotefox", "2026-10-23_quarter_automaton_remotefox", "2026-10-23_quarter_automaton_seeded", "2026-10-23_quarter_automaton_seeded_remotefox"]
soubory = ["quarter_automaton_run.txt"]
verdikt = "ne"
vysledek = "ne nebo nerozlišitelné; automat zůstává osou síta. Stav = čtvrtina řady, ze které písař píše (RemoteFox 22. 10.); místo 9 nese ve čtvrtinách 1 a 2 `f`, ve 3 a 4 `p`. f/p jako viditelná půlka stavu: 81 výskytů na pěti stránkách, nerozlišitelné všude. HMM se čtyřmi stavy vázanými na kolo: pravé kolo 7., 8. a 11. z 20 (osa jednotka, slovo, řádek; 19 zamíchaných kol). Nápisy středu jako podmínky Mealy: p 0,073, nerozlišitelné. Vysoký znak K / FP / T nese buňku nad švovou nulou (pět stránek z +12,8, f58r a f85r1 zvlášť), pořadí po řádku ne. Přítok do čtvrtiny 1 kontrolou neprošel (míra neoddělí start řádku od návratu); normovaný obsazeností dá rukopis spíš vysoko (20., 18. a 11. z 20), test uzavřen."
zdroj_vysledku = "docs/archiv/EXPERIMENTY_do_2026-10-29.md: Automat čtvrtin (I166)"
fakta = []
vyplneno = "auto"
```

Obal rodiny: běhy jedné rodiny úloh nebo série téhož skriptu, každý ve vlastní složce.

| datum | běh | verdikt | FAKTA |
|---|---|---|---|
| 2026-10-23 | [quarter_automaton_hmm_f49v_remotefox](2026-10-23_quarter_automaton_hmm_f49v_remotefox/README.md) | — | — |
| 2026-10-23 | [quarter_automaton_hmm_f66r_seeded_remotefox](2026-10-23_quarter_automaton_hmm_f66r_seeded_remotefox/README.md) | — | — |
| 2026-10-23 | [quarter_automaton_remotefox](2026-10-23_quarter_automaton_remotefox/README.md) | — | — |
| 2026-10-23 | [quarter_automaton_seeded](2026-10-23_quarter_automaton_seeded/README.md) | s výhradou | I166 |
| 2026-10-23 | [quarter_automaton_seeded_remotefox](2026-10-23_quarter_automaton_seeded_remotefox/README.md) | s výhradou | I166 |

Soubory: [quarter_automaton_run.txt](quarter_automaton_run.txt).
