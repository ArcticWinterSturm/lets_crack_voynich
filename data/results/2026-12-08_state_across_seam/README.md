# 2026-12-08 state_across_seam

```toml
jmeno = "state_across_seam"
datum = 2026-12-08
co = "Čtečky „slovo se nečte pevnou tabulkou, ale ve stavu, který nechalo slovo před: konec slova i − 1 nastaví kolo pro slovo i a šev je otisk toho přechodu“. Čtyři rodiny: stav posouvá klíč (S1, S1A), stav vybírá tabulku (S2A, S2K, S2P, S2M, S2E), písmeno je přechod sám (S3, S3W), skrytý stav s pamětí (S4W, S4E, S4WE); a ke každému pravidlu otázka, jestli text jím psaný má šev knihy"
otazka = "Dá se souvislý úsek jedné ruky přečíst jako jazyk, když se slovo čte ve stavu daném koncem předchozího slova? A má text psaný takovým pravidlem šev o síle knihy?"
mira = "C (bity latiny na písmeno po řešiči baterie) a E (podíl písmen v latinských tvarech o 3 a více písmenech) na odložených stránkách; u plantu navíc písmena zpět, skóre nalezeného klíče proti zasazenému a profil proti rukopisu: šev v bitech (I(poslední jednotka slova před; první jednotka slova) uvnitř řádků minus totéž po zamíchání řádků) a lavice na začátku slova po `-n -r -s` proti po `-y -o`"
nula = "týmž kódem, 20 losů každá, každý los s vlastním hledáním a vlastním během řešiče: `line` (vnitřní slova řádku v novém pořadí), `seam` (slova stránky rozdaná mezi místa slov se stejnou první jednotkou, poslední jednotkou a předávaným stavem; u S1A, S2A, S3, S3W výměny úseků 1 až 4 slov se stejným začátkem a předávaným stavem), `adjust` (úpravy rozdané mezi slova stránky se stejným kmenem a stejným stavem), `halves` (stavy posunuté o jedno slovo), u S4W `r2_order`"
kontrola = "plant = latina psaná týmž pravidlem slovy úseku na jeho tvar, bez výplně a bez chyb písaře; sonda síly, brána (všechny nuly, dvě semínka hledání), registrace před rukopisem. Syrový text: plant přečten v obou rukou pod oběma semínky u 10 z 30 pohledů (S1A × 5, S2A × 3, S2K se složkami úpravy, S2E), zpět 0,92 až 1,00; úsek s f66r u žádného. Křížová kontrola: čtečky bez stavu (I422, I430) planty se stavem nepřečtou a naopak. Dodatek na očištěném textu: plant přečten u všech 18 pohledů"
skript = "workbench/b0/2026-12-08_stav/state_run.py (společné state_common.py; díly pro pool state_pool.py, ukázka state_show.py, testy test_state_common.py)"
commit = "viz git log"
verdikt = "ne (10 pohledů syrového textu a 18 pohledů dodatku na očištěném textu, 12 stran ruky 2 a ruky 3, latina, dvě semínka): žádný pohled nečte. Žádný plant se stavem nemá šev o síle knihy (nejvýš tři čtvrtiny, na očištěném textu v jedné ruce 0,83) a vazbu lavice na konec `-n -r -s` na syrovém textu nejvýš ze třetiny. Nerozhodnuto: S1 s posunem úpravy, S2P, S2M (plant nepřečten), celý úsek s f66r; S3 a S4 na rukopis nešly"
vysledek = "rukopis, syrový text: C i E nad všemi 20 losy všech nul v 0 ze 40 buněk; C −4,41 až −4,96, E 0,31 až 0,48 (nuly C −4,29 až −4,91; planty C −3,19 až −3,51, E 0,56 až 0,80). C samo nad všemi 20 losy: `halves` 13 ze 40, `line` 5, `seam` 1, `adjust` 0 z 8. Šev: rukopis +0,297 / +0,272 bitu (ruka 2 / 3), planty S1, S2K, S2E, S2P, S4 do +0,03, S1A +0,02 až +0,20, S2A `last` +0,21 / +0,18; největší kus švu knihy (ruka 2 0,55, ruka 3 0,43) je jediná dvojice `-y` → `q-`, kterou planty nemají (třetina počtu, 0,99 až 1,20× nad náhodou; S1A `last` v ruce 3 1,63× z losu klíče). Dodatek: 0 ze 72 buněk, C −4,03 až −4,89, E 0,32 až 0,47; C nad všemi 20 losy `halves` 36 ze 72, `line` 18, `seam` 3, `adjust` 0 z 12"
fakta = ["I438", "I439", "I440"]
soubory = ["registration.json", "plant.jsonl", "cross.jsonl", "manuscript.jsonl", "profiles_run.txt", "seam_pairs_run.txt", "gate_run.txt", "cross_run.txt", "manuscript_run.txt", "verdict_run.txt", "show_f66r_S1A_end7_run.txt", "show_hand2_S1A_end7_run.txt", "show_hand2_S2A_last_run.txt", "registration_addition.json", "verdict_addition_run.txt", "show_hand2_clean_S2A_last_run.txt"]
data_v_gitu = true
vyplneno = "stavitelka (větev stav_1208), 8. a 9. 12. 2026"
```

**Odkud zadání.** Hypotéza z lomu čtečky dvou písmen na slovo (I430, 8. 12. 2026: rukopis stojí nad nulou `halves` a nad `adjust` ne) a nezávisle vnější čtenářky; není to teze RemoteFoxe. Jeho jsou dvě věty, na kterých hypotéza staví, doslova: 14. 11. 2026 19:41 (chat agentky kola) „sev je ocividne otisk stavu, to uz se merilo nekolikrat.“; a o kole (znění z I338) „otoč kolo po každém znaku co zapíšeš … znak by mi řekl o kolik“. Že stav nese konec předchozího slova, že posouvá klíč nebo vybírá tabulku a všechny osy níž jsou od stavitelek a čtenářky. Očištěný text jako osa a „lavice přenastaví stav“ jsou návrh čtenářky z dohledu během stavby, předaný zadáním dodatku.

**Výsledek:** ne. Žádný z 10 registrovaných pohledů syrového textu rukopis nečte (0 ze 40 buněk; planty téhož tvaru čtečky vracejí z 0,92 až 1,00 písmen a čtou jako latinu). Na očištěném textu (dodatek: `l`-slova rozříznutá, první řádek odstavce ven, lavice rozepsaná, lavice jako přenastavení stavu) nečte žádný z 18 pohledů (0 ze 72 buněk). A hlavní zkouška navíc dopadla proti hypotéze v té podobě, jak byla zadaná: **žádný postup se stavem nevyrobí šev o síle knihy**. Rukopis má +0,297 (ruka 2) a +0,272 bitu (ruka 3); planty, kde stav posouvá nebo vybírá tabulku úprav (S1, S2K, S2E, S2P) a kde je stav skrytý (S4), mají do +0,03, tedy nic; nejblíž jsou S2A `last` (+0,214 / +0,182, tedy 0,72 / 0,67 švu rukopisu) a S1A (`last` +0,161 / +0,201, tedy 0,54 / 0,74), nejvýš tři čtvrtiny. **Lavici po `-n -r -s`** (ruka 2: 0,46 proti 0,08 po `-y -o`) nevyrobí žádný v síle knihy; nejvýš třetinu rozdílu mají S2A `end3` (0,23 proti 0,09) a S2A `last` (0,22 proti 0,08), u ostatních je rozdíl malý, žádný, nebo obrácený.

| | šev nad zamíchanými řádky, bity: ruka 2 / ruka 3 | lavice po `-n -r -s` / po `-y -o`, ruka 2 |
|---|---|---|
| **rukopis** | **+0,297 / +0,272** | **0,46 / 0,08** |
| plant S2A `last` (L = g(kotva kmene, poslední jednotka slova před)) | +0,214 / +0,182 | 0,22 / 0,08 |
| plant S1A (kotva + posun stavu), stav `last` / `end7` / `mask` / `anchor` | +0,161 / +0,201; +0,090 / +0,127; +0,045 / +0,074; +0,020 / +0,023 | 0,18 / 0,05; 0,15 / 0,05; 0,02 / 0,19; 0,39 / 0,37 |
| plant S2A `end7`, `end3` | +0,043 / +0,067; +0,070 / +0,102 | 0,25 / 0,13; 0,23 / 0,09 |
| plant S3 `last` / `fine` (písmeno za šev) | +0,175 / +0,170 | 0,12 / 0,08 |
| plant S3W `last` / `fine` (šev + kmen) | +0,255 / +0,133 (plant čtečka nevrací) | 0,05 / 0,09 |
| planty S1 (kotva + posun úpravy + posun stavu) | +0,008 až +0,025 | 0,08 až 0,11 / 0,04 až 0,06 |
| planty S2K (tabulka posunů úprav podle stavu) | +0,002 až +0,026 | 0,04 až 0,12 / 0,05 až 0,11 |
| planty S2P, S2M, S2E (úprava nebo kmen čtené švem) | +0,006 až +0,031 | 0,03 až 0,13 / 0,05 až 0,11 |
| planty S4W, S4E, S4WE (skryté místo na řadě) | −0,004 až +0,007 | 0,03 až 0,08 / 0,04 až 0,07 |
| planty bez stavu (`K0` = I422, `A0` = I430) | +0,000 až +0,009 | 0,04 až 0,06 / 0,03 až 0,05 |

