# Kolo f57v: inverze substitucí a kolo jako tabulka švu

Výstup `scripts/analysis/kolo/wheel_inversion_seam.py` (výpis `data/results/2026-10-26_wheel_inversion_seam/wheel_inversion_seam_run.txt`). Text: ZL3b-n with RemoteFox's readings of f49v, f66r (corpus.use_reading('remotefox')), stack bucket. Kolo: `f57v_reading.joined` (naše čtení prstenců). Zápis v abecedě kola: lavice `ee`, vysoký znak v lavici a `sh` jako `e`+znak+`e` (u příkladů z knihy `{e[s|r|d]e}` = devět čtení `sh`), rodina `a` jako jedna jednotka, číslované znaky ‹169› až ‹172›.

## 1. Inverze substitucí: co kolo píše a co kniha píše na tom místě

Pro každé místo na kole, kde stojí tvar, který kniha nepíše: slova knihy (všechny lokusy kromě f57v), která se od tvaru liší přesně v jednom znaku (stejné okolí, jiný znak), a slova, kde na tom místě nestojí nic. „Kolikrát“ = výskyty v knize (čtení se dělí váhou). Tvar značky = značka v okolí na prstenci: položka sama (`vs`, `vo`), skupina značek spojená (`v r` → `vr`), značka + slovo za ní, slovo před + značka.

### 1a. Značky `v`, `x`, ‹169› až ‹172›

| tvar na kole | kde (prstenec, úhel) | kontext | kniha píše místo toho (jiný znak) | kniha tam nepíše nic |
|---|---|---|---|---|
| `v` v `v saly` | 1, 308,2° | + slovo za | - | 5× (`saly` 5) |
| `v` v `saiin v` | 1, 308,2° | slovo před + | `o` 1× (`saiino` 1); `s` 1× (`saiins` 1); `y` 1× (`saiiny` 1) | 182× (`saiin` 182) |
| `vs` v `vs` | 1, 332,4° | položka | `o` 59× (`os` 59); `a` 22× (`as` 22); `l` 15× (`ls` 15) | - |
| `vs` v `vs ar` | 1, 332,4° | skupina | `o` 5× (`osar` 5); `y` 4× (`ysar` 4); `s` 1× (`ssar` 1) | 124× (`sar` 124) |
| `vs` v `soeos vs` | 1, 332,4° | slovo před + | - | - |
| `v` v `v r` | 1, 195,5° | skupina | `o` 592× (`or` 592); `l` 11× (`lr` 11); `d` 1× (`dr` 1) | - |
| `v` v `karody v` | 1, 195,5° | slovo před + | - | - |
| `x` v `x deeodal` | 3, 146,8° | + slovo za | `e` 1× | - |
| `x` v `eeety x` | 3, 146,8° | slovo před + | - | 23× (`eeety` 23) |
| `vo` (v) v `vo` | 3, 173,2° | položka | `d` 18× (`do` 18); `l` 14× (`lo` 14); `s` 2× (`so` 2) | - |
| `vo` (‹169›) v `vo` | 3, 173,2° | položka | - | - |
| `vo` (v) v `vo teeor` | 3, 173,2° | + slovo za | `q` 7× (`qoteeor` 6) | 12× (`oteeor` 12) |
| `vo` (‹169›) v `vo teeor` | 3, 173,2° | + slovo za | - | - |
| `vo` (v) v `deeodal vo` | 3, 173,2° | slovo před + | - | - |
| `vo` (‹169›) v `deeodal vo` | 3, 173,2° | slovo před + | - | - |
| `‹172›` v `‹172› daiin` | 3, 233,2° | + slovo za | `o` 97× (`odaiin` 97); `y` 18× (`ydaiin` 18); `l` 6× (`ldaiin` 6) | 902× (`daiin` 902) |
| `‹172›` v `dal ‹172›` | 3, 233,2° | slovo před + | `y` 47× (`daly` 47); `s` 9× (`dals` 9); `d` 1× (`dald` 1) | 398× (`dal` 398) |
| `v` v `v daiin` | 3, 292,4° | + slovo za | `o` 97× (`odaiin` 97); `y` 18× (`ydaiin` 18); `l` 6× (`ldaiin` 6) | 902× (`daiin` 902) |
| `v` v `daro v` | 3, 292,4° | slovo před + | `l` 2× (`darol` 2); `d` 1× (`darod` 1) | - |
| `v` v `o v` | 4, 305,2° | značka před + | `r` 592× (`or` 592); `t` 89× (`ot` 89); `k` 59× (`ok` 59) | - |
| `v` v `v l` | 4, 305,2° | + značka za | `d` 30× (`dl` 30); `k` 2× (`kl` 2); `o` 2× (`ol` 2) | - |
| `‹170›` v `d ‹170›` | 4, 359,6° | značka před + | `aiin` 902× (`daiin` 902); `y` 471× (`dy` 471); `ar` 434× (`dar` 434) | - |
| `‹170›` v `‹170› e` | 4, 359,6° | + značka za | `e` 151× (`ee` 151); `l` 1× (`le` 1); `q` 1× (`qe` 1) | - |
| `x` v `k x` | 4, 52,4° | značka před + | `ar` 77× (`kar` 77); `aiin` 76× (`kaiin` 76); `y` 75× (`ky` 75) | - |
| `x` v `x l` | 4, 52,4° | + značka za | `d` 30× (`dl` 30); `k` 2× (`kl` 2); `o` 2× (`ol` 2) | - |
| `‹171›` v `r ‹171›` | 4, 74,3° | značka před + | `aiin` 71× (`raiin` 71); `ain` 33× (`rain` 33); `ar` 28× (`rar` 28) | - |
| `‹171›` v `‹171› ar` | 4, 74,3° | + slovo za | `d` 434× (`dar` 434); `s` 124× (`sar` 124); `k` 77× (`kar` 77) | - |
| `x` v `x s` | 4, 272,1° | + značka za | `o` 59× (`os` 59); `a` 22× (`as` 22); `l` 15× (`ls` 15) | - |
| `x` v `oteeody x` | 4, 272,1° | slovo před + | - | 18× (`oteeody` 17, `o{tee|ete|eet}ody` 1) |

