# Atlas kola: 200 nejčastějších slov knihy

Každé slovo složené z kusů kola f57v, od nejmenšího počtu kusů. Kus je celá položka prstence, její začátek nebo konec, kus uvnitř položky, nebo jeden znak (značka nebo znak řady sedmnácti). Žádná statistika, žádná nula: atlas na čtení. Skript `scripts/analysis/kolo/wheel_atlas.py`, plný výpis `data/results/2026-10-26_wheel_atlas/wheel_atlas_run.txt` (až pět rozkladů na slovo a jejich počet), pro program `data/wheel_atlas_paths.jsonl`.

Text: celá kniha přes `corpus.py` (`use_reading("remotefox")`: f49v a f66r v čtení RemoteFoxe, jinde ZL), všechny druhy lokusů, slova s nečitelným znakem vynechaná; 200 nejčastějších zapsaných tvarů.

Abeceda kola podle kanonu, čtení po výskytu: `ch` = `ee`, lavice s vysokým znakem `kee` / `eke` / `eek`, `sh` = lavice se `s`, `r` nebo `d` (9 čtení), rodina `a` jeden znak (`aiin`, `ar`, `al` …), `k` ≠ `t`, `f` ≠ `p`, `r` ≠ `s`. Slovo bere čtení, které kolo složí nejmíň kusy; které to bylo, je v poznámce. Kusy jen dopředu; pozpátku a `r`/`s` prohozené zvlášť v poznámce, když dají míň kusů.

## Souhrn

- **Celou položkou kola** (24): `daiin`, `aiin`, `ar`, `s`, `dar`, `y`, `dal`, `o`, `l`, `okeey`, `r`, `qokar`, `okal`, `otal`, `saiin`, `oty`, `sar`, `d`, `okey`, `otey`, `cthor`, `chedaiin`, `sheky`, `okchy`
- **Jedním kusem položky (začátek, konec nebo vnitřek)** (37): `ol`, `chol`, `or`, `chey`, `dy`, `al`, `chor`, `cheey`, `chy`, `otar`, `chdy`, `okar`, `sho`, `dair`, `cthy`, `shy`, `chody`, `dam`, `am`, `air`, `cho`, `cheky`, `kar`, `keey`, `qo`, `sal`, `ody`, `shdy`, `ches`, `tar`, `chees`, `kchy`, `ckhy`, `os`, `daly`, `ky`, `chl`
- **Z půlek a celých položek, bez jednotlivých písmen** (100): `chedy`, `shedy`, `qokeedy`, `qokeey`, `shey`, `qokedy`, `qokaiin`, `okaiin`, `qokal`, `shol`, `cheol`, `otedy`, `otaiin`, `sheey`, `qoky`, `oteey`, `chckhy`, `okedy`, `okeedy`, `qokey`, `sheol`, `oteedy`, `qokol`, `shor`, `cheor`, `cheody`, `qotedy`, `qoty`, `char`, `sheedy`, `otol`, `chcthy`, `okol`, `qoteedy`, `cheo`, `qokchy`, `odaiin`, `okeol`, `qotar`, `keedy`, `qotchy`, `shckhy`, `cheedy`, `qotal`, `cthol`, `shody`, `olaiin`, `chear`, `qokchdy`, `cthey`, `opchedy`, `qokeol`, `sheody`, `checkhy`, `lkaiin`, `sheo`, `chaiin`, `kedy`, `sheor`, `chodaiin`, `olkeedy`, `otchy`, `qodaiin`, `qoteey`, `oteody`, `choky`, `otor`, `qokchedy`, `tedy`, `chos`, `choty`, `lkeey`, `olchedy`, `ytaiin`, `olkeey`, `cheos`, `lkeedy`, `okeody`, `oteol`, `pchedy`, `okor`, `otchedy`, `chedar`, `dshedy`, `oraiin`, `shar`, `tchedy`, `otchdy`, `otchey`, `qokeody`, `sheckhy`, `okchey`, `qokor`, `shcthy`, `chckhey`, `olkaiin`, `qopchedy`, `yteey`, `cheal`, `checthy`
- **Kusy i jednotlivá písmena** (26): `qol`, `lchedy`, `dol`, `oky`, `kaiin`, `qotaiin`, `sol`, `dor`, `raiin`, `oly`, `ykeey`, `sor`, `chal`, `lchey`, `otam`, `ykaiin`, `taiin`, `tol`, `qotol`, `lshedy`, `lor`, `lol`, `kol`, `ykar`, `okam`, `ykeedy`
- **Jen z jednotlivých písmen** (1): `sy`
- **Se znakem, který na kole není** (12): `qokain`, `dain`, `okain`, `ain`, `otain`, `sain`, `qotain`, `aiiin`, `kain`, `oiin`, `lkain`, `olkain`
- **Pozpátku míň kusů** (4): `lchedy`, `ykaiin`, `lshedy`, `ykeedy`
- **S `r`/`s` prohozeným míň kusů** (3): `raiin`, `sor`, `chos`

**Položky, které se opakují napříč slovy** (kusy aspoň o dvou jednotkách v prvním rozkladu každého slova; kolik slov položku bere a která):

- P1 #27 (123,0°) `dshdy`: 32 slov: `chedy`, `shedy`, `qokeedy`, `qokedy`, `dy`, `otedy`, `chdy`, `okedy`, `lchedy`, `okeedy`, `oteedy`, `shy`, `sheedy`, `qoteedy`, `keedy`, `cheedy`, `qokchdy`, `opchedy`, `olkeedy`, `shdy`, `lshedy`, `qokchedy`, `olchedy`, `lkeedy`, `pchedy` … (+7)
- P1 #40 (222,3°) `qokar`: 31 slov: `qokeedy`, `qokeey`, `qokain`, `qokedy`, `qokaiin`, `qokal`, `qokar`, `qoky`, `qol`, `okar`, `qokey`, `qokol`, `qotedy`, `qoty`, `qotaiin`, `qoteedy`, `qokchy`, `qotar`, `qotchy`, `qotain`, `qotal`, `qo`, `qokchdy`, `qokeol`, `qotol` … (+6)
- P1 #46 (258,7°) `shkeal`: 19 slov: `chedy`, `cheol`, `chckhy`, `cheor`, `cheody`, `char`, `chcthy`, `cheo`, `cheedy`, `cthey`, `chal`, `checkhy`, `chaiin`, `chos`, `choty`, `cheos`, `sheckhy`, `cheal`, `checthy`
- P3 #10 (32,1°) `lkeeol`: 17 slov: `chol`, `shol`, `cheol`, `dol`, `sheol`, `okol`, `okeol`, `cthol`, `qokeol`, `lkaiin`, `sheo`, `tol`, `lkeey`, `lol`, `lkeedy`, `oteol`, `lkain`
- P1 #26 (114,1°) `otey`: 15 slov: `otedy`, `otaiin`, `oteey`, `oteedy`, `otain`, `otol`, `otey`, `otam`, `otchy`, `oteody`, `otor`, `oteol`, `otchedy`, `otchdy`, `otchey`
- P3 #22 (181,9°) `tchor`: 15 slov: `or`, `chor`, `shor`, `qotedy`, `qoteedy`, `qotchy`, `cthol`, `sor`, `sheor`, `cthor`, `qoteey`, `otor`, `tedy`, `oraiin`, `tchedy`
- P1 #14 (30,2°) `defo`: 12 slov: `shedy`, `shey`, `shol`, `sheey`, `sheol`, `shor`, `shckhy`, `shody`, `sheody`, `sheo`, `sheor`, `shcthy`
- P1 #38 (202,3°) `okeey`: 11 slov: `qokeey`, `okeey`, `qokchy`, `qotchy`, `ykeey`, `keey`, `qoteey`, `olkeey`, `kchy`, `chckhey`, `okchy`
- P4 #31 (228,8°) `sheky`: 11 slov: `qoky`, `chckhy`, `oky`, `cheky`, `shckhy`, `checkhy`, `choky`, `ckhy`, `sheky`, `sheckhy`, `ky`
- P1 #6 (343,6°) `okees`: 10 slov: `okaiin`, `okain`, `okedy`, `okeedy`, `okol`, `okeol`, `okeody`, `okor`, `okam`, `okchey`
- P1 #30 (148,3°) `pchchy`: 9 slov: `chey`, `cheey`, `chy`, `oteey`, `otchy`, `pchedy`, `otchey`, `qopchedy`, `yteey`
- P4 #32 (248,8°) `oteeody`: 8 slov: `chody`, `cheody`, `cheo`, `shody`, `sheody`, `oteody`, `okeody`, `qokeody`
- P1 #19 (61,8°) `ofol`: 6 slov: `ol`, `otol`, `sol`, `olaiin`, `olchedy`, `olkeey`
- P1 #35 (182,7°) `karody`: 6 slov: `qotedy`, `kar`, `kedy`, `ody`, `tedy`, `ykar`
- S (196,0°) `olkeedal`: 6 slov: `qokol`, `olkeedy`, `qotol`, `kol`, `olkain`, `olkaiin`
- P3 #16 (102,4°) `chedaiin`: 5 slov: `chear`, `chedaiin`, `olchedy`, `chedar`, `chckhey`
- P3 #18 (130,9°) `chety`: 5 slov: `cthy`, `chcthy`, `opchedy`, `shcthy`, `checthy`
- P3 #3 (329,3°) `ofchey`: 5 slov: `shey`, `sheey`, `lchey`, `lkeey`, `okchey`
- S (224,0°) `ocfhor`: 5 slov: `cheor`, `dor`, `lor`, `okor`, `qokor`
- P3 #24 (207,2°) `kedar`: 4 slov: `keedy`, `kedy`, `qokchedy`, `ykeedy`
- P3 #7 (8,1°) `okeeod`: 4 slov: `cho`, `odaiin`, `chodaiin`, `choky`
- S (255,0°) `otardaly`: 4 slov: `otar`, `qotar`, `tar`, `daly`
- P1 #29 (143,8°) `oty`: 3 slov: `oty`, `qoty`, `choty`
- P1 #3 (323,5°) `soeos`: 3 slov: `chos`, `cheos`, `os`
- P1 #13 (21,8°) `okey`: 2 slov: `qokey`, `okey`
- P1 #22 (89,5°) `yty`: 2 slov: `ytaiin`, `yteey`
- P1 #41 (233,3°) `okal`: 2 slov: `qokal`, `okal`
- P1 #9 (357,8°) `soefchees`: 2 slov: `ches`, `chees`
- P3 #29 (267,7°) `otal`: 2 slov: `otal`, `qotal`
- P3 #4 (344,1°) `shes`: 2 slov: `lchedy`, `lshedy`
- P4 #28 (160,6°) `dar`: 2 slov: `dar`, `chedar`
- S (135,0°) `okeely`: 2 slov: `oly`, `chl`

## Slova

Kus ← prstenec #položka (úhel) `text položky` [která část]. P1 až P4 = prstence zvenku dovnitř (P2 = řada sedmnácti), S = nápis středu, V = `dairal` vně kola. Rozklad v tabulce je první z rozkladů s nejmenším počtem kusů (pořadí: míň jednotlivých písmen, víc celých položek, víc kusů od kraje položky).