**Co nejbližším dvěma chybí na slovech** (`seam_pairs_run.txt`, dvojice poslední jednotka → první jednotka uvnitř řádků; počet, kolikrát nad náhodou):

| dvojice | rukopis, ruka 2 | plant S2A `last` | plant S1A `last` | rukopis, ruka 3 | plant S2A `last` | plant S1A `last` |
|---|---|---|---|---|---|---|
| `-y` → `q-` | 855, 1,69× (+0,162 bitu z +0,297) | 248, 0,99× | 272, 1,03× | 717, 1,77× (+0,117 z +0,272) | 166, 1,04× | 241, 1,63× |
| `-y` → `l-` | 199, 1,61× | 82, 0,78× | 65, 0,40× | 204, 1,28× | 87, 0,70× | 84, 0,90× |
| `-ain` → `ch-` | 95, 2,08× | 45, 0,86× | 37, 0,97× | 71, 1,62× | 43, 0,77× | 28, 0,71× |
| `-aiin` → `ch-` | 64, 2,19× | 41, 1,06× | 14, 0,50× | 184, 1,73× | 50, 0,53× | 170, 1,38× |
| `-l` → `k-` | 38, 3,43× | 2, 0,65× | 11, 2,31× | 52, 3,65× | 7, 0,94× | 3, 0,47× |
| `-o` → `l-` | (pod 8) | | | 65, 5,35× | 15, 1,17× | 8, 0,99× |
| `-s` → `aiin-` | 8, 15,8× | 2, 1,32× | 0 | 26, 12,4× | 3, 0,84× | 13, 2,25× |
| `-r` → `aiin-` | 9, 6,52× | 0 | 3, 1,17× | 33, 6,91× | 2, 0,29× | 29, 3,06× |

Přes polovinu švu knihy v ruce 2 (0,55) a přes dvě pětiny v ruce 3 (0,43) je jediná dvojice: po slově na `-y` začíná další slovo na `q`. Planty mají slov na `q-` po `-y` třetinu a bez přebytku. Důvod je ve stavbě čtečky: předpona `qo` je v S1A a S2A součást úpravy, která písmeno nenese, a pisatel ji klade podle četnosti slova, ne podle stavu; šev plantu pak leží na náhodných dvojicích, které dal klíč (ruka 3, S1A `last`: `-y` → `q-` 1,63× a `-r` → `aiin-` 3,06× vyšly z klíče samy, v ruce 2 týž pohled ne). Druhá věc, která chybí celá: silné švy před rodinou `a` (`-s`, `-r` → `aiin-`, `ain-`, `ar-`, `al-`) a `l-` po `-y` / `-o`.

**Meze:**

- Jen latina (plant, hledání klíče i baterie); první čtení slova z `box.sources`; 12 stran ruky 2 a ruky 3, text ZL.
- Jeden klíč na úsek, stav jen z jedné vlastnosti slova těsně před; stav z víc slov zpět a klíč měnící se po stránce čtečky nevidí.
- Kotva kmene jen pravidlem `tall`; kmen bez znaku řady (`ch`, `sh`, rodina `a`, lavice) má jedno hledané místo podle první jednotky.
- Nerozhodnuté, ne vyvrácené: S1 (posun úpravy i stavu; hledání klíč nevrací ani s pětinásobným rozpočtem, nalezený klíč skóruje 1,2 až 1,4 bitu na písmeno pod zasazeným), S2K s celou úpravou a se stavy `end2`, `end6`, S1A se stavem `anchor` (hledání); S2P a S2M (nalezený klíč skóruje nad zasazeným: mez textu); celý úsek f57r + f88v → f66r (218 učicích slov, žádný plant sondou neprošel).
- S3, S3W a S4 na rukopis nešly (oddíl níž); o rukopisu tu o nich není nic nového.
- Míra švu je plug-in odhad na 12 stranách (rukopis +0,297 / +0,272); číslo knihy z I145 (+0,190 na 28 393 dvojicích) je jiný text a jiné čtení lavic, srovnávám jen plant s rukopisem téhož úseku týmž kódem. Jeden plant na pohled; šev plantu závisí na vylosovaném klíči (týž pohled dá v ruce 2 a 3 +0,09 a +0,13).
- Pisatel plantu nemá vlastní zálibu ve slově po koncovce: losuje podle četnosti. Šev plantu je tedy jen to, co vyrobí pravidlo; plant s pisatelem, který by šev rukopisu napodobil volbou mezi homofony, by šev měl, ale o pravidle by to nic neřeklo.
- Řádky sondy a brány syrového textu spočítal pool se `state_common.py` před přidáním os `clean` a `bench`; ty se syrového pohledu nedotýkají a registrace nese otisky souborů v konečné podobě.

## Čím se to liší od změřeného

Čtenáři se stavem padli už 18. až 24. 11. Žádný z nich neměl kmen jako kotvu na řadě prstence 2, bránu C + E s plantem téhož tvaru psaným vlastními slovy úseku, nuly `adjust`, `halves` a nulu, která drží šev, ani hledání z I431 a I434; klíč se tehdy učil a četl na týchž stránkách.

| co | co četlo | čím se liší tahle stavba | co s tím tady |
|---|---|---|---|
| I369, `2026-11-24_last_orders`; I148, I149 | poloha kola z vlastnosti slova těsně před × krok 1 až 16, pořadí abecedy ze seznamu 191, symbol = řez slova `core` / `front`; plant přečten v 671 dílech ze 672. I148 nerozhodnuto (kontrola neprošla), I149 rám jako stav | tam posun = krok × číselná vlastnost, tady volná hodnota pro každou třídu konce; tam pořadí ze seznamu, tady hledané; tam symbol slova bez kmene, tady kotva kmene na řadě; tam jen nula „slova řádku jinak“ | S1A a S2A zůstaly a šly na rukopis |
| I358, I359, I360 (`state_sweep`, `untwist_*`) | tabulka pootočená o násobek viditelné vlastnosti slov před; třetina kusů nesouzená | totéž co výš | – |
| I412 (kapacita úpravy), I421, čtečka `E` v I430 | úprava při známém kmeni nese 1,8 až 1,9 bitu; úprava sama jako písmeno bez stavu | I412 není čtečka; S2E kmen nečte vůbec a úpravu čte ve stavu | S2E zůstalo |
| I368, řez `across` | koncovka slova + přední kus dalšího slova = jeden symbol, jádro druhý; plant zpět z 1,00; rukopis +0,074 bitu nad slovy řádku v jiném pořadí, „tolik dělá šev“ | to je jádro S3W; nové by byla jen nula, která šev drží, a přísnější nula z „ne“ čtení neudělá | **zaříznuto**: S3 a S3W na rukopis nešly; brána S3 je tu jen jako řádek o plantu |
| I338, I146, I147, I342, I366, I367 | symbol = posun po řadě, písmeno je místo, kam se došlo (EM, abeceda popořadě, plant zpět 0,98); krok po slově; autoklíč | to je S4, tady s krokem z kotvy nebo ze složek úpravy a s neznámým pořadím abecedy | **zaříznuto**: S4 na rukopis nešlo, a nemělo by s čím (oddíl Sonda) |
| I340, I423 | nastavení z první značky řádku nebo stránky; nastavení po úseku | stav tam nenese konec předchozího slova | – |
| I288, `2026-11-06_seam_autokey` | zobáček na napsaný znak, programy staré VM; šev o síle knihy vyrobí, tvar ne | jiné nástroje; odtud otázka „má plant šev“ | míra švu je tu u každého plantu |
| I422, I430 (čtečky bez stavu) | kotva + posun → 1 písmeno; kmen → L1, úprava → L2 | bez stavu | `K0` a `A0` v křížové kontrole |
| větev `jednotky_1208`, rodina K | písmeno = rozdíl kotev sousedních slov, bez paměti | S1A se stavem `anchor` je obecnější (volný posun pro každou kotvu slova před; K je případ posun = −místo) a tady ho hledání nevrátilo; S4 je opak (kotva je krok, písmeno součet kroků) | nepřekrývá se |