**Stálost u značek** (nejčastější jiný znak v každém kontextu, kde kniha něco píše):

- `v`: 10 kontextů, nejčastěji `o` 5× (`o` 5, `d` 2, `q` 1, `l` 1, `r` 1); soused v řadě 1×, dvojice značek 7×
- `x`: 4 kontextů, nejčastěji `e` 1× (`e` 1, `ar` 1, `d` 1, `o` 1); soused v řadě 0×, dvojice značek 0×
- `‹170›`: 2 kontextů, nejčastěji `aiin` 1× (`aiin` 1, `e` 1); soused v řadě 0×, dvojice značek 1×
- `‹171›`: 2 kontextů, nejčastěji `aiin` 1× (`aiin` 1, `d` 1); soused v řadě 0×, dvojice značek 0×
- `‹172›`: 2 kontextů, nejčastěji `o` 1× (`o` 1, `y` 1); soused v řadě 1×, dvojice značek 0×

„Nic“ po značkách: `v` 5 z 11; `x` 2 z 6; `‹170›` 0 z 2; `‹171›` 0 z 2; `‹172›` 2 z 2 (`x` kniha píše, jen zřídka: 0× samo, ve slovech víc).

**„Nic“ jako nejčastější výsledek:** u značek `v`, `x`, ‹169› až ‹172› kniha na jejich místě nejčastěji nepíše nic v 9 kontextech z 23 (39 %); u obyčejných značek kola (těch, které kniha píše) ve stejných kontextech v 17 z 79 (22 %); Fisher p = 0,106. Výsledky u značek: `nic` 9, `d` 4, `o` 3, `e` 2, `aiin` 2, `l` 1, `r` 1, `ar` 1; u obyčejných značek: `nic` 17, `o` 15, `d` 11, `aiin` 9, `y` 6, `k` 6, `r` 4, `ar` 3.

### 1b. Slova kola, která kniha nepíše (každý znak), a `d`/`r` před vysokým znakem

