# f57v jako nákres kotouče: co stojí na kterém úhlu

> !! **Vysoká priorita.** Stránka f57v má čtyři soustředné prstence s písmem, čtyři postavy a střed; druhý prstenec zvenku je řada sedmnácti značek čtyřikrát dokola, což je kandidát na stupnici otočné pomůcky. Měření úhlů ale ukazuje, že prstence vůči sobě zarovnané nejsou: značky stojí proti slovům sousedních prstenců tak, jak by stály při libovolném pootočení, a čtyři čtvrtiny nemají proti stejné značce stejná slova.

![f57v, nákres čtyř prstenců s přepisem do latinky; každé slovo na úhlu, kde stojí na skenu, jednotlivé znaky žlutě, řada sedmnácti očíslovaná v každé čtvrtině](../../images/cisla/f57v_prepis.svg)

Nákres kreslí `scripts/f57v_drawing.py` z úhlů v `data/f57v_prstence.tsv`; vzácné znaky, které přepis neumí zapsat písmenem, jsou v něm zapsané číslem v lomených závorkách.

*Pozorování na skenu `data/scans/f57v.jpg` (3028 × 3769), 2. 10. 2026. Je to měření, ne výklad. Tabulky: `data/f57v_prstence.tsv` (každé slovo a znak všech čtyř prstenců s úhlem začátku a konce) a `data/f57v_polozky.tsv` (skupiny jednotlivých znaků se slovem za nimi). Pásy vyrábí `scripts/figures/ring_strips.py`, spouští se z kořene projektu `uv run python scripts/figures/ring_strips.py`. Úhly jsou ve stupních, 0° je nahoře na stránce, roste po směru hodin. Písmo ve všech prstencích stojí hlavou ven a čte se po směru hodin. Co už bylo změřeno dřív (tvary značek, srovnání s f49v a f66r), je v `docs/pozorovani/cisla.md` a `docs/pozorovani/rada_znacek.md` a tady se neopakuje.*

![f57v, čtyři prstence narovnané do pásů; čtyři řady po 96°, v každé řadě prstence 1 až 4 pod sebou na společné úhlové ose, pod každým pásem přepis a změřený rozsah každého slova](../../images/cisla/f57v_pasy.jpg)

Každá řada obrázku je jedna čtvrtina kruhu a začíná 3° před začátkem prvního opakování řady. Co stojí na stránce na stejném úhlu, stojí v obrázku ve stejném sloupci.

## Shrnutí

1. **Kružnice jsou narýsované kružítkem z jednoho bodu.** Osm kružnic má společný střed s přesností na 3 body a kulatost na 2 až 5 bodů. Písmo je do nich vepsané od ruky.
2. **Prstence nejsou vůči sobě zarovnané.** Značka druhého prstence nestojí proti jednomu slovu. Vzdálenost značek od začátků slov je stejná jako při libovolném pootočení prstenců (podíl stejně dobrých nebo lepších pootočení 43 % pro první prstenec, 57 % pro třetí, 99 % pro čtvrtý).
3. **Čtyři čtvrtiny nemají proti stejné značce stejná ani podobná slova.** Stejné slovo 0× ze 102 dvojic v prvním i ve třetím prstenci, stejný začátek 13× a 13×, stejný konec 13× a 2×. Při posunu čtvrtin o 1 až 16 míst vychází totéž nebo víc.
4. **Značky druhého prstence jsou psané jako text, ne vynesené na dílky.** Mezera mezi znaky je stálejší než rozteč středů, širší znak zabere víc místa, první čtvrtina je roztažená (98°) a další stlačené (89°, 85°, 89°). Dělicí čárky, tečky ani vpichy na obvodu nejsou.
5. **Jediná shoda mezi prstenci:** skupina značek `o d` stojí v prvním i ve třetím prstenci skoro nad sebou (351° až 355° a 356° až 4°) a skupina `s y` také (96° až 102° a 91° až 99°). Obě dvojice leží u desátého až dvanáctého místa řady, jednou v první a jednou ve druhé čtvrtině. Ve třetí a čtvrté čtvrtině nic takového není.
6. **Značka začátku je:** každý prstenec má u svého začátku krátkou příčnou čárku. Čárky neleží na jednom paprsku, ale šikmo (307°, 304°, 302°, 296° od vnějšího prstence dovnitř).
7. **Ukazatel, šipka ani rozdíl v inkoustu nejsou.** Dvě natažené ruce postav sahají k vnitřní kružnici na úhlech 37° a 215°, tedy těsně před koncem prvního a třetího opakování řady.

Jako nákres pomůcky, kde se proti značce čte slovo ze sousedního prstence, stránka neobstála. Jako tabulka značek (výčet sedmnácti značek a u něj text) obstojí dál; měření o tom nerozhoduje.

## 1. Střed, poloměry a úhly

Střed jsem hledal jako bod, při kterém je inkoust kružnic v radiálním profilu nejostřejší, a pak jsem každou kružnici dopasoval zvlášť.

| kružnice | poloměr (body) | střed (x, y) | odchylka od kružnice (body) | co odděluje |
|---|---|---|---|---|
| 1 | 514 | 1728, 1461 | 2,5 | vnitřní okraj čtvrtého prstence |
| 2 | 601 | 1728, 1460 | 2,6 | vnější okraj čtvrtého prstence |
| 3 | 677 | 1728, 1461 | 3,0 | vnitřní okraj třetího prstence |
| 4 | 783 | 1728, 1459 | 3,3 | vnější okraj třetího prstence |
| 5 | 871 | 1726, 1459 | 3,3 | vnitřní okraj druhého prstence |
| 6 | 971 | 1728, 1458 | 4,3 | vnější okraj druhého prstence |
| 7 | 1069 | 1728, 1457 | 4,2 | vnitřní okraj prvního prstence |
| 8 | 1180 | 1730, 1456 | 4,7 | vnější okraj prvního prstence |

