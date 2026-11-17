# 2026-11-13 dial_sieve

```toml
jmeno = "dial_sieve"
datum = 2026-11-13
co = "Dva otočné disky nastavené písmeny na kole 12|3|4 (RemoteFox 10. 11.: zobáček se nastaví na písmeno, další značky a otočení dalších disků říkají, co se z kterého slova uřízne): každý disk má značku, která se staví na znak písmene v jedné čtvrtině řady, disky se střídají, po písmenu se opíše jeden kus pod jedním nožem. Programy, které napíšou začátek ř. 5 f66r, a co tytéž programy píšou jinde."
otazka = "Které programy toho tvaru napíšou `qokeeody qokeody qokeody qokar` za sebou, a drží totéž o řádek níž a na dalších stránkách?"
mira = "Slovo je napsané, když jeho znaky jsou kusy nějaké řady písmen z polohy, na které skončilo slovo před ním (volná na začátku řádku a po nenapsaném slově). Bez klíče a bez jazyka: nutná podmínka bez výplně. Slovo s lavicí s vysokým znakem se počítá zvlášť a uvolní polohu. Značka leží kdekoli na znaku písmene (`--on sign`) nebo na jeho středu (`--on middle`)."
nula = "Žádná: je to výčet toho, co tvar napíše. Počet přes stránky bez rozdaného kola nebo rozdaných řádků neříká, jestli je to víc než náhoda."
kontrola = "tests/analysis/test_dial_sweep.py, tests/box/wheel/test_dialing.py (tabulka proti kolu otočenému rukou; `qok` z `qokar` se zobáčkem r3 na `d` q4; `eeody` se značkou 171' r4 na `o`, `eody` na sousedním `172`), tests/analysis/test_dial_sieve.py."
skript = "scripts/analysis/kolo/dial_sweep.py (run, jobs, summary, read); scripts/analysis/kolo/dial_sieve.py (line, read, list, run, jobs, summary); scripts/box/wheel/dialing.py"
commit = "viz git log"
verdikt = "ne, i s nulou: značky na vylosovaných úhlech dají přes celý tvar totéž co zvláštní znaky jako značky (5 losů), takže čitelné abecedy nejsou nález o značkách; zlom na `ch` na značkách nestojí a platí. Dříve: ne pro tvar „dva disky, jeden nůž a jeden druh kusu na disk“: z 4 198 400 postupů nemá žádný zároveň aspoň 0,7 slov stránek a aspoň 0,5 rozeznatelných písmen; čitelné abecedy napíšou polovinu slov a nepíšou hlavně slova s `ch`. První várka `dial_sieve.py run` (čtvrtina řady pevná pro disk na celý řádek) nejela, běžel jen její zkušební díl: není to výsledek"
vysledek = "Z 67 174 400 programů tvaru napíše první čtyři slova ř. 5 za sebou 284 se značkou na středu znaku a 28 702 se značkou kdekoli na znaku (17 321 postupů bez ohledu na čtvrtiny; 10 040 programů napíše celý řádek). Program se dvěma kusy (`qok` nožem r3 na r1, druhý kus pevným zobáčkem r1 na r4) napíše `qokeeody qokeody qokeody`, `qokar` ne, a na čtyřech stránkách 206 z 1 082 slov bez lavice (0,19). Programy po jednom znaku napíšou až 0,76 slov, ale čtenář u nich písmeno rozezná na méně než polovině poloh."
fakta = ["I314", "I315", "I316", "I317", "I318", "I319"]
soubory = ["dial_sweep_run.txt", "dial_sweep_without_run.txt", "dial_sweep_read_line5_program_run.txt", "dial_sweep_read_readable_run.txt", "dial_sweep_read_most_of_both_run.txt", "dial_sieve_line_f66r54_run.txt", "dial_sieve_line_f66r54_sign_run.txt", "dial_sieve_list_run.txt", "dial_sieve_read_line5_program_run.txt", "dial_sieve_read_one_sign_program_run.txt", "probe_run.txt", "dial_sweep_against_run.txt", "dial_sweep_grow_run.txt", "dial_sweep_read_grown_run.txt", "dial_sweep_without_grown_run.txt"]
data_v_gitu = true
vyplneno = "ručně (agentka kola, 13. 11. 2026)"
```

**Proč.** RemoteFox 13. 11. odsouhlasil návrh agentky kola („souhlasim s navrhem“): písmeno postaví značku svého disku na svůj znak řady, druhý disk zůstane, kde ho nechalo písmeno předtím, a opíše se kus, který značka jednoho disku uřízne na prstenci druhého (nebo pevná značka na prstenci otočného disku). Metoda je jeho z 8. 11.: hypotéza z jednoho místa, beze změny o řádek níž.