| tvar na kole | kde | u skupiny značek | znak (místo) | kniha píše místo toho (jiný znak) | nic |
|---|---|---|---|---|---|
| `soeos` | 1, 323,5° | ano | `[s]oeos` | - | 1× (`oeos` 1) |
| `soeos` | 1, 323,5° | ano | `s[o]eos` | `e` 2× (`{e[s|r|d]e}os` 1, `seeos` 1) | - |
| `soeos` | 1, 323,5° | ano | `soe[o]s` | `e` 1× (`soees` 1) | 1× (`soes` 1) |
| `soeos` | 1, 323,5° | ano | `soeo[s]` | `m` 1× (`soeom` 1) | - |
| `defo` | 1, 30,2° | ano | `de[f]o` | `e` 21× (`{e[s|r|d]e}o` 18, `deeo` 3) | - |
| `rkedam` | 1, 43,8° | ano | `[r]kedam` (d/r před vysokým) | `o` 3× (`okedam` 3); `d` 1× (`dkedam` 1) | - |
| `rkedam` | 1, 43,8° | ano | `r[k]edam` | - | - |
| `ofol` | 1, 61,8° | ano | `[o]fol` | `l` 1× (`lfol` 1); `q` 1× (`qfol` 1) | 3× (`fol` 3) |
| `ofol` | 1, 61,8° | ano | `o[f]ol` | `t` 106× (`otol` 106); `k` 101× (`okol` 101); `l` 22× (`olol` 22) | - |
| `ofol` | 1, 61,8° | ano | `ofo[l]` | `r` 1× (`ofor` 1) | - |
| `ddal` | 1, 78,2° | ne | `[d]dal` | `o` 35× (`odal` 35); `al` 5× (`aldal` 5); `y` 3× (`ydal` 3) | 398× (`dal` 398) |
| `ddal` | 1, 78,2° | ne | `d[d]al` | `ar` 4× (`daral` 4); `ain` 2× (`dainal` 2); `t` 1× (`dtal` 1) | 398× (`dal` 398) |
| `ddal` | 1, 78,2° | ne | `dd[al]` | `y` 4× (`ddy` 4); `l` 1× (`ddl` 1); `ar` 1× (`ddar` 1) | 1× (`dd` 1) |
| `d{e[s|r|d]e}dy` | 1, 123,0° | ne | `[d]seedy` | `e` 50× (`{e[s|r|d]e}edy` 50); `y` 1× (`yseedy` 1); `k` 1× | 11× (`{e[s|r|d]e}dy` 7, `seedy` 4) |
| `d{e[s|r|d]e}dy` | 1, 123,0° | ne | `d[s]eedy` | `e` 63× (`{e[s|r|d]e}edy` 50, `deeedy` 13) | 19× (`deedy` 11, `{e[s|r|d]e}dy` 7) |
| `d{e[s|r|d]e}dy` | 1, 123,0° | ne | `dsee[d]y` | `e` 1× | 1× |
| `dkals` | 1, 133,3° | ne | `[d]kals` (d/r před vysokým) | - | - |
| `dkals` | 1, 133,3° | ne | `d[k]als` | - | 9× (`dals` 9) |
| `karody` | 1, 182,7° | ano | `[k]arody` | - | 12× (`arody` 12) |
| `karody` | 1, 182,7° | ano | `k[ar]ody` | `e` 24× (`keody` 24); `a` 1× (`kaody` 1) | 10× (`kody` 10) |
| `daram` | 1, 211,6° | ne | `d[ar]am` | `r` 1× (`dram` 1) | 125× (`dam` 125) |
| `daram` | 1, 211,6° | ne | `dar[am]` | `y` 28× (`dary` 28); `al` 4× (`daral` 4); `d` 1× (`dard` 1) | 434× (`dar` 434) |
| `{e[s|r|d]e}keal` | 1, 258,7° | ano | `[s]eekeal` | `e` 2× (`ee{kee|eke|eek}al` 1, `eeekeal` 1) | - |
| `{e[s|r|d]e}keal` | 1, 258,7° | ano | `see[k]eal` | - | 2× (`{e[s|r|d]e}eal` 2) |
| `{e[s|r|d]e}keal` | 1, 258,7° | ano | `seeke[al]` | `y` 1× (`seekey` 1) | - |
| `{e[s|r|d]e}er` | 1, 289,0° | ano | `[s]eeer` | - | 3× (`eeer` 3) |
| `{e[s|r|d]e}er` | 1, 289,0° | ano | `see[e]r` | `o` 17× (`{e[s|r|d]e}or` 13, `seeor` 4) | - |
| `{e[s|r|d]e}er` | 1, 289,0° | ano | `seee[r]` | `y` 38× (`{e[s|r|d]e}ey` 34, `seeey` 4); `o` 8× (`{e[s|r|d]e}eo` 7, `seeeo` 1); `e` 5× (`{e[s|r|d]e}ee` 5) | 14× (`{e[s|r|d]e}e` 10, `seee` 4) |
| `dkedar` | 3, 49,0° | ano | `[d]kedar` (d/r před vysokým) | `o` 7× (`okedar` 7); `l` 1× (`lkedar` 1); `y` 1× (`ykedar` 1) | 3× (`kedar` 3) |
| `dkedar` | 3, 49,0° | ano | `d[k]edar` | `e` 4× (`deedar` 3, `{e[s|r|d]e}dar` 1) | - |
| `dkedar` | 3, 49,0° | ano | `dked[ar]` | `y` 2× (`dkedy` 2); `am` 1× (`dkedam` 1) | - |
| `aros` | 3, 77,5° | ano | `[ar]os` | `s` 8× (`sos` 8); `l` 5× (`los` 5); `q` 4× (`qos` 4) | 59× (`os` 59) |
| `aros` | 3, 77,5° | ano | `ar[o]s` | - | 1× (`ars` 1) |
| `aros` | 3, 77,5° | ano | `aro[s]` | `l` 6× (`arol` 6); `d` 1× (`arod` 1) | 5× (`aro` 5) |
| `deeodal` | 3, 154,3° | ano | `[d]eeodal` | `e` 11× (`eeeodal` 11); `p` 2× (`peeodal` 1); `q` 1× (`qeeodal` 1) | - |
| `deeodal` | 3, 154,3° | ano | `dee[o]dal` | `e` 2× (`{e[s|r|d]e}edal` 1, `deeedal` 1) | 2× (`deedal` 1) |
| `deeodal` | 3, 154,3° | ano | `deeo[d]al` | `k` 1× | - |
| `deeodal` | 3, 154,3° | ano | `deeod[al]` | `y` 7× (`{e[s|r|d]e}ody` 6, `deeody` 1); `aiin` 4× (`{e[s|r|d]e}odaiin` 3, `deeodaiin` 1) | 4× (`deeod` 2, `{e[s|r|d]e}od` 2) |
| `daro` | 3, 280,2° | ano | `[d]aro` | `o` 1× (`oaro` 1); `s` 1× (`saro` 1) | 5× (`aro` 5) |
| `daro` | 3, 280,2° | ano | `d[ar]o` | `al` 1× (`dalo` 1); `am` 1× (`damo` 1) | 35× (`do` 35) |
| `daro` | 3, 280,2° | ano | `dar[o]` | `y` 28× (`dary` 28); `al` 4× (`daral` 4); `d` 1× (`dard` 1) | 434× (`dar` 434) |
| `teodar` | 4, 175,2° | ne | `[t]eodar` | `e` 16× (`eeodar` 16) | 1× (`eodar` 1) |
| `teodar` | 4, 175,2° | ne | `te[o]dar` | `e` 2× (`teedar` 2) | - |
| `teodar` | 4, 175,2° | ne | `teod[ar]` | `y` 11× (`teody` 11) | - |
| `otodal` | 4, 202,7° | ne | `ot[o]dal` | `e` 5× (`otedal` 5) | - |
| `otodal` | 4, 202,7° | ne | `oto[d]al` | `l` 1× (`otolal` 1) | - |
| `otodal` | 4, 202,7° | ne | `otod[al]` | `y` 28× (`otody` 28) | 2× (`otod` 2) |

**Stálost a řada: slova, která kniha nepíše, proti nule (obyčejné znaky slov kola, která kniha píše):**

- slova, která kniha nepíše: 39 míst se záměnou; stálost 18 z 34 (znaky s aspoň dvěma místy berou nejčastější záměnu svého znaku); soused v řadě 2 z 39 (5 %), dvojice značek 12 (31 %). `al` → `y`, `y`, `y`, `y`; `am` → `y`; `ar` → `e`, `r`, `y`, `s`, `al`, `y`; `d` → `o`, `ar`, `e`, `e`, `o`, `e`, `k`, `o`, `l`; `e` → `o`; `f` → `e`, `t`; `k` → `e`; `l` → `r`; `o` → `e`, `e`, `l`, `e`, `y`, `e`, `e`; `r` → `o`, `y`; `s` → `m`, `e`, `e`, `l`; `t` → `e`
- nula: slova kola, která kniha píše: 107 míst se záměnou; stálost 58 z 103 (znaky s aspoň dvěma místy berou nejčastější záměnu svého znaku); soused v řadě 2 z 107 (2 %), dvojice značek 20 (19 %). `aiin` → `al`, `ar`, `y`, `y`, `y`; `aiir` → `aiin`; `al` → `ar`, `aiin`, `aiin`, `aiin`, `aiin`, `ar`; `ar` → `aiin`, `ain`, `y`, `aiin`; `d` → `o`, `k`, `s`, `l`, `k`, `e`, `k`, `s`, `s`, `s`; `e` → `o`, `o`, `al`, `al`, `o`, `d`, `o`, `d`, `al`, `d`, `o`, `o`, `o`, `o`, `o`, `o`, `o`; `f` → `k`; `k` → `t`, `t`, `t`, `t`, `t`, `t`, `t`, `e`, `e`, `d`; `l` → `o`, `r`; `o` → `y`, `a`, `e`, `e`, `y`, `y`, `y`, `e`, `y`, `y`, `e`, `y`, `y`, `y`, `y`, `y`, `e`; `p` → `r`, `k`; `q` → `l`; `r` → `l`; `s` → `d`, `y`, `l`, `r`, `d`, `d`, `e`, `y`, `e`; `t` → `k`, `k`, `k`, `k`, `d`, `e`, `k`, `k`; `y` → `s`, `o`, `o`, `aiin`, `o`, `al`, `d`, `o`, `o`, `d`, `ar`, `al`, `l`
- Fisherův test (slova, která kniha nepíše, proti nule, oboustranně): stálost p = 0,843; soused v řadě p = 0,290; dvojice značek p = 0,174

