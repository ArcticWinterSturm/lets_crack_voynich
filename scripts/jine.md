# Scripty: Jiné

7 scriptů (co jinam nepadlo); 6× měření, 1× nástroj. Stav k 13. 10. 2026. Zpět na [přehled](scripts/INDEX.md).

| script | druh | co dělá | čte | píše | FAKTA | importuje ho |
|---|---|---|---|---|---|---|
| `scripts/archive/agent_samples.py` | nástroj | Vyrábí slepé vzorky (Voynich B, B s promíchanými slovy, výstup gen_d, latinský herbář) v náhodných abecedách, aby je jazykový model četl a hledal gramatiku. | přepis, gen_d, lines | agent_grammar/sample_*.txt, agent_grammar_key.txt | - |  |
| `scripts/archive/analysis/agent_tests.py` | měření | Tři testy navržené agenty: pořadí porušené na dlouhou vzdálenost (do 300 slov), kód v délkách běhů volné varianty a zpravidelnění mezer mezi glyfy. | ZL3b-n.txt | stdout | - |  |
| `scripts/archive/analysis/readers_1450.py` | měření | Porovnává šest čtenářů roku 1450 nad lázeňskými stránkami f75r až f84v: shodu počtu postav a barvy vody, pořadí stránek proti vazbě a jejich předpovědi psaní. | readers_1450/*.json, readers_1450/key.json | data/readers_1450_run.txt | I30 |  |
| `scripts/archive/analysis/todo_anchors.py` | měření | Odložené otázky o kotvách: výlučné tvary na stránkách bylin proti Egerton 747 a Maceru, texty s výbuchy proti lm_scan a opakované úseky slov ruky 2. | ZL3b-n.txt, plants/identifications.tsv, burst_scan.tsv | todo_anchors.tsv | P39, P40, P41 | 2 |
| `scripts/archive/analysis/todo_debts.py` | měření | Dluhy měření z TODO oddílu 9: pravidla písma ruky 4, seriace listů, rozptyl faktů sítem, podobnost A a B, podíl popisků v textu, nerovnoměrnost častých slabik. | ZL3b-n.txt, period/*.txt, facts | todo_debts.tsv | H13, H14, H15 |  |
| `scripts/archive/analysis/todo_parallels.py` | měření | Kontroly paralelních míst z parallels.py: stejné hledání na skutečných textech, na výstupu generátoru gen_e, shoda míst na jednom listu a co se v nepřesných párech mění. | přepis, parallels, gen_e | stdout | F21 |  |
| `scripts/archive/analysis/todo_scripts.py` | měření | Pět odložených otázek o písmech, šifře hlavy a sítu faktů: míra pořadí slov, která neslepne ve scriptu s volnými tvary, a míra nad švem na rukách 1 až 3. | přepis, facts, lm_gain | todo_scripts.tsv | - |  |
