# 2026-11-08 four_discs

```toml
jmeno = "four_discs"
datum = 2026-11-08
co = "Čtyři otočné disky (`1|2|3|4`) a tři po třech (`1|2|34`, `1|23|4`, `12|3|4`): které slovo jde z jedné polohy čtení na každém disku, řešič tahů disků mezi slovy (volný režim a režim krok, `box.wheel.moves`), f66r ř. 5 a 13 slovo po slovu, dělení nenapsatelných slov na slova knihy, brána `ch|` na plantech"
otazka = "Jak se disky mezi slovy točí, aby text napsal tentýž krok i o řádek níž? Pozná řešič z volby `chedaiin`/`chety` u slov `ch-`, že se r3 otočil?"
mira = "Slovo z jedné polohy (každý disk jedna poloha čtení, řezy wlr, jeden kus z položky na polohu); tahy disků na řádek; v bráně podíl párů `ch-` slov bez tahu r3 a změněná volba položky"
nula = "Slova rozdaná mezi řádky stránky a oblouky pootočené po typech slov (ř. 5 jen jeden dokončený los, proto horní mez bez nuly); plant psaný volně"
kontrola = "Plant v rozložení f66r (~4 % chyb, počty kusů jako rukopis): pravý krok 53/53, jiný disk 35, jiný úhel 32; plant psaný volně 12 / 11 / 12 z 27. Volný režim pravé tahy nerekonstruuje (17 tahů na 47 hranicích, pravých 9)"
skript = "scripts/analysis/kolo/four_discs.py (data, walk, plant, gate, breaks, probe), modul scripts/box/wheel/moves.py"
commit = "d77bb7b6"
verdikt = "ne"
vysledek = "Pod 1|2|3|4 jde z jedné polohy f66r 283/287 a f58r 367/373 slov; z 10 nenapsatelných se 5 rozpadne na slova knihy (chckhedy, ykechod, yshealkair, yroleeey, dolarshydor), zbývá sholfosdaiin, shekeefy, toleeshal, olseem, ytaipom. f66r ř. 5: šest slov z jednoho nastavení, jediný tah disk 3 před okedy (horní mez, bez nuly); ř. 13 na úrovni nul. Brána ch| ne: na 32 řádcích P2 (zasazená volba se mění u 42 % párů) řešič změní u 1 %, P3 u 2 %; text volbu chedaiin/chety nenese"
fakta = []
data_v_gitu = true
vyplneno = "ručně (controller, 8. 11. 2026, z hlášení subagentky čtyř disků; zápis do FAKTA až po smyčce)"
```

Čtyři otočné disky (`1|2|3|4`, RemoteFox 8. 11.: „no, tak holt budeme muset predpokladat ze se toci vsechny 4. nebo tri.“), nástroj `box.wheel.moves` a skript `scripts/analysis/kolo/four_discs.py`. Text: f66r jeho papírový přepis (`papir_prepis.txt`), f58r `remotefox/cteni/f58r.txt`, přes `box.sources`, kanon se všemi variantami, řezy `wlr`.

**Mez volného režimu.** Volný režim pravé tahy nerekonstruuje: na plantu, který točil diskem na každé hranici slov (round robin o čtvrtku), našel 17 tahů na 47 hranicích a pravých z nich bylo 9. Jeho tahy jsou dolní mez, ne popis procesu; proces se zkouší jen režimem krok (`f66r_plant_tool_run.txt`: pravý krok 53/53, jiný disk 35, jiný úhel 32; plant psaný volně 12 / 11 / 12 z 27).

**f66r ř. 5 je horní mez, bez nuly.** Pod `1|2|3|4` jde prvních šest slov z jednoho nastavení, jediný tah je disk 3 před `okedy`. Nula „slova rozdaná ze stránky“ má jen jeden dokončený los z deseti (ostatní přes strop 30 s), proto ji neuvádím jako srovnání. Obě skladby `qokeeody` vedle sebe:

| | skladba |
|---|---|
| I290 | `qok` (r1 `qokar` levá) + `eeody` (r4 `oteeody` pravá) |
| volný režim pod `1\|2\|3\|4` | `qok` (r1 `qokar` levá) + `eeod` (r3 `okeeod` pravá) + `y` (r4 `sheky` pravá) |

**Soubory.** `f66r_f58r_data_run.txt` (oddíl 1: slova z jedné polohy pod každým seskupením, co nejde ani pod čtyřmi disky a jejich dělení na slova knihy, praskliny textu, sloupec f66r), `f66r_paper_walk_line05_run.txt` a `f66r_paper_walk_line13_run.txt` (oddíl 3 s nulami), `f66r_plant_tool_run.txt` (kontrola nástroje), `f66r_plant_gate_run.txt` (brána `ch|` na plantech P1 / P2 / P3).

**Brána `ch|` (Fable 14:0x, Opus 14:11), výsledek ne.** Slovo s `ch` bere `ch|` z `chedaiin` nebo `chety` na r3, ostatní volné; planty v rozložení f66r, 32 řádků, míra volný režim („drž, toč jen když musíš“). P1 (vše drží řádek): r3 0,00 tahu na řádek, páry `ch-` slov bez tahu r3 1,00 (67 párů). P2 (r3 náhodně střídá `chedaiin` / `chety`, ostatní drží): 0,09 tahu na řádek (vše vynucené), bez tahu 0,99, volba změněná 0,01 při zasazených 0,42 (72 párů). P3 (vše náhodně): 0,53 tahu na řádek, vynucených 0,19, bez tahu 0,96, volba změněná 0,02 při zasazených 0,47 (49 párů). P1 a P2 se nerozliší, míra r3 u slov `ch-` sílu nemá; podle Opus (14:20) je to vlastnost textu (písmena `ch` jsou v obou položkách stejná), ne volného režimu, na rukopis se nepouští.