- Společný střed je (1728, 1459). Středy jednotlivých kružnic se od něj liší nejvýš o 3 body, to je 0,3 % poloměru vnější kružnice. Tak přesně se od ruky nekreslí; kružnice jsou z kružítka a z jednoho vpichu.
- Mezi prstenci s písmem jsou tři prázdné pásy (poloměry 601 až 677, 783 až 871, 971 až 1069), široké 76, 88 a 98 bodů. Prstence s písmem jsou široké 87, 106, 100 a 111 bodů.
- Stránka je tedy osm kružnic, čtyři popsané pásy a tři prázdné mezi nimi. Prázdné pásy jsou skoro stejně široké jako popsané.

Úhly všech slov a znaků jsou v `data/f57v_prstence.tsv`: první prstenec 54 kusů (přepis jich má 47; sedm nejistých mezer přepisu je na skenu skutečná mezera a rozdělil jsem je), druhý 68 značek, třetí 31, čtvrtý 35. Úhel začátku a konce je okraj inkoustu po obvodu, čtený z narovnaného pásu s krokem 0,05°. Jeden stupeň je v prvním prstenci 19,5 bodu, ve čtvrtém 9,7 bodu.

Dřívější měření začátků řady (307°, 46°, 137°, 221° v `cisla.md`) se s tímhle shoduje na 1° až 2°: značka `o` začíná na 308,6°, 46,3°, 135,2° a 219,9°.

## 2. Zarovnání: co stojí proti každé značce

Pro každou z 68 značek beru úhel jejího středu a hledám, které slovo nebo znak ho v sousedním prstenci překrývá. Hvězdička znamená, že střed značky padl do mezery mezi slovy; uvedeno je nejbližší slovo.

Místo je zapsané jako opakování a pořadí v řadě (2.13 je třinácté místo druhého opakování).

| místo | značka | od | do | střed | první prstenec | třetí prstenec | čtvrtý prstenec |
|---|---|---|---|---|---|---|---|
| 1.1 | `o` | 308,6° | 310,1° | 309,3° | `v` | `daiin` | `v`* |
| 1.2 | `l` | 312,9° | 314,7° | 313,8° | `sal` | `daiin` | `l` |
| 1.3 | `d` | 318,1° | 320,2° | 319,2° | `y`* | `otey` | `r`* |
| 1.4 | `r` | 323,8° | 325,8° | 324,8° | `soeos` | `otey` | `r` |
| 1.5 | `v` | 328,6° | 331,0° | 329,8° | `soeos` | `ofchey` | `m` |
| 1.6 | `x` | 333,9° | 337,1° | 335,5° | `vs` | `ofchey` | `m`* |
| 1.7 | `k` | 339,6° | 341,6° | 340,6° | `ar` | `ofchey` | `aiin` |
| 1.8 | `m` | 342,9° | 347,1° | 345,0° | `okees` | `shes` | `aiin` |
| 1.9 | `f` | 348,0° | 352,1° | 350,1° | `okees` | `shes` | `aiin`* |
| 1.10 | `@169;v` | 354,1° | 359,3° | 356,7° | `soefchees`* | `o` | `d` |
| 1.11 | `t` | 1,7° | 5,7° | 3,7° | `soefchees` | `d` | `@170;` |
| 1.12 | `r` | 8,8° | 11,6° | 10,2° | `g` | `okeeod` | `c` |
| 1.13 | `@170;` | 15,8° | 17,8° | 16,8° | `sos` | `okeeod` | `f` |
| 1.14 | `@171;` | 20,9° | 26,4° | 23,6° | `okey` | `l` | `s` |
| 1.15 | `y` | 28,4° | 30,7° | 29,6° | `defo`* | `o`* | `y`* |
| 1.16 | `I` | 33,6° | 37,1° | 35,4° | `defo`* | `lkeeol` | `l` |
| 1.17 | `@172;` | 40,2° | 43,1° | 41,7° | `o` | `lkeeol` | `l`* |
| 2.1 | `o` | 46,2° | 48,1° | 47,2° | `rkedam` | `lkeeol`* | `k` |
| 2.2 | `l` | 50,5° | 52,5° | 51,5° | `rkedam` | `dkedar` | `x`* |
| 2.3 | `d` | 55,9° | 57,8° | 56,8° | `sh` | `dkedar` | `x` |
| 2.4 | `r` | 60,0° | 62,2° | 61,1° | `ofol`* | `dkedar` | `l` |
| 2.5 | `v` | 64,0° | 66,3° | 65,2° | `ofol` | `dkedar`* | `l`* |
| 2.6 | `x` | 69,7° | 72,3° | 71,0° | `sar` | `yf` | `r` |
| 2.7 | `k` | 74,8° | 77,4° | 76,1° | `sar`* | `yf`* | `@171;` |
| 2.8 | `m` | 77,4° | 81,5° | 79,5° | `ddal` | `aros` | `@171;` |
| 2.9 | `f` | 82,2° | 87,7° | 85,0° | `ddal` | `aros` | `@171;` |
| 2.10 | `@169;v` | 88,2° | 92,4° | 90,3° | `yty` | `s`* | `ar` |
| 2.11 | `t` | 93,5° | 97,0° | 95,3° | `yty`* | `y`* | `ar`* |
| 2.12 | `r` | 98,7° | 101,5° | 100,1° | `y`* | `y`* | `o` |
| 2.13 | `@170;` | 103,7° | 108,8° | 106,2° | `daiir` | `chedaiin` | `r` |
| 2.14 | `@171;` | 110,8° | 117,7° | 114,2° | `otey` | `chedaiin` | `a` |
| 2.15 | `y` | 119,9° | 122,0° | 121,0° | `otey`* | `chedaiin`* | `t` |
| 2.16 | `c` | 125,1° | 127,7° | 126,4° | `dshdy` | `k` | `l`* |
| 2.17 | `@172;` | 129,8° | 133,0° | 131,4° | `dshdy`* | `eeety` | `l`* |
| 3.1 | `o` | 135,2° | 137,3° | 136,3° | `dkals` | `eeety` | `s` |
| 3.2 | `l` | 139,2° | 141,9° | 140,6° | `dkals` | `eeety` | `s`* |
| 3.3 | `d` | 145,2° | 147,1° | 146,2° | `oty` | `x`* | `d` |
| 3.4 | `r` | 149,7° | 151,9° | 150,8° | `pchchy` | `x`* | `y`* |
| 3.5 | `v` | 153,7° | 156,3° | 155,0° | `pchchy` | `deeodal` | `y`* |
| 3.6 | `x` | 158,6° | 162,1° | 160,3° | `a` | `deeodal` | `dar`* |
| 3.7 | `k` | 164,3° | 167,4° | 165,9° | `opaiin`* | `deeodal` | `dar` |
| 3.8 | `m` | 167,5° | 171,9° | 169,7° | `opaiin` | `deeodal`* | `dar` |
| 3.9 | `p` | 172,7° | 177,8° | 175,2° | `opaiin`* | `vo` | `teodar` |
| 3.10 | `@169;v` | 178,3° | 183,1° | 180,7° | `dal`* | `tchor`* | `teodar` |
| 3.11 | `t` | 184,2° | 188,4° | 186,3° | `karody` | `tchor` | `teodar` |
| 3.12 | `r` | 189,5° | 191,8° | 190,7° | `karody` | `tchor` | `teodar` |
| 3.13 | `@170;` | 194,2° | 196,6° | 195,4° | `v`* | `tchor` | `teodar` |
| 3.14 | `@171;` | 197,8° | 204,2° | 200,9° | `r`* | `ch'` | `otodal`* |
| 3.15 | `y` | 206,2° | 208,0° | 207,1° | `okeey` | `kedar`* | `otodal` |
| 3.16 | `c` | 209,6° | 212,4° | 211,0° | `daram`* | `kedar` | `otodal` |
| 3.17 | `@172;` | 215,2° | 218,4° | 216,8° | `daram` | `kedar` | `otodal` |
| 4.1 | `o` | 219,8° | 221,7° | 220,8° | `daram`* | `kedar`* | `otodal` |
| 4.2 | `l` | 222,3° | 224,2° | 223,2° | `qokar` | `dal`* | `otodal` |
| 4.3 | `d` | 225,3° | 228,0° | 226,7° | `qokar` | `dal` | `sheky`* |
| 4.4 | `r` | 229,9° | 232,6° | 231,2° | `qokar` | `dal`* | `sheky` |
| 4.5 | `v` | 234,3° | 236,7° | 235,5° | `okal` | `@172;` | `sheky` |
| 4.6 | `x` | 237,8° | 241,1° | 239,4° | `okal`* | `@172;`* | `sheky` |
| 4.7 | `k` | 242,7° | 246,0° | 244,3° | `okal` | `daiin` | `sheky`* |
| 4.8 | `m` | 247,2° | 249,7° | 248,4° | `d` | `daiin` | `oteeody`* |
| 4.9 | `p` | 251,8° | 257,9° | 254,9° | `l` | `aiin`* | `oteeody` |
| 4.10 | `@169;v` | 258,2° | 263,1° | 260,6° | `shkeal` | `aiin` | `oteeody` |
| 4.11 | `t` | 264,4° | 269,2° | 266,8° | `shkeal` | `otal`* | `oteeody` |
| 4.12 | `r` | 272,2° | 274,6° | 273,4° | `dy`* | `otal` | `x` |
| 4.13 | `@170;` | 277,0° | 280,1° | 278,6° | `das` | `otal`* | `x`* |
| 4.14 | `@171;` | 281,2° | 287,9° | 284,6° | `k`* | `daro` | `l` |
| 4.15 | `y` | 289,9° | 291,9° | 290,9° | `sher` | `v`* | `l`* |
| 4.16 | `c` | 293,0° | 296,0° | 294,5° | `sher` | `v` | `o`* |
| 4.17 | `@172;` | 297,3° | 300,0° | 298,6° | `s` | `v`* | `o`* |