- **S „nic“ jako jednou z náhrad:** slova, která kniha nepíše: stálost 23 z 41, „nic“ vyhrává 16 z 45 (36 %); nula: stálost 73 z 120, „nic“ 48 z 124 (39 %); Fisher stálost p = 0,713, „nic“ p = 0,858.

## 2. Kolo jako tabulka švu (prstence 1 a 3, obě strany, oba směry)

Tabulka švu = I145 (`seam_table_canon.Text`, poslední jednotka slova → první jednotka slova za ním v řádku, odstavce rukou 1 až 3, 28394 dvojic, z proti slovům rozdaným v řádku znovu, 100 rozdání). Šev tabulky = políčko s liftem ≥ 1,5, z ≥ 3, ≥ 20 výskyty a řádkem ≥ 150 dvojic: **34 švů**. Text se dvojici vyhýbá: lift ≤ 0,5 a z ≤ −3; nepíše ji: 0 výskytů při čekaných ≥ 5. Místa na kole: každé dvě sousední položky prstence (značka > značka ve skupině, poslední značka > slovo, slovo > první značka, slovo > slovo), po směru (konec položky, začátek další) i proti směru. Dvojici kolo nese, když na ní stojí váha čtení ≥ 0,5.

### 2a. Švy tabulky a kde je kolo nese

`a → b`: konec `a`, začátek `b` po směru hodin; `a ← b`: proti směru (konec `b`, začátek `a`). Číslo v závorce je váha čtení, když dvojici nese jen některé čtení položky.

| šev (konec → začátek) | v textu | kolo nese | kde na kole |
|---|---|---|---|
| `-s` → `aiin` | 7,52× (z 14,9, 72 z čekaných 10) | ne | – |
| `-air` → `al` | 5,88× (z 6,0, 32 z čekaných 5) | ne | – |
| `-ar` → `am` | 5,28× (z 8,6, 56 z čekaných 11) | ne | – |
| `-e` → `k` | 4,87× (z 10,4, 72 z čekaných 15) | ano | 3: `{e[s|r|d]e}` → `kedar` 199° (0,67) |
| `-ar` → `a` | 4,59× (z 5,8, 26 z čekaných 6) | ne | – |
| `-ar` → `ain` | 4,39× (z 7,2, 39 z čekaných 9) | ne | – |
| `-r` → `aiin` | 4,16× (z 14,3, 121 z čekaných 29) | ne | – |
| `-ar` → `al` | 3,94× (z 9,5, 116 z čekaných 29) | ne | – |
| `-o` → `r` | 3,67× (z 12,0, 94 z čekaných 26) | ano | 1: `o` → `rkedam` 40°; 3: `{e[s|r|d]e}es` ← `o` 344° (0,11) |
| `-ar` → `ar` | 3,53× (z 10,2, 130 z čekaných 37) | ne | – |
| `-ar` → `aiin` | 3,20× (z 8,7, 103 z čekaných 32) | ne | – |
| `-r` → `ain` | 2,99× (z 5,7, 24 z čekaných 8) | ne | – |
| `-o` → `l` | 2,97× (z 13,7, 132 z čekaných 44) | ano | 1: `o` → `l` 251°; 3: `l` ← `o` 22°; 3: `o` → `lkeeol` 26° |
| `-s` → `al` | 2,96× (z 4,5, 26 z čekaných 9) | ne | – |
| `-e` → `t` | 2,91× (z 5,3, 27 z čekaných 9) | ano | 3: `teeor` ← `{e[s|r|d]e}` 182° (0,67) |
| `-d` → `ar` | 2,70× (z 6,0, 20 z čekaných 7) | ne | – |
| `-s` → `ar` | 2,56× (z 5,6, 28 z čekaných 11) | ano | 1: `vs` → `ar` 332°; 1: `ar` ← `okees` 338°; 3: `aros` ← `s` 78° |
| `-d` → `y` | 2,24× (z 4,8, 34 z čekaných 15) | ne | – |
| `-o` → `d` | 2,20× (z 8,4, 251 z čekaných 114) | ano | 1: `o` → `d` 351°; 1: `d` ← `o` 248°; 1: `dydas` ← `o` 270°; 3: `{e[s|r|d]e}es` ← `o` 344° (0,11); 3: `o` → `d` 356°; 3: `deeodal` ← `vo` 154° |
| `-o` → `k` | 2,20× (z 5,7, 92 z čekaných 42) | ano | 1: `o` → `k` 282° |
| `-l` → `k` | 2,11× (z 10,8, 232 z čekaných 110) | ne | – |
| `-air` → `y` | 2,08× (z 4,1, 29 z čekaných 14) | ne | – |
| `-s` → `y` | 1,87× (z 3,9, 42 z čekaných 22) | ano | 1: `yty` ← `s` 90°; 1: `s` → `y` 96°; 3: `yf` ← `aros` 67°; 3: `s` → `y` 91° |
| `-o` → `ar` | 1,87× (z 5,0, 33 z čekaných 18) | ne | – |
| `-e` → `d` | 1,85× (z 5,6, 74 z čekaných 40) | ne | – |
| `-r` → `ar` | 1,83× (z 4,4, 61 z čekaných 33) | ne | – |
| `-y` → `q` | 1,82× (z 37,2, 3258 z čekaných 1794) | ne | – |
| `-ain` → `ar` | 1,80× (z 3,4, 41 z čekaných 23) | ne | – |
| `-aiin` → `y` | 1,62× (z 5,4, 166 z čekaných 102) | ano | 3: `y` ← `eeedaiin` 96° |
| `-air` → `o` | 1,62× (z 4,8, 148 z čekaných 92) | ne | – |
| `-y` → `l` | 1,61× (z 16,4, 768 z čekaných 476) | ne | – |
| `-n` → `e` | 1,55× (z 3,8, 88 z čekaných 56) | ne | – |
| `-ain` → `e` | 1,55× (z 12,7, 539 z čekaných 347) | ne | – |
| `-l` → `d` | 1,54× (z 7,1, 461 z čekaných 299) | ano | 1: `{e[s|r|d]e}` ← `ofol` 55° (0,11); 1: `l` → `{e[s|r|d]e}keal` 255° (0,11); 3: `lkeeol` → `dkedar` 32° |