| slovo | kusů | rozklad | poznámka |
|---|---|---|---|
| `daiin` | 1 | `daiin` ← P3 #1 (305,6°) `daiin` [celá] | 848×; rozkladů s nejmenším počtem kusů: 1 |
| `ol` | 1 | `ol` ← P1 #19 (61,8°) `ofol` [konec 3–4 z 4] | 559×; rozkladů s nejmenším počtem kusů: 1 |
| `chedy` | 2 | `ee` ← P1 #46 (258,7°) `shkeal` [začátek 1–2 z 6, položka čtena `eeskeal`] + `edy` ← P1 #27 (123,0°) `dshdy` [konec 4–6 z 6, položka čtena `dseedy`] | 507×; rozkladů s nejmenším počtem kusů: 4 |
| `aiin` | 1 | `aiin` ← P3 #28 (256,1°) `aiin` [celá] | 504×; rozkladů s nejmenším počtem kusů: 1 |
| `shedy` | 2 | `de` ← P1 #14 (30,2°) `defo` [začátek 1–2 z 4] + `eedy` ← P1 #27 (123,0°) `dshdy` [konec 3–6 z 6, položka čtena `dseedy`] | 433×; čtení `sh→dee`; rozkladů s nejmenším počtem kusů: 33 |
| `ar` | 1 | `ar` ← P4 #19 (85,9°) `ar` [celá] | 402×; rozkladů s nejmenším počtem kusů: 1 |
| `chol` | 1 | `eeol` ← P3 #10 (32,1°) `lkeeol` [konec 3–6 z 6] | 393×; rozkladů s nejmenším počtem kusů: 1 |
| `or` | 1 | `or` ← P3 #22 (181,9°) `tchor` [konec 4–5 z 5] | 390×; rozkladů s nejmenším počtem kusů: 1 |
| `chey` | 1 | `eeey` ← P1 #30 (148,3°) `pchchy` [konec 3–6 z 6] | 352×; rozkladů s nejmenším počtem kusů: 1 |
| `s` | 1 | `s` ← P1 #23 (96,2°) `s` [celá] | 348×; rozkladů s nejmenším počtem kusů: 1; bez písmen nejde |
| `dar` | 1 | `dar` ← P4 #28 (160,6°) `dar` [celá] | 323×; rozkladů s nejmenším počtem kusů: 1 |
| `qokeedy` | 2 | `qok` ← P1 #40 (222,3°) `qokar` [začátek 1–3 z 4] + `eedy` ← P1 #27 (123,0°) `dshdy` [konec 3–6 z 6, položka čtena `dseedy`] | 307×; rozkladů s nejmenším počtem kusů: 1 |
| `qokeey` | 2 | `qo` ← P1 #40 (222,3°) `qokar` [začátek 1–2 z 4] + `keey` ← P1 #38 (202,3°) `okeey` [konec 2–5 z 5] | 307×; rozkladů s nejmenším počtem kusů: 3 |
| `y` | 1 | `y` ← P1 #24 (100,2°) `y` [celá] | 306×; rozkladů s nejmenším počtem kusů: 1; bez písmen nejde |
| `qokain` | 2 | `qok` ← P1 #40 (222,3°) `qokar` [začátek 1–3 z 4] + `ain` ← není na kole | 279×; rozkladů s nejmenším počtem kusů: 1; bez písmen nejde |
| `shey` | 2 | `de` ← P1 #14 (30,2°) `defo` [začátek 1–2 z 4] + `eey` ← P3 #3 (329,3°) `ofchey` [konec 4–6 z 6] | 278×; čtení `sh→dee`; rozkladů s nejmenším počtem kusů: 27 |
| `qokedy` | 2 | `qok` ← P1 #40 (222,3°) `qokar` [začátek 1–3 z 4] + `edy` ← P1 #27 (123,0°) `dshdy` [konec 4–6 z 6, položka čtena `dseedy`] | 276×; rozkladů s nejmenším počtem kusů: 1 |
| `dy` | 1 | `dy` ← P1 #27 (123,0°) `dshdy` [konec 5–6 z 6, položka čtena `dseedy`] | 274×; rozkladů s nejmenším počtem kusů: 1 |
| `qokaiin` | 2 | `qok` ← P1 #40 (222,3°) `qokar` [začátek 1–3 z 4] + `aiin` ← P3 #28 (256,1°) `aiin` [celá] | 265×; rozkladů s nejmenším počtem kusů: 1 |
| `al` | 1 | `al` ← V (317,0°) `dairal` [konec 3 z 3] | 261×; rozkladů s nejmenším počtem kusů: 1; bez písmen nejde |
| `dal` | 1 | `dal` ← P1 #34 (176,6°) `dal` [celá] | 240×; rozkladů s nejmenším počtem kusů: 1 |
| `okaiin` | 2 | `ok` ← P1 #6 (343,6°) `okees` [začátek 1–2 z 5] + `aiin` ← P4 #6 (337,1°) `aiin` [celá] | 216×; rozkladů s nejmenším počtem kusů: 1 |
| `dain` | 2 | `d` ← P1 #8 (353,9°) `d` [celá] + `ain` ← není na kole | 214×; rozkladů s nejmenším počtem kusů: 1; bez písmen nejde |
| `chor` | 1 | `eeor` ← P3 #22 (181,9°) `tchor` [konec 2–5 z 5] | 209×; rozkladů s nejmenším počtem kusů: 1 |
| `o` | 1 | `o` ← P1 #7 (351,2°) `o` [celá] | 200×; rozkladů s nejmenším počtem kusů: 1; bez písmen nejde |
| `qokal` | 2 | `qo` ← P1 #40 (222,3°) `qokar` [začátek 1–2 z 4] + `kal` ← P1 #41 (233,3°) `okal` [konec 2–3 z 3] | 197×; rozkladů s nejmenším počtem kusů: 3 |
| `l` | 1 | `l` ← P1 #10 (9,4°) `l` [celá] | 188×; rozkladů s nejmenším počtem kusů: 1; bez písmen nejde |
| `shol` | 2 | `de` ← P1 #14 (30,2°) `defo` [začátek 1–2 z 4] + `eol` ← P3 #10 (32,1°) `lkeeol` [konec 4–6 z 6] | 186×; čtení `sh→dee`; rozkladů s nejmenším počtem kusů: 19 |
| `cheey` | 1 | `eeeey` ← P1 #30 (148,3°) `pchchy` [konec 2–6 z 6] | 185×; rozkladů s nejmenším počtem kusů: 1 |
| `okeey` | 1 | `okeey` ← P1 #38 (202,3°) `okeey` [celá] | 184×; rozkladů s nejmenším počtem kusů: 1 |
| `cheol` | 2 | `ee` ← P1 #46 (258,7°) `shkeal` [začátek 1–2 z 6, položka čtena `eeskeal`] + `eol` ← P3 #10 (32,1°) `lkeeol` [konec 4–6 z 6] | 172×; rozkladů s nejmenším počtem kusů: 3 |
| `r` | 1 | `r` ← P1 #32 (162,7°) `r` [celá] | 168×; rozkladů s nejmenším počtem kusů: 1; bez písmen nejde |
| `otedy` | 2 | `ot` ← P1 #26 (114,1°) `otey` [začátek 1–2 z 4] + `edy` ← P1 #27 (123,0°) `dshdy` [konec 4–6 z 6, položka čtena `dseedy`] | 165×; rozkladů s nejmenším počtem kusů: 2 |
| `chy` | 1 | `eey` ← P1 #30 (148,3°) `pchchy` [konec 4–6 z 6] | 164×; rozkladů s nejmenším počtem kusů: 1 |
| `qokar` | 1 | `qokar` ← P1 #40 (222,3°) `qokar` [celá] | 159×; rozkladů s nejmenším počtem kusů: 1 |
| `okal` | 1 | `okal` ← P1 #41 (233,3°) `okal` [celá] | 156×; rozkladů s nejmenším počtem kusů: 1 |
| `otaiin` | 2 | `ot` ← P1 #26 (114,1°) `otey` [začátek 1–2 z 4] + `aiin` ← P4 #6 (337,1°) `aiin` [celá] | 155×; rozkladů s nejmenším počtem kusů: 1 |
| `otar` | 1 | `otar` ← S (255,0°) `otardaly` [začátek 1–3 z 6] | 152×; rozkladů s nejmenším počtem kusů: 1 |
| `sheey` | 2 | `de` ← P1 #14 (30,2°) `defo` [začátek 1–2 z 4] + `eeey` ← P3 #3 (329,3°) `ofchey` [konec 3–6 z 6] | 149×; čtení `sh→dee`; rozkladů s nejmenším počtem kusů: 27 |
| `chdy` | 1 | `eedy` ← P1 #27 (123,0°) `dshdy` [konec 3–6 z 6, položka čtena `dseedy`] | 146×; rozkladů s nejmenším počtem kusů: 1 |
| `qoky` | 2 | `qo` ← P1 #40 (222,3°) `qokar` [začátek 1–2 z 4] + `ky` ← P4 #31 (228,8°) `sheky` [konec 5–6 z 6, položka čtena `seeeky`] | 146×; rozkladů s nejmenším počtem kusů: 2 |
| `oteey` | 2 | `ot` ← P1 #26 (114,1°) `otey` [začátek 1–2 z 4] + `eey` ← P1 #30 (148,3°) `pchchy` [konec 4–6 z 6] | 145×; rozkladů s nejmenším počtem kusů: 3 |
| `qol` | 2 | `qo` ← P1 #40 (222,3°) `qokar` [začátek 1–2 z 4] + `l` ← P2 #53 (222,3°, řada 2/4) `l` [celá] | 142×; rozkladů s nejmenším počtem kusů: 2; bez písmen nejde |
| `chckhy` | 2 | `ee` ← P1 #46 (258,7°) `shkeal` [začátek 1–2 z 6, položka čtena `eeskeal`] + `eeky` ← P4 #31 (228,8°) `sheky` [konec 3–6 z 6, položka čtena `seeeky`] | 141×; čtení `ckh→eek`; rozkladů s nejmenším počtem kusů: 9 |
| `okain` | 2 | `ok` ← P1 #6 (343,6°) `okees` [začátek 1–2 z 5] + `ain` ← není na kole | 141×; rozkladů s nejmenším počtem kusů: 1; bez písmen nejde |
| `okar` | 1 | `okar` ← P1 #40 (222,3°) `qokar` [konec 2–4 z 4] | 140×; rozkladů s nejmenším počtem kusů: 1 |
| `otal` | 1 | `otal` ← P3 #29 (267,7°) `otal` [celá] | 137×; rozkladů s nejmenším počtem kusů: 1 |
| `saiin` | 1 | `saiin` ← P1 #51 (297,6°) `saiin` [celá] | 127×; rozkladů s nejmenším počtem kusů: 1 |
| `sho` | 1 | `deeo` ← P3 #20 (154,3°) `deeodal` [začátek 1–4 z 6] | 125×; čtení `sh→dee`; rozkladů s nejmenším počtem kusů: 1 |
| `okedy` | 2 | `ok` ← P1 #6 (343,6°) `okees` [začátek 1–2 z 5] + `edy` ← P1 #27 (123,0°) `dshdy` [konec 4–6 z 6, položka čtena `dseedy`] | 120×; rozkladů s nejmenším počtem kusů: 2 |
| `oty` | 1 | `oty` ← P1 #29 (143,8°) `oty` [celá] | 118×; rozkladů s nejmenším počtem kusů: 1 |
| `lchedy` | 3 | `l` ← P1 #10 (9,4°) `l` [celá] + `ee` ← P3 #4 (344,1°) `shes` [začátek 1–2 z 5, položka čtena `eeses`] + `edy` ← P1 #27 (123,0°) `dshdy` [konec 4–6 z 6, položka čtena `dseedy`] | 116×; rozkladů s nejmenším počtem kusů: 4; bez písmen nejde; pozpátku: 2 kusů (`le` ← S (135,0°) `okeely` [pozpátku, uvnitř 4–5 z 6] + `eedy` ← P1 #27 (123,0°) `dshdy` [konec 3–6 z 6, položka čtena `dseedy`]) |
| `ain` | 1 | `ain` ← není na kole | 113×; rozkladů s nejmenším počtem kusů: 1; bez písmen nejde |
| `dair` | 1 | `dair` ← V (317,0°) `dairal` [začátek 1–2 z 3] | 111×; rozkladů s nejmenším počtem kusů: 1 |
| `okeedy` | 2 | `ok` ← P1 #6 (343,6°) `okees` [začátek 1–2 z 5] + `eedy` ← P1 #27 (123,0°) `dshdy` [konec 3–6 z 6, položka čtena `dseedy`] | 111×; rozkladů s nejmenším počtem kusů: 3 |
| `dol` | 2 | `d` ← P1 #8 (353,9°) `d` [celá] + `ol` ← P3 #10 (32,1°) `lkeeol` [konec 5–6 z 6] | 109×; rozkladů s nejmenším počtem kusů: 1; bez písmen nejde |
| `qokey` | 2 | `qo` ← P1 #40 (222,3°) `qokar` [začátek 1–2 z 4] + `key` ← P1 #13 (21,8°) `okey` [konec 2–4 z 4] | 108×; rozkladů s nejmenším počtem kusů: 3 |
| `sheol` | 2 | `de` ← P1 #14 (30,2°) `defo` [začátek 1–2 z 4] + `eeol` ← P3 #10 (32,1°) `lkeeol` [konec 3–6 z 6] | 108×; čtení `sh→dee`; rozkladů s nejmenším počtem kusů: 24 |
| `oteedy` | 2 | `ot` ← P1 #26 (114,1°) `otey` [začátek 1–2 z 4] + `eedy` ← P1 #27 (123,0°) `dshdy` [konec 3–6 z 6, položka čtena `dseedy`] | 106×; rozkladů s nejmenším počtem kusů: 3 |
| `cthy` | 1 | `eety` ← P3 #18 (130,9°) `chety` [konec 2–5 z 5] | 104×; čtení `cth→eet`; rozkladů s nejmenším počtem kusů: 1 |
| `oky` | 2 | `o` ← P1 #7 (351,2°) `o` [celá] + `ky` ← P4 #31 (228,8°) `sheky` [konec 5–6 z 6, položka čtena `seeeky`] | 104×; rozkladů s nejmenším počtem kusů: 2; bez písmen nejde |
| `qokol` | 2 | `qok` ← P1 #40 (222,3°) `qokar` [začátek 1–3 z 4] + `ol` ← S (196,0°) `olkeedal` [začátek 1–2 z 7] | 98×; rozkladů s nejmenším počtem kusů: 1 |
| `shy` | 1 | `eedy` ← P1 #27 (123,0°) `dshdy` [konec 3–6 z 6, položka čtena `dseedy`] | 98×; čtení `sh→eed`; rozkladů s nejmenším počtem kusů: 1 |
| `otain` | 2 | `ot` ← P1 #26 (114,1°) `otey` [začátek 1–2 z 4] + `ain` ← není na kole | 96×; rozkladů s nejmenším počtem kusů: 1; bez písmen nejde |
| `shor` | 2 | `de` ← P1 #14 (30,2°) `defo` [začátek 1–2 z 4] + `eor` ← P3 #22 (181,9°) `tchor` [konec 3–5 z 5] | 96×; čtení `sh→dee`; rozkladů s nejmenším počtem kusů: 19 |
| `cheor` | 2 | `ee` ← P1 #46 (258,7°) `shkeal` [začátek 1–2 z 6, položka čtena `eeskeal`] + `eor` ← S (224,0°) `ocfhor` [konec 4–6 z 6, položka čtena `ofeeor`] | 94×; rozkladů s nejmenším počtem kusů: 3 |
| `chody` | 1 | `eeody` ← P4 #32 (248,8°) `oteeody` [konec 3–7 z 7] | 92×; rozkladů s nejmenším počtem kusů: 1 |
| `cheody` | 2 | `ee` ← P1 #46 (258,7°) `shkeal` [začátek 1–2 z 6, položka čtena `eeskeal`] + `eody` ← P4 #32 (248,8°) `oteeody` [konec 4–7 z 7] | 91×; rozkladů s nejmenším počtem kusů: 3 |
| `qotedy` | 3 | `qo` ← P1 #40 (222,3°) `qokar` [začátek 1–2 z 4] + `te` ← P3 #22 (181,9°) `tchor` [začátek 1–2 z 5] + `dy` ← P1 #35 (182,7°) `karody` [konec 4–5 z 5] | 89×; rozkladů s nejmenším počtem kusů: 4 |
| `dam` | 1 | `dam` ← P1 #17 (43,8°) `rkedam` [konec 4–5 z 5] | 88×; rozkladů s nejmenším počtem kusů: 1 |
| `qoty` | 2 | `qo` ← P1 #40 (222,3°) `qokar` [začátek 1–2 z 4] + `ty` ← P1 #29 (143,8°) `oty` [konec 2–3 z 3] | 88×; rozkladů s nejmenším počtem kusů: 2 |
| `am` | 1 | `am` ← P1 #17 (43,8°) `rkedam` [konec 5 z 5] | 86×; rozkladů s nejmenším počtem kusů: 1; bez písmen nejde |
| `air` | 1 | `air` ← V (317,0°) `dairal` [uvnitř 2 z 3] | 84×; rozkladů s nejmenším počtem kusů: 1; bez písmen nejde |
| `char` | 2 | `ee` ← P1 #46 (258,7°) `shkeal` [začátek 1–2 z 6, položka čtena `eeskeal`] + `ar` ← P4 #19 (85,9°) `ar` [celá] | 84×; rozkladů s nejmenším počtem kusů: 2 |
| `sheedy` | 2 | `dee` ← P1 #27 (123,0°) `dshdy` [začátek 1–3 z 6, položka čtena `deesdy`] + `eedy` ← P1 #27 (123,0°) `dshdy` [konec 3–6 z 6, položka čtena `dseedy`] | 83×; čtení `sh→dee`; rozkladů s nejmenším počtem kusů: 21 |
| `otol` | 2 | `ot` ← P1 #26 (114,1°) `otey` [začátek 1–2 z 4] + `ol` ← P1 #19 (61,8°) `ofol` [konec 3–4 z 4] | 82×; rozkladů s nejmenším počtem kusů: 2 |
| `chcthy` | 2 | `ee` ← P1 #46 (258,7°) `shkeal` [začátek 1–2 z 6, položka čtena `eeskeal`] + `eety` ← P3 #18 (130,9°) `chety` [konec 2–5 z 5] | 81×; čtení `cth→eet`; rozkladů s nejmenším počtem kusů: 7 |
| `sar` | 1 | `sar` ← P1 #20 (69,5°) `sar` [celá] | 81×; rozkladů s nejmenším počtem kusů: 1 |
| `kaiin` | 2 | `k` ← P1 #49 (284,6°) `k` [celá] + `aiin` ← P3 #28 (256,1°) `aiin` [celá] | 79×; rozkladů s nejmenším počtem kusů: 1; bez písmen nejde |
| `qotaiin` | 3 | `qo` ← P1 #40 (222,3°) `qokar` [začátek 1–2 z 4] + `t` ← P2 #62 (264,4°, řada 11/4) `t` [celá] + `aiin` ← P3 #28 (256,1°) `aiin` [celá] | 79×; rozkladů s nejmenším počtem kusů: 2; bez písmen nejde |
| `cho` | 1 | `eeo` ← P3 #7 (8,1°) `okeeod` [uvnitř 3–5 z 6] | 78×; rozkladů s nejmenším počtem kusů: 1 |
| `okol` | 2 | `ok` ← P1 #6 (343,6°) `okees` [začátek 1–2 z 5] + `ol` ← P3 #10 (32,1°) `lkeeol` [konec 5–6 z 6] | 78×; rozkladů s nejmenším počtem kusů: 1 |
| `qoteedy` | 3 | `qo` ← P1 #40 (222,3°) `qokar` [začátek 1–2 z 4] + `te` ← P3 #22 (181,9°) `tchor` [začátek 1–2 z 5] + `edy` ← P1 #27 (123,0°) `dshdy` [konec 4–6 z 6, položka čtena `dseedy`] | 77×; rozkladů s nejmenším počtem kusů: 6 |
| `cheo` | 2 | `ee` ← P1 #46 (258,7°) `shkeal` [začátek 1–2 z 6, položka čtena `eeskeal`] + `eo` ← P4 #32 (248,8°) `oteeody` [uvnitř 4–5 z 7] | 76×; rozkladů s nejmenším počtem kusů: 3 |
| `qokchy` | 2 | `qo` ← P1 #40 (222,3°) `qokar` [začátek 1–2 z 4] + `keey` ← P1 #38 (202,3°) `okeey` [konec 2–5 z 5] | 68×; rozkladů s nejmenším počtem kusů: 3 |
| `sol` | 2 | `s` ← P1 #23 (96,2°) `s` [celá] + `ol` ← P1 #19 (61,8°) `ofol` [konec 3–4 z 4] | 67×; rozkladů s nejmenším počtem kusů: 2; bez písmen nejde |
| `dor` | 2 | `d` ← P1 #8 (353,9°) `d` [celá] + `or` ← S (224,0°) `ocfhor` [konec 5–6 z 6, položka čtena `ofeeor`] | 66×; rozkladů s nejmenším počtem kusů: 1; bez písmen nejde |
| `odaiin` | 2 | `od` ← P3 #7 (8,1°) `okeeod` [konec 5–6 z 6] + `aiin` ← P4 #6 (337,1°) `aiin` [celá] | 66×; rozkladů s nejmenším počtem kusů: 2 |
| `cheky` | 1 | `eeeky` ← P4 #31 (228,8°) `sheky` [konec 2–6 z 6, položka čtena `seeeky`] | 65×; rozkladů s nejmenším počtem kusů: 1 |
| `d` | 1 | `d` ← P1 #8 (353,9°) `d` [celá] | 65×; rozkladů s nejmenším počtem kusů: 1; bez písmen nejde |
| `okey` | 1 | `okey` ← P1 #13 (21,8°) `okey` [celá] | 65×; rozkladů s nejmenším počtem kusů: 1 |
| `okeol` | 2 | `ok` ← P1 #6 (343,6°) `okees` [začátek 1–2 z 5] + `eol` ← P3 #10 (32,1°) `lkeeol` [konec 4–6 z 6] | 64×; rozkladů s nejmenším počtem kusů: 2 |
| `qotar` | 2 | `qo` ← P1 #40 (222,3°) `qokar` [začátek 1–2 z 4] + `tar` ← S (255,0°) `otardaly` [uvnitř 2–3 z 6] | 64×; rozkladů s nejmenším počtem kusů: 2 |
| `raiin` | 2 | `r` ← P1 #32 (162,7°) `r` [celá] + `aiin` ← P3 #28 (256,1°) `aiin` [celá] | 64×; rozkladů s nejmenším počtem kusů: 1; bez písmen nejde; s `r`↔`s`: 1 kusů (`saiin` ← P1 #51 (297,6°) `saiin` [celá]) |
| `sain` | 2 | `s` ← P1 #23 (96,2°) `s` [celá] + `ain` ← není na kole | 64×; rozkladů s nejmenším počtem kusů: 1; bez písmen nejde |
| `keedy` | 2 | `ke` ← P3 #24 (207,2°) `kedar` [začátek 1–2 z 4] + `edy` ← P1 #27 (123,0°) `dshdy` [konec 4–6 z 6, položka čtena `dseedy`] | 62×; rozkladů s nejmenším počtem kusů: 4 |
| `qotchy` | 3 | `qo` ← P1 #40 (222,3°) `qokar` [začátek 1–2 z 4] + `te` ← P3 #22 (181,9°) `tchor` [začátek 1–2 z 5] + `ey` ← P1 #38 (202,3°) `okeey` [konec 4–5 z 5] | 62×; rozkladů s nejmenším počtem kusů: 6 |
| `oly` | 2 | `o` ← P1 #7 (351,2°) `o` [celá] + `ly` ← S (135,0°) `okeely` [konec 5–6 z 6] | 61×; rozkladů s nejmenším počtem kusů: 2; bez písmen nejde |
| `otey` | 1 | `otey` ← P1 #26 (114,1°) `otey` [celá] | 60×; rozkladů s nejmenším počtem kusů: 1 |
| `qotain` | 3 | `qo` ← P1 #40 (222,3°) `qokar` [začátek 1–2 z 4] + `t` ← P2 #62 (264,4°, řada 11/4) `t` [celá] + `ain` ← není na kole | 60×; rozkladů s nejmenším počtem kusů: 2; bez písmen nejde |
| `shckhy` | 2 | `de` ← P1 #14 (30,2°) `defo` [začátek 1–2 z 4] + `eeeky` ← P4 #31 (228,8°) `sheky` [konec 2–6 z 6, položka čtena `seeeky`] | 60×; čtení `sh→dee`, `ckh→eek`; rozkladů s nejmenším počtem kusů: 78 |
| `cheedy` | 2 | `ee` ← P1 #46 (258,7°) `shkeal` [začátek 1–2 z 6, položka čtena `eeskeal`] + `eedy` ← P1 #27 (123,0°) `dshdy` [konec 3–6 z 6, položka čtena `dseedy`] | 59×; rozkladů s nejmenším počtem kusů: 3 |
| `kar` | 1 | `kar` ← P1 #35 (182,7°) `karody` [začátek 1–2 z 5] | 59×; rozkladů s nejmenším počtem kusů: 1 |
| `qotal` | 2 | `qo` ← P1 #40 (222,3°) `qokar` [začátek 1–2 z 4] + `tal` ← P3 #29 (267,7°) `otal` [konec 2–3 z 3] | 59×; rozkladů s nejmenším počtem kusů: 2 |
| `ykeey` | 2 | `y` ← P1 #24 (100,2°) `y` [celá] + `keey` ← P1 #38 (202,3°) `okeey` [konec 2–5 z 5] | 57×; rozkladů s nejmenším počtem kusů: 1; bez písmen nejde |
| `cthol` | 2 | `te` ← P3 #22 (181,9°) `tchor` [začátek 1–2 z 5] + `eol` ← P3 #10 (32,1°) `lkeeol` [konec 4–6 z 6] | 56×; čtení `cth→tee`; rozkladů s nejmenším počtem kusů: 6 |
| `keey` | 1 | `keey` ← P1 #38 (202,3°) `okeey` [konec 2–5 z 5] | 56×; rozkladů s nejmenším počtem kusů: 1 |
| `shody` | 2 | `de` ← P1 #14 (30,2°) `defo` [začátek 1–2 z 4] + `eody` ← P4 #32 (248,8°) `oteeody` [konec 4–7 z 7] | 53×; čtení `sh→dee`; rozkladů s nejmenším počtem kusů: 20 |
| `olaiin` | 2 | `ol` ← P1 #19 (61,8°) `ofol` [konec 3–4 z 4] + `aiin` ← P4 #6 (337,1°) `aiin` [celá] | 52×; rozkladů s nejmenším počtem kusů: 1 |
| `chear` | 2 | `eee` ← P3 #16 (102,4°) `chedaiin` [začátek 1–3 z 5] + `ar` ← P4 #19 (85,9°) `ar` [celá] | 51×; rozkladů s nejmenším počtem kusů: 2 |
| `qo` | 1 | `qo` ← P1 #40 (222,3°) `qokar` [začátek 1–2 z 4] | 51×; rozkladů s nejmenším počtem kusů: 1 |
| `qokchdy` | 2 | `qok` ← P1 #40 (222,3°) `qokar` [začátek 1–3 z 4] + `eedy` ← P1 #27 (123,0°) `dshdy` [konec 3–6 z 6, položka čtena `dseedy`] | 51×; rozkladů s nejmenším počtem kusů: 1 |
| `sor` | 2 | `s` ← P1 #23 (96,2°) `s` [celá] + `or` ← P3 #22 (181,9°) `tchor` [konec 4–5 z 5] | 51×; rozkladů s nejmenším počtem kusů: 2; bez písmen nejde; s `r`↔`s`: 1 kusů (`sos` ← P1 #12 (16,1°) `sos` [celá]) |
| `cthey` | 2 | `ee` ← P1 #46 (258,7°) `shkeal` [začátek 1–2 z 6, položka čtena `eeskeal`] + `tey` ← P3 #2 (316,6°) `otey` [konec 2–4 z 4] | 50×; čtení `cth→eet`; rozkladů s nejmenším počtem kusů: 6 |
| `opchedy` | 3 | `op` ← P1 #33 (166,1°) `opaiin` [začátek 1–2 z 3] + `ee` ← P3 #18 (130,9°) `chety` [začátek 1–2 z 5] + `edy` ← P1 #27 (123,0°) `dshdy` [konec 4–6 z 6, položka čtena `dseedy`] | 50×; rozkladů s nejmenším počtem kusů: 7 |
| `qokeol` | 2 | `qok` ← P1 #40 (222,3°) `qokar` [začátek 1–3 z 4] + `eol` ← P3 #10 (32,1°) `lkeeol` [konec 4–6 z 6] | 50×; rozkladů s nejmenším počtem kusů: 1 |
| `chal` | 2 | `e` ← P2 #16 (33,6°, řada 16/1) `e` [celá] + `eal` ← P1 #46 (258,7°) `shkeal` [konec 5–6 z 6, položka čtena `seekeal`] | 49×; rozkladů s nejmenším počtem kusů: 2; bez písmen nejde |
| `lchey` | 2 | `l` ← P1 #10 (9,4°) `l` [celá] + `eeey` ← P3 #3 (329,3°) `ofchey` [konec 3–6 z 6] | 49×; rozkladů s nejmenším počtem kusů: 1; bez písmen nejde |
| `sal` | 1 | `sal` ← P1 #2 (311,6°) `saly` [začátek 1–2 z 3] | 49×; rozkladů s nejmenším počtem kusů: 1 |
| `sheody` | 2 | `de` ← P1 #14 (30,2°) `defo` [začátek 1–2 z 4] + `eeody` ← P4 #32 (248,8°) `oteeody` [konec 3–7 z 7] | 49×; čtení `sh→dee`; rozkladů s nejmenším počtem kusů: 24 |
| `checkhy` | 2 | `ee` ← P1 #46 (258,7°) `shkeal` [začátek 1–2 z 6, položka čtena `eeskeal`] + `eeeky` ← P4 #31 (228,8°) `sheky` [konec 2–6 z 6, položka čtena `seeeky`] | 48×; čtení `ckh→eek`; rozkladů s nejmenším počtem kusů: 6 |
| `lkaiin` | 2 | `lk` ← P3 #10 (32,1°) `lkeeol` [začátek 1–2 z 6] + `aiin` ← P4 #6 (337,1°) `aiin` [celá] | 48×; rozkladů s nejmenším počtem kusů: 1 |
| `otam` | 2 | `ot` ← P1 #26 (114,1°) `otey` [začátek 1–2 z 4] + `am` ← S (43,0°) `otodaram` [konec 6 z 6] | 48×; rozkladů s nejmenším počtem kusů: 1; bez písmen nejde |
| `sheo` | 2 | `de` ← P1 #14 (30,2°) `defo` [začátek 1–2 z 4] + `eeo` ← P3 #10 (32,1°) `lkeeol` [uvnitř 3–5 z 6] | 48×; čtení `sh→dee`; rozkladů s nejmenším počtem kusů: 25 |
| `aiiin` | 1 | `aiiin` ← není na kole | 47×; rozkladů s nejmenším počtem kusů: 1; bez písmen nejde |
| `chaiin` | 2 | `ee` ← P1 #46 (258,7°) `shkeal` [začátek 1–2 z 6, položka čtena `eeskeal`] + `aiin` ← P3 #28 (256,1°) `aiin` [celá] | 47×; rozkladů s nejmenším počtem kusů: 1 |
| `kedy` | 2 | `ke` ← P3 #24 (207,2°) `kedar` [začátek 1–2 z 4] + `dy` ← P1 #35 (182,7°) `karody` [konec 4–5 z 5] | 47×; rozkladů s nejmenším počtem kusů: 3 |
| `ody` | 1 | `ody` ← P1 #35 (182,7°) `karody` [konec 3–5 z 5] | 47×; rozkladů s nejmenším počtem kusů: 1 |
| `sheor` | 2 | `de` ← P1 #14 (30,2°) `defo` [začátek 1–2 z 4] + `eeor` ← P3 #22 (181,9°) `tchor` [konec 2–5 z 5] | 47×; čtení `sh→dee`; rozkladů s nejmenším počtem kusů: 24 |
| `chodaiin` | 2 | `eeod` ← P3 #7 (8,1°) `okeeod` [konec 3–6 z 6] + `aiin` ← P4 #6 (337,1°) `aiin` [celá] | 46×; rozkladů s nejmenším počtem kusů: 2 |
| `ykaiin` | 3 | `y` ← P1 #24 (100,2°) `y` [celá] + `k` ← P2 #24 (74,8°, řada 7/2) `k` [celá] + `aiin` ← P4 #6 (337,1°) `aiin` [celá] | 46×; rozkladů s nejmenším počtem kusů: 1; bez písmen nejde; pozpátku: 2 kusů (`yk` ← P4 #31 (228,8°) `sheky` [pozpátku, konec 5–6 z 6, položka čtena `seeeky`] + `aiin` ← P3 #28 (256,1°) `aiin` [celá]) |
| `olkeedy` | 2 | `olk` ← S (196,0°) `olkeedal` [začátek 1–3 z 7] + `eedy` ← P1 #27 (123,0°) `dshdy` [konec 3–6 z 6, položka čtena `dseedy`] | 45×; rozkladů s nejmenším počtem kusů: 4 |
| `shdy` | 1 | `deedy` ← P1 #27 (123,0°) `dshdy` [konec 2–6 z 6, položka čtena `ddeedy`] | 45×; čtení `sh→dee`; rozkladů s nejmenším počtem kusů: 9 |
| `taiin` | 2 | `t` ← P2 #11 (1,7°, řada 11/1) `t` [celá] + `aiin` ← P4 #6 (337,1°) `aiin` [celá] | 45×; rozkladů s nejmenším počtem kusů: 1; bez písmen nejde |
| `tol` | 2 | `t` ← P2 #11 (1,7°, řada 11/1) `t` [celá] + `ol` ← P3 #10 (32,1°) `lkeeol` [konec 5–6 z 6] | 45×; rozkladů s nejmenším počtem kusů: 2; bez písmen nejde |
| `otchy` | 2 | `ot` ← P1 #26 (114,1°) `otey` [začátek 1–2 z 4] + `eey` ← P1 #30 (148,3°) `pchchy` [konec 4–6 z 6] | 44×; rozkladů s nejmenším počtem kusů: 3 |
| `qotol` | 3 | `qo` ← P1 #40 (222,3°) `qokar` [začátek 1–2 z 4] + `t` ← P2 #62 (264,4°, řada 11/4) `t` [celá] + `ol` ← S (196,0°) `olkeedal` [začátek 1–2 z 7] | 44×; rozkladů s nejmenším počtem kusů: 4; bez písmen nejde |
| `cthor` | 1 | `teeor` ← P3 #22 (181,9°) `tchor` [celá] | 43×; čtení `cth→tee`; rozkladů s nejmenším počtem kusů: 1 |
| `kain` | 2 | `k` ← P1 #49 (284,6°) `k` [celá] + `ain` ← není na kole | 43×; rozkladů s nejmenším počtem kusů: 1; bez písmen nejde |
| `qodaiin` | 2 | `qo` ← P1 #40 (222,3°) `qokar` [začátek 1–2 z 4] + `daiin` ← P3 #27 (242,2°) `daiin` [celá] | 43×; rozkladů s nejmenším počtem kusů: 1 |
| `ches` | 1 | `eees` ← P1 #9 (357,8°) `soefchees` [konec 6–9 z 9] | 42×; rozkladů s nejmenším počtem kusů: 1 |
| `qoteey` | 3 | `qo` ← P1 #40 (222,3°) `qokar` [začátek 1–2 z 4] + `te` ← P3 #22 (181,9°) `tchor` [začátek 1–2 z 5] + `ey` ← P1 #38 (202,3°) `okeey` [konec 4–5 z 5] | 42×; rozkladů s nejmenším počtem kusů: 6 |
| `tar` | 1 | `tar` ← S (255,0°) `otardaly` [uvnitř 2–3 z 6] | 42×; rozkladů s nejmenším počtem kusů: 1 |
| `oteody` | 2 | `ot` ← P1 #26 (114,1°) `otey` [začátek 1–2 z 4] + `eody` ← P4 #32 (248,8°) `oteeody` [konec 4–7 z 7] | 41×; rozkladů s nejmenším počtem kusů: 2 |
| `choky` | 2 | `eeo` ← P3 #7 (8,1°) `okeeod` [uvnitř 3–5 z 6] + `ky` ← P4 #31 (228,8°) `sheky` [konec 5–6 z 6, položka čtena `seeeky`] | 40×; rozkladů s nejmenším počtem kusů: 1 |
| `lshedy` | 3 | `l` ← P1 #10 (9,4°) `l` [celá] + `de` ← P3 #4 (344,1°) `shes` [začátek 1–2 z 5, položka čtena `deees`] + `eedy` ← P1 #27 (123,0°) `dshdy` [konec 3–6 z 6, položka čtena `dseedy`] | 40×; čtení `sh→dee`; rozkladů s nejmenším počtem kusů: 33; bez písmen nejde; pozpátku: 2 kusů (`le` ← S (135,0°) `okeely` [pozpátku, uvnitř 4–5 z 6] + `deedy` ← P1 #27 (123,0°) `dshdy` [konec 2–6 z 6, položka čtena `ddeedy`]) |
| `otor` | 2 | `ot` ← P1 #26 (114,1°) `otey` [začátek 1–2 z 4] + `or` ← P3 #22 (181,9°) `tchor` [konec 4–5 z 5] | 40×; rozkladů s nejmenším počtem kusů: 2 |
| `qokchedy` | 3 | `qo` ← P1 #40 (222,3°) `qokar` [začátek 1–2 z 4] + `ke` ← P3 #24 (207,2°) `kedar` [začátek 1–2 z 4] + `eedy` ← P1 #27 (123,0°) `dshdy` [konec 3–6 z 6, položka čtena `dseedy`] | 40×; rozkladů s nejmenším počtem kusů: 8 |
| `tedy` | 2 | `te` ← P3 #22 (181,9°) `tchor` [začátek 1–2 z 5] + `dy` ← P1 #35 (182,7°) `karody` [konec 4–5 z 5] | 40×; rozkladů s nejmenším počtem kusů: 2 |
| `chedaiin` | 1 | `eeedaiin` ← P3 #16 (102,4°) `chedaiin` [celá] | 39×; rozkladů s nejmenším počtem kusů: 1 |
| `chos` | 2 | `ee` ← P1 #46 (258,7°) `shkeal` [začátek 1–2 z 6, položka čtena `eeskeal`] + `os` ← P1 #3 (323,5°) `soeos` [konec 4–5 z 5] | 39×; rozkladů s nejmenším počtem kusů: 3; s `r`↔`s`: 1 kusů (`eeor` ← P3 #22 (181,9°) `tchor` [konec 2–5 z 5]) |
| `choty` | 2 | `ee` ← P1 #46 (258,7°) `shkeal` [začátek 1–2 z 6, položka čtena `eeskeal`] + `oty` ← P1 #29 (143,8°) `oty` [celá] | 39×; rozkladů s nejmenším počtem kusů: 2 |
| `lkeey` | 2 | `lk` ← P3 #10 (32,1°) `lkeeol` [začátek 1–2 z 6] + `eey` ← P3 #3 (329,3°) `ofchey` [konec 4–6 z 6] | 39×; rozkladů s nejmenším počtem kusů: 4 |
| `lor` | 2 | `l` ← P1 #10 (9,4°) `l` [celá] + `or` ← S (224,0°) `ocfhor` [konec 5–6 z 6, položka čtena `ofeeor`] | 39×; rozkladů s nejmenším počtem kusů: 1; bez písmen nejde |
| `olchedy` | 3 | `ol` ← P1 #19 (61,8°) `ofol` [konec 3–4 z 4] + `ee` ← P3 #16 (102,4°) `chedaiin` [začátek 1–2 z 5] + `edy` ← P1 #27 (123,0°) `dshdy` [konec 4–6 z 6, položka čtena `dseedy`] | 39×; rozkladů s nejmenším počtem kusů: 4 |
| `ytaiin` | 2 | `yt` ← P1 #22 (89,5°) `yty` [začátek 1–2 z 3] + `aiin` ← P4 #6 (337,1°) `aiin` [celá] | 39×; rozkladů s nejmenším počtem kusů: 1 |
| `chees` | 1 | `eeees` ← P1 #9 (357,8°) `soefchees` [konec 5–9 z 9] | 38×; rozkladů s nejmenším počtem kusů: 1 |
| `lol` | 2 | `l` ← P1 #10 (9,4°) `l` [celá] + `ol` ← P3 #10 (32,1°) `lkeeol` [konec 5–6 z 6] | 38×; rozkladů s nejmenším počtem kusů: 1; bez písmen nejde |
| `olkeey` | 2 | `ol` ← P1 #19 (61,8°) `ofol` [konec 3–4 z 4] + `keey` ← P1 #38 (202,3°) `okeey` [konec 2–5 z 5] | 38×; rozkladů s nejmenším počtem kusů: 4 |
| `cheos` | 2 | `ee` ← P1 #46 (258,7°) `shkeal` [začátek 1–2 z 6, položka čtena `eeskeal`] + `eos` ← P1 #3 (323,5°) `soeos` [konec 3–5 z 5] | 37×; rozkladů s nejmenším počtem kusů: 2 |
| `kol` | 2 | `k` ← P1 #49 (284,6°) `k` [celá] + `ol` ← S (196,0°) `olkeedal` [začátek 1–2 z 7] | 37×; rozkladů s nejmenším počtem kusů: 1; bez písmen nejde |
| `lkeedy` | 2 | `lk` ← P3 #10 (32,1°) `lkeeol` [začátek 1–2 z 6] + `eedy` ← P1 #27 (123,0°) `dshdy` [konec 3–6 z 6, položka čtena `dseedy`] | 37×; rozkladů s nejmenším počtem kusů: 4 |
| `okeody` | 2 | `ok` ← P1 #6 (343,6°) `okees` [začátek 1–2 z 5] + `eody` ← P4 #32 (248,8°) `oteeody` [konec 4–7 z 7] | 37×; rozkladů s nejmenším počtem kusů: 2 |
| `oteol` | 2 | `ot` ← P1 #26 (114,1°) `otey` [začátek 1–2 z 4] + `eol` ← P3 #10 (32,1°) `lkeeol` [konec 4–6 z 6] | 37×; rozkladů s nejmenším počtem kusů: 2 |
| `sy` | 2 | `s` ← P1 #23 (96,2°) `s` [celá] + `y` ← P3 #15 (96,3°) `y` [celá] | 37×; rozkladů s nejmenším počtem kusů: 1; bez písmen nejde |
| `kchy` | 1 | `keey` ← P1 #38 (202,3°) `okeey` [konec 2–5 z 5] | 36×; rozkladů s nejmenším počtem kusů: 1 |
| `oiin` | 3 | `o` ← P1 #7 (351,2°) `o` [celá] + `i` ← není na kole + `n` ← není na kole | 36×; rozkladů s nejmenším počtem kusů: 1; bez písmen nejde |
| `pchedy` | 2 | `pe` ← P1 #30 (148,3°) `pchchy` [začátek 1–2 z 6] + `eedy` ← P1 #27 (123,0°) `dshdy` [konec 3–6 z 6, položka čtena `dseedy`] | 36×; rozkladů s nejmenším počtem kusů: 3 |
| `ykar` | 2 | `y` ← P1 #24 (100,2°) `y` [celá] + `kar` ← P1 #35 (182,7°) `karody` [začátek 1–2 z 5] | 36×; rozkladů s nejmenším počtem kusů: 1; bez písmen nejde |
| `ckhy` | 1 | `eeky` ← P4 #31 (228,8°) `sheky` [konec 3–6 z 6, položka čtena `seeeky`] | 35×; čtení `ckh→eek`; rozkladů s nejmenším počtem kusů: 2 |
| `okor` | 2 | `ok` ← P1 #6 (343,6°) `okees` [začátek 1–2 z 5] + `or` ← S (224,0°) `ocfhor` [konec 5–6 z 6, položka čtena `ofeeor`] | 35×; rozkladů s nejmenším počtem kusů: 1 |
| `otchedy` | 2 | `ote` ← P1 #26 (114,1°) `otey` [začátek 1–3 z 4] + `eedy` ← P1 #27 (123,0°) `dshdy` [konec 3–6 z 6, položka čtena `dseedy`] | 35×; rozkladů s nejmenším počtem kusů: 2 |
| `chedar` | 2 | `eee` ← P3 #16 (102,4°) `chedaiin` [začátek 1–3 z 5] + `dar` ← P4 #28 (160,6°) `dar` [celá] | 34×; rozkladů s nejmenším počtem kusů: 3 |
| `dshedy` | 2 | `dde` ← P1 #27 (123,0°) `dshdy` [začátek 1–3 z 6, položka čtena `ddeedy`] + `eedy` ← P1 #27 (123,0°) `dshdy` [konec 3–6 z 6, položka čtena `dseedy`] | 34×; čtení `sh→dee`; rozkladů s nejmenším počtem kusů: 24 |
| `lkain` | 2 | `lk` ← P3 #10 (32,1°) `lkeeol` [začátek 1–2 z 6] + `ain` ← není na kole | 34×; rozkladů s nejmenším počtem kusů: 1; bez písmen nejde |
| `olkain` | 2 | `olk` ← S (196,0°) `olkeedal` [začátek 1–3 z 7] + `ain` ← není na kole | 34×; rozkladů s nejmenším počtem kusů: 1; bez písmen nejde |
| `oraiin` | 2 | `or` ← P3 #22 (181,9°) `tchor` [konec 4–5 z 5] + `aiin` ← P3 #28 (256,1°) `aiin` [celá] | 34×; rozkladů s nejmenším počtem kusů: 1 |
| `shar` | 2 | `dee` ← P1 #27 (123,0°) `dshdy` [začátek 1–3 z 6, položka čtena `deesdy`] + `ar` ← P4 #19 (85,9°) `ar` [celá] | 34×; čtení `sh→dee`; rozkladů s nejmenším počtem kusů: 18 |
| `sheky` | 1 | `deeeky` ← P4 #31 (228,8°) `sheky` [celá, položka čtena `deeeky`] | 34×; čtení `sh→dee`; rozkladů s nejmenším počtem kusů: 9 |
| `tchedy` | 2 | `te` ← P3 #22 (181,9°) `tchor` [začátek 1–2 z 5] + `eedy` ← P1 #27 (123,0°) `dshdy` [konec 3–6 z 6, položka čtena `dseedy`] | 34×; rozkladů s nejmenším počtem kusů: 2 |
| `okam` | 2 | `ok` ← P1 #6 (343,6°) `okees` [začátek 1–2 z 5] + `am` ← P1 #17 (43,8°) `rkedam` [konec 5 z 5] | 33×; rozkladů s nejmenším počtem kusů: 1; bez písmen nejde |
| `os` | 1 | `os` ← P1 #3 (323,5°) `soeos` [konec 4–5 z 5] | 33×; rozkladů s nejmenším počtem kusů: 1 |
| `otchdy` | 2 | `ot` ← P1 #26 (114,1°) `otey` [začátek 1–2 z 4] + `eedy` ← P1 #27 (123,0°) `dshdy` [konec 3–6 z 6, položka čtena `dseedy`] | 33×; rozkladů s nejmenším počtem kusů: 3 |
| `otchey` | 2 | `ot` ← P1 #26 (114,1°) `otey` [začátek 1–2 z 4] + `eeey` ← P1 #30 (148,3°) `pchchy` [konec 3–6 z 6] | 33×; rozkladů s nejmenším počtem kusů: 3 |
| `qokeody` | 2 | `qok` ← P1 #40 (222,3°) `qokar` [začátek 1–3 z 4] + `eody` ← P4 #32 (248,8°) `oteeody` [konec 4–7 z 7] | 33×; rozkladů s nejmenším počtem kusů: 1 |
| `sheckhy` | 2 | `ee` ← P1 #46 (258,7°) `shkeal` [začátek 1–2 z 6, položka čtena `eeskeal`] + `deeeky` ← P4 #31 (228,8°) `sheky` [celá, položka čtena `deeeky`] | 33×; čtení `sh→eed`, `ckh→eek`; rozkladů s nejmenším počtem kusů: 39 |
| `okchey` | 2 | `ok` ← P1 #6 (343,6°) `okees` [začátek 1–2 z 5] + `eeey` ← P3 #3 (329,3°) `ofchey` [konec 3–6 z 6] | 32×; rozkladů s nejmenším počtem kusů: 3 |
| `qokor` | 2 | `qok` ← P1 #40 (222,3°) `qokar` [začátek 1–3 z 4] + `or` ← S (224,0°) `ocfhor` [konec 5–6 z 6, položka čtena `ofeeor`] | 32×; rozkladů s nejmenším počtem kusů: 1 |
| `shcthy` | 2 | `de` ← P1 #14 (30,2°) `defo` [začátek 1–2 z 4] + `eeety` ← P3 #18 (130,9°) `chety` [celá] | 32×; čtení `sh→dee`, `cth→eet`; rozkladů s nejmenším počtem kusů: 33 |
| `ykeedy` | 3 | `y` ← P1 #24 (100,2°) `y` [celá] + `ke` ← P3 #24 (207,2°) `kedar` [začátek 1–2 z 4] + `edy` ← P1 #27 (123,0°) `dshdy` [konec 4–6 z 6, položka čtena `dseedy`] | 32×; rozkladů s nejmenším počtem kusů: 4; bez písmen nejde; pozpátku: 2 kusů (`yk` ← P4 #31 (228,8°) `sheky` [pozpátku, konec 5–6 z 6, položka čtena `seeeky`] + `eedy` ← P1 #27 (123,0°) `dshdy` [konec 3–6 z 6, položka čtena `dseedy`]) |
| `chckhey` | 2 | `eee` ← P3 #16 (102,4°) `chedaiin` [začátek 1–3 z 5] + `keey` ← P1 #38 (202,3°) `okeey` [konec 2–5 z 5] | 31×; čtení `ckh→eke`; rozkladů s nejmenším počtem kusů: 5 |
| `daly` | 1 | `daly` ← S (255,0°) `otardaly` [konec 4–6 z 6] | 31×; rozkladů s nejmenším počtem kusů: 1 |
| `ky` | 1 | `ky` ← P4 #31 (228,8°) `sheky` [konec 5–6 z 6, položka čtena `seeeky`] | 31×; rozkladů s nejmenším počtem kusů: 1 |
| `okchy` | 1 | `okeey` ← P1 #38 (202,3°) `okeey` [celá] | 31×; rozkladů s nejmenším počtem kusů: 1 |
| `olkaiin` | 2 | `olk` ← S (196,0°) `olkeedal` [začátek 1–3 z 7] + `aiin` ← P3 #28 (256,1°) `aiin` [celá] | 31×; rozkladů s nejmenším počtem kusů: 1 |
| `qopchedy` | 3 | `qo` ← P1 #40 (222,3°) `qokar` [začátek 1–2 z 4] + `pe` ← P1 #30 (148,3°) `pchchy` [začátek 1–2 z 6] + `eedy` ← P1 #27 (123,0°) `dshdy` [konec 3–6 z 6, položka čtena `dseedy`] | 31×; rozkladů s nejmenším počtem kusů: 3 |
| `yteey` | 2 | `yt` ← P1 #22 (89,5°) `yty` [začátek 1–2 z 3] + `eey` ← P1 #30 (148,3°) `pchchy` [konec 4–6 z 6] | 31×; rozkladů s nejmenším počtem kusů: 1 |
| `cheal` | 2 | `ee` ← P1 #46 (258,7°) `shkeal` [začátek 1–2 z 6, položka čtena `eeskeal`] + `eal` ← P1 #46 (258,7°) `shkeal` [konec 5–6 z 6, položka čtena `seekeal`] | 30×; rozkladů s nejmenším počtem kusů: 2 |
| `checthy` | 2 | `ee` ← P1 #46 (258,7°) `shkeal` [začátek 1–2 z 6, položka čtena `eeskeal`] + `eeety` ← P3 #18 (130,9°) `chety` [celá] | 30×; čtení `cth→eet`; rozkladů s nejmenším počtem kusů: 5 |
| `chl` | 1 | `eel` ← S (135,0°) `okeely` [uvnitř 3–5 z 6] | 30×; rozkladů s nejmenším počtem kusů: 1 |