**Zarovnání pravidelné není.**

| | první prstenec | třetí prstenec | čtvrtý prstenec |
|---|---|---|---|
| kusů v prstenci | 54 | 31 | 35 |
| značek, jejichž střed padl do mezery | 20 z 68 | 22 z 68 | 23 z 68 |
| kusů, proti kterým nestojí žádná značka | 9 | 0 | 1 |
| kusů, proti kterým stojí právě jedna | 25 | 9 | 15 |
| kusů, proti kterým stojí dvě | 17 | 11 | 12 |
| kusů, proti kterým stojí tři a víc | 3 | 11 | 7 |
| průměrná vzdálenost středu značky od nejbližšího začátku slova | 1,96° | 3,33° | 3,67° |
| totéž při libovolném pootočení prstence (průměr přes 1440 pootočení) | 1,98° | 3,32° | 3,37° |
| podíl pootočení, kde je vzdálenost stejná nebo menší | 43 % | 57 % | 99 % |

- Kdyby byl prstenec tabulkou „značka → slovo“, stálo by proti každé značce jedno slovo a jeho začátek by ležel u značky. Nestojí: třetina značek míří do mezery, slova prvního prstence jsou hustší než značky (54 proti 68, ale nepravidelně) a slova třetího prstence řidší (31).
- Kontrola pootočením: prstenec nechám, jak je, a pootočím ho vůči značkám o 0,25° až 359,75°. Skutečná poloha není lepší než průměrné pootočení v žádném prstenci. Stejně vychází měření ke středům slov (83 %, 21 %, 81 %).
- Jen jednotlivé znaky: 21 jednotlivých znaků prvního prstence je od nejbližší značky v průměru 1,43° (při pootočení 1,39°), 11 znaků třetího 1,00° (1,39°; podíl stejně dobrých pootočení 9 %), 28 znaků čtvrtého 1,28° (1,39°; 25 %). Třetí prstenec je na hraně, ale 9 % u jedenácti znaků není nález.

## 3. Čtyři čtvrtiny: stejná značka, stejné slovo?

Pro každé ze sedmnácti míst řady čtyři slova, která proti němu stojí ve čtyřech opakováních.

![f57v, čtyři opakování řady; červené čárky značí začátky čtvrtin](../../images/cisla/f57v_ctvrtiny.jpg)

**První prstenec (vně):**

