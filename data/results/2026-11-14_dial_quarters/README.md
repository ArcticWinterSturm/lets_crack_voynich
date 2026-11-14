# 2026-11-14 dial_quarters

```toml
jmeno = "dial_quarters"
datum = 2026-11-14
co = "Lavice jako příznak v rodině dvou otočných disků z 13. 11. (kolo `12|3|4`, písmeno staví značku svého disku na znak řady, značka řeže kus): mění se na lavici čtvrtina řady, ve které značka stojí, nebo disk, kterým slovo začíná?"
otazka = "Píše postup víc slov, když se jeho stav mění právě na lavicích, než když se mění na stejném počtu vylosovaných slov?"
mira = "Na slovo tabulka stavů, ve kterých ho postup napíše. Stav čtvrtiny: čtvrtina řady značky disku 3 a disku 4 (4 × 4), obě značky v ní zůstanou. Změna čtená dvakrát: `next` (jedno pravidlo pro všechny stránky: která značka jde o čtvrtinu dál a kterým směrem; začátek po stránce; slovo na změně před ní nebo po ní) a `set` (na změně se čtvrtiny nastaví znovu, kamkoli; úsek mezi změnami v nejlepších čtvrtinách). Stav disku (`--state first`): disk, kterým slovo začíná, čtvrtiny volné; změna ho přehodí. Počítají se napsaná slova, i slova s lavicí (lavice čtená jako příznak, vysoký znak v ní jako znak řady)."
nula = "Stejný počet změn na stránku na vylosovaných slovech (200 losů). Vedle: žádná změna, změna na každém odstavci, na každém řádku, strop (stav volný u každého slova). Výběr přes postupy: medián z přes postupy pro každý los čtený jako text."
kontrola = "tests/analysis/test_dial_quarters.py; zasazený text ne"
skript = "scripts/analysis/kolo/dial_quarters.py"
commit = "viz git log"
verdikt = "slabé ne: lavice jako místa změny čtvrtiny ani disku nepíšou víc slov než stejný počet změn kdekoli; bez zasazeného textu, platí pro rodinu dvou disků z 13. 11. a 1 159 jejích postupů"
vysledek = "Čtvrtina o jednu dál na lavici: medián z −0,38, 47 z 200 losů čtených jako text stejně nebo hůř; z ≥ 2 mají 2 postupy z 1 159 (los 6). Čtvrtiny nastavené znovu na lavici: medián z −1,34, jen 4 z 200 losů stejně nízko; shluknutí lavic vysvětlí asi třetinu, zbytek je otevřená anomálie. Disk přehozený na lavici: medián z +1,41, 20 z 200 losů stejně nebo líp; vysvětlí to rozmístění lavic (ve většinovém stavu 65,6 % slov proti 61,1 % u losů). Vynucený krok o čtvrtinu (`next`) napíše míň slov než žádná změna, na lavicích i na vylosovaných slovech; při nastavení znovu (`set`) změny volnost přidávají a píšou víc než žádná změna."
fakta = ["I322"]
soubory = ["dial_quarters_seeds_run.txt", "dial_quarters_seeds_part0_run.txt", "dial_quarters_seeds_part1_run.txt", "dial_quarters_seeds_part0.json", "dial_quarters_seeds_part1.json", "dial_quarters_seeds_placing_run.txt", "dial_quarters_first_run.txt", "dial_quarters_first.json", "dial_quarters_first_placing_run.txt", "dial_quarters_keys_run.txt"]
data_v_gitu = true
vyplneno = "ručně (zápis, 14. 11. 2026)"
```

**Otázka.** RemoteFox 14. 11. 2026 (chat agentky kola): „porad ignoujes cth a dalsi lavice; ty ti neco rikaj. nastaveni, jiny disk nez normalne, dalsi kvadrant, neco takovyho. chce to evalnout a pocitat s tim“; „pokud by se to dalo zkusit dopredne, nebo bruteforcovat, tak jsem pro, ale chci se nekam dostat“. Běhy z 13. 11. (`2026-11-13_dial_sieve`) počítaly jen přes slova bez lavice a lavice jen uvolnila polohu; písmeno smělo stát na kterékoli ze čtyř kopií svého znaku, a proto mělo slovo desítky čtení. Tady je čtvrtina stav, který drží od slova ke slovu a mění se jen tam, kde to text řekne: na lavici. Čtenář, který stav drží, ví, o kterou kopii jde.

**Co už stálo.** Lavice jako příznak se měřila 1. 11. nad nakresleným kolem a obálkou (`scripts/analysis/kolo/bench_flag.py`, `data/results/2026-11-01_bench_flag/`): I251 (u lavice kolo neskočí; „další kvadrant“ ani „přenastavení“ ne, „jiný kruh“ a „cleartext“ otevřené), I252 (lavice přerušuje běh jednotek), dřív I215, I217, I241. Celá kniha v ZL a čtení `ch` = `ee`. Tady je totéž zkoušeno dopředu s otočnými disky, na jeho čtyřech stránkách a v dnešním čtení.

**Verdikt: slabé ne.** Ani jedno ze tří čtení lavice nepíše na lavicích víc slov než na vylosovaných místech. Zasazený text zkouška nemá, takže neříká, že by pravý příznak viděla; a platí jen pro tuhle rodinu postupů, která 13. 11. sama neprošla (I314 až I320).

**Čísla** (1 159 postupů = semínka z 13. 11., slov ≥ 0,5 a rozeznatelných písmen ≥ 0,7; 1 135 slov, 53 lavic: f66r 18, f58r 11, f49v 10, f85r1 14; 200 losů). „Los“ = první los čtený, jako by byl text, proti ostatním.

Stav čtvrtiny (`dial_quarters_seeds_run.txt`):

