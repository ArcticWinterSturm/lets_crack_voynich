# 2026-11-24 battery_limits

```toml
jmeno = "battery_limits"
datum = 2026-11-24
co = "Mez baterie a čtenáře se stavem (zeď P4): texty, které nejsou latinská próza po písmenech, zašifrované nejjednodušším členem (prostá záměna do 17 míst řady; člen PLANTED rodiny round_trip), protažené baterií tak, jak ji rodiny používají na konci, a čtenářem `letters`"
otazka = "Pozná baterie „přečteno“ u správného čtení textu, který není próza po písmenech: latina s nerozepsanými zkratkami, recept s čísly a lékárnickými značkami, text po slabikách, nomenklátor, jazyk mimo seznam 27? A pozná ho u prózy samotné?"
mira = "untwist.judged_by_battery (decrypt.measure, nula `words`, jeden klíč): přečteno = C i E z >= 5 (round_trip.planted_holds); na cestě záměny navíc nula `dealt` (výchozí baterie) a čtenář `letters` bez otočení (reader_sweep: beyond, písmena vrácená)"
nula = "nula baterie týmž kódem: `words` (slova řádku v jiném pořadí, 3 losy) a `dealt` (místa řádku rozdaná mezi jeho slova); čtenář: zamíchané řádky a text z vlastního řetězu znaků"
kontrola = "kladná: latinská próza (zadržený text baterie) na obou cestách; záporná: šum (místa losovaná rovnoměrně, délky slov prózy). Próza na cestě round_trip přečtená (C z 13,4, E z 82,1), šum na obou cestách ne"
skript = "workbench/b0/2026-11-24_meze/meze_battery_limits.py (texty, cesty, baterie, čtenář), meze_limits_table.py (tabulka)"
commit = "viz git log"
verdikt = "platí jako mez: s nulou rodin `words` baterie nevidí žádnou šifru bez stavu, která zachová slovo otevřeného textu jako slovo šifry (ani dokonale přečtenou prózu); týká se členů bez stavu souzených touto nulou (untwist_sweep a untwist_tongues s `none`, čtenář `letters` bez otočení, autokey_orders jen s klíčem nulovaným na začátku slova), ne last_orders; vidí jen jazyk, který běží přes hranice slov, a tam čte i maďarštinu a staročeštinu jako „přečteno“; slabičný kód nevidí nikdy"
vysledek = "cesta záměny, nula words: 0 z 12 přečteno, próza C z 0,2, E z 0,2 (řešič přitom čte „in hoc libro contenta cui liber dicitur“); nula dealt: přečteno 9 z 12 včetně slabik po 200, staročeštiny a kumánštiny (řešič čte nesmysl); cesta round_trip: přečteno próza, zkratky, stažení, recept, nomenklátor 50 a 200, maďarština, staročeština; nepřečteno slabiky 60 a 200, kumánština, šum; E (podíl písmen v latinských tvarech) dělí latinu 0,70 až 0,88 od ostatního 0,37 až 0,50; na cestě round_trip, na cestě untwist je zasazená latina 0,56 až 0,74; čtení rukopisu v round_trip 0,29 až 0,33"
fakta = ["I386"]
soubory = ["battery_limits_run.txt", "limits_table_run.txt"]
data_v_gitu = true
vyplneno = "subagentka agentky kola (worktree meze_1124), 24. 11. 2026"
```

**Otázka.** Inventura nosných předpokladů agentky kola (24. 11.): všechna „ne s kontrolou“ od 13. 11. ověřují jen jedno, latinskou prózu po písmenech v 17 třídách. Tady se měří, k čemu jsou slepá. Volby textů jsou agentky, ne jeho.

**Texty** (všechny latinské kromě receptu z textu, který baterie drží mimo své modely, `latin_bacon_secretum_secretorum`):