| místo | značka | 1. opakování | 2. opakování | 3. opakování | 4. opakování |
|---|---|---|---|---|---|
| 1 | `o` | `v` | `rkedam` | `dkals` | `daram` |
| 2 | `l` | `sal` | `rkedam` | `dkals` | `qokar` |
| 3 | `d` | `y` | `sh` | `oty` | `qokar` |
| 4 | `r` | `soeos` | `ofol` | `pchchy` | `qokar` |
| 5 | `v` | `soeos` | `ofol` | `pchchy` | `okal` |
| 6 | `x` | `vs` | `sar` | `a` | `okal` |
| 7 | `k` | `ar` | `sar` | `opaiin` | `okal` |
| 8 | `m` | `okees` | `ddal` | `opaiin` | `d` |
| 9 | `p` | `okees` | `ddal` | `opaiin` | `l` |
| 10 | `@169;v` | `soefchees` | `yty` | `dal` | `shkeal` |
| 11 | `t` | `soefchees` | `yty` | `karody` | `shkeal` |
| 12 | `r` | `g` | `y` | `karody` | `dy` |
| 13 | `@170;` | `sos` | `daiir` | `v` | `das` |
| 14 | `@171;` | `okey` | `otey` | `r` | `k` |
| 15 | `y` | `defo` | `otey` | `okeey` | `sher` |
| 16 | `c` | `defo` | `dshdy` | `daram` | `sher` |
| 17 | `@172;` | `o` | `dshdy` | `daram` | `s` |

**Třetí prstenec (uvnitř):**

| místo | značka | 1. opakování | 2. opakování | 3. opakování | 4. opakování |
|---|---|---|---|---|---|
| 1 | `o` | `daiin` | `lkeeol` | `eeety` | `kedar` |
| 2 | `l` | `daiin` | `dkedar` | `eeety` | `dal` |
| 3 | `d` | `otey` | `dkedar` | `x` | `dal` |
| 4 | `r` | `otey` | `dkedar` | `x` | `dal` |
| 5 | `v` | `ofchey` | `dkedar` | `deeodal` | `@172;` |
| 6 | `x` | `ofchey` | `yf` | `deeodal` | `@172;` |
| 7 | `k` | `ofchey` | `yf` | `deeodal` | `daiin` |
| 8 | `m` | `shes` | `aros` | `deeodal` | `daiin` |
| 9 | `p` | `shes` | `aros` | `vo` | `aiin` |
| 10 | `@169;v` | `o` | `s` | `tchor` | `aiin` |
| 11 | `t` | `d` | `y` | `tchor` | `otal` |
| 12 | `r` | `okeeod` | `y` | `tchor` | `otal` |
| 13 | `@170;` | `okeeod` | `chedaiin` | `tchor` | `otal` |
| 14 | `@171;` | `l` | `chedaiin` | `ch'` | `daro` |
| 15 | `y` | `o` | `chedaiin` | `kedar` | `v` |
| 16 | `c` | `lkeeol` | `k` | `kedar` | `v` |
| 17 | `@172;` | `lkeeol` | `eeety` | `kedar` | `v` |

Shody počítám přes všech šest dvojic čtvrtin a sedmnáct míst, tedy 102 dvojic slov. Kontrola: čtvrtiny vůči sobě posunu o 1 až 16 míst, takže proti sobě stojí slova od různých značek.

| | stejné slovo | stejný první znak | stejný poslední znak |
|---|---|---|---|
| první prstenec, bez posunu | **0** | **13** | **13** |
| první prstenec, posuny 1 až 16: průměr (rozsah) | 0,25 (0 až 1) | 13,1 (9 až 17) | 12,0 (6 až 17) |
| třetí prstenec, bez posunu | **0** | **13** | **2** |
| třetí prstenec, posuny 1 až 16: průměr (rozsah) | 0,7 (0 až 3) | 8,9 (4 až 19) | 10,8 (5 až 16) |

Všechny posuny (počet shod ze 102; pořadí: stejné slovo / stejný první znak / stejný poslední znak):

| posun | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| první prstenec | 0/13/13 | 1/16/17 | 1/17/14 | 0/14/9 | 0/10/7 | 0/9/11 | 0/9/13 | 0/13/15 | 0/13/16 | 1/14/14 | 0/16/6 | 0/13/7 | 1/14/13 | 0/14/13 | 0/13/16 | 0/13/13 | 0/11/8 |
| třetí prstenec | 0/13/2 | 3/19/6 | 3/17/6 | 1/14/5 | 0/10/8 | 1/9/13 | 2/11/15 | 1/7/16 | 0/7/14 | 0/6/8 | 0/4/8 | 0/4/14 | 0/5/16 | 0/7/16 | 0/7/13 | 0/6/7 | 0/9/7 |

- **Shoda není.** Bez posunu nevychází víc shod než s posunem. V prvním prstenci je to přesně průměr posunů. Ve třetím je stejný začátek o něco nad průměrem (13 proti 8,9, ale posuny 1 až 3 dávají 14 až 19) a stejný konec hluboko pod ním (2 proti 10,8).
- Shody v začátku dělá to, že většina slov začíná na `o`, `d` nebo `s`; to není vlastnost zarovnání.
- „Stejné slovo“ při posunu vzniká hlavně tak, že jedno dlouhé slovo leží přes hranici čtvrtin a stojí proti značkám dvou opakování (`eeety` proti 2.17 a 3.1; `kedar` proti 3.15 až 4.1). Je to totéž slovo na stránce, ne opakování.
- Čtyři opakování řady tedy nenesou čtyři opakování textu. Text prvního a třetího prstence běží dokola jako souvislý řádek.

## 4. Čtvrtý prstenec

Na skenu čtu 35 kusů: `o v l r m aiin d @170; c f s y l k x l r @171; ar o r a t l s d y dar teodar otodal sheky oteeody x s l`. Jednotlivých znaků je 28, slov 7 (`aiin`, `ar`, `dar`, `teodar`, `otodal`, `sheky`, `oteeody`). Posledních pět slov stojí za sebou mezi 161° a 269° a zabírají skoro celou třetí a čtvrtou čtvrtinu; jednotlivé znaky jsou v první a druhé čtvrtině a pak tři na konci.

![f57v, jednotlivé znaky čtvrtého prstence na skenu](../../images/cisla/f57v_ctvrty_prstenec.jpg)

