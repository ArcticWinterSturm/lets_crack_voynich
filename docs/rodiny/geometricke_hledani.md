# Geometrické hledání se čtením zpět

## Myšlenka

RemoteFoxův postup z 26. 10. ([stránka teorie](../../remotefox/remotefox_teorie.md#postup-psani), teorie `postup_kolo_2026_10_26`): kolo f57v rozřezané na disky, latinské písmeno stojí na řadě sedmnácti, vnitřní disk se nastaví zobáčkem podle znaku před řádkem (f66r), k písmenu protiznak a opis celé položky nebo půlky (nit, pravítko) z prstence 3 nebo 1, občas pootočení. Stroj, který tak píše, musí stránku přečíst zpět do latiny. Klíč se nehledá volně, čte se ze sloupce jedním pravidlem: volný klíč dělá test proti přeházenému kolu slepým (I140, I199).

## Jak

- **Vlna 1** (`scripts/geo_readback.py`, 10 368 strojů): jednotka písmeno nebo písmeno → slovo; čára nit / pravítko / žádná; kus celá položka, půlka před, půlka za, jeden znak; krok 9 hodnot; nastavení na řádek nebo blok; pravidlo znak → nastavení (místo, položka prstence 4, pořadí); disky 12|34 a 1|2|34; směr abecedy. Čtení zpět latinským bigramem po 17 třídách řady.
- **Statistika** (`scripts/geo_readback_floor.py`): přebytek nejlepšího stroje v bitech nad průměrem tahů; tři rodiny nul po 20 tazích (položky rozdané uvnitř prstenců, znaky sloupce rozdané mezi bloky, řádky rozdané); excess = nejmenší odstup od maxima nul. Podlaha = Timmův text (slova f66r bez obsahu). Stroje s kusem „jeden znak“ jdou z maxima ven: přečtou cokoli ze slovníku stránky a zpět nečtou ani čistý plant.
- **Popisky** (`scripts/label_readback.py`; RemoteFox 26. 10.: „první písmeno popisku diktuje nastavení kola … jako kdyby to byl samostatný řádek“): stroje vlny 1, popisek = řádek o jednom slově, klíč z jeho prvního glyfu. Ruce 1 a 4, mapa růžic v jeho čtení ze skenu (`data/fRos_remotefox_readings.tsv`); ruka 2 pod rozlišením.
- **Vlna 2** (`scripts/geo_readback2.py`, vlnu 1 importuje beze změny): prostor 2a = které prstence se točí proti řadě (rozdělení disků × nezávislé nebo sčítané otáčení jako geometrie T2 až T234; u T234 i tři zobáčky prstence 1 jako ukazatel, 308 / 332 / 195°), výstupní prstenec 3 / 1 / střídání, 17 počátků abecedy (734 832 strojů); prostor 2b = místo 16 řady jako `e` / lavice / šipka a počet `i` rodiny `a` ze stavu (102 240 strojů). Stroj bez stavu (NONE) je ven (P-A). Podlaha po strojích: největší přebytek stroje na pěti semínkách Timma. Síla po třídách z 10 plantů ve tvaru rukopisu. Síto σ_e / σ_i / šev jen jako výpis, nikdy řez. Fáze A (Timm, síla, síto), B (plné planty), C (f66r 3 × 20). Od 27. 10. B a C jen nad stroji, které `q` napíšou (2aq, P-C; `scripts/q_anchor_sieve.py`).
- **Vlna 3** (`scripts/geo_readback3.py`, vlnu 2 importuje beze změny): nad q-pisateli 2aq nová hodnota osy kroku: po každém slově se zobáček otočí o počet, který písař napsal: `i` posledního kusu rodiny `a` (`icount`; `icount_nr` se směrem podle koncovky `n` / `r`, obě přiřazení) nebo všechna `e` slova (`ecount`); k = 1 + zobáček mod 3, nebo 1 + místo písmene mod 3; klik 1 položka řady nebo 17. RemoteFox 27. 10. k návrhu agentky: „souhlasím s agentkou a otočením o počet i … tak by to chtělo prověřit“. Timm × 5 pod kotvou jako podlaha, plné planty, síla po třídách proti stejnému klíči bez kroku ([slova na kole](../../data/geo_readback3_show_run.txt)).
- **Kanon `sh`+`y`** (27. 10.): `sh` je lavice s `s`, `r`, `d` nebo `y` (12 čtení, `box.sources`); registrace nese otisk zdrojů a sloučení odmítne checkpointy čtené pod jinými zdroji. I238 četl `sh` bez `y`; vlna 2 (B2 / C2 jako `geo_readback2c_*`) a vlna 3 (`geo_readback3b_*`) se počítají znovu.

Co výsledek znamená, je zapsané předem: (a) stroj nad svou podlahou + 50 bitů a nad maximem všech nul, který vysvětlí aspoň 0,15 slov f66r = kandidát, jde na popisky a f66r se vypíše přečtená; (b) nic nad podlahou při síle ≥ 0,8 = „ne“ pro ty kombinace os, jen pro skoro úplnou šifru (F 0,1); (c) při síle pod 0,8 pod rozlišením.

## Kontrola

- **Vlna 1:** plant latiny ve tvaru rukopisu (F 0,1, 4 % chyb) s vlastním sloupcem +1 855 a +1 395, pravý stroj první ve své jednotce, čte zpět 0,43 / 0,36; Timm +2,9.
- **Popisky:** plant ruky 1 +1 241 (zpět 0,44), ruky 4 +2 870. Na mapě plant +711, jeho stroj ale o 1,3 bitu za dvojčetem o osu vedle: kontrola neprošla.
- **Vlna 2, fáze A:** síla 2a z 5 400 plantů nad 540 třídami, práh T + 50 = 1 671,4 bitu (T zatím jen z Timma, tedy optimisticky). Podle tvaru a kusu: zobáček za / před / celý 0,85 / 0,85 / 0,99, pravítko 0,18 / 0,28 / 0,75, nit 0,95 / 0,94 / 1,00; v tabulce tříd je nejslabší krok po písmenu (0,1 až 0,8). Plné planty a nuly rukopisu dodá fáze B.

## Co vyšlo

- **Vlna 1 f66r nepřečetla** ([I223](../EXPERIMENTY.md#geometricke-hledani-se-ctenim-zpet-vlna-1-na-f66r-i223), slabé): G pravého kola 830 proti maximu nul 925, znaky sloupce 170 / 215, řádky 138 / 201; excess −94, nad podlahou Timma −147. Jeho sázka (12|34, vstup řada, celá položka nebo půlka, krok o místo) byla uvnitř prostoru.
- **Popisky vlna 1 nepřečetla** ([I227](../EXPERIMENTY.md#popisky-jako-druhe-svedectvi-vlny-1-i227), slabé): ruka 1 excess −81, ruka 4 −413, mapa −104 (přes všechny stroje −306).
- **Vlna 2, fáze A** (27. 10.): všech pět semínek Timma pod nulami (2a −107 až −607 bitů; 2b −506 až +1,4, nad podlahou −48,6). Podlaha po strojích 2a medián +7,0, 90 % +175,3, nejvýš +1 207,1 bitu; 2b +120,5 / +895,6 / +1 327,3. Síto (výpis): kolísání `e` po stránkách v pásmu rukopisu zopakuje 471 z 8 424 pisatelů 2a a 603 z 8 520 pisatelů 2b, kolísání `i` jen 2b (805; `e`, `i` a šev naráz 12). Žádný stroj 2b nenapíše `q`, takže podle P-C je 2b bez verdiktu; mezi q-pisateli 2a (3 564 pisatelů) je `e` v pásmu 92, `i` 0. Fáze B jde jen nad 2aq (307 152 strojů, síla z 2 299 plantů nad 302 třídami).
- **Vlna 2, fáze B** (27. 10., 132 úloh): P-C jako pravděpodobnost nula ve skóre, kontrola nan, nevyhodnotitelné: slova s `q`, která stroj nenapíše, nechala 68 % strojů 2aq na −inf na pravém kole a až 92 % na rozdaném, průměr přes tahy inf − inf.
- **Vlna 2, fáze B2 a C2** (27. 10., kotva: `q` = skok na `qokar`, RemoteFox „beru q jako úkon teď“): f66r nepřečetla ([I238](../EXPERIMENTY.md#geometricke-hledani-se-ctenim-zpet-vlna-2-na-f66r-faze-b-b2-c2-i238), slabé): pravé kolo 332 proti maximu přeházených kol 997, excess −665, nad podlahou −715. Kontrola 5 z 5 pod registrací 5ad18b1c (planty nad podlahou +1 993 / +1 826 / +1 091); pod d0e4b037 padla u plantA2 na chybě zapisovače pravítka (píše čáru niti).
- **Vlna 2 pod kanonem `sh`+`y`** (28. 10., kontroly): 5 z 5 prošlo ([výpis](../../data/geo_readback2c_controls_run.txt)): planty nad dávkou rozdaných kol nejhůř +1 142, nad podlahou + 50 nejhůř +1 092, čtou zpět nejhůř 0,35; Timm vynechaný pod podlahou ostatních semínek (nejvýš −266,4). Podlaha po strojích medián +12,2, 90 % +181,7, nejvýš +1 388,3 bitu. f66r a síla pod kotvou se počítají; vlna 3 dobíhá.

## Meze

- Síla vlny 1 a popisků nedeklarovaná, proto „slabé“, ne „ne“; podlaha vlny 1 z jednoho Timmova textu.
- Síla vlny 2 pod kotvou nedeklarovaná; tabulka síly z fáze A (bez kotvy) dává „ne“ 105 z 540 tříd, jen jako „ne pod sílou fáze A“ a jen pro skoro úplnou šifru (F 0,1). Kotva táhne citlivost dolů; pravítko jako samostatný písař ve vlně 2 neexistuje (vlna 3).
- Popisky: na jednoslovném řádku krok po slově a osa `lone o` nepůsobí; mapa je slabší svědectví než ruce.
- Varianta „jeden znak z kola“ se tímhle testem neposoudí.

## Soubory a kódy

- Scripty: `scripts/geo_readback.py`, `scripts/geo_readback_floor.py`, `scripts/label_readback.py`, `scripts/geo_readback2.py`, `scripts/geo_readback2_floor.py`, `scripts/geo_readback3.py`, `scripts/geo_readback3_floor.py`, `scripts/q_anchor_sieve.py`.
- Výpisy: [vlna 1](../../data/geo_readback_floor_run.txt), [kontroly vlny 1](../../data/geo_readback_controls_run.txt), [popisky](../../data/label_readback_floor_run.txt), [mapa](../../data/label_readback_fRos_floor_run.txt), [síto `q`](../../data/q_anchor_sieve_run.txt); vlna 2 [fáze B](../../data/geo_readback2_run.txt), [B2](../../data/geo_readback2b2_run.txt), [B2 pod 5ad18b1c](../../data/geo_readback2b2_floor2_run.txt), [C2](../../data/geo_readback2c2_run.txt), [kontroly pod kanonem `sh`+`y`](../../data/geo_readback2c_controls_run.txt).
- FAKTA I223, I227, I238; rodiny úloh `geo_readback`, `geo_readback2`, `geo_readback3`, `label_readback` v `rodiny.toml`.

Stav: vlna 1 a popisky **hotovo, slabé** (26. 10.); vlna 2 **hotovo, slabé** (27. 10., fáze A až C2), **přepočet pod kanonem `sh`+`y` dobíhá** (kontroly 5 z 5, 28. 10.); vlna 3 (krok o počet) **dobíhá**; zbývá síla pod kotvou (počítá se), pravítko jako samostatný písař, 2b bez verdiktu.
