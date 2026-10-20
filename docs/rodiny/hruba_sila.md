# Hrubá síla po programech

## Myšlenka

Každý program kola (písmeno na kruhu 1 až 4, nejvýš dva kroky po kole, opis kusu položky, případně dvě cesty sloučené) je celý šifrovací stroj. Pro každý se hledá klíč a otočení, pod kterými se rukopis čte jako jazyk; pravý program by měl vyčnívat a jeho klíč přečíst stránky. Rodina luští, neměří tvar.

Má dva stupně. **Stupeň 1** (`lamac_hruba.py`) krátce žíhá každý program a řadí je. **Stupeň 2** (`lamac_hruba_read.py`) čte vítěze naplno a vypisuje přečtené stránky pod řádky rukopisu.

## Jak

- **Čtení rukopisu podle kanonu** ([abeceda](../../remotefox/remotefox_abeceda.md)), převodem ze sdílené knihovny (`canon_alphabet.unit_readings`, abeceda jednotek): slovo se skládá z kroků kola; `ee` jsou dvě `e`; znak vepsaný do lavice je `e` + znak + `e` ve všech třech pořadích (`tee`, `ete`, `eet`); lavice s `s`, `r` nebo `d` má devět čtení; rodina `a` (`aiin`, `ain`, `ar`, `al`, `am`, `air`) je jedna jednotka; holé `c` je `e`, před holým vysokým znakem i načatá lavice s ním (I111); `k` a `t` zvlášť vždy, `p` a `f` zvlášť, sloučené jen parametrem (`--merge-pf`). Všechna čtení slova jsou alternativy: slovo bere to, které kusy programu složí (nejméně nepokrytých znaků, pak nejméně kusů). Kusy, které program píše, jdou týmž převodem.
- **Programy:** 384 564 programů dává 111 859 různých tabulek; program, jehož kusy kryjí méně než 40 % textu, se nežíhá.
- **Skóre (s2):** bity na kus podle trigramů jazyka. Limit písmen na znak se hlídá (písmen na buňku klíče je nejvýš tolik, kolik dovoluje volba homofonů), kus, který program v daném otočení nenapíše, se zahodí a nenese vlastní písmeno. Buňka klíče je znak, ne položka: čtyři kopie téhož místa řady jsou jedna buňka, `p`/`f` na místě 9 jedna, jednoznakové značky téhož znaku na prstencích 1, 3 a 4 sdílejí buňku. Homofony jsou volba: `--cap 1` jedno písmeno na buňku, `--cap 2` až dvě; jméno úlohy nese `cap1` nebo `cap2`. **s2 je na částečnou šifru slepé** (I140): zahozený kus stojí skoro tolik co pokrytý, takže program, který v otočení píše méně než ~0,32 kusů, prohraje s tabulkou i s pravým klíčem.
- **Skóre (s3, od 20. 10.):** zisk na napsaný kus, písmena na kus, který program v otočení napíše, proti nule s týmiž kusy přeskupenými (pokrytí se vyruší); `--null-text shuffled` (tag `nsh`) odečte zisk téhož programu na textu se slovy zamíchanými přes řádky a řadí podle rozdílu (diff); vzorek 18 stránek (`s18`).
- **Otočení kola** (pravidlo se žíhá jen svým posunem, ne po stránkách):
  - jednou na stránku: posun, pod kterým program napíše nejvíc kusů stránky, a pořadí řádku (výchozí);
  - indikátor + krok po kusu (`--turns indicator --step K`, písař bez počítače, Alberti): první jednotka řádku je indikátor, otočení je její místo v řadě prstence 2 a po každém kusu (slovu rukopisu) se kolo otočí o pevné `K`; `--direction -1` počítá řadu na druhou stranu; řádek, jehož první jednotka není znak řady, se přeskočí;
  - otočení z posledního znaku předchozího slova (`--turns prevword --step K`): šev kolo vytváří, takže stav slova je místo posledního znaku slova před ním plus `K`.