- **Opakovaná řada v něm není.** Jediná dvojice, která se vrací, je `l r` (dvakrát; potřetí `l` a znak, který přepis čte `s` nebo `r`). Trojice se neopakuje žádná.
- **Pořadí druhého prstence nedrží.** Místa jeho znaků v řadě sedmnácti jsou 1, 5, 2, 4, 8, 3, 13, 16, 9, 15, 2, 7, 6, 2, 4, 14, 1, 4, 11, 2, 3, 15, 6, 2. Nejdelší kus ve vzestupném pořadí má tři znaky.
- **Zásoba znaků je táž.** Z 28 jednotlivých znaků jich 24 stojí i v druhém prstenci, včetně vzácných `@170;`, `@171;`, `x`, `v`, `c`. Mimo zásobu jsou `s` (třikrát; přepis váhá mezi `s` a `r`) a `a`.
- **Proti značkám druhého prstence nestojí.** Střed znaku čtvrtého prstence je od středu nejbližší značky v průměru 1,28°; při libovolném pootočení 1,39° (podíl stejně dobrých pootočení 25 %). Stejný znak nad sebou stojí čtyřikrát z 35 (`l` na 315°, `r` na 323°, `y` na 31°, `d` na 146°); při sedmnácti značkách je to počet, jaký dá náhoda.
- Čtvrtý prstenec je v první polovině řidší než druhý: 27 kusů na prvních 215° dává rozteč 8,0°, druhý prstenec má 5,3°. Jeden znak proti jedné značce tedy stát nemůže.

## 5. Rozestupy značek, pomocné čáry, začátek

Rozteče středů sousedních značek druhého prstence, po čtvrtinách:

| opakování | začátek `o` | rozteče středů (°) | průměr | celý úsek |
|---|---|---|---|---|
| 1 | 308,6° | 4,5 5,3 5,6 5,0 5,7 5,1 4,4 5,1 6,6 7,0 6,5 6,6 6,8 5,9 5,8 6,3 5,5 | 5,77° | 97,8° |
| 2 | 46,3° | 4,3 5,3 4,3 4,0 5,8 5,1 3,4 5,5 5,4 5,0 4,8 6,1 8,0 6,7 5,5 5,0 4,8 | 5,27° | 89,1° |
| 3 | 135,2° | 4,3 5,6 4,6 4,2 5,3 5,6 3,8 5,5 5,5 5,6 4,3 4,7 5,6 6,2 3,9 5,8 3,9 | 5,03° | 84,5° |
| 4 | 219,9° | 2,5 3,4 4,6 4,2 3,9 4,9 4,1 6,4 5,7 6,2 6,6 5,2 6,0 6,4 3,6 4,1 10,7 | 4,87° | 88,6° |

- **Rovnoměrné to není.** Při 68 stejných dílcích by rozteč byla 5,29°. Skutečná kolísá od 2,5° do 8,0° (směrodatná odchylka 1,0°; poslední rozteč 10,7° je mezera před začátkem). Středy značek se od pravidelné mřížky odchylují až o 9,6° (střední odchylka 4,4°), tedy skoro o dva dílky.
- **Rozteč určuje šířka znaku.** Široké znaky (`p` 4,1° až 6,1°, `@169;v` 4,2° až 5,2°, `@171;` 5,6° až 7,0°) mají kolem sebe větší rozteč, úzké (`o` 1,6° až 2,2°, `y`, `d`) menší; korelace rozteče se šířkou sousedních znaků je 0,59. Mezera mezi okraji znaků kolísá méně než rozteč středů (odchylka 0,93° proti 1,02° při průměru 2,0° proti 5,2°). Tak vypadá psaní znak za znakem s odhadovanou mezerou, ne vynášení na předem rozměřené dílky.
- **Hustota se mění po čtvrtinách.** První opakování je roztažené (průměrná mezera 2,7°), další jsou hustší (1,9°, 1,7°, 1,5°) a čtvrté začíná nejtěsněji (rozteče 2,5° a 3,4°). Na konci přesto zbylo 8,6° volného místa před začátkem. Písař tedy začal zeširoka, pak šetřil a nakonec mu místo zbylo.
- **Hranice čtvrtin nejsou po 90°.** Začátky jsou od sebe 97,8°, 89,1°, 84,5° a 88,6°. Kdyby čtvrtiny byly rozměřené, byly by stejné.
- **Dělicí čárky, tečky ani vpichy na obvodu nevidím.** V prázdných pásech mezi prstenci není nic. V druhém prstenci jsou tečky jen jako součást znaku `@170;` (dvě tečky nad háčkem). Pomocné paprsky od středu nejsou.

**Značka začátku:**

![f57v, místo začátku narovnané do pásu, 284° až 316°, všechny čtyři prstence pod sebou; u začátku každého prstence krátká příčná čárka](../../images/cisla/f57v_zacatek.jpg)

| prstenec | čárka na úhlu | první kus za ní | mezera mezi koncem a začátkem textu |
|---|---|---|---|
| 1 | 307,3° (tenká, přes celý pás) | `v` na 308,3° | 2,2° |
| 2 | 303,5° až 304° (bledá, svislá) | `o` na 308,6° | 8,6° |
| 3 | 301° až 303° (šikmá, tmavší) | `daiin` na 305,7° | 10,1° |
| 4 | 296° až 297° (krátká, u vnější kružnice) | `o` na 298,9° | 10,5° |

Každý prstenec má vlastní čárku a ty neleží na jednom paprsku: jdou šikmo, od 307° vně po 296° uvnitř. Je to oddělení konce a začátku řádku, jaké písař dělá i v jiných kruhových textech rukopisu, ne ryska pro nastavení. Vně kruhu u začátku prvního prstence stojí slovo `dairal` (lokus `f57v.1`).

## 6. Střed a postavy

![f57v, střed kruhu s úhlovou stupnicí po 10°; červený kroužek uprostřed je spočtený střed kružnic](../../images/cisla/f57v_stred.jpg)

**Střed.** Uprostřed je obrys o osmi lalocích a v něm malý kroužek (průměr asi 40 bodů) s tečkou. Tečka leží na (1741, 1443), tedy 21 bodů vpravo nahoře od spočteného středu kružnic. Střed kružnic padá na levý dolní okraj kroužku, ne na tečku. Tečka tedy vpich kružítka není; jestli je vpich pod čárou kroužku, ze skenu nepoznám.