| změna | z ≥ 1 | z ≥ 2 | z ≤ −1 | z ≤ −2 | z ≤ −3 | medián z | losů čtených jako text s mediánem stejným nebo nižším |
|---|---|---|---|---|---|---|---|
| `next`, lavice | 77 | 2 | 243 | 9 | 0 | −0,38 | 47 z 200 |
| `next`, los | 105 | 6 | 143 | 10 | 0 | −0,13 | |
| `set`, lavice | 4 | 0 | 795 | 229 | 16 | −1,34 | 4 z 200 |
| `set`, los | 313 | 11 | 14 | 0 | 0 | +0,57 | |

Stav disku (`dial_quarters_first_run.txt`): přehození na lavici (`next`) medián z +1,41, z ≥ 1 má 1 151 postupů, z ≥ 2 žádný; 180 z 200 losů čtených jako text má medián stejný nebo nižší, 20 stejný nebo vyšší. `set` medián +0,83, 56 z 200 losů stejně nebo líp.

**Odkud jsou posuny** (`dial_quarters.py placing`, `dial_quarters_seeds_placing_run.txt`, `dial_quarters_first_placing_run.txt`). Jedno rozmístění změn hýbe všemi postupy naráz, proto se medián lavic čte proti mediánům losů, ne proti nule.

- `set` u čtvrtin: lavice se shlukují (nerovnost úseků 0,154 proti 0,131 u losů, jen 19 z 200 losů aspoň tak nerovných; I251 má totéž z knihy) a nerovné úseky napíšou míň (korelace nerovnosti s mediánem z losu −0,41). Los rozmístěný jako lavice by měl medián −0,39; lavice mají −1,34. Zbytek je otevřená anomálie: úseky mezi lavicemi drží jednu čtvrtinu hůř než úseky mezi vylosovanými místy.
- `next` u disku: při přehazování zůstane s lavicemi ve většinovém stavu stránky 65,6 % slov, u losů 61,1 % (23 z 200 aspoň tolik); korelace s mediánem z losu +0,68. Los rozmístěný jako lavice by měl +0,86; lavice mají +1,41, rozdíl je v šumu. Samo slovo s lavicí to nenese: jen od opačného disku se píše 5,8 % slov s lavicí, 5,2 % slov s holým vysokým znakem, 5,6 % všech slov (145 postupů).

**Na postupech** (`dial_quarters_keys_run.txt`, 200 losů; strop = stav volný u každého slova, „bez změny“ = jedna dvojice čtvrtin na stránku):

| postup | strop | bez změny | `next` lavice | `next` losy | `set` lavice | `set` losy | `set` na každém řádku |
|---|---|---|---|---|---|---|---|
| program z ř. 5 `5.3.19.86` | 327 | 128 | 101 | 110,9 ± 4,0 | 164 | 166,3 ± 3,3 | 209 |
| `15.4.183.66` | 460 | 189 | 181 | 181,9 ± 4,0 | 236 | 243,9 ± 4,3 | 307 |
| po růstu `1.4.110.35+60` | 722 | 437 | 385 | 391,1 ± 7,2 | 471 | 480,1 ± 4,6 | 546 |
| po jednom znaku `5.4.9.65` | 951 | 792 | 690 | 701,6 ± 8,8 | 826 | 818,2 ± 3,7 | 864 |

Držet čtvrtinu vůbec stojí většinu slov: program z ř. 5 napíše s volnou čtvrtinou 327 slov z 1 135, s jednou dvojicí čtvrtin na stránku 128. Vynucený krok o čtvrtinu na lavici (`next`) napíše míň než žádná změna (101 proti 128); totéž dělá krok na vylosovaných místech (110,9). Při nastavení znovu (`set`) je to obráceně, změna volnost přidává: 164 na lavicích a 166,3 na vylosovaných místech proti 128 bez změny.

**Meze.** Zasazený text ne: nevím, jak silný příznak by zkouška viděla. Rodina dvou disků s jedním až dvěma noži na disk; semínka vybraná při volné čtvrtině. Lavice čtená jako příznak s vysokým znakem jako znakem řady je volba agentky kola (`--bench drop`, lavice bez vysokého znaku, nepuštěno). Třetí význam, „nastavení“ na znak, který je v lavici, zkoušený není: podle výpisu lavic (`2026-11-14_paragraph_start`) zbytek slova nezávisí na tom, je-li v lavici `k`, nebo `t`. Stav „čtvrtina i disk naráz“ nezkoušen. Uložené řádky (`*.json`, 4 MB) jsou vstup pro `summary` a `placing`.

**Příkazy** (z `data/`, `D=results/2026-11-14_dial_quarters`): `PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../scripts/analysis/kolo/dial_quarters.py run --seeds ../scripts/dial_sweep_seeds.json --part 0 --parts 2 --out $D/dial_quarters_seeds_part0.json > $D/dial_quarters_seeds_part0_run.txt` (a `--part 1`); `… dial_quarters.py summary $D/dial_quarters_seeds_part0.json $D/dial_quarters_seeds_part1.json > $D/dial_quarters_seeds_run.txt`; `… dial_quarters.py placing $D/dial_quarters_seeds_part0.json $D/dial_quarters_seeds_part1.json > $D/dial_quarters_seeds_placing_run.txt`; `… dial_quarters.py run --state first --seeds ../scripts/dial_sweep_seeds.json --out $D/dial_quarters_first.json > $D/dial_quarters_first_run.txt`; `… dial_quarters.py placing $D/dial_quarters_first.json > $D/dial_quarters_first_placing_run.txt`; `… dial_quarters.py run --keys 5.3.19.86,15.4.183.66,1.4.110.35+60,5.4.9.65 > $D/dial_quarters_keys_run.txt`.
