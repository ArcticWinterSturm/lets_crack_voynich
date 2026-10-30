# Síto programů kola

## Myšlenka

Písař má otevřený text (tady stará francouzština) a kolo. Pro každé písmeno najde jeho položku na kole, udělá nejvýš dva kroky po kole (o položku vedle, pod, nad, naproti, o čtvrtinu, zrcadlově ve čtvrtině) a opíše, co tam stojí: celou položku, půlku, značku, kus sousedního prstence, ve druhém seznamu i jen 1 až 3 znaky nebo dvě cesty slepené. Takovému postupu se říká **program kola**. Kolo se otočí na stránku a cvakne na řádek. Když je to ta pravá šifra, musí z francouzštiny vyjít text, který se chová jako rukopis.

Síto jde dopředu: nic neluští, jen každým programem zašifruje francouzštinu a porovná výsledek s rukopisem.

## Jak

- Každý program zašifruje 3 000 slov francouzštiny. Kolo může mít jeden otočný díl (řez mezi prstenci 2 a 3) nebo dva (druhý řez mezi 1 a 2, nebo mezi 3 a 4); tomu se říká **řez**.
- Nejdřív levná brána: kolik druhů koncovek a rámů slov text má proti rukopisu. Víc než dvakrát = ven, skoro žádné (jeden znak dokola) = zdegenerovaný program, ven.
- Co projde, dostane **36 měr** rukopisu (délky slov, opakování, šev, informace na znak a další) a podíl slov, která v knize opravdu stojí. Rukopis sám padne do vlastních rozpětí ve všech 36.
- **Nula**: tentýž program na kole se zamíchanými texty prstenců, přes tutéž bránu. Verdikt programu je odstup od jeho nuly, nikdy holý počet.
- Tři seznamy: **v1** (111 859 programů, tři řezy), **v2** (631 256 programů s opisy 1 až 3 znaků a slepením, řez 2/3), **m3** = tytéž míry spočítané v abecedě kola: EVA `ch` se čte jako `e e`, `cth`/`ckh` jako vysoký znak a `e e`, `t` a `f` jako `k` a `p`, `sh` jedním čtením na celou knihu; rukopis i šifra projdou týmž převodem. Bez toho míra slov knihy nespárovala `ee` šifry s `ch` rukopisu.
- Varianta s homofony (písmeno smí mít 2 nebo 3 položky startovního kruhu) má vlastní stránku: [homofonní síto](homofonni_sito.md).

## Kontrola

Prvá kontrola byla sebereferenční: síto dostalo za „rukopis“ náš text zašifrovaný programem `k2 below proj_below` a ten program dalo na 1. místo (27 ze 36 měr proti nule 16). To ale jen ukazuje, že program je podobný sám sobě.

Proto druhá kontrola na **neviděném textu** (I127): reference je šifra téhož programu z jiného vzorku francouzštiny, zasazený program stojí mezi 200 náhodnými. Síto ho dá na **1. místo z 201** (29 ze 36 proti nule 21, o 7 měr před druhým). Se zamíchanou referencí je zasazený program třetí a žádný program není o víc než +5 nad nulou. **Kontrola prošla**: síto pravý program pozná.

## Co vyšlo

- **v1**, všech 111 859 programů ve třech řezech: nejlepší zisk +8 / +9 / +9 měr (10 až 11 ze 36 proti nule 2). Programy, které opisují celé položky, dávají slova knihy (nejvýš +26,1 / +32,3 / +28,4 bodu nad nulou), ale ne její statistiku (4 až 9 měr z 36).
- **v2**, 631 256 programů, řez 2/3: nejlepší +10 měr (13 ze 36 proti nule 3, `k2 below facing half1 + prev below last2`), slova knihy +38,3 bodu (47,9 % proti 9,6 %).
- **Homofony** ([homofonní síto](homofonni_sito.md)): nejlepší +7 až +8 měr, bez homofonů na týchž programech +8; nepomohly.
- **Proti rukopisu** (I127): zasazená šifra dá 5 ze 36 při nule 9, nejlepší z 200 programů 8 ze 36, zisk nejvýš +3. Polovina rukopisu (liché stránky) padne do rozpětí druhé poloviny 36 ze 36.

Verdikt: **ne** pro rodinu „písmeno = položka, kolo otočené jen na stránku a řádek“. Síto by pravý program poznalo, ale žádná šifra francouzštiny touhle rodinou do tvaru rukopisu nepadne.

## Co z toho plyne pro stroj

Kolo, které se během psaní neotáčí, z jazyka text rukopisu nevyrobí, ani s homofony. Buď se otáčí během psaní (to zkouší [síto se stavem](sito_stavove.md)), nebo jednotka není písmeno.

36 měr přitom měří **tvar textu** (jazyk pod ním a dělení na slova), ne mechanismus: zasazená šifra se stavem i její nula na zamíchaném kole dávají stejně 27 ze 36 (I128). Pro kolo, které se točí, je potřeba jiná míra.

## Meze

- Převod rukopisu je starší než kanon: `t` sloučené s `k`, `f` s `p` (kolo má `k` i `t` jako různé značky), lavice s `s`, `r` nebo `d` (EVA `sh`) jedním čtením na celou knihu, ne po slovech; verdikt platí pro tohle čtení.
- Jen stará francouzština; běh pro 9 dalších jazyků je zastavený.
- v2 jen řez 2/3; v1 a v2 v mírách před abecedou kola, m3 zatím jen v kontrole I127.
- Asi u čtvrtiny programů neprojde branou jejich vlastní nula; ty jsou bez verdiktu (v1 27 013 / 25 093 / 25 014, v2 160 263).

## Soubory a kódy

- Scripty: `scripts/archive/lamac_sito.py` (`--plant`, `--homophones`, `--choose`), `scripts/archive/analysis/sito_check.py`, `scripts/canon_alphabet.py`, `scripts/archive/wheel_programs.py`, `scripts/archive/analysis/sito_lavice_check.py`.
- Výpisy: `data/results/2026-10-15_lamac_sito/2026-10-15_lamac_sito_summary/lamac_sito_summary_run.txt`, `data/results/2026-10-15_lamac_sito/2026-10-15_lamac_sito_plant/lamac_sito_plant_run.txt`, `data/results/2026-10-16_sito/2026-10-16_sito_check/sito_check_run.txt`, `data/results/2026-10-16_sito/2026-10-16_sito_lavice_check/sito_lavice_check_run.txt`.
- FAKTA: I122, I127 v [tabulkách měření](../../FAKTA.md).
- Zápisy: [síto programů](../../archiv/EXPERIMENTY_do_2026-10-29.md#sito-programu-kola-sifruj-a-zmer-i122-bezi), [kontrola na neviděném textu](../../archiv/EXPERIMENTY_do_2026-10-29.md#kontrola-sita-na-nevidenem-textu-a-proti-rukopisu-i127), [audit kontrol](../../studie/e_audit_testu_lamacu.md).

Stav: **hotovo** pro starou francouzštinu (15. a 16. 10.; v2 jen řez 2/3); **zastaveno** (19. 10.): síto čte převodem před kanonem, luští se [hrubou silou](hruba_sila.md).