**Postavy.** Poloha hlavy a rukou (úhel a vzdálenost od středu v bodech; vnitřní kružnice má poloměr 514):

| postava | hlava | jedna ruka | druhá ruka |
|---|---|---|---|
| horní (zezadu, rozježené vlasy) | 12°, 250 | natažená vpravo, dlaň na 37°, poloměr 464, prsty těsně pod vnitřní kružnicí | svěšená, dlaň na 310°, poloměr 248, prsty dolů |
| pravá (z profilu) | 95°, 350 | drží kulatý předmět na 119°, poloměr 257 | není vidět; od hlavy vede tenká čára ke kružnici na 78° |
| dolní (z profilu, dlouhé vlasy) | 178°, 340 | zvednutá, dlaň na 137°, poloměr 276, prsty ke středu | natažená vlevo, dlaň na 215°, poloměr 463, prsty ke kružnici |
| levá (tvář vzhůru) | 273°, 380 | natažená dolů, dlaň na 236°, poloměr 367 | není vidět |

- **Dvě ruce sahají k vnitřní kružnici:** horní postava na 37° a dolní na 215°. Ve čtvrtém prstenci je nad nimi znak `l` (35° až 41°) a slovo `otodal` (203° až 224°). Ve druhém prstenci je na 34° až 43° šestnácté a sedmnácté místo prvního opakování a na 215° až 218° sedmnácté místo třetího opakování. Obě ruce tedy míří 3° až 6° před konec opakování řady, a jsou přesně proti sobě (178° od sebe). Pravá a levá postava takovou ruku nemají. Dvě shody ze dvou jsou málo; při okně 8° kolem hranice vyjde taková dvojice náhodou asi ve 3 % případů, a hledal jsem ji až po prohlédnutí obrázku.
- **Žádná ruka nesahá na druhý prstenec** ani přes vnitřní kružnici. Nic v rukou nevypadá jako ukazovátko; předmět v ruce pravé postavy je kulatý, bez stopky.

**[Osm nápisů](../popisky/f57v.md)** je dvojího druhu a v přepisu to odpovídá značkám `@Ro` a `@L0`:

| nápis | lokus | poloha | směr | k čemu míří |
|---|---|---|---|---|
| `ara?arar` | f57v.11 | 57°, poloměr 126 až 337 | paprsek od středu | druhý prstenec: `d` (2.3) na 56° až 58°; první: `sh`; čtvrtý: `x` |
| `okeely` | f57v.12 | 135°, poloměr 105 až 235 | paprsek od středu | končí u zvednuté ruky dolní postavy (137°) a u předmětu pravé postavy; druhý prstenec: `o` (3.1) na 135° až 137° |
| `ocfhor okear` | f57v.13 | 217° až 232°, poloměr 100 až 356 | paprsek od středu | končí u ruky levé postavy (236°); druhý prstenec: `d`, `r` (4.3, 4.4) |
| `ark[a:o]ldy` | f57v.10 | 330° až 338°, poloměr 119 až 262 | paprsek od středu, bledý | končí u svěšené ruky horní postavy (310°); druhý prstenec: `v`, `x` (1.5, 1.6) |
| `otodara[g:m]` | f57v.6 | 43° až 72°, poloměr 450 až 475 | po obvodu, uvnitř vnitřní kružnice | začíná u natažené ruky horní postavy |
| `oparairdly` | f57v.7 | 124° až 156°, poloměr 440 až 460 | po obvodu | mezi pravou a dolní postavou |
| `olkeedal` | f57v.8 | 196° až 226°, poloměr 385 až 395 | po obvodu | nad nataženou rukou dolní postavy |
| `otardaly` | f57v.9 | 255° až 306°, poloměr 220 až 270 | po obvodu | u hlavy levé postavy |

- Paprskovité nápisy jsou čtyři, ne osm; další čtyři běží po obvodu. Přiřazení lokusů k nápisům je podle délky a tvaru slov a u `ark[a:o]ldy` vylučovací metodou.
- Paprsky leží na úhlopříčkách (57°, 135°, 225°, 334°), v mezerách mezi postavami. Hranice opakování řady jsou na 45°, 134°, 219° a 304°. Dva paprsky hranici trefují (135° a 225° s odchylkou 1° a 6°), dva ne (57° je o 12° dál, 334° o 30°). **Na určité značky namířené nejsou:** pokaždé je to jiné místo řady (2.3, 3.1, 4.3 až 4.4, 1.5 až 1.6).
- Tři ze čtyř paprsků končí u ruky některé postavy. Vypadají jako popisky rukou nebo postav, ne jako ručičky ukazující na stupnici.

## 7. Návod k použití?

- **Šipka ani ukazatel:** nic. Žádná čára nevede od středu k prstencům, žádný znak nevyčnívá přes kružnici ven nebo dovnitř tak, aby ukazoval na sousední prstenec. Dlouhý spodní tah znaku `m` ve čtvrtém prstenci (324° až 334°) splývá s paží horní postavy; je to dotyk dvou čar, ne značka.
- **„Tady začni“:** příčné čárky u začátku každého prstence (bod 5) a slovo `dairal` vně kruhu na 300° až 305°. Čárky nejsou zarovnané, takže společný výchozí paprsek chybí.
- **Inkoust:** rozdíl mezi prstenci není. Tmavost nejtmavší desetiny inkoustu (o kolik je tmavší než pergamen kolem, ve stupních šedi): první prstenec 86, druhý 83, třetí 78, čtvrtý 80. Po čtvrtinách kolísá víc než mezi prstenci (první prstenec 96, 87, 74, 77; druhý 82, 88, 87, 73), a to ve všech prstencích stejným směrem: levá dolní část kruhu je bledší. Je to stav stránky, ne druhý inkoust. Kružnice jsou tenčí a bledší než písmo, jak bývá u kružítka s perem.
- **Velikost a váha značek:** značky druhého prstence nejsou psané jinak než písmo vedle. Jsou vysoké 23 až 90 bodů (průměr 57), slova prvního prstence 41 až 102 (průměr 84), tmavost 76 proti 82.
- **Otočné části:** nic na stránce nenaznačuje, že by se některý prstenec měl otáčet (žádný výřez, okénko, jazýček, osa). Prázdné pásy mezi prstenci jsou jediná věc, která by se k dělení na kotouče hodila; stejně dobře jsou to jen linky řádků.