## Geometrie kusů

Ke každému kusu prvního rozkladu: kde položka leží a co je kolem ní. ¼ = čtvrtina řady (hranice v mezerách mezi kopiemi řady), od čáry = stupňů po směru hodin od začátku první čtvrtiny, řada = nejbližší znak řady sedmnácti (místo/čtvrtina), před / za = sousední položky téhož prstence, ven / dovnitř = položka na tomtéž paprsku o prstenec dál od středu / blíž ke středu (– = mezera), značky = nejbližší skupina značek před a za na tomtéž prstenci, zobáček = nejbližší `v`, vztah = jak kus leží proti kusu před ním (Δ° po směru hodin, Δ míst řady).

### `daiin`

| kus | odkud | část | úhel | ¼ / od čáry | řada | před / za | ven / dovnitř | značky před / za | zobáček | vztah k předchozímu |
|---|---|---|---|---|---|---|---|---|---|---|
| `daiin` | P3 #1 (305,6°) `daiin` (3 míst) | celá | 305,6°–314,8° | 1 / 5,9° | `o` 1/1 | `v` / `otey` | `o` `l` / `v` `l` | – / `o d` +52,5° | P1 `v` -1,1° |  |

### `ol`

| kus | odkud | část | úhel | ¼ / od čáry | řada | před / za | ven / dovnitř | značky před / za | zobáček | vztah k předchozímu |
|---|---|---|---|---|---|---|---|---|---|---|
| `ol` | P1 #19 (61,8°) `ofol` (3 míst) | konec 3–4 z 4 | 61,8°–67,2° | 2 / 120,2° | `v` 5/2 | `sh` / `sar` | – / `r` `v` | `sh` -7,6° / `s y` +36,6° | P2 `v` +0,7° |  |

### `chedy`

| kus | odkud | část | úhel | ¼ / od čáry | řada | před / za | ven / dovnitř | značky před / za | zobáček | vztah k předchozímu |
|---|---|---|---|---|---|---|---|---|---|---|
| `ee` | P1 #46 (258,7°) `shkeal` (83 míst) | začátek 1–2 z 6, položka čtena `eeskeal` | 258,7°–268,1° | 4 / 319,1° | `169v` 10/4 | `l` / `dydas` | – / `169v` `t` | `d o l` -11,1° / `o k` +22,6° | P2 `169v` -2,8° |  |
| `edy` | P1 #27 (123,0°) `dshdy` (6 míst) | konec 4–6 z 6, položka čtena `dseedy` | 123,0°–130,3° | 2 / 182,4° | `e` 16/2 | `otey` / `dkals` | – / `e` `172` | `s y` -25,6° / `a r` +36,8° | P2 `v` +28,4° | o -19 položek, -136,8°, -28 míst řady |

### `aiin`

| kus | odkud | část | úhel | ¼ / od čáry | řada | před / za | ven / dovnitř | značky před / za | zobáček | vztah k předchozímu |
|---|---|---|---|---|---|---|---|---|---|---|
| `aiin` | P3 #28 (256,1°) `aiin` (7 míst) | celá | 256,1°–264,7° | 4 / 316,1° | `169v` 10/4 | `daiin` / `otal` | `p` `169v` `t` / `oteeody` | `172` -25,2° / `v` +33,6° | P2 `169v` +0,2° |  |

### `shedy`

| kus | odkud | část | úhel | ¼ / od čáry | řada | před / za | ven / dovnitř | značky před / za | zobáček | vztah k předchozímu |
|---|---|---|---|---|---|---|---|---|---|---|
| `de` | P1 #14 (30,2°) `defo` (25 míst) | začátek 1–2 z 4 | 30,2°–35,1° | 1 / 88,4° | `e` 16/1 | `okey` / `f` | – / `y` `e` | `l m` -19,9° / `f o` +8,4° | P2 `v` +32,5° |  |
| `eedy` | P1 #27 (123,0°) `dshdy` (3 míst) | konec 3–6 z 6, položka čtena `dseedy` | 123,0°–130,3° | 2 / 182,4° | `e` 16/2 | `otey` / `dkals` | – / `e` `172` | `s y` -25,6° / `a r` +36,8° | P2 `v` +28,4° | o +13 položek, +94,0°, +17 míst řady, stejné místo řady v jiné čtvrtině |

### `ar`

| kus | odkud | část | úhel | ¼ / od čáry | řada | před / za | ven / dovnitř | značky před / za | zobáček | vztah k předchozímu |
|---|---|---|---|---|---|---|---|---|---|---|
| `ar` | P4 #19 (85,9°) `ar` (20 míst) | celá | 85,9°–93,3° | 2 / 145,3° | `169v` 10/2 | `171` / `o` | `aros` `s` / – | `d 170 e f s y l k x l r 171` -51,4° / `o r y t l s d y` +38,8° | P2 `169v` +0,7° |  |

### `chol`

| kus | odkud | část | úhel | ¼ / od čáry | řada | před / za | ven / dovnitř | značky před / za | zobáček | vztah k předchozímu |
|---|---|---|---|---|---|---|---|---|---|---|
| `eeol` | P3 #10 (32,1°) `lkeeol` | konec 3–6 z 6 | 32,1°–45,9° | 1 / 94,7° | `172` 17/1 | `o` / `dkedar` | `e` `172` / `y` `l` `k` | `l o` -11,3° / `yf` +31,9° | P2 `v` +26,2° |  |

### `or`

| kus | odkud | část | úhel | ¼ / od čáry | řada | před / za | ven / dovnitř | značky před / za | zobáček | vztah k předchozímu |
|---|---|---|---|---|---|---|---|---|---|---|
| `or` | P3 #22 (181,9°) `tchor` (4 míst) | konec 4–5 z 5 | 181,9°–196,2° | 3 / 244,8° | `r` 12/3 | `vo` / `sh` | `169v` `t` `r` `170` / `teodar` | `vo` -12,7° / `sh` +12,1° | P1 `v` +7,3° |  |

### `chey`

| kus | odkud | část | úhel | ¼ / od čáry | řada | před / za | ven / dovnitř | značky před / za | zobáček | vztah k předchozímu |
|---|---|---|---|---|---|---|---|---|---|---|
| `eeey` | P1 #30 (148,3°) `pchchy` (2 míst) | konec 3–6 z 6 | 148,3°–156,2° | 3 / 208,0° | `r` 4/3 | `oty` / `a` | – / `r` `v` | `s y` -51,2° / `a r` +11,1° | P2 `v` +2,7° |  |

### `s`

| kus | odkud | část | úhel | ¼ / od čáry | řada | před / za | ven / dovnitř | značky před / za | zobáček | vztah k předchozímu |
|---|---|---|---|---|---|---|---|---|---|---|
| `s` | P1 #23 (96,2°) `s` (49 míst) | celá | 96,2°–98,8° | 2 / 153,2° | `t` 11/2 | `yty` / `y` | – / `t` `r` | `sh` -40,6° / `y` +3,5° | P2 `169v` -7,2° |  |

### `dar`

| kus | odkud | část | úhel | ¼ / od čáry | řada | před / za | ven / dovnitř | značky před / za | zobáček | vztah k předchozímu |
|---|---|---|---|---|---|---|---|---|---|---|
| `dar` | P4 #28 (160,6°) `dar` (7 míst) | celá | 160,6°–172,4° | 3 / 222,2° | `k` 7/3 | `y` / `teodar` | `deeodal` / – | `o r y t l s d y` -38,1° / `x s l` +115,5° | P3 `vo` +9,8° |  |

### `qokeedy`

| kus | odkud | část | úhel | ¼ / od čáry | řada | před / za | ven / dovnitř | značky před / za | zobáček | vztah k předchozímu |
|---|---|---|---|---|---|---|---|---|---|---|
| `qok` | P1 #40 (222,3°) `qokar` | začátek 1–3 z 4 | 222,3°–231,4° | 4 / 282,6° | `d` 3/4 | `daram` / `okal` | – / `l` `d` `r` | `v r` -27,6° / `d o l` +25,4° | P2 `v` +8,6° |  |
| `eedy` | P1 #27 (123,0°) `dshdy` (3 míst) | konec 3–6 z 6, položka čtena `dseedy` | 123,0°–130,3° | 2 / 182,4° | `e` 16/2 | `otey` / `dkals` | – / `e` `172` | `s y` -25,6° / `a r` +36,8° | P2 `v` +28,4° | o -13 položek, -100,2°, -21 míst řady |

### `qokeey`

| kus | odkud | část | úhel | ¼ / od čáry | řada | před / za | ven / dovnitř | značky před / za | zobáček | vztah k předchozímu |
|---|---|---|---|---|---|---|---|---|---|---|
| `qo` | P1 #40 (222,3°) `qokar` | začátek 1–2 z 4 | 222,3°–231,4° | 4 / 282,6° | `d` 3/4 | `daram` / `okal` | – / `l` `d` `r` | `v r` -27,6° / `d o l` +25,4° | P2 `v` +8,6° |  |
| `keey` | P1 #38 (202,3°) `okeey` | konec 2–5 z 5 | 202,3°–209,3° | 3 / 261,5° | `y` 15/3 | `r` / `daram` | – / `171` `y` | `v r` -6,5° / `d o l` +46,5° | P1 `v` -9,5° | o -2 položek, -21,1°, -5 míst řady |

### `y`

| kus | odkud | část | úhel | ¼ / od čáry | řada | před / za | ven / dovnitř | značky před / za | zobáček | vztah k předchozímu |
|---|---|---|---|---|---|---|---|---|---|---|
| `y` | P1 #24 (100,2°) `y` (46 míst) | celá | 100,2°–101,9° | 2 / 156,8° | `r` 12/2 | `s` / `daiir` | – / `r` | `s` -3,6° / `a r` +62,4° | P2 `169v` -10,8° |  |

### `qokain`

| kus | odkud | část | úhel | ¼ / od čáry | řada | před / za | ven / dovnitř | značky před / za | zobáček | vztah k předchozímu |
|---|---|---|---|---|---|---|---|---|---|---|
| `qok` | P1 #40 (222,3°) `qokar` | začátek 1–3 z 4 | 222,3°–231,4° | 4 / 282,6° | `d` 3/4 | `daram` / `okal` | – / `l` `d` `r` | `v r` -27,6° / `d o l` +25,4° | P2 `v` +8,6° |  |
| `ain` | není na kole | | | | | | | | | |

### `shey`

| kus | odkud | část | úhel | ¼ / od čáry | řada | před / za | ven / dovnitř | značky před / za | zobáček | vztah k předchozímu |
|---|---|---|---|---|---|---|---|---|---|---|
| `de` | P1 #14 (30,2°) `defo` (25 míst) | začátek 1–2 z 4 | 30,2°–35,1° | 1 / 88,4° | `e` 16/1 | `okey` / `f` | – / `y` `e` | `l m` -19,9° / `f o` +8,4° | P2 `v` +32,5° |  |
| `eey` | P3 #3 (329,3°) `ofchey` (3 míst) | konec 4–6 z 6 | 329,3°–341,9° | 1 / 31,3° | `x` 6/1 | `otey` / `shes` | `v` `x` `k` / `m` `aiin` | – / `o d` +27,1° | P1 `vs` -1,2° | jiný prstenec, -57,1°, -10 míst řady |

### `qokedy`

| kus | odkud | část | úhel | ¼ / od čáry | řada | před / za | ven / dovnitř | značky před / za | zobáček | vztah k předchozímu |
|---|---|---|---|---|---|---|---|---|---|---|
| `qok` | P1 #40 (222,3°) `qokar` | začátek 1–3 z 4 | 222,3°–231,4° | 4 / 282,6° | `d` 3/4 | `daram` / `okal` | – / `l` `d` `r` | `v r` -27,6° / `d o l` +25,4° | P2 `v` +8,6° |  |
| `edy` | P1 #27 (123,0°) `dshdy` (6 míst) | konec 4–6 z 6, položka čtena `dseedy` | 123,0°–130,3° | 2 / 182,4° | `e` 16/2 | `otey` / `dkals` | – / `e` `172` | `s y` -25,6° / `a r` +36,8° | P2 `v` +28,4° | o -13 položek, -100,2°, -21 míst řady |

### `dy`

| kus | odkud | část | úhel | ¼ / od čáry | řada | před / za | ven / dovnitř | značky před / za | zobáček | vztah k předchozímu |
|---|---|---|---|---|---|---|---|---|---|---|
| `dy` | P1 #27 (123,0°) `dshdy` (13 míst) | konec 5–6 z 6, položka čtena `dseedy` | 123,0°–130,3° | 2 / 182,4° | `e` 16/2 | `otey` / `dkals` | – / `e` `172` | `s y` -25,6° / `a r` +36,8° | P2 `v` +28,4° |  |

### `qokaiin`

| kus | odkud | část | úhel | ¼ / od čáry | řada | před / za | ven / dovnitř | značky před / za | zobáček | vztah k předchozímu |
|---|---|---|---|---|---|---|---|---|---|---|
| `qok` | P1 #40 (222,3°) `qokar` | začátek 1–3 z 4 | 222,3°–231,4° | 4 / 282,6° | `d` 3/4 | `daram` / `okal` | – / `l` `d` `r` | `v r` -27,6° / `d o l` +25,4° | P2 `v` +8,6° |  |
| `aiin` | P3 #28 (256,1°) `aiin` (7 míst) | celá | 256,1°–264,7° | 4 / 316,1° | `169v` 10/4 | `daiin` / `otal` | `p` `169v` `t` / `oteeody` | `172` -25,2° / `v` +33,6° | P2 `169v` +0,2° | jiný prstenec, +33,5°, +7 míst řady |

### `al`

| kus | odkud | část | úhel | ¼ / od čáry | řada | před / za | ven / dovnitř | značky před / za | zobáček | vztah k předchozímu |
|---|---|---|---|---|---|---|---|---|---|---|
| `al` | V (317,0°) `dairal` (24 míst) | konec 3 z 3 | 317,0°–317,0° | 1 / 12,7° | `d` 3/1 | – / – | – / `saly` | – / – | P1 `v` -7,8° |  |

### `dal`

| kus | odkud | část | úhel | ¼ / od čáry | řada | před / za | ven / dovnitř | značky před / za | zobáček | vztah k předchozímu |
|---|---|---|---|---|---|---|---|---|---|---|
| `dal` | P1 #34 (176,6°) `dal` (7 míst) | celá | 176,6°–180,7° | 3 / 234,4° | `169v` 10/3 | `opaiin` / `karody` | – / `p` `169v` | `a r` -15,2° / `v r` +20,7° | P2 `169v` +2,1° |  |

### `okaiin`

| kus | odkud | část | úhel | ¼ / od čáry | řada | před / za | ven / dovnitř | značky před / za | zobáček | vztah k předchozímu |
|---|---|---|---|---|---|---|---|---|---|---|
| `ok` | P1 #6 (343,6°) `okees` (9 míst) | začátek 1–2 z 5 | 343,6°–350,1° | 1 / 42,6° | `m` 8/1 | `ar` / `o` | – / `m` `f` | `vs ar` -7,3° / `o d` +7,8° | P2 `169v` +9,8° |  |
| `aiin` | P4 #6 (337,1°) `aiin` (7 míst) | celá | 337,1°–348,4° | 1 / 38,5° | `k` 7/1 | `m` / `d` | `ofchey` `shes` / – | `o v l r m` -27,5° / `d 170 e f s y l k x l r 171` +55,4° | P1 `vs` -8,3° | jiný prstenec, stejný paprsek, -4,1°, -1 míst řady |

### `dain`

| kus | odkud | část | úhel | ¼ / od čáry | řada | před / za | ven / dovnitř | značky před / za | zobáček | vztah k předchozímu |
|---|---|---|---|---|---|---|---|---|---|---|
| `d` | P1 #8 (353,9°) `d` (80 míst) | celá | 353,9°–355,4° | 1 / 50,4° | `169v` 10/1 | `o` / `soefchees` | – / `169v` | `o` -2,8° / `l m` +18,1° | P2 `169v` +2,0° |  |
| `ain` | není na kole | | | | | | | | | |

### `chor`

| kus | odkud | část | úhel | ¼ / od čáry | řada | před / za | ven / dovnitř | značky před / za | zobáček | vztah k předchozímu |
|---|---|---|---|---|---|---|---|---|---|---|
| `eeor` | P3 #22 (181,9°) `tchor` (2 míst) | konec 2–5 z 5 | 181,9°–196,2° | 3 / 244,8° | `r` 12/3 | `vo` / `sh` | `169v` `t` `r` `170` / `teodar` | `vo` -12,7° / `sh` +12,1° | P1 `v` +7,3° |  |

### `o`

| kus | odkud | část | úhel | ¼ / od čáry | řada | před / za | ven / dovnitř | značky před / za | zobáček | vztah k předchozímu |
|---|---|---|---|---|---|---|---|---|---|---|
| `o` | P1 #7 (351,2°) `o` (58 míst) | celá | 351,2°–352,5° | 1 / 47,6° | `f` 9/1 | `okees` / `d` | – / `f` | `vs ar` -12,3° / `d` +2,8° | P2 `169v` +4,8° |  |

### `qokal`

| kus | odkud | část | úhel | ¼ / od čáry | řada | před / za | ven / dovnitř | značky před / za | zobáček | vztah k předchozímu |
|---|---|---|---|---|---|---|---|---|---|---|
| `qo` | P1 #40 (222,3°) `qokar` | začátek 1–2 z 4 | 222,3°–231,4° | 4 / 282,6° | `d` 3/4 | `daram` / `okal` | – / `l` `d` `r` | `v r` -27,6° / `d o l` +25,4° | P2 `v` +8,6° |  |
| `kal` | P1 #41 (233,3°) `okal` (4 míst) | konec 2–3 z 3 | 233,3°–239,1° | 4 / 291,9° | `v` 5/4 | `qokar` / `okal` | – / `v` `x` | `v r` -36,9° / `d o l` +16,0° | P2 `v` -0,7° | sousední položka, +9,3°, +2 míst řady |

### `l`

| kus | odkud | část | úhel | ¼ / od čáry | řada | před / za | ven / dovnitř | značky před / za | zobáček | vztah k předchozímu |
|---|---|---|---|---|---|---|---|---|---|---|
| `l` | P1 #10 (9,4°) `l` (18 míst) | celá | 9,4°–11,1° | 1 / 66,0° | `r` 12/1 | `soefchees` / `m` | – / `r` | `o d` -15,6° / `m` +2,5° | P2 `169v` -13,6° |  |

### `shol`

| kus | odkud | část | úhel | ¼ / od čáry | řada | před / za | ven / dovnitř | značky před / za | zobáček | vztah k předchozímu |
|---|---|---|---|---|---|---|---|---|---|---|
| `de` | P1 #14 (30,2°) `defo` (25 míst) | začátek 1–2 z 4 | 30,2°–35,1° | 1 / 88,4° | `e` 16/1 | `okey` / `f` | – / `y` `e` | `l m` -19,9° / `f o` +8,4° | P2 `v` +32,5° |  |
| `eol` | P3 #10 (32,1°) `lkeeol` | konec 4–6 z 6 | 32,1°–45,9° | 1 / 94,7° | `172` 17/1 | `o` / `dkedar` | `e` `172` / `y` `l` `k` | `l o` -11,3° / `yf` +31,9° | P2 `v` +26,2° | jiný prstenec, stejný paprsek, +6,3°, +1 míst řady |

### `cheey`

| kus | odkud | část | úhel | ¼ / od čáry | řada | před / za | ven / dovnitř | značky před / za | zobáček | vztah k předchozímu |
|---|---|---|---|---|---|---|---|---|---|---|
| `eeeey` | P1 #30 (148,3°) `pchchy` | konec 2–6 z 6 | 148,3°–156,2° | 3 / 208,0° | `r` 4/3 | `oty` / `a` | – / `r` `v` | `s y` -51,2° / `a r` +11,1° | P2 `v` +2,7° |  |

### `okeey`

