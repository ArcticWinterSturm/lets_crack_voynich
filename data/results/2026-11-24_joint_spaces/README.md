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
fakta = []
soubory = ["joints_pairs_run.txt", "joints_ends_run.txt", "joints_show_run.txt", "joints_plant_run.txt", "joints_matched_run.txt"]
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

**Meze.** Jedno rozsekání (nejméně kusů, pak nejdelší, `windows.fewest` přes celý proud) ze všech možných; „dokončená položka“ = kus, který je koncem nějaké položky o dvou a víc znacích kdekoli na kole, ne nutně té, ze které ho písař vzal. Rodina `a` po písmenech, `al` / `ar` rozlišené podle `a` před `l` / `r`. Vzdálenost tabulek je popis; nula 1 dělí od skutečnosti jen 0,023. Zasazený text bere kusy a jejich pořadí z rukopisu (řetěz dvojic), takže dědí jeho tvar; je to kontrola míry, ne model písaře. Bez kanonu: znaky `joints.signs_of`, ne jednotky `box.sources`, aby se dalo měřit proti I344 a `windows`.

**Soubory.** `joints_pairs_run.txt` (1), `joints_ends_run.txt` (2), `joints_show_run.txt` (3), `joints_plant_run.txt` (4), `joints_matched_run.txt` (kolo `matched`); sonda `workbench/b0/2026-11-24_zdi/joint_spaces.py`, pouštěná z `data/`.