### 2b. Dvojice, které kolo nese, ačkoli je text nepíše nebo se jim vyhýbá

| dvojice | v textu | třída | kde na kole |
|---|---|---|---|
| `-aiin` → `k` | 0,22× (z -8,0, 26 z čekaných 118) | vyhýbá se | 3: `eeedaiin` → `k` 102° |
| `-aiin` → `aiin` | 0,09× (z -6,9, 4 z čekaných 44) | vyhýbá se | 3: `daiin` → `aiin` 242° |
| `-al` → `q` | 0,47× (z -10,6, 107 z čekaných 227) | vyhýbá se | 1: `qokar` ← `okal` 222° |
| `-am` → `q` | 0,48× (z -4,7, 13 z čekaných 27) | vyhýbá se | 1: `daram` → `qokar` 212° |
| `-ar` → `d` | 0,48× (z -6,5, 114 z čekaných 237) | vyhýbá se | 1: `sar` → `ddal` 70°; 1: `daram` ← `qokar` 212°; 3: `{e[s|r|d]e}` ← `kedar` 199° (0,11); 3: `kedar` → `dal` 207° |
| `-ar` → `l` | 0,33× (z -6,9, 31 z čekaných 93) | vyhýbá se | 3: `lkeeol` ← `dkedar` 32° |
| `-o` → `o` | 0,29× (z -11,7, 70 z čekaných 238) | vyhýbá se | 1: `okees` ← `o` 344°; 1: `okey` ← `defo` 22°; 3: `otal` ← `daro` 268° |
| `-r` → `k` | 0,37× (z -5,7, 29 z čekaných 79) | vyhýbá se | 1: `k` ← `{e[s|r|d]e}er` 285°; 3: `{e[s|r|d]e}` → `kedar` 199° (0,11) |
| `-y` → `a` | 0,31× (z -3,6, 9 z čekaných 29) | vyhýbá se | 1: `peeeey` → `a` 148° |

**Místa kola podle druhu a třídy dvojice v tabulce** (váha čtení; podíl švů ze známých):

- proti směru, značka>značka: běžná 7,0, šev 2,0, neznámá 4,0; podíl švů 0,22
- proti směru, značka>slovo: vyhýbá se 1,1, běžná 7,0, šev 4,9, neznámá 8,0; podíl švů 0,38
- proti směru, slovo>značka: vyhýbá se 1,1, běžná 9,8, šev 3,1, neznámá 7,0; podíl švů 0,22
- proti směru, slovo>slovo: vyhýbá se 5,0, běžná 22,0; podíl švů 0,00
- po směru, značka>značka: běžná 2,0, šev 7,0, neznámá 4,0; podíl švů 0,78
- po směru, značka>slovo: vyhýbá se 0,3, běžná 11,7, šev 2,8, neznámá 6,2; podíl švů 0,19
- po směru, slovo>značka: vyhýbá se 2,0, běžná 10,9, neznámá 8,1; podíl švů 0,00
- po směru, slovo>slovo: vyhýbá se 4,0, běžná 22,0, šev 1,0; podíl švů 0,04

### 2c. Skutečné kolo proti kolu rozdanému znovu (nula, kterou I90 neměl)

N1 = všechny položky prstence rozdané znovu mezi všechna místa (skupiny se skládají znovu); N2 = značky mezi místa značek, slova mezi místa slov; N3 = jen slova mezi místa slov (značky stojí). 20 losů (zadání) a 1000 losů; „≥ kolo“ = podíl losů se stejnou nebo vyšší hodnotou (u řádku s dvojicemi, které text nepíše, „≤ kolo“).

