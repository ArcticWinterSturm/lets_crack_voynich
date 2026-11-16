# Okna po prstenci a sousední položky jako dvojice znaků (16. 11. 2026)

Ptáme se pořád na totéž: jak se kolo f57v prakticky používá. Dnes drží slabě dvě věci: slova psaná oknem přes hranici položek na prstenci 1, a to, že samostatné `o` a `a` na prstenci 1 a skupina `d`·`y`·`d`·`as` na prstenci 4 stojí tak, že se sousedem dávají nejčastější dvojice znaků textu. Poloha kola ani šev nevyšly.

Zápis je od agentky kola. Text jsou čtyři stránky v RemoteFoxově čtení (f66r, f58r, f49v, f85r1) a zbytek rukopisu v přepisu ZL po jazycích A a B, dohromady 34 214 slov; lavice s vysokým znakem je čtená jako holý vysoký znak. Srovnává se s týmž prstencem, jehož položky stojí v jiném pořadí, a s tím, co dají samotné četnosti znaků.

## 1. Okno nehledí na konec položky

Okno je souvislý běh znaků po prstenci mezi dvěma nitěmi. Dosud jsme kus slova vždy řezali z jedné položky; okno smí vzít konec jedné položky a začátek sousední. Co přečte, pak závisí na tom, které položky spolu sousedí.

Na prstenci 1 to vypadá takhle:

| sousedé na prstenci 1 | okno přes hranici | slova, která ho potřebují |
|---|---|---|
| `o` · `rkedam` | `or` | `chor`, `shor`, `dor`, `cheor`, `tor`, `kor` |
| `l` · `shkeal` | `lsh` | `lshey`, `lsheey`, `lshy`, `lshed` |
| `o` · `l` · `shkeal` | `olsh` | `olshey`, `olsheey`, `olshy` |
| `d` · `o` · `l` · `shkeal` | `dolsh` | `dolshy`, `dolsheey`, `dolshed` |
| `k` · `sher` | `ksh` | `kshy`, `kshey`, `kshedy`, `ksheody` |
| `o` · `k` · `sher` | `oksh` | `okshy`, `okshey`, `okshedy` |

Okna `lsh-`, `olsh-` a `dolsh-` končí na témž místě, za `sh` položky `shkeal`, a začínají o jeden, dva a tři znaky dřív. Stejně `ksh-` a `oksh-` před `sher`. Slovo s přilepeným znakem vpředu tu vypadá jako totéž okno, jen začaté dřív.

Prstenec 1 se takhle čte jen jedním směrem, tím, kterým jsou psané jeho položky; pozpátku nic.

| | typů slov psaných jen přes hranici | jiná pořadí položek (200) | pořadí s aspoň tolika |
|---|---|---|---|
| prstenec 1, všechen text | 362 | 233,1 (136 až 331) | 0 z 200 |
| prstenec 1, čtyři stránky | 45 | 24,2 (6 až 42) | 0 z 200 |
| prstenec 1, jazyk A | 187 | 112,5 (57 až 198) | 1 z 200 |
| prstenec 1, jazyk B | 232 | 148,2 (85 až 234) | 1 z 200 |
| prstenec 1 čtený pozpátku | 190 | 227,7 (117 až 382) | 160 z 200 |
| prstenec 3, všechen text | 279 | 231,7 | 33 z 200 |

Prstenec 4 touhle měrou nevyčnívá (132 proti 141,7). Zbytek: [ring_windows](../../data/results/2026-11-16_ring_windows/README.md), [I327](../../data/results/2026-11-16_ring_windows/README.md).

## 2. Sousední položky dávají dvojice, které text píše uvnitř slova

Hranice dvou sousedních položek je dvojice znaků: poslední znak jedné položky a první znak další. Ptáme se, jestli text tu dvojici píše uvnitř slova častěji, než by vyšlo jen z toho, jak časté jsou ty dva znaky každý zvlášť.

**Prstenec 1.** Samostatné položky `o` a `a` stojí před položkami, které začínají na `k`, `l`, `r`, `d`: `o`·`k`, `o`·`l`, `a`·`r`, `o`·`rkedam`, `o`·`d`. Dohromady dávají `ok` (5 671× uvnitř slova), `ol` (5 067×), `ar` (2 809×), `or` (2 440×), `od` (1 946×), tedy nejčastější dvojice textu vůbec.

