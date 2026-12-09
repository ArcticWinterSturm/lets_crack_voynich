# 2026-12-09 prefix_as_transition

```toml
jmeno = "prefix_as_transition"
datum = 2026-12-09
co = "Popis švu s nulami: je předpona slova (`qo`, `o`, `l`, `y`, `q` samo) a první jednotka rodiny `a` část slova i, nebo zápis přechodu ze slova i − 1? Rozklad informace švu na předponu a jádro, totéž na konci slova (ocas a tělo), co předponu určuje, třídy z I427 a střídání z I429 na jádrech, slovník jader a přechodů, ukázka slovo po slovu"
otazka = "Kolik ze švu knihy leží na předponě a kolik zbyde na jádře, když se předpona odřízne? Je předpona funkcí konce předchozího slova?"
mira = "plug-in vzájemná informace v bitech nad sousedy uvnitř řádků, vždy nad průměrem nuly `lines`: E = poslední jednotka slova i − 1, P = předpona slova i (celá jako jeden štítek), C = první jednotka jádra; šev I(E; první jednotka), na předponě I(E; P), na jádře při známé předponě I(E; C | P), na jádrech samotných I(E; C). Dál I(P; vlastnost slova před) proti I(P; vlastní jádro), podíl uhodnutých předpon na odložené stránce, podíly dvojic se stejnou třídou ve vzdálenosti 1 až 3, počty typů"
nula = "týmž kódem, 50 losů: `lines` (slova řádku v náhodném pořadí), `inner` (vnitřní slova řádku v novém pořadí, okraje na místě), `prefix` (předpony rozdané mezi slova stránky se stejným jádrem), `stretch` (totéž přes celý úsek), `control` (totéž odříznutí na náhodné sadě jiných prvních jednotek se stejným počtem slov, do 20 sad), `page` (předpony rozdané mezi všechna slova stránky)"
kontrola = "bez registrace a bez čtečky: popis s nulami. Míru drží testy: zasazený text, kde je předpona funkcí konce slova před, dá celý šev na předponu a nic na jádro, zasazený text bez předpon naopak; součet švu sedí na `2026-12-08_state_across_seam` (ruka 2 +0,299 proti +0,297, ruka 3 +0,273 proti +0,272)"
skript = "workbench/b0/2026-12-09_sev/seam_run.py (společné seam_common.py, testy test_seam_common.py; texty a očištění z workbench/b0/2026-12-08_stav/state_common.py)"
commit = "viz git log"
verdikt = "zčásti (popis, bez verdiktu o čtení): na předponě `qo` + `o` leží polovina švu ruky 2 a třetina švu ruky 3, s `l`, `y` 0,64 a 0,50, a celá ta část je `q`; `o` šev nenese. Předpona ale není funkce konce předchozího slova: ten o ní ví 0,14 z 1,52 bitu, vlastní jádro 0,67. V ruce 1 na předponě neleží skoro nic"
vysledek = "12 stran, syrový text, řez `qo` + `o`: šev ruka 2 +0,300 = na předponě +0,139 a na jádře při známé předponě +0,148; ruka 3 +0,274 = +0,100 a +0,173. Samo `q`: +0,135 a +0,078, kontrolní sady jiných prvních jednotek +0,066 a +0,050 (pod `q` 20 z 20). `qo` + `o` proti kontrole: +0,139 proti +0,149 (pod řezem 2 z 20), +0,100 proti +0,106 (6 z 20). Celá ruka 1: šev +0,143, na předponě +0,018. Předponu uhodne na odložené stránce: vždy „žádná“ 0,529, konec slova před 0,500, první jednotka jádra 0,734, obojí 0,798 (ruka 2)"
fakta = ["I441"]
soubory = ["decompose_run.txt", "decompose_tail_run.txt", "across_run.txt", "pairs_run.txt", "function_run.txt", "q_mark_run.txt", "classes_run.txt", "vocabulary_run.txt", "show_run.txt"]
data_v_gitu = true
vyplneno = "stavitelka (větev sev_1209), 9. 12. 2026"
```

**Odkud zadání.** Hypotéza z lomu čteček se stavem (`2026-12-08_state_across_seam`, `> ??` na konci): předpona není část slova i, ale zápis přechodu ze slova i − 1, a slovo jako nositel začíná až za ní. Je to hypotéza stavitelek, neměřená; není to teze RemoteFoxe. Jeho je jen věta, na které stojí, doslova (14. 11. 2026 19:41, chat agentky kola): „sev je ocividne otisk stavu, to uz se merilo nekolikrat.“ Všechny osy řezů, nuly a výklad níž jsou moje.

