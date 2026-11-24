# 2026-11-23 autokey_probes

```toml
jmeno = "autokey_probes"
datum = 2026-11-23
co = "Sondy díry „autoklíč na otevřené písmeno s neznámým pořadím abecedy“: jde najít pořadí i tabulku naráz, jde najít tabulka při daném pořadí, a čte rukopis řez přes mezeru"
otazka = "Míra pravdu u autoklíče na otevřené písmeno pozná, pět hledání z 20. 11. ji nenašlo. Kde se hledání láme: na pořadí abecedy, na tabulce symbol → místo, nebo na řezu slova? A čte rukopis řez, kde koncovka slova a přední kus dalšího slova jsou jeden symbol (`across`)?"
mira = "Zasazená latina ve tvaru rukopisu (osm stránek, 3 815 symbolů, 17 tříd na řadě v tajném pořadí, skrytý násobek 5): věrohodnost nalezeného proti pravdivé tabulce, podíl písmen vrácených zpátky, podíl symbolů na správném řádku. U `across`: `move_reader` se schématem `across`, skóre trojicemi písmen, odstup od nuly, baterie (`box.battery`)."
nula = "Slova řádku v jiném pořadí, týmž kódem (2 až 4 starty)."
kontrola = "Všechny sondy jsou samy kontrola se zasazeným textem (tvar rukopisu, bez výplně, bez chyb písaře). U `across` zasazená latina bez kroku 1,00 písmen zpátky při 68 druzích symbolů a skóre trojicemi (při 113 druzích a při skóre dvojicemi ne); s krokem po stránce 16 ze 16, s krokem po řádku 10 ze 16."
skript = "sondy v této složce (`given_order.py`, `soft_em.py`, `window_climb.py`, `pair_rows.py`, `across_pieces.py`; nejsou komponenty, pouštěly se z `workbench/b0/2026-11-23_autokey/` větve vlákna); schéma `across` je v `scripts/analysis/slovo/move_reader.py` a `state_sweep.py`; z `given_order.py` vznikl `scripts/analysis/slovo/autokey_reader.py`"
commit = "viz git log"
verdikt = "pořadí abecedy a tabulku naráz z náhodného startu najít nejde (šest hledání, 0 úspěchů); s daným pořadím tabulku EM najde (0,97 až 0,99 písmen); řez `across` rukopis nečte, ne"
vysledek = "bez pořadí: 0 úspěšných startů z více než 50, nalezené 0,35 až 0,49 bitu na symbol pod pravdou, 0,06 až 0,10 písmen; pořadí s dvěma prohozenými místy 0 ze 6; s daným pořadím starty ve dvou hladinách (−4,89 a −5,37), úspěšných 9 z 28 na osmi stránkách a 2 z 18 na čtyřech; `across` bez kroku rukopis +0,074 nad nulami, slovník 0,54 proti 0,72 u zasazené latiny"
fakta = ["I367", "I368"]
soubory = ["given_order_*_run.txt", "soft_em_*_run.txt", "window_climb_*_run.txt", "pair_rows_*_run.txt", "across_*_run.txt", "*.py"]
data_v_gitu = true
vyplneno = "agentka kola, 24. 11. 2026"
```

**Otázka.** RemoteFox 10. 11. 2026: „nastavím disk na poslední písmeno předchozího slova, nebo tak něco“; 19. 11.: „pak bruteforce po autoklicich na X ruznych variant“. Autoklíč na otevřené písmeno s abecedou na řadě v neznámém pořadí zůstával od 20. 11. jako pojmenovaná díra: míra pravdu pozná, hledání ji nenajde. Sondy říkají, kde se to láme.

**Pořadí i tabulka naráz: nejde.** Zasazená latina, osm stránek, řez `core`, skrytý násobek 5.