**Tvar.** Kolo `12|3|4`: prstence 1 a 2 stojí, 3 a 4 se točí každý sám. Značka nastavení je zvláštní znak prstence (r3: `x`, `v` z `vo`, `172`, `v`; r4: `v`, `170`, `x`, `171'`, `x`). Po písmenu disku se opíše část: nůž, který má ten disk na jedné straně, druh kusu (celá položka, znak pod značkou, kus před nebo za značkou se znakem pod ní, bez něj, nebo kam ho je víc). 320 nastavení × 2 pořadí disků × 320 × 328 částí = 67 174 400 programů.

**Stopa z ř. 5** (přímý výpočet, test). Pod pevným zobáčkem `v` r1:0 leží na prstenci 4 `oteeody`. Se značkou `171'` (r4:17) kdekoli na `o` třetí čtvrtiny řady leží zobáček na `t` a za ním zbude `eeody`; se značkou na sousedním `172` druhé čtvrtiny přejde zobáček konec `t` a obě `e`: `eeody`, `eody`, `ody`. Se zobáčkem `v` r4:1 jako značkou: `eeody` na `t` první čtvrtiny, `eody` na sousedním `169v`, `ar` na `v` nebo `x` druhé čtvrtiny. Znaky prstence 4 jsou široké 1,2 až 2,5° a značka sedí na znaku řady do asi 1° od středu, proto je přesný střed ostřejší než ruka i sken a výchozí je značka kdekoli na znaku.

**Program z ř. 5 o řádek níž** (`dial_sieve_read_line5_program_run.txt`, klíč `92.3.19.86`). Prstenec 3 se staví zobáčkem `vo` na znak čtvrté čtvrtiny a opisuje se kus prstence 1 před ním bez znaku pod ním; prstenec 4 se staví zobáčkem `v` na znak první čtvrtiny a opisuje se kus pod `v` r1:0 za ním bez znaku pod ním.

| disk | znak řady → kus |
|---|---|
| prstenec 3 | `l` → `q`, `d` → `qo` / `qok`, `r` → `qoka`, `v` → `o` / `ok`, `x` → `oka`, `k` → `o` / `ok` / `oka`, `169v` → `sh` / `shk`, `t` → `shk` / `shke` / `shkea`, `s` → `d` / `dy`, `170` → `dyd` / `dyda`, `e` → `sh` / `she`, `172` → `s`, `o` → `dara`; `m`, `p`, `171`, `y` nic |
| prstenec 4 | `t` → `eeody` / `teeody`, `169v` → `dy` / `eody` / `ody`, `171` → `eky` / `ky`, `172` → `al` / `dal`, `f` a `170` → `y`; ostatních 11 znaků nic |

Na f66r napíše `qokeeody qokeody qokeody` (ř. 5), `okal`, `qokal`, `okeody`, `qokeody`, `qokaldy`, `qoky`, `oky`, `shky`, `shdy`, `shedy`, `dyky`, `dal`, `dalshedy`. Nenapíše `qokar` (kus `ar` leží až ve druhé čtvrtině), `daiin`, nic s `ch`, `ol`, `okedy`, `chedy`, `dar`. Přes čtyři stránky s čtvrtinami volnými po řádku 206 z 1 082 slov bez lavice v řadě, nejdelší řada 3 slova, začátek řádku (3 slova) u 1 ze 134; se značkami na středech jde písmeno napsat na polovině poloh.

**Hledání přes celý tvar.** Se značkou na středu (`dial_sieve_line_f66r54_run.txt`, 13,5 min): 284 programů; třicet nejlepších píše jeden znak na písmeno a napíše v řadě nejvýš 447 z 1 082 slov (0,41). Se značkou kdekoli na znaku (`dial_sieve_line_f66r54_sign_run.txt`, 31 min): 28 702 programů, z nich po řádku dál 4 slova 12 827, 6 slov 4 806, 7 slov 1 029, celý řádek 10 040. Nejlepší program po jednom znaku (`dial_sieve_read_one_sign_program_run.txt`, klíč `91.4.9.65`) napíše s tolerancí 0,76 slov stránek, ale písmeno čtenář rozezná jen na 0,45 poloh; nepíše `ch`, `aiin`, `p`.