- `prose`: próza, písmena složená do 17 tříd (kladná kontrola).
- `abbrev`: totéž s nerozepsanými zkratkami podle Cappelliho: sigla `et est quod enim autem uel esse`, předpony `per- pro- prae- con-`, koncovky `-rum -que -tur -us`, koncové `m`/`n` jako tah; každá značka vlastní symbol, pravidlo vzaté s pravděpodobností 0,7.
- `contract`: tytéž zkratky bez značky, jen vypuštěná písmena (`dns`, `scs`, `gra`, `oms`).
- `recipe`: věty Platearia (`latin_platearius_practica`) se značkou unce, drachmy nebo skrupule; římské číslice jako písmena `i v x`, tři značky jako vlastní symboly. Text je v latinském modelu baterie (zkreslení směrem k „přečteno“).
- `syll60`, `syll200`: latina po slabikách (jedna souhláska k další slabice, dvě se dělí, kromě němé s likvidou; `ae oe au` jedno jádro), 60 nebo 200 nejčastějších slabik je jednotka, jiná slabika po písmenech; každá jednotka kód ze dvou znaků řady (77 a 217 druhů jednotek).
- `nomen50`, `nomen200`: nomenklátor, 50 nebo 200 nejčastějších slov kód ze dvou znaků, ostatní po písmenech.
- `hungarian`, `oldczech`, `cuman`: jazyky mimo 27 baterie, latinkou (kumánské `ɣ ı ŋ` jako `g i n`).
- `noise`: šum (záporná kontrola).

**Výsledek.**

Cesta záměny (slova otevřeného textu = slova šifry, řádky jeho čtyř stránek, ~4 000 míst na text):

| text | nula `words` (rodiny) | nula `dealt` | čtenář `letters`: beyond, písmena zpět |
|---|---|---|---|
| prose | ne (C z 0,2; E 0,83 z 0,2) | ano (C z 281; E z 120) | −0,122; 0,986 |
| abbrev | ne (C z −9,0; E 0,78 z −3,7) | ano (61; 65) | −0,108 |
| contract | ne (0,3; E 0,78 z 0,2) | ano (4 086; 10,3) | −0,107; 0,957 |
| recipe | ne (5,6; E 0,88 z 0,5) | ano (81; 16) | −0,145 |
| syll60 | ne (0,7; E 0,40 z −0,6) | ne (76; 0,4) | −0,080 |
| syll200 | ne (0,6; E 0,43 z 0,0) | ano (40; 9,7) | −0,075 |
| nomen50 | ne (−5,0; E 0,76 z −0,7) | ano (50; 12) | −0,106 |
| nomen200 | ne (3,4; E 0,76 z 0,1) | ano (88; 106) | −0,129 |
| hungarian | ne (11,4; E 0,49 z 0,3) | ne (80; 1,6) | −0,090; 0,136 |
| oldczech | ne (−0,1; E 0,50 z 2,3) | ano (25; 6,0) | −0,097; 0,376 |
| cuman | ne (0,7; E 0,48 z 0,6) | ano (487; 22) | −0,090; 0,150 |
| noise | ne (0,5; E 0,39) | ne (−1,8; 0,7) | −0,005 |

Cesta round_trip (člen `q4+thread4+thread2+item|none|f0|aim:plain.q1|page`, text zapsaný do tvaru jeho čtyř stránek přes hranice slov, zpětné čtení 1,000 u všech textů, nula `words`):

| text | přečteno | C z | E (z) |
|---|---|---|---|
| prose | ano | 13,4 | 0,76 (82) |
| abbrev | ano | 17,1 | 0,74 (56) |
| contract | ano | 10,6 | 0,72 (19) |
| recipe | ano | 27,8 | 0,81 (19) |
| syll60 | ne | 2,4 | 0,47 (0,7) |
| syll200 | ne | 4,6 | 0,40 (0,1) |
| nomen50 | ano | 14,5 | 0,72 (18) |
| nomen200 | ano | 221 | 0,70 (28) |
| hungarian | ano | 8,0 | 0,44 (11) |
| oldczech | ano | 33,6 | 0,46 (5,6) |
| cuman | ne | 4,5 | 0,48 (28) |
| noise | ne | −1,3 | 0,37 (0,2) |

**Tabulka mezí** (co baterie vidí):

