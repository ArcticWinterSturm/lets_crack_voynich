# 2026-10-25 wheel_letter_turn_counter

```toml
jmeno = "wheel_letter_turn_counter"
datum = 2026-10-25
datum_zdroj = "git: commit fc5cf1b5, který přidal nejstarší soubor"
rodina = "wheel_letter_turn"
co = "Kolo otočené po každém písmenu, generátory bez luštění (I189)"
otazka = "The wheel of f57v turned after every letter (RemoteFox's theory otoceni_po_pismenu; I188: the wheel's unit inventory covers 98 to 99 % of the manuscript's units while the programs of I140 that turn once a page or word write only 0.11 to 0.18, so if the wheel writes the text it writes it by units, one unit a letter, the wheel turned between letters). Two machines, generators only (no breaking): does a text written by them hold the manuscript's blocks at all?"
mira = "nezapsáno"
nula = "nezapsáno"
kontrola = "of the path (controller 25 Oct: without it \"0 of n\" cannot be told from thresholds the reading path never reaches): (a) hand 2 written back through the writer and the reader (frame copy, core copied: the ceiling), (b) hand 2 with its words shuffled over the text, through the same path; both must hold everything."
skript = "scripts/analysis/kolo/wheel_letter_turn.py"
skripty = ["scripts/analysis/kolo/wheel_letter_turn.py"]
commit = "fc5cf1b5"
verdikt = "ne"
vysledek = "ne. Písmenový stroj: 0 z 13 824 textů drží bloky rukopisu (`qok` na začátku, `dy` a `ody` na konci, `daiin` jako celé slovo) spolu s entropií uvnitř slova; bez rámu ztratí `qok`, `dy`, `ody` i `daiin` (Vigenère i obecně), s rámem z jádra drží bloky rámu jen opisem a H(jednotka | před) nikdy neklesne pod 2,81 (ruce 2,25 až 2,40); varianta `oneafter` slabé. Počítadlo drží bloky, H a I v 13 809 z 36 864 textů, ale typů jader má 9 až 25 na 1 000 jader proti 58,5 až 86,0 u rukou: ne pro abecedu jader šibenice × `e`. Rám ze švu nebo z místa bloky drží. · I189: Kolo otočené po každém písmenu (písmenový stroj: písmeno → jednotka prstence za řezem, otočení krokem nebo podle zobáčku, reset na stránce / řádku / slově; stroj s počítadlem: šibenice podle písmene, běh `e` podle otočení): text se stavbou slova rukopisu nenapíše (písmenový stroj: 0 z 13 824 textů drží bloky rukopisu (`qok` na začátku, `dy`/`ody` na konci, `daiin` celé slovo) spolu s H a I uvnitř slova; bez rámu ztratí `qok`, `dy`, `ody`, `daiin` (Vigenère i obecně); s rámem z jádra (řez `lamac_ramstav`) drží bloky rámu jen opisem, H(jednotka | před) nikdy pod 2,81 proti 2,25 až 2,40, ne pro tenhle řez; `oneafter` slabé; počítadlo: bloky + H + I 13 809 z 36 864, typů jader 9 až 25 na 1 000 jader proti 58,5 až 86,0, ne pro abecedu jader šibenice × `e`; rám ze švu nebo z místa bloky drží)"
zdroj_vysledku = "docs/archiv/EXPERIMENTY_do_2026-10-29.md: Kolo otočené po každém písmenu, generátory bez luštění (I189); docs/fakta/fakta.toml I189"
fakta = ["I189"]
soubory = ["wheel_letter_turn_counter_run.txt"]
data_v_gitu = true
vyplneno = "auto"
```

Kolo otočené po každém písmenu, generátory bez luštění (I189)

Hlavička vyplněná strojově při přesunu dat (29. 10. 2026, fáze D1): otázka, míra, nula a kontrola z docstringu skriptu, výsledek a verdikt z řádků FAKTA a zápisů pokusů, které soubory jmenují, datum a commit z gitu.

Soubory: [wheel_letter_turn_counter_run.txt](wheel_letter_turn_counter_run.txt).