**Várka pro pool.** `scripts/dial_sieve_anchor.json`: 17 321 postupů (značky, pořadí disků, části; čtvrtiny volné), jejichž některý program napíše první čtyři slova ř. 5. `dial_sieve.py run` spočítá každý přes čtyři stránky: po řádku nejlepší čtvrtiny, slova v řadě, začátky řádků, a kapacitu (se značkami na středech: na kolika polohách písmeno něco napíše a na kolika ho čtenář rozezná). Ověřovací běh `probe_run.txt`: 6 postupů 185 s, 114 MB. Job soubor `data/dial_sieve_jobs.txt`, 600 dílů. Várka nejela, běžel jen ověřovací díl; místo ní běžel celý tvar níž.

**Celý tvar, písmeno na kterékoli kopii znaku** (`dial_sweep.py`, pool, 200 dílů, ~11 jádro-hodin; `dial_sweep_run.txt`). První várka (`dial_sieve.py run`, čtvrtina řady pevná pro disk na celý řádek) byla volba agentky proti kanonu (bod 5, RemoteFox 20. 10.: „jedno písmeno má 4 položky na kruhu 2“) a nejela; běžel jen její zkušební díl. Ve druhé smí písař u každého písmene postavit značku na kteroukoli ze čtyř kopií znaku; polohy jsou matice 68 × 68 míst. Z 4 198 400 postupů napíše první čtyři slova ř. 5 za sebou 107 753; ty mají skóre přes čtyři stránky (1 082 slov bez lavice) a kapacitu se značkami na středech znaků.

| slov stránek aspoň \ rozeznatelných písmen aspoň | 0 | 0,3 | 0,5 | 0,7 | 0,9 |
|---|---|---|---|---|---|
| 0,3 | 99 451 | 92 367 | 82 005 | 53 548 | 681 |
| 0,5 | 31 028 | 23 944 | 14 717 | 2 267 | 15 |
| 0,7 | 7 120 | 1 367 | 0 | 0 | 0 |
| 0,8 | 7 072 | 1 359 | 0 | 0 | 0 |
| 0,9 | 4 256 | 465 | 0 | 0 | 0 |

Nejvíc slov 0,998, nejvíc rozeznatelných písmen 0,971, nejvíc obojího naráz (menší z obou podílů) 0,658. Co napíše přes 0,7 slov, čtenář rozezná pod 0,5; je to jeden znak na písmeno. Postupy s nejvíc obojím (`17.4.252.1`: 0,658 slov, rozezná se 0,71) berou po písmenu prstence 4 jeden znak prstence 1 pod značkou prstence 4 a po písmenu prstence 3 začátek položky prstence 3 pod pevnou značkou řady.

**Čitelná abeceda, která napíše polovinu knihy** (`dial_sweep_read_readable_run.txt`, klíč `15.4.183.66`; patnáct postupů má slov ≥ 0,5 a rozeznatelných písmen ≥ 0,9). Slovo začíná prstencem 4: po jeho písmenu se opíše začátek položky prstence 1 před značkou `x` r4:33 včetně znaku pod ní (30 kusů: `a d da daii dar dda def dka dshd dyda ka karo o of oke okee op ote p pchch q qoka r rk s sal sh she shk soef`), po písmenu prstence 3 konec položky prstence 3 za pevnou značkou `172` řady (28 kusů: `aiin ar chey chor d dar edaiin edar eeod eodal es ety f iin in keeol l n o ol or r ro ros s tal tey y`). Každé ze 17 písmen jde napsat (1,00), čtenář jich rozezná 0,94, slov napíše 546 z 1 082 (0,505): `pdaiin`, `okal okedy qokal okedy`, `qokeeody qokeody qokeody qokar`, `dsheol okaiin sheodaiin`, `dol kaody qokeody qopaiin dair das okyd`, `dsholdaiir dalky shky qoky`. Nenapíše 536 slov a nahoře jsou samá slova s `ch`: `chol` 10, `chedy` 8, `chor` 8, `chdy` 6, `chy` 5, `cheey` 5, `chal` 5, `cheky`, `cheor`, `cheol`, `otchedy`, `otchdy`, `choky`, `qokchdy` po 4.

**Zlom je `ch`** (zkouška s kontrolou: týž postup, ze slov vyjmutý jeden znak; zisk proti 546):

| vyjmutý znak | čitelná abeceda `15.4.183.66` | program z ř. 5 `5.3.19.86` (základ 356) |
|---|---|---|
| `ch` | +165 (0,657) | +103 (0,424) |
| `e` | +50 | +37 |
| `q` | +22 | +26 |
| `t` | +19 | +5 |
| `k` | +2 | −15 |
| `sh` | −32 | −7 |
| `d`, `y`, `l`, `r`, `s` | −8 až −27 | −59 až +23 |
| `a` | −73 | −109 |
| `o` | −158 | −63 |

