# 2026-11-24 joint_spaces

```toml
jmeno = "joint_spaces"
datum = 2026-11-24
co = "Spoj (dvojice uvnitř slova, kterou žádná položka kola nemá; I344, I347, I348) proti mezeře: jsou to tytéž dvojice a tentýž přechod, jednou zapsaný s mezerou a jednou bez? A klade se mezera za dokončenou položkou kola, ne za samostatnou značkou (`l`, `r`, `s`)?"
otazka = "Navazuje na `../2026-11-24_spaces_rule/`: místa, kde pravidlo mezery selhává (`l·ch`, `l·o`, `l·d`, `l·sh`, `y·k`), vypadají jako nejčastější spoje I344. Je spoj (hranice dvou kusů kola uvnitř slova) tatáž věc jako mezera, jen jednou zapsaná a jednou ne? Druhá hypotéza (čtecí agentka): `l`, `r`, `s` jsou na kole konce položek (`okal`, `qokar`, `soeos`) i samostatné značky; mezera je za koncem položky, ne za značkou."
mira = "pairs: po dvojicích znaků kolikrát uvnitř slova, kolikrát přes mezeru, jestli leží uvnitř položky, chyby pravidla dvojic (falešná / vynechaná mezera, naučené na půlce stránek); tabulka „co následuje po znaku“ ve spoji proti ve švu (I90): vzdálenost (polovina součtu rozdílů podílů, váženo spoji levého znaku). ends: řádek slitý do proudu se rozseká na nejméně kusů kola (pravidlo `windows.fewest` přes celý proud); pravidla mezery z rozsekání (na každé hranici kusů; za kusem, který dokončí položku o dvou a více znacích; totéž i za značkou) proti pravidlu dvojic; za `l al r s ar` bity mezery na místo na odložených stránkách (sčítání 0,5) ze znaku, znaku a dalšího znaku, a s druhem kusu (konec delšího kusu / kus o jednom znaku / uvnitř kusu)."
nula = "Nula 1: slova každého řádku v jiném pořadí (mění švy, ne spoje), 20. Nula 2: kolo se znaky každé položky v novém pořadí (mění, které dvojice položka má), 20 a 3. Nula 3: kolo s položkami o dvou a víc znacích nahrazenými slovy textu o stejném počtu znaků, losovanými podle četnosti (položky končí, jak končí slova: výhrada kacířky), 20 a 3. Kolo `matched` (`box.wheel.dealt_items`) tu nulou není: přesouvá celé položky na místa stejné délky, takže běhy uvnitř položek (a tedy spoje i rozsekání) zůstávají tytéž; ověřeno (`joints_matched_run.txt`: 305 běhů, týž sha)."
kontrola = "Zasazený text psaný jako proud kusů (kusy rozsekaného rukopisu a jejich pořadí jako řetěz dvojic) s mezerou za každou dokončenou položkou: pravidlo dvojic na něm 0,915 / 0,914 (rukopis 0,845 / 0,867), latina vlastními písmeny 0,792 / 0,346 (týž kód). Míra rozliší „mezera za dokončenou položkou“ od „mezera je hranice jednotky otevřeného textu“; zasazený text je čistší než rukopis a tvar selhání má jen zčásti."
skript = "`workbench/b0/2026-11-24_zdi/joint_spaces.py pairs | ends | show | plant | matched [--dealt]` (sonda, ne komponenta; bere `spaces_rule.py` vedle)"
commit = "viz git log"
verdikt = "spoj je zčásti nezapsaná mezera: platí pro spoje za `l` (tabulka jako šev, vzdálenost 0,25), obecně slabé (0,548 proti 0,571 u švů s přeházenými slovy); mezera za dokončenou položkou ne: nakreslené kolo nedává nic navíc proti kolu složenému ze slov knihy"
vysledek = "Dvojice spojů stojí jinde přes mezeru v 0,607 (dvojice uvnitř položky 0,053); falešné mezery pravidla dvojic jsou ze 70 % na spojích (míra 0,223 proti 0,014). Tabulka po znaku ve spoji proti švu 0,548; nula 1 0,571 (0,546 až 0,597, 1 z 20 tak blízko), nula 2 0,731 (0 z 20), nula 3 0,623 (0 z 20); po `l` 0,25, po `y` 0,64 (`k` 0,54 ve spoji, `q` 0,28 ve švu). Mezera za dokončenou položkou 0,739 / 0,879 bez učení; kola ze slov knihy 0,720 (0,630 až 0,813) / 0,859 (0,808 až 0,942), aspoň tak vysoko 5 a 8 z 20; kola se zamíchanými znaky 0,15 až 0,31 / 0,26 až 0,36; pravidlo dvojic 0,845 / 0,867. Za `l al r s ar` (16 926 míst): znak 0,905 bitu, se znakem za ním 0,798, s druhem kusu navíc 0,748; s druhem kusu z falešného kola 0,728 až 0,786."
fakta = ["I374", "I375", "I376"]
soubory = ["joints_pairs_run.txt", "joints_ends_run.txt", "joints_show_run.txt", "joints_plant_run.txt", "joints_matched_run.txt", "l_cut_run.txt", "l_apart_run.txt", "l_plant_run.txt", "y_rests_run.txt", "y_lines_run.txt", "y_plant_run.txt"]
data_v_gitu = true
vyplneno = "subagentka vlákna b0 (worktree `zdi_1124`), 24. 11. 2026; FAKTA zapíše agentka kola"
```