| kus | odkud | část | úhel | ¼ / od čáry | řada | před / za | ven / dovnitř | značky před / za | zobáček | vztah k předchozímu |
|---|---|---|---|---|---|---|---|---|---|---|
| `okeey` | P1 #38 (202,3°) `okeey` | celá | 202,3°–209,3° | 3 / 261,5° | `y` 15/3 | `r` / `daram` | – / `171` `y` | `v r` -6,5° / `d o l` +46,5° | P1 `v` -9,5° |  |

### `cheol`

| kus | odkud | část | úhel | ¼ / od čáry | řada | před / za | ven / dovnitř | značky před / za | zobáček | vztah k předchozímu |
|---|---|---|---|---|---|---|---|---|---|---|
| `ee` | P1 #46 (258,7°) `shkeal` (83 míst) | začátek 1–2 z 6, položka čtena `eeskeal` | 258,7°–268,1° | 4 / 319,1° | `169v` 10/4 | `l` / `dydas` | – / `169v` `t` | `d o l` -11,1° / `o k` +22,6° | P2 `169v` -2,8° |  |
| `eol` | P3 #10 (32,1°) `lkeeol` | konec 4–6 z 6 | 32,1°–45,9° | 1 / 94,7° | `172` 17/1 | `o` / `dkedar` | `e` `172` / `y` `l` `k` | `l o` -11,3° / `yf` +31,9° | P2 `v` +26,2° | jiný prstenec, +135,6°, +24 míst řady |

### `r`

| kus | odkud | část | úhel | ¼ / od čáry | řada | před / za | ven / dovnitř | značky před / za | zobáček | vztah k předchozímu |
|---|---|---|---|---|---|---|---|---|---|---|
| `r` | P1 #32 (162,7°) `r` (48 míst) | celá | 162,7°–164,2° | 3 / 219,2° | `k` 7/3 | `a` / `opaiin` | – / – | `a` -4,0° / `v r` +35,9° | P2 `v` -8,4° |  |

### `otedy`

| kus | odkud | část | úhel | ¼ / od čáry | řada | před / za | ven / dovnitř | značky před / za | zobáček | vztah k předchozímu |
|---|---|---|---|---|---|---|---|---|---|---|
| `ot` | P1 #26 (114,1°) `otey` (8 míst) | začátek 1–2 z 4 | 114,1°–119,9° | 2 / 172,7° | `171` 14/2 | `daiir` / `dshdy` | – / `171` `y` | `s y` -15,9° / `a r` +46,4° | P2 `169v` -26,7° |  |
| `edy` | P1 #27 (123,0°) `dshdy` (6 míst) | konec 4–6 z 6, položka čtena `dseedy` | 123,0°–130,3° | 2 / 182,4° | `e` 16/2 | `otey` / `dkals` | – / `e` `172` | `s y` -25,6° / `a r` +36,8° | P2 `v` +28,4° | sousední položka, +9,7°, +2 míst řady |

### `chy`

| kus | odkud | část | úhel | ¼ / od čáry | řada | před / za | ven / dovnitř | značky před / za | zobáček | vztah k předchozímu |
|---|---|---|---|---|---|---|---|---|---|---|
| `eey` | P1 #30 (148,3°) `pchchy` (3 míst) | konec 4–6 z 6 | 148,3°–156,2° | 3 / 208,0° | `r` 4/3 | `oty` / `a` | – / `r` `v` | `s y` -51,2° / `a r` +11,1° | P2 `v` +2,7° |  |

### `qokar`

| kus | odkud | část | úhel | ¼ / od čáry | řada | před / za | ven / dovnitř | značky před / za | zobáček | vztah k předchozímu |
|---|---|---|---|---|---|---|---|---|---|---|
| `qokar` | P1 #40 (222,3°) `qokar` | celá | 222,3°–231,4° | 4 / 282,6° | `d` 3/4 | `daram` / `okal` | – / `l` `d` `r` | `v r` -27,6° / `d o l` +25,4° | P2 `v` +8,6° |  |

### `okal`

| kus | odkud | část | úhel | ¼ / od čáry | řada | před / za | ven / dovnitř | značky před / za | zobáček | vztah k předchozímu |
|---|---|---|---|---|---|---|---|---|---|---|
| `okal` | P1 #41 (233,3°) `okal` (2 míst) | celá | 233,3°–239,1° | 4 / 291,9° | `v` 5/4 | `qokar` / `okal` | – / `v` `x` | `v r` -36,9° / `d o l` +16,0° | P2 `v` -0,7° |  |

### `otaiin`

| kus | odkud | část | úhel | ¼ / od čáry | řada | před / za | ven / dovnitř | značky před / za | zobáček | vztah k předchozímu |
|---|---|---|---|---|---|---|---|---|---|---|
| `ot` | P1 #26 (114,1°) `otey` (8 míst) | začátek 1–2 z 4 | 114,1°–119,9° | 2 / 172,7° | `171` 14/2 | `daiir` / `dshdy` | – / `171` `y` | `s y` -15,9° / `a r` +46,4° | P2 `169v` -26,7° |  |
| `aiin` | P4 #6 (337,1°) `aiin` (7 míst) | celá | 337,1°–348,4° | 1 / 38,5° | `k` 7/1 | `m` / `d` | `ofchey` `shes` / – | `o v l r m` -27,5° / `d 170 e f s y l k x l r 171` +55,4° | P1 `vs` -8,3° | jiný prstenec, -134,2°, -24 míst řady |

### `otar`

| kus | odkud | část | úhel | ¼ / od čáry | řada | před / za | ven / dovnitř | značky před / za | zobáček | vztah k předchozímu |
|---|---|---|---|---|---|---|---|---|---|---|
| `otar` | S (255,0°) `otardaly` | začátek 1–3 z 6 | 255,0°–306,0° | 4 / 336,2° | `170` 13/4 | – / – | `o` `v` `oteeody` `x` `s` `l` / – | – / – | P3 `v` +13,5° |  |

### `sheey`

| kus | odkud | část | úhel | ¼ / od čáry | řada | před / za | ven / dovnitř | značky před / za | zobáček | vztah k předchozímu |
|---|---|---|---|---|---|---|---|---|---|---|
| `de` | P1 #14 (30,2°) `defo` (25 míst) | začátek 1–2 z 4 | 30,2°–35,1° | 1 / 88,4° | `e` 16/1 | `okey` / `f` | – / `y` `e` | `l m` -19,9° / `f o` +8,4° | P2 `v` +32,5° |  |
| `eeey` | P3 #3 (329,3°) `ofchey` (2 míst) | konec 3–6 z 6 | 329,3°–341,9° | 1 / 31,3° | `x` 6/1 | `otey` / `shes` | `v` `x` `k` / `m` `aiin` | – / `o d` +27,1° | P1 `vs` -1,2° | jiný prstenec, -57,1°, -10 míst řady |

### `chdy`

| kus | odkud | část | úhel | ¼ / od čáry | řada | před / za | ven / dovnitř | značky před / za | zobáček | vztah k předchozímu |
|---|---|---|---|---|---|---|---|---|---|---|
| `eedy` | P1 #27 (123,0°) `dshdy` (3 míst) | konec 3–6 z 6, položka čtena `dseedy` | 123,0°–130,3° | 2 / 182,4° | `e` 16/2 | `otey` / `dkals` | – / `e` `172` | `s y` -25,6° / `a r` +36,8° | P2 `v` +28,4° |  |

### `qoky`

| kus | odkud | část | úhel | ¼ / od čáry | řada | před / za | ven / dovnitř | značky před / za | zobáček | vztah k předchozímu |
|---|---|---|---|---|---|---|---|---|---|---|
| `qo` | P1 #40 (222,3°) `qokar` | začátek 1–2 z 4 | 222,3°–231,4° | 4 / 282,6° | `d` 3/4 | `daram` / `okal` | – / `l` `d` `r` | `v r` -27,6° / `d o l` +25,4° | P2 `v` +8,6° |  |
| `ky` | P4 #31 (228,8°) `sheky` (9 míst) | konec 5–6 z 6, položka čtena `seeeky` | 228,8°–243,8° | 4 / 292,1° | `v` 5/4 | `otodal` / `oteeody` | `dal` `172` `daiin` / – | `o r y t l s d y` -107,9° / `x s l` +45,6° | P2 `v` -0,8° | jiný prstenec, stejný paprsek, +9,5°, +2 míst řady |

### `oteey`

| kus | odkud | část | úhel | ¼ / od čáry | řada | před / za | ven / dovnitř | značky před / za | zobáček | vztah k předchozímu |
|---|---|---|---|---|---|---|---|---|---|---|
| `ot` | P1 #26 (114,1°) `otey` (8 míst) | začátek 1–2 z 4 | 114,1°–119,9° | 2 / 172,7° | `171` 14/2 | `daiir` / `dshdy` | – / `171` `y` | `s y` -15,9° / `a r` +46,4° | P2 `169v` -26,7° |  |
| `eey` | P1 #30 (148,3°) `pchchy` (3 míst) | konec 4–6 z 6 | 148,3°–156,2° | 3 / 208,0° | `r` 4/3 | `oty` / `a` | – / `r` `v` | `s y` -51,2° / `a r` +11,1° | P2 `v` +2,7° | o +4 položek, +35,3°, +7 míst řady |

### `qol`

| kus | odkud | část | úhel | ¼ / od čáry | řada | před / za | ven / dovnitř | značky před / za | zobáček | vztah k předchozímu |
|---|---|---|---|---|---|---|---|---|---|---|
| `qo` | P1 #40 (222,3°) `qokar` | začátek 1–2 z 4 | 222,3°–231,4° | 4 / 282,6° | `d` 3/4 | `daram` / `okal` | – / `l` `d` `r` | `v r` -27,6° / `d o l` +25,4° | P2 `v` +8,6° |  |
| `l` | P2 #53 (222,3°, řada 2/4) `l` (18 míst) | celá | 222,3°–224,2° | 4 / 278,9° | `l` 2/4 | `o` / `d` | `qokar` / `dal` | – / – | P2 `v` +12,3° | jiný prstenec, stejný paprsek, -3,6°, -1 míst řady |

### `chckhy`

| kus | odkud | část | úhel | ¼ / od čáry | řada | před / za | ven / dovnitř | značky před / za | zobáček | vztah k předchozímu |
|---|---|---|---|---|---|---|---|---|---|---|
| `ee` | P1 #46 (258,7°) `shkeal` (83 míst) | začátek 1–2 z 6, položka čtena `eeskeal` | 258,7°–268,1° | 4 / 319,1° | `169v` 10/4 | `l` / `dydas` | – / `169v` `t` | `d o l` -11,1° / `o k` +22,6° | P2 `169v` -2,8° |  |
| `eeky` | P4 #31 (228,8°) `sheky` (6 míst) | konec 3–6 z 6, položka čtena `seeeky` | 228,8°–243,8° | 4 / 292,1° | `v` 5/4 | `otodal` / `oteeody` | `dal` `172` `daiin` / – | `o r y t l s d y` -107,9° / `x s l` +45,6° | P2 `v` -0,8° | jiný prstenec, -27,1°, -5 míst řady |

### `okain`

| kus | odkud | část | úhel | ¼ / od čáry | řada | před / za | ven / dovnitř | značky před / za | zobáček | vztah k předchozímu |
|---|---|---|---|---|---|---|---|---|---|---|
| `ok` | P1 #6 (343,6°) `okees` (9 míst) | začátek 1–2 z 5 | 343,6°–350,1° | 1 / 42,6° | `m` 8/1 | `ar` / `o` | – / `m` `f` | `vs ar` -7,3° / `o d` +7,8° | P2 `169v` +9,8° |  |
| `ain` | není na kole | | | | | | | | | |

### `okar`

| kus | odkud | část | úhel | ¼ / od čáry | řada | před / za | ven / dovnitř | značky před / za | zobáček | vztah k předchozímu |
|---|---|---|---|---|---|---|---|---|---|---|
| `okar` | P1 #40 (222,3°) `qokar` | konec 2–4 z 4 | 222,3°–231,4° | 4 / 282,6° | `d` 3/4 | `daram` / `okal` | – / `l` `d` `r` | `v r` -27,6° / `d o l` +25,4° | P2 `v` +8,6° |  |

### `otal`

| kus | odkud | část | úhel | ¼ / od čáry | řada | před / za | ven / dovnitř | značky před / za | zobáček | vztah k předchozímu |
|---|---|---|---|---|---|---|---|---|---|---|
| `otal` | P3 #29 (267,7°) `otal` | celá | 267,7°–278,0° | 4 / 328,6° | `r` 12/4 | `aiin` / `daro` | `t` `r` `170` / `oteeody` `x` | `172` -37,7° / `v` +21,1° | P2 `169v` -12,2° |  |

### `saiin`

| kus | odkud | část | úhel | ¼ / od čáry | řada | před / za | ven / dovnitř | značky před / za | zobáček | vztah k předchozímu |
|---|---|---|---|---|---|---|---|---|---|---|
| `saiin` | P1 #51 (297,6°) `saiin` | celá | 297,6°–306,1° | 4 / 357,6° | `172` 17/4 | `sher` / `v` | – / `172` | `o k` -15,8° / – | P4 `v` +5,3° |  |

### `sho`

| kus | odkud | část | úhel | ¼ / od čáry | řada | před / za | ven / dovnitř | značky před / za | zobáček | vztah k předchozímu |
|---|---|---|---|---|---|---|---|---|---|---|
| `deeo` | P3 #20 (154,3°) `deeodal` | začátek 1–4 z 6 | 154,3°–169,1° | 3 / 217,4° | `x` 6/3 | `x` / `vo` | `v` `x` `k` `m` / `dar` | `x` -13,1° / `vo` +14,6° | P2 `v` -6,7° |  |

### `okedy`

| kus | odkud | část | úhel | ¼ / od čáry | řada | před / za | ven / dovnitř | značky před / za | zobáček | vztah k předchozímu |
|---|---|---|---|---|---|---|---|---|---|---|
| `ok` | P1 #6 (343,6°) `okees` (9 míst) | začátek 1–2 z 5 | 343,6°–350,1° | 1 / 42,6° | `m` 8/1 | `ar` / `o` | – / `m` `f` | `vs ar` -7,3° / `o d` +7,8° | P2 `169v` +9,8° |  |
| `edy` | P1 #27 (123,0°) `dshdy` (6 míst) | konec 4–6 z 6, položka čtena `dseedy` | 123,0°–130,3° | 2 / 182,4° | `e` 16/2 | `otey` / `dkals` | – / `e` `172` | `s y` -25,6° / `a r` +36,8° | P2 `v` +28,4° | o +21 položek, +139,8°, +25 míst řady |

### `oty`

| kus | odkud | část | úhel | ¼ / od čáry | řada | před / za | ven / dovnitř | značky před / za | zobáček | vztah k předchozímu |
|---|---|---|---|---|---|---|---|---|---|---|
| `oty` | P1 #29 (143,8°) `oty` | celá | 143,8°–147,7° | 3 / 201,5° | `d` 3/3 | `dkals` / `pchchy` | – / `d` | `s y` -44,7° / `a r` +17,7° | P2 `v` +9,3° |  |

### `lchedy`

| kus | odkud | část | úhel | ¼ / od čáry | řada | před / za | ven / dovnitř | značky před / za | zobáček | vztah k předchozímu |
|---|---|---|---|---|---|---|---|---|---|---|
| `l` | P1 #10 (9,4°) `l` (18 míst) | celá | 9,4°–11,1° | 1 / 66,0° | `r` 12/1 | `soefchees` / `m` | – / `r` | `o d` -15,6° / `m` +2,5° | P2 `169v` -13,6° |  |
| `ee` | P3 #4 (344,1°) `shes` (83 míst) | začátek 1–2 z 5, položka čtena `eeses` | 344,1°–353,1° | 1 / 44,3° | `f` 9/1 | `ofchey` / `o` | `m` `f` / `aiin` `d` | – / `o d` +14,1° | P2 `169v` +8,1° | jiný prstenec, -21,7°, -3 míst řady |
| `edy` | P1 #27 (123,0°) `dshdy` (6 míst) | konec 4–6 z 6, položka čtena `dseedy` | 123,0°–130,3° | 2 / 182,4° | `e` 16/2 | `otey` / `dkals` | – / `e` `172` | `s y` -25,6° / `a r` +36,8° | P2 `v` +28,4° | jiný prstenec, +138,1°, +24 míst řady |

### `ain`

| kus | odkud | část | úhel | ¼ / od čáry | řada | před / za | ven / dovnitř | značky před / za | zobáček | vztah k předchozímu |
|---|---|---|---|---|---|---|---|---|---|---|
| `ain` | není na kole | | | | | | | | | |

### `dair`

| kus | odkud | část | úhel | ¼ / od čáry | řada | před / za | ven / dovnitř | značky před / za | zobáček | vztah k předchozímu |
|---|---|---|---|---|---|---|---|---|---|---|
| `dair` | V (317,0°) `dairal` | začátek 1–2 z 3 | 317,0°–317,0° | 1 / 12,7° | `d` 3/1 | – / – | – / `saly` | – / – | P1 `v` -7,8° |  |

### `okeedy`

| kus | odkud | část | úhel | ¼ / od čáry | řada | před / za | ven / dovnitř | značky před / za | zobáček | vztah k předchozímu |
|---|---|---|---|---|---|---|---|---|---|---|
| `ok` | P1 #6 (343,6°) `okees` (9 míst) | začátek 1–2 z 5 | 343,6°–350,1° | 1 / 42,6° | `m` 8/1 | `ar` / `o` | – / `m` `f` | `vs ar` -7,3° / `o d` +7,8° | P2 `169v` +9,8° |  |
| `eedy` | P1 #27 (123,0°) `dshdy` (3 míst) | konec 3–6 z 6, položka čtena `dseedy` | 123,0°–130,3° | 2 / 182,4° | `e` 16/2 | `otey` / `dkals` | – / `e` `172` | `s y` -25,6° / `a r` +36,8° | P2 `v` +28,4° | o +21 položek, +139,8°, +25 míst řady |

### `dol`

| kus | odkud | část | úhel | ¼ / od čáry | řada | před / za | ven / dovnitř | značky před / za | zobáček | vztah k předchozímu |
|---|---|---|---|---|---|---|---|---|---|---|
| `d` | P1 #8 (353,9°) `d` (80 míst) | celá | 353,9°–355,4° | 1 / 50,4° | `169v` 10/1 | `o` / `soefchees` | – / `169v` | `o` -2,8° / `l m` +18,1° | P2 `169v` +2,0° |  |
| `ol` | P3 #10 (32,1°) `lkeeol` (3 míst) | konec 5–6 z 6 | 32,1°–45,9° | 1 / 94,7° | `172` 17/1 | `o` / `dkedar` | `e` `172` / `y` `l` `k` | `l o` -11,3° / `yf` +31,9° | P2 `v` +26,2° | jiný prstenec, +44,3°, +7 míst řady |

### `qokey`

| kus | odkud | část | úhel | ¼ / od čáry | řada | před / za | ven / dovnitř | značky před / za | zobáček | vztah k předchozímu |
|---|---|---|---|---|---|---|---|---|---|---|
| `qo` | P1 #40 (222,3°) `qokar` | začátek 1–2 z 4 | 222,3°–231,4° | 4 / 282,6° | `d` 3/4 | `daram` / `okal` | – / `l` `d` `r` | `v r` -27,6° / `d o l` +25,4° | P2 `v` +8,6° |  |
| `key` | P1 #13 (21,8°) `okey` | konec 2–4 z 4 | 21,8°–26,9° | 1 / 80,0° | `171` 14/1 | `sos` / `defo` | – / `171` | `l m` -11,6° / `f o` +16,8° | P2 `169v` -27,6° | o +24 položek, +157,4°, +28 míst řady |

### `sheol`

| kus | odkud | část | úhel | ¼ / od čáry | řada | před / za | ven / dovnitř | značky před / za | zobáček | vztah k předchozímu |
|---|---|---|---|---|---|---|---|---|---|---|
| `de` | P1 #14 (30,2°) `defo` (25 míst) | začátek 1–2 z 4 | 30,2°–35,1° | 1 / 88,4° | `e` 16/1 | `okey` / `f` | – / `y` `e` | `l m` -19,9° / `f o` +8,4° | P2 `v` +32,5° |  |
| `eeol` | P3 #10 (32,1°) `lkeeol` | konec 3–6 z 6 | 32,1°–45,9° | 1 / 94,7° | `172` 17/1 | `o` / `dkedar` | `e` `172` / `y` `l` `k` | `l o` -11,3° / `yf` +31,9° | P2 `v` +26,2° | jiný prstenec, stejný paprsek, +6,3°, +1 míst řady |

### `oteedy`

| kus | odkud | část | úhel | ¼ / od čáry | řada | před / za | ven / dovnitř | značky před / za | zobáček | vztah k předchozímu |
|---|---|---|---|---|---|---|---|---|---|---|
| `ot` | P1 #26 (114,1°) `otey` (8 míst) | začátek 1–2 z 4 | 114,1°–119,9° | 2 / 172,7° | `171` 14/2 | `daiir` / `dshdy` | – / `171` `y` | `s y` -15,9° / `a r` +46,4° | P2 `169v` -26,7° |  |
| `eedy` | P1 #27 (123,0°) `dshdy` (3 míst) | konec 3–6 z 6, položka čtena `dseedy` | 123,0°–130,3° | 2 / 182,4° | `e` 16/2 | `otey` / `dkals` | – / `e` `172` | `s y` -25,6° / `a r` +36,8° | P2 `v` +28,4° | sousední položka, +9,7°, +2 míst řady |

### `cthy`

| kus | odkud | část | úhel | ¼ / od čáry | řada | před / za | ven / dovnitř | značky před / za | zobáček | vztah k předchozímu |
|---|---|---|---|---|---|---|---|---|---|---|
| `eety` | P3 #18 (130,9°) `chety` | konec 2–5 z 5 | 130,9°–141,6° | 3 / 192,0° | `o` 1/3 | `k` / `x` | `172` `o` `l` / `s` | `k` -10,0° / `x` +12,4° | P2 `v` +18,8° |  |

### `oky`

| kus | odkud | část | úhel | ¼ / od čáry | řada | před / za | ven / dovnitř | značky před / za | zobáček | vztah k předchozímu |
|---|---|---|---|---|---|---|---|---|---|---|
| `o` | P1 #7 (351,2°) `o` (58 míst) | celá | 351,2°–352,5° | 1 / 47,6° | `f` 9/1 | `okees` / `d` | – / `f` | `vs ar` -12,3° / `d` +2,8° | P2 `169v` +4,8° |  |
| `ky` | P4 #31 (228,8°) `sheky` (9 míst) | konec 5–6 z 6, položka čtena `seeeky` | 228,8°–243,8° | 4 / 292,1° | `v` 5/4 | `otodal` / `oteeody` | `dal` `172` `daiin` / – | `o r y t l s d y` -107,9° / `x s l` +45,6° | P2 `v` -0,8° | jiný prstenec, -115,5°, -21 míst řady |

### `qokol`

| kus | odkud | část | úhel | ¼ / od čáry | řada | před / za | ven / dovnitř | značky před / za | zobáček | vztah k předchozímu |
|---|---|---|---|---|---|---|---|---|---|---|
| `qok` | P1 #40 (222,3°) `qokar` | začátek 1–3 z 4 | 222,3°–231,4° | 4 / 282,6° | `d` 3/4 | `daram` / `okal` | – / `l` `d` `r` | `v r` -27,6° / `d o l` +25,4° | P2 `v` +8,6° |  |
| `ol` | S (196,0°) `olkeedal` (3 míst) | začátek 1–2 z 7 | 196,0°–226,0° | 3 / 266,7° | `e` 16/3 | – / – | `teodar` `otodal` / – | – / – | P1 `v` -14,7° | jiný prstenec, stejný paprsek, -15,9°, -4 míst řady |

### `shy`

| kus | odkud | část | úhel | ¼ / od čáry | řada | před / za | ven / dovnitř | značky před / za | zobáček | vztah k předchozímu |
|---|---|---|---|---|---|---|---|---|---|---|
| `eedy` | P1 #27 (123,0°) `dshdy` (3 míst) | konec 3–6 z 6, položka čtena `dseedy` | 123,0°–130,3° | 2 / 182,4° | `e` 16/2 | `otey` / `dkals` | – / `e` `172` | `s y` -25,6° / `a r` +36,8° | P2 `v` +28,4° |  |

### `otain`

| kus | odkud | část | úhel | ¼ / od čáry | řada | před / za | ven / dovnitř | značky před / za | zobáček | vztah k předchozímu |
|---|---|---|---|---|---|---|---|---|---|---|
| `ot` | P1 #26 (114,1°) `otey` (8 míst) | začátek 1–2 z 4 | 114,1°–119,9° | 2 / 172,7° | `171` 14/2 | `daiir` / `dshdy` | – / `171` `y` | `s y` -15,9° / `a r` +46,4° | P2 `169v` -26,7° |  |
| `ain` | není na kole | | | | | | | | | |

### `shor`

| kus | odkud | část | úhel | ¼ / od čáry | řada | před / za | ven / dovnitř | značky před / za | zobáček | vztah k předchozímu |
|---|---|---|---|---|---|---|---|---|---|---|
| `de` | P1 #14 (30,2°) `defo` (25 míst) | začátek 1–2 z 4 | 30,2°–35,1° | 1 / 88,4° | `e` 16/1 | `okey` / `f` | – / `y` `e` | `l m` -19,9° / `f o` +8,4° | P2 `v` +32,5° |  |
| `eor` | P3 #22 (181,9°) `tchor` (3 míst) | konec 3–5 z 5 | 181,9°–196,2° | 3 / 244,8° | `r` 12/3 | `vo` / `sh` | `169v` `t` `r` `170` / `teodar` | `vo` -12,7° / `sh` +12,1° | P1 `v` +7,3° | jiný prstenec, +156,4°, +30 míst řady |

### `cheor`

| kus | odkud | část | úhel | ¼ / od čáry | řada | před / za | ven / dovnitř | značky před / za | zobáček | vztah k předchozímu |
|---|---|---|---|---|---|---|---|---|---|---|
| `ee` | P1 #46 (258,7°) `shkeal` (83 míst) | začátek 1–2 z 6, položka čtena `eeskeal` | 258,7°–268,1° | 4 / 319,1° | `169v` 10/4 | `l` / `dydas` | – / `169v` `t` | `d o l` -11,1° / `o k` +22,6° | P2 `169v` -2,8° |  |
| `eor` | S (224,0°) `ocfhor` (3 míst) | konec 4–6 z 6, položka čtena `ofeeor` | 224,0°–224,0° | 4 / 279,7° | `l` 2/4 | – / – | `otodal` / – | – / – | P2 `v` +11,5° | jiný prstenec, -39,4°, -8 míst řady |

### `chody`

| kus | odkud | část | úhel | ¼ / od čáry | řada | před / za | ven / dovnitř | značky před / za | zobáček | vztah k předchozímu |
|---|---|---|---|---|---|---|---|---|---|---|
| `eeody` | P4 #32 (248,8°) `oteeody` | konec 3–7 z 7 | 248,8°–269,0° | 4 / 314,6° | `169v` 10/4 | `sheky` / `x` | `daiin` `aiin` `otal` / `otardaly` | `o r y t l s d y` -130,5° / `x s l` +23,0° | P2 `169v` +1,7° |  |

### `cheody`

| kus | odkud | část | úhel | ¼ / od čáry | řada | před / za | ven / dovnitř | značky před / za | zobáček | vztah k předchozímu |
|---|---|---|---|---|---|---|---|---|---|---|
| `ee` | P1 #46 (258,7°) `shkeal` (83 míst) | začátek 1–2 z 6, položka čtena `eeskeal` | 258,7°–268,1° | 4 / 319,1° | `169v` 10/4 | `l` / `dydas` | – / `169v` `t` | `d o l` -11,1° / `o k` +22,6° | P2 `169v` -2,8° |  |
| `eody` | P4 #32 (248,8°) `oteeody` | konec 4–7 z 7 | 248,8°–269,0° | 4 / 314,6° | `169v` 10/4 | `sheky` / `x` | `daiin` `aiin` `otal` / `otardaly` | `o r y t l s d y` -130,5° / `x s l` +23,0° | P2 `169v` +1,7° | jiný prstenec, stejný paprsek, -4,5°, +0 míst řady |