## 8. Položky „značky → slovo“ v prvním a třetím prstenci

V prvním a třetím prstenci stojí jednotlivé znaky po jednom až třech a za nimi slovo. Položky jsou v `data/f57v_polozky.tsv`; sloupec `zdroj` říká, jestli je položka z přepisu, nebo jestli ji přidávám podle skenu (přepis tam má nejistou mezeru).

| prstenec | značky | slovo | značky od | slovo do | začíná první značkou | končí poslední | značky řady u značek | značky řady u slova | zdroj |
|---|---|---|---|---|---|---|---|---|---|
| 1 | `v` | `saly` | 308,2° | 321,0° | ne | ne | 1.1 `o` | 1.2 `l`, 1.3 `d` | přepis |
| 1 | `o d` | `soefchees` | 351,2° | 5,6° | ne | ne | mezera | 1.11 `t` | přepis |
| 1 | `f o` | `rkedam` | 37,0° | 52,5° | ne | ne | 1.17 `@172;` | 2.1 `o`, 2.2 `l` | přepis |
| 1 | `sh` | `ofol` | 55,4° | 67,2° | ne | ne | 2.3 `d` | 2.5 `v` | přepis |
| 1 | `s y` | `daiir` | 96,2° | 111,6° | ne | ne | 2.12 `r` | 2.13 `@170;` | přepis |
| 1 | `a r` | `opaiin` | 158,6° | 174,7° | ne | ne | 3.6 `x` | 3.8 `m` | přepis |
| 1 | `d o l` | `shkeal` | 248,2° | 268,1° | ne | ano | 4.8 `m`, 4.9 `p` | 4.10 `@169;v`, 4.11 `t` | přepis |
| 1 | `o k` | `sher` | 281,6° | 295,9° | ne | ne | 4.14 `@171;` | 4.15 `y`, 4.16 `c` | přepis |
| 3 | `o d` | `okeeod` | 355,6° | 20,1° | ano | ano | 1.10 `@169;v`, 1.11 `t` | 1.12 `r`, 1.13 `@170;` | přepis |
| 3 | `l o` | `lkeeol` | 21,7° | 45,9° | ano | ne | 1.14 `@171;` | 1.16 `I`, 1.17 `@172;` | přepis |
| 3 | `s y` | `chedaiin` | 90,8° | 120,0° | ne | ne | 2.11 `t` | 2.13 `@170;`, 2.14 `@171;` | přepis |
| 3 | `k` | `eeety` | 124,2° | 141,6° | ne | ne | 2.16 `c` | 2.17 `@172;`, 3.1 `o`, 3.2 `l` | přepis |
| 3 | `x` | `deeodal` | 146,8° | 169,1° | ne | ne | mezera | 3.5 `v`, 3.6 `x`, 3.7 `k` | přepis |
| 3 | `ch'` | `kedar` | 198,9° | 220,3° | ne | ne | 3.14 `@171;` | 3.16 `c`, 3.17 `@172;` | přepis |
| 3 | `@172;` | `daiin` | 233,2° | 253,3° | ne | ne | 4.5 `v` | 4.7 `k`, 4.8 `m` | přepis |
| 1 | `y` | `soeos` | 319,2° | 330,8° | ne | ne | mezera | 1.4 `r`, 1.5 `v` | sken |
| 1 | `l g` | `sos` | 6,0° | 20,5° | ne | ne | 1.12 `r` | 1.13 `@170;` | sken |
| 1 | `v r` | `okeey` | 195,5° | 209,3° | ne | ne | mezera | 3.15 `y` | sken |
| 1 | `s` | `aiin` | 297,6° | 306,1° | ne | ne | 4.17 `@172;` | mezera | sken |
| 3 | `v` | `daiin` | 292,4° | 314,8° | ne | ne | 4.16 `c` | 1.1 `o`, 1.2 `l` | sken |

**(a) Jsou znaky opravdu oddělené?** Ano. Uvnitř slov jsou mezery mezi písmeny do 0,6°. Mezery kolem jednotlivých znaků jsou stejné jako mezery mezi slovy:

| | první prstenec | třetí prstenec | čtvrtý prstenec |
|---|---|---|---|
| mezera u jednotlivého znaku, průměr | 1,78° (35 bodů) | 3,57° (45 bodů) | 3,29° (32 bodů) |
| mezera mezi dvěma slovy, průměr | 2,18° (43 bodů) | 2,79° (36 bodů) | 4,37° (43 bodů) |
| výška jednotlivých znaků, průměr | 67 bodů | 60 bodů | 54 bodů |
| výška slov, průměr | 84 bodů | 72 bodů | 64 bodů |
| tmavost jednotlivých znaků | 82 | 81 | 79 |
| tmavost slov | 82 | 75 | 70 |

- Čtení přepisovatele to není, mezery jsou na skenu. Tři místa jsou těsná: `f` a `o` před `rkedam` (mezera 0,3°, mohlo by to být slovo `fo`), `l` hned za `soefchees` (0,35°) a `s` před `aiin` (0,15°, nejspíš jedno slovo `saiin`).
- Jinak psané nejsou. Jednotlivé znaky jsou nižší než slova jen proto, že slovo má skoro vždy aspoň jedno vysoké písmeno. Tmavší nejsou v prvním prstenci vůbec, ve třetím a čtvrtém o 6 až 9 stupňů, což je uvnitř kolísání slovo od slova.
- Přepis píše ve třetím prstenci `yf` jako jedno slovo; na skenu je mezi `y` a `f` mezera 1,3°, takže to mohou být dva jednotlivé znaky před `aros`. Slovo `vo` na 173° až 179° jsou na skenu tři drobné tahy s mezerami a také může jít o jednotlivé znaky.

**(b) Stojí položky se stejnými značkami nad sebou?**