| míra | kolo | N1 20 losů: průměr (rozsah), ≥ kolo | N1 1000 losů: ≥ kolo | N2 20 losů: průměr (rozsah), ≥ kolo | N2 1000 losů: ≥ kolo | N3 20 losů: průměr (rozsah), ≥ kolo | N3 1000 losů: ≥ kolo |
|---|---|---|---|---|---|---|---|
| švů tabulky nese (oba směry) | 10 | 9,9 (6 až 13), 0,70 | 0,523 | 9,8 (7 až 13), 0,55 | 0,539 | 10,4 (8 až 13), 0,75 | 0,702 |
| švů tabulky nese (po směru) | 8 | 6,2 (4 až 9), 0,25 | 0,206 | 6,8 (4 až 10), 0,40 | 0,215 | 7,8 (6 až 10), 0,65 | 0,595 |
| podíl švů mezi dvojicemi míst | 0,16 | 0,13 (0,10 až 0,18), 0,05 | 0,043 | 0,12 (0,09 až 0,16), 0,00 | 0,055 | 0,16 (0,12 až 0,20), 0,45 | 0,511 |
| podíl švů po směru, značka>značka | 0,78 | 0,24 (0,00 až 0,40), 0,00 | 0,004 | 0,24 (0,00 až 0,45), 0,00 | 0,004 | 0,78 (0,78 až 0,78), 1,00 | 1,000 |
| podíl švů po směru, značka>slovo | 0,19 | 0,17 (0,05 až 0,31), 0,35 | 0,506 | 0,22 (0,05 až 0,38), 0,60 | 0,577 | 0,15 (0,07 až 0,25), 0,30 | 0,344 |
| podíl švů po směru, slovo>značka | 0,00 | 0,10 (0,00 až 0,23), 1,00 | 1,000 | 0,12 (0,00 až 0,23), 1,00 | 1,000 | 0,08 (0,00 až 0,21), 1,00 | 1,000 |
| podíl švů po směru, slovo>slovo | 0,04 | 0,08 (0,03 až 0,15), 0,90 | 0,714 | 0,06 (0,00 až 0,19), 0,90 | 0,830 | 0,06 (0,00 až 0,15), 0,75 | 0,817 |
| dvojic, které text nepíše / se jim vyhýbá | 9 | 8,3 (5 až 13), 0,75 | 0,635 | 8,7 (5 až 12), 0,70 | 0,682 | 8,3 (6 až 11), 0,75 | 0,755 |
| I90: skupin sedí | 12 | 6,8 (4 až 11), 0,00 | 0,001 | 6,0 (3 až 10), 0,00 | 0,002 | 6,2 (2 až 10), 0,00 | 0,004 |
| I90: skupin posouzeno | 14 | 14,9 (10 až 20), 0,65 | 0,682 | 14,4 (11 až 18), 0,85 | 0,812 | 14,4 (12 až 17), 0,85 | 0,818 |
| I90: podíl sedících | 0,86 | 0,46 (0,25 až 0,69), 0,00 | 0,000 | 0,41 (0,21 až 0,67), 0,00 | 0,000 | 0,43 (0,14 až 0,71), 0,00 | 0,000 |

**Kontrola (zasazené kolo: za každou skupinu značek slovo téhož prstence, které tam podle tabulky sedí):** I90 sedí 17 z 17 (podíl 1,00); N3 dá stejný nebo vyšší podíl v 0,000 losů.

**I90 na skutečném kole:** 12 z 14 (podíl 0,86); N3 dá stejně nebo víc sedících skupin v 0,004 losů, stejný nebo vyšší podíl v 0,000; průměr N3 6,2 sedících, podíl 0,43.

**Dvojice značek po směru jako švy, při liftu ≥ 1,5 a ≥ 2,0** (míst značka > značka po směru; z ≥ 3, ≥ 20 výskytů):

- 1, 332°: `vs` `ar` — `-s` → `ar` 2,56× (z 5,6, 28 z čekaných 11) [seam]
- 1, 351°: `o` `d` — `-o` → `d` 2,20× (z 8,4, 251 z čekaných 114) [seam]
- 1, 9°: `l` `m` — `-l` → `m` nan× (z nan, 0 z čekaných 0) [unknown]
- 1, 37°: `f` `o` — `-f` → `o` 0,00× (z -1,7, 0 z čekaných 2) [unknown]
- 1, 96°: `s` `y` — `-s` → `y` 1,87× (z 3,9, 42 z čekaných 22) [seam]
- 1, 159°: `a` `r` — `-a` → `r` 3,64× (z 3,9, 3 z čekaných 1) [unknown]
- 1, 196°: `v` `r` — `-v` → `r` - [unknown]
- 1, 248°: `d` `o` — `-d` → `o` 0,96× (z -0,9, 95 z čekaných 100) [ordinary]
- 1, 251°: `o` `l` — `-o` → `l` 2,97× (z 13,7, 132 z čekaných 44) [seam]
- 1, 282°: `o` `k` — `-o` → `k` 2,20× (z 5,7, 92 z čekaných 42) [seam]
- 3, 356°: `o` `d` — `-o` → `d` 2,20× (z 8,4, 251 z čekaných 114) [seam]
- 3, 22°: `l` `o` — `-l` → `o` 0,79× (z -5,3, 491 z čekaných 624) [ordinary]
- 3, 91°: `s` `y` — `-s` → `y` 1,87× (z 3,9, 42 z čekaných 22) [seam]

- lift ≥ 1,5: 7,0 z 9,0 (podíl 0,78); N1 průměr 0,23, ≥ kolo v 0,002; N2 průměr 0,23, ≥ kolo v 0,001 (1000 losů)
- lift ≥ 2,0: 5,0 z 9,0 (podíl 0,56); N1 průměr 0,17, ≥ kolo v 0,007; N2 průměr 0,16, ≥ kolo v 0,008 (1000 losů)

Citlivost na čtení `saiin`: kolo čtu jako RemoteFox (`saiin` jedno slovo, 8. 10.); ZL tam má nejistou mezeru `s,aiin`, a s ní by kolo neslo navíc nejsilnější šev tabulky `-s` → `aiin` (7,5×) po směru jako značka > slovo, tedy 11 švů z 34 místo 10.

**Ruka 1 (napsala kolo):** I90 12 z 13; N3 průměrný podíl 0,46, stejný nebo vyšší v 0,000 losů.

## S háčkem `r`/`s` (rs_hook)

**Stálost u značek** (nejčastější jiný znak v každém kontextu, kde kniha něco píše):

- `v`: 10 kontextů, nejčastěji `o` 5× (`o` 5, `d` 2, `q` 1, `l` 1, `r` 1); soused v řadě 1×, dvojice značek 7×

- `x`: 4 kontextů, nejčastěji `e` 1× (`e` 1, `ar` 1, `d` 1, `o` 1); soused v řadě 0×, dvojice značek 0×

- `‹170›`: 2 kontextů, nejčastěji `aiin` 1× (`aiin` 1, `e` 1); soused v řadě 0×, dvojice značek 1×

- `‹171›`: 2 kontextů, nejčastěji `aiin` 1× (`aiin` 1, `d` 1); soused v řadě 0×, dvojice značek 0×

- `‹172›`: 2 kontextů, nejčastěji `o` 1× (`o` 1, `y` 1); soused v řadě 1×, dvojice značek 0×