### `qotedy`

| kus | odkud | část | úhel | ¼ / od čáry | řada | před / za | ven / dovnitř | značky před / za | zobáček | vztah k předchozímu |
|---|---|---|---|---|---|---|---|---|---|---|
| `qo` | P1 #40 (222,3°) `qokar` | začátek 1–2 z 4 | 222,3°–231,4° | 4 / 282,6° | `d` 3/4 | `daram` / `okal` | – / `l` `d` `r` | `v r` -27,6° / `d o l` +25,4° | P2 `v` +8,6° |  |
| `te` | P3 #22 (181,9°) `tchor` (5 míst) | začátek 1–2 z 5 | 181,9°–196,2° | 3 / 244,8° | `r` 12/3 | `vo` / `sh` | `169v` `t` `r` `170` / `teodar` | `vo` -12,7° / `sh` +12,1° | P1 `v` +7,3° | jiný prstenec, -37,8°, -8 míst řady |
| `dy` | P1 #35 (182,7°) `karody` (13 míst) | konec 4–5 z 5 | 182,7°–192,2° | 3 / 243,2° | `t` 11/3 | `dal` / `v` | – / `169v` `t` `r` | `a r` -24,0° / `v r` +11,9° | P2 `169v` -6,7° | jiný prstenec, stejný paprsek, -1,6°, -1 míst řady |

### `dam`

| kus | odkud | část | úhel | ¼ / od čáry | řada | před / za | ven / dovnitř | značky před / za | zobáček | vztah k předchozímu |
|---|---|---|---|---|---|---|---|---|---|---|
| `dam` | P1 #17 (43,8°) `rkedam` | konec 4–5 z 5 | 43,8°–52,5° | 2 / 103,8° | `o` 1/2 | `o` / `sh` | – / `o` `l` | `f o` -7,0° / `sh` +8,8° | P2 `v` +17,1° |  |

### `qoty`

| kus | odkud | část | úhel | ¼ / od čáry | řada | před / za | ven / dovnitř | značky před / za | zobáček | vztah k předchozímu |
|---|---|---|---|---|---|---|---|---|---|---|
| `qo` | P1 #40 (222,3°) `qokar` | začátek 1–2 z 4 | 222,3°–231,4° | 4 / 282,6° | `d` 3/4 | `daram` / `okal` | – / `l` `d` `r` | `v r` -27,6° / `d o l` +25,4° | P2 `v` +8,6° |  |
| `ty` | P1 #29 (143,8°) `oty` (3 míst) | konec 2–3 z 3 | 143,8°–147,7° | 3 / 201,5° | `d` 3/3 | `dkals` / `pchchy` | – / `d` | `s y` -44,7° / `a r` +17,7° | P2 `v` +9,3° | o -11 položek, -81,1°, -17 míst řady, stejné místo řady v jiné čtvrtině |

### `am`

| kus | odkud | část | úhel | ¼ / od čáry | řada | před / za | ven / dovnitř | značky před / za | zobáček | vztah k předchozímu |
|---|---|---|---|---|---|---|---|---|---|---|
| `am` | P1 #17 (43,8°) `rkedam` (3 míst) | konec 5 z 5 | 43,8°–52,5° | 2 / 103,8° | `o` 1/2 | `o` / `sh` | – / `o` `l` | `f o` -7,0° / `sh` +8,8° | P2 `v` +17,1° |  |

### `air`

| kus | odkud | část | úhel | ¼ / od čáry | řada | před / za | ven / dovnitř | značky před / za | zobáček | vztah k předchozímu |
|---|---|---|---|---|---|---|---|---|---|---|
| `air` | V (317,0°) `dairal` (2 míst) | uvnitř 2 z 3 | 317,0°–317,0° | 1 / 12,7° | `d` 3/1 | – / – | – / `saly` | – / – | P1 `v` -7,8° |  |

### `char`

| kus | odkud | část | úhel | ¼ / od čáry | řada | před / za | ven / dovnitř | značky před / za | zobáček | vztah k předchozímu |
|---|---|---|---|---|---|---|---|---|---|---|
| `ee` | P1 #46 (258,7°) `shkeal` (83 míst) | začátek 1–2 z 6, položka čtena `eeskeal` | 258,7°–268,1° | 4 / 319,1° | `169v` 10/4 | `l` / `dydas` | – / `169v` `t` | `d o l` -11,1° / `o k` +22,6° | P2 `169v` -2,8° |  |
| `ar` | P4 #19 (85,9°) `ar` (20 míst) | celá | 85,9°–93,3° | 2 / 145,3° | `169v` 10/2 | `171` / `o` | `aros` `s` / – | `d 170 e f s y l k x l r 171` -51,4° / `o r y t l s d y` +38,8° | P2 `169v` +0,7° | jiný prstenec, -173,8°, +34 míst řady, stejné místo řady v jiné čtvrtině |

### `sheedy`

| kus | odkud | část | úhel | ¼ / od čáry | řada | před / za | ven / dovnitř | značky před / za | zobáček | vztah k předchozímu |
|---|---|---|---|---|---|---|---|---|---|---|
| `dee` | P1 #27 (123,0°) `dshdy` (14 míst) | začátek 1–3 z 6, položka čtena `deesdy` | 123,0°–130,3° | 2 / 182,4° | `e` 16/2 | `otey` / `dkals` | – / `e` `172` | `s y` -25,6° / `a r` +36,8° | P2 `v` +28,4° |  |
| `eedy` | P1 #27 (123,0°) `dshdy` (3 míst) | konec 3–6 z 6, položka čtena `dseedy` | 123,0°–130,3° | 2 / 182,4° | `e` 16/2 | `otey` / `dkals` | – / `e` `172` | `s y` -25,6° / `a r` +36,8° | P2 `v` +28,4° | stejná položka |

### `otol`

| kus | odkud | část | úhel | ¼ / od čáry | řada | před / za | ven / dovnitř | značky před / za | zobáček | vztah k předchozímu |
|---|---|---|---|---|---|---|---|---|---|---|
| `ot` | P1 #26 (114,1°) `otey` (8 míst) | začátek 1–2 z 4 | 114,1°–119,9° | 2 / 172,7° | `171` 14/2 | `daiir` / `dshdy` | – / `171` `y` | `s y` -15,9° / `a r` +46,4° | P2 `169v` -26,7° |  |
| `ol` | P1 #19 (61,8°) `ofol` (3 míst) | konec 3–4 z 4 | 61,8°–67,2° | 2 / 120,2° | `v` 5/2 | `sh` / `sar` | – / `r` `v` | `sh` -7,6° / `s y` +36,6° | P2 `v` +0,7° | o -7 položek, -52,5°, -9 míst řady |

### `chcthy`

| kus | odkud | část | úhel | ¼ / od čáry | řada | před / za | ven / dovnitř | značky před / za | zobáček | vztah k předchozímu |
|---|---|---|---|---|---|---|---|---|---|---|
| `ee` | P1 #46 (258,7°) `shkeal` (83 míst) | začátek 1–2 z 6, položka čtena `eeskeal` | 258,7°–268,1° | 4 / 319,1° | `169v` 10/4 | `l` / `dydas` | – / `169v` `t` | `d o l` -11,1° / `o k` +22,6° | P2 `169v` -2,8° |  |
| `eety` | P3 #18 (130,9°) `chety` | konec 2–5 z 5 | 130,9°–141,6° | 3 / 192,0° | `o` 1/3 | `k` / `x` | `172` `o` `l` / `s` | `k` -10,0° / `x` +12,4° | P2 `v` +18,8° | jiný prstenec, -127,1°, -26 míst řady |

### `sar`

| kus | odkud | část | úhel | ¼ / od čáry | řada | před / za | ven / dovnitř | značky před / za | zobáček | vztah k předchozímu |
|---|---|---|---|---|---|---|---|---|---|---|
| `sar` | P1 #20 (69,5°) `sar` | celá | 69,5°–74,7° | 2 / 127,8° | `x` 6/2 | `ofol` / `ddal` | – / `x` | `sh` -15,2° / `s y` +29,0° | P2 `v` -7,0° |  |

### `kaiin`

| kus | odkud | část | úhel | ¼ / od čáry | řada | před / za | ven / dovnitř | značky před / za | zobáček | vztah k předchozímu |
|---|---|---|---|---|---|---|---|---|---|---|
| `k` | P1 #49 (284,6°) `k` (42 míst) | celá | 284,6°–287,4° | 4 / 341,7° | `171` 14/4 | `o` / `sher` | – / `171` | `o` -3,7° / – | P3 `v` +8,0° |  |
| `aiin` | P3 #28 (256,1°) `aiin` (7 míst) | celá | 256,1°–264,7° | 4 / 316,1° | `169v` 10/4 | `daiin` / `otal` | `p` `169v` `t` / `oteeody` | `172` -25,2° / `v` +33,6° | P2 `169v` +0,2° | jiný prstenec, -25,6°, -4 míst řady |

### `qotaiin`

| kus | odkud | část | úhel | ¼ / od čáry | řada | před / za | ven / dovnitř | značky před / za | zobáček | vztah k předchozímu |
|---|---|---|---|---|---|---|---|---|---|---|
| `qo` | P1 #40 (222,3°) `qokar` | začátek 1–2 z 4 | 222,3°–231,4° | 4 / 282,6° | `d` 3/4 | `daram` / `okal` | – / `l` `d` `r` | `v r` -27,6° / `d o l` +25,4° | P2 `v` +8,6° |  |
| `t` | P2 #62 (264,4°, řada 11/4) `t` (17 míst) | celá | 264,4°–269,2° | 4 / 322,6° | `t` 11/4 | `169v` / `r` | `shkeal` / `aiin` `otal` | – / – | P2 `169v` -6,2° | jiný prstenec, +40,0°, +8 míst řady |
| `aiin` | P3 #28 (256,1°) `aiin` (7 míst) | celá | 256,1°–264,7° | 4 / 316,1° | `169v` 10/4 | `daiin` / `otal` | `p` `169v` `t` / `oteeody` | `172` -25,2° / `v` +33,6° | P2 `169v` +0,2° | jiný prstenec, stejný paprsek, -6,4°, -1 míst řady |

### `cho`

| kus | odkud | část | úhel | ¼ / od čáry | řada | před / za | ven / dovnitř | značky před / za | zobáček | vztah k předchozímu |
|---|---|---|---|---|---|---|---|---|---|---|
| `eeo` | P3 #7 (8,1°) `okeeod` (6 míst) | uvnitř 3–5 z 6 | 8,1°–20,1° | 1 / 69,8° | `170` 13/1 | `d` / `l` | `r` `170` / `e` `f` | `o d` -11,4° / `l o` +13,6° | P2 `169v` -17,4° |  |

### `okol`

| kus | odkud | část | úhel | ¼ / od čáry | řada | před / za | ven / dovnitř | značky před / za | zobáček | vztah k předchozímu |
|---|---|---|---|---|---|---|---|---|---|---|
| `ok` | P1 #6 (343,6°) `okees` (9 míst) | začátek 1–2 z 5 | 343,6°–350,1° | 1 / 42,6° | `m` 8/1 | `ar` / `o` | – / `m` `f` | `vs ar` -7,3° / `o d` +7,8° | P2 `169v` +9,8° |  |
| `ol` | P3 #10 (32,1°) `lkeeol` (3 míst) | konec 5–6 z 6 | 32,1°–45,9° | 1 / 94,7° | `172` 17/1 | `o` / `dkedar` | `e` `172` / `y` `l` `k` | `l o` -11,3° / `yf` +31,9° | P2 `v` +26,2° | jiný prstenec, +52,1°, +9 míst řady |

### `qoteedy`

| kus | odkud | část | úhel | ¼ / od čáry | řada | před / za | ven / dovnitř | značky před / za | zobáček | vztah k předchozímu |
|---|---|---|---|---|---|---|---|---|---|---|
| `qo` | P1 #40 (222,3°) `qokar` | začátek 1–2 z 4 | 222,3°–231,4° | 4 / 282,6° | `d` 3/4 | `daram` / `okal` | – / `l` `d` `r` | `v r` -27,6° / `d o l` +25,4° | P2 `v` +8,6° |  |
| `te` | P3 #22 (181,9°) `tchor` (5 míst) | začátek 1–2 z 5 | 181,9°–196,2° | 3 / 244,8° | `r` 12/3 | `vo` / `sh` | `169v` `t` `r` `170` / `teodar` | `vo` -12,7° / `sh` +12,1° | P1 `v` +7,3° | jiný prstenec, -37,8°, -8 míst řady |
| `edy` | P1 #27 (123,0°) `dshdy` (6 míst) | konec 4–6 z 6, položka čtena `dseedy` | 123,0°–130,3° | 2 / 182,4° | `e` 16/2 | `otey` / `dkals` | – / `e` `172` | `s y` -25,6° / `a r` +36,8° | P2 `v` +28,4° | jiný prstenec, -62,4°, -13 míst řady |

### `cheo`

| kus | odkud | část | úhel | ¼ / od čáry | řada | před / za | ven / dovnitř | značky před / za | zobáček | vztah k předchozímu |
|---|---|---|---|---|---|---|---|---|---|---|
| `ee` | P1 #46 (258,7°) `shkeal` (83 míst) | začátek 1–2 z 6, položka čtena `eeskeal` | 258,7°–268,1° | 4 / 319,1° | `169v` 10/4 | `l` / `dydas` | – / `169v` `t` | `d o l` -11,1° / `o k` +22,6° | P2 `169v` -2,8° |  |
| `eo` | P4 #32 (248,8°) `oteeody` (9 míst) | uvnitř 4–5 z 7 | 248,8°–269,0° | 4 / 314,6° | `169v` 10/4 | `sheky` / `x` | `daiin` `aiin` `otal` / `otardaly` | `o r y t l s d y` -130,5° / `x s l` +23,0° | P2 `169v` +1,7° | jiný prstenec, stejný paprsek, -4,5°, +0 míst řady |

### `qokchy`

| kus | odkud | část | úhel | ¼ / od čáry | řada | před / za | ven / dovnitř | značky před / za | zobáček | vztah k předchozímu |
|---|---|---|---|---|---|---|---|---|---|---|
| `qo` | P1 #40 (222,3°) `qokar` | začátek 1–2 z 4 | 222,3°–231,4° | 4 / 282,6° | `d` 3/4 | `daram` / `okal` | – / `l` `d` `r` | `v r` -27,6° / `d o l` +25,4° | P2 `v` +8,6° |  |
| `keey` | P1 #38 (202,3°) `okeey` | konec 2–5 z 5 | 202,3°–209,3° | 3 / 261,5° | `y` 15/3 | `r` / `daram` | – / `171` `y` | `v r` -6,5° / `d o l` +46,5° | P1 `v` -9,5° | o -2 položek, -21,1°, -5 míst řady |

### `sol`

| kus | odkud | část | úhel | ¼ / od čáry | řada | před / za | ven / dovnitř | značky před / za | zobáček | vztah k předchozímu |
|---|---|---|---|---|---|---|---|---|---|---|
| `s` | P1 #23 (96,2°) `s` (49 míst) | celá | 96,2°–98,8° | 2 / 153,2° | `t` 11/2 | `yty` / `y` | – / `t` `r` | `sh` -40,6° / `y` +3,5° | P2 `169v` -7,2° |  |
| `ol` | P1 #19 (61,8°) `ofol` (3 míst) | konec 3–4 z 4 | 61,8°–67,2° | 2 / 120,2° | `v` 5/2 | `sh` / `sar` | – / `r` `v` | `sh` -7,6° / `s y` +36,6° | P2 `v` +0,7° | o -4 položek, -33,0°, -6 míst řady |

### `dor`

| kus | odkud | část | úhel | ¼ / od čáry | řada | před / za | ven / dovnitř | značky před / za | zobáček | vztah k předchozímu |
|---|---|---|---|---|---|---|---|---|---|---|
| `d` | P1 #8 (353,9°) `d` (80 míst) | celá | 353,9°–355,4° | 1 / 50,4° | `169v` 10/1 | `o` / `soefchees` | – / `169v` | `o` -2,8° / `l m` +18,1° | P2 `169v` +2,0° |  |
| `or` | S (224,0°) `ocfhor` (4 míst) | konec 5–6 z 6, položka čtena `ofeeor` | 224,0°–224,0° | 4 / 279,7° | `l` 2/4 | – / – | `otodal` / – | – / – | P2 `v` +11,5° | jiný prstenec, -130,7°, -25 míst řady |

### `odaiin`

| kus | odkud | část | úhel | ¼ / od čáry | řada | před / za | ven / dovnitř | značky před / za | zobáček | vztah k předchozímu |
|---|---|---|---|---|---|---|---|---|---|---|
| `od` | P3 #7 (8,1°) `okeeod` (7 míst) | konec 5–6 z 6 | 8,1°–20,1° | 1 / 69,8° | `170` 13/1 | `d` / `l` | `r` `170` / `e` `f` | `o d` -11,4° / `l o` +13,6° | P2 `169v` -17,4° |  |
| `aiin` | P4 #6 (337,1°) `aiin` (7 míst) | celá | 337,1°–348,4° | 1 / 38,5° | `k` 7/1 | `m` / `d` | `ofchey` `shes` / – | `o v l r m` -27,5° / `d 170 e f s y l k x l r 171` +55,4° | P1 `vs` -8,3° | jiný prstenec, -31,4°, -6 míst řady |

### `cheky`

| kus | odkud | část | úhel | ¼ / od čáry | řada | před / za | ven / dovnitř | značky před / za | zobáček | vztah k předchozímu |
|---|---|---|---|---|---|---|---|---|---|---|
| `eeeky` | P4 #31 (228,8°) `sheky` (3 míst) | konec 2–6 z 6, položka čtena `seeeky` | 228,8°–243,8° | 4 / 292,1° | `v` 5/4 | `otodal` / `oteeody` | `dal` `172` `daiin` / – | `o r y t l s d y` -107,9° / `x s l` +45,6° | P2 `v` -0,8° |  |

### `d`

| kus | odkud | část | úhel | ¼ / od čáry | řada | před / za | ven / dovnitř | značky před / za | zobáček | vztah k předchozímu |
|---|---|---|---|---|---|---|---|---|---|---|
| `d` | P1 #8 (353,9°) `d` (80 míst) | celá | 353,9°–355,4° | 1 / 50,4° | `169v` 10/1 | `o` / `soefchees` | – / `169v` | `o` -2,8° / `l m` +18,1° | P2 `169v` +2,0° |  |

### `okey`

| kus | odkud | část | úhel | ¼ / od čáry | řada | před / za | ven / dovnitř | značky před / za | zobáček | vztah k předchozímu |
|---|---|---|---|---|---|---|---|---|---|---|
| `okey` | P1 #13 (21,8°) `okey` | celá | 21,8°–26,9° | 1 / 80,0° | `171` 14/1 | `sos` / `defo` | – / `171` | `l m` -11,6° / `f o` +16,8° | P2 `169v` -27,6° |  |

### `okeol`

| kus | odkud | část | úhel | ¼ / od čáry | řada | před / za | ven / dovnitř | značky před / za | zobáček | vztah k předchozímu |
|---|---|---|---|---|---|---|---|---|---|---|
| `ok` | P1 #6 (343,6°) `okees` (9 míst) | začátek 1–2 z 5 | 343,6°–350,1° | 1 / 42,6° | `m` 8/1 | `ar` / `o` | – / `m` `f` | `vs ar` -7,3° / `o d` +7,8° | P2 `169v` +9,8° |  |
| `eol` | P3 #10 (32,1°) `lkeeol` | konec 4–6 z 6 | 32,1°–45,9° | 1 / 94,7° | `172` 17/1 | `o` / `dkedar` | `e` `172` / `y` `l` `k` | `l o` -11,3° / `yf` +31,9° | P2 `v` +26,2° | jiný prstenec, +52,1°, +9 míst řady |

### `qotar`

| kus | odkud | část | úhel | ¼ / od čáry | řada | před / za | ven / dovnitř | značky před / za | zobáček | vztah k předchozímu |
|---|---|---|---|---|---|---|---|---|---|---|
| `qo` | P1 #40 (222,3°) `qokar` | začátek 1–2 z 4 | 222,3°–231,4° | 4 / 282,6° | `d` 3/4 | `daram` / `okal` | – / `l` `d` `r` | `v r` -27,6° / `d o l` +25,4° | P2 `v` +8,6° |  |
| `tar` | S (255,0°) `otardaly` | uvnitř 2–3 z 6 | 255,0°–306,0° | 4 / 336,2° | `170` 13/4 | – / – | `o` `v` `oteeody` `x` `s` `l` / – | – / – | P3 `v` +13,5° | jiný prstenec, +53,6°, +10 míst řady |

### `raiin`

| kus | odkud | část | úhel | ¼ / od čáry | řada | před / za | ven / dovnitř | značky před / za | zobáček | vztah k předchozímu |
|---|---|---|---|---|---|---|---|---|---|---|
| `r` | P1 #32 (162,7°) `r` (48 míst) | celá | 162,7°–164,2° | 3 / 219,2° | `k` 7/3 | `a` / `opaiin` | – / – | `a` -4,0° / `v r` +35,9° | P2 `v` -8,4° |  |
| `aiin` | P3 #28 (256,1°) `aiin` (7 míst) | celá | 256,1°–264,7° | 4 / 316,1° | `169v` 10/4 | `daiin` / `otal` | `p` `169v` `t` / `oteeody` | `172` -25,2° / `v` +33,6° | P2 `169v` +0,2° | jiný prstenec, +97,0°, +20 míst řady |

### `sain`

| kus | odkud | část | úhel | ¼ / od čáry | řada | před / za | ven / dovnitř | značky před / za | zobáček | vztah k předchozímu |
|---|---|---|---|---|---|---|---|---|---|---|
| `s` | P1 #23 (96,2°) `s` (49 míst) | celá | 96,2°–98,8° | 2 / 153,2° | `t` 11/2 | `yty` / `y` | – / `t` `r` | `sh` -40,6° / `y` +3,5° | P2 `169v` -7,2° |  |
| `ain` | není na kole | | | | | | | | | |

### `keedy`

| kus | odkud | část | úhel | ¼ / od čáry | řada | před / za | ven / dovnitř | značky před / za | zobáček | vztah k předchozímu |
|---|---|---|---|---|---|---|---|---|---|---|
| `ke` | P3 #24 (207,2°) `kedar` (20 míst) | začátek 1–2 z 4 | 207,2°–220,3° | 3 / 269,5° | `e` 16/3 | `sh` / `dal` | `y` `e` `172` `o` / `otodal` | `sh` -12,6° / `172` +21,4° | P1 `v` -17,4° |  |
| `edy` | P1 #27 (123,0°) `dshdy` (6 míst) | konec 4–6 z 6, položka čtena `dseedy` | 123,0°–130,3° | 2 / 182,4° | `e` 16/2 | `otey` / `dkals` | – / `e` `172` | `s y` -25,6° / `a r` +36,8° | P2 `v` +28,4° | jiný prstenec, -87,1°, -17 míst řady, stejné místo řady v jiné čtvrtině |

### `qotchy`

| kus | odkud | část | úhel | ¼ / od čáry | řada | před / za | ven / dovnitř | značky před / za | zobáček | vztah k předchozímu |
|---|---|---|---|---|---|---|---|---|---|---|
| `qo` | P1 #40 (222,3°) `qokar` | začátek 1–2 z 4 | 222,3°–231,4° | 4 / 282,6° | `d` 3/4 | `daram` / `okal` | – / `l` `d` `r` | `v r` -27,6° / `d o l` +25,4° | P2 `v` +8,6° |  |
| `te` | P3 #22 (181,9°) `tchor` (5 míst) | začátek 1–2 z 5 | 181,9°–196,2° | 3 / 244,8° | `r` 12/3 | `vo` / `sh` | `169v` `t` `r` `170` / `teodar` | `vo` -12,7° / `sh` +12,1° | P1 `v` +7,3° | jiný prstenec, -37,8°, -8 míst řady |
| `ey` | P1 #38 (202,3°) `okeey` (6 míst) | konec 4–5 z 5 | 202,3°–209,3° | 3 / 261,5° | `y` 15/3 | `r` / `daram` | – / `171` `y` | `v r` -6,5° / `d o l` +46,5° | P1 `v` -9,5° | jiný prstenec, +16,8°, +3 míst řady |

### `oly`

| kus | odkud | část | úhel | ¼ / od čáry | řada | před / za | ven / dovnitř | značky před / za | zobáček | vztah k předchozímu |
|---|---|---|---|---|---|---|---|---|---|---|
| `o` | P1 #7 (351,2°) `o` (58 míst) | celá | 351,2°–352,5° | 1 / 47,6° | `f` 9/1 | `okees` / `d` | – / `f` | `vs ar` -12,3° / `d` +2,8° | P2 `169v` +4,8° |  |
| `ly` | S (135,0°) `okeely` (2 míst) | konec 5–6 z 6 | 135,0°–135,0° | 3 / 190,7° | `o` 1/3 | – / – | – / – | – / – | P2 `v` +20,0° | jiný prstenec, +143,1°, +26 míst řady |

### `otey`

| kus | odkud | část | úhel | ¼ / od čáry | řada | před / za | ven / dovnitř | značky před / za | zobáček | vztah k předchozímu |
|---|---|---|---|---|---|---|---|---|---|---|
| `otey` | P1 #26 (114,1°) `otey` (2 míst) | celá | 114,1°–119,9° | 2 / 172,7° | `171` 14/2 | `daiir` / `dshdy` | – / `171` `y` | `s y` -15,9° / `a r` +46,4° | P2 `169v` -26,7° |  |

### `qotain`

| kus | odkud | část | úhel | ¼ / od čáry | řada | před / za | ven / dovnitř | značky před / za | zobáček | vztah k předchozímu |
|---|---|---|---|---|---|---|---|---|---|---|
| `qo` | P1 #40 (222,3°) `qokar` | začátek 1–2 z 4 | 222,3°–231,4° | 4 / 282,6° | `d` 3/4 | `daram` / `okal` | – / `l` `d` `r` | `v r` -27,6° / `d o l` +25,4° | P2 `v` +8,6° |  |
| `t` | P2 #62 (264,4°, řada 11/4) `t` (17 míst) | celá | 264,4°–269,2° | 4 / 322,6° | `t` 11/4 | `169v` / `r` | `shkeal` / `aiin` `otal` | – / – | P2 `169v` -6,2° | jiný prstenec, +40,0°, +8 míst řady |
| `ain` | není na kole | | | | | | | | | |

### `shckhy`

| kus | odkud | část | úhel | ¼ / od čáry | řada | před / za | ven / dovnitř | značky před / za | zobáček | vztah k předchozímu |
|---|---|---|---|---|---|---|---|---|---|---|
| `de` | P1 #14 (30,2°) `defo` (25 míst) | začátek 1–2 z 4 | 30,2°–35,1° | 1 / 88,4° | `e` 16/1 | `okey` / `f` | – / `y` `e` | `l m` -19,9° / `f o` +8,4° | P2 `v` +32,5° |  |
| `eeeky` | P4 #31 (228,8°) `sheky` (3 míst) | konec 2–6 z 6, položka čtena `seeeky` | 228,8°–243,8° | 4 / 292,1° | `v` 5/4 | `otodal` / `oteeody` | `dal` `172` `daiin` / – | `o r y t l s d y` -107,9° / `x s l` +45,6° | P2 `v` -0,8° | jiný prstenec, -156,3°, -28 míst řady |

### `cheedy`

