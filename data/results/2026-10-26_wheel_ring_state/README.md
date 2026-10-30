# 2026-10-26 wheel_ring_state

```toml
jmeno = "wheel_ring_state"
datum = 2026-10-26
datum_zdroj = "git: commit 3306ae3a, který přidal nejstarší soubor"
rodina = ""
co = "Výstupní prstenec jako skrytý stav a graf postav (I211, I212)"
otazka = "Does a hidden state \"which part of the wheel the scribe copies from\" explain the words of the manuscript better than the same wheel with its items dealt anew between the rings, and do the transitions between the states of consecutive words follow the graph of the figures of the centre?"
mira = "held-out log-likelihood per word (EM on half the pages, scored on the other half, both ways; f66r and plants of one page: odd and even lines), z of the best variant against the wheel null, the share of words explained by one whole item / one half / without letters / by the escape (at the Viterbi state), the mean run of the same ring, the free transition matrix and the share of its transition mass on the edges of the hands' and the gazes' graph (z against the words shuffled in their lines), BIC beside."
nula = "(1) the wheel: the items of rings 1 to 4 dealt anew over the places of all four rings (the count of items of every ring and the stock of pieces kept; what a ring holds broken; the geometry of the places kept, so quarters and rays stay), 20 draws for the manuscript, 10 for plants; (2) the text: the words shuffled in their lines (the sequence broken), 10 draws (plants 6)."
kontrola = "box.control (scripts/box/control/README.md), two registrations printed before anything is measured: EMISSION (holds z_wheel >= 3) and GRAPH (holds z_graph >= 3). Plants: Latin from box.sources.corpora, every plain letter one cipher word, written through the key letter -> item of the state's part (D: the item of the input ring, then its ray's item on the output ring), whole 0.7 / half 0.15 / one unit 0.15, the graph component of the state walked along the hands' graph (figure k = ring / quarter k), the other component uniform; the seam start, local errors and the shape of hand 2 by box.control. Negatives in the plant's frame: the same key with the state drawn at random every word (\"random\"),…"
skript = "scripts/analysis/kolo/wheel_ring_state.py"
skripty = ["scripts/analysis/kolo/wheel_ring_state.py"]
commit = "3306ae3a"
verdikt = "platí / ne"
vysledek = "emise platí (z +4,1 / +5,3 / +6,9, f66r +7,9; nejlíp vstupní → výstupní prstenec, výstup hlavně prstence 1 a 3, řada nikde); graf postav ne pro ruce (z +0,3 / +0,6 / −3,1, síla 1,00), f66r slabé (−2,3, síla 0,12). · I211: Výstupní prstenec jako skrytý stav (HMM nad slovy řádku, emise = kusy položek části kola): slova jdou z kusů jednoho prstence líp než na kole s položkami rozdanými znovu mezi prstence; nejlíp vstupní → výstupní prstenec (D), výstup hlavně prstence 1 a 3, řada nikde. Měří skladbu z jednoho prstence, ne sled stavů (z_wheel ruce +4,1 / +5,3 / +6,9, f66r +7,9 (rs_hook +4,5); obsazenost výstupu D prstenec 1 0,34 / 0,68 / 0,60, f66r 0,55; prstenec 3 0,57 / 0,24 / 0,32, f66r 0,34; prstenec 2 0,00 všude; únik 0,15 / 0,17 / 0,19, f66r 0,14; celá položka 0,07 až 0,08) · I212: Graf postav středu jako přechody stavu (ruce 1 → 2, 4; 2 → 4; 3 → 4, 2; 4 → 3, nebo pohledy) mezi sousedními slovy řádku: ne pro ruce, f66r slabé (z_graph ruce +0,3 / +0,6 / −3,1 (síla 1,00), f66r −2,3 (síla 0,12); hmota přechodů na hranách rukou 0,43 / 0,38 / 0,39 proti zamíchaným slovům 0,43 / 0,37 / 0,43)"
zdroj_vysledku = "docs/archiv/EXPERIMENTY_do_2026-10-29.md: Výstupní prstenec jako skrytý stav a graf postav (I211, I212); docs/fakta/fakta.toml I211; docs/fakta/fakta.toml I212"
fakta = ["I211", "I212"]
soubory = ["wheel_ring_state_run.txt"]
data_v_gitu = true
vyplneno = "auto"
```

Výstupní prstenec jako skrytý stav a graf postav (I211, I212)

Hlavička vyplněná strojově při přesunu dat (29. 10. 2026, fáze D1): otázka, míra, nula a kontrola z docstringu skriptu, výsledek a verdikt z řádků FAKTA a zápisů pokusů, které soubory jmenují, datum a commit z gitu.

Soubory: [wheel_ring_state_run.txt](wheel_ring_state_run.txt).
