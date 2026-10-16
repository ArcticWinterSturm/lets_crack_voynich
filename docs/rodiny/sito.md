# Síto programů kola

## Myšlenka

Písař má otevřený text (tady stará francouzština) a kolo. Pro každé písmeno najde jeho položku na kole, udělá nejvýš dva kroky po kole (o položku vedle, pod, nad, naproti, o čtvrtinu, zrcadlově ve čtvrtině) a opíše, co tam stojí: celou položku, půlku, značku, kus sousedního prstence, ve druhém seznamu i jen 1 až 3 znaky nebo dvě cesty slepené. Takovému postupu se říká **program kola**. Kolo se otočí na stránku a cvakne na řádek. Když je to ta pravá šifra, musí z francouzštiny vyjít text, který se chová jako rukopis.

Síto jde dopředu: nic neluští, jen každým programem zašifruje francouzštinu a porovná výsledek s rukopisem.

## Jak

- Každý program zašifruje 3 000 slov francouzštiny. Kolo může mít jeden otočný díl (řez mezi prstenci 2 a 3) nebo dva (druhý řez mezi 1 a 2, nebo mezi 3 a 4); tomu se říká **řez**.
- Nejdřív levná brána: kolik druhů koncovek a rámů slov text má proti rukopisu. Víc než dvakrát = ven, skoro žádné (jeden znak dokola) = zdegenerovaný program, ven.
- Co projde, dostane **36 měr** rukopisu (délky slov, opakování, šev, informace na znak a další) a podíl slov, která v knize opravdu stojí. Rukopis sám padne do vlastních rozpětí ve všech 36.
- **Nula**: tentýž program na kole se zamíchanými texty prstenců, přes tutéž bránu. Verdikt programu je odstup od jeho nuly, nikdy holý počet.
- Tři seznamy: **v1** (111 859 programů, tři řezy), **v2** (631 256 programů s opisy 1 až 3 znaků a slepením, řez 2/3), **m3** = tytéž míry spočítané v abecedě kola: `ch` se čte jako `e e`, `cth`/`ckh` jako vysoký znak a `e e`, rukopis i šifra projdou týmž převodem. Bez toho míra slov knihy nespárovala `ee` šifry s `ch` rukopisu.
- **Homofony**: písmeno smí mít 2 nebo 3 položky startovního kruhu (na kruhu se texty opakují, `l` 5×, `r`, `s`, `y` 3×) a písař je střídá dokola, podle předchozího písmene, nebo podle místa ve slově. Poslední dvě volby jsou nejmenší šifra se stavem. Zkoušeno na 29 298 programech v1, které vyšly nad nulou.

## Kontrola

Prvá kontrola byla sebereferenční: síto dostalo za „rukopis“ náš text zašifrovaný programem `k2 below proj_below` a ten program dalo na 1. místo (27 ze 36 měr proti nule 16). To ale jen ukazuje, že program je podobný sám sobě.

Proto druhá kontrola na **neviděném textu** (I127): reference je šifra téhož programu z jiného vzorku francouzštiny, zasazený program stojí mezi 200 náhodnými. Síto ho dá na **1. místo z 201** (29 ze 36 proti nule 21, o 7 měr před druhým). Se zamíchanou referencí je zasazený program třetí a žádný program není o víc než +5 nad nulou. **Kontrola prošla**: síto pravý program pozná.

## Co vyšlo

- **v1**, všech 111 859 programů ve třech řezech: nejlepší zisk +8 / +9 / +9 měr (10 až 11 ze 36 proti nule 2). Programy, které opisují celé položky, dávají slova knihy (nejvýš +26,1 / +32,3 / +28,4 bodu nad nulou), ale ne její statistiku (4 až 9 měr z 36).
- **v2**, 631 256 programů, řez 2/3: nejlepší +10 měr (13 ze 36 proti nule 3, `k2 below facing half1 + prev below last2`), slova knihy +38,3 bodu (47,9 % proti 9,6 %).
- **Homofony**, šest variant: nejlepší +7 až +8 měr a +16,4 až +21,6 bodu slov knihy; bez homofonů na týchž programech +8 a +26,1. Homofony ani nejmenší stav nepomohly.
- **Proti rukopisu** (I127): zasazená šifra dá 5 ze 36 při nule 9, nejlepší z 200 programů 8 ze 36, zisk nejvýš +3. Polovina rukopisu (liché stránky) padne do rozpětí druhé poloviny 36 ze 36.

Verdikt: **ne** pro rodinu „písmeno = položka, kolo otočené jen na stránku a řádek“. Síto by pravý program poznalo, ale žádná šifra francouzštiny touhle rodinou do tvaru rukopisu nepadne.

## Co z toho plyne pro stroj

Kolo, které se během psaní neotáčí, z jazyka text rukopisu nevyrobí, ani s homofony. Buď se otáčí během psaní (to zkouší [síto se stavem](sito_stavove.md)), nebo jednotka není písmeno.

36 měr přitom měří **tvar textu** (jazyk pod ním a dělení na slova), ne mechanismus: zasazená šifra se stavem i její nula na zamíchaném kole dávají stejně 27 ze 36 (I128). Pro kolo, které se točí, je potřeba jiná míra.

## Meze

- Jen stará francouzština; síto pro další jazyky se nepočítalo.
- v2 jen řez 2/3; v1 a v2 v mírách před abecedou kola, m3 zatím jen v kontrole I127.
- Asi u čtvrtiny programů neprojde branou jejich vlastní nula; ty jsou bez verdiktu (v1 27 013 / 25 093 / 25 014, v2 160 263).
- Homofony jen řez 2/3, jen programy v1 nad nulou, jen písmena s opakovaným textem na startovním kruhu.

## Soubory a kódy

- Scripty: `scripts/lamac_sito.py` (`--plant`, `--homophones`, `--choose`), `scripts/sito_check.py`, `scripts/canon_alphabet.py`, `scripts/wheel_programs.py`, `scripts/sito_lavice_check.py`.
- Výpisy: `data/lamac_sito_summary_run.txt`, `data/lamac_sito_plant_run.txt`, `data/sito_check_run.txt`, `data/sito_lavice_check_run.txt`.
- FAKTA: I122, I124, I127 v [tabulkách měření](../FAKTA.md).
- Zápisy: [síto programů](../EXPERIMENTY.md#sito-programu-kola-sifruj-a-zmer-i122-bezi), [homofonní síto](../EXPERIMENTY.md#homofonni-sito-i124), [kontrola na neviděném textu](../EXPERIMENTY.md#kontrola-sita-na-nevidenem-textu-a-proti-rukopisu-i127), [audit kontrol](../studie/e_audit_testu_lamacu.md).