U obou čitelných abeced je `ch` jediný znak, jehož vyjmutí výrazně pomůže; `sh` ne. U postupu po jednom znaku (`17.4.252.1`) pomůže jinak `e` (+156) a `r` (+92), `ch` +15. Sedí to s I306, I308 a I312 z 11. 11. (slova, která nenapíše žádné rozvržení, mají hlavně `ch` uvnitř; kolo má `ch` na 6 místech, text 382×).

**Pořadí slov nehraje roli.** U žádného ze 107 753 postupů není slovo, které by šlo napsat jen z nové polohy: slovo o dvou a více kusech si oba disky nastaví znovu, takže poloha z předchozího slova nic neomezuje. Vazba „druhý disk zůstal, kde ho nechalo písmeno předtím“ působí jen uvnitř slova. Nula rozdaných řádků (`summary --deals 20`) proto dává u všech vypsaných postupů přesně počet textu a nic neměří; nula, která by tu něco řekla, je rozdané kolo, a ta spočítaná není.

**Meze.** Slov s lavicí je na čtyřech stránkách 53 z 1 135. Slovo začíná vždy týmž diskem a každý disk má jeden nůž: to jsou volby agentky, ne jeho slova. Značka kdekoli na znaku nechává v buňce tabulky víc kusů, takže čtení tam není jednoznačné; je to širší strana nutné podmínky. Kotva je jeden řádek; postup, který ř. 5 nenapíše, ve várce není.

**Příkazy k tabulkám výš** (z `data/`, `PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../scripts/analysis/kolo/dial_sweep.py …`):

- `summary checkpoints/dial_sweep_0*.json --deals 20 --show 25 > results/2026-11-13_dial_sieve/dial_sweep_run.txt`: tabulka slov × rozeznatelných písmen a nejlepší postupy.
- `without --keys 15.4.183.66,5.3.19.86,17.4.252.1 > …/dial_sweep_without_run.txt`: tabulka „Zlom je `ch`“ (ze slov vyjmutý jeden znak, každé slovo samo z volné polohy; znaky `ch sh e o d k y l a t q r s i n`). U čitelné abecedy `ch` +165, `e` +50, `q` +22, `t` +19, `i` +8, `k` +2, `s` −5, `d` −8, `y` −14, `l` −20, `r` −27, `sh` −32, `n` −49, `a` −73, `o` −158.
- `read --key 15.4.183.66 > …/dial_sweep_read_readable_run.txt`, `read --key 5.3.19.86 > …/dial_sweep_read_line5_program_run.txt`, `read --key 17.4.252.1 > …/dial_sweep_read_most_of_both_run.txt`: co postup píše řádek po řádku; druhý řádek výpisu je jeho skóre a kapacita.

**Přísnější čitelnost** (od 19:50, `dial_sweep.capacity`, třetí číslo `sure`): ze všech dvojic písmeno–kus podíl těch, kde kus nepíše žádné jiné písmeno. „Rozezná se“ (`apart`) žádá jen jeden vlastní kus na písmeno, což u postupu s více částmi na disk nestačí. Čitelná abeceda `15.4.183.66`: napsatelná 1,00, rozeznatelná 0,94, vlastních kusů 0,79. Program z ř. 5 `5.3.19.86`: 0,85 / 0,76 / 0,77. Postup po jednom znaku `17.4.252.1`: 1,00 / 0,71 / 0,42. Checkpointy `dial_sweep_0*.json` třetí číslo nemají (vznikly před ním); souhrn u nich bere `apart`.

**Růst** (`dial_sweep.py seeds`, `grow`; `scripts/dial_sweep_seeds.json`, `data/dial_sweep_grow_jobs.txt`). Semínka: postupy se slovy ≥ 0,5 a rozeznatelnými písmeny ≥ 0,7, ze shodných skóre jeden zástupce, 1 159. Ke každému se zkusí přidat jedna další část na jeden z disků (RemoteFox 8. 11.: kroků opisu „bude jich urcite vic“); která část se u písmene vezme, zůstává otevřené a čtenáři to říká kus. Zkouška na jednom semínku (`0.3.3.29`, 543 slov): 628 ze 646 rostlých postupů píše víc, nejvíc 782 slov (0,723) s rozeznatelnými 0,81 a vlastními kusy 0,69.