## Jak se čte

- **Text** z `box.sources`, první čtení slova. Ruka 2 f75r až f80v, ruka 3 f103r až f108v (12 stran), a úsek f57r + f88v → f66r (učí se na f57r a f88v, čte se f66r; f66r je čtení RemoteFoxe). Stránky střídavě: liché učení, sudé odložené.
- **Stav** slova i je vlastnost slova i − 1: jeho poslední jednotka (`last`), třída konce (`end7`: `dy` / `y` / `n` / `l` / `r` / `s` / jiné; `end6`, `end3`, `end2` hrubší), konec, který píše maska nad `e e o d y` (`mask`, I427), nebo kotva jeho kmene na řadě (`anchor`). Na začátku řádku (`reset line`) nebo jen odstavce (`reset paragraph`) je stav `START`. Osa `opening setting`: první slovo po začátku se nečte, jen předá stav.
- **S1** L = abeceda[(místo kotvy kmene + posun úpravy + posun stavu) mod 17]; **S1A** bez posunu úpravy (úprava nenese písmeno, jen předává stav); **S2K** posun úpravy má pro každý stav vlastní tabulku; **S2A** L = g(kotva, stav) volnou tabulkou. Kotva jako v I422 (`box.battery.stem_runs`, pravidlo `tall`), kmen bez znaku řady má hledané místo podle první jednotky. Osa `edit`: posun celé úpravy, nebo součet posunů předpony, počtu `e` a konce (`parts`). S1A a S2A přibyly po prvních profilech: s posunem úpravy v součtu třídy slov míchají všechny začátky a plant šev nemá.
- **S2P** dvě písmena na slovo, L1 = f(kmen), L2 = g(úprava, stav), tedy čtečka I430 s druhou půlkou čtenou švem; **S2M** zrcadlo, L1 = f(kmen, stav), L2 = g(úprava); **S2E** jedno písmeno, L = g(úprava, stav).
- **S3** jedno písmeno na šev: L = g(stav, začátek slova); začátek `start3` (tři třídy kmenů z I427) nebo `fine` (předpona a první jednotka kmene). **S3W** šev dá jedno písmeno a kmen druhé, proloženě.
- **S4** skryté místo na řadě: pos_i = (pos_(i−1) + krok(slovo i)) mod 17, L_i = abeceda[pos_i], před prvním slovem řádku (odstavce) pos = 0, takže první slovo je nastavení i text. Krok je místo kotvy (**S4W**), součet posunů složek úpravy (**S4E**), nebo obojí (**S4WE**).
- **Hledání.** Sčítací klíč: dva starty, lepší podle skóre učicích stránek (přímé horké žíhání z I434 a dva stupně z I431). Volné tabulky: `many_to_one_groups.staged_search`. Chůze S4: kroky a pořadí abecedy žíhané společně na trigramu latiny.
- **Plant.** Klíč se žíhá tak, aby očekávané podíly typů slov pisatele vyšly jako v úseku; u S1 a S1A jsou posuny stavů dané, navzájem různé (žíhané vyjdou všechny stejné a plant je bez stavu). Pisatel jde slovo za slovem, stav zná z posledního napsaného slova a losuje podle četnosti slovo úseku, které v tom stavu píše další písmeno; písmeno bez slova se vynechá. Když se vynechají přes dvě třetiny otevřeného textu, plant se nedá napsat.
- **Konec je baterie:** odložená písmena jako `decrypt.Reading`, `decrypt.solve(shifts=False)`, `decrypt.segment`. **Přečteno** = C i E nad všemi 20 losy každé nuly rodiny, pod oběma semínky hledání, v obou rukou.

## Mají planty šev? Celá tabulka

`profiles_run.txt`. Šev = I(poslední jednotka slova před; první jednotka slova) uvnitř řádků minus průměr 20 zamíchání řádků; „typy mimo rukopis“ = polovina součtu rozdílů podílů typů slov (0 = stejné rozdělení); `·` = neměřeno, „nejde“ = plant se nedá napsat. Očištěný text je popsaný v dodatku.