**Výsledek:** zčásti. Předpona nese polovinu švu, ale funkcí konce předchozího slova není a „slovo začíná až za předponou“ z čísel neplyne.

| 12 stran, syrový text (očištěný) | šev | na předponě I(E; P) | na jádře při známé předponě I(E; C \| P) | podíl na předponě | kontrola: jiné první jednotky téhož počtu, na „předponě“ (sad pod řezem) |
|---|---|---|---|---|---|
| ruka 2, `q` | +0,299 (+0,322) | +0,135 (+0,156) | +0,162 (+0,165) | 0,45 (0,49) | +0,066 (20 z 20) |
| ruka 2, `qo` + `o` | +0,300 (+0,322) | +0,139 (+0,161) | +0,148 (+0,167) | 0,49 (0,49) | +0,149 (2 z 20) |
| ruka 2, + `l`, `y` | +0,299 (+0,321) | +0,178 (+0,169) | +0,100 (+0,155) | 0,64 (0,52) | sada toho počtu není |
| ruka 2, + rodina `a` | +0,300 (+0,322) | +0,212 (+0,207) | +0,068 (+0,122) | 0,76 (0,63) | není |
| ruka 2, `edit_digits` | +0,299 (+0,322) | +0,110 (+0,136) | +0,188 (+0,192) | 0,37 (0,41) | +0,103 (15 z 20) |
| ruka 3, `q` | +0,273 (+0,282) | +0,078 (+0,089) | +0,193 (+0,193) | 0,29 (0,31) | +0,050 (20 z 20) |
| ruka 3, `qo` + `o` | +0,274 (+0,280) | +0,100 (+0,114) | +0,173 (+0,171) | 0,37 (0,40) | +0,106 (6 z 20) |
| ruka 3, + `l`, `y` | +0,272 (+0,282) | +0,134 (+0,127) | +0,136 (+0,152) | 0,50 (0,46) | není |
| ruka 3, + rodina `a` | +0,274 (+0,281) | +0,216 (+0,208) | +0,060 (+0,074) | 0,78 (0,74) | není |
| ruka 3, `edit_digits` | +0,272 (+0,281) | +0,087 (+0,099) | +0,187 (+0,183) | 0,32 (0,35) | +0,093 (6 z 20) |

- **Na předponě je `q`, ne `o`.** Samo `q` nese +0,135 (ruka 2) a +0,078 (ruka 3); přidané `o` k tomu dá +0,004 a +0,022. `q` stojí nad všemi 20 kontrolními sadami; `qo` + `o` už ne: náhodná sada jiných prvních jednotek o stejném počtu slov (`ch`, `sh`, `d`, `l` …) vezme ze švu stejně. „Odřízni první jednotku“ tedy šev ubere vždycky a zvláštní je jen `q`.
- **Zkouška z 8. 12.** („zbytek pod +0,10 = šev je předpona“) nevyšla: po odříznutí `qo`, `o`, `l`, `y` zbývá na jádře +0,100 a +0,136 (očištěný text +0,155 a +0,152). Pod +0,10 spadne až řez s rodinou `a` (+0,068, +0,060), a ten z větší části neodřezává předponu, ale celé slovo: 0,71 slov ruky 2 začínajících rodinou `a` je jediná jednotka (`aiin`, `ar`, `al`).
- **Předpona není funkce konce slova před.** Řez `qo` + `o`, ruka 2: předpona má 1,52 bitu; poslední jednotka slova před o ní ví +0,139, celá jeho úprava +0,152, celé slovo +0,149; první jednotka vlastního jádra +0,671. Po `-y` je nejčastější „žádná předpona“ (0,48 v jazyce B), `qo` 0,31, `o` 0,20.
- **Ruka 1 šev na předponě nemá:** celá ruka +0,143, z toho na `qo` + `o` +0,018 a samo `q` +0,013, pod kontrolou (+0,025, pod řezem 4 z 20). „Polovina švu je `-y` → `q-`“ platí jen pro ruce 2 a 3.

**Meze:**

