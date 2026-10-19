# Hrubá síla po programech

## Myšlenka

Každý program kola (písmeno na kruhu 1 až 4, nejvýš dva kroky po kole, opis kusu položky, případně dvě cesty sloučené) je celý šifrovací stroj. Pro každý se hledá klíč a otočení, pod kterými se rukopis čte jako jazyk; pravý program by měl vyčnívat a jeho klíč přečíst stránky. Rodina luští, neměří tvar.

## Jak

- **Čtení rukopisu podle kanonu** ([abeceda](../../remotefox/remotefox_abeceda.md)), převodem ze sdílené knihovny (`canon_alphabet.unit_readings`, abeceda jednotek): slovo se skládá z kroků kola; `ee` jsou dvě `e`; znak vepsaný do lavice je `e` + znak + `e` ve všech třech pořadích (`tee`, `ete`, `eet`); lavice s `s`, `r` nebo `d` má devět čtení; rodina `a` (`aiin`, `ain`, `ar`, `al`, `am`, `air`) je jedna jednotka; holé `c` je `e`, před holým vysokým znakem i načatá lavice s ním (I111); `k` a `t` zvlášť vždy, `p` a `f` zvlášť, sloučené jen parametrem (`--merge-pf`). Všechna čtení slova jsou alternativy: slovo bere to, které kusy programu složí (nejméně nepokrytých znaků, pak nejméně kusů). Kusy, které program píše, jdou týmž převodem.
- 384 564 programů dává 111 859 různých tabulek; program, jehož kusy kryjí méně než 40 % textu, se nežíhá.
- **Stupeň 1, seřadit:** každý program krátké žíhání (20 000 tahů) klíče položka → písmeno a otočení kola na stránku a řádek, bity na kus podle trigramů jazyka. Všech 111 859 programů v 9 jazycích (latina, stará čeština, střední horní němčina, středověká italština, střední francouzština, raná nová horní němčina, okcitánština, kastilština, střední angličtina), 20 střípků na jazyk. Pořadí podle menšího ze dvou zisků: nad nulou a nad čtením bez kola (jeden pevný klíč).
- **Stupeň 2, luštit:** vítězové stupně 1 dostanou plné žíhání a výstup jsou přečtené stránky.
- **Nula**: tentýž program na kole, kde jsou texty každého prstence zamíchané mezi jeho oblouky.

## Kontrola

Latina zašifrovaná zasazeným programem `k3 prev whole + next next proj_above` (každé písmeno klíče vlastní kus ve všech 17 polohách, polohy se liší) a přečtená týmž převodem jako rukopis. Zasazený program síta (`k2 below proj_below`) zpátky přečíst nejde (v poloze píše 11 až 18 z 19 písmen na 9 až 13 kusech), proto kontrola bere jiný.

- **Stupeň 1:** zasazený program **první ze 34** žíhaných programů střípku (747 programů), skóre 0,534 proti 0,064 u druhého. Klíč nevrací: 2 z 19 písmen (při 1 000 000 tazích 3 z 19). Stupeň 1 tedy program pozná, klíč ne. Kontrola jde v každém z 9 jazyků s během.
- **Stupeň 2:** na zasazené šifře pravý klíč má 3,182 bitu na kus a je lokální optimum, žíhání ale skončí níž (3,091 při 1 000 000 tazích), protože start dává písmenům víc položek, než dovoluje strop, a kusy, které žádná položka nepíše, jsou volná záměna navíc; se stropem drženým přes značky položek a s takovými kusy zahozenými vrátí hladový výstup ze startu žíhání 19 z 19 písmen, všech 6 posunů stránek a otevřený text. Tahle oprava se přenáší do žíhání, aby pravý klíč byl jeho optimem.

## Co vyšlo

Zatím nic: stupeň 1 běží, výsledek bude pořadí programů pro stupeň 2. Starý běh nad 3 909 programy (14. a 15. 10., přepis čtený glyf po glyfu, bez kontroly) je stažený (I120).

## Co z toho plyne pro stroj

Zatím nic.

## Meze

- Stupeň 1 klíč nevrací, jen řadí; žíhání stupně 2 dnes pravý klíč přeskočí (oprava se dělá).
- Otočení jen na stránku a řádek; programy prvního seznamu (111 859), ne druhého (631 256); jedna nula na program.

## Soubory a kódy

- Scripty: `scripts/lamac_hruba.py`, `scripts/lamac_hruba_rank.py`, převod `scripts/canon_alphabet.py` (`unit_readings`) a `scripts/fingerprints.py` (`readings`, abeceda `units`), `scripts/wheel_programs.py`, žíhání v C `scripts/lamac_native.py`.
- Výpisy kontroly: `data/hruba_plant_truth_run.txt` (`scripts/hruba_plant_truth.py`, proč žíhání bije pravý klíč), `data/lamac_hruba_plant_canon_m2e4_try_run.txt`, `data/lamac_hruba_plant_canon_m1e6_try_run.txt`, `data/lamac_hruba_plant_strong_try_run.txt`; zasazený program síta `data/lamac_hruba_plant_m2e4_try_run.txt`, `data/lamac_hruba_plant_m1e6_try_run.txt`.
- FAKTA: I120 (stažené) v [tabulkách měření](../FAKTA.md).
- Zápisy: [starý běh](../EXPERIMENTY.md#hruba-sila-pres-postupy-na-kole-cte-nektery-postup-rukopis-lip-nez-zadne-kolo), [audit kontrol](../studie/e_audit_testu_lamacu.md), [studie žíhání v C](../studie/d_bytecode_stroj_kola.md).

Stav: **stupeň 1 běží** (20. 10.); stupeň 2 se připravuje (oprava žíhání: strop přes značky položek, kusy mimo položky zahodit).