**Text.** Znaky `joints.signs_of` (`ch`, `sh` jedna jednotka, rodina `a` po písmenech), lavice jako holý vysoký znak; jeho čtyři stránky a ZL jazyk A a B bez nich (34 500 slov); zlom kresbou dělí řádek. Kolo: prstence 1 až 4 (`box.wheel.windows.ring_items`), 66 dvojic uvnitř položek, 305 běhů.

**1. Spoj proti mezeře** (`joints_pairs_run.txt`).

| mezera uvnitř slova | mezer | podíl jejich dvojic jinde přes mezeru | falešná mezera pravidla dvojic |
|---|---|---|---|
| dvojice uvnitř položky | 104 967 | 0,053 | 1 435 (0,014) |
| spoj | 14 742 | 0,607 | 3 283 (0,223) |

Vynechané mezery pravidla: na dvojici, která je uvnitř slova dvojicí položky, 2 253 (`o|k`, `o|l`, `o|d`, `o|r`, `l|k`: mezera za samostatným `o` nebo `l`), na spoji 1 654 (`y|k`), na dvojici, kterou slovo uvnitř nepíše, 36.

Co následuje po znaku ve spoji a ve švu (poslední znak slova, první dalšího; I90):

| levý znak | spojů | švů | vzdálenost | po něm ve spoji | po něm ve švu |
|---|---|---|---|---|---|
| `l` | 2 508 | 4 803 | 0,25 | `ch` 0,28 `o` 0,20 `d` 0,16 `a` 0,12 `sh` 0,12 | `ch` 0,22 `o` 0,19 `sh` 0,12 `d` 0,12 `q` 0,08 |
| `k` | 2 078 | 75 | 0,35 | `ch` 0,46 `o` 0,36 `sh` 0,10 | `ch` 0,29 `o` 0,21 `sh` 0,17 |
| `ch` | 2 052 | 21 | 0,66 | `d` 0,36 `a` 0,22 `k` 0,19 | `o` 0,29 `y` 0,19 `k` 0,19 |
| `sh` | 1 427 | 30 | 0,63 | `o` 0,65 `y` 0,18 | `o` 0,27 `k` 0,13 `d` 0,13 |
| `y` | 1 164 | 12 145 | 0,64 | `k` 0,54 `ch` 0,19 `sh` 0,08 `p` 0,07 | `q` 0,28 `o` 0,18 `ch` 0,13 `d` 0,09 |
| `r` | 463 | 4 713 | 0,56 | `y` 0,44 `ch` 0,25 | `o` 0,26 `ch` 0,21 `a` 0,18 |

Celkem 0,548 (dvojice uvnitř položek proti švu 0,671); nula 1 0,571 (1 z 20 tak blízko), nula 2 0,731 (0 z 20), nula 3 0,623 (0 z 20). Spoje nakresleného kola mají švu blíž než spoje falešných kol, ale celkově jsou od švu daleko; jako šev vypadá jen spoj po `l` (a po `k`, který ale skoro nekončí slovo). Po `y` je spoj opak švu: uvnitř slova vysoký znak (`ykeody`), přes mezeru `q` a `o` (I347).

**2. Mezera za dokončenou položkou** (`joints_ends_run.txt`; přesnost / úplnost / slov celých):