- Popis textu: plug-in odhad, každé číslo nad průměrem 50 losů nuly `lines`; podmíněné hodnoty mají víc buněk a nula je bere s sebou (sloupec „o jednotku hlouběji“ vychází −0,01 až −0,05, tedy nic). Hodnoty pod ±0,02 jsou šum.
- Úsek f57r + f88v + f66r má 507 slov a šev +0,06 (očištěný +0,11); rozklad na něm nejde (na předponě −0,00 až +0,06, „hlouběji“ −0,16 až −0,22). O f66r tu není nic kromě ukázky.
- Řezy předpony jsou osy stavitelky; `o` se odřezává i před `l`, `r`, `d` (ne jen před vysokým znakem a `ch` / `sh` jako v `edit_digits`); složené předpony `ol`, `qol` jsou jeden štítek.
- Nula `prefix` pohne na 12 stranách rukou 2 a 3 jen 0,12 až 0,60 slov (stránka má málo slov se stejným jádrem), nula `stretch` 0,34 až 0,79.
- Kontrolní sada pro řez, který bere přes polovinu slov, neexistuje, a u `qo` + `o` (0,42 až 0,45 slov) je skoro doplněk předpon; tam říká jen „druhá půlka prvních jednotek nese stejně“.
- „Celá kniha po rukou“ jsou všechny strany rukou 1, 2 a 3 s odstavcovým textem (112, 46 a 31 stran); ruce 4 a 5 ne. První čtení slova z `box.sources`: ZL, a kde stránku přečetl RemoteFox, jeho čtení (f66r, v celých rukou f49v a f85r1).
- Ukázka bere podíly ze všech stran jazyka B bez ukazované stránky.

## 1. Rozklad švu

`decompose_run.txt`, `pairs_run.txt`. Celé ruce (syrový text; očištěný se liší do ±0,02 a je ve výpisu):

| | šev | `q`: předpona / jádro (kontrola, pod řezem) | `qo` + `o` | + `l`, `y` | + rodina `a` |
|---|---|---|---|---|---|
| ruka 1, 112 stran, 10 573 slov | +0,142 | +0,013 / +0,128 (+0,025; 4 z 20) | +0,018 / +0,128 (+0,041; 1 z 20) | +0,026 / +0,119 | +0,047 / +0,100 (+0,045; 10 z 20) |
| ruka 2, 46 stran, 10 843 slov | +0,260 | +0,087 / +0,172 (+0,056; 20 z 20) | +0,092 / +0,168 (+0,105; 0 z 20) | +0,118 / +0,139 | +0,184 / +0,073 |
| ruka 3, 31 stran, 11 760 slov | +0,253 | +0,066 / +0,186 (+0,047; 18 z 20) | +0,080 / +0,175 (+0,093; 3 z 20) | +0,109 / +0,147 | +0,186 / +0,073 |

Další sloupce výpisu, ruka 2 a ruka 3, 12 stran, řez `qo` + `o`:

| | ruka 2 | ruka 3 |
|---|---|---|
| šev na jádrech samotných I(E; C), předpony odříznuté a zahozené | +0,174 | +0,170 |
| předpona a jádro uvnitř slova I(P; C) (nula `page`) | 0,662 (0,013) | 0,520 (0,011) |
| nad nulou `inner`: na předponě / na jádře | +0,137 / +0,156 | +0,099 / +0,172 |
| co z „na předponě“ zbyde pod nulou `prefix` (pohne slovy) | +0,061 (0,39) | +0,042 (0,37) |
| totéž pod nulou `stretch` | +0,052 (0,63) | +0,031 (0,61) |

- Okraje řádku šev nedělají: nula `inner` dává totéž co `lines`.
- Když se předpony rozdají mezi slova se stejným jádrem, zbyde z vazby konec → předpona třetina až dvě pětiny (+0,052 z +0,139; +0,031 z +0,100). Ta část jde přes jádro (po `-y` stojí častěji jádro na `k`, a jádra na `k` berou `qo`); vlastní vazba konce na předponu je tedy nejvýš +0,09 a +0,07.
- Jádra bez předpon mají šev +0,17, víc než polovinu celého: text s odříznutými předponami šev má dál.

Z čeho je šev složený (ruka 2, řez `qo` + `o`; počet, kolikrát nad náhodou, člen informace):

| konec → předpona | | konec → první jednotka jádra | |
|---|---|---|---|
| `-y` → `qo` | 826, 1,69×, +0,156 | `-y` → `k` | 689, 1,44×, +0,092 |
| `-l` → žádná | 313, 1,29×, +0,029 | `-ain` → `ch` | 95, 2,07×, +0,025 |
| `-al` → žádná | 167, 1,40×, +0,021 | `-y` → `t` | 276, 1,28×, +0,024 |
| `-ain` → `o` | 123, 1,52×, +0,019 | `-l` → `sh` | 99, 1,74×, +0,020 |
| `-ar` → `o` | 82, 1,69×, +0,016 | `-aiin` → `ch` | 64, 2,17×, +0,018 |
| `-r` → `o` | 61, 1,47×, +0,008 | `-al` → `d` | 42, 2,63×, +0,015 |

