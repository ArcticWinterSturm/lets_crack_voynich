# Kolo k otáčení

> !! **[Otevřít nástroj](f57v_kolo/index.html)**

Kolo z listu f57v rozřezané na střed a čtyři prstence, kterými jde v prohlížeči točit. Vzniklo 6. 10. 2026 na přání RemoteFox; od 8. 10. ukazuje kolo v našem čtení, stejném jako [analýza kola](../remotefox_analyza_kola.md).

## Co umí

- **Točit prstenci.** Prstenec se chytí myší a točí, nebo se krokuje tlačítky: „místo“ je jedno místo řady sedmnácti (360/68°), „čtvrt“ je čtvrt kruhu. Tlačítko „všechno zpět“ vrátí výchozí polohu.
- **Tři pohledy.** Výchozí je sken s latinkou nad každým slovem: popisek stojí v prázdném pásu hned vně svého prstence a točí se s ním; slova jsou modře, značky červeně, znaky psané číslem fialově. Výběrem „na kole“ se dá přepnout na samotný sken nebo na přepis do latinky psaný podél prstenců místo skenu (tam jsou slova černě).
- **Paprsek.** Červená čára se nastavuje posuvníkem a tabulka pod kolem říká, co na ní v kterém prstenci stojí. Úhly mají nulu nahoře a běží po směru hodin.
- **Disky na sobě.** S přepínačem veze pootočený prstenec všechny vnitřní, jako by na něm ležely.
- Slovo `dairal` vně kruhu se točí s prvním prstencem.

## Čti rukopis kolem

Pod kolem se dá napsat nebo vybrat řádek rukopisu. Každý jeho znak (nebo jen poslední znak slova, nebo celé slovo) se najde na zvoleném prstenci, z více výskytů ten první od paprsku po směru hodin, a vypíše se, co na tom místě stojí v ostatních prstencích tak, jak jsou právě natočené. Jediné nastavení je otáčení.

## Pomůcka z pokusu

Sbalená pod tím je pomůcka, kterou jsme podle teorie kola postavily a měřily (`docs/FAKTA.md` I39, [zápis](../ZNACKY.md#pomucka-s-krokem-2-zacatek-slova-podle-nastaveni)): napíše se latinská věta a je vidět po slabikách, co z ní pomůcka udělá a v jakém nastavení. Není to nakreslené kolo čtené doslova; z listu si bere jen pořadí řady sedmnácti.

## Co se změnilo proti přepisu

Kresba prstenců, tabulka paprsku i čtení rukopisu berou položky tak, jak je čteme ([proč](../remotefox_analyza_kola.md#kde-cteme-kolo-jinak-nez-prepis)):

| místo | dřív, podle přepisu | teď |
|---|---|---|
| první prstenec, začátek | `sal`, `y` | `saly` |
| první prstenec | `dy`, `das` | `dydas` |
| první prstenec, konec | `s`, `aiin` | `saiin` |
| první prstenec | `vs`, `ar` černě jako slova | červeně jako značky |
| třetí prstenec | `yf`, `vo` černě jako slova | červeně jako značky |
| třetí prstenec | `ch'` | `sh`, červeně jako značka |
| první prstenec | `sh` černě jako slovo | červeně jako značka |
| řada, šestnácté místo první čtvrtiny | `I` | `c` |
| střed | `ara?arar` | `aralarar` |

První prstenec má tím 51 položek místo 54. Hledání celého slova na prvním prstenci teď najde `saly`, `dydas` i `saiin`, a hledání po znacích najde `sh` i ve třetím prstenci.

## Meze

- **`169v` je pořád jedna položka.** V analýze kola ho od 8. 10. čteme jako dva znaky; ve sdíleném čtení (`scripts/f57v_reading.py`) to zatím není, takže ani tady.
- **Polohy jsou měření inkoustu na skenu** (`data/f57v_prstence.tsv`). Slovo spojené ze dvou položek přepisu sahá od začátku první po konec druhé.
- **Hledání po znacích najde jen znak, který stojí sám.** Znak uvnitř slova prstence se nehledá.

**Soubory:** `scripts/f57v_turntable.py`, `scripts/f57v_reading.py`, `tools/f57v_kolo/index.html`, `data/f57v_prstence.tsv`