- **Stupeň 1:** každý program krátké žíhání (20 000 tahů) klíče položka → písmeno, 9 jazyků (latina, stará čeština, střední horní němčina, středověká italština, střední francouzština, raná nová horní němčina, okcitánština, kastilština, střední angličtina), 20 střípků na jazyk. Pořadí podle menšího ze dvou zisků: nad nulou a nad čtením bez kola (jeden pevný klíč).
- **Výběr pro stupeň 2:** napřed se vyřadí programy, u kterých na otočení nezáleží (kolo, které se netočí, je pevná tabulka), pak se řadí podle zisku nad čtením bez kola, ne nad zamíchaným kolem.
- **Stupeň 2:** vítěz dostane plné žíhání (klíč a otočení) a výstupem jsou přečtené stránky.
- **Nula:** tentýž program na kole, kde jsou texty každého prstence zamíchané mezi jeho oblouky.

## Kontrola

Latina zašifrovaná zasazeným programem `k3 prev whole + next next proj_above` (každé písmeno klíče vlastní kus ve všech 17 polohách) a přečtená týmž převodem jako rukopis. Zasazený program síta (`k2 below proj_below`) zpátky přečíst nejde, proto kontrola bere jiný.

- **Stupeň 1, otočení jednou na stránku:** zasazený program první zhruba z 50 žíhaných ve všech 9 jazycích.
- **Stupeň 2, `cap1`:** vrací 16 až 19 z 19 písmen klíče, všech 6 posunů stránek a otevřený text (latina: „in signo leonis esistit etc et cum hoc non fuerit facta modis“); `cap2` vrací 5 až 16 z 19, protože homofony ztratí vzácná písmena (g→t, f→s, h→c).
- **Indikátor + krok po kusu:** kontroly prošly i se 4 % písařských chyb (chybné písmeno v kusu, vynechaný kus, uklouznuté otočení): 102 ze 102 kontrol rank 1 z 46 až 55 programů, zisk nad čtením bez kola +0,51 až +0,85 (jiné programy nejvýš +0,06), 15 až 19 z 19 písmen, posun zobáčku nalezen.
- **Prevword (s2):** kontroly rank 1 (čistý plant).
- **Částečná šifra (20. 10., I140, I141):** plant tvaru rukopisu (`--plant-shape manuscript`), kde podíl F kusů jsou cizí kusy vložené mezi písmena (`--plant-foreign-mode insert`). s2: F 0,7 rank 2 z 48, ve starém tvaru plantu (jedno slovo latinky na slovo, 18,68 glyfu na slovo proti 4,61) při F 0,7 rank 20 z 62 → **s2 neprošla**. s3: F 0,7 rank 1 z 16 (zisk +0,297); s3 `nsh` na 18 stránkách F 0,8 rank 1 z 44 (diff +0,232), F 0,85 rank 1 z 43 (+0,262) → **s3 prošla**.

## Co vyšlo

- **Všechny rodiny se skórem s2 jsou slabé a nic nevylučují (I140):** stránka `cap1` / `cap2`, indikátor `k0` až `k3`, `km1`, `km2` ± `rev`, prevword `k0`, `k1`, `km1` ± `rev`, 20 rodin po 180 střípcích; nejlepší vs single +0,111 až +0,200, nic na +0,40 (`data/hruba_s2_family_best_run.txt`). Odrážky níž jsou data, ne verdikt.
- **s3 na rukopisu:** nula (slova zamíchaná, 6 stránek) 49 programů, zisk −0,038 ± 0,108, max +0,123; rukopis `nsh` s18 na jednom střípku 47 programů, diff medián +0,006, p90 +0,064, max +0,108. Přepočet prevword s3 běží, verdikt žádný. Kandidát = odlehlá hodnota proti rozložení diff vlastní rodiny a opakování na druhé půlce rukopisu; +0,18 samo nestačí (vícenásobné srovnání).
- **Otočení jednou na stránku (s2, slabé):** `cap1` i `cap2`, 9 jazyků; nejlepší zisk nad čtením bez kola +0,125 (`cap2` +0,111), čelo tvoří `k2 proj_below + proj_above`; zasazený program (čistý) +0,59 až +0,96. Stupeň 2 se nespouštěl.
- **Kandidát `k4 opposite proj_above`** (střední francouzština, zisk +0,14 nad čtením bez kola) přečetl druhý stupeň jako kaši (`iii iii iii s`): program má 20 kusů a na otočení nezáleží, je to pevná tabulka, klíč dal kusu `e` písmeno `i` a zbytek zahodil. Z toho plyne výběr pro stupeň 2 výš.
- **Indikátor + krok po kusu (s2, slabé):** kroky −2 až 3, řada na obě strany, 12 rodin po 180 úlohách; nejlepší vs single +0,138 až +0,160 (`k0`), čelo `k2 proj_below + proj_above`.
- **Otočení z posledního znaku předchozího slova (s2, slabé):** kroky −1, 0, +1, řada na obě strany, 6 rodin po 180 úlohách; nejlepší vs single +0,186 až +0,200, čelo `k2 opposite prev proj_above + prev prev proj_below` (program plantu); jeho čtení druhým stupněm dalo vs single −0,004, šum.