V ruce 3 totéž (`-y` → `qo` 704, 1,77×, +0,116; `-y` → `k` 666, 1,35×, +0,058; `-aiin` → `ch` 185, 1,71×; `-o` → `l` 66, 3,54×; `-s`, `-r` → `aiin` 26 a 33, 11,9× a 6,6×).

**Konec slova** (`decompose_tail_run.txt`; text čtený odzadu, E = první jednotka slova za):

| 12 stran, syrový text | ocas `-y`: na ocase / na těle při známém ocase (kontrola) | `-dy`, `-y` | + `-n` | + `-l`, `-r`, `-s` (slov s ocasem) |
|---|---|---|---|---|
| ruka 2 | +0,223 / +0,088 | +0,226 / +0,082 | +0,246 / +0,050 | +0,299 / +0,008 (0,96) |
| ruka 3 | +0,121 / +0,152 (+0,165; 0 z 20) | +0,128 / +0,142 (+0,168; 0 z 20) | +0,173 / +0,092 | +0,258 / +0,009 (0,92) |
| ruka 1, celá | +0,043 / +0,111 (+0,049; 8 z 20) | +0,047 / +0,104 | +0,062 / +0,083 | +0,126 / +0,020 (0,87) |

- Na straně konce je šev celý v poslední jednotce: když je ocas známý, jednotka před ním neví nic (+0,008, +0,009). S ocasem `-dy -y -n -l -r -s` má ale ocas 0,87 až 0,96 slov, takže „ocas“ je tu jen jiné jméno poslední jednotky.
- `-y` není v ruce 3 zvláštní: náhodné sady jiných posledních jednotek téhož počtu nesou víc (+0,165 proti +0,121). V ruce 2 se kontrola postavit nedá (`-y` má 0,52 slov).
- Jen značky proti sobě (`across_run.txt`): ocas `-dy` / `-y` → předpona `qo` / `o` je +0,133 z +0,300 v ruce 2 a +0,078 z +0,273 v ruce 3; všechny ocasy → předpona s `l`, `y` a rodinou `a` +0,211 z +0,299 a +0,211 z +0,273, mimo obě značky zbyde +0,036 a +0,038. Celá ruka 1: +0,012 a +0,041 z +0,143.

## 2. Je předpona funkcí konce předchozího slova?

`function_run.txt`; vnitřní slova řádků; informace nad nulou (pro slovo před zamíchané řádky, pro vlastní slovo předpony rozdané po stránce).

| řez `qo` + `o` | ruka 2 | ruka 3 | ruka 1, celá |
|---|---|---|---|
| H(předpona), bity; slov s předponou | 1,521; 0,471 | 1,452; 0,439 | 1,054; 0,243 |
| slovo před: poslední jednotka | +0,139 | +0,100 | +0,018 |
| slovo před: konec v 7 třídách | +0,143 | +0,091 | +0,017 |
| slovo před: maska konce (I427) | +0,079 | +0,057 | +0,008 |
| slovo před: celá úprava | +0,152 | +0,093 | +0,021 |
| slovo před: celé slovo | +0,149 | +0,078 | +0,021 |
| vlastní slovo: první jednotka jádra | +0,671 | +0,553 | +0,394 |
| vlastní slovo: třída jádra (5 tříd) | +0,552 | +0,482 | +0,290 |
| I(P; poslední jednotka před \| první jednotka jádra) | +0,113 | +0,102 | +0,048 |
| I(P; první jednotka jádra \| poslední jednotka před) | +0,611 | +0,527 | +0,415 |
| uhodnuto na odložené stránce: vždy nejčastější / podle konce před / podle jádra / podle obojího | 0,529 / 0,500 / 0,734 / 0,798 | 0,561 / 0,558 / 0,724 / 0,766 | 0,757 / 0,757 / 0,802 / 0,829 |

Předponu určuje vlastní slovo pětkrát víc než slovo před (v ruce 1 dvacetkrát). Konec slova před sám neuhodne ani jednu předponu navíc proti odhadu „žádná“ (u slov s předponou trefí 0,075 v ruce 2 a 0,016 v ruce 3); k vlastnímu jádru přidá 6 a 4 procentní body.

**Čím se řídí `q`** (`q_mark_run.txt`; slova, která po odříznutí `q` začínají `o`; podíl slov s `q`, v závorce počet):