| pravidlo | nakreslené kolo | nula 3 (20 kol ze slov), aspoň tak vysoko | nula 2 (3 kola) |
|---|---|---|---|
| na každé hranici kusů | 0,402 / 0,907 / 0,180 | 0,444 / 0,911; 20 a 10 z 20 | 0,24 až 0,30 / 0,71 až 0,80 |
| za dokončenou položkou | 0,739 / 0,879 / 0,617 | 0,720 (0,630 až 0,813) / 0,859 (0,808 až 0,942); 5 a 8 z 20 | 0,15 až 0,31 / 0,26 až 0,36 |
| za dokončenou položkou i za značkou | 0,634 / 0,881 / 0,526 | – | 0,15 až 0,31 / 0,26 až 0,36 |
| pravidlo dvojic (naučené, pro srovnání) | 0,845 / 0,867 / 0,683 | | |

Bez učení dá „mezera za dokončenou položkou“ skoro tolik co naučené pravidlo dvojic, ale stejně tolik dá kolo složené z náhodných slov knihy: výhrada kacířky platí, je to tím, že položky jsou slova, ne nakreslenou geometrií. Přidat mezeru i za značku přesnost zhorší (0,634).

Za `l al r s ar` (16 926 míst; podíl s mezerou za ním):

| znak | kus o jednom znaku | konec delšího kusu | uvnitř kusu |
|---|---|---|---|
| `l` | 0,285 (1 452) | 0,652 (4 029) | 0,256 (1 043) |
| `al` | 0,613 (160) | 0,701 (1 878) | 0,301 (272) |
| `r` | 0,555 (668) | 0,827 (2 371) | 0,510 (418) |
| `ar` | 0,842 (303) | 0,872 (1 563) | 0,727 (755) |
| `s` | 0,304 (583) | 0,777 (570) | 0,333 (861) |

Směr sedí (za koncem delšího kusu je mezera častěji než za samotnou značkou), ale na odložených stránkách to nese málo: znak 0,905 bitu, se znakem za ním 0,798, s druhem kusu navíc 0,748; druh kusu z falešného kola dá 0,728 až 0,786 (nula 2) a 0,741 až 0,775 (nula 3). Zbytková nejistota za `l r s` po druhu kusu nepadá víc, než padne po libovolném rozsekání. Kacířčina čísla (1 576 míst, 0,995 a 0,700 bitu) jsem nenašla zapsaná; tady je to celý text a jiná čísla, směr stejný.

**3. Ukázka f66r ř. 5 až 7** (`joints_show_run.txt`; jeho čtení; `|` hranice kusů s mezerou, `.` bez mezery, `_` mezera uvnitř kusu; `+` pravidlo dvojic mezeru přidá, `-` vynechá; lavice `cth` jako `t`):

```
f66r.54  qok.eeody|qok.eody|qok.eody|qokar|sheky|qok.eeody|oke.dy|k.odar.y
                                                             -      +
f66r.55  y.k.eeody|ch.oe.keey|ok.eody|ch.ek.eody|q.okeey|dy.ky|ch.t.o_r.ot.aiin
                                                                - +
f66r.56  dsh.eol|ok.aiin|sh.eo.daiin
```

Kusy a jejich položky: `qok` (`qokar`), `eeody` / `eody` (konec `oteeody`), `oke` (`okey`), `dy` (konec `dshdy`), `odar` (konec `teodar`), `keey` (konec `okeey`), `eol` (konec `lkeeol`). Každá mezera řádků 54 a 56 stojí na hranici kusů; spoje bez mezery jsou `qok.eeody` (začátek `qokar` + konec `oteeody`, I290), `oke.dy`, `k.odar.y`. Jediná mezera uvnitř kusu je `chcthor otaiin`: `or` je položka `tchor`, písař píše mezeru mezi `o` a `r`. Pravidlo dvojic chybuje u `okedy kodary` (vynechá, `y|k`), `kodar y` (přidá) a `chcthor otaiin`.