| kus | odkud | část | úhel | ¼ / od čáry | řada | před / za | ven / dovnitř | značky před / za | zobáček | vztah k předchozímu |
|---|---|---|---|---|---|---|---|---|---|---|
| `ee` | P1 #46 (258,7°) `shkeal` (83 míst) | začátek 1–2 z 6, položka čtena `eeskeal` | 258,7°–268,1° | 4 / 319,1° | `169v` 10/4 | `l` / `dydas` | – / `169v` `t` | `d o l` -11,1° / `o k` +22,6° | P2 `169v` -2,8° |  |
| `eedy` | P1 #27 (123,0°) `dshdy` (3 míst) | konec 3–6 z 6, položka čtena `dseedy` | 123,0°–130,3° | 2 / 182,4° | `e` 16/2 | `otey` / `dkals` | – / `e` `172` | `s y` -25,6° / `a r` +36,8° | P2 `v` +28,4° | o -19 položek, -136,8°, -28 míst řady |

### `kar`

| kus | odkud | část | úhel | ¼ / od čáry | řada | před / za | ven / dovnitř | značky před / za | zobáček | vztah k předchozímu |
|---|---|---|---|---|---|---|---|---|---|---|
| `kar` | P1 #35 (182,7°) `karody` (2 míst) | začátek 1–2 z 5 | 182,7°–192,2° | 3 / 243,2° | `t` 11/3 | `dal` / `v` | – / `169v` `t` `r` | `a r` -24,0° / `v r` +11,9° | P2 `169v` -6,7° |  |

### `qotal`

| kus | odkud | část | úhel | ¼ / od čáry | řada | před / za | ven / dovnitř | značky před / za | zobáček | vztah k předchozímu |
|---|---|---|---|---|---|---|---|---|---|---|
| `qo` | P1 #40 (222,3°) `qokar` | začátek 1–2 z 4 | 222,3°–231,4° | 4 / 282,6° | `d` 3/4 | `daram` / `okal` | – / `l` `d` `r` | `v r` -27,6° / `d o l` +25,4° | P2 `v` +8,6° |  |
| `tal` | P3 #29 (267,7°) `otal` | konec 2–3 z 3 | 267,7°–278,0° | 4 / 328,6° | `r` 12/4 | `aiin` / `daro` | `t` `r` `170` / `oteeody` `x` | `172` -37,7° / `v` +21,1° | P2 `169v` -12,2° | jiný prstenec, +46,0°, +9 míst řady |

### `ykeey`

| kus | odkud | část | úhel | ¼ / od čáry | řada | před / za | ven / dovnitř | značky před / za | zobáček | vztah k předchozímu |
|---|---|---|---|---|---|---|---|---|---|---|
| `y` | P1 #24 (100,2°) `y` (46 míst) | celá | 100,2°–101,9° | 2 / 156,8° | `r` 12/2 | `s` / `daiir` | – / `r` | `s` -3,6° / `a r` +62,4° | P2 `169v` -10,8° |  |
| `keey` | P1 #38 (202,3°) `okeey` | konec 2–5 z 5 | 202,3°–209,3° | 3 / 261,5° | `y` 15/3 | `r` / `daram` | – / `171` `y` | `v r` -6,5° / `d o l` +46,5° | P1 `v` -9,5° | o +14 položek, +104,7°, +20 míst řady |

### `cthol`

| kus | odkud | část | úhel | ¼ / od čáry | řada | před / za | ven / dovnitř | značky před / za | zobáček | vztah k předchozímu |
|---|---|---|---|---|---|---|---|---|---|---|
| `te` | P3 #22 (181,9°) `tchor` (5 míst) | začátek 1–2 z 5 | 181,9°–196,2° | 3 / 244,8° | `r` 12/3 | `vo` / `sh` | `169v` `t` `r` `170` / `teodar` | `vo` -12,7° / `sh` +12,1° | P1 `v` +7,3° |  |
| `eol` | P3 #10 (32,1°) `lkeeol` | konec 4–6 z 6 | 32,1°–45,9° | 1 / 94,7° | `172` 17/1 | `o` / `dkedar` | `e` `172` / `y` `l` `k` | `l o` -11,3° / `yf` +31,9° | P2 `v` +26,2° | o -12 položek, -150,1°, -29 míst řady |

### `keey`

| kus | odkud | část | úhel | ¼ / od čáry | řada | před / za | ven / dovnitř | značky před / za | zobáček | vztah k předchozímu |
|---|---|---|---|---|---|---|---|---|---|---|
| `keey` | P1 #38 (202,3°) `okeey` | konec 2–5 z 5 | 202,3°–209,3° | 3 / 261,5° | `y` 15/3 | `r` / `daram` | – / `171` `y` | `v r` -6,5° / `d o l` +46,5° | P1 `v` -9,5° |  |

### `shody`

| kus | odkud | část | úhel | ¼ / od čáry | řada | před / za | ven / dovnitř | značky před / za | zobáček | vztah k předchozímu |
|---|---|---|---|---|---|---|---|---|---|---|
| `de` | P1 #14 (30,2°) `defo` (25 míst) | začátek 1–2 z 4 | 30,2°–35,1° | 1 / 88,4° | `e` 16/1 | `okey` / `f` | – / `y` `e` | `l m` -19,9° / `f o` +8,4° | P2 `v` +32,5° |  |
| `eody` | P4 #32 (248,8°) `oteeody` | konec 4–7 z 7 | 248,8°–269,0° | 4 / 314,6° | `169v` 10/4 | `sheky` / `x` | `daiin` `aiin` `otal` / `otardaly` | `o r y t l s d y` -130,5° / `x s l` +23,0° | P2 `169v` +1,7° | jiný prstenec, -133,8°, -23 míst řady |

### `olaiin`

| kus | odkud | část | úhel | ¼ / od čáry | řada | před / za | ven / dovnitř | značky před / za | zobáček | vztah k předchozímu |
|---|---|---|---|---|---|---|---|---|---|---|
| `ol` | P1 #19 (61,8°) `ofol` (3 míst) | konec 3–4 z 4 | 61,8°–67,2° | 2 / 120,2° | `v` 5/2 | `sh` / `sar` | – / `r` `v` | `sh` -7,6° / `s y` +36,6° | P2 `v` +0,7° |  |
| `aiin` | P4 #6 (337,1°) `aiin` (7 míst) | celá | 337,1°–348,4° | 1 / 38,5° | `k` 7/1 | `m` / `d` | `ofchey` `shes` / – | `o v l r m` -27,5° / `d 170 e f s y l k x l r 171` +55,4° | P1 `vs` -8,3° | jiný prstenec, -81,8°, -15 míst řady |

### `chear`

| kus | odkud | část | úhel | ¼ / od čáry | řada | před / za | ven / dovnitř | značky před / za | zobáček | vztah k předchozímu |
|---|---|---|---|---|---|---|---|---|---|---|
| `eee` | P3 #16 (102,4°) `chedaiin` (16 míst) | začátek 1–3 z 5 | 102,4°–120,0° | 2 / 166,9° | `171` 14/2 | `y` / `k` | `170` `171` `y` / `r` `y` `t` | `s y` -13,5° / `k` +15,1° | P2 `169v` -20,9° |  |
| `ar` | P4 #19 (85,9°) `ar` (20 míst) | celá | 85,9°–93,3° | 2 / 145,3° | `169v` 10/2 | `171` / `o` | `aros` `s` / – | `d 170 e f s y l k x l r 171` -51,4° / `o r y t l s d y` +38,8° | P2 `169v` +0,7° | jiný prstenec, -21,6°, -4 míst řady |

### `qo`

| kus | odkud | část | úhel | ¼ / od čáry | řada | před / za | ven / dovnitř | značky před / za | zobáček | vztah k předchozímu |
|---|---|---|---|---|---|---|---|---|---|---|
| `qo` | P1 #40 (222,3°) `qokar` | začátek 1–2 z 4 | 222,3°–231,4° | 4 / 282,6° | `d` 3/4 | `daram` / `okal` | – / `l` `d` `r` | `v r` -27,6° / `d o l` +25,4° | P2 `v` +8,6° |  |

### `qokchdy`

| kus | odkud | část | úhel | ¼ / od čáry | řada | před / za | ven / dovnitř | značky před / za | zobáček | vztah k předchozímu |
|---|---|---|---|---|---|---|---|---|---|---|
| `qok` | P1 #40 (222,3°) `qokar` | začátek 1–3 z 4 | 222,3°–231,4° | 4 / 282,6° | `d` 3/4 | `daram` / `okal` | – / `l` `d` `r` | `v r` -27,6° / `d o l` +25,4° | P2 `v` +8,6° |  |
| `eedy` | P1 #27 (123,0°) `dshdy` (3 míst) | konec 3–6 z 6, položka čtena `dseedy` | 123,0°–130,3° | 2 / 182,4° | `e` 16/2 | `otey` / `dkals` | – / `e` `172` | `s y` -25,6° / `a r` +36,8° | P2 `v` +28,4° | o -13 položek, -100,2°, -21 míst řady |

### `sor`

| kus | odkud | část | úhel | ¼ / od čáry | řada | před / za | ven / dovnitř | značky před / za | zobáček | vztah k předchozímu |
|---|---|---|---|---|---|---|---|---|---|---|
| `s` | P1 #23 (96,2°) `s` (49 míst) | celá | 96,2°–98,8° | 2 / 153,2° | `t` 11/2 | `yty` / `y` | – / `t` `r` | `sh` -40,6° / `y` +3,5° | P2 `169v` -7,2° |  |
| `or` | P3 #22 (181,9°) `tchor` (4 míst) | konec 4–5 z 5 | 181,9°–196,2° | 3 / 244,8° | `r` 12/3 | `vo` / `sh` | `169v` `t` `r` `170` / `teodar` | `vo` -12,7° / `sh` +12,1° | P1 `v` +7,3° | jiný prstenec, +91,5°, +18 míst řady |

### `cthey`

| kus | odkud | část | úhel | ¼ / od čáry | řada | před / za | ven / dovnitř | značky před / za | zobáček | vztah k předchozímu |
|---|---|---|---|---|---|---|---|---|---|---|
| `ee` | P1 #46 (258,7°) `shkeal` (83 míst) | začátek 1–2 z 6, položka čtena `eeskeal` | 258,7°–268,1° | 4 / 319,1° | `169v` 10/4 | `l` / `dydas` | – / `169v` `t` | `d o l` -11,1° / `o k` +22,6° | P2 `169v` -2,8° |  |
| `tey` | P3 #2 (316,6°) `otey` (2 míst) | konec 2–4 z 4 | 316,6°–325,9° | 1 / 17,0° | `d` 3/1 | `daiin` / `ofchey` | `d` `r` / `l` `r` | – / `o d` +41,5° | P2 `v` +8,5° | jiný prstenec, +57,9°, +10 míst řady |

### `opchedy`

| kus | odkud | část | úhel | ¼ / od čáry | řada | před / za | ven / dovnitř | značky před / za | zobáček | vztah k předchozímu |
|---|---|---|---|---|---|---|---|---|---|---|
| `op` | P1 #33 (166,1°) `opaiin` (2 míst) | začátek 1–2 z 3 | 166,1°–174,7° | 3 / 226,1° | `m` 8/3 | `r` / `dal` | – / `k` `m` `p` | `a r` -7,0° / `v r` +28,9° | P3 `vo` +5,9° |  |
| `ee` | P3 #18 (130,9°) `chety` (83 míst) | začátek 1–2 z 5 | 130,9°–141,6° | 3 / 192,0° | `o` 1/3 | `k` / `x` | `172` `o` `l` / `s` | `k` -10,0° / `x` +12,4° | P2 `v` +18,8° | jiný prstenec, -34,1°, -7 míst řady |
| `edy` | P1 #27 (123,0°) `dshdy` (6 míst) | konec 4–6 z 6, položka čtena `dseedy` | 123,0°–130,3° | 2 / 182,4° | `e` 16/2 | `otey` / `dkals` | – / `e` `172` | `s y` -25,6° / `a r` +36,8° | P2 `v` +28,4° | jiný prstenec, -9,6°, -2 míst řady |

### `qokeol`

| kus | odkud | část | úhel | ¼ / od čáry | řada | před / za | ven / dovnitř | značky před / za | zobáček | vztah k předchozímu |
|---|---|---|---|---|---|---|---|---|---|---|
| `qok` | P1 #40 (222,3°) `qokar` | začátek 1–3 z 4 | 222,3°–231,4° | 4 / 282,6° | `d` 3/4 | `daram` / `okal` | – / `l` `d` `r` | `v r` -27,6° / `d o l` +25,4° | P2 `v` +8,6° |  |
| `eol` | P3 #10 (32,1°) `lkeeol` | konec 4–6 z 6 | 32,1°–45,9° | 1 / 94,7° | `172` 17/1 | `o` / `dkedar` | `e` `172` / `y` `l` `k` | `l o` -11,3° / `yf` +31,9° | P2 `v` +26,2° | jiný prstenec, +172,1°, +31 míst řady |

### `chal`

| kus | odkud | část | úhel | ¼ / od čáry | řada | před / za | ven / dovnitř | značky před / za | zobáček | vztah k předchozímu |
|---|---|---|---|---|---|---|---|---|---|---|
| `e` | P2 #16 (33,6°, řada 16/1) `e` (219 míst) | celá | 33,6°–37,1° | 1 / 91,1° | `e` 16/1 | `y` / `172` | `defo` `f` / `lkeeol` | – / – | P2 `v` +29,8° |  |
| `eal` | P1 #46 (258,7°) `shkeal` (9 míst) | konec 5–6 z 6, položka čtena `seekeal` | 258,7°–268,1° | 4 / 319,1° | `169v` 10/4 | `l` / `dydas` | – / `169v` `t` | `d o l` -11,1° / `o k` +22,6° | P2 `169v` -2,8° | jiný prstenec, -132,0°, -23 míst řady |

### `lchey`

| kus | odkud | část | úhel | ¼ / od čáry | řada | před / za | ven / dovnitř | značky před / za | zobáček | vztah k předchozímu |
|---|---|---|---|---|---|---|---|---|---|---|
| `l` | P1 #10 (9,4°) `l` (18 míst) | celá | 9,4°–11,1° | 1 / 66,0° | `r` 12/1 | `soefchees` / `m` | – / `r` | `o d` -15,6° / `m` +2,5° | P2 `169v` -13,6° |  |
| `eeey` | P3 #3 (329,3°) `ofchey` (2 míst) | konec 3–6 z 6 | 329,3°–341,9° | 1 / 31,3° | `x` 6/1 | `otey` / `shes` | `v` `x` `k` / `m` `aiin` | – / `o d` +27,1° | P1 `vs` -1,2° | jiný prstenec, -34,7°, -6 míst řady |

### `sal`

| kus | odkud | část | úhel | ¼ / od čáry | řada | před / za | ven / dovnitř | značky před / za | zobáček | vztah k předchozímu |
|---|---|---|---|---|---|---|---|---|---|---|
| `sal` | P1 #2 (311,6°) `saly` | začátek 1–2 z 3 | 311,6°–321,0° | 1 / 12,0° | `l` 2/1 | `v` / `soeos` | `dairal` / `l` `d` | `v` -7,2° / `vs ar` +23,3° | P1 `v` -7,2° |  |

### `sheody`

| kus | odkud | část | úhel | ¼ / od čáry | řada | před / za | ven / dovnitř | značky před / za | zobáček | vztah k předchozímu |
|---|---|---|---|---|---|---|---|---|---|---|
| `de` | P1 #14 (30,2°) `defo` (25 míst) | začátek 1–2 z 4 | 30,2°–35,1° | 1 / 88,4° | `e` 16/1 | `okey` / `f` | – / `y` `e` | `l m` -19,9° / `f o` +8,4° | P2 `v` +32,5° |  |
| `eeody` | P4 #32 (248,8°) `oteeody` | konec 3–7 z 7 | 248,8°–269,0° | 4 / 314,6° | `169v` 10/4 | `sheky` / `x` | `daiin` `aiin` `otal` / `otardaly` | `o r y t l s d y` -130,5° / `x s l` +23,0° | P2 `169v` +1,7° | jiný prstenec, -133,8°, -23 míst řady |

### `checkhy`

| kus | odkud | část | úhel | ¼ / od čáry | řada | před / za | ven / dovnitř | značky před / za | zobáček | vztah k předchozímu |
|---|---|---|---|---|---|---|---|---|---|---|
| `ee` | P1 #46 (258,7°) `shkeal` (83 míst) | začátek 1–2 z 6, položka čtena `eeskeal` | 258,7°–268,1° | 4 / 319,1° | `169v` 10/4 | `l` / `dydas` | – / `169v` `t` | `d o l` -11,1° / `o k` +22,6° | P2 `169v` -2,8° |  |
| `eeeky` | P4 #31 (228,8°) `sheky` (3 míst) | konec 2–6 z 6, položka čtena `seeeky` | 228,8°–243,8° | 4 / 292,1° | `v` 5/4 | `otodal` / `oteeody` | `dal` `172` `daiin` / – | `o r y t l s d y` -107,9° / `x s l` +45,6° | P2 `v` -0,8° | jiný prstenec, -27,1°, -5 míst řady |

### `lkaiin`

| kus | odkud | část | úhel | ¼ / od čáry | řada | před / za | ven / dovnitř | značky před / za | zobáček | vztah k předchozímu |
|---|---|---|---|---|---|---|---|---|---|---|
| `lk` | P3 #10 (32,1°) `lkeeol` (2 míst) | začátek 1–2 z 6 | 32,1°–45,9° | 1 / 94,7° | `172` 17/1 | `o` / `dkedar` | `e` `172` / `y` `l` `k` | `l o` -11,3° / `yf` +31,9° | P2 `v` +26,2° |  |
| `aiin` | P4 #6 (337,1°) `aiin` (7 míst) | celá | 337,1°–348,4° | 1 / 38,5° | `k` 7/1 | `m` / `d` | `ofchey` `shes` / – | `o v l r m` -27,5° / `d 170 e f s y l k x l r 171` +55,4° | P1 `vs` -8,3° | jiný prstenec, -56,2°, -10 míst řady |

### `otam`

| kus | odkud | část | úhel | ¼ / od čáry | řada | před / za | ven / dovnitř | značky před / za | zobáček | vztah k předchozímu |
|---|---|---|---|---|---|---|---|---|---|---|
| `ot` | P1 #26 (114,1°) `otey` (8 míst) | začátek 1–2 z 4 | 114,1°–119,9° | 2 / 172,7° | `171` 14/2 | `daiir` / `dshdy` | – / `171` `y` | `s y` -15,9° / `a r` +46,4° | P2 `169v` -26,7° |  |
| `am` | S (43,0°) `otodaram` (3 míst) | konec 6 z 6 | 43,0°–72,0° | 2 / 113,2° | `d` 3/2 | – / – | `k` `x` `l` `r` / – | – / – | P2 `v` +7,7° | jiný prstenec, -59,5°, -11 míst řady |

### `sheo`

| kus | odkud | část | úhel | ¼ / od čáry | řada | před / za | ven / dovnitř | značky před / za | zobáček | vztah k předchozímu |
|---|---|---|---|---|---|---|---|---|---|---|
| `de` | P1 #14 (30,2°) `defo` (25 míst) | začátek 1–2 z 4 | 30,2°–35,1° | 1 / 88,4° | `e` 16/1 | `okey` / `f` | – / `y` `e` | `l m` -19,9° / `f o` +8,4° | P2 `v` +32,5° |  |
| `eeo` | P3 #10 (32,1°) `lkeeol` (6 míst) | uvnitř 3–5 z 6 | 32,1°–45,9° | 1 / 94,7° | `172` 17/1 | `o` / `dkedar` | `e` `172` / `y` `l` `k` | `l o` -11,3° / `yf` +31,9° | P2 `v` +26,2° | jiný prstenec, stejný paprsek, +6,3°, +1 míst řady |

### `aiiin`

| kus | odkud | část | úhel | ¼ / od čáry | řada | před / za | ven / dovnitř | značky před / za | zobáček | vztah k předchozímu |
|---|---|---|---|---|---|---|---|---|---|---|
| `aiiin` | není na kole | | | | | | | | | |

### `chaiin`

| kus | odkud | část | úhel | ¼ / od čáry | řada | před / za | ven / dovnitř | značky před / za | zobáček | vztah k předchozímu |
|---|---|---|---|---|---|---|---|---|---|---|
| `ee` | P1 #46 (258,7°) `shkeal` (83 míst) | začátek 1–2 z 6, položka čtena `eeskeal` | 258,7°–268,1° | 4 / 319,1° | `169v` 10/4 | `l` / `dydas` | – / `169v` `t` | `d o l` -11,1° / `o k` +22,6° | P2 `169v` -2,8° |  |
| `aiin` | P3 #28 (256,1°) `aiin` (7 míst) | celá | 256,1°–264,7° | 4 / 316,1° | `169v` 10/4 | `daiin` / `otal` | `p` `169v` `t` / `oteeody` | `172` -25,2° / `v` +33,6° | P2 `169v` +0,2° | jiný prstenec, stejný paprsek, -3,0°, +0 míst řady |

### `kedy`

| kus | odkud | část | úhel | ¼ / od čáry | řada | před / za | ven / dovnitř | značky před / za | zobáček | vztah k předchozímu |
|---|---|---|---|---|---|---|---|---|---|---|
| `ke` | P3 #24 (207,2°) `kedar` (20 míst) | začátek 1–2 z 4 | 207,2°–220,3° | 3 / 269,5° | `e` 16/3 | `sh` / `dal` | `y` `e` `172` `o` / `otodal` | `sh` -12,6° / `172` +21,4° | P1 `v` -17,4° |  |
| `dy` | P1 #35 (182,7°) `karody` (13 míst) | konec 4–5 z 5 | 182,7°–192,2° | 3 / 243,2° | `t` 11/3 | `dal` / `v` | – / `169v` `t` `r` | `a r` -24,0° / `v r` +11,9° | P2 `169v` -6,7° | jiný prstenec, -26,3°, -5 míst řady |

### `ody`

| kus | odkud | část | úhel | ¼ / od čáry | řada | před / za | ven / dovnitř | značky před / za | zobáček | vztah k předchozímu |
|---|---|---|---|---|---|---|---|---|---|---|
| `ody` | P1 #35 (182,7°) `karody` (2 míst) | konec 3–5 z 5 | 182,7°–192,2° | 3 / 243,2° | `t` 11/3 | `dal` / `v` | – / `169v` `t` `r` | `a r` -24,0° / `v r` +11,9° | P2 `169v` -6,7° |  |

### `sheor`

| kus | odkud | část | úhel | ¼ / od čáry | řada | před / za | ven / dovnitř | značky před / za | zobáček | vztah k předchozímu |
|---|---|---|---|---|---|---|---|---|---|---|
| `de` | P1 #14 (30,2°) `defo` (25 míst) | začátek 1–2 z 4 | 30,2°–35,1° | 1 / 88,4° | `e` 16/1 | `okey` / `f` | – / `y` `e` | `l m` -19,9° / `f o` +8,4° | P2 `v` +32,5° |  |
| `eeor` | P3 #22 (181,9°) `tchor` (2 míst) | konec 2–5 z 5 | 181,9°–196,2° | 3 / 244,8° | `r` 12/3 | `vo` / `sh` | `169v` `t` `r` `170` / `teodar` | `vo` -12,7° / `sh` +12,1° | P1 `v` +7,3° | jiný prstenec, +156,4°, +30 míst řady |

### `chodaiin`

| kus | odkud | část | úhel | ¼ / od čáry | řada | před / za | ven / dovnitř | značky před / za | zobáček | vztah k předchozímu |
|---|---|---|---|---|---|---|---|---|---|---|
| `eeod` | P3 #7 (8,1°) `okeeod` (3 míst) | konec 3–6 z 6 | 8,1°–20,1° | 1 / 69,8° | `170` 13/1 | `d` / `l` | `r` `170` / `e` `f` | `o d` -11,4° / `l o` +13,6° | P2 `169v` -17,4° |  |
| `aiin` | P4 #6 (337,1°) `aiin` (7 míst) | celá | 337,1°–348,4° | 1 / 38,5° | `k` 7/1 | `m` / `d` | `ofchey` `shes` / – | `o v l r m` -27,5° / `d 170 e f s y l k x l r 171` +55,4° | P1 `vs` -8,3° | jiný prstenec, -31,4°, -6 míst řady |

### `ykaiin`

| kus | odkud | část | úhel | ¼ / od čáry | řada | před / za | ven / dovnitř | značky před / za | zobáček | vztah k předchozímu |
|---|---|---|---|---|---|---|---|---|---|---|
| `y` | P1 #24 (100,2°) `y` (46 míst) | celá | 100,2°–101,9° | 2 / 156,8° | `r` 12/2 | `s` / `daiir` | – / `r` | `s` -3,6° / `a r` +62,4° | P2 `169v` -10,8° |  |
| `k` | P2 #24 (74,8°, řada 7/2) `k` (42 míst) | celá | 74,8°–77,4° | 2 / 131,8° | `k` 7/2 | `x` / `m` | – / `yf` | – / – | P2 `v` -10,9° | jiný prstenec, -25,0°, -5 míst řady |
| `aiin` | P4 #6 (337,1°) `aiin` (7 míst) | celá | 337,1°–348,4° | 1 / 38,5° | `k` 7/1 | `m` / `d` | `ofchey` `shes` / – | `o v l r m` -27,5° / `d 170 e f s y l k x l r 171` +55,4° | P1 `vs` -8,3° | jiný prstenec, -93,3°, -17 míst řady, stejné místo řady v jiné čtvrtině |

### `olkeedy`

| kus | odkud | část | úhel | ¼ / od čáry | řada | před / za | ven / dovnitř | značky před / za | zobáček | vztah k předchozímu |
|---|---|---|---|---|---|---|---|---|---|---|
| `olk` | S (196,0°) `olkeedal` | začátek 1–3 z 7 | 196,0°–226,0° | 3 / 266,7° | `e` 16/3 | – / – | `teodar` `otodal` / – | – / – | P1 `v` -14,7° |  |
| `eedy` | P1 #27 (123,0°) `dshdy` (3 míst) | konec 3–6 z 6, položka čtena `dseedy` | 123,0°–130,3° | 2 / 182,4° | `e` 16/2 | `otey` / `dkals` | – / `e` `172` | `s y` -25,6° / `a r` +36,8° | P2 `v` +28,4° | jiný prstenec, -84,3°, -17 míst řady, stejné místo řady v jiné čtvrtině |

### `shdy`

| kus | odkud | část | úhel | ¼ / od čáry | řada | před / za | ven / dovnitř | značky před / za | zobáček | vztah k předchozímu |
|---|---|---|---|---|---|---|---|---|---|---|
| `deedy` | P1 #27 (123,0°) `dshdy` | konec 2–6 z 6, položka čtena `ddeedy` | 123,0°–130,3° | 2 / 182,4° | `e` 16/2 | `otey` / `dkals` | – / `e` `172` | `s y` -25,6° / `a r` +36,8° | P2 `v` +28,4° |  |

### `taiin`

| kus | odkud | část | úhel | ¼ / od čáry | řada | před / za | ven / dovnitř | značky před / za | zobáček | vztah k předchozímu |
|---|---|---|---|---|---|---|---|---|---|---|
| `t` | P2 #11 (1,7°, řada 11/1) `t` (17 míst) | celá | 1,7°–5,7° | 1 / 59,4° | `t` 11/1 | `169v` / `r` | `soefchees` / `d` | – / – | P2 `169v` -7,0° |  |
| `aiin` | P4 #6 (337,1°) `aiin` (7 míst) | celá | 337,1°–348,4° | 1 / 38,5° | `k` 7/1 | `m` / `d` | `ofchey` `shes` / – | `o v l r m` -27,5° / `d 170 e f s y l k x l r 171` +55,4° | P1 `vs` -8,3° | jiný prstenec, -20,9°, -4 míst řady |

### `tol`