| konec slova před | ruka 2: `o` + vysoký znak | ruka 2: `o` + `l` | ruka 3: `o` + vysoký znak | ruka 3: `o` + `l` |
|---|---|---|---|---|
| první slovo řádku | 0,88 (112) | 0,42 (26) | 0,38 (69) | 0,07 (29) |
| `-dy` | 0,78 (546) | 0,51 (119) | 0,64 (564) | 0,05 (22) |
| `-y` | 0,75 (366) | 0,43 (100) | 0,59 (432) | 0,29 (42) |
| `-l` | 0,48 (95) | 0,11 (81) | 0,41 (155) | 0,04 (28) |
| `-n` | 0,17 (112) | 0,04 (103) | 0,21 (307) | 0,02 (49) |
| `-r` | 0,21 (70) | 0,01 (74) | 0,21 (180) | 0,00 (48) |
| `-s` | 0,12 (8) | 0,00 (15) | 0,25 (12) | 0,00 (6) |

`q` má u těch slov 1,00 a 0,99 bitu. Konec slova před o něm ví +0,214 (ruka 2) a +0,119 (ruka 3), jednotka za `o` +0,185 a +0,111. Při známé jednotce za `o` ví konec +0,139 a +0,089, při známém konci jednotka za `o` +0,109 a +0,081. Obojí dohromady nechá z `q` neurčeno 0,68 a 0,79 bitu. V ruce 1 konec skoro nerozhoduje (+0,055, při známé jednotce za `o` +0,024).

**První slovo řádku a odstavce** (řez `qo` + `o`; I396):

| | bez předpony | `qo` | `o` | daleko od vnitřních slov (stejně velký náhodný vzorek vnitřních slov) |
|---|---|---|---|---|
| ruka 2, vnitřní slova (3 980) | 0,529 | 0,236 | 0,227 | |
| ruka 2, první slovo odstavce (62) | 0,855 | 0,081 | 0,032 | 0,350 (0,076; nad 200 z 200) |
| ruka 2, první slovo jiného řádku (439) | 0,658 | 0,260 | 0,077 | 0,154 (0,026; nad 200 z 200) |
| ruka 3, vnitřní slova (5 028) | 0,561 | 0,186 | 0,249 | |
| ruka 3, první slovo odstavce (157) | 0,930 | 0,045 | 0,025 | 0,369 (0,041; nad 200 z 200) |
| ruka 3, první slovo jiného řádku (404) | 0,740 | 0,052 | 0,205 | 0,179 (0,026; nad 200 z 200) |

- První slovo odstavce předponu skoro nemá (0,86 až 0,93 bez), jak čeká I396.
- Na začátku řádku, kde žádné slovo před není, stojí `qo` v ruce 2 stejně často jako uvnitř řádku (0,260 proti 0,236) a chybí `o` (0,077 proti 0,227); v ruce 3 naopak chybí `qo` (0,052 proti 0,186) a `o` zůstává (0,205). S předponou `y` (řez s `l`, `y`): u prvního slova řádku mimo první řádek odstavce 0,075 v ruce 2 a 0,213 v ruce 3, uvnitř řádku 0,010 a 0,018.

## 3. Tři třídy (I427) a střídání (I429) na jádrech

`classes_run.txt`. Co stojí za první jednotkou jádra (řez `qo` + `o` + `l` + `y`, syrový text; maska = výběr z `e e o d y` s ponechaným `y`, `a` = jedna jednotka rodiny `a`):

| jádro začíná | ruka 2: slov, maska, `a` | ruka 3: slov, maska, `a` |
|---|---|---|
| vysokým znakem, slovo má předponu | 1 535; 0,425; 0,366 | 2 148; 0,325; 0,318 |
| vysokým znakem, bez předpony | 261; 0,215; 0,172 | 452; 0,104; 0,201 |
| `ch` / `sh`, bez předpony | 1 024; 0,522; 0,021 | 1 261; 0,363; 0,042 |
| `ch` / `sh`, s předponou (`l`, `y`) | 247; 0,806; 0,004 | 215; 0,581; 0,023 |
| `d`, bez předpony | 344; 0,128; 0,483 | 242; 0,029; 0,603 |

- **Rozdíl mezi třídou s vysokým znakem a třídou `ch` / `sh` zůstává:** je to vlastnost jádra, ne předpony. Jádra na vysoký znak berou rodinu `a` v 0,37 a 0,32 s předponou a v 0,17 a 0,20 bez ní, jádra na `ch` / `sh` v 0,02 a 0,04 bez předpony a v 0,00 a 0,02 s ní.
- Předpona do toho mluví uvnitř třídy: I(předpona; druh konce | třída) +0,109 a +0,061 (řez `qo` + `o` +0,067 a +0,055; očištěný text zhruba polovina). Slova na vysoký znak bez předpony (`k-`, `t-`, `p-`) mají jiné konce než s předponou (maska 0,215 proti 0,425).