**4. Kontrola** (`joints_plant_run.txt`): zasazený text z kusů s mezerou za dokončenou položkou dá pravidlem dvojic 0,915 / 0,914 / 0,805 slov celých (okno 0,944 / 0,935), rukopis 0,845 / 0,867 / 0,683, latina 0,792 / 0,346. Nejvíc chyb zasazeného textu: falešná `r|o`, `r|a`, `y|t`, `y|d`, vynechaná `l|k`, `o|l`, `o|t`, `o|r`, `o|k`; rukopis falešná `l|ch`, `r|a`, `l|o`, `l|d`, `r|o`, `y|t`, `l|sh`, vynechaná `y|k`, `l|k`, `s|a`. Společné `r|o`, `r|a`, `y|t`, `l|k`; zasazený text nemá rukopisné `l|ch`, `l|o`, `l|d`, `l|sh` (tam klade mezeru vždy, protože `…l` dokončí položku) ani `y|k`.

**Anomálie a nová hypotéza.** Model „mezera za dokončenou položkou“ vysvětlí rukopis až na dvě místa, a ta jsou opačná: (a) za `l`, které končí položku (`okal`, `ofol`, `dal`), rukopis mezeru v 35 až 40 % nenapíše, a co po něm následuje, má tabulku švu (vzdálenost 0,25): `olchedy`, `dalchedy`, `qokalchedy` jsou dvě slova napsaná bez mezery, spoj po `l` je nezapsaná mezera; (b) `y` před vysokým znakem (`ykeody`) je naopak spoj, který švem není (0,64; `k` místo `q`/`o`): `y` vpředu stojí na místě předpony `o`/`qo`, je to začátek slova, ne konec předchozího. Hypotéza k měření: rozříznout rukopis na spojích po `l` a ověřit, že obě půlky jsou slova knihy tak často jako slova sama (a po `y` ne); a zasazený text, který za `…l` mezeru vynechá s podílem rukopisu, musí dostat tvar selhání `l|ch`, `l|o`, `l|d`.

**5. Slovo s `l` uprostřed: dvě slova bez mezery?** (sonda `l_joints.py`; slovo knihy = typ psaný jako slovo aspoň dvakrát, 2 153 z 6 861 typů)

Řez na prvním spoji daného druhu (`l_cut_run.txt`; podíl řezů, kde jsou obě půlky slova knihy):

| za | řezů | obě půlky slova | (a) totéž slovo řezané jinde | (c) dvě slova stránky slepená, řezaná stejně |
|---|---|---|---|---|
| `al` | 503 | 0,877 | 0,398 | 0,764 |
| `ol` | 1 104 | 0,899 | 0,355 | 0,801 |
| `l` (jiné) | 876 | 0,892 | 0,272 | 0,646 |
| `ar` | 164 | 0,738 | 0,402 | 0,758 |
| `r` | 295 | 0,807 | 0,235 | 0,741 |
| `s` | 282 | 0,571 | 0,090 | 0,643 |
| `y` | 1 155 | 0,840 | 0,224 | 0,745 |

Po `l` se slovo na spoji rozpadne na dvě slova knihy v 0,88 až 0,90, víc než totéž slovo řezané jinde (0,27 až 0,40) a víc než opravdu slepená dvě slova téže stránky (0,65 až 0,80). Moje předpověď „po `y` ne“ padla: po `y` je to 0,84, takže samotný rozpad na dvě slova `l` od `y` neodliší (slova rukopisu jsou skladebná, spoj leží na hranici kusů obecně). Nejčastější: `lchedy` = `l` + `chedy` 116, `lchey` = `l` + `chey` 49, `olaiin` = `ol` + `aiin` 43, `lshedy` 40, `lor` 38, `lol` 37, `olchedy` = `ol` + `chedy` 36, `olor` 27, `oldy` 27, `olchey` 25, `ldy` 24, `olshedy` 22, `lo` 20, `lchdy` 18, `daldy` = `dal` + `dy` 17, `lshey` 16, `olol` 15, `olshey` 13, `laiin` 13, `lcheey` 13. Po `al`, `ol`, `l` se tak rozpadne 958 typů (2 214 slov): jako samostatné typy by zmizely, 6 861 → 5 903 typů (−14 %); slov by přibylo 2 214 (+6 %). Po `r` 144 typů, po `ar` 64, po `s` 86, po `y` 374.