| pisatel | šev, syrový text: ruka 2 / ruka 3 | šev, očištěný text: ruka 2 / ruka 3 | šev, očištěný s rozepsanou lavicí | lavice po `-n -r -s` / po `-y -o` (syrový: ruka 2; ruka 3) | typy mimo rukopis (syrový, ruka 2 / 3) | vynecháno písmen (syrový, ruka 2 / 3) |
|---|---|---|---|---|---|---|
| **rukopis** | +0,297 / +0,272 | +0,322 / +0,281 | +0,318 / +0,284 | 0,46 / 0,08; 0,12 / 0,05 | · / · | · / · |
| `S1A state end7 reset line` | +0,090 / +0,127 | +0,211 / +0,111 | +0,117 / +0,101 | 0,15 / 0,05; 0,09 / 0,07 | 0,29 / 0,34 | 0,10 / 0,03 |
| `S1A state last reset line` | +0,161 / +0,201 | +0,085 / +0,208 | · / · | 0,18 / 0,05; 0,06 / 0,05 | 0,30 / 0,32 | 0,05 / 0,05 |
| `S1A state mask reset line` | +0,045 / +0,074 | +0,042 / +0,061 | · / · | 0,02 / 0,19; 0,05 / 0,05 | 0,30 / 0,35 | 0,06 / 0,05 |
| `S1A state anchor reset line` | +0,020 / +0,023 | · / · | · / · | 0,39 / 0,37; 0,15 / 0,08 | 0,30 / 0,37 | 0,26 / 0,23 |
| `S1A state end7 reset paragraph` | +0,076 / +0,131 | +0,096 / +0,115 | · / · | 0,14 / 0,06; 0,26 / 0,07 | 0,28 / 0,32 | 0,01 / 0,02 |
| `S1A state end7 reset line opening setting` | +0,115 / +0,101 | +0,109 / +0,110 | · / · | 0,13 / 0,20; 0,31 / 0,05 | 0,28 / 0,28 | 0,05 / 0,04 |
| `S2A state end7 reset line` | +0,043 / +0,067 | +0,136 / +0,095 | +0,146 / +0,116 | 0,25 / 0,13; 0,06 / 0,05 | 0,27 / 0,29 | 0,04 / 0,03 |
| `S2A state last reset line` | +0,214 / +0,182 | +0,266 / +0,183 | · / · | 0,22 / 0,08; 0,11 / 0,09 | 0,30 / 0,32 | 0,04 / 0,04 |
| `S2A state end3 reset line` | +0,070 / +0,102 | +0,206 / +0,185 | · / · | 0,23 / 0,09; 0,05 / 0,06 | 0,31 / 0,31 | 0,03 / 0,09 |
| `S1 edit parts state end7 reset line` | +0,008 / +0,025 | · / · | · / · | 0,11 / 0,06; 0,06 / 0,04 | 0,15 / 0,18 | 0,00 / 0,00 |
| `S1 state end7 reset line` | +0,019 / +0,022 | · / · | · / · | 0,08 / 0,04; 0,05 / 0,05 | 0,16 / 0,19 | 0,00 / 0,00 |
| `S2K edit parts state end2 reset line` | +0,026 / +0,005 | · / · | · / · | 0,04 / 0,06; 0,04 / 0,03 | 0,16 / 0,18 | 0,00 / 0,00 |
| `S2K edit parts state end3 reset line` | +0,015 / +0,012 | +0,007 / +0,022 | · / · | 0,04 / 0,09; 0,02 / 0,02 | 0,16 / 0,18 | 0,00 / 0,00 |
| `S2K edit parts state end6 reset line` | +0,011 / +0,025 | · / · | · / · | 0,12 / 0,05; 0,03 / 0,03 | 0,15 / 0,18 | 0,00 / 0,00 |
| `S2K state end3 reset line` | +0,002 / +0,011 | · / · | · / · | 0,08 / 0,11; 0,04 / 0,03 | 0,15 / 0,18 | 0,00 / 0,00 |
| `S2P state end2 reset line` | +0,011 / +0,030 | · / · | · / · | 0,13 / 0,06; 0,01 / 0,03 | 0,35 / 0,33 | 0,14 / 0,08 |
| `S2P state end3 reset line` | +0,031 / +0,019 | · / · | · / · | 0,03 / 0,05; 0,02 / 0,07 | 0,35 / 0,35 | 0,12 / 0,06 |
| `S2M state end2 reset line` | +0,022 / +0,011 | · / · | · / · | 0,04 / 0,10; 0,04 / 0,02 | 0,35 / 0,42 | 0,25 / 0,15 |
| `S2E state end3 reset line` | +0,006 / +0,025 | +0,012 / +0,011 | · / · | 0,06 / 0,11; 0,03 / 0,04 | 0,21 / 0,28 | 0,04 / 0,01 |
| `S2E state end6 reset line` | +0,018 / +0,010 | +0,025 / +0,003 | · / · | 0,04 / 0,09; 0,05 / 0,04 | 0,23 / 0,25 | 0,05 / 0,01 |
| `S3 state end7 start start3 reset paragraph` | +0,068 / nejde | · / · | · / · | 0,02 / 0,04; nejde / nejde | 0,22 / nejde | 0,63 / nejde |
| `S3 state last start fine reset paragraph` | +0,175 / +0,170 | · / · | · / · | 0,12 / 0,08; 0,12 / 0,05 | 0,23 / 0,20 | 0,00 / 0,00 |
| `S3 state mask start fine reset paragraph` | +0,038 / +0,042 | · / · | · / · | 0,07 / 0,07; 0,05 / 0,05 | 0,23 / 0,21 | 0,01 / 0,01 |
| `S3 state last start fine reset line opening setting` | +0,140 / +0,167 | · / · | · / · | 0,03 / 0,07; 0,02 / 0,12 | 0,20 / 0,21 | 0,02 / 0,01 |
| `S3W state end7 start start3 reset paragraph` | +0,085 / +0,022 | · / · | · / · | 0,06 / 0,02; 0,04 / 0,02 | 0,49 / 0,43 | 0,38 / 0,35 |
| `S3W state last start fine reset paragraph` | +0,255 / +0,133 | · / · | · / · | 0,05 / 0,09; 0,08 / 0,06 | 0,45 / 0,38 | 0,05 / 0,02 |
| `S4W reset line` | −0,004 / +0,001 | · / · | · / · | 0,08 / 0,05; 0,06 / 0,05 | 0,30 / 0,41 | 0,43 / 0,27 |
| `S4E edit parts reset line` | +0,000 / +0,007 | · / · | · / · | 0,08 / 0,07; 0,05 / 0,04 | 0,32 / 0,32 | 0,24 / 0,25 |
| `S4WE edit parts reset line` | −0,000 / +0,002 | · / · | · / · | 0,07 / 0,07; 0,02 / 0,03 | 0,20 / 0,23 | 0,00 / 0,00 |
| `S4WE edit parts reset paragraph` | +0,002 / +0,006 | · / · | · / · | 0,03 / 0,04; 0,04 / 0,05 | 0,21 / 0,23 | 0,00 / 0,00 |
| `K0` | +0,000 / +0,002 | · / · | · / · | 0,06 / 0,03; 0,05 / 0,03 | 0,16 / 0,19 | 0,00 / 0,00 |
| `A0` | +0,008 / +0,009 | · / · | · / · | 0,04 / 0,05; 0,02 / 0,02 | 0,36 / 0,31 | 0,04 / 0,00 |
| `S1A bench zero state end7 reset line` | · / · | +0,097 / +0,127 | · / · | · / ·; · / · | · / · | · / · |
| `S1A bench step state end7 reset line` | · / · | +0,119 / +0,080 | · / · | · / ·; · / · | · / · | · / · |
| `S2A bench zero state end7 reset line` | · / · | +0,114 / +0,124 | · / · | · / ·; · / · | · / · | · / · |
| `S1A bench held state end7 reset line` | · / · | +0,061 / +0,090 | · / · | · / ·; · / · | · / · | · / · |
| `S2A bench held state end7 reset line` | · / · | +0,073 / +0,059 | · / · | · / ·; · / · | · / · | · / · |

- Úsek f57r + f88v + f66r má 507 slov a jeho vlastní šev touhle mírou je +0,057 (odhad zamíchaných řádků tam žere skoro všechno, 0,37 z 0,42 bitu); na něm se šev plantu soudit nedá.
- Ruka 3 má vazbu lavice na konec slabou i v rukopisu (0,12 proti 0,05; I330 dává pro jazyk B po `-n` 0,45 na celé knize, tady je to 12 stran a `-n -r -s` dohromady).
- S4W a S4E nejde napsat ve tvaru rukopisu: krok = místo kotvy potřebuje z každého místa řady všech 17 kroků a kotvy slov je všechny nemají; vynechá se 24 až 43 % písmen a to, co zbude, nemá trigram latiny (skóre zasazeného klíče −4,44 bitu na písmeno, hůř než náhoda).
- S3 se stavem `end7` a třemi třídami začátků: z jednoho stavu jdou napsat jen tři písmena, ruka 2 vynechá 63 % a v ruce 3 se plant nedá napsat vůbec.

## Sonda síly a brána

`gate_run.txt` (`state_run.py summary --file plant`), `plant.jsonl`. Syrový text, 12 stran. „Nalezený − zasazený klíč“ je rozdíl skóre na učicích stránkách v bitech na písmeno: záporný = klíč v textu je a hledání ho nenašlo; kladný u nepřečteného plantu = text zasazený klíč neurčuje a žádné hledání by ho nevrátilo (mez).