Střídání tříd (vysoký znak / `ch`, `sh` / jinak) podle první jednotky jádra; podíl dvojic slov řádku se stejnou třídou, text / nula `inner` (z), 200 losů:

| | sousedé | ob jedno | ob dvě |
|---|---|---|---|
| ruka 2, řez `edit_digits` (= I429) | 0,321 / 0,353 (−5,0) | 0,372 / 0,352 (+2,7) | 0,361 / 0,353 (+1,2) |
| ruka 2, `qo` + `o` | 0,325 / 0,355 (−5,0) | 0,374 / 0,353 (+3,1) | 0,363 / 0,355 (+1,2) |
| ruka 2, + `l`, `y` | 0,323 / 0,354 (−5,1) | 0,370 / 0,353 (+2,4) | 0,359 / 0,350 (+1,2) |
| ruka 2, + rodina `a` | 0,324 / 0,353 (−4,7) | 0,371 / 0,353 (+2,4) | 0,360 / 0,351 (+1,1) |
| ruka 3, `edit_digits` | 0,376 / 0,374 (+0,3) | 0,393 / 0,372 (+3,0) | 0,374 / 0,371 (+0,4) |
| ruka 3, `qo` + `o` | 0,375 / 0,373 (+0,2) | 0,389 / 0,371 (+2,8) | 0,375 / 0,371 (+0,5) |
| ruka 3, + `l`, `y` | 0,398 / 0,393 (+0,9) | 0,409 / 0,391 (+3,0) | 0,390 / 0,389 (+0,1) |

Střídání ob slovo na jádrech ani nezesílí, ani nezeslábne (z +2,4 až +3,1 proti +2,7 a +3,0); na očištěném textu je v ruce 2 silnější u všech řezů stejně (sousedé −6,3 až −6,9, ob jedno +3,6 až +3,8). Předpona sama se v ruce 2 u sousedů neopakuje (stejná předpona 0,302 proti 0,318, z −3,0; „má / nemá“ −3,6) a v ruce 3 se opakuje (+3,4; +3,3).

## 4. Slovník

`vocabulary_run.txt`, syrový text.

| | ruka 2, 12 stran (4 481 slov) | ruka 3, 12 stran (5 589) | ruka 2, celá (10 843) |
|---|---|---|---|
| typů slov | 1 129 | 1 925 | 2 447 |
| typů jader, řez `qo` + `o` (kontrolní řez jiných prvních jednotek) | 915 (784) | 1 615 (1 440) | 2 019 (1 789) |
| typů jader, + `l`, `y`; + rodina `a` | 790; 765 | 1 422; 1 348 | 1 738; 1 672 |
| typů těl (bez předpony i ocasu), řez `qo` + `o` | 626 | 1 037 | 1 319 |
| typů, které drží polovinu / devět desetin slov: slova; jádra | 54 / 681; 33 / 467 | 115 / 1 367; 64 / 1 057 | 76 / 1 363; 44 / 935 |
| přechodů (poslední jednotka před, předpona): viděno; drží devět desetin | 65; 14 | 74; 19 | 81; 16 |
| H(slovo), H(jádro), H(předpona \| jádro), bity | 8,40; 7,80; 0,61 | 9,47; 8,88; 0,60 | 9,13; 8,50; 0,63 |
| slov úseku z mřížky jádra × předpony | 0,308 | 0,298 | 0,303 |

Kniha není „málo jader × málo přechodů“. Odříznutí `qo` a `o` ubere 16 až 19 % typů; odříznutí jiné první jednotky u stejného počtu slov ubere víc (25 až 31 %). Přechodů je málo (14 až 19 dvojic drží devět desetin švů), jader ne: jádro nese 7,8 až 8,9 bitu z 8,4 až 9,5 bitu slova a předpona při známém jádře 0,6 bitu.

## 5. Ukázka

`show_run.txt`, řez `qo` + `o`. Sloupce: slovo (`+` odděluje jednotku rodiny `a`), předpona, jádro, co by čekal přechod „poslední jednotka slova před → předpona“ (její podíl; `^` = začátek řádku) a jak často po tom konci stojí předpona, která tam je; vpravo odhad z první jednotky vlastního jádra.

