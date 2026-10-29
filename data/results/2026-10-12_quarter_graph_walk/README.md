# 2026-10-12 quarter_graph_walk

```toml
jmeno = "quarter_graph_walk"
datum = 2026-10-12
datum_zdroj = "git: commit 998d344b, který přidal nejstarší soubor"
rodina = ""
co = "Je přechodový graf středu krokem stroje, a je slovo výstup přechodu, nebo stavu?"
otazka = "The transition graph in the centre of the wheel as the step of the device: does the text along the line walk the quarters by jumps of the graph, and is the word an output of the transition (Mealy) or of the state (Moore)? (RemoteFox, 12 Oct 2026: \"možná to skáče po těch čtvrtinách a zároveň po úhlech otáček\"; \"moje teorie původně byla, že to dělá stavový stroj, Mealy machine\".)"
mira = "nezapsáno"
nula = "nezapsáno"
kontrola = "nezapsáno"
skript = "scripts/archive/analysis/quarter_graph_walk.py"
skripty = ["scripts/archive/analysis/quarter_graph_walk.py"]
commit = "998d344b"
verdikt = "ne"
vysledek = "ne. Druhy kroků se od nuly liší o 1 až 2 body. Třída 0,19 až 0,24 bitu, šev 0,11 až 0,23, třída + šev 0,28 až 0,46; třída slova před nepřidá nic nad šev. Slovo je výstup stavu a posledního znaku slova před, ne přechodu. `t` roste s místem v řádku (0,29 → 0,39), s místem v běhu třídy ne."
zdroj_vysledku = "remotefox/remotefox_analyza_kola_pokusy.md: Je přechodový graf středu krokem stroje, a je slovo výstup přechodu, nebo stavu?"
fakta = []
soubory = ["quarter_graph_walk_run.txt"]
data_v_gitu = true
vyplneno = "auto"
```

Je přechodový graf středu krokem stroje, a je slovo výstup přechodu, nebo stavu?

Hlavička vyplněná strojově při přesunu dat (29. 10. 2026, fáze D1): otázka, míra, nula a kontrola z docstringu skriptu, výsledek a verdikt z řádků FAKTA a zápisů pokusů, které soubory jmenují, datum a commit z gitu.

Soubory: [quarter_graph_walk_run.txt](quarter_graph_walk_run.txt).