| pohled | zpět, ruka 2 / ruka 3 | nalezený − zasazený klíč | C plantu | E plantu | sonda (2 / 3) | brána, semínka 1 a 2 (2 / 3) | celkem |
|---|---|---|---|---|---|---|---|
| `S1A state end7 reset line` | 0,99 / 1,00 | +0,00 / +0,00 | −3,33 / −3,22 | 0,71 / 0,77 | ano / ano | ano ano / ano ano | prošel |
| `S1A state last reset line` | 0,99 / 1,00 | +0,01 / +0,01 | −3,30 / −3,30 | 0,73 / 0,74 | ano / ano | ano ano / ano ano | prošel |
| `S1A state mask reset line` | 0,99 / 0,99 | +0,01 / +0,01 | −3,33 / −3,29 | 0,74 / 0,74 | ano / ano | ano ano / ano ano | prošel |
| `S1A state anchor reset line` | 0,11 / 0,09 | −0,24 / −0,47 | −4,45 / −4,50 | 0,49 / 0,42 | ne / ne | ne – / ne – | nerozhodnuto |
| `S1A state end7 reset paragraph` | 1,00 / 1,00 | +0,00 / +0,00 | −3,19 / −3,22 | 0,80 / 0,78 | ano / ano | ano ano / ano ano | prošel |
| `S1A state end7 reset line opening setting` | 0,99 / 1,00 | +0,01 / +0,00 | −3,32 / −3,29 | 0,56 / 0,60 | ano / ano | ano ano / ano ano | prošel |
| `S2A state end7 reset line` | 0,97 / 0,97 | +0,03 / +0,03 | −3,32 / −3,30 | 0,72 / 0,70 | ano / ano | ano ano / ano ano | prošel |
| `S2A state last reset line` | 0,93 / 0,93 | +0,09 / +0,10 | −3,51 / −3,45 | 0,62 / 0,61 | ano / ano | ano ano / ano ano | prošel |
| `S2A state end3 reset line` | 0,99 / 0,97 | +0,01 / +0,04 | −3,27 / −3,45 | 0,72 / 0,63 | ano / ano | ano ano / ano ano | prošel |
| `S1 edit parts state end7 reset line` | 1,00 / 0,09 | +0,00 / −1,35 | −3,17 / −4,60 | 0,81 / 0,42 | ano / ne | – ano / ne – | nerozhodnuto |
| `S1 state end7 reset line` | 0,12 / 0,11 | −1,16 / −1,19 | −4,70 / −4,87 | 0,42 / 0,40 | ne / ne | ne – / ne – | nerozhodnuto |
| `S2K edit parts state end2 reset line` | 0,50 / 1,00 | −0,81 / +0,00 | −4,06 / −3,15 | 0,47 / 0,82 | ne / ano | ne – / ano – | nerozhodnuto |
| `S2K edit parts state end3 reset line` | 0,98 / 0,96 | −0,04 / −0,17 | −3,23 / −3,33 | 0,78 / 0,75 | ano / ano | ano ano / ano ano | prošel |
| `S2K edit parts state end6 reset line` | 0,11 / 0,08 | −1,04 / −1,13 | −4,79 / −4,90 | 0,40 / 0,40 | ne / ne | ne – / ne – | nerozhodnuto |
| `S2K state end3 reset line` | 0,20 / 0,22 | −0,75 / −0,63 | −4,63 / −4,43 | 0,43 / 0,39 | ne / ne | ne – / ne – | nerozhodnuto |
| `S2P state end2 reset line` | 0,02 / 0,09 | +0,20 / +0,21 | −3,97 / −4,15 | 0,46 / 0,39 | ne / ne | ne – / ne – | nerozhodnuto |
| `S2P state end3 reset line` | 0,29 / 0,19 | +0,19 / +0,21 | −3,88 / −4,06 | 0,43 / 0,41 | ne / ne | ne – / ne – | nerozhodnuto |
| `S2M state end2 reset line` | 0,19 / 0,21 | +0,63 / +0,43 | −3,61 / −3,68 | 0,44 / 0,43 | ne / ne | ne – / ne – | nerozhodnuto |
| `S2E state end3 reset line` | 0,95 / 0,96 | +0,04 / +0,04 | −3,47 / −3,35 | 0,67 / 0,71 | ano / ano | ano ano / ano ano | prošel |
| `S2E state end6 reset line` | 0,83 / 0,92 | +0,11 / +0,07 | −3,66 / −3,38 | 0,55 / 0,67 | ano / ano | ano ne / ano ano | nerozhodnuto |
| `S3 state end7 start start3 reset paragraph` | 0,17 / nejde | +1,82 / – | −4,50 / nejde | 0,42 / nejde | ne / ne | ne – / ne – | nerozhodnuto |
| `S3 state last start fine reset paragraph` | 0,91 / 0,91 | +0,11 / +0,12 | −3,46 / −3,44 | 0,62 / 0,64 | ano / ano | ano ano / ano ano | prošel |
| `S3 state mask start fine reset paragraph` | 0,91 / 0,26 | +0,09 / −0,17 | −3,46 / −4,08 | 0,61 / 0,39 | ano / ne | ano ano / ne – | nerozhodnuto |
| `S3 state last start fine reset line opening setting` | 0,90 / 0,89 | +0,10 / +0,12 | −3,54 / −3,58 | 0,42 / 0,46 | ano / ano | ano ano / ano ano | prošel |
| `S3W state end7 start start3 reset paragraph` | 0,04 / 0,13 | +0,39 / +0,45 | −3,82 / −4,05 | 0,48 / 0,43 | ne / ne | ne – / ne – | nerozhodnuto |
| `S3W state last start fine reset paragraph` | 0,11 / 0,15 | +0,22 / +0,17 | −3,98 / −4,44 | 0,48 / 0,38 | ano / ne | ne ne / ne – | nerozhodnuto |
| `S4W reset line` | 0,00 / 1,00 | +0,01 / +0,00 | −4,50 / −4,09 | 0,44 / 0,52 | ne / ano | ne – / ne ne | nerozhodnuto |
| `S4E edit parts reset line` | 0,08 / 0,08 | +0,90 / +1,06 | −2,56 / −2,63 | 0,77 / 0,78 | ne / ne | ne – / ne – | nerozhodnuto |
| `S4WE edit parts reset line` | 0,06 / 0,07 | −1,95 / −1,77 | −4,64 / −4,45 | 0,48 / 0,48 | ne / ne | ne – / ne – | nerozhodnuto |
| `S4WE edit parts reset paragraph` | 0,05 / 0,06 | −2,13 / −2,18 | −4,65 / −4,78 | 0,47 / 0,45 | ne / ne | ne – / ne – | nerozhodnuto |

- **Prošlo 10 pohledů** (S1A × 5, S2A × 3, S2K `parts` `end3`, S2E `end3`), k tomu dva pohledy S3, které se neregistrovaly.
- **Hledání, ne text:** S1 (oba tvary úpravy; se složkami se klíč v ruce 2 vrátil celý a v ruce 3 vůbec), S2K s celou úpravou a s `end2`, `end6`, S1A se stavem `anchor`, S4WE. U S1 nepomohl ani pětkrát delší rozpočet přímého žíhání, ani dva stupně (zpět 0,08 až 0,14).
- **Mez textu:** S2P a S2M (zpět 0,02 až 0,29, nalezený klíč o 0,2 až 0,6 bitu nad zasazeným; plant vynechává 6 až 25 % písmen a má typy slov z třetiny jinde než rukopis), S3W, S4E. U S4E čtečka najde pod každým textem „latinu“ (plant C −2,56, E 0,77 se zpět 0,08, nula `line` stejně): chůze s volnými kroky je past, ne čtení.
- S2E `end6` prošlo prvním semínkem v obou rukou a druhým v ruce 2 ne (zpět 0,07): bez druhého semínka by šlo na rukopis.
- **Úsek f57r + f88v → f66r** (lokálně, 30 pohledů): sondou neprošel žádný; zpět 0,02 až 0,32; u 7 pohledů je nalezený klíč pod zasazeným (hledání: S1A `end7` × 3, S1 se složkami úpravy, S2K `parts` `end2`, S4WE × 2), u 23 nad ním (mez; 218 učicích slov).

## Křížová kontrola nové slepé skvrny

`cross_run.txt`, 12 stran, proti nule `line`; C textu, v závorce kolik z 20 losů je pod textem v C a v E.

| plant psaný | čtečka | ruka 2 | ruka 3 | |
|---|---|---|---|---|
| bez stavu, `K0` (kotva + posun, I422) | `K0` | −3,49 (20, 20) | −3,21 (20, 20) | přečteno, zpět 0,92 a 0,99 |
| bez stavu, `A0` (dvě písmena, I430) | `A0` | −3,46 (20, 20) | −3,38 (20, 20) | přečteno, zpět 0,90 a 0,90 |
| se stavem: S1A `end7`, S2A `end7`, S2K `parts end3`, S3 `last fine` | `K0` | −4,78 až −4,88 | −4,81 až −4,98 | nepřečteno, zpět 0,03 až 0,15 |
| se stavem (tytéž čtyři) | `A0` | −3,80 až −3,91 | −3,85 až −3,99 | nepřečteno (C i E nad 20 losy v žádné buňce) |
| bez stavu, `K0` | S1A, S2A, S2K, S3 | −4,58 až −4,83 | −4,64 až −4,76 | nepřečteno, zpět 0,06 až 0,15 |
| bez stavu, `A0` | S1A, S2A, S2K, S3 | −4,68 až −4,82 | −4,71 až −4,89 | nepřečteno |

Text psaný se stavem čtečky bez stavu nevidí a naopak; slepá skvrna byla skutečná a tyhle čtečky ji zavírají pro pohledy, které prošly bránou.

## Rukopis

`verdict_run.txt`, `manuscript_run.txt`. Registrace `aded9b75b7f9c2baaead9018aff451a63d2c2f1c3fd9ddeb249fec56fb0fd0f9` (`registration.json`) po bráně a před prvním čtením rukopisu; 10 pohledů × 2 ruce × 2 semínka = 40 buněk. Předpověď zapsaná v registraci: nečte žádný pohled.