```
f66r.54
  qokeeody   qo | keeody    po ^ : žádná (0,77), stojí 0,12  vedle | před k : qo (0,54) sedí
  qokeody    qo | keody     po y : žádná (0,48), stojí 0,31  vedle | před k : qo (0,54) sedí
  qokeody    qo | keody     po y : žádná (0,48), stojí 0,31  vedle | před k : qo (0,54) sedí
  qokar      qo | k+ar      po y : žádná (0,48), stojí 0,31  vedle | před k : qo (0,54) sedí
  sheky      -  | sheky     po ar: žádná (0,64), stojí 0,64  sedí  | před sh: žádná (0,99) sedí
  qokeeody   qo | keeody    po y : žádná (0,48), stojí 0,31  vedle | před k : qo (0,54) sedí
  okedy      o  | kedy      po y : žádná (0,48), stojí 0,20  vedle | před k : qo (0,54) vedle
  kodary     -  | kod+ary   po y : žádná (0,48), stojí 0,48  sedí  | před k : qo (0,54) vedle
f66r.55
  ykeeody    -  | ykeeody   po ^ : žádná (0,77)              sedí  | před y : žádná (0,98) sedí
  choekeey   -  | choekeey  po y : žádná (0,48)              sedí  | před ch: žádná (0,99) sedí
  okeody     o  | keody     po y : žádná, stojí 0,20         vedle | před k : qo (0,54) vedle
  chekeody   -  | chekeody  po y : žádná                     sedí  | před ch: žádná sedí
  qokeey     qo | keey      po y : žádná, stojí 0,31         vedle | před k : qo sedí
  dyky       -  | dyky      po y : žádná                     sedí  | před d : žádná (0,88) sedí
  chctho     -  | chctho    po y : žádná                     sedí  | před ch: žádná sedí
  rotaiin    -  | rot+aiin  po o : žádná (0,84)              sedí  | před r : žádná (0,49) sedí
f76r.28
  soin - · sheey - · chear - · ol o|l (po ar: žádná 0,63, stojí 0,31) · aiin - · chodaiin - ·
  qokaiin qo|k+aiin (po aiin: žádná 0,59, stojí 0,06; před k: qo, sedí) · chey - ·
  qokalchey qo|k+alchey (po y: stojí 0,31; před k: qo, sedí) · dal - · chdy - · dal - · ytal -
```

Na f57r.3 až f57r.6 totéž (`qokeeody` první v řádku, `qokeody` a `okeody` po `-y`, `qoteeody`, `octhody`, `okeeody` po `-y`, `okam` po `-al`, `oforam` po `-aiin`). Ze 58 slov sedmi řádků přechod trefí 36, stejně jako odhad „vždy žádná předpona“ (36), protože nic jiného nikdy nečeká; první jednotka jádra trefí 44. Na f66r.54 stojí čtyři `qok-` za sebou po `-y`, ale `okedy` a `kodary` po `-y` taky: tři různé začátky téhož jádra `k-` po témže konci.

## Kde se to láme

- **Přechod nic nepředpoví.** Po žádném konci není žádná předpona většinová; po `-y` stojí `qo` v 0,31 a „žádná“ v 0,48. Předpona jako výstup stavu by musela být po daném konci (skoro) jedna.
- **`o` není přechod.** Šev nenese (+0,004 a +0,022 navíc k `q`), kontrola ho neodliší od `ch`, `sh`, `d`, a na začátku řádku se chová v ruce 2 a 3 opačně než `qo`.
- **Zvláštní je jen `q`, a to jen v rukou 2 a 3**, a ani `q` není funkce stavu: řídí ho stejnou měrou konec slova před a to, co stojí za `o` (vysoký znak 0,67, `l` 0,25 v ruce 2); 0,68 až 0,79 jeho bitu neurčí nic z obojího.
- **Začátek řádku.** V ruce 2 má první slovo řádku na `o` + vysoký znak `q` v 0,88, víc než po `-y` (0,75), ačkoli žádné slovo před není; v ruce 3 v 0,38, jako po `-l`. Stav „po `-y`“ a „začátek řádku“ jsou si v ruce 2 rovny, v ruce 3 ne.
- **Polovina švu zůstává na jádře** a je v ní táž dvojice: po `-y` stojí častěji jádro na `k` / `t` (1,44× a 1,28×), po `-ain` / `-aiin` jádro na `ch` / `sh` (1,7 až 2,2×), po `-al` na `d`, po `-o` na `l`. Konec slova před tedy vybírá třídu jádra, ne jen předponu.
- **Ruka 1** má šev +0,14 a na předponě nic: šev společný všem rukám leží na jádrech; `-y` → `q-` nese šev jen v rukou 2 a 3. Dvojice `-y` → `qo` je v ruce 1 nad náhodou stejně (392 dvojic, 1,60×; ruka 2 1,68×, ruka 3 1,78×), ale slov s `q` je tam 0,096 a její člen je +0,029 bitu.
- **Rodina `a`** po `-s`, `-r` je celé slovo (`aiin`, `ar`), ne předpona před jádrem.