Slepeno proti vedle sebe (`l_apart_run.txt`; 957 párů slov knihy, jejichž slepený tvar po `l` kniha píše): slepeno 2 190, vedle sebe s mezerou 771 (0,740 slepeno). Podle místa v řádku: první slovo 0,760, uprostřed 0,701, poslední slovo 0,848. Podle ruky: 1 0,644, 2 0,715, 3 0,820, 5 0,831; jazyk A 0,691, B 0,755. Páry: `l chedy` 116 : 11, `ol chedy` 36 : 22, `ol shedy` 22 : 24, `qol chedy` 11 : 15, `ol cheey` 11 : 11, `chol daiin` 3 : 33. Každá mezera po znaku na dvojici, kterou text píše uvnitř slova i přes mezeru, podíl bez mezery po pětinách řádku (podle znaků):

| po | 1. | 2. | 3. | 4. | 5. pětina |
|---|---|---|---|---|---|
| `l` | 0,446 | 0,380 | 0,386 | 0,416 | 0,632 |
| `r` | 0,185 | 0,134 | 0,177 | 0,188 | 0,424 |
| `y` | 0,310 | 0,077 | 0,088 | 0,083 | 0,128 |
| všechny | 0,806 | 0,742 | 0,744 | 0,745 | 0,792 |

Slévání po `l` a `r` přibývá ke konci řádku (0,38 až 0,42 uprostřed, 0,63 v poslední pětině; po `r` 0,13 až 0,19 → 0,42) a liší se po rukách: to je písařovo místo a zvyk, ne postup. Uprostřed řádku ale `l` mezeru vynechá i tak ve 38 až 42 %. Po `y` je slepení na začátku řádku (0,31, `y` jako předpona prvního slova) a jinde nízké.

Zasazený text (`l_plant_run.txt`): kusy s mezerou za dokončenou položkou, za položkou končící na `l` mezera vynechaná v podílu rukopisu (0,348 z 4 029 míst za `l`, které končí delší kus): pravidlo dvojic 0,859 / 0,906 / 0,751 (bez vynechání 0,925 / 0,900 / 0,791; rukopis 0,845 / 0,867 / 0,683) a nejčastější chyby falešná `l|ch` 503, `l|o` 445, `l|d` 332, `l|sh` 266 jako v rukopisu (709, 496, 408, 292). Tvar selhání po `l` tím je vysvětlený; zůstává vynechaná mezera `y|k` (rukopis 568, zasazený text žádná), tj. `y` na konci slova před slovem začínajícím `k`.

**Verdikt 5.** Slovo s `l` uprostřed jsou dvě slova bez mezery: platí (rozpad na dvě slova knihy 0,88 až 0,90, tabulka po `l` jako šev 0,25, týž pár psaný i s mezerou, slévání přibývá ke konci řádku a liší se rukou, zasazený text s vynecháním dá tvar selhání rukopisu). Rozpad na dvě slova sám `l` od `y` neodliší, rozhoduje šev a místo v řádku. Pro počet slov: o 2 214 slov víc a o 958 typů (14 %) míň; jednotka opisu je kus kola a mezera za `l` je písařova (nepovinná), ne krok postupu.

**6. `y` před vysokým znakem: koncové `y` předchozího slova přeskočené přes mezeru?** (sonda `y_joints.py`; vysoké znaky `k t p f ch sh`, lavice jako holý vysoký znak; vynechaná mezera `y|k` 568 míst, `okedy kodary` na f66r ř. 5)

(1) Slova na vysoký znak po slově na `-y` (`y_rests_run.txt`; 3 464) jsou hlavně `ch`/`sh` slova (`chedy` 0,040, `chol` 0,027, `shedy` 0,027, `chey` 0,022), zbytky slov na `y` + vysoký znak bez `y` (1 312) jsou slova na šibenici (`keey` 0,040, `kaiin` 0,035, `taiin` 0,030, `kar` 0,024, `keedy` 0,022, `teedy` 0,021). Vzdálenost obou rozdělení 0,607 (slova na vysoký znak po jiném konci proti zbytkům 0,691, po `-y` proti po jiném konci 0,383): slovo na `k…` po `-y` NENÍ totéž co `ykeody` bez `y`.

(2) Odříznutý první znak (`y_rests_run.txt`): zbytek je slovo knihy po `y` v 0,832, po `o` 0,834, `l` 0,897, `ch` 0,909, `d` 0,897; `y` tím zvláštní není. Zbytky po `y` jsou nejblíž zbytkům po `o` (vzdálenost 0,419; po `l` 0,593, `ch` 0,684, `d` 0,802, `t` 0,862): `ykeey`, `ykaiin`, `ytaiin`, `ykar` jsou `okeey`, `okaiin`, `otaiin`, `okar` s `y` místo `o`. Konec předchozího slova × začátek dalšího:

| další slovo | slov | předchozí končí na `y` / `n` / `r` / `l` | předchozí + `y` je častější slovo |
|---|---|---|---|
| `y` + vysoký znak | 757 | 0,357 / 0,229 / 0,185 / 0,106 | 0,034 |
| holý vysoký znak | 10 699 | 0,324 / 0,203 / 0,168 / 0,209 | 0,017 |
| jiné | 18 267 | 0,460 / 0,145 / 0,152 / 0,136 | 0,019 |

Před slovem na `y` + vysoký znak předchozí slovo `y` neztrácí (končí na `y` v 0,357, víc než před holým vysokým znakem) a „chybějící `y`“ je tam vzácné (0,034).

(3) Řádky (`y_lines_run.txt`; 4 035 řádků): první slovo řádku začíná `y` v 0,145 (na `y` + vysoký znak 0,116), slovo uvnitř řádku v 0,036, tedy čtyřikrát častěji na začátku. Poslední slovo řádku končí na `-y` v 0,391, slovo uvnitř 0,423. Před řádkem, který začíná `y`, končí předchozí řádek na `-y` v 0,361, před ostatními v 0,392: rozdíl 0,03, žádné přetečení `y` přes konec řádku.

(4) Kontrola (`y_plant_run.txt`): zasazený text z kusů (mezera za dokončenou položkou, za `…l` vynechaná v 0,348), v němž koncové `y` přeskočí na další slovo na vysoký znak s podílem rukopisu (0,179 = slova na `y` + vysoký znak mezi všemi setkáními `-y` · vysoký znak). Tabulka (2) se pak otočí: předchozí slovo před `y` + vysoký znak končí na `d` v 0,393 a `e` v 0,173, na `y` jen 0,072, a „předchozí + `y` je častější slovo“ 0,538 (bez přeskoku 0,032; rukopis 0,034). Míra přeskok pozná; rukopis ho nemá. Vynechanou mezeru `y|k` zasazený text nedá ani s přeskokem (0; `y|t` 419, rukopis `y|k` 568, `y|t` 244), tvar selhání `y|k` tím vysvětlený není.

**Verdikt 6.** `y` před vysokým znakem není koncové `y` předchozího slova přeskočené přes mezeru ani přes konec řádku: ne (kontrola prošla: přeskok by tabulku konců otočil na 0,538 „chybějících `y`“, rukopis má 0,034 jako ostatní slova). `y` vpředu je začátek slova na místě `o` (zbytky po `y` nejblíž zbytkům po `o`, 0,419; I347); vynechaná mezera `y|k` je tedy hranice dvou slov `-y` · `k…`, kterou pravidlo dvojic splete s častým `yk` na začátku slova, ne nezapsaný spoj. Nová hypotéza: `y` a `o` (a `qo`) na začátku slova jsou jedna pozice s volbou, kterou určuje něco mimo slovo (místo v řádku: `y` na začátku řádku čtyřikrát častěji).

**Meze.** Jedno rozsekání (nejméně kusů, pak nejdelší, `windows.fewest` přes celý proud) ze všech možných; „dokončená položka“ = kus, který je koncem nějaké položky o dvou a víc znacích kdekoli na kole, ne nutně té, ze které ho písař vzal. Rodina `a` po písmenech, `al` / `ar` rozlišené podle `a` před `l` / `r`. Vzdálenost tabulek je popis; nula 1 dělí od skutečnosti jen 0,023. Zasazený text bere kusy a jejich pořadí z rukopisu (řetěz dvojic), takže dědí jeho tvar; je to kontrola míry, ne model písaře. Bez kanonu: znaky `joints.signs_of`, ne jednotky `box.sources`, aby se dalo měřit proti I344 a `windows`.

**Soubory.** `joints_pairs_run.txt` (1), `joints_ends_run.txt` (2), `joints_show_run.txt` (3), `joints_plant_run.txt` (4), `joints_matched_run.txt` (kolo `matched`), `l_cut_run.txt`, `l_apart_run.txt`, `l_plant_run.txt` (5), `y_rests_run.txt`, `y_lines_run.txt`, `y_plant_run.txt` (6); sondy `workbench/b0/2026-11-24_zdi/joint_spaces.py`, `l_joints.py` a `y_joints.py`, pouštěné z `data/`.