**Prstenec 4.** Platí to pro jedno místo: skupinu samostatných položek `d` · `y` · `d` · `as`. Její hranice dávají `dy` (6 350× uvnitř slova) a `da` (3 625×). Na prstenci 1 stojí totéž jako jedna položka `dydas`; co je tam jedno slovo, je na prstenci 4 rozepsané po znacích.

| hranice uvnitř slova, všechen text | text píše | ze samotných četností znaků | poměr | týž poměr při jiném pořadí položek | pořadí s aspoň takovým (z 1 000) |
|---|---|---|---|---|---|
| prstenec 1 | 23 975 | 11 033 | 2,17 | 0,91 (0,28 až 2,47) | 3 |
| prstenec 4 | 13 518 | 5 115 | 2,64 | 1,20 (0,21 až 2,94) | 4 |
| prstenec 3 | 13 969 | 8 225 | 1,70 | 1,06 (0,28 až 2,56) | 86 |

Prstenec 1 drží v každé části textu zvlášť (poměr 1,99 na čtyřech stránkách, 2,37 v jazyce A, 2,12 v jazyce B; 2, 4 a 7 z 1 000). Prstenec 4 na čtyřech stránkách a v jazyce B (2,26 a 2,90; 3 a 4 z 1 000), v jazyce A slabě (2,10; 61 z 1 000). O dvě položky dál nic.

Kolik toho stojí na pár hranicích, ukazuje sonda mimo repo (agentka kola 16. 11.): nejčastější hranice se sloučí do jedné položky, takže dvojice přestane být hranicí.

| | jak je nakreslený | bez nejčastější hranice | bez dvou | bez tří |
|---|---|---|---|---|
| prstenec 1 (postupně bez `ok`, `ol`, `ar`) | 2,17 (3 z 1 000) | 1,92 (5) | 1,63 (31) | 1,39 (105) |
| prstenec 4 (postupně bez `dy`, `da` a třetí) | 2,64 (4 z 1 000) | 1,89 (85) | 1,28 (396) | 1,02 (498) |

U prstence 1 to drží po odebrání dvou hranic, po třech už ne. U prstence 4 to stojí celé na `dy` a `da`. Zbytek: [ring_windows](../../data/results/2026-11-16_ring_windows/README.md), [I328](../../data/results/2026-11-16_ring_windows/README.md).

## 3. Co nevyšlo: šev na prstenci 4

Zkoušené tvrzení: hranice položek prstence 4 je šev dvou slov, tedy slovo končí posledním znakem jedné položky a další začíná prvním znakem sousední (`-y o-` 2 503×, `-y d-` 1 445×, `-r o-` 1 299×, `-l o-` 996×, `-n d-` 445×). Proti jinému pořadí položek to vyčnívalo (9 762 proti 6 601, 13 z 1 000).

Kontrola proti četnostem znaků to nepotvrdila. Text píše ty švy 9 762krát; jen z toho, kolik slov končí na daný znak a kolik začíná na druhý, vychází 9 344. Poměr 1,04, při jiném pořadí položek 0,99 (0,70 až 1,38), aspoň tolik má 299 z 1 000.

Zbývá užší věc: na prstenci 4 stojí znaky, kterými slova končí (`y`, `r`, `l`, `n`), před znaky, kterými slova začínají (`o`, `d`), častěji než při jiném pořadí položek (30 z 1 000). Na prstenci 1 je to obráceně (víc má 996 z 1 000). Je to vlastnost toho, kde které znaky na prstenci stojí; že by text švy podle prstence 4 skládal, z toho neplyne.

## 4. Co nevyšlo: poloha prstence 4 proti prstenci 3

Zkoušené pravidlo: nit stojí na hranici dvou položek prstence 4, předchozí slovo končí znakem před nití, a další slovo začíná dvěma znaky, které má od téže niti dál prstenec 3. Přes všech 360 pootočení napíše nejvíc druhů švu jedno: nit na úhlu a prstence 4 stojí na prstenci 3 na úhlu a + 66,15°.

Ta špička je vlastnost kresby, ne textu. Při tom pootočení leží na kresbě nejvíc hranic prstence 4 nad stejným znakem prstence 3: `y`·`d` nad `dal`, `sheky`·`oteeody` nad `otey`, `aiin`·`d` nad `dar` (konec `dkedar`), `teodar`·`otodal` nad `otal`, `l`·`o` nad `okeeod`, `y`·`t` nad `tchor`. Kresba tak nabízí 12 druhů švu (průměr přes pootočení 3,7); aspoň 12 má 16 z 500 kol s položkami rozdanými znovu, a to po hledání přes 360 pootočení.