| kus | odkud | část | úhel | ¼ / od čáry | řada | před / za | ven / dovnitř | značky před / za | zobáček | vztah k předchozímu |
|---|---|---|---|---|---|---|---|---|---|---|
| `t` | P2 #11 (1,7°, řada 11/1) `t` (17 míst) | celá | 1,7°–5,7° | 1 / 59,4° | `t` 11/1 | `169v` / `r` | `soefchees` / `d` | – / – | P2 `169v` -7,0° |  |
| `ol` | P3 #10 (32,1°) `lkeeol` (3 míst) | konec 5–6 z 6 | 32,1°–45,9° | 1 / 94,7° | `172` 17/1 | `o` / `dkedar` | `e` `172` / `y` `l` `k` | `l o` -11,3° / `yf` +31,9° | P2 `v` +26,2° | jiný prstenec, +35,3°, +6 míst řady |

### `otchy`

| kus | odkud | část | úhel | ¼ / od čáry | řada | před / za | ven / dovnitř | značky před / za | zobáček | vztah k předchozímu |
|---|---|---|---|---|---|---|---|---|---|---|
| `ot` | P1 #26 (114,1°) `otey` (8 míst) | začátek 1–2 z 4 | 114,1°–119,9° | 2 / 172,7° | `171` 14/2 | `daiir` / `dshdy` | – / `171` `y` | `s y` -15,9° / `a r` +46,4° | P2 `169v` -26,7° |  |
| `eey` | P1 #30 (148,3°) `pchchy` (3 míst) | konec 4–6 z 6 | 148,3°–156,2° | 3 / 208,0° | `r` 4/3 | `oty` / `a` | – / `r` `v` | `s y` -51,2° / `a r` +11,1° | P2 `v` +2,7° | o +4 položek, +35,3°, +7 míst řady |

### `qotol`

| kus | odkud | část | úhel | ¼ / od čáry | řada | před / za | ven / dovnitř | značky před / za | zobáček | vztah k předchozímu |
|---|---|---|---|---|---|---|---|---|---|---|
| `qo` | P1 #40 (222,3°) `qokar` | začátek 1–2 z 4 | 222,3°–231,4° | 4 / 282,6° | `d` 3/4 | `daram` / `okal` | – / `l` `d` `r` | `v r` -27,6° / `d o l` +25,4° | P2 `v` +8,6° |  |
| `t` | P2 #62 (264,4°, řada 11/4) `t` (17 míst) | celá | 264,4°–269,2° | 4 / 322,6° | `t` 11/4 | `169v` / `r` | `shkeal` / `aiin` `otal` | – / – | P2 `169v` -6,2° | jiný prstenec, +40,0°, +8 míst řady |
| `ol` | S (196,0°) `olkeedal` (3 míst) | začátek 1–2 z 7 | 196,0°–226,0° | 3 / 266,7° | `e` 16/3 | – / – | `teodar` `otodal` / – | – / – | P1 `v` -14,7° | jiný prstenec, -55,8°, -12 míst řady |

### `cthor`

| kus | odkud | část | úhel | ¼ / od čáry | řada | před / za | ven / dovnitř | značky před / za | zobáček | vztah k předchozímu |
|---|---|---|---|---|---|---|---|---|---|---|
| `teeor` | P3 #22 (181,9°) `tchor` | celá | 181,9°–196,2° | 3 / 244,8° | `r` 12/3 | `vo` / `sh` | `169v` `t` `r` `170` / `teodar` | `vo` -12,7° / `sh` +12,1° | P1 `v` +7,3° |  |

### `kain`

| kus | odkud | část | úhel | ¼ / od čáry | řada | před / za | ven / dovnitř | značky před / za | zobáček | vztah k předchozímu |
|---|---|---|---|---|---|---|---|---|---|---|
| `k` | P1 #49 (284,6°) `k` (42 míst) | celá | 284,6°–287,4° | 4 / 341,7° | `171` 14/4 | `o` / `sher` | – / `171` | `o` -3,7° / – | P3 `v` +8,0° |  |
| `ain` | není na kole | | | | | | | | | |

### `qodaiin`

| kus | odkud | část | úhel | ¼ / od čáry | řada | před / za | ven / dovnitř | značky před / za | zobáček | vztah k předchozímu |
|---|---|---|---|---|---|---|---|---|---|---|
| `qo` | P1 #40 (222,3°) `qokar` | začátek 1–2 z 4 | 222,3°–231,4° | 4 / 282,6° | `d` 3/4 | `daram` / `okal` | – / `l` `d` `r` | `v r` -27,6° / `d o l` +25,4° | P2 `v` +8,6° |  |
| `daiin` | P3 #27 (242,2°) `daiin` (3 míst) | celá | 242,2°–253,3° | 4 / 303,5° | `m` 8/4 | `172` / `aiin` | `k` `m` `p` / `sheky` `oteeody` | `172` -12,6° / `v` +46,2° | P2 `v` -12,3° | jiný prstenec, +20,9°, +5 míst řady |

### `ches`

| kus | odkud | část | úhel | ¼ / od čáry | řada | před / za | ven / dovnitř | značky před / za | zobáček | vztah k předchozímu |
|---|---|---|---|---|---|---|---|---|---|---|
| `eees` | P1 #9 (357,8°) `soefchees` (4 míst) | konec 6–9 z 9 | 357,8°–8,4° | 1 / 58,8° | `t` 11/1 | `d` / `l` | – / `169v` `t` | `o d` -8,4° / `l m` +9,7° | P2 `169v` -6,4° |  |

### `qoteey`

| kus | odkud | část | úhel | ¼ / od čáry | řada | před / za | ven / dovnitř | značky před / za | zobáček | vztah k předchozímu |
|---|---|---|---|---|---|---|---|---|---|---|
| `qo` | P1 #40 (222,3°) `qokar` | začátek 1–2 z 4 | 222,3°–231,4° | 4 / 282,6° | `d` 3/4 | `daram` / `okal` | – / `l` `d` `r` | `v r` -27,6° / `d o l` +25,4° | P2 `v` +8,6° |  |
| `te` | P3 #22 (181,9°) `tchor` (5 míst) | začátek 1–2 z 5 | 181,9°–196,2° | 3 / 244,8° | `r` 12/3 | `vo` / `sh` | `169v` `t` `r` `170` / `teodar` | `vo` -12,7° / `sh` +12,1° | P1 `v` +7,3° | jiný prstenec, -37,8°, -8 míst řady |
| `ey` | P1 #38 (202,3°) `okeey` (6 míst) | konec 4–5 z 5 | 202,3°–209,3° | 3 / 261,5° | `y` 15/3 | `r` / `daram` | – / `171` `y` | `v r` -6,5° / `d o l` +46,5° | P1 `v` -9,5° | jiný prstenec, +16,8°, +3 míst řady |

### `tar`

| kus | odkud | část | úhel | ¼ / od čáry | řada | před / za | ven / dovnitř | značky před / za | zobáček | vztah k předchozímu |
|---|---|---|---|---|---|---|---|---|---|---|
| `tar` | S (255,0°) `otardaly` | uvnitř 2–3 z 6 | 255,0°–306,0° | 4 / 336,2° | `170` 13/4 | – / – | `o` `v` `oteeody` `x` `s` `l` / – | – / – | P3 `v` +13,5° |  |

### `oteody`

| kus | odkud | část | úhel | ¼ / od čáry | řada | před / za | ven / dovnitř | značky před / za | zobáček | vztah k předchozímu |
|---|---|---|---|---|---|---|---|---|---|---|
| `ot` | P1 #26 (114,1°) `otey` (8 míst) | začátek 1–2 z 4 | 114,1°–119,9° | 2 / 172,7° | `171` 14/2 | `daiir` / `dshdy` | – / `171` `y` | `s y` -15,9° / `a r` +46,4° | P2 `169v` -26,7° |  |
| `eody` | P4 #32 (248,8°) `oteeody` | konec 4–7 z 7 | 248,8°–269,0° | 4 / 314,6° | `169v` 10/4 | `sheky` / `x` | `daiin` `aiin` `otal` / `otardaly` | `o r y t l s d y` -130,5° / `x s l` +23,0° | P2 `169v` +1,7° | jiný prstenec, +141,9°, +30 míst řady |

### `choky`

| kus | odkud | část | úhel | ¼ / od čáry | řada | před / za | ven / dovnitř | značky před / za | zobáček | vztah k předchozímu |
|---|---|---|---|---|---|---|---|---|---|---|
| `eeo` | P3 #7 (8,1°) `okeeod` (6 míst) | uvnitř 3–5 z 6 | 8,1°–20,1° | 1 / 69,8° | `170` 13/1 | `d` / `l` | `r` `170` / `e` `f` | `o d` -11,4° / `l o` +13,6° | P2 `169v` -17,4° |  |
| `ky` | P4 #31 (228,8°) `sheky` (9 míst) | konec 5–6 z 6, položka čtena `seeeky` | 228,8°–243,8° | 4 / 292,1° | `v` 5/4 | `otodal` / `oteeody` | `dal` `172` `daiin` / – | `o r y t l s d y` -107,9° / `x s l` +45,6° | P2 `v` -0,8° | jiný prstenec, -137,8°, -25 míst řady |

### `lshedy`

| kus | odkud | část | úhel | ¼ / od čáry | řada | před / za | ven / dovnitř | značky před / za | zobáček | vztah k předchozímu |
|---|---|---|---|---|---|---|---|---|---|---|
| `l` | P1 #10 (9,4°) `l` (18 míst) | celá | 9,4°–11,1° | 1 / 66,0° | `r` 12/1 | `soefchees` / `m` | – / `r` | `o d` -15,6° / `m` +2,5° | P2 `169v` -13,6° |  |
| `de` | P3 #4 (344,1°) `shes` (25 míst) | začátek 1–2 z 5, položka čtena `deees` | 344,1°–353,1° | 1 / 44,3° | `f` 9/1 | `ofchey` / `o` | `m` `f` / `aiin` `d` | – / `o d` +14,1° | P2 `169v` +8,1° | jiný prstenec, -21,7°, -3 míst řady |
| `eedy` | P1 #27 (123,0°) `dshdy` (3 míst) | konec 3–6 z 6, položka čtena `dseedy` | 123,0°–130,3° | 2 / 182,4° | `e` 16/2 | `otey` / `dkals` | – / `e` `172` | `s y` -25,6° / `a r` +36,8° | P2 `v` +28,4° | jiný prstenec, +138,1°, +24 míst řady |

### `otor`

| kus | odkud | část | úhel | ¼ / od čáry | řada | před / za | ven / dovnitř | značky před / za | zobáček | vztah k předchozímu |
|---|---|---|---|---|---|---|---|---|---|---|
| `ot` | P1 #26 (114,1°) `otey` (8 míst) | začátek 1–2 z 4 | 114,1°–119,9° | 2 / 172,7° | `171` 14/2 | `daiir` / `dshdy` | – / `171` `y` | `s y` -15,9° / `a r` +46,4° | P2 `169v` -26,7° |  |
| `or` | P3 #22 (181,9°) `tchor` (4 míst) | konec 4–5 z 5 | 181,9°–196,2° | 3 / 244,8° | `r` 12/3 | `vo` / `sh` | `169v` `t` `r` `170` / `teodar` | `vo` -12,7° / `sh` +12,1° | P1 `v` +7,3° | jiný prstenec, +72,0°, +15 míst řady |

### `qokchedy`

| kus | odkud | část | úhel | ¼ / od čáry | řada | před / za | ven / dovnitř | značky před / za | zobáček | vztah k předchozímu |
|---|---|---|---|---|---|---|---|---|---|---|
| `qo` | P1 #40 (222,3°) `qokar` | začátek 1–2 z 4 | 222,3°–231,4° | 4 / 282,6° | `d` 3/4 | `daram` / `okal` | – / `l` `d` `r` | `v r` -27,6° / `d o l` +25,4° | P2 `v` +8,6° |  |
| `ke` | P3 #24 (207,2°) `kedar` (20 míst) | začátek 1–2 z 4 | 207,2°–220,3° | 3 / 269,5° | `e` 16/3 | `sh` / `dal` | `y` `e` `172` `o` / `otodal` | `sh` -12,6° / `172` +21,4° | P1 `v` -17,4° | jiný prstenec, -13,1°, -4 míst řady |
| `eedy` | P1 #27 (123,0°) `dshdy` (3 míst) | konec 3–6 z 6, položka čtena `dseedy` | 123,0°–130,3° | 2 / 182,4° | `e` 16/2 | `otey` / `dkals` | – / `e` `172` | `s y` -25,6° / `a r` +36,8° | P2 `v` +28,4° | jiný prstenec, -87,1°, -17 míst řady, stejné místo řady v jiné čtvrtině |

### `tedy`

| kus | odkud | část | úhel | ¼ / od čáry | řada | před / za | ven / dovnitř | značky před / za | zobáček | vztah k předchozímu |
|---|---|---|---|---|---|---|---|---|---|---|
| `te` | P3 #22 (181,9°) `tchor` (5 míst) | začátek 1–2 z 5 | 181,9°–196,2° | 3 / 244,8° | `r` 12/3 | `vo` / `sh` | `169v` `t` `r` `170` / `teodar` | `vo` -12,7° / `sh` +12,1° | P1 `v` +7,3° |  |
| `dy` | P1 #35 (182,7°) `karody` (13 míst) | konec 4–5 z 5 | 182,7°–192,2° | 3 / 243,2° | `t` 11/3 | `dal` / `v` | – / `169v` `t` `r` | `a r` -24,0° / `v r` +11,9° | P2 `169v` -6,7° | jiný prstenec, stejný paprsek, -1,6°, -1 míst řady |

### `chedaiin`

| kus | odkud | část | úhel | ¼ / od čáry | řada | před / za | ven / dovnitř | značky před / za | zobáček | vztah k předchozímu |
|---|---|---|---|---|---|---|---|---|---|---|
| `eeedaiin` | P3 #16 (102,4°) `chedaiin` | celá | 102,4°–120,0° | 2 / 166,9° | `171` 14/2 | `y` / `k` | `170` `171` `y` / `r` `y` `t` | `s y` -13,5° / `k` +15,1° | P2 `169v` -20,9° |  |

### `chos`

| kus | odkud | část | úhel | ¼ / od čáry | řada | před / za | ven / dovnitř | značky před / za | zobáček | vztah k předchozímu |
|---|---|---|---|---|---|---|---|---|---|---|
| `ee` | P1 #46 (258,7°) `shkeal` (83 míst) | začátek 1–2 z 6, položka čtena `eeskeal` | 258,7°–268,1° | 4 / 319,1° | `169v` 10/4 | `l` / `dydas` | – / `169v` `t` | `d o l` -11,1° / `o k` +22,6° | P2 `169v` -2,8° |  |
| `os` | P1 #3 (323,5°) `soeos` (3 míst) | konec 4–5 z 5 | 323,5°–330,8° | 1 / 22,9° | `r` 4/1 | `saly` / `vs` | – / `r` `v` | `v` -18,0° / `vs ar` +12,4° | P2 `v` +2,6° | o +8 položek, +63,7°, +11 míst řady |

### `choty`

| kus | odkud | část | úhel | ¼ / od čáry | řada | před / za | ven / dovnitř | značky před / za | zobáček | vztah k předchozímu |
|---|---|---|---|---|---|---|---|---|---|---|
| `ee` | P1 #46 (258,7°) `shkeal` (83 míst) | začátek 1–2 z 6, položka čtena `eeskeal` | 258,7°–268,1° | 4 / 319,1° | `169v` 10/4 | `l` / `dydas` | – / `169v` `t` | `d o l` -11,1° / `o k` +22,6° | P2 `169v` -2,8° |  |
| `oty` | P1 #29 (143,8°) `oty` | celá | 143,8°–147,7° | 3 / 201,5° | `d` 3/3 | `dkals` / `pchchy` | – / `d` | `s y` -44,7° / `a r` +17,7° | P2 `v` +9,3° | o -17 položek, -117,7°, -24 míst řady |

### `lkeey`

| kus | odkud | část | úhel | ¼ / od čáry | řada | před / za | ven / dovnitř | značky před / za | zobáček | vztah k předchozímu |
|---|---|---|---|---|---|---|---|---|---|---|
| `lk` | P3 #10 (32,1°) `lkeeol` (2 míst) | začátek 1–2 z 6 | 32,1°–45,9° | 1 / 94,7° | `172` 17/1 | `o` / `dkedar` | `e` `172` / `y` `l` `k` | `l o` -11,3° / `yf` +31,9° | P2 `v` +26,2° |  |
| `eey` | P3 #3 (329,3°) `ofchey` (3 míst) | konec 4–6 z 6 | 329,3°–341,9° | 1 / 31,3° | `x` 6/1 | `otey` / `shes` | `v` `x` `k` / `m` `aiin` | – / `o d` +27,1° | P1 `vs` -1,2° | o -7 položek, -63,4°, -11 míst řady |

### `lor`

| kus | odkud | část | úhel | ¼ / od čáry | řada | před / za | ven / dovnitř | značky před / za | zobáček | vztah k předchozímu |
|---|---|---|---|---|---|---|---|---|---|---|
| `l` | P1 #10 (9,4°) `l` (18 míst) | celá | 9,4°–11,1° | 1 / 66,0° | `r` 12/1 | `soefchees` / `m` | – / `r` | `o d` -15,6° / `m` +2,5° | P2 `169v` -13,6° |  |
| `or` | S (224,0°) `ocfhor` (4 míst) | konec 5–6 z 6, položka čtena `ofeeor` | 224,0°–224,0° | 4 / 279,7° | `l` 2/4 | – / – | `otodal` / – | – / – | P2 `v` +11,5° | jiný prstenec, -146,3°, -27 míst řady |

### `olchedy`

| kus | odkud | část | úhel | ¼ / od čáry | řada | před / za | ven / dovnitř | značky před / za | zobáček | vztah k předchozímu |
|---|---|---|---|---|---|---|---|---|---|---|
| `ol` | P1 #19 (61,8°) `ofol` (3 míst) | konec 3–4 z 4 | 61,8°–67,2° | 2 / 120,2° | `v` 5/2 | `sh` / `sar` | – / `r` `v` | `sh` -7,6° / `s y` +36,6° | P2 `v` +0,7° |  |
| `ee` | P3 #16 (102,4°) `chedaiin` (83 míst) | začátek 1–2 z 5 | 102,4°–120,0° | 2 / 166,9° | `171` 14/2 | `y` / `k` | `170` `171` `y` / `r` `y` `t` | `s y` -13,5° / `k` +15,1° | P2 `169v` -20,9° | jiný prstenec, +46,7°, +9 míst řady |
| `edy` | P1 #27 (123,0°) `dshdy` (6 míst) | konec 4–6 z 6, položka čtena `dseedy` | 123,0°–130,3° | 2 / 182,4° | `e` 16/2 | `otey` / `dkals` | – / `e` `172` | `s y` -25,6° / `a r` +36,8° | P2 `v` +28,4° | jiný prstenec, +15,5°, +2 míst řady |

### `ytaiin`

| kus | odkud | část | úhel | ¼ / od čáry | řada | před / za | ven / dovnitř | značky před / za | zobáček | vztah k předchozímu |
|---|---|---|---|---|---|---|---|---|---|---|
| `yt` | P1 #22 (89,5°) `yty` | začátek 1–2 z 3 | 89,5°–94,3° | 2 / 147,7° | `169v` 10/2 | `ddal` / `s` | – / `169v` `t` | `sh` -35,0° / `s y` +9,1° | P2 `169v` -1,6° |  |
| `aiin` | P4 #6 (337,1°) `aiin` (7 míst) | celá | 337,1°–348,4° | 1 / 38,5° | `k` 7/1 | `m` / `d` | `ofchey` `shes` / – | `o v l r m` -27,5° / `d 170 e f s y l k x l r 171` +55,4° | P1 `vs` -8,3° | jiný prstenec, -109,2°, -20 míst řady |

### `chees`

| kus | odkud | část | úhel | ¼ / od čáry | řada | před / za | ven / dovnitř | značky před / za | zobáček | vztah k předchozímu |
|---|---|---|---|---|---|---|---|---|---|---|
| `eeees` | P1 #9 (357,8°) `soefchees` | konec 5–9 z 9 | 357,8°–8,4° | 1 / 58,8° | `t` 11/1 | `d` / `l` | – / `169v` `t` | `o d` -8,4° / `l m` +9,7° | P2 `169v` -6,4° |  |

### `lol`

| kus | odkud | část | úhel | ¼ / od čáry | řada | před / za | ven / dovnitř | značky před / za | zobáček | vztah k předchozímu |
|---|---|---|---|---|---|---|---|---|---|---|
| `l` | P1 #10 (9,4°) `l` (18 míst) | celá | 9,4°–11,1° | 1 / 66,0° | `r` 12/1 | `soefchees` / `m` | – / `r` | `o d` -15,6° / `m` +2,5° | P2 `169v` -13,6° |  |
| `ol` | P3 #10 (32,1°) `lkeeol` (3 míst) | konec 5–6 z 6 | 32,1°–45,9° | 1 / 94,7° | `172` 17/1 | `o` / `dkedar` | `e` `172` / `y` `l` `k` | `l o` -11,3° / `yf` +31,9° | P2 `v` +26,2° | jiný prstenec, +28,7°, +5 míst řady |

### `olkeey`

| kus | odkud | část | úhel | ¼ / od čáry | řada | před / za | ven / dovnitř | značky před / za | zobáček | vztah k předchozímu |
|---|---|---|---|---|---|---|---|---|---|---|
| `ol` | P1 #19 (61,8°) `ofol` (3 míst) | konec 3–4 z 4 | 61,8°–67,2° | 2 / 120,2° | `v` 5/2 | `sh` / `sar` | – / `r` `v` | `sh` -7,6° / `s y` +36,6° | P2 `v` +0,7° |  |
| `keey` | P1 #38 (202,3°) `okeey` | konec 2–5 z 5 | 202,3°–209,3° | 3 / 261,5° | `y` 15/3 | `r` / `daram` | – / `171` `y` | `v r` -6,5° / `d o l` +46,5° | P1 `v` -9,5° | o +19 položek, +141,3°, +27 míst řady |

### `cheos`

| kus | odkud | část | úhel | ¼ / od čáry | řada | před / za | ven / dovnitř | značky před / za | zobáček | vztah k předchozímu |
|---|---|---|---|---|---|---|---|---|---|---|
| `ee` | P1 #46 (258,7°) `shkeal` (83 míst) | začátek 1–2 z 6, položka čtena `eeskeal` | 258,7°–268,1° | 4 / 319,1° | `169v` 10/4 | `l` / `dydas` | – / `169v` `t` | `d o l` -11,1° / `o k` +22,6° | P2 `169v` -2,8° |  |
| `eos` | P1 #3 (323,5°) `soeos` | konec 3–5 z 5 | 323,5°–330,8° | 1 / 22,9° | `r` 4/1 | `saly` / `vs` | – / `r` `v` | `v` -18,0° / `vs ar` +12,4° | P2 `v` +2,6° | o +8 položek, +63,7°, +11 míst řady |

### `kol`

| kus | odkud | část | úhel | ¼ / od čáry | řada | před / za | ven / dovnitř | značky před / za | zobáček | vztah k předchozímu |
|---|---|---|---|---|---|---|---|---|---|---|
| `k` | P1 #49 (284,6°) `k` (42 míst) | celá | 284,6°–287,4° | 4 / 341,7° | `171` 14/4 | `o` / `sher` | – / `171` | `o` -3,7° / – | P3 `v` +8,0° |  |
| `ol` | S (196,0°) `olkeedal` (3 míst) | začátek 1–2 z 7 | 196,0°–226,0° | 3 / 266,7° | `e` 16/3 | – / – | `teodar` `otodal` / – | – / – | P1 `v` -14,7° | jiný prstenec, -75,0°, -15 míst řady |

### `lkeedy`

| kus | odkud | část | úhel | ¼ / od čáry | řada | před / za | ven / dovnitř | značky před / za | zobáček | vztah k předchozímu |
|---|---|---|---|---|---|---|---|---|---|---|
| `lk` | P3 #10 (32,1°) `lkeeol` (2 míst) | začátek 1–2 z 6 | 32,1°–45,9° | 1 / 94,7° | `172` 17/1 | `o` / `dkedar` | `e` `172` / `y` `l` `k` | `l o` -11,3° / `yf` +31,9° | P2 `v` +26,2° |  |
| `eedy` | P1 #27 (123,0°) `dshdy` (3 míst) | konec 3–6 z 6, položka čtena `dseedy` | 123,0°–130,3° | 2 / 182,4° | `e` 16/2 | `otey` / `dkals` | – / `e` `172` | `s y` -25,6° / `a r` +36,8° | P2 `v` +28,4° | jiný prstenec, +87,7°, +16 míst řady |

### `okeody`

| kus | odkud | část | úhel | ¼ / od čáry | řada | před / za | ven / dovnitř | značky před / za | zobáček | vztah k předchozímu |
|---|---|---|---|---|---|---|---|---|---|---|
| `ok` | P1 #6 (343,6°) `okees` (9 míst) | začátek 1–2 z 5 | 343,6°–350,1° | 1 / 42,6° | `m` 8/1 | `ar` / `o` | – / `m` `f` | `vs ar` -7,3° / `o d` +7,8° | P2 `169v` +9,8° |  |
| `eody` | P4 #32 (248,8°) `oteeody` | konec 4–7 z 7 | 248,8°–269,0° | 4 / 314,6° | `169v` 10/4 | `sheky` / `x` | `daiin` `aiin` `otal` / `otardaly` | `o r y t l s d y` -130,5° / `x s l` +23,0° | P2 `169v` +1,7° | jiný prstenec, -87,9°, -15 míst řady |

### `oteol`

| kus | odkud | část | úhel | ¼ / od čáry | řada | před / za | ven / dovnitř | značky před / za | zobáček | vztah k předchozímu |
|---|---|---|---|---|---|---|---|---|---|---|
| `ot` | P1 #26 (114,1°) `otey` (8 míst) | začátek 1–2 z 4 | 114,1°–119,9° | 2 / 172,7° | `171` 14/2 | `daiir` / `dshdy` | – / `171` `y` | `s y` -15,9° / `a r` +46,4° | P2 `169v` -26,7° |  |
| `eol` | P3 #10 (32,1°) `lkeeol` | konec 4–6 z 6 | 32,1°–45,9° | 1 / 94,7° | `172` 17/1 | `o` / `dkedar` | `e` `172` / `y` `l` `k` | `l o` -11,3° / `yf` +31,9° | P2 `v` +26,2° | jiný prstenec, -78,0°, -14 míst řady |

### `sy`

| kus | odkud | část | úhel | ¼ / od čáry | řada | před / za | ven / dovnitř | značky před / za | zobáček | vztah k předchozímu |
|---|---|---|---|---|---|---|---|---|---|---|
| `s` | P1 #23 (96,2°) `s` (49 míst) | celá | 96,2°–98,8° | 2 / 153,2° | `t` 11/2 | `yty` / `y` | – / `t` `r` | `sh` -40,6° / `y` +3,5° | P2 `169v` -7,2° |  |
| `y` | P3 #15 (96,3°) `y` (46 míst) | celá | 96,3°–99,0° | 2 / 153,4° | `t` 11/2 | `s` / `chedaiin` | `t` `r` / `o` | `s` -5,2° / `k` +28,7° | P2 `169v` -7,3° | jiný prstenec, stejný paprsek, +0,1°, +0 míst řady |

### `kchy`

| kus | odkud | část | úhel | ¼ / od čáry | řada | před / za | ven / dovnitř | značky před / za | zobáček | vztah k předchozímu |
|---|---|---|---|---|---|---|---|---|---|---|
| `keey` | P1 #38 (202,3°) `okeey` | konec 2–5 z 5 | 202,3°–209,3° | 3 / 261,5° | `y` 15/3 | `r` / `daram` | – / `171` `y` | `v r` -6,5° / `d o l` +46,5° | P1 `v` -9,5° |  |