**Nula značek** (19:55 až 20:10; jednotlivé postupy lokálně, 200 losů; celý tvar jde do poolu jako `dial_sweep.py run --marks-draw N`, `data/dial_sweep_null_jobs.txt`, 5 losů). Každá značka postupu (značky nastavení i nože) na úhlu vylosovaném rovnoměrně po svém prstenci, jinak týž postup:

| postup | kolo, jak je | značky kdekoli: průměr (rozsah) | stejně nebo víc z 200 |
|---|---|---|---|
| program z ř. 5 `5.3.19.86`, slova | 356 | 396 (275 až 416) | 175 |
| program z ř. 5, rozeznatelná písmena | 0,76 | 0,74 (0,59 až 0,85) | 91 |
| čitelná abeceda `15.4.183.66`, slova | 546 | 499 (374 až 547) | 9 |
| čitelná abeceda, rozeznatelná písmena | 0,94 | 0,75 (0,56 až 0,91) | 0 |
| čitelná abeceda, vlastní kusy | 0,79 | 0,65 (0,47 až 0,83) | 4 |
| nejvíc obojího `17.4.252.1`, slova | 712 | 677 (508 až 712) | 38 |
| rostlý `0.3.3+100.29`, slova | 782 | 767 (674 až 782) | 43 |
| rostlý, vlastní kusy | 0,69 | 0,64 (0,57 až 0,71) | 5 |

U programu z ř. 5 nejsou zobáčky jako značky ničím zvláštní. Čitelná abeceda losy přebíjí, ale byla vybraná jako nejlepší ze 107 753, a výběr to dělá sám; poctivá nula vybírá stejně mezi losovanými značkami (pool). Do té doby je „čitelná abeceda píše polovinu knihy“ popis, ne nález o kole.

**Zlom `ch` na značkách nestojí** (týž výpočet jako `without`, značky na 30 vylosovaných místech): u čitelné abecedy i u programu z ř. 5 je `ch` znakem s největším ziskem ve všech 30 losech; čitelná abeceda `ch` +148 v průměru (+109 až +170), další `e` +44 (+6 až +94), `q` +22, `t` +18; program z ř. 5 `ch` +125 (+96 až +134), `e` +52. Kusy řezané z prstenců 1, 3 a 4 na místech daných znaky řady tedy `ch` nedodají, ať značky leží kdekoli: je to vlastnost obsahu prstenců proti textu (kolo má `ch` na 6 místech, text 382×). Výpočet je zatím jen v chatu agentky kola (sonda nad `dial_sweep.py`), bez příkazu v repu.

**Růst o jeden krok, výsledek** (pool, 100 dílů, `data/checkpoints/dial_sweep_grow_*.json`; `dial_sweep_grow_run.txt`, `dial_sweep_read_grown_run.txt`, `dial_sweep_without_grown_run.txt`). Z 1 159 semínek vzniklo 748 714 postupů s jednou další částí, 682 940 píše víc slov než jejich semínko. „Rozezná se“ je tu menší z obou čísel (písmena s vlastním kusem, podíl vlastních kusů).

| slov stránek aspoň \ rozezná se aspoň | 0 | 0,3 | 0,5 | 0,7 | 0,9 |
|---|---|---|---|---|---|
| 0,5 | 682 940 | 681 751 | 479 114 | 66 899 | 0 |
| 0,7 | 43 189 | 42 686 | 40 101 | 767 | 0 |
| 0,8 | 1 145 | 799 | 21 | 0 | 0 |
| 0,9 | 352 | 6 | 0 | 0 | 0 |

Nejvíc obojího naráz 0,724 (před růstem touž přísnější mírou 0,505). Nejlepší postup `1.4.110.35+60`: 783 z 1 082 slov, písmeno jde napsat na 0,96 poloh, vlastní kus má 0,94 písmen, vlastních kusů je 0,73. Slovo začíná písmenem prstence 4 a po něm se opíše buď začátek položky prstence 1 před značkou `x` r4:14 (25 kusů: `d daii dara dd de dka dshd dy dyd k karo o ok okee opaii ot pch qok rked s sal sh shk soe soefche`), nebo začátek položky prstence 3 před značkou `171'` r4:17 (53 kusů, mezi nimi `ch che ched cheda chet`, `dk dke dked dkeda`, `lk lke lkee lkeeo`, `of ofch ofche`, `ok oke okee okeeo`, `ot ota ote`, `sh she`, `t tch tcho`); po písmenu prstence 3 konec položky prstence 3 za pevnou značkou `169v` řady (28 kusů: `aiin ar aro dal dar edaiin eeodal eod es ey f fchey iin in kedar keeod l o ol or os r ro s tal tey ty y`). Přidaný krok je u všech nejlepších téhož druhu: začátky položek prstence 3, a ty nesou `ch`.