| pohled | text | C rukopisu (ruka 2 s1, s2 / ruka 3 s1, s2) | E rukopisu | mediány nul C | C nad všemi 20 losy: `line` / `seam` / `adjust` / `halves` (ze 4 buněk) | E nad všemi 20: tytéž | čte |
|---|---|---|---|---|---|---|---|
| `S1A state end7 reset line` | raw | −4,64, −4,70 / −4,91, −4,96 | 0,42, 0,38 / 0,40, 0,39 | −4,90 až −4,66 | 0 / 0 / · / 0 | 0 / 0 / · / 0 | ne |
| `S1A state last reset line` | raw | −4,66, −4,78 / −4,91, −4,86 | 0,37, 0,42 / 0,38, 0,40 | −4,91 až −4,68 | 0 / 0 / · / 0 | 0 / 0 / · / 0 | ne |
| `S1A state mask reset line` | raw | −4,52, −4,64 / −4,83, −4,70 | 0,44, 0,40 / 0,37, 0,40 | −4,87 až −4,55 | 1 / 0 / · / 2 | 0 / 0 / · / 0 | ne |
| `S1A state end7 reset paragraph` | raw | −4,66, −4,66 / −4,87, −4,84 | 0,42, 0,45 / 0,37, 0,41 | −4,88 až −4,66 | 0 / 0 / · / 0 | 0 / 1 / · / 0 | ne |
| `S1A state end7 reset line opening setting` | raw | −4,47, −4,42 / −4,70, −4,76 | 0,36, 0,31 / 0,34, 0,31 | −4,72 až −4,51 | 1 / 0 / · / 0 | 0 / 0 / · / 0 | ne |
| `S2A state end7 reset line` | raw | −4,66, −4,65 / −4,67, −4,66 | 0,43, 0,45 / 0,38, 0,39 | −4,85 až −4,57 | 2 / 0 / · / 2 | 1 / 0 / · / 0 | ne |
| `S2A state last reset line` | raw | −4,56, −4,57 / −4,70, −4,64 | 0,40, 0,40 / 0,38, 0,38 | −4,80 až −4,52 | 1 / 0 / · / 3 | 0 / 0 / · / 0 | ne |
| `S2A state end3 reset line` | raw | −4,59, −4,55 / −4,70, −4,77 | 0,48, 0,39 / 0,36, 0,40 | −4,69 až −4,46 | 0 / 0 / · / 0 | 0 / 1 / · / 0 | ne |
| `S2K edit parts state end3 reset line` | raw | −4,60, −4,66 / −4,87, −4,79 | 0,40, 0,36 / 0,38, 0,43 | −4,91 až −4,68 | 0 / 1 / 0 / 3 | 0 / 1 / 0 / 1 | ne |
| `S2E state end3 reset line` | raw | −4,51, −4,41 / −4,60, −4,58 | 0,48, 0,40 / 0,44, 0,41 | −4,82 až −4,29 | 0 / 0 / 0 / 3 | 0 / 0 / 0 / 1 | ne |

- **Přečteno 0 z 10 pohledů, 0 ze 40 buněk.** C i E nad všemi 20 losy aspoň jedné nuly má jediná buňka (ruka 3, S2K, jedno semínko, nula `halves`).
- Po nulách přes 40 buněk, C nad všemi 20 losy: `line` 5, `seam` 1, `halves` 13, `adjust` 0 z 8; E: `line` 1, `seam` 3, `halves` 2, `adjust` 0.
- Rukopis leží tam, kde jeho nuly (C −4,4 až −5,0), planty o 1,1 až 1,5 bitu na písmeno výš.

## Ukázka

`show_f66r_S1A_end7_run.txt`: S1A se stavem `end7`, klíč hledaný na f57r a f88v, čtený f66r. Tenhle úsek je **nerozhodnutý** (plant čtečka nevrací, zpět 0,32); řádky ukazují, co klíč dělá, ne čtení, a f57r je učicí stránka.

```
f66r.54 (odložená stránka)        kmen | úprava        ve stavu
   qokeeody       keoy | qo/2/dy             ^        -> c
   qokeody        keoy | qo/1/dy             dy       -> i
   qokeody        keoy | qo/1/dy             dy       -> i
   qokar          kar | qo/0/-               dy       -> i
   sheky          sheky | -/1/y              r        -> s
   qokeeody       keoy | qo/2/dy             y        -> u
   okedy          ky | o/1/dy                dy       -> i
   kodary         kodary | -/0/y             dy       -> i
   čte se: ciiisuii

f57r.3 až f57r.6 (učicí stránka)
   f57r.3  qokeeody cheooky qokeody sheey okeody cheody cheeody cheekeody   c i u l u s s i
   f57r.4  dchos cheocthy cheody qoteeody octhody okeeody chteody cheody s  e t e u m i u s o
   f57r.5  qokcho daiin cheeodam                                            c i u
   f57r.6  tcheodal okam chckhey okchdy doctho opchey dy kedaiin oforam     n t o u e a i i a
```

Na f66r.54 je vidět, co pravidlo od textu žádá: všech osm slov řádku má kotvu `k`, takže písmeno určuje jen stav; pět slov po `-dy` je totéž písmeno (`i i i … i i`), `qokeeody` po `-y` jiné, `sheky` po `-r` třetí a první slovo řádku čtvrté. Řádek o osmi slovech nese čtyři různá písmena.

Odložené stránky ruky 2, jak je píše řešič, vedle plantu téhož pohledu a prvního losu nuly `seam` (`show_hand2_S2A_last_run.txt`, `show_hand2_S1A_end7_run.txt`; prvních ~150 písmen):

```
S2A, stav last
  rukopis  maiuuenptnniaaeeoicuuliuiamltmusiaesulestts?iiueaeeatisuesesi?neiiaacdiaaitttttruiiitoitineaaeuicinuereii??beninruamu?curnaccniuiceisiulibieoiacuiaeaalneal
  plant    oina?abicumposteainlatinumesalaot?angt?meruntsacu?istetpnsgatoretpfuisaliideleceruntpro?tercuo?aficuaiocgubr?olocu??usdamesgosicioniusillustraremanciauerof   (zpět 0,93)
  seam     lst?rabiueamuiiieilsoiamui?emarsteeariiiucsaruaiadiciessaaiissucniccdoiiaeucimue?emiseruaeotiseiauueaediuiseisieneiie?diatemilitbocssiiiaeuimetoo??ruuamame

S1A, stav end7
  rukopis  ooiooatesaiiuumatiepaditinrdsruiiumcunrissidiiuaeaaesiipememiltaiiuertiuuiasssseniiiaeisiammueaieitueeeiimdnetianausulcusiuidtitiiaiiitdinimeieuainmmmdeamd
  plant    stetransloretpluresadefeceruntproptercuodacuadeoclibroolocuibusdamesposicionibusillustraremanciauerogreceestdiuciolatinecuamagiciacmematiciutuntrsecundumc   (zpět 0,99)
  seam     udeemurnucaaemsasiemuauscuttaoutsuauttueastsagmlcumueatumtusuatictuesiesieuasmnnttenimnascmsueiuertainaaaastctecisseaeasianaeesieisitesearaeeuseuierupsrais
```

V plantu je latina i s chybami čtení („… arabicum postea in latinum … transtulerunt sicut iste translator et plures alii … propter quod … locis quibusdam expositionibus illustrare …“). Z rukopisu řešič skládá běhy týchž písmen (`ttttt`, `ssss`, `mmm`): řádek slov se stejnou kotvou ve stejném stavu je pod tímhle pravidlem totéž písmeno několikrát za sebou.

## Dodatek: očištěný text a lavice jako přenastavení

Návrh čtenářky z dohledu, vedle syrového textu, ne místo něj. Registrace `ddbc604f92788fef82d215bb578ddfc4f0b186b9522912e001dc0eba6bcdc043` (`registration_addition.json`) po sondě a bráně na plantech psaných na očištěný text a před prvním čtením očištěného rukopisu; výsledek syrového textu byl v té chvíli známý a registrace to říká.

- **`clean`**: slovo se řeže po jednotce končící na `l`, pokud dvojice (`l`, první znak další jednotky) neleží uvnitř položky kola (I374; `olchedy` → `ol` · `chedy`, `olkeedy` zůstává; seznam znaků se počítá z položek prstenců 1 až 4, `box.wheel.windows.ring_items`, a test drží řez proti původní `cut_after_l` na všech 2 736 tvarech tří úseků, 0 rozdílů), a první řádek každého odstavce je venku (I396). Ruka 2 4 481 → 4 367 slov, ruka 3 5 589 → 4 179. Důvod: nerozříznuté `l`-slovo spolkne šev a posune stavy za sebou o slovo.
- **`clean+bench`**: totéž s lavicí rozepsanou jako `e` + vysoký znak + `e` (`sources.BENCH_BEFORE_9NOV`, I385); jen pro S1A a S2A se stavem `end7`.
- **Osa `bench`** (na očištěném textu, S1A a S2A se stavem `end7`): `zero` = slovo s lavicí `cth ckh cph cfh` se čte ve stavu `START`; `step` = u S1A se přičte hledaná hodnota podle lavice; obě působí jen na slově samém. `held` = lavice mění nastavení pro slova ZA sebou: stav slova je dvojice (co předává slovo před, poslední lavice napsaná od začátku řádku), do další lavice nebo začátku řádku; u pisatele plantu je to část přecházejícího stavu. Podoba „počet přepnutí mod M“ postavená není.

Brána, všech 18 pohledů prošlo (plant přečten v obou rukou pod oběma semínky; `gate_run.txt`):