### `oiin`

| kus | odkud | část | úhel | ¼ / od čáry | řada | před / za | ven / dovnitř | značky před / za | zobáček | vztah k předchozímu |
|---|---|---|---|---|---|---|---|---|---|---|
| `o` | P1 #7 (351,2°) `o` (58 míst) | celá | 351,2°–352,5° | 1 / 47,6° | `f` 9/1 | `okees` / `d` | – / `f` | `vs ar` -12,3° / `d` +2,8° | P2 `169v` +4,8° |  |
| `i` | není na kole | | | | | | | | | |
| `n` | není na kole | | | | | | | | | |

### `pchedy`

| kus | odkud | část | úhel | ¼ / od čáry | řada | před / za | ven / dovnitř | značky před / za | zobáček | vztah k předchozímu |
|---|---|---|---|---|---|---|---|---|---|---|
| `pe` | P1 #30 (148,3°) `pchchy` | začátek 1–2 z 6 | 148,3°–156,2° | 3 / 208,0° | `r` 4/3 | `oty` / `a` | – / `r` `v` | `s y` -51,2° / `a r` +11,1° | P2 `v` +2,7° |  |
| `eedy` | P1 #27 (123,0°) `dshdy` (3 míst) | konec 3–6 z 6, položka čtena `dseedy` | 123,0°–130,3° | 2 / 182,4° | `e` 16/2 | `otey` / `dkals` | – / `e` `172` | `s y` -25,6° / `a r` +36,8° | P2 `v` +28,4° | o -3 položek, -25,6°, -5 míst řady |

### `ykar`

| kus | odkud | část | úhel | ¼ / od čáry | řada | před / za | ven / dovnitř | značky před / za | zobáček | vztah k předchozímu |
|---|---|---|---|---|---|---|---|---|---|---|
| `y` | P1 #24 (100,2°) `y` (46 míst) | celá | 100,2°–101,9° | 2 / 156,8° | `r` 12/2 | `s` / `daiir` | – / `r` | `s` -3,6° / `a r` +62,4° | P2 `169v` -10,8° |  |
| `kar` | P1 #35 (182,7°) `karody` (2 míst) | začátek 1–2 z 5 | 182,7°–192,2° | 3 / 243,2° | `t` 11/3 | `dal` / `v` | – / `169v` `t` `r` | `a r` -24,0° / `v r` +11,9° | P2 `169v` -6,7° | o +11 položek, +86,4°, +16 míst řady |

### `ckhy`

| kus | odkud | část | úhel | ¼ / od čáry | řada | před / za | ven / dovnitř | značky před / za | zobáček | vztah k předchozímu |
|---|---|---|---|---|---|---|---|---|---|---|
| `eeky` | P4 #31 (228,8°) `sheky` (6 míst) | konec 3–6 z 6, položka čtena `seeeky` | 228,8°–243,8° | 4 / 292,1° | `v` 5/4 | `otodal` / `oteeody` | `dal` `172` `daiin` / – | `o r y t l s d y` -107,9° / `x s l` +45,6° | P2 `v` -0,8° |  |

### `okor`

| kus | odkud | část | úhel | ¼ / od čáry | řada | před / za | ven / dovnitř | značky před / za | zobáček | vztah k předchozímu |
|---|---|---|---|---|---|---|---|---|---|---|
| `ok` | P1 #6 (343,6°) `okees` (9 míst) | začátek 1–2 z 5 | 343,6°–350,1° | 1 / 42,6° | `m` 8/1 | `ar` / `o` | – / `m` `f` | `vs ar` -7,3° / `o d` +7,8° | P2 `169v` +9,8° |  |
| `or` | S (224,0°) `ocfhor` (4 míst) | konec 5–6 z 6, položka čtena `ofeeor` | 224,0°–224,0° | 4 / 279,7° | `l` 2/4 | – / – | `otodal` / – | – / – | P2 `v` +11,5° | jiný prstenec, -122,8°, -23 míst řady |

### `otchedy`

| kus | odkud | část | úhel | ¼ / od čáry | řada | před / za | ven / dovnitř | značky před / za | zobáček | vztah k předchozímu |
|---|---|---|---|---|---|---|---|---|---|---|
| `ote` | P1 #26 (114,1°) `otey` (3 míst) | začátek 1–3 z 4 | 114,1°–119,9° | 2 / 172,7° | `171` 14/2 | `daiir` / `dshdy` | – / `171` `y` | `s y` -15,9° / `a r` +46,4° | P2 `169v` -26,7° |  |
| `eedy` | P1 #27 (123,0°) `dshdy` (3 míst) | konec 3–6 z 6, položka čtena `dseedy` | 123,0°–130,3° | 2 / 182,4° | `e` 16/2 | `otey` / `dkals` | – / `e` `172` | `s y` -25,6° / `a r` +36,8° | P2 `v` +28,4° | sousední položka, +9,7°, +2 míst řady |

### `chedar`

| kus | odkud | část | úhel | ¼ / od čáry | řada | před / za | ven / dovnitř | značky před / za | zobáček | vztah k předchozímu |
|---|---|---|---|---|---|---|---|---|---|---|
| `eee` | P3 #16 (102,4°) `chedaiin` (16 míst) | začátek 1–3 z 5 | 102,4°–120,0° | 2 / 166,9° | `171` 14/2 | `y` / `k` | `170` `171` `y` / `r` `y` `t` | `s y` -13,5° / `k` +15,1° | P2 `169v` -20,9° |  |
| `dar` | P4 #28 (160,6°) `dar` (7 míst) | celá | 160,6°–172,4° | 3 / 222,2° | `k` 7/3 | `y` / `teodar` | `deeodal` / – | `o r y t l s d y` -38,1° / `x s l` +115,5° | P3 `vo` +9,8° | jiný prstenec, +55,3°, +10 míst řady |

### `dshedy`

| kus | odkud | část | úhel | ¼ / od čáry | řada | před / za | ven / dovnitř | značky před / za | zobáček | vztah k předchozímu |
|---|---|---|---|---|---|---|---|---|---|---|
| `dde` | P1 #27 (123,0°) `dshdy` | začátek 1–3 z 6, položka čtena `ddeedy` | 123,0°–130,3° | 2 / 182,4° | `e` 16/2 | `otey` / `dkals` | – / `e` `172` | `s y` -25,6° / `a r` +36,8° | P2 `v` +28,4° |  |
| `eedy` | P1 #27 (123,0°) `dshdy` (3 míst) | konec 3–6 z 6, položka čtena `dseedy` | 123,0°–130,3° | 2 / 182,4° | `e` 16/2 | `otey` / `dkals` | – / `e` `172` | `s y` -25,6° / `a r` +36,8° | P2 `v` +28,4° | stejná položka |

### `lkain`

| kus | odkud | část | úhel | ¼ / od čáry | řada | před / za | ven / dovnitř | značky před / za | zobáček | vztah k předchozímu |
|---|---|---|---|---|---|---|---|---|---|---|
| `lk` | P3 #10 (32,1°) `lkeeol` (2 míst) | začátek 1–2 z 6 | 32,1°–45,9° | 1 / 94,7° | `172` 17/1 | `o` / `dkedar` | `e` `172` / `y` `l` `k` | `l o` -11,3° / `yf` +31,9° | P2 `v` +26,2° |  |
| `ain` | není na kole | | | | | | | | | |

### `olkain`

| kus | odkud | část | úhel | ¼ / od čáry | řada | před / za | ven / dovnitř | značky před / za | zobáček | vztah k předchozímu |
|---|---|---|---|---|---|---|---|---|---|---|
| `olk` | S (196,0°) `olkeedal` | začátek 1–3 z 7 | 196,0°–226,0° | 3 / 266,7° | `e` 16/3 | – / – | `teodar` `otodal` / – | – / – | P1 `v` -14,7° |  |
| `ain` | není na kole | | | | | | | | | |

### `oraiin`

| kus | odkud | část | úhel | ¼ / od čáry | řada | před / za | ven / dovnitř | značky před / za | zobáček | vztah k předchozímu |
|---|---|---|---|---|---|---|---|---|---|---|
| `or` | P3 #22 (181,9°) `tchor` (4 míst) | konec 4–5 z 5 | 181,9°–196,2° | 3 / 244,8° | `r` 12/3 | `vo` / `sh` | `169v` `t` `r` `170` / `teodar` | `vo` -12,7° / `sh` +12,1° | P1 `v` +7,3° |  |
| `aiin` | P3 #28 (256,1°) `aiin` (7 míst) | celá | 256,1°–264,7° | 4 / 316,1° | `169v` 10/4 | `daiin` / `otal` | `p` `169v` `t` / `oteeody` | `172` -25,2° / `v` +33,6° | P2 `169v` +0,2° | o +6 položek, +71,3°, +15 míst řady |

### `shar`

| kus | odkud | část | úhel | ¼ / od čáry | řada | před / za | ven / dovnitř | značky před / za | zobáček | vztah k předchozímu |
|---|---|---|---|---|---|---|---|---|---|---|
| `dee` | P1 #27 (123,0°) `dshdy` (14 míst) | začátek 1–3 z 6, položka čtena `deesdy` | 123,0°–130,3° | 2 / 182,4° | `e` 16/2 | `otey` / `dkals` | – / `e` `172` | `s y` -25,6° / `a r` +36,8° | P2 `v` +28,4° |  |
| `ar` | P4 #19 (85,9°) `ar` (20 míst) | celá | 85,9°–93,3° | 2 / 145,3° | `169v` 10/2 | `171` / `o` | `aros` `s` / – | `d 170 e f s y l k x l r 171` -51,4° / `o r y t l s d y` +38,8° | P2 `169v` +0,7° | jiný prstenec, -37,0°, -6 míst řady |

### `sheky`

| kus | odkud | část | úhel | ¼ / od čáry | řada | před / za | ven / dovnitř | značky před / za | zobáček | vztah k předchozímu |
|---|---|---|---|---|---|---|---|---|---|---|
| `deeeky` | P4 #31 (228,8°) `sheky` | celá, položka čtena `deeeky` | 228,8°–243,8° | 4 / 292,1° | `v` 5/4 | `otodal` / `oteeody` | `dal` `172` `daiin` / – | `o r y t l s d y` -107,9° / `x s l` +45,6° | P2 `v` -0,8° |  |

### `tchedy`

| kus | odkud | část | úhel | ¼ / od čáry | řada | před / za | ven / dovnitř | značky před / za | zobáček | vztah k předchozímu |
|---|---|---|---|---|---|---|---|---|---|---|
| `te` | P3 #22 (181,9°) `tchor` (5 míst) | začátek 1–2 z 5 | 181,9°–196,2° | 3 / 244,8° | `r` 12/3 | `vo` / `sh` | `169v` `t` `r` `170` / `teodar` | `vo` -12,7° / `sh` +12,1° | P1 `v` +7,3° |  |
| `eedy` | P1 #27 (123,0°) `dshdy` (3 míst) | konec 3–6 z 6, položka čtena `dseedy` | 123,0°–130,3° | 2 / 182,4° | `e` 16/2 | `otey` / `dkals` | – / `e` `172` | `s y` -25,6° / `a r` +36,8° | P2 `v` +28,4° | jiný prstenec, -62,4°, -13 míst řady |

### `okam`

| kus | odkud | část | úhel | ¼ / od čáry | řada | před / za | ven / dovnitř | značky před / za | zobáček | vztah k předchozímu |
|---|---|---|---|---|---|---|---|---|---|---|
| `ok` | P1 #6 (343,6°) `okees` (9 míst) | začátek 1–2 z 5 | 343,6°–350,1° | 1 / 42,6° | `m` 8/1 | `ar` / `o` | – / `m` `f` | `vs ar` -7,3° / `o d` +7,8° | P2 `169v` +9,8° |  |
| `am` | P1 #17 (43,8°) `rkedam` (3 míst) | konec 5 z 5 | 43,8°–52,5° | 2 / 103,8° | `o` 1/2 | `o` / `sh` | – / `o` `l` | `f o` -7,0° / `sh` +8,8° | P2 `v` +17,1° | o +11 položek, +61,3°, +10 míst řady |

### `os`

| kus | odkud | část | úhel | ¼ / od čáry | řada | před / za | ven / dovnitř | značky před / za | zobáček | vztah k předchozímu |
|---|---|---|---|---|---|---|---|---|---|---|
| `os` | P1 #3 (323,5°) `soeos` (3 míst) | konec 4–5 z 5 | 323,5°–330,8° | 1 / 22,9° | `r` 4/1 | `saly` / `vs` | – / `r` `v` | `v` -18,0° / `vs ar` +12,4° | P2 `v` +2,6° |  |

### `otchdy`

| kus | odkud | část | úhel | ¼ / od čáry | řada | před / za | ven / dovnitř | značky před / za | zobáček | vztah k předchozímu |
|---|---|---|---|---|---|---|---|---|---|---|
| `ot` | P1 #26 (114,1°) `otey` (8 míst) | začátek 1–2 z 4 | 114,1°–119,9° | 2 / 172,7° | `171` 14/2 | `daiir` / `dshdy` | – / `171` `y` | `s y` -15,9° / `a r` +46,4° | P2 `169v` -26,7° |  |
| `eedy` | P1 #27 (123,0°) `dshdy` (3 míst) | konec 3–6 z 6, položka čtena `dseedy` | 123,0°–130,3° | 2 / 182,4° | `e` 16/2 | `otey` / `dkals` | – / `e` `172` | `s y` -25,6° / `a r` +36,8° | P2 `v` +28,4° | sousední položka, +9,7°, +2 míst řady |

### `otchey`

| kus | odkud | část | úhel | ¼ / od čáry | řada | před / za | ven / dovnitř | značky před / za | zobáček | vztah k předchozímu |
|---|---|---|---|---|---|---|---|---|---|---|
| `ot` | P1 #26 (114,1°) `otey` (8 míst) | začátek 1–2 z 4 | 114,1°–119,9° | 2 / 172,7° | `171` 14/2 | `daiir` / `dshdy` | – / `171` `y` | `s y` -15,9° / `a r` +46,4° | P2 `169v` -26,7° |  |
| `eeey` | P1 #30 (148,3°) `pchchy` (2 míst) | konec 3–6 z 6 | 148,3°–156,2° | 3 / 208,0° | `r` 4/3 | `oty` / `a` | – / `r` `v` | `s y` -51,2° / `a r` +11,1° | P2 `v` +2,7° | o +4 položek, +35,3°, +7 míst řady |

### `qokeody`

| kus | odkud | část | úhel | ¼ / od čáry | řada | před / za | ven / dovnitř | značky před / za | zobáček | vztah k předchozímu |
|---|---|---|---|---|---|---|---|---|---|---|
| `qok` | P1 #40 (222,3°) `qokar` | začátek 1–3 z 4 | 222,3°–231,4° | 4 / 282,6° | `d` 3/4 | `daram` / `okal` | – / `l` `d` `r` | `v r` -27,6° / `d o l` +25,4° | P2 `v` +8,6° |  |
| `eody` | P4 #32 (248,8°) `oteeody` | konec 4–7 z 7 | 248,8°–269,0° | 4 / 314,6° | `169v` 10/4 | `sheky` / `x` | `daiin` `aiin` `otal` / `otardaly` | `o r y t l s d y` -130,5° / `x s l` +23,0° | P2 `169v` +1,7° | jiný prstenec, +32,0°, +7 míst řady |

### `sheckhy`

| kus | odkud | část | úhel | ¼ / od čáry | řada | před / za | ven / dovnitř | značky před / za | zobáček | vztah k předchozímu |
|---|---|---|---|---|---|---|---|---|---|---|
| `ee` | P1 #46 (258,7°) `shkeal` (83 míst) | začátek 1–2 z 6, položka čtena `eeskeal` | 258,7°–268,1° | 4 / 319,1° | `169v` 10/4 | `l` / `dydas` | – / `169v` `t` | `d o l` -11,1° / `o k` +22,6° | P2 `169v` -2,8° |  |
| `deeeky` | P4 #31 (228,8°) `sheky` | celá, položka čtena `deeeky` | 228,8°–243,8° | 4 / 292,1° | `v` 5/4 | `otodal` / `oteeody` | `dal` `172` `daiin` / – | `o r y t l s d y` -107,9° / `x s l` +45,6° | P2 `v` -0,8° | jiný prstenec, -27,1°, -5 míst řady |

### `okchey`

| kus | odkud | část | úhel | ¼ / od čáry | řada | před / za | ven / dovnitř | značky před / za | zobáček | vztah k předchozímu |
|---|---|---|---|---|---|---|---|---|---|---|
| `ok` | P1 #6 (343,6°) `okees` (9 míst) | začátek 1–2 z 5 | 343,6°–350,1° | 1 / 42,6° | `m` 8/1 | `ar` / `o` | – / `m` `f` | `vs ar` -7,3° / `o d` +7,8° | P2 `169v` +9,8° |  |
| `eeey` | P3 #3 (329,3°) `ofchey` (2 míst) | konec 3–6 z 6 | 329,3°–341,9° | 1 / 31,3° | `x` 6/1 | `otey` / `shes` | `v` `x` `k` / `m` `aiin` | – / `o d` +27,1° | P1 `vs` -1,2° | jiný prstenec, -11,2°, -2 míst řady |

### `qokor`

| kus | odkud | část | úhel | ¼ / od čáry | řada | před / za | ven / dovnitř | značky před / za | zobáček | vztah k předchozímu |
|---|---|---|---|---|---|---|---|---|---|---|
| `qok` | P1 #40 (222,3°) `qokar` | začátek 1–3 z 4 | 222,3°–231,4° | 4 / 282,6° | `d` 3/4 | `daram` / `okal` | – / `l` `d` `r` | `v r` -27,6° / `d o l` +25,4° | P2 `v` +8,6° |  |
| `or` | S (224,0°) `ocfhor` (4 míst) | konec 5–6 z 6, položka čtena `ofeeor` | 224,0°–224,0° | 4 / 279,7° | `l` 2/4 | – / – | `otodal` / – | – / – | P2 `v` +11,5° | jiný prstenec, stejný paprsek, -2,9°, -1 míst řady |

### `shcthy`

| kus | odkud | část | úhel | ¼ / od čáry | řada | před / za | ven / dovnitř | značky před / za | zobáček | vztah k předchozímu |
|---|---|---|---|---|---|---|---|---|---|---|
| `de` | P1 #14 (30,2°) `defo` (25 míst) | začátek 1–2 z 4 | 30,2°–35,1° | 1 / 88,4° | `e` 16/1 | `okey` / `f` | – / `y` `e` | `l m` -19,9° / `f o` +8,4° | P2 `v` +32,5° |  |
| `eeety` | P3 #18 (130,9°) `chety` | celá | 130,9°–141,6° | 3 / 192,0° | `o` 1/3 | `k` / `x` | `172` `o` `l` / `s` | `k` -10,0° / `x` +12,4° | P2 `v` +18,8° | jiný prstenec, +103,6°, +19 míst řady |

### `ykeedy`

| kus | odkud | část | úhel | ¼ / od čáry | řada | před / za | ven / dovnitř | značky před / za | zobáček | vztah k předchozímu |
|---|---|---|---|---|---|---|---|---|---|---|
| `y` | P1 #24 (100,2°) `y` (46 míst) | celá | 100,2°–101,9° | 2 / 156,8° | `r` 12/2 | `s` / `daiir` | – / `r` | `s` -3,6° / `a r` +62,4° | P2 `169v` -10,8° |  |
| `ke` | P3 #24 (207,2°) `kedar` (20 míst) | začátek 1–2 z 4 | 207,2°–220,3° | 3 / 269,5° | `e` 16/3 | `sh` / `dal` | `y` `e` `172` `o` / `otodal` | `sh` -12,6° / `172` +21,4° | P1 `v` -17,4° | jiný prstenec, +112,7°, +21 míst řady |
| `edy` | P1 #27 (123,0°) `dshdy` (6 míst) | konec 4–6 z 6, položka čtena `dseedy` | 123,0°–130,3° | 2 / 182,4° | `e` 16/2 | `otey` / `dkals` | – / `e` `172` | `s y` -25,6° / `a r` +36,8° | P2 `v` +28,4° | jiný prstenec, -87,1°, -17 míst řady, stejné místo řady v jiné čtvrtině |

### `chckhey`

| kus | odkud | část | úhel | ¼ / od čáry | řada | před / za | ven / dovnitř | značky před / za | zobáček | vztah k předchozímu |
|---|---|---|---|---|---|---|---|---|---|---|
| `eee` | P3 #16 (102,4°) `chedaiin` (16 míst) | začátek 1–3 z 5 | 102,4°–120,0° | 2 / 166,9° | `171` 14/2 | `y` / `k` | `170` `171` `y` / `r` `y` `t` | `s y` -13,5° / `k` +15,1° | P2 `169v` -20,9° |  |
| `keey` | P1 #38 (202,3°) `okeey` | konec 2–5 z 5 | 202,3°–209,3° | 3 / 261,5° | `y` 15/3 | `r` / `daram` | – / `171` `y` | `v r` -6,5° / `d o l` +46,5° | P1 `v` -9,5° | jiný prstenec, +94,6°, +18 míst řady |

### `daly`

| kus | odkud | část | úhel | ¼ / od čáry | řada | před / za | ven / dovnitř | značky před / za | zobáček | vztah k předchozímu |
|---|---|---|---|---|---|---|---|---|---|---|
| `daly` | S (255,0°) `otardaly` | konec 4–6 z 6 | 255,0°–306,0° | 4 / 336,2° | `170` 13/4 | – / – | `o` `v` `oteeody` `x` `s` `l` / – | – / – | P3 `v` +13,5° |  |

### `ky`

| kus | odkud | část | úhel | ¼ / od čáry | řada | před / za | ven / dovnitř | značky před / za | zobáček | vztah k předchozímu |
|---|---|---|---|---|---|---|---|---|---|---|
| `ky` | P4 #31 (228,8°) `sheky` (9 míst) | konec 5–6 z 6, položka čtena `seeeky` | 228,8°–243,8° | 4 / 292,1° | `v` 5/4 | `otodal` / `oteeody` | `dal` `172` `daiin` / – | `o r y t l s d y` -107,9° / `x s l` +45,6° | P2 `v` -0,8° |  |

### `okchy`

| kus | odkud | část | úhel | ¼ / od čáry | řada | před / za | ven / dovnitř | značky před / za | zobáček | vztah k předchozímu |
|---|---|---|---|---|---|---|---|---|---|---|
| `okeey` | P1 #38 (202,3°) `okeey` | celá | 202,3°–209,3° | 3 / 261,5° | `y` 15/3 | `r` / `daram` | – / `171` `y` | `v r` -6,5° / `d o l` +46,5° | P1 `v` -9,5° |  |

### `olkaiin`

| kus | odkud | část | úhel | ¼ / od čáry | řada | před / za | ven / dovnitř | značky před / za | zobáček | vztah k předchozímu |
|---|---|---|---|---|---|---|---|---|---|---|
| `olk` | S (196,0°) `olkeedal` | začátek 1–3 z 7 | 196,0°–226,0° | 3 / 266,7° | `e` 16/3 | – / – | `teodar` `otodal` / – | – / – | P1 `v` -14,7° |  |
| `aiin` | P3 #28 (256,1°) `aiin` (7 míst) | celá | 256,1°–264,7° | 4 / 316,1° | `169v` 10/4 | `daiin` / `otal` | `p` `169v` `t` / `oteeody` | `172` -25,2° / `v` +33,6° | P2 `169v` +0,2° | jiný prstenec, +49,4°, +11 míst řady |

### `qopchedy`

| kus | odkud | část | úhel | ¼ / od čáry | řada | před / za | ven / dovnitř | značky před / za | zobáček | vztah k předchozímu |
|---|---|---|---|---|---|---|---|---|---|---|
| `qo` | P1 #40 (222,3°) `qokar` | začátek 1–2 z 4 | 222,3°–231,4° | 4 / 282,6° | `d` 3/4 | `daram` / `okal` | – / `l` `d` `r` | `v r` -27,6° / `d o l` +25,4° | P2 `v` +8,6° |  |
| `pe` | P1 #30 (148,3°) `pchchy` | začátek 1–2 z 6 | 148,3°–156,2° | 3 / 208,0° | `r` 4/3 | `oty` / `a` | – / `r` `v` | `s y` -51,2° / `a r` +11,1° | P2 `v` +2,7° | o -10 položek, -74,6°, -16 míst řady |
| `eedy` | P1 #27 (123,0°) `dshdy` (3 míst) | konec 3–6 z 6, položka čtena `dseedy` | 123,0°–130,3° | 2 / 182,4° | `e` 16/2 | `otey` / `dkals` | – / `e` `172` | `s y` -25,6° / `a r` +36,8° | P2 `v` +28,4° | o -3 položek, -25,6°, -5 míst řady |

### `yteey`

| kus | odkud | část | úhel | ¼ / od čáry | řada | před / za | ven / dovnitř | značky před / za | zobáček | vztah k předchozímu |
|---|---|---|---|---|---|---|---|---|---|---|
| `yt` | P1 #22 (89,5°) `yty` | začátek 1–2 z 3 | 89,5°–94,3° | 2 / 147,7° | `169v` 10/2 | `ddal` / `s` | – / `169v` `t` | `sh` -35,0° / `s y` +9,1° | P2 `169v` -1,6° |  |
| `eey` | P1 #30 (148,3°) `pchchy` (3 míst) | konec 4–6 z 6 | 148,3°–156,2° | 3 / 208,0° | `r` 4/3 | `oty` / `a` | – / `r` `v` | `s y` -51,2° / `a r` +11,1° | P2 `v` +2,7° | o +8 položek, +60,4°, +11 míst řady |

### `cheal`

| kus | odkud | část | úhel | ¼ / od čáry | řada | před / za | ven / dovnitř | značky před / za | zobáček | vztah k předchozímu |
|---|---|---|---|---|---|---|---|---|---|---|
| `ee` | P1 #46 (258,7°) `shkeal` (83 míst) | začátek 1–2 z 6, položka čtena `eeskeal` | 258,7°–268,1° | 4 / 319,1° | `169v` 10/4 | `l` / `dydas` | – / `169v` `t` | `d o l` -11,1° / `o k` +22,6° | P2 `169v` -2,8° |  |
| `eal` | P1 #46 (258,7°) `shkeal` (9 míst) | konec 5–6 z 6, položka čtena `seekeal` | 258,7°–268,1° | 4 / 319,1° | `169v` 10/4 | `l` / `dydas` | – / `169v` `t` | `d o l` -11,1° / `o k` +22,6° | P2 `169v` -2,8° | stejná položka |

### `checthy`

| kus | odkud | část | úhel | ¼ / od čáry | řada | před / za | ven / dovnitř | značky před / za | zobáček | vztah k předchozímu |
|---|---|---|---|---|---|---|---|---|---|---|
| `ee` | P1 #46 (258,7°) `shkeal` (83 míst) | začátek 1–2 z 6, položka čtena `eeskeal` | 258,7°–268,1° | 4 / 319,1° | `169v` 10/4 | `l` / `dydas` | – / `169v` `t` | `d o l` -11,1° / `o k` +22,6° | P2 `169v` -2,8° |  |
| `eeety` | P3 #18 (130,9°) `chety` | celá | 130,9°–141,6° | 3 / 192,0° | `o` 1/3 | `k` / `x` | `172` `o` `l` / `s` | `k` -10,0° / `x` +12,4° | P2 `v` +18,8° | jiný prstenec, -127,1°, -26 míst řady |

### `chl`

| kus | odkud | část | úhel | ¼ / od čáry | řada | před / za | ven / dovnitř | značky před / za | zobáček | vztah k předchozímu |
|---|---|---|---|---|---|---|---|---|---|---|
| `eel` | S (135,0°) `okeely` | uvnitř 3–5 z 6 | 135,0°–135,0° | 3 / 190,7° | `o` 1/3 | – / – | – / – | – / – | P2 `v` +20,0° |  |