> ?? Hypotéza z lomu (stavitelka, neměřená): šev má dvě vrstvy a ani jedna není předpona psaná stavem. První vrstva je společná všem rukám a leží na jádře: konec slova před rozhoduje, jestli další slovo začíná znovu, nebo pokračuje. Po `-y`, `-o` a na začátku řádku se začíná znovu (jádro na vysoký znak, žádná lavice, I330); po `-n`, `-r`, `-s` a z půlky po `-l` se pokračuje (`ch` / `sh`, lavice, rodina `a`), a mezera tam je jako u `l`-slov z I374 jen zvyk psaní, ne hranice jednotky. Druhá vrstva je `q`: značka nového nasazení, kterou ruce 2 a 3 píšou před `o` + vysoký znak tam, kde se začíná znovu, a ruka 1 skoro ne. Nositel písmena pak není slovo ani jádro, ale úsek od jednoho nového nasazení k dalšímu. Zkouška týmiž komponentami: (1) šev zúžený na dva stavy konce (znovu / pokračuje) musí podržet většinu z +0,17 bitu, které zbývají na jádrech; (2) první slova řádků musí mít rozdělení začátků jako slova po `-y`, ne jako po `-n`, a ruka 3, kde `q` na začátku řádku chybí (0,38), je místo, kde se to zlomí první; (3) text rozřezaný jen na nových nasazeních (slova po `-n -r -s` přilepená ke slovu před) musí mít míň typů a slabší šev než text s mezerami a než týž počet slepení na náhodných místech.

## Stojí to za čtečku, kde předpona není vstup, ale funkce stavu?

Rozhodnutí je RemoteFoxovo; čísla k němu:

- **Taková čtečka už z velké části stála.** S1A a S2A z 8. 12. čtou kmen N4 (předpona `qo` / `o` / `y` před vysokým znakem a `ch` / `sh` odříznutá, úprava písmeno nenese) ve stavu daném koncem slova před: 0 ze 40 a 0 ze 72 buněk. Nové by bylo jen `o` před `l`, `r`, `d`, předpona `l` (tu řeší očištěný text) a rodina `a`.
- **Předpona jako funkce stavu textu neodpovídá:** stav o ní ví 0,14 z 1,52 bitu (ruka 2), 0,10 z 1,45 (ruka 3), 0,02 z 1,05 (ruka 1), a neuhodne ji líp než „žádná“. Čtečka, která by předponu ze stavu dopočítala a zahodila, zahodí 1,3 až 1,4 bitu na slovo, které stav nevysvětlí.
- **Co by měla jako písmeno:** (a) jádro: 915 typů a 7,8 bitu v ruce 2, tedy skoro totéž, co četly S1A a S2A; (b) předponu při známém jádře a stavu: 0,6 bitu na slovo, to je předpona jako vstup, opak hypotézy; (c) podle hypotézy výš úsek mezi dvěma novými nasazeními, kde `q` a začátek řádku jsou hranice a mezera po `-n -r -s` ne. Jen (c) je nové.
- **Jediný kus, který se jako značka přechodu chová, je `q`** (nad kontrolou 20 z 20 na 12 stranách rukou 2 a 3, v celé ruce 3 18 z 20; +0,14 a +0,08 bitu); čtečka, která `q` nečte jako znak slova, ale jako hranici, je levná osa nad hotovými čtečkami a ruka 1 je pro ni přirozená kontrola (tam `q` šev nenese).

**Soubory:** `decompose_run.txt` (rozklad na straně předpony, 6 úseků × syrový a očištěný text × 6 řezů), `decompose_tail_run.txt` (strana ocasu, 5 řezů), `across_run.txt` (ocas → předpona), `pairs_run.txt` (dvojice švu na předponě a na jádře), `function_run.txt` (co předponu určuje, první slova řádků a odstavců), `q_mark_run.txt` (`q` před `o`), `classes_run.txt` (třídy a střídání), `vocabulary_run.txt`, `show_run.txt`. Cena: asi 0,5 jádro-hodiny lokálně, bez poolu. Z výpisů nebylo nic odstraněno (žádné varování interpretu ani místní cesta v nich není).