Text z nabídky píše 2 808 míst. Ze samotných četností konců slov a začátků dalších vychází 2 790. Poměr 1,006: text ty švy nepíše častěji, než by je psal bez kola.

| šev | text píše | ze samotných četností |
|---|---|---|
| `-y da-` | 938 | 847,1 |
| `-y ot-` | 775 | 761,4 |
| `-n da-` | 290 | 345,2 |
| `-r ot-` | 287 | 277,8 |
| `-l ok-` | 283 | 317,1 |

Zbytek: [seam_thread](../../data/results/2026-11-16_seam_thread/README.md), [I329](../../data/results/2026-11-16_seam_thread/README.md).

## 5. Co to neříká

- **Okna jsou slabá míra.** Když se k textu přidá 133 slov z oken přes hranice tajného pořadí, tajné pořadí vystoupí jen na z 1,6.
- **Běžný text stočený do kruhu vyčnívá taky.** Ze 40 úseků má nejvyšší z 3,4, prstenec 1 touž měrou 3,9. Je nejvýš ze 41, ne o řád.
- **Okna nese málo sousedství** (sonda mimo repo, agentka kola 16. 11.). Po sloučení nejsilnějších sousedství do jedné položky: jak je nakreslený 362 proti 233,1 (0 z 200); bez `o`·`rkedam` 305 proti 220,0 (2 z 200); bez `sh`·`ofol` navíc 270 proti 207,9 (4 z 200); bez `shkeal`·`dydas` navíc 235 proti 188,5 (15 z 200); bez `okal`·`okal` a `dal`·`karody` navíc 176 proti 145,2 (33 z 200). Drží po odebrání dvou sousedství, po třech už slabě.
- **Dvojice uvnitř slova nese pár hranic** (tabulka v oddílu 2). U prstence 4 je to jedna skupina položek, ne vlastnost prstence.
- **Na tři znaky vazba přes hranici nesahá** (sonda mimo repo, agentka kola 16. 11.). Trojice znaků přes hranici text píše pod tím, co dávají dvojice, a proti jinému pořadí nevyčnívá (prstenec 1 57 z 1 000, prstenec 4 850 z 1 000; `dyd` 18krát proti 2 305 očekávaným z dvojic).
- **Běhy tří znaků přes mezeru slov** (dřívější „okno prstence 1 přes mezeru neběží, na prstenci 4 ano“) proti četnostem jednotlivých znaků kontrolované nejsou.
- **Konec `-edy` nic z toho nevysvětluje:** `e`, `d`, `y` na prstenci 1 nikde nesousedí.
- **Polohu žádného prstence neznáme.** Kontrola polohy proti četnostem je spočítaná pro dva znaky a všechen text.

## 6. Hypotézy agentky kola

RemoteFox je neschválil.

> ?? Přilepený glyf vpředu je okno začaté o znak dřív. `lsheody`, `ykshedy`, `ypchey` nejsou slovo s písmenem navíc, ale okno na prstenci 1, které vzalo i konec sousední položky. Položky o jednom znaku (`d`, `o`, `l`, `k`, `s`, `y`, `a`, `r`) by pak nebyly samostatné kusy, ale znaky, přes které okno běží.

K přilepeným písmenům RemoteFox 10. 11.: „praskliny; jo, ale proc. nikdo neprilepi pismeno do ciphertextu jen tak pro srandu“.

Dvě další dnešní hypotézy kontrolou proti četnostem znaků neprošly: „prstenec 4 nese šev, tedy přechod z konce slova na začátek dalšího“ (oddíl 3) a „prstenec 3 je proti prstenci 4 pootočený o 66,15°“ (oddíl 4).

## 7. Kde to je

- Okna a hranice položek: [data/results/2026-11-16_ring_windows](../../data/results/2026-11-16_ring_windows/README.md), skript `scripts/analysis/kolo/ring_windows.py`, komponenta `scripts/box/wheel/windows.py`.
- Poloha prstenců 3 a 4: [data/results/2026-11-16_seam_thread](../../data/results/2026-11-16_seam_thread/README.md), skript `scripts/analysis/kolo/seam_thread.py`, komponenta `scripts/box/wheel/blocks.py`.
- Fakta I327, I328 a I329 ve [FAKTA](../FAKTA.md).