**„Nic“ jako nejčastější výsledek:** u značek `v`, `x`, ‹169› až ‹172› kniha na jejich místě nejčastěji nepíše nic v 9 kontextech z 23 (39 %); u obyčejných značek kola (těch, které kniha píše) ve stejných kontextech v 20 z 96 (21 %); Fisher p = 0,102. Výsledky u značek: `nic` 9, `d` 4, `o` 3, `e` 2, `aiin` 2, `l` 1, `r` 1, `ar` 1; u obyčejných značek: `nic` 20, `o` 20, `d` 16, `aiin` 9, `y` 6, `r` 6, `k` 6, `ar` 4.

**Stálost a řada: slova, která kniha nepíše, proti nule (obyčejné znaky slov kola, která kniha píše):**

- slova, která kniha nepíše: 38 míst se záměnou; stálost 17 z 33 (znaky s aspoň dvěma místy berou nejčastější záměnu svého znaku); soused v řadě 2 z 38 (5 %), dvojice značek 10 (26 %). `al` → `y`, `y`, `y`, `y`; `am` → `y`; `ar` → `e`, `r`, `y`, `d`, `al`, `y`; `d` → `o`, `ar`, `e`, `e`, `o`, `e`, `k`, `o`, `l`; `f` → `e`, `t`; `k` → `e`; `l` → `r`; `o` → `e`, `e`, `l`, `e`, `y`, `e`, `e`; `r` → `o`; `s` → `q`, `m`, `e`, `e`, `l`; `t` → `e`

- nula: slova kola, která kniha píše: 112 míst se záměnou; stálost 63 z 109 (znaky s aspoň dvěma místy berou nejčastější záměnu svého znaku); soused v řadě 5 z 112 (4 %), dvojice značek 18 (16 %). `aiin` → `al`, `ar`, `y`, `y`, `y`; `aiir` → `aiin`; `al` → `ar`, `aiin`, `aiin`, `aiin`, `aiin`, `ar`; `ar` → `aiin`, `ain`, `y`, `aiin`; `d` → `o`, `k`, `r`, `l`, `k`, `e`, `k`, `r`, `k`, `l`; `e` → `o`, `o`, `al`, `al`, `o`, `d`, `o`, `d`, `o`, `o`, `al`, `d`, `o`, `o`, `o`, `o`, `o`, `o`, `o`; `f` → `k`; `k` → `t`, `t`, `t`, `t`, `t`, `t`, `t`, `e`, `e`, `d`; `l` → `o`, `r`; `o` → `y`, `a`, `e`, `e`, `y`, `y`, `y`, `e`, `y`, `y`, `e`, `y`, `y`, `y`, `y`, `y`, `y`, `e`; `p` → `r`, `k`; `q` → `l`; `r` → `y`, `l`; `s` → `d`, `y`, `d`, `l`, `d`, `e`, `d`, `e`, `y`, `e`; `t` → `k`, `k`, `k`, `k`, `d`, `e`, `k`, `k`; `y` → `ar`, `o`, `o`, `aiin`, `o`, `al`, `d`, `o`, `o`, `d`, `ar`, `al`, `l`

- Fisherův test (slova, která kniha nepíše, proti nule, oboustranně): stálost p = 0,553; soused v řadě p = 1,000; dvojice značek p = 0,227

- **S „nic“ jako jednou z náhrad:** slova, která kniha nepíše: stálost 22 z 38, „nic“ vyhrává 14 z 42 (33 %); nula: stálost 78 z 127, „nic“ 53 z 130 (41 %); Fisher stálost p = 0,709, „nic“ p = 0,468.

**Místa kola podle druhu a třídy dvojice v tabulce** (váha čtení; podíl švů ze známých):

- proti směru, značka>značka: běžná 6,0, šev 2,0, neznámá 5,0; podíl švů 0,25

- proti směru, značka>slovo: vyhýbá se 1,1, běžná 6,9, šev 5,0, neznámá 8,0; podíl švů 0,38

- proti směru, slovo>značka: vyhýbá se 1,1, běžná 9,8, šev 3,1, neznámá 7,0; podíl švů 0,22

- proti směru, slovo>slovo: vyhýbá se 5,0, běžná 22,0; podíl švů 0,00

- po směru, značka>značka: běžná 2,0, šev 7,0, neznámá 4,0; podíl švů 0,78

- po směru, značka>slovo: vyhýbá se 0,3, běžná 11,7, šev 2,8, neznámá 6,2; podíl švů 0,19

- po směru, slovo>značka: vyhýbá se 3,0, běžná 9,8, neznámá 8,2; podíl švů 0,00

- po směru, slovo>slovo: vyhýbá se 4,0, běžná 22,0, šev 1,0; podíl švů 0,04

### 2c. Skutečné kolo proti kolu rozdanému znovu (nula, kterou I90 neměl)

N1 = všechny položky prstence rozdané znovu mezi všechna místa (skupiny se skládají znovu); N2 = značky mezi místa značek, slova mezi místa slov; N3 = jen slova mezi místa slov (značky stojí). 20 losů (zadání) a 1000 losů; „≥ kolo“ = podíl losů se stejnou nebo vyšší hodnotou (u řádku s dvojicemi, které text nepíše, „≤ kolo“).