- **Slovo za slovo (šifra zachová slovo otevřeného textu): nevidí nic.** S nulou rodin `words` je i dokonale přečtená próza „nepřečteno“ (C z 0,2, E z 0,2), přestože řešič vypíše `in hoc libro contenta cui liber dicitur secretum secretorum`. Nula, která přehází celá slova, nechá řešiči tytéž latinské tvary, takže zisk je nula. Totéž čtenář: beyond −0,12 u prózy, ačkoli vrátí 0,986 písmen. Slepí ke každé šifře, kde slovo rukopisu je slovo otevřeného textu, jsou tedy **členové bez stavu** souzení nulou `words`: členové bez pootočení (`none`) v `untwist_sweep` a `untwist_tongues`, čtenář `letters` bez otočení a `autokey_orders` jen ve variantě, kde se klíč nuluje na začátku slova. `last_orders` slepá není: stav tam je vlastnost slova před, přeházení slov ho rozbije a zasazené texty se nacházejí (zpřesnění původní agentky kola, 24. 11.).
- **Nula `dealt` nerozlišuje.** Řekne „přečteno“ i nesmyslům (slabiky po 200, staročeština, kumánština; řešič čte `n t c tu uel uie`). Vidí jen, že slova mají vnitřní stavbu. Proto ji rodiny nepoužívají, a správně.
- **Text přes hranice slov (round_trip): vidí jazyk, ne latinu.** Latinu vidí se zkratkami, bez nich, recept i nomenklátor do 200 slov (C z 10 až 221). Maďarštinu a staročeštinu označí „přečteno“ (C z 8 a 34, E z 11 a 5,6), přestože latina řešiče je nesmysl. Kumánština těsně ne (C z 4,5).
- **Slabika jako jednotka (kód ze dvou znaků): nevidí nikdy** (C z 0,6 až 4,6 na obou cestách).
- **Co rozlišuje: holá hodnota E, ale hranice je vlastnost cesty.** Podíl písmen v latinských tvarech tady dělí latinské texty (0,70 až 0,88) od ostatních (0,37 až 0,50) na obou cestách a bez nuly. Hranice 0,70 platí pro `round_trip`, ne pro `untwist`. Čísla z checkpointů od původní agentky kola: zasazená latina na cestě untwist (zpět > 0,9) má E medián 0,658, spodek 0,56 až 0,60, nejvýš 0,74. Rukopis v `untwist_tongues` (n 2 050) medián 0,362, q90 0,488, nejvýš 0,617; v `untwist_sweep` (n 799) nejvýš 0,615. Šest nejvyšších rukopisných členů jsou všichni `none`, 0,60 až 0,62. Věta „přehlédnutý zásah není“ tedy platí jen pro `round_trip`: tam mají čtení rukopisu (`summary_s12_run.txt`, nejlepší členové) 0,29 až 0,33, pod všemi texty tady. U `untwist` to rozhodne až nula, která slovo za slovo vidí; tu staví původní agentka kola v `box.battery` a texty `prose`, `noise`, `hungarian` a `syll200` odsud bere jako kontrolu.

**Meze.** Jeden text na druh, jeden klíč, 3 losy nuly (jako rodiny); kódy slabik a nomenklátoru náhodné dvojice znaků; recept v modelu baterie; čtenář jen na cestě záměny, bez otočení; d1, d2 se nečtou (jako `round_trip`). Je to mez nástroje, ne nález o rukopisu.

**Nová hypotéza z anomálie.** Členové bez stavu se soudili jen nulou `words`, slepou k šifře slovo za slovo. Hypotéza: slovo rukopisu je zašifrované slovo otevřeného textu (záměna nebo kód bez přenosu přes mezeru). Rozhodne ji nula, která slovo za slovo vidí (symboly uvnitř slova v novém pořadí, řetěz dvojic; staví ji původní agentka kola), nebo holá E proti zasazené latině téže cesty: na `untwist` stojí nejvyšší rukopisní členové `none` (0,60 až 0,62) u spodku zasazené latiny (0,56 až 0,60).

**Soubory.** `battery_limits_run.txt` (výpisy 24 běhů, jeden text a cesta na běh, ~4 až 7 min na jádře), `limits_table_run.txt` (tabulka).