Po růstu `ch` zlomem není (vyjmutí `ch` +14, `e` +55, `d` +20, `k` +17). Nenapsaných 299 slov vede `cheky`, `otchedy`, `otchdy`, `qokchdy` (po 4), `cheedy`, `sheedy`, `otchy`, `chokchy` (po 3), `oteedy`, `qokeedy`, `qotedy`: `ch` uprostřed slova za jiným začátkem a konce `-edy` / `-eedy`, které kolo jako konec položky nemá (má `-eody`; totéž 11. 11., I310).

**Co růst je a co není.** Rostlý postup je „začátek slova kola + konec slova kola“ s písmeny přiřazenými znakům řady. Že tak jde složit většina slov knihy, je stará zeď (slova knihy vznikají z položek kola, kniha nese otisk kola, I295); nové je jen to, že při tom zůstává čitelnost. Jestli ta čitelnost stojí na zvláštních znacích jako značkách, řekne nula značek; do té doby další generace růstu nepouštím, každá jen přibližuje volný tvar.

**Nula značek přes celý tvar, výsledek** (pool, 5 losů × 200 dílů, `data/checkpoints/dial_sweep_null{1..5}_*.json`; `dial_sweep.py against checkpoints/dial_sweep_0*.json checkpoints/dial_sweep_null*_*.json > …/dial_sweep_against_run.txt`). Každý los je celý tvar znovu (4 198 400 postupů) se všemi značkami na úhlech vylosovaných rovnoměrně po prstenci; obě strany měřené písmeny s vlastním kusem.

| | kolo, jak je | los 1 | los 2 | los 3 | los 4 | los 5 |
|---|---|---|---|---|---|---|
| napíšou začátek ř. 5 | 107 753 | 111 708 | 103 068 | 100 753 | 106 483 | 105 796 |
| slov ≥ 0,3, rozeznatelných ≥ 0,9 | 681 | 1 088 | 1 298 | 1 102 | 1 755 | 1 001 |
| slov ≥ 0,5, rozeznatelných ≥ 0,5 | 14 717 | 15 994 | 15 457 | 14 663 | 17 107 | 13 834 |
| slov ≥ 0,5, rozeznatelných ≥ 0,7 | 2 267 | 2 825 | 4 550 | 1 942 | 4 195 | 2 344 |
| slov ≥ 0,5, rozeznatelných ≥ 0,9 | 15 | 13 | 52 | 5 | 60 | 7 |
| slov ≥ 0,7, rozeznatelných ≥ 0,5 | 0 | 0 | 2 | 8 | 11 | 0 |
| nejvíc obojího naráz | 0,658 | 0,658 | 0,658 | 0,658 | 0,658 | 0,658 |
| nejvíc rozeznatelných při slovech ≥ 0,5 | 0,941 | 0,912 | 0,971 | 0,941 | 0,941 | 0,912 |