| míra | kolo | N1 20 losů: průměr (rozsah), ≥ kolo | N1 1000 losů: ≥ kolo | N2 20 losů: průměr (rozsah), ≥ kolo | N2 1000 losů: ≥ kolo | N3 20 losů: průměr (rozsah), ≥ kolo | N3 1000 losů: ≥ kolo |
|---|---|---|---|---|---|---|---|
| švů tabulky nese (oba směry) | 13 | 12,9 (8 až 18), 0,70 | 0,511 | 12,6 (10 až 16), 0,45 | 0,539 | 13,7 (10 až 17), 0,70 | 0,740 |
| švů tabulky nese (po směru) | 11 | 8,2 (5 až 12), 0,15 | 0,156 | 8,8 (4 až 13), 0,25 | 0,183 | 10,3 (8 až 13), 0,45 | 0,520 |
| podíl švů mezi dvojicemi míst | 0,17 | 0,15 (0,11 až 0,19), 0,20 | 0,151 | 0,14 (0,09 až 0,19), 0,20 | 0,164 | 0,17 (0,14 až 0,21), 0,70 | 0,694 |
| podíl švů po směru, značka>značka | 0,78 | 0,27 (0,04 až 0,43), 0,00 | 0,006 | 0,27 (0,00 až 0,54), 0,00 | 0,005 | 0,78 (0,78 až 0,78), 1,00 | 1,000 |
| podíl švů po směru, značka>slovo | 0,19 | 0,19 (0,05 až 0,31), 0,35 | 0,641 | 0,24 (0,05 až 0,39), 0,75 | 0,690 | 0,17 (0,07 až 0,26), 0,35 | 0,418 |
| podíl švů po směru, slovo>značka | 0,00 | 0,11 (0,00 až 0,29), 1,00 | 1,000 | 0,13 (0,00 až 0,31), 1,00 | 1,000 | 0,09 (0,00 až 0,21), 1,00 | 1,000 |
| podíl švů po směru, slovo>slovo | 0,04 | 0,08 (0,03 až 0,15), 0,90 | 0,753 | 0,07 (0,00 až 0,23), 0,95 | 0,858 | 0,07 (0,00 až 0,15), 0,85 | 0,844 |
| dvojic, které text nepíše / se jim vyhýbá | 12 | 10,4 (7 až 14), 0,70 | 0,737 | 10,7 (6 až 14), 0,80 | 0,774 | 9,7 (7 až 13), 0,95 | 0,868 |
| I90: skupin sedí | 13 | 8,6 (5 až 13), 0,05 | 0,013 | 7,5 (3 až 11), 0,00 | 0,018 | 7,7 (5 až 10), 0,00 | 0,007 |
| I90: skupin posouzeno | 15 | 15,2 (11 až 20), 0,65 | 0,534 | 14,9 (12 až 18), 0,55 | 0,628 | 14,4 (12 až 17), 0,50 | 0,527 |
| I90: podíl sedících | 0,87 | 0,57 (0,42 až 0,81), 0,00 | 0,001 | 0,50 (0,21 až 0,73), 0,00 | 0,004 | 0,53 (0,36 až 0,71), 0,00 | 0,002 |

**Kontrola (zasazené kolo: za každou skupinu značek slovo téhož prstence, které tam podle tabulky sedí):** I90 sedí 17 z 17 (podíl 1,00); N3 dá stejný nebo vyšší podíl v 0,000 losů.

**I90 na skutečném kole:** 13 z 15 (podíl 0,87); N3 dá stejně nebo víc sedících skupin v 0,007 losů, stejný nebo vyšší podíl v 0,002; průměr N3 7,9 sedících, podíl 0,54.

**Dvojice značek po směru jako švy, při liftu ≥ 1,5 a ≥ 2,0** (míst značka > značka po směru; z ≥ 3, ≥ 20 výskytů):

- 1, 332°: `v{s|r}` `ar` — `-s` → `ar` 2,01× (z 6,7, 44 z čekaných 22) [seam] (váha 0,50); `-r` → `ar` 2,01× (z 6,7, 44 z čekaných 22) [seam] (váha 0,50)
- 1, 351°: `o` `d` — `-o` → `d` 2,20× (z 8,4, 251 z čekaných 114) [seam]
- 1, 9°: `l` `m` — `-l` → `m` nan× (z nan, 0 z čekaných 0) [unknown]
- 1, 37°: `f` `o` — `-f` → `o` 0,00× (z -1,7, 0 z čekaných 2) [unknown]
- 1, 96°: `{s|r}` `y` — `-s` → `y` 1,51× (z 4,6, 68 z čekaných 45) [seam] (váha 0,50); `-r` → `y` 1,51× (z 4,6, 68 z čekaných 45) [seam] (váha 0,50)
- 1, 159°: `a` `{r|s}` — `-a` → `r` 3,12× (z 3,8, 3 z čekaných 1) [unknown] (váha 0,50); `-a` → `s` 3,12× (z 3,8, 3 z čekaných 1) [unknown] (váha 0,50)
- 1, 196°: `v` `{r|s}` — `-v` → `r` - [unknown] (váha 0,50); `-v` → `s` - [unknown] (váha 0,50)
- 1, 248°: `d` `o` — `-d` → `o` 0,96× (z -0,9, 95 z čekaných 100) [ordinary]
- 1, 251°: `o` `l` — `-o` → `l` 2,97× (z 13,7, 132 z čekaných 44) [seam]
- 1, 282°: `o` `k` — `-o` → `k` 2,20× (z 5,7, 92 z čekaných 42) [seam]
- 3, 356°: `o` `d` — `-o` → `d` 2,20× (z 8,4, 251 z čekaných 114) [seam]
- 3, 22°: `l` `o` — `-l` → `o` 0,79× (z -5,3, 491 z čekaných 624) [ordinary]
- 3, 91°: `{s|r}` `y` — `-s` → `y` 1,51× (z 4,6, 68 z čekaných 45) [seam] (váha 0,50); `-r` → `y` 1,51× (z 4,6, 68 z čekaných 45) [seam] (váha 0,50)

- lift ≥ 1,5: 7,0 z 9,0 (podíl 0,78); N1 průměr 0,27, ≥ kolo v 0,003; N2 průměr 0,27, ≥ kolo v 0,005 (1000 losů)
- lift ≥ 2,0: 5,0 z 9,0 (podíl 0,56); N1 průměr 0,20, ≥ kolo v 0,014; N2 průměr 0,20, ≥ kolo v 0,021 (1000 losů)

Citlivost na čtení `saiin`: kolo čtu jako RemoteFox (`saiin` jedno slovo, 8. 10.); ZL tam má nejistou mezeru `s,aiin`, a s ní by kolo neslo navíc nejsilnější šev tabulky `-s` → `aiin` (7,5×) po směru jako značka > slovo, tedy 11 švů z 34 místo 10.

**Ruka 1 (napsala kolo):** I90 10 z 12; N3 průměrný podíl 0,57, stejný nebo vyšší v 0,017 losů.