## Co z toho plyne pro stroj

Zatím nic: rodiny otočení (stránka, indikátor + krok, předchozí slovo) jsou netestované správným skóre, ne vyvrácené (I140). Tvar „pevná tabulka s pár otočeními“ se jeví jako kaše. Data indikátoru mu nefandí: první jednotka řádku stojí v řadě prstence 2 jen u 71 až 73 % řádků (jinak `q`, `s`, lavice) a zbytek řádku na ní skoro nezávisí (kolem 0,003 bitu proti nule, která drží třídu vysokého znaku). Tohle jsou výsledky tvaru stroje, ne verdikt o kole.

## Meze

- Otočení jen podle jednoho ze tří pravidel; jedna nula na program; programy prvního seznamu (111 859), ne druhého (631 256).
- Stupeň 1 klíč nevrací, jen řadí; klíč čte stupeň 2.
- Kontrola částečné šifry: jeden program, latina; s3 vrací 7 až 12 z 16 písmen klíče při F 0,8 a 0,85.
- Start programu jen z položek startovního prstence (ne zevnitř slova); kolo se otáčí jen mezi kusy.
- Řádek bez indikátoru v řadě se u indikátorové rodiny přeskočí (asi čtvrtina řádků).
- Starý běh nad 3 909 programy (14. a 15. 10., přepis čtený glyf po glyfu, bez kontroly) je stažený (I120).

## Soubory a kódy

- Scripty: `scripts/lamac_hruba.py` (stupeň 1), `scripts/lamac_hruba_read.py` (stupeň 2), `scripts/lamac_hruba_rank.py`, `scripts/lamac_hruba_resplit.py`, převod `scripts/canon_alphabet.py` (`unit_readings`) a `scripts/fingerprints.py` (`readings`, abeceda `units`), `scripts/wheel_programs.py`, žíhání v C `scripts/lamac_native.py`, `scripts/line_initial_units.py` (data indikátoru).
- Výpisy skóre (20. 10.): `data/hruba_s2_controls_run.txt`, `data/hruba_s2_diag_run.txt`, `data/hruba_s3_controls_run.txt`, `data/hruba_s3_manuscript_run.txt`, souhrny `data/hruba_score_summary_run.txt` (`scripts/hruba_score_summary.py`) a `data/hruba_s2_family_best_run.txt` (`scripts/hruba_s2_family_best.py`).
- Výpisy kontroly: `data/hruba_plant_truth_run.txt` (`scripts/hruba_plant_truth.py`), `data/lamac_hruba_plant_canon_m2e4_try_run.txt`, `data/lamac_hruba_plant_canon_m1e6_try_run.txt`, `data/lamac_hruba_plant_strong_try_run.txt`; výpisy úloh `data/lamac_hruba_*_run.txt`.
- Rejstřík rodin úloh: `docs/rodiny/rodiny.toml`; každý tag (`cap1`, `cap2`, `ind_k…`, `prevword_k…`, kontrola) má v něm vlastní řádek.
- FAKTA: I140 (s2 slepé), I141 (s3), I120 (stažené) v [tabulkách měření](../FAKTA.md).
- Zápisy: [skóre s2](../EXPERIMENTY.md#skore-s2-hrube-sily-nevidi-castecnou-sifru-i140), [skóre s3](../EXPERIMENTY.md#skore-s3-proti-zamichanemu-textu-najde-castecnou-sifru-i141), [starý běh](../EXPERIMENTY.md#hruba-sila-pres-postupy-na-kole-cte-nektery-postup-rukopis-lip-nez-zadne-kolo), [audit kontrol](../studie/e_audit_testu_lamacu.md), [studie žíhání v C](../studie/d_bytecode_stroj_kola.md).

Stav: **stupeň 1 běží se skórem s3** (20. 10.): kontrola s částečnou šifrou prošla (I141); rodiny s2 jsou slabé a nic nevylučují (I140); přepočet prevword s3 běží, stránka a indikátor po něm.