| pohled | zpět, ruka 2 / ruka 3 | nalezený − zasazený klíč | C plantu | E plantu | sonda (2 / 3) | brána, semínka 1 a 2 (2 / 3) | celkem |
|---|---|---|---|---|---|---|---|
| `S1A state end7 reset line` | 1,00 / 0,99 | +0,00 / +0,00 | −3,27 / −3,28 | 0,76 / 0,78 | ano / ano | ano ano / ano ano | prošel |
| `S1A state last reset line` | 0,99 / 0,98 | +0,00 / +0,01 | −3,30 / −3,28 | 0,75 / 0,78 | ano / ano | ano ano / ano ano | prošel |
| `S1A state mask reset line` | 1,00 / 0,97 | +0,00 / +0,01 | −3,36 / −3,49 | 0,73 / 0,68 | ano / ano | ano ano / ano ano | prošel |
| `S1A state end7 reset paragraph` | 1,00 / 0,99 | +0,00 / +0,00 | −3,20 / −3,26 | 0,80 / 0,81 | ano / ano | ano ano / ano ano | prošel |
| `S1A state end7 reset line opening setting` | 1,00 / 1,00 | +0,00 / +0,00 | −3,29 / −3,31 | 0,60 / 0,60 | ano / ano | ano ano / ano ano | prošel |
| `S2A state end7 reset line` | 0,94 / 0,95 | +0,05 / +0,04 | −3,41 / −3,42 | 0,69 / 0,70 | ano / ano | ano ano / ano ano | prošel |
| `S2A state last reset line` | 0,89 / 0,86 | +0,12 / +0,13 | −3,54 / −3,70 | 0,59 / 0,57 | ano / ano | ano ano / ano ano | prošel |
| `S2A state end3 reset line` | 0,99 / 0,99 | +0,02 / +0,03 | −3,32 / −3,32 | 0,73 / 0,75 | ano / ano | ano ano / ano ano | prošel |
| `S2K edit parts state end3 reset line` | 0,98 / 0,98 | −0,09 / −0,09 | −3,30 / −3,30 | 0,79 / 0,80 | ano / ano | ano ano / ano ano | prošel |
| `S2E state end3 reset line` | 0,91 / 0,90 | +0,07 / +0,07 | −3,53 / −3,50 | 0,59 / 0,62 | ano / ano | ano ano / ano ano | prošel |
| `S2E state end6 reset line` | 0,87 / 0,81 | +0,11 / +0,14 | −3,64 / −3,81 | 0,58 / 0,54 | ano / ano | ano ano / ano ano | prošel |
| `S1A bench zero state end7 reset line` | 0,99 / 1,00 | +0,01 / +0,01 | −3,35 / −3,28 | 0,69 / 0,79 | ano / ano | ano ano / ano ano | prošel |
| `S1A bench step state end7 reset line` | 1,00 / 1,00 | +0,00 / +0,00 | −3,25 / −3,27 | 0,77 / 0,78 | ano / ano | ano ano / ano ano | prošel |
| `S2A bench zero state end7 reset line` | 0,97 / 0,94 | +0,05 / +0,04 | −3,39 / −3,41 | 0,68 / 0,66 | ano / ano | ano ano / ano ano | prošel |
| `S1A bench held state end7 reset line` | 0,99 / 1,00 | +0,01 / +0,01 | −3,28 / −3,32 | 0,77 / 0,75 | ano / ano | ano ano / ano ano | prošel |
| `S2A bench held state end7 reset line` | 0,84 / 0,80 | +0,13 / +0,13 | −3,62 / −3,75 | 0,57 / 0,56 | ano / ano | ano ano / ano ano | prošel |
| `S1A state end7 reset line` | 0,99 / 0,99 | +0,00 / +0,01 | −3,32 / −3,29 | 0,76 / 0,76 | ano / ano | ano ano / ano ano | prošel |
| `S2A state end7 reset line` | 0,97 / 0,94 | +0,03 / +0,03 | −3,34 / −3,47 | 0,70 / 0,66 | ano / ano | ano ano / ano ano | prošel |

Rukopis (`verdict_addition_run.txt`; 18 pohledů × 2 ruce × 2 semínka = 72 buněk):

| pohled | text | C rukopisu (ruka 2 s1, s2 / ruka 3 s1, s2) | E rukopisu | mediány nul C | C nad všemi 20 losy: `line` / `seam` / `adjust` / `halves` (ze 4 buněk) | E nad všemi 20: tytéž | čte |
|---|---|---|---|---|---|---|---|
| `S1A state end7 reset line` | clean | −4,49, −4,54 / −4,89, −4,81 | 0,46, 0,43 / 0,43, 0,36 | −4,82 až −4,32 | 1 / 0 / · / 0 | 0 / 0 / · / 2 | ne |
| `S1A state last reset line` | clean | −4,45, −4,53 / −4,70, −4,67 | 0,42, 0,39 / 0,46, 0,39 | −4,85 až −4,47 | 0 / 0 / · / 2 | 0 / 0 / · / 0 | ne |
| `S1A state mask reset line` | clean | −4,62, −4,55 / −4,58, −4,65 | 0,41, 0,39 / 0,44, 0,39 | −4,83 až −4,52 | 0 / 0 / · / 2 | 0 / 0 / · / 0 | ne |
| `S1A state end7 reset paragraph` | clean | −4,57, −4,53 / −4,61, −4,78 | 0,44, 0,40 / 0,40, 0,42 | −4,85 až −4,51 | 1 / 0 / · / 1 | 0 / 0 / · / 0 | ne |
| `S1A state end7 reset line opening setting` | clean | −4,27, −4,28 / −4,71, −4,53 | 0,32, 0,35 / 0,33, 0,36 | −4,67 až −4,34 | 0 / 1 / · / 1 | 0 / 0 / · / 0 | ne |
| `S2A state end7 reset line` | clean | −4,39, −4,25 / −4,80, −4,59 | 0,44, 0,43 / 0,35, 0,40 | −4,75 až −4,39 | 2 / 1 / · / 2 | 0 / 0 / · / 0 | ne |
| `S2A state last reset line` | clean | −4,39, −4,30 / −4,63, −4,68 | 0,44, 0,42 / 0,36, 0,39 | −4,79 až −4,32 | 1 / 0 / · / 3 | 0 / 0 / · / 0 | ne |
| `S2A state end3 reset line` | clean | −4,24, −4,27 / −4,64, −4,63 | 0,42, 0,43 / 0,37, 0,39 | −4,65 až −4,34 | 1 / 0 / · / 1 | 0 / 0 / · / 0 | ne |
| `S2K edit parts state end3 reset line` | clean | −4,42, −4,49 / −4,66, −4,68 | 0,42, 0,42 / 0,44, 0,41 | −4,88 až −4,42 | 2 / 0 / 0 / 4 | 0 / 0 / 0 / 0 | ne |
| `S2E state end3 reset line` | clean | −4,03, −4,08 / −4,57, −4,55 | 0,46, 0,42 / 0,42, 0,39 | −4,71 až −4,10 | 2 / 0 / 0 / 4 | 0 / 0 / 0 / 0 | ne |
| `S2E state end6 reset line` | clean | −4,17, −4,24 / −4,57, −4,56 | 0,44, 0,41 / 0,41, 0,38 | −4,81 až −4,16 | 1 / 0 / 0 / 4 | 0 / 0 / 0 / 1 | ne |
| `S1A bench zero state end7 reset line` | clean | −4,54, −4,50 / −4,65, −4,78 | 0,42, 0,43 / 0,43, 0,45 | −4,85 až −4,51 | 0 / 0 / · / 1 | 0 / 1 / · / 1 | ne |
| `S1A bench step state end7 reset line` | clean | −4,49, −4,55 / −4,68, −4,77 | 0,42, 0,47 / 0,43, 0,39 | −4,83 až −4,38 | 0 / 0 / · / 1 | 0 / 0 / · / 1 | ne |
| `S2A bench zero state end7 reset line` | clean | −4,31, −4,34 / −4,71, −4,57 | 0,43, 0,44 / 0,40, 0,37 | −4,82 až −4,39 | 2 / 0 / · / 1 | 0 / 0 / · / 0 | ne |
| `S1A bench held state end7 reset line` | clean | −4,63, −4,69 / −4,79, −4,69 | 0,41, 0,44 / 0,39, 0,42 | −4,90 až −4,47 | 1 / 0 / · / 2 | 0 / 0 / · / 0 | ne |
| `S2A bench held state end7 reset line` | clean | −4,23, −4,15 / −4,61, −4,76 | 0,41, 0,41 / 0,37, 0,39 | −4,77 až −4,34 | 3 / 1 / · / 3 | 0 / 0 / · / 0 | ne |
| `S1A state end7 reset line` | clean+bench | −4,52, −4,53 / −4,83, −4,72 | 0,46, 0,39 / 0,44, 0,41 | −4,86 až −4,38 | 0 / 0 / · / 0 | 0 / 0 / · / 0 | ne |
| `S2A state end7 reset line` | clean+bench | −4,41, −4,28 / −4,65, −4,64 | 0,42, 0,47 / 0,36, 0,42 | −4,82 až −4,38 | 1 / 0 / · / 4 | 1 / 0 / · / 1 | ne |