Skutečné kolo neleží v žádném řádku nad losy; ve většině řádků je uvnitř jejich rozsahu nebo pod ním. Zvláštní znaky kola (zobáčky, `x`, 169v, 170, 171, 171', 172) jako značky nastavení a nože tedy v tomhle tvaru nedávají nic, co by nedala značka kdekoli na disku. „Čitelná abeceda píše polovinu knihy“ je vlastnost obsahu prstenců a řady (slova knihy vznikají z položek kola, I295), ne značek. Totéž platí pro růst: stojí na týchž abecedách.

**Co po nule platí.** (1) Tvar „dva otočné disky, značka každého na znaku písmene (kterákoli kopie), jeden nůž a jeden druh kusu na disk“ nepíše stránky a jeho čitelné abecedy nejsou dané značkami: ne, s nulou. (2) Zlom na `ch`: kusy řezané z prstenců 1, 3, 4 na místech daných znaky řady `ch` nedodají, ať značky leží kdekoli (30 z 30 losů); začátky položek prstence 3 ho dodají na začátku slova, uprostřed slova ne. (3) Konce `-edy` / `-eedy` kolo jako konec položky nemá. (4) Poloha z předchozího slova v tomhle tvaru nic neomezuje.

**Meze nuly.** Pět losů; losují se jen úhly značek, obsah prstenců a řada zůstávají; měřeno písmeny s vlastním kusem (`apart`), protože první várka skutečného kola vznikla před přísnějším číslem `sure`.

**Oprava k „Pořadí slov nehraje roli“ (21:30).** Věta platí jen pro postupy, které napíšou začátek ř. 5, a z konkrétního důvodu: mezi těmi 107 753 není žádný, jehož první kus slova řeže nůž mezi oběma otočnými disky (26 713 má takový nůž, ale vždy až u druhého disku ve slově, kdy jsou oba disky čerstvě nastavené). Slova ř. 5 začínají `q`, `q` je na kole jen v `qokar` na prstenci 1, a prstenec 1 stojí, takže první kus závisí na jednom disku. O tvaru obecně to neříká nic: postup, jehož první kus slova by závisel na poloze druhého disku z předchozího slova, v té množině není, protože by ř. 5 nenapsal. Důsledek (čtení agentky kola): žádný z postupů, které ř. 5 píšou, nemůže dělat šev mezi slovy, a kniha šev má (I90, I145); kotva na ř. 5 a šev se v tomhle tvaru vylučují.

**Položka kola bez jednoho znaku** (RemoteFox 8. 11.: „pokud jo, tak vynechas znak“; druh kusu `around` v `box.wheel.dialing`, sonda v chatu agentky kola). Z 247 dvojic (položka o třech a více znacích, vypuštěný znak) dá slovo čtyř stránek 50 (0,202): `oteeody` → `oteody` 3×, `oteedy` 2×; `tchor` → `chor` 8×; `sheky` → `shey` 7×; `ddal` → `dal` 15×; `sar` → `ar` 19×. Slova textu stejných délek místo položek dají 0,219 (1 000 losů, 5 % až 95 %: 0,182 až 0,263; 786 losů stejně nebo víc). Nic nad nulou: i tady je vidět jen to, že kniha nese otisk kola (slova knihy vznikají z jeho položek). Přidání toho druhu kusu k nejlepšímu rostlému postupu: 783 → 825 slov, vlastních kusů 0,73 → 0,80 (pro srovnání celé položky 845 slov a 0,36, znak pod značkou 1 064 slov a 0,30).

**Postupy, u kterých poloha z předchozího slova sahá do dalšího slova** (pool, 120 dílů, ~20 jádro-hodin, `data/checkpoints/dial_sweep_chain_*.json`; `dial_sweep.py jobs --chained --parts 120`, `dial_sweep.py chained checkpoints/dial_sweep_chain_*.json --show 12 --deals 40 > …/dial_sweep_chained_run.txt`). Část tvaru, kterou kotva ř. 5 vyřadila celou (oprava výš): první kus slova řeže nůž mezi oběma otočnými disky. Bez kotvy; 2 880 trojic (značky, první disk, taková část prvního disku), každá s každou částí druhého disku. Úloha drží postup, který napíše aspoň 0,2 slov a u kterého poloha aspoň jedno slovo zakazuje (jde napsat z volné polohy, ne z té, kde skončilo slovo před ním), a spočítá mu slova v řadě na pěti textech, kde jsou slova každé stránky rozdaná znovu po jejích řádcích. Práh 0,2 a pět rozdání jsou volby agentky.

| | postupů |
|---|---|
| zkoušeno | 933 120 |
| napíše méně než 0,2 slov | 397 867 |
| napíše víc a poloha nezakazuje nic | 524 182 |
| napíše víc a poloha zakazuje aspoň jedno slovo | 11 071 |

U těch 11 071 zakazuje poloha nejvýš 12 slov z 1 082 (medián 1, devět z deseti nejvýš 3). Slova v řadě, text minus průměr jeho pěti rozdání: medián −0,8, nejméně −6,0, nejvíc +2,0. Text nad všemi pěti rozdáními u 46 postupů, pod všemi u 3 840; při zaměnitelnosti by obojí bylo nejvýš kolem 1 845 (shody počet snižují). Kde poloha zakazuje aspoň 5 slov (253 postupů), je text nad rozdáními u žádného a pod nimi u 180; aspoň 10 slov (7 postupů): pod rozdáními 6. Dvanáct postupů s textem nejvíc nad rozdáními přepočítaných na 40 dalších rozdáních: stejně nebo víc slov v řadě než text dá 7 až 18 rozdání ze 40.

Tvar tedy pořadí slov ve směru textu nevidí: ne. Postupy sdílejí kusy (týž nůž s různou částí druhého disku), takže počty nejsou zkouška každého zvlášť.

**Proti čemu ty postupy jdou** (`dial_sweep.py chained … --forbidden 40`, konec výpisu `dial_sweep_chained_run.txt`; `dial_sweep.forbidden`, `neighbours`). U 40 postupů s textem nejvíc pod rozdáními zakazuje poloha skoro jen jeden druh sousedství: slovo na `-l` před slovem na `sh-` (`dalal | shedy`, `dal | shedy`, `ol | shedy`, `olol | sheol`, `shdol | shey`, `dal | shol`, `sheodal | sholdy`, `okeal | sheody`); totéž slovo dvakrát mezi 299 zakázanými sousedstvími není ani jednou. Z 299 zakázaných sousedství je 264 druhu `-l | sh-`; text ho má na čtyřech stránkách 22× proti 15,8 v rozdáních (40 rozdání, stejně nebo víc 2). Druhý druh, `-y | sh-` (26 zakázaných), má text naopak řidší než rozdání (26 proti 42,7). Šev je na těch stránkách vidět i přímo (výpočet v chatu agentky kola, 200 rozdání, příkaz nemá; tabulka švu sama je I90, I145 a nepočítá se znovu): `-y | q-` 69 proti 42,1 (0 z 200), `-r | sh/ch-` 75 proti 48,8 (0 z 200), `-y | sh/ch-` 81 proti 96,2 (198 z 200). Nože mezi otočnými disky v téhle podobě šev nedělají. V celém tvaru má každý kus vlastní písmeno a to je volné; šev by udělal až krok, kde jedno nastavení dá konec jednoho slova i začátek dalšího (hypotéza agentky kola, nezkoušeno).

**Rozeznatelnost písmen není čitelnost slov** (22:15; `dial_sweep.py readings --keys 1.4.110.35+60,15.4.183.66,5.3.19.86 [--either] [--on sign]`, `dial_sweep_readings_run.txt`; `dial_sweep.readings`). Čísla `apart` a `sure` výš říkají, že písmeno má někde kus, který jiné písmeno nepíše. Přímo spočítáno, kolika způsoby čtenář s kolem přečte slovo (čtení = posloupnost znaků řady pod značkami, značky na středech znaků, disky se střídají od kteréhokoli):

| postup | napíše slov z 1 082 | z nich s jediným čtením | medián čtení na slovo |
|---|---|---|---|
| program z ř. 5 `5.3.19.86` | 205 | 0,278 | 2 |
| „čitelná abeceda“ `15.4.183.66` | 412 | 0,243 | 4 |
| nejlepší po růstu `1.4.110.35+60` | 607 | 0,099 | 18 |
| týž, značka kdekoli na znaku | 850 | 0,000 | 104 |

Když slovo začíná vždy týmž diskem, jak to má tvar várek (bez `--either`): 173 / 350 / 546 slov, s jediným čtením 0,382 / 0,291 / 0,053, medián 2 / 2 / 28. Slovo „čitelná“ u abeced výš tedy znamená jen rozeznatelnost písmen po jednom; slovo po slově je nečte nikdo z nich jednoznačně, a čím víc slov postup píše, tím víc čtení má každé. Závěr o tvaru to nemění, zesiluje ho.

Ze sond mimo repo (`~/.cache/fable_kola/2026-11-13_readable/order_probe.py`, `order_rule_probe.py`, `rewrite_probe.py` a jejich výpisy; příkaz v repu nemají, do FAKTA až s ním): (1) přísné střídání disků po písmenu je volba agentky a stojí slova: nejlepší rostlý postup napíše při střídání od kteréhokoli disku 850 slov, s jakýmkoli diskem po jakémkoli 983 (0,909), ale jen 21 z 983 má jediné pořadí disků. (2) Pořadí určené stavem kola (další disk podle toho, jestli pod značkou na prstenci, který řeže, leží znak; 215 podmínek × 4 podoby; RemoteFox 8. 11. 10:42:51, L16) dá medián 965 slov a strop 983; táž podmínka pootočená proti kolu dá totéž (20 pootočení z 20). Poloha disku je daná písmenem a to je bez klíče volné, takže podmínku na polohu jde splnit vždy: pravidlo volby podle stavu kola na téhle vrstvě nejde vyvrátit ani vybrat. (3) Přepisové pravidlo mezi kusem kola a textem nevyčnívá žádné: `ch` nahrazené kterýmkoli znakem pomůže podobně (`d` 198, `s` 164, `y` 162, `o` 157 slov z 323), `-eody` → `-edy` (28 slov) není nad `-eydy` (39) ani `-esdy` (25); mezi `k` a `ch` nebo `q` a `o` pomůže vložit kterýkoli znak stejně (28 slov pro každý z osmi), což je parita střídání disků, ne chybějící znak.