![f57v, první až třetí prstenec na 343° až 25° a na 83° až 125°: nahoře značky o d v prvním i třetím prstenci, dole značky s y v prvním i třetím prstenci](../../images/cisla/f57v_od_sy.jpg)

| skupina | první prstenec | třetí prstenec | posun | druhý prstenec mezi nimi |
|---|---|---|---|---|
| `o d` | 351,3° až 355,5°, pak `soefchees` | 355,6° až 4,0°, pak `okeeod` | 4,4° | 1.10 `@169;v`, 1.11 `t` |
| `s y` | 96,3° až 101,9°, pak `daiir` | 90,9° až 99,0°, pak `chedaiin` | 5,4° | 2.11 `t`, 2.12 `r` |
| `v` | 308,3° až 310,1° (první znak prstence) | 292,4° až 295,6° (poslední znak prstence) | 15,9° | u začátku |

- **Ano, obě víceznakové skupiny, které mají první a třetí prstenec společné, stojí skoro nad sebou**, s posunem 4° a 5°. Navíc obě leží u téhož místa řady (desáté až dvanácté), jednou v prvním a jednou ve druhém opakování: od začátku svého opakování jsou vzdálené 43° a 50° (první prstenec) a 47° a 45° (třetí prstenec).
- Náhodou by dvě dané dvojice stály obě do 6° od sebe asi jednou z tisíce. Hledal jsem to ale až na pokyn, že skupiny jsou stejné, takže to číslo berte volně. Je to nejsilnější vazba mezi prstenci, kterou stránka má.
- Ve třetím a čtvrtém opakování na témže místě řady nic takového není (první prstenec tam má slova `dal`, `karody` a `shkeal`; třetí `vo`, `tchor` a `aiin`).
- **Obecně ne.** Z osmi skupin značek třetího prstence mají čtyři nějakou skupinu prvního prstence do 7° (`o d`, `s y`, `ch'` pod `v r`, `v` u `s`), čtyři ji mají 13° až 35° daleko. Při dvanácti skupinách v prvním prstenci by náhodou vyšly asi tři z osmi.

**(c) Které značky druhého prstence stojí u položek?** Jsou ve sloupcích „značky řady u značek“ a „značky řady u slova“ v tabulce nahoře. Pravidlo v tom není: skupina značek položky stojí pokaždé u jiného místa řady (1, 3, 5, 6, 8 až 9, 10 až 11, 12, 14, 16, 17) a nikdy u značky stejného tvaru. Čtyři skupiny z dvaceti míří do mezery mezi značkami.

**(d) Začíná slovo první značkou skupiny a končí poslední?**

| | začíná první značkou | končí poslední značkou | obojí |
|---|---|---|---|
| 15 položek z přepisu | 2 (`okeeod`, `lkeeol`) | 2 (`okeeod`, `shkeal`) | 1 (`okeeod`) |
| totéž, slova zamíchaná mezi položkami (průměr ze 100 000) | 1,40 | 0,86 | 0,33 |
| podíl zamíchání se stejným nebo vyšším počtem | 42 % | 21 % | 30 % |
| 20 položek (s těmi podle skenu) | 2 | 2 | 1 |
| totéž zamíchané | 1,75 | 1,20 | 0,40 |
| podíl zamíchání se stejným nebo vyšším počtem | 54 % | 34 % | 34 % |

- **Neplatí.** `[o][d] okeeod` je jediná položka, kde to sedí celé, a `[l][o] lkeeol` sedí napůl (začíná `l`, končí `ol`, tedy obě značky v obráceném pořadí na konci). Obě stojí hned za sebou ve třetím prstenci na 356° až 46°. Ostatních třináct položek z přepisu vazbu nemá a zamíchání dává stejný počet shod ve 21 % až 42 % případů.
- Ty dvě položky vedle sebe jsou přesto nápadné: dvě šestiznaková slova stejné stavby (`okeeod`, `lkeeol`), každé uvedené dvojicí značek, z nichž se skládá jeho okraj. Na jedné stránce se to nedá oddělit od náhody.

## Čím si nejsem jistý

- **Úhly okrajů slabých znaků.** Šestnácté a sedmnácté místo řady ve třetím a čtvrtém opakování (`c` na 210° a 294°, `@172;` na 298°) jsou tak bledé, že automatické hledání inkoustu našlo jen kus; rozsah jsem dal od oka s chybou asi 1°. Ostatní okraje mají chybu do 0,3°.
- **Dělení na slova.** Kde přepis píše nejistou mezeru, řídil jsem se skenem. Hranice `k` a `m` ve druhém opakování (75° až 82°) a `r` a `m` ve čtvrtém prstenci (321° až 335°) jsou odhad, protože dlouhý tah `m` zabíhá pod sousední znak.
- **„Proti značce“ je volba.** Beru střed značky a slovo, které ho překrývá. Jiná pravidla (začátek značky, největší překryv) dají u značek v mezeře jiné slovo. Závěr bodu 2 a 3 na tom nestojí, protože kontrola pootočením a posunem používá totéž pravidlo.
- **Dvojice `o d` a `s y` nad sebou.** Je to pozorování po nápovědě, na dvou případech. Neumím říct, jestli je to zbytek zarovnání, které písař jinde nedodržel, nebo náhoda.
- **Ruce na 37° a 215°.** Dvě ruce, dvě shody s koncem opakování, hledáno po prohlédnutí. Bledá ruka dolní postavy je na skenu těžko vidět a její polohu znám s chybou asi 3°.
- **Přiřazení lokusů f57v.6 až f57v.13 k nápisům** jsem dělal podle podoby slov na skenu, ne podle souřadnic v přepisu. U bledého `ark[a:o]ldy` čitelnost nestačí.
- **Vpich kružítka.** Sken je JPEG a ve středu má šum; vpich pod čárou středového kroužku by vidět nebyl.
- **Stupnice v bodech.** Rozměry jsou v bodech skenu; na milimetry jsem nepřepočítával.
- **Tmavost inkoustu** měřím jako rozdíl proti rozmazanému okolí; zelený průsvit z druhé strany listu ji ve čtvrtém prstenci a v levé dolní části kruhu zkresluje o několik stupňů.