| hledání | výpis | nalezené proti pravdě | písmen zpátky |
|---|---|---|---|
| měkké EM, pořadí z náhodného startu | `soft_em_order_restarts_random_run.txt`, `soft_em_order_learnt_random_run.txt` | −5,38 proti −4,92 | 0,08 až 0,10 |
| měkké EM, pravdivé pořadí se dvěma prohozenými místy | `soft_em_order_two_swaps_run.txt` | −5,37 až −5,39 | 0,07 až 0,28 (0 ze 6) |
| měkké EM, čtyři prohozená místa; pokažená tabulka; pokažené pořadí | `soft_em_order_four_swaps_run.txt`, `soft_em_table_spoilt_*_run.txt`, `soft_em_order_restarts_spoilt_run.txt` | pod pravdou | nízko |
| okenní skóre, šplhání | `window_climb_starts_run.txt`, `window_climb_landscape_run.txt` | −5,68 až −5,72 proti −5,20 | 0,06 až 0,07 |
| okenní skóre, žíhání | `window_climb_anneal_run.txt` | −5,62 proti −5,20 | 0,06 |
| řádky dvojic (volné, latinský čtverec) | `pair_rows_free_run.txt`, `pair_rows_latin_square_run.txt` | −5,35 proti −4,91 | 0,07 až 0,09 |

Pravda stojí o 0,35 až 0,49 bitu na symbol nad vším nalezeným, takže informace v textu je a zamyká se hledání: pořadí musí sedět přesně. Start z pravdy drží (`window_climb_starts_run.txt`, poslední běh: 1,000). Hrubou silou přes pořadí je to mimo dosah (17! pořadí). Znovu nezkoušet.

**S daným pořadím: jde** (`given_order_*_run.txt`). Starty EM padají do dvou hladin: osm stránek, `core`, k = 5: −4,89 (pravda) a −5,37; úspěšný start vrátí 0,97 až 0,99 písmen a všechny symboly na správný řádek. Úspěšných 9 z 28 startů na osmi stránkách, 2 z 18 na čtyřech (1 577 symbolů; tam dva ze tří semínek nenajdou nic). Nula ze slov v jiném pořadí pravdivé hladiny nedosáhne. Z toho rodina `autokey_orders` (`../2026-11-23_autokey_orders/`): pořadí se nehledá, bere se ze seznamu.

**Řez přes mezeru (`across`)**: koncovka slova a přední kus dalšího slova jako jeden symbol; osm stránek, 6 000 symbolů.

- Kontrola: zasazená latina se čte při 68 druzích symbolů a skóre trojicemi (`across_control_triples_run.txt`: 0,999 písmen); při 113 druzích nebo skóre dvojicemi ne (0,09 a 0,02).
- Bez kroku (`across_none_triples_run.txt`): rukopis −4,561, čtyři nuly −4,635 až −4,663, odstup +0,074 (tolik dělá šev); slovník baterie 0,54 proti 0,72 u zasazené latiny (ta 1,00 písmen zpátky). Čtení jsou dvojice „te co ta fe re tu ta te“.
- Pevný krok po stránce 1 až 16 (`across_page_*_run.txt`): zasazený text 16 ze 16; rukopis −0,06 až +0,23 nad nulami, baterie tam, kde běžela (kroky 6, 8, 16), slovník 0,41 až 0,46.
- Pevný krok po řádku 1 až 16 (`across_line_*_run.txt`): zasazený text 10 ze 16 (kroky 1, 2, 6, 7, 9, 13 ne, ty jsou nesouzené); rukopis +0,02 až +0,34 nad nulami, slovník 0,43 až 0,50.
- S každým krokem stojí rukopis o 0,95 až 1,4 bitu na symbol níž než bez kroku (−5,51 až −5,96 proti −4,56); zasazený text s pravým krokem má −5,08. Krok tedy strukturu rukopisu rozbíjí, nečte.

**Meze.** Jedna délka zasazeného textu a jeden skrytý násobek u hledání bez pořadí; odstupy do 0,34 u kroku po řádku leží v šumu hledání (až 0,4 bitu na symbol mezi běhy, viz `../2026-11-22_untwist_tongues/`) a nikdo je neopakoval s jiným semínkem, rozhoduje slovník baterie a skóre proti řezu bez kroku. Past testu E u dvouznakových symbolů: baterie čte krátká slova i u nul.