- **Přečteno 0 z 18 pohledů, 0 ze 72 buněk.** Po nulách, C nad všemi 20 losy: `line` 18, `seam` 3, `halves` 36, `adjust` 0 z 12; E: `line` 1, `seam` 1, `halves` 6.
- Očištění obraz zostří, ale neotočí: proti `halves` stojí C v polovině buněk (syrový text třetina; S2K a obě S2E ve 4 ze 4), takže vazba slova na stav slova před je po rozříznutí `l`-slov čistší; proti nule, která šev drží, nezbude zase nic (3 ze 72).
- Šev rukopisu po očištění mírně stoupne (+0,322 / +0,281) a planty se mu přiblíží nejvýš na 0,83 (S2A `last`, ruka 2: +0,266) a 0,74 (S1A `last`, ruka 3: +0,208); lavici po `-n -r -s` (0,45 proti 0,08) nevyrobí soustavně ani tam žádný: jednotlivé planty mají rozdíl v jedné ruce a v druhé ne (S2A `bench held` 0,39 proti 0,17 v ruce 2 a 0,18 proti 0,24 v ruce 3; S1A `bench zero` 0,57 proti 0,08 v ruce 3 a 0,17 proti 0,28 v ruce 2), je to tedy los klíče (`profiles_run.txt`).
- Lavice jako přenastavení stavu (`zero`, `step`, `held`) ani rozepsaná lavice nečtou a od pohledů bez nich se neliší.

Ukázka na očištěném textu (`show_hand2_clean_S2A_last_run.txt`, S2A se stavem `last`; f76r je učicí stránka):

```
f76r.5   qokedy qokeey or or or chkorol otey qokedy lkedy chdy qokchdy qokal chdam   -> s i e e e t t i i d i i n
  rukopis  icinsiauuuuatiiiabietiaestsetuitisereaerii??lestieanusres?tersieriliebiotsrisessrdasriesacite?rerietescsatrerisoatotietetetetapioteeoiuiuialuriietissstseri
  plant    mesalaiimetdan?tu??ntsicutistetracm??oretpluresaliidefere?untdopterrua?alicualeoclimrouesoduibuslaeesposidianibusinusurareeanciaueregreceestliuinaciabetin   (zpět 0,89)
  seam     sesmisunitietpieuooiileeriareteiutpsueuareuetmratueuieriieuriaiseursatsauaieputissetuteuenersetiiale?auue?utio??earaetontietisciaututintiniueduetiiaeriairc
```

## Kde se to láme

- **Na švu, a dřív než u čtečky.** Pravidla, kde stav mění čtení úpravy (S1, S2K, S2E, S2P), šev nevyrobí vůbec: třída slova „kotva + posun úpravy“ míchá všechny začátky slov, takže co stav posune, na první jednotce slova není vidět. Šev vyrobí jen pravidla, kde stav mění čtení začátku slova (kotvy kmene: S1A, S2A; nebo začátku samého: S3), a i ta jen jeho polovinu až tři čtvrtiny.
- **Chybí právě ten šev, který kniha má.** Polovina švu knihy je `-y` → `q-` (ruka 2 855 dvojic, 1,69×; ruka 3 717, 1,77×). Ve všech čtečkách je `qo` buď v úpravě, která nic nenese (S1A, S2A), nebo jedna ze složek posunu (S2K), a plant ho po `-y` nepíše častěji než jinde. Dál chybí `l-` po `-y` a `-o`, `ch-` po `-ain` / `-aiin`, `k-` po `-l` a rodina `a` po `-s` a `-r`.
- **Rukopis proti `halves` stojí v C často** (13 ze 40 buněk; S2E 3 ze 4, S2A `last` 3 ze 4), proti `seam` skoro nikdy (1 ze 40) a proti `adjust` nikdy. Je to tentýž obraz jako v I430: čtečka vidí, že slovo a stav k sobě patří (to je šev), a jakmile nula šev drží, nezbude nic. Stav přes šev tedy v téhle podobě jazyk nenese; šev je stavba textu.
- **Běhy.** Pod S1A a S2A je řádek slov se stejnou kotvou po stejném konci totéž písmeno několikrát (f66r.54: osm slov, čtyři různá písmena). Latina tolik zdvojených písmen nemá; pravidlo „písmeno = kotva ve stavu“ se láme na žvatlání.
- **S1 s posunem úpravy** zůstává nesouzené: plant se dá napsat přesně (typy mimo rukopis 0,15), šev nemá a hledání klíč nevrací. Kdyby se jednou našlo hledání, které ho vrátí, říkalo by o pravidle, které šev knihy nevyrobí.

> ?? Hypotéza z lomu (stavitelka, neměřená): předpona není část slova i, ale konec přechodu ze slova i − 1. `q-` po `-y`, `l-` po `-y` a `-o` a rodina `a` po `-s` a `-r` nejsou volby písaře mezi slovy, která nesou totéž, ale to, co kolo napíše samo, když se po slově s tím koncem nastavuje na další písmeno; `-y` + `qo-` je jedna značka přechodu a písmeno slova začíná až kmenem. Šev je pak otisk stavu v doslovném smyslu a nenese nic navíc: čtečka má předponu (a u slov rodiny `a` první jednotku) brát jako funkci stavu, ne jako vstup. Zkouška týmiž komponentami: (1) popisem na rukopisu, kolik z +0,30 bitu švu zmizí, když se předpona `qo` / `o` / `l` odřízne od slova a přičte ke konci slova před (jestli zbytek spadne pod +0,10, šev je předpona); (2) plant S1A / S2A, kde pisatel píše předponu podle stavu v podílech rukopisu a stav slova je (konec slova před, bez předpony), musí vyrobit `-y` → `q-` 1,7× a šev nad +0,25; (3) rukopis proti nule `seam` počítané na slovech bez předpony. Když ani pak rukopis nad `seam` nestojí, šev není stopa klíče se stavem vůbec a zbývá jako pravopis přechodu.

## Shoda poolu s lokálním během

Zkušební díl pod vlastním jménem (plant S2A `end7`, ruka 2, 12 stran: text a 20 losů nuly `line`) spočítaný lokálně a přes pool: řádek textu i všech 20 losů sedí na číslici. Úsek s f66r je spočítaný lokálně (na pár stech písmen řešič baterie rozhoduje remízy a jiný stroj je láme jinak).

## Rozhodnutí, která nejsou moje

- Jestli jít po hypotéze z lomu (předpona jako značka přechodu), napřed popisem (bod 1), který je bez poolu.
- Jestli má cenu hledat silnější hledání pro S1 (kotva + posun úpravy + posun stavu), když jeho plant šev nemá.
- Jestli S3 (písmeno za šev) pustit na rukopis s nulou, která šev drží: plant bránou prošel ve dvou pohledech, na rukopis nešel kvůli I368.
- Jestli úsek s f66r soudit jinak než čtečkou s klíčem učeným na 218 slovech (zůstává nerozhodnutý u všech 30 pohledů).

**Soubory:** `registration.json` a `registration_addition.json` (registrace před rukopisem s otisky), `plant.jsonl`, `cross.jsonl`, `manuscript.jsonl` (řádek na text a na nulu buňky), `profiles_run.txt` (profily plantů), `seam_pairs_run.txt` (dvojice švu), `gate_run.txt`, `cross_run.txt`, `manuscript_run.txt`, `verdict_run.txt`, `verdict_addition_run.txt`, `show_*_run.txt`. Cena: sonda, brána a křížová kontrola 94,4, rukopis 67,3 (syrový text 28,1, dodatek 39,2), dohromady 162 jádro-hodin přes pool (x86_64 a aarch64), k tomu asi 4 jádro-hodiny lokálně (úsek s f66r 1,5, profily, ukázky, ladění). Z výpisů nebylo nic odstraněno (žádné varování interpretu ani místní cesta v nich není).
