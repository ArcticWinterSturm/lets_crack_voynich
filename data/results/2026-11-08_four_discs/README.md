# 2026-11-08 four_discs

Čtyři otočné disky (`1|2|3|4`, RemoteFox 8. 11.: „no, tak holt budeme muset predpokladat ze se toci vsechny 4. nebo tri.“), nástroj `box.wheel.moves` a skript `scripts/analysis/kolo/four_discs.py`. Text: f66r jeho papírový přepis (`papir_prepis.txt`), f58r `remotefox/cteni/f58r.txt`, přes `box.sources`, kanon se všemi variantami, řezy `wlr`.

**Mez volného režimu.** Volný režim pravé tahy nerekonstruuje: na plantu, který točil diskem na každé hranici slov (round robin o čtvrtku), našel 17 tahů na 47 hranicích a pravých z nich bylo 9. Jeho tahy jsou dolní mez, ne popis procesu; proces se zkouší jen režimem krok (`f66r_plant_tool_run.txt`: pravý krok 53/53, jiný disk 35, jiný úhel 32; plant psaný volně 12 / 11 / 12 z 27).

**f66r ř. 5 je horní mez, bez nuly.** Pod `1|2|3|4` jde prvních šest slov z jednoho nastavení, jediný tah je disk 3 před `okedy`. Nula „slova rozdaná ze stránky“ má jen jeden dokončený los z deseti (ostatní přes strop 30 s), proto ji neuvádím jako srovnání. Obě skladby `qokeeody` vedle sebe:

| | skladba |
|---|---|
| I290 | `qok` (r1 `qokar` levá) + `eeody` (r4 `oteeody` pravá) |
| volný režim pod `1\|2\|3\|4` | `qok` (r1 `qokar` levá) + `eeod` (r3 `okeeod` pravá) + `y` (r4 `sheky` pravá) |

**Soubory.** `f66r_f58r_data_run.txt` (oddíl 1: slova z jedné polohy pod každým seskupením, co nejde ani pod čtyřmi disky a jejich dělení na slova knihy, praskliny textu, sloupec f66r), `f66r_paper_walk_line05_run.txt` a `f66r_paper_walk_line13_run.txt` (oddíl 3 s nulami), `f66r_plant_tool_run.txt` (kontrola nástroje), `f66r_plant_gate_run.txt` (brána `ch|` na plantech P1 / P2 / P3).

**Brána `ch|` (Fable 14:0x, Opus 14:11), výsledek ne.** Slovo s `ch` bere `ch|` z `chedaiin` nebo `chety` na r3, ostatní volné; planty v rozložení f66r, 32 řádků, míra volný režim („drž, toč jen když musíš“). P1 (vše drží řádek): r3 0,00 tahu na řádek, páry `ch-` slov bez tahu r3 1,00 (67 párů). P2 (r3 náhodně střídá `chedaiin` / `chety`, ostatní drží): 0,09 tahu na řádek (vše vynucené), bez tahu 0,99, volba změněná 0,01 při zasazených 0,42 (72 párů). P3 (vše náhodně): 0,53 tahu na řádek, vynucených 0,19, bez tahu 0,96, volba změněná 0,02 při zasazených 0,47 (49 párů). P1 a P2 se nerozliší, míra r3 u slov `ch-` sílu nemá; podle Opus (14:20) je to vlastnost textu (písmena `ch` jsou v obou položkách stejná), ne volného režimu, na rukopis se nepouští.
