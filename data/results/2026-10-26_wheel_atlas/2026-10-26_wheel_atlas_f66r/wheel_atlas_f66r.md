# Atlas kola: f66r v čtení RemoteFoxe

Každé slovo složené z kusů kola f57v, od nejmenšího počtu kusů. Kus je celá položka prstence, její začátek nebo konec, kus uvnitř položky, nebo jeden znak (značka nebo znak řady sedmnácti). Žádná statistika, žádná nula: atlas na čtení. Skript `scripts/analysis/kolo/wheel_atlas.py`, plný výpis `data/results/2026-10-26_wheel_atlas/wheel_atlas_run.txt` (až pět rozkladů na slovo a jejich počet), pro program `data/wheel_atlas_paths.jsonl`.

Text: `remotefox/cteni/f66r.txt` (čtení RemoteFoxe ze skenu, ne ZL), sloupec slov, 32 řádků textu a popisek pod kresbou; sloupec 34 samostatných znaků vynechaný (každý je jeden znak kola). Jeho alternativy (`{r|s}`, `{o|a}` …) jsou varianty slova; dvě slova přes nejistou mezeru (`,`) jsou zkoušená i spojená.

Abeceda kola podle kanonu, čtení po výskytu: `ch` = `ee`, lavice s vysokým znakem `kee` / `eke` / `eek`, `sh` = lavice se `s`, `r` nebo `d` (9 čtení), rodina `a` jeden znak (`aiin`, `ar`, `al` …), `k` ≠ `t`, `f` ≠ `p`, `r` ≠ `s`. Slovo bere čtení, které kolo složí nejmíň kusy; které to bylo, je v poznámce. Kusy jen dopředu; pozpátku a `r`/`s` prohozené zvlášť v poznámce, když dají míň kusů.

## Souhrn

- **Celou položkou kola** (20): `saly`, `saiin`, `shddy`, `okal`, `dar`, `qokar`, `sheky`, `okeey`, `daiin`, `daiir`, `y`, `l`, `dal`, `shes`, `dairal`, `okees`, `ar`, `otey`, `aiin`, `chety`
- **Jedním kusem položky (začátek, konec nebo vnitřek)** (20): `shdy`, `chdy`, `dair`, `das`, `shky`, `chees`, `cheky`, `daly`, `ol`, `chky`, `sh`, `shy`, `okar`, `aly`, `al`, `dair`, `kal`, `chody`, `chey`, `chty`
- **Z půlek a celých položek, bez jednotlivých písmen** (141): `qokal`, `oteedy`, `opchedy`, `chefchy`, `cholpchd`, `okedals`, `shekey`, `qokeedar`, `okedy`, `qokeedy`, `qokshd`, `cthdy`, `qokees`, `cheeo`, `okchody`, `chekeey`, `chedy`, `chckhy`, `qotedy`, `qotedal`, `chcpheor`, `qotey`, `kolar`, `qokeeody`, `qokeody`, `choekeey`, `okeody`, `chekeody`, `qokeey`, `dyky`, `chctho`, `dsheol`, `okaiin`, `sheodaiin`, `tocpheey`, `kaody`, `qokshy`, `qopaiin`, `okyd`, `dsholdaiir`, `dalky`, `qoky`, `choty`, `qocheky`, `shcthy`, `shedy`, `chetar`, `sheod`, `chckhey`, `shor`, `sheodal`, `sholdy`, `qokchedy`, `qopchy`, `qoty`, `chedaiir`, `kardy`, `qokchey`, `dalshedy`, `lkarol`, `cheeky`, `pchof`, `sholfosdaiin`, `qotar`, `otalor`, `ofaram`, `dalcheeeky`, `sheol`, `dairody`, `chekchy`, `shed`, `sheor`, `cheal`, `kcheody`, `fchdar`, `cheor`, `cheoraly`, `shckheody`, `qokor`, `psheody`, `cfhol`, `shofol`, `qokaldy`, `ytarody`, `cheody`, `dairaly`, `tosheo`, `kcheeky`, `todeeey`, `keody`, `shol`, `kedy`, `cheol`, `sheody`, `chcthedy`, `kechody`, `sshedy`, `sheocthy`, `chokeey`, `chekey`, `ysheeod`, `qoteeod`, `chckhedy`, `shey`, `dcheol`, `cheo`, `ydaiin`, `otchedy`, `oteochey`, `qokydaiin`, `tcheo`, `oteody`, `olar`, `shecthy`, `qocthedy`, `qokedy`, `qokaly`, `qotal`, `otchdy`, `qokey`, `olkeol`, `cheoky`, `sheeol`, `cheedy`, `shekol`, `dalol`, `oteey`, `okalchedy`, `pchedy`, `qotchedy`, `cphedy`, `qoteoly`, `sheedy`, `lkeol`, `qokol`, `dkar`, `lkeedy`, `shekaly`, `shckhar`, `otcheo`, `otcheodaiin`
- **Kusy i jednotlivá písmena** (66): `rary`, `sals`, `qor`, `dary`, `ykeol`, `salf`, `fary`, `qotesy`, `ykaly`, `doly`, `qolsa`, `raral`, `pdaiin`, `chap`, `ypches`, `ykshedy`, `chady`, `ykady`, `kodary`, `ykeeody`, `rotaiin`, `dol`, `shekair`, `ykol`, `dalal`, `shokaiir`, `dard`, `qokaiir`, `axor`, `akar`, `akarsh`, `fchedys`, `odair`, `ykesho`, `lor`, `dorshedy`, `chxar`, `sairol`, `dolarshydor`, `oky`, `oly`, `shekeefy`, `olld`, `lshedy`, `qotol`, `qotolqoky`, `dor`, `tolchedy`, `lsheody`, `otam`, `lpchees`, `lpcheesol`, `alkey`, `ltsholy`, `rol`, `lchey`, `ykchdy`, `ldy`, `lchedy`, `lodaiin`, `ldaiin`, `kody`, `raiin`, `ykees`, `ykeeschem`, `chem`
- **Jen z jednotlivých písmen** (5): `sair`, `yko`, `ry`, `raiir`, `ld`
- **Pozpátku míň kusů** (25): `ykeol`, `ykaly`, `doly`, `qolsa`, `chefchy`, `ykshedy`, `chady`, `chcpheor`, `ykady`, `ykeeody`, `yko`, `ykol`, `shed`, `ykesho`, `dorshedy`, `olld`, `ld`, `lshedy`, `ysheeod`, `tolchedy`, `ykchdy`, `lchedy`, `lodaiin`, `ykees`, `ykeeschem`
- **S `r`/`s` prohozeným míň kusů** (3): `rary`, `sholfosdaiin`, `raiin`

**Položky, které se opakují napříč slovy** (kusy aspoň o dvou jednotkách v prvním rozkladu každého slova; kolik slov položku bere a která):

- P1 #27 (123,0°) `dshdy`: 44 slov: `oteedy`, `opchedy`, `shddy`, `okedy`, `qokeedy`, `qokshd`, `ykshedy`, `cthdy`, `chedy`, `shdy`, `chdy`, `dyky`, `dsheol`, `qokshy`, `shedy`, `shokaiir`, `qokchedy`, `dalshedy`, `sh`, `shy`, `sholfosdaiin`, `fchedys`, `dorshedy`, `shofol`, `chcthedy` … (+19)
- P1 #40 (222,3°) `qokar`: 40 slov: `qor`, `qotesy`, `qokal`, `qolsa`, `qokeedar`, `qokeedy`, `qokshd`, `qokees`, `qotedy`, `qotedal`, `qotey`, `qokeeody`, `qokeody`, `qokar`, `qokeey`, `qokshy`, `qopaiin`, `qoky`, `qocheky`, `qokchedy`, `qopchy`, `qoty`, `qokchey`, `qokaiir`, `qotar` … (+15)
- P4 #31 (228,8°) `sheky`: 29 slov: `ypches`, `cholpchd`, `qokeedar`, `chckhy`, `sheky`, `chekeody`, `dyky`, `dalky`, `shky`, `qoky`, `shekair`, `qocheky`, `cheky`, `cheeky`, `chky`, `dalcheeeky`, `dorshedy`, `shckheody`, `tosheo`, `oky`, `kcheeky`, `shekeefy`, `qotolqoky`, `chckhedy`, `qokydaiin` … (+4)
- P1 #46 (258,7°) `shkeal`: 23 slov: `qotesy`, `chap`, `chefchy`, `chady`, `cheeo`, `chedy`, `chckhy`, `choekeey`, `choty`, `cheeky`, `cheal`, `chxar`, `cheor`, `cheoraly`, `cfhol`, `cheody`, `cheol`, `sshedy`, `chokeey`, `ysheeod`, `cheo`, `cheoky`, `cheedy`
- P4 #32 (248,8°) `oteeody`: 22 slov: `cheeo`, `okchody`, `qokeeody`, `qokeody`, `ykeeody`, `okeody`, `chekeody`, `kaody`, `dairody`, `kcheody`, `shckheody`, `psheody`, `cheody`, `sheody`, `chody`, `kechody`, `qoteeod`, `cheo`, `lsheody`, `oteody`, `cheoky`, `kody`
- P3 #10 (32,1°) `lkeeol`: 18 slov: `cholpchd`, `dsheol`, `dol`, `dsholdaiir`, `sholdy`, `lkarol`, `sholfosdaiin`, `sheol`, `dolarshydor`, `shol`, `cheol`, `dcheol`, `tolchedy`, `lpcheesol`, `olkeol`, `sheeol`, `lkeol`, `lkeedy`
- P1 #14 (30,2°) `defo`: 15 slov: `sheodaiin`, `shcthy`, `shedy`, `sheod`, `shor`, `sheodal`, `sholdy`, `sholfosdaiin`, `sheol`, `shed`, `sheor`, `shol`, `sheody`, `shey`, `dcheol`
- P1 #30 (148,3°) `pchchy`: 15 slov: `ypches`, `cholpchd`, `chcpheor`, `tocpheey`, `qopchy`, `qokchey`, `pchof`, `psheody`, `todeeey`, `chey`, `lpchees`, `lpcheesol`, `oteey`, `pchedy`, `cphedy`
- S (224,0°) `ocfhor`: 15 slov: `chefchy`, `choekeey`, `pchof`, `otalor`, `lor`, `dorshedy`, `cheor`, `cheoraly`, `qokor`, `dolarshydor`, `tosheo`, `shekeefy`, `sheocthy`, `dor`, `oteochey`
- P3 #24 (207,2°) `kedar`: 12 slov: `ykeol`, `ykshedy`, `ykeeody`, `kaody`, `qokchedy`, `ykesho`, `kcheody`, `kcheeky`, `keody`, `kedy`, `kechody`, `ykchdy`
- P3 #22 (181,9°) `tchor`: 11 slov: `cthdy`, `qotedy`, `qotedal`, `chcpheor`, `shor`, `axor`, `sheor`, `tcheo`, `ltsholy`, `qocthedy`, `qotchedy`
- P1 #26 (114,1°) `otey`: 10 slov: `oteedy`, `otchedy`, `oteochey`, `otam`, `oteody`, `otey`, `otchdy`, `oteey`, `otcheo`, `otcheodaiin`
- P1 #6 (343,6°) `okees`: 10 slov: `okedals`, `okedy`, `qokees`, `okchody`, `okeody`, `okaiin`, `okyd`, `okees`, `ykees`, `ykeeschem`
- P3 #16 (102,4°) `chedaiin`: 10 slov: `chekeey`, `chcpheor`, `chctho`, `chckhey`, `chedaiir`, `chekchy`, `dolarshydor`, `chekey`, `ykeeschem`, `chem`
- P1 #35 (182,7°) `karody`: 9 slov: `chady`, `qotedy`, `ykady`, `kardy`, `akar`, `akarsh`, `ytarody`, `keody`, `kedy`
- P1 #38 (202,3°) `okeey`: 9 slov: `chefchy`, `chekeey`, `choekeey`, `qokeey`, `okeey`, `chckhey`, `chekchy`, `chokeey`, `oteochey`
- P3 #18 (130,9°) `chety`: 9 slov: `opchedy`, `shcthy`, `chetar`, `dalcheeeky`, `chcthedy`, `sheocthy`, `shecthy`, `chety`, `chty`
- S (196,0°) `olkeedal`: 9 slov: `ykeol`, `sairol`, `qotol`, `qotolqoky`, `rol`, `olkeol`, `shekol`, `dalol`, `qokol`
- P1 #19 (61,8°) `ofol`: 8 slov: `ykol`, `lkarol`, `ol`, `ofaram`, `cfhol`, `shofol`, `olld`, `olar`
- P1 #34 (176,6°) `dal`: 7 slov: `qotedal`, `dalky`, `dalal`, `dalshedy`, `dalcheeeky`, `dal`, `dalol`
- P3 #4 (344,1°) `shes`: 7 slov: `okedals`, `shed`, `shes`, `lshedy`, `tolchedy`, `lsheody`, `lchedy`
- P3 #20 (154,3°) `deeodal`: 6 slov: `sheodal`, `dalshedy`, `akarsh`, `ykesho`, `psheody`, `otcheo`
- P1 #2 (311,6°) `saly`: 5 slov: `saly`, `salf`, `ykaly`, `aly`, `dairaly`
- P1 #41 (233,3°) `okal`: 5 slov: `qokal`, `okal`, `kolar`, `kal`, `okalchedy`
- P1 #47 (269,9°) `dydas`: 5 slov: `das`, `okyd`, `dolarshydor`, `ysheeod`, `ydaiin`
- P1 #9 (357,8°) `soefchees`: 5 slov: `chees`, `fchedys`, `fchdar`, `lpchees`, `lpcheesol`
- P3 #7 (8,1°) `okeeod`: 5 slov: `sheodaiin`, `sheod`, `ysheeod`, `lodaiin`, `otcheodaiin`
- P4 #28 (160,6°) `dar`: 5 slov: `dary`, `qokeedar`, `dar`, `dard`, `fchdar`
- S (255,0°) `otardaly`: 5 slov: `daly`, `qotar`, `cheoraly`, `qokaly`, `shekaly`
- V (317,0°) `dairal`: 5 slov: `dair`, `odair`, `dairody`, `dairaly`, `dairal`
- P1 #13 (21,8°) `okey`: 4 slov: `shekey`, `chekey`, `alkey`, `qokey`
- S (135,0°) `okeely`: 4 slov: `doly`, `shokaiir`, `oly`, `ltsholy`
- P1 #25 (104,5°) `daiir`: 3 slov: `dsholdaiir`, `chedaiir`, `daiir`
- P1 #28 (133,3°) `dkals`: 3 slov: `sals`, `okedals`, `dkar`
- P1 #29 (143,8°) `oty`: 3 slov: `rotaiin`, `choty`, `qoty`
- P1 #50 (289,0°) `sher`: 3 slov: `shekey`, `sheocthy`, `shckhar`
- P4 #29 (175,2°) `teodar`: 3 slov: `kodary`, `chctho`, `qoteoly`
- P4 #30 (202,7°) `otodal`: 3 slov: `tocpheey`, `tosheo`, `todeeey`
- S (334,0°) `arkaldy`: 3 slov: `sholdy`, `qokaldy`, `ldy`
- P1 #33 (166,1°) `opaiin`: 2 slov: `opchedy`, `qopaiin`
- P3 #1 (305,6°) `daiin`: 2 slov: `daiin`, `ldaiin`
- P3 #27 (242,2°) `daiin`: 2 slov: `pdaiin`, `qokydaiin`
- P3 #29 (267,7°) `otal`: 2 slov: `otalor`, `qotal`
- P3 #3 (329,3°) `ofchey`: 2 slov: `shey`, `lchey`

## Slova

Kus ← prstenec #položka (úhel) `text položky` [která část]. P1 až P4 = prstence zvenku dovnitř (P2 = řada sedmnácti), S = nápis středu, V = `dairal` vně kola. Rozklad v tabulce je první z rozkladů s nejmenším počtem kusů (pořadí: míň jednotlivých písmen, víc celých položek, víc kusů od kraje položky).

| slovo | kusů | rozklad | poznámka |
|---|---|---|---|
| `rary` | 3 | `r` ← P1 #32 (162,7°) `r` [celá] + `ar` ← P4 #19 (85,9°) `ar` [celá] + `y` ← P3 #15 (96,3°) `y` [celá] | sloupec slov, pod ním znaky `y o`; 1×; rozkladů s nejmenším počtem kusů: 1; bez písmen nejde; s `r`↔`s`: 2 kusů (`sar` ← P1 #20 (69,5°) `sar` [celá] + `y` ← P3 #15 (96,3°) `y` [celá]) |
| `sals` | 2 | `s` ← P1 #23 (96,2°) `s` [celá] + `als` ← P1 #28 (133,3°) `dkals` [konec 3–4 z 4] | sloupec slov, pod ním znaky `s sh`; 1×; rozkladů s nejmenším počtem kusů: 2; bez písmen nejde |
| `qor` | 2 | `qo` ← P1 #40 (222,3°) `qokar` [začátek 1–2 z 4] + `r` ← P2 #55 (229,9°, řada 4/4) `r` [celá] | sloupec slov, pod ním znaky `y d o`; 1×; rozkladů s nejmenším počtem kusů: 2; bez písmen nejde |
| `dary` | 2 | `dar` ← P4 #28 (160,6°) `dar` [celá] + `y` ← P4 #27 (151,9°) `y` [celá] | sloupec slov, pod ním znaky `f 169`; 2×; rozkladů s nejmenším počtem kusů: 1; bez písmen nejde |
| `ykeol` | 3 | `y` ← P1 #24 (100,2°) `y` [celá] + `ke` ← P3 #24 (207,2°) `kedar` [začátek 1–2 z 4] + `ol` ← S (196,0°) `olkeedal` [začátek 1–2 z 7] | sloupec slov, pod ním znaky `x air`; 1×; rozkladů s nejmenším počtem kusů: 2; bez písmen nejde; pozpátku: 2 kusů (`yk` ← P4 #31 (228,8°) `sheky` [pozpátku, konec 5–6 z 6, položka čtena `seeeky`] + `eol` ← P3 #10 (32,1°) `lkeeol` [konec 4–6 z 6]) |
| `saly` | 1 | `saly` ← P1 #2 (311,6°) `saly` [celá] | sloupec slov, pod ním znaky `d sh`; 1×; rozkladů s nejmenším počtem kusů: 1 |
| `salf` | 2 | `sal` ← P1 #2 (311,6°) `saly` [začátek 1–2 z 3] + `f` ← P2 #9 (348,0°, řada 9/1) `f` [celá] | sloupec slov, pod ním znaky `y f`; 1×; rozkladů s nejmenším počtem kusů: 1; bez písmen nejde |
| `fary` | 3 | `f` ← P1 #15 (37,0°) `f` [celá] + `ar` ← P4 #19 (85,9°) `ar` [celá] + `y` ← P3 #15 (96,3°) `y` [celá] | sloupec slov, pod ním znaky `f y o`; 1×; rozkladů s nejmenším počtem kusů: 1; bez písmen nejde |
| `qotesy` | 4 | `qo` ← P1 #40 (222,3°) `qokar` [začátek 1–2 z 4] + `t` ← P2 #62 (264,4°, řada 11/4) `t` [celá] + `es` ← P1 #46 (258,7°) `shkeal` [začátek 1–2 z 6, položka čtena `esekeal`] + `y` ← P2 #66 (289,9°, řada 15/4) `y` [celá] | sloupec slov, pod ním znaky `d s`; 1×; rozkladů s nejmenším počtem kusů: 4; bez písmen nejde |
| `ykaly` | 3 | `y` ← P1 #24 (100,2°) `y` [celá] + `k` ← P2 #24 (74,8°, řada 7/2) `k` [celá] + `aly` ← P1 #2 (311,6°) `saly` [konec 2–3 z 3] | sloupec slov, pod ním znaky `f e 172`; 1×; rozkladů s nejmenším počtem kusů: 2; bez písmen nejde; pozpátku: 2 kusů (`yk` ← P4 #31 (228,8°) `sheky` [pozpátku, konec 5–6 z 6, položka čtena `seeeky`] + `aly` ← S (255,0°) `otardaly` [konec 5–6 z 6]) |
| `doly` | 3 | `d` ← P1 #8 (353,9°) `d` [celá] + `o` ← P3 #5 (355,6°) `o` [celá] + `ly` ← S (135,0°) `okeely` [konec 5–6 z 6] | sloupec slov, pod ním znaky `x t o`; 1×; rozkladů s nejmenším počtem kusů: 2; bez písmen nejde; pozpátku: 2 kusů (`do` ← P3 #7 (8,1°) `okeeod` [pozpátku, konec 5–6 z 6] + `ly` ← S (135,0°) `okeely` [konec 5–6 z 6]) |
| `saiin` | 1 | `saiin` ← P1 #51 (297,6°) `saiin` [celá] | sloupec slov, pod ním znaky `195 l`; 1×; rozkladů s nejmenším počtem kusů: 1 |
| `qokal` | 2 | `qo` ← P1 #40 (222,3°) `qokar` [začátek 1–2 z 4] + `kal` ← P1 #41 (233,3°) `okal` [konec 2–3 z 3] | sloupec slov, pod ním znaky `r t`; 3×; rozkladů s nejmenším počtem kusů: 3 |
| `qolsa` | 4 | `qo` ← P1 #40 (222,3°) `qokar` [začátek 1–2 z 4] + `l` ← P2 #53 (222,3°, řada 2/4) `l` [celá] + `s` ← P4 #34 (280,1°) `s` [celá] + `a` ← P1 #31 (158,6°) `a` [celá] | sloupec slov, pod ním znaky `o x`; 1×; rozkladů s nejmenším počtem kusů: 2; bez písmen nejde; pozpátku: 3 kusů (`qo` ← P1 #40 (222,3°) `qokar` [začátek 1–2 z 4] + `l` ← P2 #53 (222,3°, řada 2/4) `l` [celá] + `sa` ← P1 #47 (269,9°) `dydas` [pozpátku, konec 4–5 z 5]) |
| `raral` | 2 | `r` ← P1 #32 (162,7°) `r` [celá] + `aral` ← S (57,0°) `aralarar` [začátek 1–2 z 4] | sloupec slov, pod ním znaky `p d`; 1×; rozkladů s nejmenším počtem kusů: 1; bez písmen nejde |
| `pdaiin` | 2 | `p` ← P2 #43 (172,7°, řada 9/3) `p` [celá] + `daiin` ← P3 #27 (242,2°) `daiin` [celá] | 1×; rozkladů s nejmenším počtem kusů: 1; bez písmen nejde |
| `oteedy` | 2 | `ot` ← P1 #26 (114,1°) `otey` [začátek 1–2 z 4] + `eedy` ← P1 #27 (123,0°) `dshdy` [konec 3–6 z 6, položka čtena `dseedy`] | 2×; rozkladů s nejmenším počtem kusů: 3 |
| `opchedy` | 3 | `op` ← P1 #33 (166,1°) `opaiin` [začátek 1–2 z 3] + `ee` ← P3 #18 (130,9°) `chety` [začátek 1–2 z 5] + `edy` ← P1 #27 (123,0°) `dshdy` [konec 4–6 z 6, položka čtena `dseedy`] | zapsáno `op{ee}edy`; 1×; rozkladů s nejmenším počtem kusů: 7 |
| `chap` | 3 | `ee` ← P1 #46 (258,7°) `shkeal` [začátek 1–2 z 6, položka čtena `eeskeal`] + `a` ← P1 #31 (158,6°) `a` [celá] + `p` ← P2 #43 (172,7°, řada 9/3) `p` [celá] | zapsáno `{ee}ap`; 1×; rozkladů s nejmenším počtem kusů: 1; bez písmen nejde |
| `chefchy` | 3 | `ee` ← P1 #46 (258,7°) `shkeal` [začátek 1–2 z 6, položka čtena `eeskeal`] + `ef` ← S (224,0°) `ocfhor` [uvnitř 2–3 z 6, položka čtena `oefeor`] + `eey` ← P1 #38 (202,3°) `okeey` [konec 3–5 z 5] | zapsáno `{ee}ef{ee}y`; 1×; rozkladů s nejmenším počtem kusů: 7; pozpátku: 2 kusů (`eeef` ← P1 #9 (357,8°) `soefchees` [pozpátku, uvnitř 4–7 z 9] + `eey` ← P3 #3 (329,3°) `ofchey` [konec 4–6 z 6]) |
| `shddy` | 1 | `deeddy` ← P1 #27 (123,0°) `dshdy` [celá, položka čtena `deeddy`] | zapsáno `{e[s|r|d]e}ddy`; 1×; čtení `sh→dee`; rozkladů s nejmenším počtem kusů: 1 |
| `ypches` | 3 | `y` ← P1 #24 (100,2°) `y` [celá] + `pe` ← P1 #30 (148,3°) `pchchy` [začátek 1–2 z 6] + `ees` ← P4 #31 (228,8°) `sheky` [začátek 1–3 z 6, položka čtena `eeseky`] | zapsáno `yp{ee}es`; 1×; rozkladů s nejmenším počtem kusů: 4; bez písmen nejde |
| `cholpchd` | 3 | `eeol` ← P3 #10 (32,1°) `lkeeol` [konec 3–6 z 6] + `pe` ← P1 #30 (148,3°) `pchchy` [začátek 1–2 z 6] + `ed` ← P4 #31 (228,8°) `sheky` [začátek 1–2 z 6, položka čtena `edeeky`] | zapsáno `{ee}olp{ee}d`; 1×; rozkladů s nejmenším počtem kusů: 3 |
| `okedals` | 3 | `ok` ← P1 #6 (343,6°) `okees` [začátek 1–2 z 5] + `ed` ← P3 #4 (344,1°) `shes` [začátek 1–2 z 5, položka čtena `edees`] + `als` ← P1 #28 (133,3°) `dkals` [konec 3–4 z 4] | 1×; rozkladů s nejmenším počtem kusů: 5 |
| `sair` | 2 | `s` ← P1 #23 (96,2°) `s` [celá] + `air` ← S (124,0°) `oparairdly` [uvnitř 4 z 7] | 2×; rozkladů s nejmenším počtem kusů: 1; bez písmen nejde |
| `shekey` | 2 | `deee` ← P1 #50 (289,0°) `sher` [začátek 1–4 z 5, položka čtena `deeer`] + `key` ← P1 #13 (21,8°) `okey` [konec 2–4 z 4] | zapsáno `{e[s|r|d]e}ekey`; 1×; čtení `sh→dee`; rozkladů s nejmenším počtem kusů: 18 |
| `qokeedar` | 3 | `qok` ← P1 #40 (222,3°) `qokar` [začátek 1–3 z 4] + `ee` ← P4 #31 (228,8°) `sheky` [začátek 1–2 z 6, položka čtena `eeseky`] + `dar` ← P4 #28 (160,6°) `dar` [celá] | 1×; rozkladů s nejmenším počtem kusů: 8 |
| `okal` | 1 | `okal` ← P1 #41 (233,3°) `okal` [celá] | 1×; rozkladů s nejmenším počtem kusů: 1 |
| `okedy` | 2 | `ok` ← P1 #6 (343,6°) `okees` [začátek 1–2 z 5] + `edy` ← P1 #27 (123,0°) `dshdy` [konec 4–6 z 6, položka čtena `dseedy`] | 4×; rozkladů s nejmenším počtem kusů: 2 |
| `qokeedy` | 2 | `qok` ← P1 #40 (222,3°) `qokar` [začátek 1–3 z 4] + `eedy` ← P1 #27 (123,0°) `dshdy` [konec 3–6 z 6, položka čtena `dseedy`] | 1×; rozkladů s nejmenším počtem kusů: 1 |
| `qokshd` | 2 | `qok` ← P1 #40 (222,3°) `qokar` [začátek 1–3 z 4] + `deed` ← P1 #27 (123,0°) `dshdy` [začátek 1–4 z 6, položka čtena `deeddy`] | zapsáno `qok{e[s|r|d]e}d`; 1×; čtení `sh→dee`; rozkladů s nejmenším počtem kusů: 9 |
| `ykshedy` | 3 | `y` ← P1 #24 (100,2°) `y` [celá] + `ke` ← P3 #24 (207,2°) `kedar` [začátek 1–2 z 4] + `deedy` ← P1 #27 (123,0°) `dshdy` [konec 2–6 z 6, položka čtena `ddeedy`] | zapsáno `yk{e[s|r|d]e}edy`; 1×; čtení `sh→ede`; rozkladů s nejmenším počtem kusů: 12; bez písmen nejde; pozpátku: 2 kusů (`ykedee` ← P4 #31 (228,8°) `sheky` [pozpátku, celá, položka čtena `eedeky`] + `dy` ← P4 #32 (248,8°) `oteeody` [konec 6–7 z 7]) |
| `chady` | 3 | `ee` ← P1 #46 (258,7°) `shkeal` [začátek 1–2 z 6, položka čtena `eeskeal`] + `a` ← P1 #31 (158,6°) `a` [celá] + `dy` ← P1 #35 (182,7°) `karody` [konec 4–5 z 5] | zapsáno `{ee}ady`; 1×; rozkladů s nejmenším počtem kusů: 1; bez písmen nejde; pozpátku: 2 kusů (`ee` ← P1 #46 (258,7°) `shkeal` [začátek 1–2 z 6, položka čtena `eeskeal`] + `ady` ← P1 #47 (269,9°) `dydas` [pozpátku, uvnitř 2–4 z 5]) |
| `cthdy` | 2 | `te` ← P3 #22 (181,9°) `tchor` [začátek 1–2 z 5] + `edy` ← P1 #27 (123,0°) `dshdy` [konec 4–6 z 6, položka čtena `dseedy`] | zapsáno `{tee|ete|eet}dy`; 1×; čtení `cth→tee`; rozkladů s nejmenším počtem kusů: 5 |
| `qokees` | 2 | `qo` ← P1 #40 (222,3°) `qokar` [začátek 1–2 z 4] + `kees` ← P1 #6 (343,6°) `okees` [konec 2–5 z 5] | 1×; rozkladů s nejmenším počtem kusů: 3 |
| `cheeo` | 2 | `ee` ← P1 #46 (258,7°) `shkeal` [začátek 1–2 z 6, položka čtena `eeskeal`] + `eeo` ← P4 #32 (248,8°) `oteeody` [uvnitř 3–5 z 7] | zapsáno `{ee}eeo`; 1×; rozkladů s nejmenším počtem kusů: 3 |
| `okchody` | 2 | `ok` ← P1 #6 (343,6°) `okees` [začátek 1–2 z 5] + `eeody` ← P4 #32 (248,8°) `oteeody` [konec 3–7 z 7] | zapsáno `ok{ee}ody`; 1×; rozkladů s nejmenším počtem kusů: 5 |
| `chekeey` | 2 | `eee` ← P3 #16 (102,4°) `chedaiin` [začátek 1–3 z 5] + `keey` ← P1 #38 (202,3°) `okeey` [konec 2–5 z 5] | zapsáno `{ee}ekeey`; 1×; rozkladů s nejmenším počtem kusů: 2 |
| `chedy` | 2 | `ee` ← P1 #46 (258,7°) `shkeal` [začátek 1–2 z 6, položka čtena `eeskeal`] + `edy` ← P1 #27 (123,0°) `dshdy` [konec 4–6 z 6, položka čtena `dseedy`] | zapsáno `{ee}edy`; 4×; rozkladů s nejmenším počtem kusů: 4 |
| `chckhy` | 2 | `ee` ← P1 #46 (258,7°) `shkeal` [začátek 1–2 z 6, položka čtena `eeskeal`] + `eeky` ← P4 #31 (228,8°) `sheky` [konec 3–6 z 6, položka čtena `seeeky`] | zapsáno `{ee}{kee|eke|eek}y`; 1×; čtení `ckh→eek`; rozkladů s nejmenším počtem kusů: 9 |
| `shdy` | 1 | `deedy` ← P1 #27 (123,0°) `dshdy` [konec 2–6 z 6, položka čtena `ddeedy`] | zapsáno `{e[s|r|d]e}dy`; 2×; čtení `sh→dee`; rozkladů s nejmenším počtem kusů: 9 |
| `qotedy` | 3 | `qo` ← P1 #40 (222,3°) `qokar` [začátek 1–2 z 4] + `te` ← P3 #22 (181,9°) `tchor` [začátek 1–2 z 5] + `dy` ← P1 #35 (182,7°) `karody` [konec 4–5 z 5] | 1×; rozkladů s nejmenším počtem kusů: 4 |
| `chdy` | 1 | `eedy` ← P1 #27 (123,0°) `dshdy` [konec 3–6 z 6, položka čtena `dseedy`] | zapsáno `{ee}dy`; 3×; rozkladů s nejmenším počtem kusů: 1 |
| `qotedal` | 3 | `qo` ← P1 #40 (222,3°) `qokar` [začátek 1–2 z 4] + `te` ← P3 #22 (181,9°) `tchor` [začátek 1–2 z 5] + `dal` ← P1 #34 (176,6°) `dal` [celá] | 1×; rozkladů s nejmenším počtem kusů: 4 |
| `chcpheor` | 3 | `eee` ← P3 #16 (102,4°) `chedaiin` [začátek 1–3 z 5] + `pe` ← P1 #30 (148,3°) `pchchy` [začátek 1–2 z 6] + `eor` ← P3 #22 (181,9°) `tchor` [konec 3–5 z 5] | zapsáno `{ee}{pee|epe|eep}eor`; 1×; čtení `cph→epe`; rozkladů s nejmenším počtem kusů: 8; pozpátku: 2 kusů (`eeeep` ← P1 #30 (148,3°) `pchchy` [pozpátku, začátek 1–5 z 6] + `eor` ← P3 #22 (181,9°) `tchor` [konec 3–5 z 5]) |
| `ykady` | 4 | `y` ← P1 #24 (100,2°) `y` [celá] + `k` ← P2 #24 (74,8°, řada 7/2) `k` [celá] + `a` ← P1 #31 (158,6°) `a` [celá] + `dy` ← P1 #35 (182,7°) `karody` [konec 4–5 z 5] | 1×; rozkladů s nejmenším počtem kusů: 1; bez písmen nejde; pozpátku: 2 kusů (`yk` ← P4 #31 (228,8°) `sheky` [pozpátku, konec 5–6 z 6, položka čtena `seeeky`] + `ady` ← P1 #47 (269,9°) `dydas` [pozpátku, uvnitř 2–4 z 5]) |
| `dar` | 1 | `dar` ← P4 #28 (160,6°) `dar` [celá] | 3×; rozkladů s nejmenším počtem kusů: 1 |
| `qotey` | 2 | `qo` ← P1 #40 (222,3°) `qokar` [začátek 1–2 z 4] + `tey` ← P3 #2 (316,6°) `otey` [konec 2–4 z 4] | 1×; rozkladů s nejmenším počtem kusů: 2 |
| `kolar` | 2 | `kal` ← P1 #41 (233,3°) `okal` [konec 2–3 z 3] + `ar` ← P4 #19 (85,9°) `ar` [celá] | zapsáno `k{o|a}lar`; 1×; varianta `kalar`; rozkladů s nejmenším počtem kusů: 2 |
| `qokeeody` | 2 | `qok` ← P1 #40 (222,3°) `qokar` [začátek 1–3 z 4] + `eeody` ← P4 #32 (248,8°) `oteeody` [konec 3–7 z 7] | 2×; rozkladů s nejmenším počtem kusů: 1 |
| `qokeody` | 2 | `qok` ← P1 #40 (222,3°) `qokar` [začátek 1–3 z 4] + `eody` ← P4 #32 (248,8°) `oteeody` [konec 4–7 z 7] | 4×; rozkladů s nejmenším počtem kusů: 1 |
| `qokar` | 1 | `qokar` ← P1 #40 (222,3°) `qokar` [celá] | 1×; rozkladů s nejmenším počtem kusů: 1 |
| `sheky` | 1 | `deeeky` ← P4 #31 (228,8°) `sheky` [celá, položka čtena `deeeky`] | zapsáno `{e[s|r|d]e}eky`; 1×; čtení `sh→dee`; rozkladů s nejmenším počtem kusů: 9 |
| `kodary` | 3 | `k` ← P1 #49 (284,6°) `k` [celá] + `odar` ← P4 #29 (175,2°) `teodar` [konec 3–5 z 5] + `y` ← P2 #49 (206,2°, řada 15/3) `y` [celá] | 1×; rozkladů s nejmenším počtem kusů: 1; bez písmen nejde |
| `ykeeody` | 3 | `y` ← P1 #24 (100,2°) `y` [celá] + `ke` ← P3 #24 (207,2°) `kedar` [začátek 1–2 z 4] + `eody` ← P4 #32 (248,8°) `oteeody` [konec 4–7 z 7] | 2×; rozkladů s nejmenším počtem kusů: 5; bez písmen nejde; pozpátku: 2 kusů (`yk` ← P4 #31 (228,8°) `sheky` [pozpátku, konec 5–6 z 6, položka čtena `seeeky`] + `eeody` ← P4 #32 (248,8°) `oteeody` [konec 3–7 z 7]) |
| `choekeey` | 3 | `ee` ← P1 #46 (258,7°) `shkeal` [začátek 1–2 z 6, položka čtena `eeskeal`] + `oe` ← S (224,0°) `ocfhor` [začátek 1–2 z 6, položka čtena `oefeor`] + `keey` ← P1 #38 (202,3°) `okeey` [konec 2–5 z 5] | zapsáno `{ee}oekeey`; 1×; rozkladů s nejmenším počtem kusů: 4 |
| `okeody` | 2 | `ok` ← P1 #6 (343,6°) `okees` [začátek 1–2 z 5] + `eody` ← P4 #32 (248,8°) `oteeody` [konec 4–7 z 7] | 2×; rozkladů s nejmenším počtem kusů: 2 |
| `chekeody` | 2 | `eeek` ← P4 #31 (228,8°) `sheky` [uvnitř 2–5 z 6, položka čtena `seeeky`] + `eody` ← P4 #32 (248,8°) `oteeody` [konec 4–7 z 7] | zapsáno `{ee}ekeody`; 1×; rozkladů s nejmenším počtem kusů: 1 |
| `qokeey` | 2 | `qo` ← P1 #40 (222,3°) `qokar` [začátek 1–2 z 4] + `keey` ← P1 #38 (202,3°) `okeey` [konec 2–5 z 5] | 1×; rozkladů s nejmenším počtem kusů: 3 |
| `dyky` | 2 | `dy` ← P1 #27 (123,0°) `dshdy` [konec 5–6 z 6, položka čtena `dseedy`] + `ky` ← P4 #31 (228,8°) `sheky` [konec 5–6 z 6, položka čtena `seeeky`] | 1×; rozkladů s nejmenším počtem kusů: 1 |
| `chctho` | 2 | `eee` ← P3 #16 (102,4°) `chedaiin` [začátek 1–3 z 5] + `teo` ← P4 #29 (175,2°) `teodar` [začátek 1–3 z 5] | zapsáno `{ee}{tee|ete|eet}o`; 1×; čtení `cth→ete`; rozkladů s nejmenším počtem kusů: 5 |
| `rotaiin` | 3 | `r` ← P1 #32 (162,7°) `r` [celá] + `ot` ← P1 #29 (143,8°) `oty` [začátek 1–2 z 3] + `aiin` ← P3 #28 (256,1°) `aiin` [celá] | 1×; rozkladů s nejmenším počtem kusů: 1; bez písmen nejde |
| `dsheol` | 2 | `dde` ← P1 #27 (123,0°) `dshdy` [začátek 1–3 z 6, položka čtena `ddeedy`] + `eeol` ← P3 #10 (32,1°) `lkeeol` [konec 3–6 z 6] | zapsáno `d{e[s|r|d]e}eol`; 1×; čtení `sh→dee`; rozkladů s nejmenším počtem kusů: 15 |
| `okaiin` | 2 | `ok` ← P1 #6 (343,6°) `okees` [začátek 1–2 z 5] + `aiin` ← P4 #6 (337,1°) `aiin` [celá] | 1×; rozkladů s nejmenším počtem kusů: 1 |
| `sheodaiin` | 3 | `de` ← P1 #14 (30,2°) `defo` [začátek 1–2 z 4] + `eeod` ← P3 #7 (8,1°) `okeeod` [konec 3–6 z 6] + `aiin` ← P4 #6 (337,1°) `aiin` [celá] | zapsáno `{e[s|r|d]e}eodaiin`; 1×; čtení `sh→dee`; rozkladů s nejmenším počtem kusů: 50 |
| `tocpheey` | 2 | `to` ← P4 #30 (202,7°) `otodal` [uvnitř 2–3 z 5] + `peeeey` ← P1 #30 (148,3°) `pchchy` [celá] | zapsáno `to{pee|epe|eep}eey`; 1×; čtení `cph→pee`; rozkladů s nejmenším počtem kusů: 1 |
| `dol` | 2 | `d` ← P1 #8 (353,9°) `d` [celá] + `ol` ← P3 #10 (32,1°) `lkeeol` [konec 5–6 z 6] | 2×; rozkladů s nejmenším počtem kusů: 1; bez písmen nejde |
| `kaody` | 2 | `ke` ← P3 #24 (207,2°) `kedar` [začátek 1–2 z 4] + `eody` ← P4 #32 (248,8°) `oteeody` [konec 4–7 z 7] | zapsáno `k{a|{ee}}ody`; 1×; varianta `kchody`; rozkladů s nejmenším počtem kusů: 5 |
| `qokshy` | 2 | `qok` ← P1 #40 (222,3°) `qokar` [začátek 1–3 z 4] + `eedy` ← P1 #27 (123,0°) `dshdy` [konec 3–6 z 6, položka čtena `dseedy`] | zapsáno `qok{e[s|r|d]e}y`; 1×; čtení `sh→eed`; rozkladů s nejmenším počtem kusů: 1 |
| `qopaiin` | 2 | `qo` ← P1 #40 (222,3°) `qokar` [začátek 1–2 z 4] + `paiin` ← P1 #33 (166,1°) `opaiin` [konec 2–3 z 3] | 1×; rozkladů s nejmenším počtem kusů: 2 |
| `dair` | 1 | `dair` ← V (317,0°) `dairal` [začátek 1–2 z 3] | 1×; rozkladů s nejmenším počtem kusů: 1 |
| `yko` | 3 | `y` ← P1 #24 (100,2°) `y` [celá] + `k` ← P2 #24 (74,8°, řada 7/2) `k` [celá] + `o` ← P4 #20 (97,6°) `o` [celá] | 1×; rozkladů s nejmenším počtem kusů: 1; bez písmen nejde; pozpátku: 2 kusů (`y` ← P1 #24 (100,2°) `y` [celá] + `ko` ← S (135,0°) `okeely` [pozpátku, začátek 1–2 z 6]) |
| `das` | 1 | `das` ← P1 #47 (269,9°) `dydas` [konec 3–5 z 5] | 1×; rozkladů s nejmenším počtem kusů: 1 |
| `okyd` | 2 | `ok` ← P1 #6 (343,6°) `okees` [začátek 1–2 z 5] + `yd` ← P1 #47 (269,9°) `dydas` [uvnitř 2–3 z 5] | 1×; rozkladů s nejmenším počtem kusů: 1 |
| `dsholdaiir` | 3 | `dd` ← P1 #21 (78,2°) `ddal` [začátek 1–2 z 3] + `eeol` ← P3 #10 (32,1°) `lkeeol` [konec 3–6 z 6] + `daiir` ← P1 #25 (104,5°) `daiir` [celá] | zapsáno `d{e[s|r|d]e}oldaii{r|n}`; 1×; čtení `sh→dee`; rozkladů s nejmenším počtem kusů: 36 |
| `dalky` | 2 | `dal` ← P1 #34 (176,6°) `dal` [celá] + `ky` ← P4 #31 (228,8°) `sheky` [konec 5–6 z 6, položka čtena `seeeky`] | 1×; rozkladů s nejmenším počtem kusů: 1 |
| `shky` | 1 | `deeky` ← P4 #31 (228,8°) `sheky` [konec 2–6 z 6, položka čtena `edeeky`] | zapsáno `{e[s|r|d]e}ky`; 1×; čtení `sh→dee`; rozkladů s nejmenším počtem kusů: 6 |
| `qoky` | 2 | `qo` ← P1 #40 (222,3°) `qokar` [začátek 1–2 z 4] + `ky` ← P4 #31 (228,8°) `sheky` [konec 5–6 z 6, položka čtena `seeeky`] | 5×; rozkladů s nejmenším počtem kusů: 2 |
| `shekair` | 2 | `deeek` ← P4 #31 (228,8°) `sheky` [začátek 1–5 z 6, položka čtena `deeeky`] + `air` ← V (317,0°) `dairal` [uvnitř 2 z 3] | zapsáno `{e[s|r|d]e}ekair`; 1×; čtení `sh→dee`; rozkladů s nejmenším počtem kusů: 9; bez písmen nejde |
| `choty` | 2 | `ee` ← P1 #46 (258,7°) `shkeal` [začátek 1–2 z 6, položka čtena `eeskeal`] + `oty` ← P1 #29 (143,8°) `oty` [celá] | zapsáno `{ee}oty`; 1×; rozkladů s nejmenším počtem kusů: 2 |
| `okeey` | 1 | `okeey` ← P1 #38 (202,3°) `okeey` [celá] | zapsáno `ok{ee|{ee}}y`; 1×; rozkladů s nejmenším počtem kusů: 1 |
| `ykol` | 3 | `y` ← P1 #24 (100,2°) `y` [celá] + `k` ← P2 #24 (74,8°, řada 7/2) `k` [celá] + `ol` ← P1 #19 (61,8°) `ofol` [konec 3–4 z 4] | 1×; rozkladů s nejmenším počtem kusů: 1; bez písmen nejde; pozpátku: 2 kusů (`yk` ← P4 #31 (228,8°) `sheky` [pozpátku, konec 5–6 z 6, položka čtena `seeeky`] + `ol` ← S (196,0°) `olkeedal` [začátek 1–2 z 7]) |
| `qocheky` | 2 | `qo` ← P1 #40 (222,3°) `qokar` [začátek 1–2 z 4] + `eeeky` ← P4 #31 (228,8°) `sheky` [konec 2–6 z 6, položka čtena `seeeky`] | zapsáno `qo{ee}eky`; 1×; rozkladů s nejmenším počtem kusů: 1 |
| `shcthy` | 2 | `de` ← P1 #14 (30,2°) `defo` [začátek 1–2 z 4] + `eeety` ← P3 #18 (130,9°) `chety` [celá] | zapsáno `{e[s|r|d]e}{tee|ete|eet}y`; 3×; čtení `sh→dee`, `cth→eet`; rozkladů s nejmenším počtem kusů: 33 |
| `dalal` | 2 | `dal` ← P1 #34 (176,6°) `dal` [celá] + `al` ← P1 #34 (176,6°) `dal` [konec 2 z 2] | 1×; rozkladů s nejmenším počtem kusů: 1; bez písmen nejde |
| `shedy` | 2 | `de` ← P1 #14 (30,2°) `defo` [začátek 1–2 z 4] + `eedy` ← P1 #27 (123,0°) `dshdy` [konec 3–6 z 6, položka čtena `dseedy`] | zapsáno `{e[s|r|d]e}edy`; 7×; čtení `sh→dee`; rozkladů s nejmenším počtem kusů: 33 |
| `chetar` | 2 | `eeet` ← P3 #18 (130,9°) `chety` [začátek 1–4 z 5] + `ar` ← P4 #19 (85,9°) `ar` [celá] | zapsáno `{ee}eta{r|s}`; 1×; rozkladů s nejmenším počtem kusů: 3 |
| `sheod` | 2 | `de` ← P1 #14 (30,2°) `defo` [začátek 1–2 z 4] + `eeod` ← P3 #7 (8,1°) `okeeod` [konec 3–6 z 6] | zapsáno `{e[s|r|d]e}eod`; 1×; čtení `sh→dee`; rozkladů s nejmenším počtem kusů: 25 |
| `shokaiir` | 3 | `dee` ← P1 #27 (123,0°) `dshdy` [začátek 1–3 z 6, položka čtena `deesdy`] + `ok` ← S (135,0°) `okeely` [začátek 1–2 z 6] + `aiir` ← P1 #25 (104,5°) `daiir` [konec 2 z 2] | zapsáno `{e[s|r|d]e}okaiir`; 1×; čtení `sh→dee`; rozkladů s nejmenším počtem kusů: 10; bez písmen nejde |
| `chckhey` | 2 | `eee` ← P3 #16 (102,4°) `chedaiin` [začátek 1–3 z 5] + `keey` ← P1 #38 (202,3°) `okeey` [konec 2–5 z 5] | zapsáno `{ee}{kee|eke|eek}ey`; 1×; čtení `ckh→eke`; rozkladů s nejmenším počtem kusů: 5 |
| `dard` | 2 | `dar` ← P4 #28 (160,6°) `dar` [celá] + `d` ← P4 #26 (144,2°) `d` [celá] | 1×; rozkladů s nejmenším počtem kusů: 2; bez písmen nejde |
| `shor` | 2 | `de` ← P1 #14 (30,2°) `defo` [začátek 1–2 z 4] + `eor` ← P3 #22 (181,9°) `tchor` [konec 3–5 z 5] | zapsáno `{e[s|r|d]e}or`; 2×; čtení `sh→dee`; rozkladů s nejmenším počtem kusů: 19 |
| `sheodal` | 2 | `de` ← P1 #14 (30,2°) `defo` [začátek 1–2 z 4] + `eeodal` ← P3 #20 (154,3°) `deeodal` [konec 2–6 z 6] | zapsáno `{e[s|r|d]e}eodal`; 1×; čtení `sh→dee`; rozkladů s nejmenším počtem kusů: 25 |
| `sholdy` | 3 | `de` ← P1 #14 (30,2°) `defo` [začátek 1–2 z 4] + `eol` ← P3 #10 (32,1°) `lkeeol` [konec 4–6 z 6] + `dy` ← S (334,0°) `arkaldy` [konec 4–5 z 5] | zapsáno `{e[s|r|d]e}oldy`; 1×; čtení `sh→dee`; rozkladů s nejmenším počtem kusů: 19 |
| `qokchedy` | 3 | `qo` ← P1 #40 (222,3°) `qokar` [začátek 1–2 z 4] + `ke` ← P3 #24 (207,2°) `kedar` [začátek 1–2 z 4] + `eedy` ← P1 #27 (123,0°) `dshdy` [konec 3–6 z 6, položka čtena `dseedy`] | zapsáno `qok{ee}edy`; 1×; rozkladů s nejmenším počtem kusů: 8 |
| `qopchy` | 3 | `qo` ← P1 #40 (222,3°) `qokar` [začátek 1–2 z 4] + `pe` ← P1 #30 (148,3°) `pchchy` [začátek 1–2 z 6] + `ey` ← P1 #30 (148,3°) `pchchy` [konec 5–6 z 6] | zapsáno `qo{p|f}{ee}y`; 1×; rozkladů s nejmenším počtem kusů: 10 |
| `qoty` | 2 | `qo` ← P1 #40 (222,3°) `qokar` [začátek 1–2 z 4] + `ty` ← P1 #29 (143,8°) `oty` [konec 2–3 z 3] | 1×; rozkladů s nejmenším počtem kusů: 2 |
| `chedaiir` | 2 | `eee` ← P3 #16 (102,4°) `chedaiin` [začátek 1–3 z 5] + `daiir` ← P1 #25 (104,5°) `daiir` [celá] | zapsáno `{ee}edaiir`; 1×; rozkladů s nejmenším počtem kusů: 2 |
| `chees` | 1 | `eeees` ← P1 #9 (357,8°) `soefchees` [konec 5–9 z 9] | zapsáno `{ee}ees`; 1×; rozkladů s nejmenším počtem kusů: 1 |
| `kardy` | 2 | `kar` ← P1 #35 (182,7°) `karody` [začátek 1–2 z 5] + `dy` ← P1 #35 (182,7°) `karody` [konec 4–5 z 5] | 1×; rozkladů s nejmenším počtem kusů: 1 |
| `qokchey` | 2 | `qok` ← P1 #40 (222,3°) `qokar` [začátek 1–3 z 4] + `eeey` ← P1 #30 (148,3°) `pchchy` [konec 3–6 z 6] | zapsáno `qok{ee}ey`; 1×; rozkladů s nejmenším počtem kusů: 1 |
| `qokaiir` | 2 | `qok` ← P1 #40 (222,3°) `qokar` [začátek 1–3 z 4] + `aiir` ← P1 #25 (104,5°) `daiir` [konec 2 z 2] | 1×; rozkladů s nejmenším počtem kusů: 1; bez písmen nejde |
| `cheky` | 1 | `eeeky` ← P4 #31 (228,8°) `sheky` [konec 2–6 z 6, položka čtena `seeeky`] | zapsáno `{ee}eky`; 2×; rozkladů s nejmenším počtem kusů: 1 |
| `daly` | 1 | `daly` ← S (255,0°) `otardaly` [konec 4–6 z 6] | 3×; rozkladů s nejmenším počtem kusů: 1 |
| `daiin` | 1 | `daiin` ← P3 #1 (305,6°) `daiin` [celá] | 8×; rozkladů s nejmenším počtem kusů: 1 |
| `dalshedy` | 3 | `dal` ← P1 #34 (176,6°) `dal` [celá] + `de` ← P3 #20 (154,3°) `deeodal` [začátek 1–2 z 6] + `eedy` ← P1 #27 (123,0°) `dshdy` [konec 3–6 z 6, položka čtena `dseedy`] | zapsáno `dal{e[s|r|d]e}edy`; 2×; čtení `sh→dee`; rozkladů s nejmenším počtem kusů: 33 |
| `lkarol` | 3 | `lk` ← P3 #10 (32,1°) `lkeeol` [začátek 1–2 z 6] + `ar` ← P4 #19 (85,9°) `ar` [celá] + `ol` ← P1 #19 (61,8°) `ofol` [konec 3–4 z 4] | 1×; rozkladů s nejmenším počtem kusů: 4 |
| `ol` | 1 | `ol` ← P1 #19 (61,8°) `ofol` [konec 3–4 z 4] | 5×; rozkladů s nejmenším počtem kusů: 1 |
| `cheeky` | 2 | `ee` ← P1 #46 (258,7°) `shkeal` [začátek 1–2 z 6, položka čtena `eeskeal`] + `eeky` ← P4 #31 (228,8°) `sheky` [konec 3–6 z 6, položka čtena `seeeky`] | zapsáno `{ee}eeky`; 1×; rozkladů s nejmenším počtem kusů: 4 |
| `daiir` | 1 | `daiir` ← P1 #25 (104,5°) `daiir` [celá] | 1×; rozkladů s nejmenším počtem kusů: 1 |
| `chky` | 1 | `eeky` ← P4 #31 (228,8°) `sheky` [konec 3–6 z 6, položka čtena `seeeky`] | zapsáno `{ee}ky`; 1×; rozkladů s nejmenším počtem kusů: 1 |
| `axor` | 3 | `a` ← P1 #31 (158,6°) `a` [celá] + `x` ← P2 #40 (158,6°, řada 6/3) `x` [celá] + `or` ← P3 #22 (181,9°) `tchor` [konec 4–5 z 5] | 1×; rozkladů s nejmenším počtem kusů: 1; bez písmen nejde |
| `akar` | 2 | `a` ← P1 #31 (158,6°) `a` [celá] + `kar` ← P1 #35 (182,7°) `karody` [začátek 1–2 z 5] | 1×; rozkladů s nejmenším počtem kusů: 1; bez písmen nejde |
| `akarsh` | 3 | `a` ← P1 #31 (158,6°) `a` [celá] + `kar` ← P1 #35 (182,7°) `karody` [začátek 1–2 z 5] + `dee` ← P3 #20 (154,3°) `deeodal` [začátek 1–3 z 6] | zapsáno `akar,{e[s|r|d]e}`; spojeno přes nejistou mezeru; 1×; čtení `sh→dee`; rozkladů s nejmenším počtem kusů: 9; bez písmen nejde |
| `sh` | 1 | `dee` ← P1 #27 (123,0°) `dshdy` [začátek 1–3 z 6, položka čtena `deesdy`] | zapsáno `{e[s|r|d]e}`; 1×; čtení `sh→dee`; rozkladů s nejmenším počtem kusů: 9 |
| `shy` | 1 | `eedy` ← P1 #27 (123,0°) `dshdy` [konec 3–6 z 6, položka čtena `dseedy`] | zapsáno `{e[s|r|d]e},y`; spojeno přes nejistou mezeru; 1×; čtení `sh→eed`; rozkladů s nejmenším počtem kusů: 1 |
| `y` | 1 | `y` ← P1 #24 (100,2°) `y` [celá] | 1×; rozkladů s nejmenším počtem kusů: 1; bez písmen nejde |
| `pchof` | 2 | `pee` ← P1 #30 (148,3°) `pchchy` [začátek 1–3 z 6] + `of` ← S (224,0°) `ocfhor` [začátek 1–2 z 6, položka čtena `ofeeor`] | zapsáno `p{ee}of`; 1×; rozkladů s nejmenším počtem kusů: 1 |
| `sholfosdaiin` | 5 | `de` ← P1 #14 (30,2°) `defo` [začátek 1–2 z 4] + `eol` ← P3 #10 (32,1°) `lkeeol` [konec 4–6 z 6] + `fo` ← P1 #14 (30,2°) `defo` [konec 3–4 z 4] + `sd` ← P1 #27 (123,0°) `dshdy` [uvnitř 4–5 z 6, položka čtena `deesdy`] + `aiin` ← P3 #28 (256,1°) `aiin` [celá] | zapsáno `{e[s|r|d]e}olfosdaiin`; 1×; čtení `sh→dee`; rozkladů s nejmenším počtem kusů: 57; s `r`↔`s`: 4 kusů (`de` ← P1 #14 (30,2°) `defo` [začátek 1–2 z 4] + `eol` ← P3 #10 (32,1°) `lkeeol` [konec 4–6 z 6] + `for` ← S (224,0°) `ocfhor` [konec 4–6 z 6, položka čtena `oeefor`] + `daiin` ← P3 #27 (242,2°) `daiin` [celá]) |
| `qotar` | 2 | `qo` ← P1 #40 (222,3°) `qokar` [začátek 1–2 z 4] + `tar` ← S (255,0°) `otardaly` [uvnitř 2–3 z 6] | 1×; rozkladů s nejmenším počtem kusů: 2 |
| `otalor` | 2 | `otal` ← P3 #29 (267,7°) `otal` [celá] + `or` ← S (224,0°) `ocfhor` [konec 5–6 z 6, položka čtena `ofeeor`] | 1×; rozkladů s nejmenším počtem kusů: 1 |
| `fchedys` | 3 | `fe` ← P1 #9 (357,8°) `soefchees` [uvnitř 4–5 z 9] + `eedy` ← P1 #27 (123,0°) `dshdy` [konec 3–6 z 6, položka čtena `dseedy`] + `s` ← P4 #25 (135,3°) `s` [celá] | zapsáno `f{ee}edys`; 1×; rozkladů s nejmenším počtem kusů: 3; bez písmen nejde |
| `odair` | 2 | `o` ← P1 #7 (351,2°) `o` [celá] + `dair` ← V (317,0°) `dairal` [začátek 1–2 z 3] | 1×; rozkladů s nejmenším počtem kusů: 2; bez písmen nejde |
| `ofaram` | 2 | `of` ← P1 #19 (61,8°) `ofol` [začátek 1–2 z 4] + `aram` ← S (43,0°) `otodaram` [konec 5–6 z 6] | 1×; rozkladů s nejmenším počtem kusů: 1 |
| `dalcheeeky` | 3 | `dal` ← P1 #34 (176,6°) `dal` [celá] + `ee` ← P3 #18 (130,9°) `chety` [začátek 1–2 z 5] + `eeeky` ← P4 #31 (228,8°) `sheky` [konec 2–6 z 6, položka čtena `seeeky`] | zapsáno `dal{ee}eeeky`; 1×; rozkladů s nejmenším počtem kusů: 3 |
| `sheol` | 2 | `de` ← P1 #14 (30,2°) `defo` [začátek 1–2 z 4] + `eeol` ← P3 #10 (32,1°) `lkeeol` [konec 3–6 z 6] | zapsáno `{e[s|r|d]e}eol`; 4×; čtení `sh→dee`; rozkladů s nejmenším počtem kusů: 24 |
| `dairody` | 2 | `dair` ← V (317,0°) `dairal` [začátek 1–2 z 3] + `ody` ← P4 #32 (248,8°) `oteeody` [konec 5–7 z 7] | 1×; rozkladů s nejmenším počtem kusů: 1 |
| `chekchy` | 2 | `eee` ← P3 #16 (102,4°) `chedaiin` [začátek 1–3 z 5] + `keey` ← P1 #38 (202,3°) `okeey` [konec 2–5 z 5] | zapsáno `{ee}ek{ee}y`; 1×; rozkladů s nejmenším počtem kusů: 2 |
| `shed` | 2 | `de` ← P1 #14 (30,2°) `defo` [začátek 1–2 z 4] + `eed` ← P3 #4 (344,1°) `shes` [začátek 1–3 z 5, položka čtena `eedes`] | zapsáno `{e[s|r|d]e}ed`; 1×; čtení `sh→dee`; rozkladů s nejmenším počtem kusů: 36; pozpátku: 1 kusů (`reeed` ← P1 #50 (289,0°) `sher` [pozpátku, celá, položka čtena `deeer`]) |
| `ykesho` | 3 | `y` ← P1 #24 (100,2°) `y` [celá] + `ke` ← P3 #24 (207,2°) `kedar` [začátek 1–2 z 4] + `deeo` ← P3 #20 (154,3°) `deeodal` [začátek 1–4 z 6] | zapsáno `yke{e[s|r|d]e}o`; 1×; čtení `sh→dee`; rozkladů s nejmenším počtem kusů: 4; bez písmen nejde; pozpátku: 2 kusů (`yke` ← P4 #31 (228,8°) `sheky` [pozpátku, konec 4–6 z 6, položka čtena `seeeky`] + `deeo` ← P3 #20 (154,3°) `deeodal` [začátek 1–4 z 6]) |
| `l` | 1 | `l` ← P1 #10 (9,4°) `l` [celá] | 1×; rozkladů s nejmenším počtem kusů: 1; bez písmen nejde |
| `lor` | 2 | `l` ← P1 #10 (9,4°) `l` [celá] + `or` ← S (224,0°) `ocfhor` [konec 5–6 z 6, položka čtena `ofeeor`] | 1×; rozkladů s nejmenším počtem kusů: 1; bez písmen nejde |
| `sheor` | 2 | `de` ← P1 #14 (30,2°) `defo` [začátek 1–2 z 4] + `eeor` ← P3 #22 (181,9°) `tchor` [konec 2–5 z 5] | zapsáno `{e[s|r|d]e}eor`; 2×; čtení `sh→dee`; rozkladů s nejmenším počtem kusů: 24 |
| `cheal` | 2 | `ee` ← P1 #46 (258,7°) `shkeal` [začátek 1–2 z 6, položka čtena `eeskeal`] + `eal` ← P1 #46 (258,7°) `shkeal` [konec 5–6 z 6, položka čtena `seekeal`] | zapsáno `{ee}e{a|y}l`; 1×; rozkladů s nejmenším počtem kusů: 3 |
| `dorshedy` | 4 | `d` ← P1 #8 (353,9°) `d` [celá] + `or` ← S (224,0°) `ocfhor` [konec 5–6 z 6, položka čtena `ofeeor`] + `de` ← P4 #31 (228,8°) `sheky` [začátek 1–2 z 6, položka čtena `deeeky`] + `eedy` ← P1 #27 (123,0°) `dshdy` [konec 3–6 z 6, položka čtena `dseedy`] | zapsáno `dor{e[s|r|d]e}edy`; 1×; čtení `sh→dee`; rozkladů s nejmenším počtem kusů: 48; bez písmen nejde; pozpátku: 3 kusů (`do` ← P3 #7 (8,1°) `okeeod` [pozpátku, konec 5–6 z 6] + `redee` ← P1 #50 (289,0°) `sher` [pozpátku, celá, položka čtena `eeder`] + `dy` ← P1 #47 (269,9°) `dydas` [začátek 1–2 z 5]) |
| `okar` | 1 | `okar` ← P1 #40 (222,3°) `qokar` [konec 2–4 z 4] | 1×; rozkladů s nejmenším počtem kusů: 1 |
| `kcheody` | 2 | `ke` ← P3 #24 (207,2°) `kedar` [začátek 1–2 z 4] + `eeody` ← P4 #32 (248,8°) `oteeody` [konec 3–7 z 7] | zapsáno `k{ee}eody`; 1×; rozkladů s nejmenším počtem kusů: 2 |
| `chxar` | 3 | `ee` ← P1 #46 (258,7°) `shkeal` [začátek 1–2 z 6, položka čtena `eeskeal`] + `x` ← P4 #33 (272,1°) `x` [celá] + `ar` ← P4 #19 (85,9°) `ar` [celá] | zapsáno `{ee}xar`; 1×; rozkladů s nejmenším počtem kusů: 1; bez písmen nejde |
| `fchdar` | 2 | `fee` ← P1 #9 (357,8°) `soefchees` [uvnitř 4–6 z 9] + `dar` ← P4 #28 (160,6°) `dar` [celá] | zapsáno `f{ee}dar`; 1×; rozkladů s nejmenším počtem kusů: 2 |
| `cheor` | 2 | `ee` ← P1 #46 (258,7°) `shkeal` [začátek 1–2 z 6, položka čtena `eeskeal`] + `eor` ← S (224,0°) `ocfhor` [konec 4–6 z 6, položka čtena `ofeeor`] | zapsáno `{ee}eor`; 1×; rozkladů s nejmenším počtem kusů: 3 |
| `cheoraly` | 3 | `ee` ← P1 #46 (258,7°) `shkeal` [začátek 1–2 z 6, položka čtena `eeskeal`] + `eor` ← S (224,0°) `ocfhor` [konec 4–6 z 6, položka čtena `ofeeor`] + `aly` ← S (255,0°) `otardaly` [konec 5–6 z 6] | zapsáno `{ee}eor,aly`; spojeno přes nejistou mezeru; 1×; rozkladů s nejmenším počtem kusů: 3 |
| `aly` | 1 | `aly` ← P1 #2 (311,6°) `saly` [konec 2–3 z 3] | 1×; rozkladů s nejmenším počtem kusů: 1 |
| `ry` | 2 | `r` ← P1 #32 (162,7°) `r` [celá] + `y` ← P4 #27 (151,9°) `y` [celá] | 1×; rozkladů s nejmenším počtem kusů: 1; bez písmen nejde |
| `shckheody` | 2 | `deeek` ← P4 #31 (228,8°) `sheky` [začátek 1–5 z 6, položka čtena `deeeky`] + `eeody` ← P4 #32 (248,8°) `oteeody` [konec 3–7 z 7] | zapsáno `{e[s|r|d]e}{kee|eke|eek}eody`; 1×; čtení `sh→dee`, `ckh→eke`; rozkladů s nejmenším počtem kusů: 18 |
| `dal` | 1 | `dal` ← P1 #34 (176,6°) `dal` [celá] | 3×; rozkladů s nejmenším počtem kusů: 1 |
| `qokor` | 2 | `qok` ← P1 #40 (222,3°) `qokar` [začátek 1–3 z 4] + `or` ← S (224,0°) `ocfhor` [konec 5–6 z 6, položka čtena `ofeeor`] | 1×; rozkladů s nejmenším počtem kusů: 1 |
| `al` | 1 | `al` ← V (317,0°) `dairal` [konec 3 z 3] | 1×; rozkladů s nejmenším počtem kusů: 1; bez písmen nejde |
| `shes` | 1 | `deees` ← P3 #4 (344,1°) `shes` [celá, položka čtena `deees`] | zapsáno `{e[s|r|d]e}es`; 1×; čtení `sh→dee`; rozkladů s nejmenším počtem kusů: 9 |
| `psheody` | 3 | `pe` ← P1 #30 (148,3°) `pchchy` [začátek 1–2 z 6] + `de` ← P3 #20 (154,3°) `deeodal` [začátek 1–2 z 6] + `eody` ← P4 #32 (248,8°) `oteeody` [konec 4–7 z 7] | zapsáno `p{e[s|r|d]e}eody`; 1×; čtení `sh→ede`; rozkladů s nejmenším počtem kusů: 47 |
| `cfhol` | 2 | `ee` ← P1 #46 (258,7°) `shkeal` [začátek 1–2 z 6, položka čtena `eeskeal`] + `fol` ← P1 #19 (61,8°) `ofol` [konec 2–4 z 4] | zapsáno `{fee|efe|eef}ol`; 1×; čtení `cfh→eef`; rozkladů s nejmenším počtem kusů: 10 |
| `shofol` | 2 | `dee` ← P1 #27 (123,0°) `dshdy` [začátek 1–3 z 6, položka čtena `deesdy`] + `ofol` ← P1 #19 (61,8°) `ofol` [celá] | zapsáno `{e[s|r|d]e}ofol`; 1×; čtení `sh→dee`; rozkladů s nejmenším počtem kusů: 10 |
| `qokaldy` | 2 | `qo` ← P1 #40 (222,3°) `qokar` [začátek 1–2 z 4] + `kaldy` ← S (334,0°) `arkaldy` [konec 2–5 z 5] | 2×; rozkladů s nejmenším počtem kusů: 2 |
| `ytarody` | 2 | `yt` ← P1 #22 (89,5°) `yty` [začátek 1–2 z 3] + `arody` ← P1 #35 (182,7°) `karody` [konec 2–5 z 5] | 1×; rozkladů s nejmenším počtem kusů: 1 |
| `dair` | 1 | `dair` ← V (317,0°) `dairal` [začátek 1–2 z 3] | zapsáno `dai{r|s}`; 1×; rozkladů s nejmenším počtem kusů: 1 |
| `sairol` | 3 | `s` ← P1 #23 (96,2°) `s` [celá] + `air` ← S (124,0°) `oparairdly` [uvnitř 4 z 7] + `ol` ← S (196,0°) `olkeedal` [začátek 1–2 z 7] | zapsáno `sair,ol`; spojeno přes nejistou mezeru; 1×; rozkladů s nejmenším počtem kusů: 1; bez písmen nejde |
| `cheody` | 2 | `ee` ← P1 #46 (258,7°) `shkeal` [začátek 1–2 z 6, položka čtena `eeskeal`] + `eody` ← P4 #32 (248,8°) `oteeody` [konec 4–7 z 7] | zapsáno `{ee}eody`; 1×; rozkladů s nejmenším počtem kusů: 3 |
| `dairaly` | 2 | `dair` ← V (317,0°) `dairal` [začátek 1–2 z 3] + `aly` ← P1 #2 (311,6°) `saly` [konec 2–3 z 3] | 1×; rozkladů s nejmenším počtem kusů: 2 |
| `dairal` | 1 | `dairal` ← V (317,0°) `dairal` [celá] | 1×; rozkladů s nejmenším počtem kusů: 1 |
| `dolarshydor` | 6 | `d` ← P1 #8 (353,9°) `d` [celá] + `ol` ← P3 #10 (32,1°) `lkeeol` [konec 5–6 z 6] + `ar` ← P4 #19 (85,9°) `ar` [celá] + `ee` ← P3 #16 (102,4°) `chedaiin` [začátek 1–2 z 5] + `dyd` ← P1 #47 (269,9°) `dydas` [začátek 1–3 z 5] + `or` ← S (224,0°) `ocfhor` [konec 5–6 z 6, položka čtena `ofeeor`] | zapsáno `dolar{e[s|r|d]e}ydor`; 1×; čtení `sh→eed`; rozkladů s nejmenším počtem kusů: 13; bez písmen nejde |
| `tosheo` | 3 | `to` ← P4 #30 (202,7°) `otodal` [uvnitř 2–3 z 5] + `de` ← P4 #31 (228,8°) `sheky` [začátek 1–2 z 6, položka čtena `deeeky`] + `eeo` ← S (224,0°) `ocfhor` [uvnitř 3–5 z 6, položka čtena `ofeeor`] | zapsáno `to{e[s|r|d]e}eo`; 1×; čtení `sh→dee`; rozkladů s nejmenším počtem kusů: 29 |
| `oky` | 2 | `o` ← P1 #7 (351,2°) `o` [celá] + `ky` ← P4 #31 (228,8°) `sheky` [konec 5–6 z 6, položka čtena `seeeky`] | 1×; rozkladů s nejmenším počtem kusů: 2; bez písmen nejde |
| `kcheeky` | 2 | `ke` ← P3 #24 (207,2°) `kedar` [začátek 1–2 z 4] + `eeeky` ← P4 #31 (228,8°) `sheky` [konec 2–6 z 6, položka čtena `seeeky`] | zapsáno `k{ee}eeky`; 1×; rozkladů s nejmenším počtem kusů: 2 |
| `okees` | 1 | `okees` ← P1 #6 (343,6°) `okees` [celá] | 1×; rozkladů s nejmenším počtem kusů: 1 |
| `oly` | 2 | `o` ← P1 #7 (351,2°) `o` [celá] + `ly` ← S (135,0°) `okeely` [konec 5–6 z 6] | 1×; rozkladů s nejmenším počtem kusů: 2; bez písmen nejde |
| `todeeey` | 2 | `tod` ← P4 #30 (202,7°) `otodal` [uvnitř 2–4 z 5] + `eeey` ← P1 #30 (148,3°) `pchchy` [konec 3–6 z 6] | 1×; rozkladů s nejmenším počtem kusů: 1 |
| `keody` | 2 | `ke` ← P3 #24 (207,2°) `kedar` [začátek 1–2 z 4] + `ody` ← P1 #35 (182,7°) `karody` [konec 3–5 z 5] | 2×; rozkladů s nejmenším počtem kusů: 2 |
| `shekeefy` | 3 | `deeek` ← P4 #31 (228,8°) `sheky` [začátek 1–5 z 6, položka čtena `deeeky`] + `eef` ← S (224,0°) `ocfhor` [uvnitř 2–4 z 6, položka čtena `oeefor`] + `y` ← P2 #49 (206,2°, řada 15/3) `y` [celá] | zapsáno `{e[s|r|d]e}ekeefy`; 1×; čtení `sh→dee`; rozkladů s nejmenším počtem kusů: 9; bez písmen nejde |
| `shol` | 2 | `de` ← P1 #14 (30,2°) `defo` [začátek 1–2 z 4] + `eol` ← P3 #10 (32,1°) `lkeeol` [konec 4–6 z 6] | zapsáno `{e[s|r|d]e}ol`; 2×; čtení `sh→dee`; rozkladů s nejmenším počtem kusů: 19 |
| `kedy` | 2 | `ke` ← P3 #24 (207,2°) `kedar` [začátek 1–2 z 4] + `dy` ← P1 #35 (182,7°) `karody` [konec 4–5 z 5] | 1×; rozkladů s nejmenším počtem kusů: 3 |
| `raiir` | 2 | `r` ← P1 #32 (162,7°) `r` [celá] + `aiir` ← P1 #25 (104,5°) `daiir` [konec 2 z 2] | zapsáno `{r|s}aiir`; 1×; rozkladů s nejmenším počtem kusů: 2; bez písmen nejde |
| `cheol` | 2 | `ee` ← P1 #46 (258,7°) `shkeal` [začátek 1–2 z 6, položka čtena `eeskeal`] + `eol` ← P3 #10 (32,1°) `lkeeol` [konec 4–6 z 6] | zapsáno `{ee}eol`; 1×; rozkladů s nejmenším počtem kusů: 3 |
| `kal` | 1 | `kal` ← P1 #41 (233,3°) `okal` [konec 2–3 z 3] | 1×; rozkladů s nejmenším počtem kusů: 1 |
| `sheody` | 2 | `de` ← P1 #14 (30,2°) `defo` [začátek 1–2 z 4] + `eeody` ← P4 #32 (248,8°) `oteeody` [konec 3–7 z 7] | zapsáno `{e[s|r|d]e}eody`; 2×; čtení `sh→dee`; rozkladů s nejmenším počtem kusů: 24 |
| `chcthedy` | 2 | `eeet` ← P3 #18 (130,9°) `chety` [začátek 1–4 z 5] + `eedy` ← P1 #27 (123,0°) `dshdy` [konec 3–6 z 6, položka čtena `dseedy`] | zapsáno `{ee}{tee|ete|eet}edy`; 1×; čtení `cth→ete`; rozkladů s nejmenším počtem kusů: 1 |
| `chody` | 1 | `eeody` ← P4 #32 (248,8°) `oteeody` [konec 3–7 z 7] | zapsáno `{ee}ody`; 2×; rozkladů s nejmenším počtem kusů: 1 |
| `kechody` | 2 | `ke` ← P3 #24 (207,2°) `kedar` [začátek 1–2 z 4] + `eeody` ← P4 #32 (248,8°) `oteeody` [konec 3–7 z 7] | zapsáno `ke{ee}ody`; 1×; rozkladů s nejmenším počtem kusů: 2 |
| `sshedy` | 2 | `se` ← P1 #46 (258,7°) `shkeal` [začátek 1–2 z 6, položka čtena `seekeal`] + `deedy` ← P1 #27 (123,0°) `dshdy` [konec 2–6 z 6, položka čtena `ddeedy`] | zapsáno `s{e[s|r|d]e}edy`; 1×; čtení `sh→ede`; rozkladů s nejmenším počtem kusů: 15 |
| `sheocthy` | 3 | `deee` ← P1 #50 (289,0°) `sher` [začátek 1–4 z 5, položka čtena `deeer`] + `oe` ← S (224,0°) `ocfhor` [začátek 1–2 z 6, položka čtena `oefeor`] + `ety` ← P3 #18 (130,9°) `chety` [konec 3–5 z 5] | zapsáno `{e[s|r|d]e}eo{tee|ete|eet}y`; 1×; čtení `sh→dee`, `cth→eet`; rozkladů s nejmenším počtem kusů: 79 |
| `olld` | 3 | `ol` ← P1 #19 (61,8°) `ofol` [konec 3–4 z 4] + `l` ← P4 #16 (60,4°) `l` [celá] + `d` ← P2 #20 (55,9°, řada 3/2) `d` [celá] | zapsáno `ol,ld`; spojeno přes nejistou mezeru; 1×; rozkladů s nejmenším počtem kusů: 1; bez písmen nejde; pozpátku: 2 kusů (`ol` ← P1 #19 (61,8°) `ofol` [konec 3–4 z 4] + `ld` ← S (124,0°) `oparairdly` [pozpátku, uvnitř 5–6 z 7]) |
| `ld` | 2 | `l` ← P1 #10 (9,4°) `l` [celá] + `d` ← P3 #6 (1,4°) `d` [celá] | 1×; rozkladů s nejmenším počtem kusů: 1; bez písmen nejde; pozpátku: 1 kusů (`ld` ← S (124,0°) `oparairdly` [pozpátku, uvnitř 5–6 z 7]) |
| `lshedy` | 3 | `l` ← P1 #10 (9,4°) `l` [celá] + `de` ← P3 #4 (344,1°) `shes` [začátek 1–2 z 5, položka čtena `deees`] + `eedy` ← P1 #27 (123,0°) `dshdy` [konec 3–6 z 6, položka čtena `dseedy`] | zapsáno `l{e[s|r|d]e}edy`; 2×; čtení `sh→dee`; rozkladů s nejmenším počtem kusů: 33; bez písmen nejde; pozpátku: 2 kusů (`le` ← S (135,0°) `okeely` [pozpátku, uvnitř 4–5 z 6] + `deedy` ← P1 #27 (123,0°) `dshdy` [konec 2–6 z 6, položka čtena `ddeedy`]) |
| `chokeey` | 2 | `ee` ← P1 #46 (258,7°) `shkeal` [začátek 1–2 z 6, položka čtena `eeskeal`] + `okeey` ← P1 #38 (202,3°) `okeey` [celá] | zapsáno `{ee}okeey`; 1×; rozkladů s nejmenším počtem kusů: 2 |
| `chekey` | 2 | `eee` ← P3 #16 (102,4°) `chedaiin` [začátek 1–3 z 5] + `key` ← P1 #13 (21,8°) `okey` [konec 2–4 z 4] | zapsáno `{ee}ekey`; 1×; rozkladů s nejmenším počtem kusů: 2 |
| `chey` | 1 | `eeey` ← P1 #30 (148,3°) `pchchy` [konec 3–6 z 6] | zapsáno `{ee}ey`; 1×; rozkladů s nejmenším počtem kusů: 1 |
| `ysheeod` | 3 | `yd` ← P1 #47 (269,9°) `dydas` [uvnitř 2–3 z 5] + `ee` ← P1 #46 (258,7°) `shkeal` [začátek 1–2 z 6, položka čtena `eeskeal`] + `eeod` ← P3 #7 (8,1°) `okeeod` [konec 3–6 z 6] | zapsáno `y{e[s|r|d]e}eeod`; 1×; čtení `sh→dee`; rozkladů s nejmenším počtem kusů: 22; pozpátku: 2 kusů (`ydee` ← P1 #27 (123,0°) `dshdy` [pozpátku, konec 3–6 z 6, položka čtena `dseedy`] + `eeod` ← P3 #7 (8,1°) `okeeod` [konec 3–6 z 6]) |
| `qoteeod` | 2 | `qo` ← P1 #40 (222,3°) `qokar` [začátek 1–2 z 4] + `teeod` ← P4 #32 (248,8°) `oteeody` [uvnitř 2–6 z 7] | 1×; rozkladů s nejmenším počtem kusů: 2 |
| `qotol` | 3 | `qo` ← P1 #40 (222,3°) `qokar` [začátek 1–2 z 4] + `t` ← P2 #62 (264,4°, řada 11/4) `t` [celá] + `ol` ← S (196,0°) `olkeedal` [začátek 1–2 z 7] | 1×; rozkladů s nejmenším počtem kusů: 4; bez písmen nejde |
| `qotolqoky` | 5 | `qo` ← P1 #40 (222,3°) `qokar` [začátek 1–2 z 4] + `t` ← P2 #62 (264,4°, řada 11/4) `t` [celá] + `ol` ← S (196,0°) `olkeedal` [začátek 1–2 z 7] + `qo` ← P1 #40 (222,3°) `qokar` [začátek 1–2 z 4] + `ky` ← P4 #31 (228,8°) `sheky` [konec 5–6 z 6, položka čtena `seeeky`] | zapsáno `qotol,qoky`; spojeno přes nejistou mezeru; 1×; rozkladů s nejmenším počtem kusů: 8; bez písmen nejde |
| `chckhedy` | 2 | `eeek` ← P4 #31 (228,8°) `sheky` [uvnitř 2–5 z 6, položka čtena `seeeky`] + `eedy` ← P1 #27 (123,0°) `dshdy` [konec 3–6 z 6, položka čtena `dseedy`] | zapsáno `{ee}{kee|eke|eek}edy`; 1×; čtení `ckh→eke`; rozkladů s nejmenším počtem kusů: 2 |
| `shey` | 2 | `de` ← P1 #14 (30,2°) `defo` [začátek 1–2 z 4] + `eey` ← P3 #3 (329,3°) `ofchey` [konec 4–6 z 6] | zapsáno `{e[s|r|d]e}ey`; 2×; čtení `sh→dee`; rozkladů s nejmenším počtem kusů: 27 |
| `dcheol` | 2 | `de` ← P1 #14 (30,2°) `defo` [začátek 1–2 z 4] + `eeol` ← P3 #10 (32,1°) `lkeeol` [konec 3–6 z 6] | zapsáno `d{ee}eol`; 1×; rozkladů s nejmenším počtem kusů: 3 |
| `cheo` | 2 | `ee` ← P1 #46 (258,7°) `shkeal` [začátek 1–2 z 6, položka čtena `eeskeal`] + `eo` ← P4 #32 (248,8°) `oteeody` [uvnitř 4–5 z 7] | zapsáno `{ee}eo`; 1×; rozkladů s nejmenším počtem kusů: 3 |
| `dor` | 2 | `d` ← P1 #8 (353,9°) `d` [celá] + `or` ← S (224,0°) `ocfhor` [konec 5–6 z 6, položka čtena `ofeeor`] | 2×; rozkladů s nejmenším počtem kusů: 1; bez písmen nejde |
| `ydaiin` | 2 | `yd` ← P1 #47 (269,9°) `dydas` [uvnitř 2–3 z 5] + `aiin` ← P3 #28 (256,1°) `aiin` [celá] | 1×; rozkladů s nejmenším počtem kusů: 2 |
| `otchedy` | 2 | `ote` ← P1 #26 (114,1°) `otey` [začátek 1–3 z 4] + `eedy` ← P1 #27 (123,0°) `dshdy` [konec 3–6 z 6, položka čtena `dseedy`] | zapsáno `ot{ee}edy`; 1×; rozkladů s nejmenším počtem kusů: 2 |
| `oteochey` | 3 | `ote` ← P1 #26 (114,1°) `otey` [začátek 1–3 z 4] + `oe` ← S (224,0°) `ocfhor` [začátek 1–2 z 6, položka čtena `oefeor`] + `eey` ← P1 #38 (202,3°) `okeey` [konec 3–5 z 5] | zapsáno `oteo{ee}ey`; 1×; rozkladů s nejmenším počtem kusů: 5 |
| `tolchedy` | 4 | `t` ← P2 #11 (1,7°, řada 11/1) `t` [celá] + `ol` ← P3 #10 (32,1°) `lkeeol` [konec 5–6 z 6] + `ee` ← P3 #4 (344,1°) `shes` [začátek 1–2 z 5, položka čtena `eeses`] + `edy` ← P1 #27 (123,0°) `dshdy` [konec 4–6 z 6, položka čtena `dseedy`] | zapsáno `tol{ee}edy`; 1×; rozkladů s nejmenším počtem kusů: 8; bez písmen nejde; pozpátku: 3 kusů (`to` ← P1 #26 (114,1°) `otey` [pozpátku, začátek 1–2 z 4] + `le` ← S (135,0°) `okeely` [pozpátku, uvnitř 4–5 z 6] + `eedy` ← P1 #27 (123,0°) `dshdy` [konec 3–6 z 6, položka čtena `dseedy`]) |
| `lsheody` | 3 | `l` ← P1 #10 (9,4°) `l` [celá] + `de` ← P3 #4 (344,1°) `shes` [začátek 1–2 z 5, položka čtena `deees`] + `eeody` ← P4 #32 (248,8°) `oteeody` [konec 3–7 z 7] | zapsáno `l{e[s|r|d]e}eody`; 1×; čtení `sh→dee`; rozkladů s nejmenším počtem kusů: 24; bez písmen nejde |
| `qokydaiin` | 3 | `qo` ← P1 #40 (222,3°) `qokar` [začátek 1–2 z 4] + `ky` ← P4 #31 (228,8°) `sheky` [konec 5–6 z 6, položka čtena `seeeky`] + `daiin` ← P3 #27 (242,2°) `daiin` [celá] | zapsáno `qoky,daiin`; spojeno přes nejistou mezeru; 1×; rozkladů s nejmenším počtem kusů: 3 |
| `otam` | 2 | `ot` ← P1 #26 (114,1°) `otey` [začátek 1–2 z 4] + `am` ← S (43,0°) `otodaram` [konec 6 z 6] | 1×; rozkladů s nejmenším počtem kusů: 1; bez písmen nejde |
| `tcheo` | 2 | `te` ← P3 #22 (181,9°) `tchor` [začátek 1–2 z 5] + `eeo` ← P3 #22 (181,9°) `tchor` [uvnitř 2–4 z 5] | zapsáno `t{ee}eo`; 1×; rozkladů s nejmenším počtem kusů: 2 |
| `oteody` | 2 | `ot` ← P1 #26 (114,1°) `otey` [začátek 1–2 z 4] + `eody` ← P4 #32 (248,8°) `oteeody` [konec 4–7 z 7] | 1×; rozkladů s nejmenším počtem kusů: 2 |
| `lpchees` | 3 | `l` ← P1 #10 (9,4°) `l` [celá] + `pe` ← P1 #30 (148,3°) `pchchy` [začátek 1–2 z 6] + `eees` ← P1 #9 (357,8°) `soefchees` [konec 6–9 z 9] | zapsáno `lp{ee}ees`; 1×; rozkladů s nejmenším počtem kusů: 5; bez písmen nejde |
| `lpcheesol` | 4 | `l` ← P1 #10 (9,4°) `l` [celá] + `pe` ← P1 #30 (148,3°) `pchchy` [začátek 1–2 z 6] + `eees` ← P1 #9 (357,8°) `soefchees` [konec 6–9 z 9] + `ol` ← P3 #10 (32,1°) `lkeeol` [konec 5–6 z 6] | zapsáno `lp{ee}ees,ol`; spojeno přes nejistou mezeru; 1×; rozkladů s nejmenším počtem kusů: 6; bez písmen nejde |
| `olar` | 2 | `ol` ← P1 #19 (61,8°) `ofol` [konec 3–4 z 4] + `ar` ← P4 #19 (85,9°) `ar` [celá] | zapsáno `ol,ar`; spojeno přes nejistou mezeru; 1×; rozkladů s nejmenším počtem kusů: 1 |
| `ar` | 1 | `ar` ← P4 #19 (85,9°) `ar` [celá] | 2×; rozkladů s nejmenším počtem kusů: 1 |
| `alkey` | 2 | `al` ← V (317,0°) `dairal` [konec 3 z 3] + `key` ← P1 #13 (21,8°) `okey` [konec 2–4 z 4] | 1×; rozkladů s nejmenším počtem kusů: 1; bez písmen nejde |
| `otey` | 1 | `otey` ← P1 #26 (114,1°) `otey` [celá] | 1×; rozkladů s nejmenším počtem kusů: 1 |
| `ltsholy` | 4 | `l` ← P1 #10 (9,4°) `l` [celá] + `tee` ← P3 #22 (181,9°) `tchor` [začátek 1–3 z 5] + `so` ← P1 #3 (323,5°) `soeos` [začátek 1–2 z 5] + `ly` ← S (135,0°) `okeely` [konec 5–6 z 6] | zapsáno `lt{e[s|r|d]e}oly`; 1×; čtení `sh→ees`; rozkladů s nejmenším počtem kusů: 2; bez písmen nejde |
| `shecthy` | 2 | `dee` ← P1 #27 (123,0°) `dshdy` [začátek 1–3 z 6, položka čtena `deesdy`] + `eeety` ← P3 #18 (130,9°) `chety` [celá] | zapsáno `{e[s|r|d]e}e{tee|ete|eet}y`; 1×; čtení `sh→dee`, `cth→eet`; rozkladů s nejmenším počtem kusů: 18 |
| `rol` | 2 | `r` ← P1 #32 (162,7°) `r` [celá] + `ol` ← S (196,0°) `olkeedal` [začátek 1–2 z 7] | 1×; rozkladů s nejmenším počtem kusů: 1; bez písmen nejde |
| `qocthedy` | 3 | `qo` ← P1 #40 (222,3°) `qokar` [začátek 1–2 z 4] + `te` ← P3 #22 (181,9°) `tchor` [začátek 1–2 z 5] + `eedy` ← P1 #27 (123,0°) `dshdy` [konec 3–6 z 6, položka čtena `dseedy`] | zapsáno `qo{tee|ete|eet}edy`; 1×; čtení `cth→tee`; rozkladů s nejmenším počtem kusů: 6 |
| `qokedy` | 2 | `qok` ← P1 #40 (222,3°) `qokar` [začátek 1–3 z 4] + `edy` ← P1 #27 (123,0°) `dshdy` [konec 4–6 z 6, položka čtena `dseedy`] | 1×; rozkladů s nejmenším počtem kusů: 1 |
| `lchey` | 2 | `l` ← P1 #10 (9,4°) `l` [celá] + `eeey` ← P3 #3 (329,3°) `ofchey` [konec 3–6 z 6] | zapsáno `l{ee}ey`; 2×; rozkladů s nejmenším počtem kusů: 1; bez písmen nejde |
| `qokaly` | 2 | `qok` ← P1 #40 (222,3°) `qokar` [začátek 1–3 z 4] + `aly` ← S (255,0°) `otardaly` [konec 5–6 z 6] | 1×; rozkladů s nejmenším počtem kusů: 1 |
| `qotal` | 2 | `qo` ← P1 #40 (222,3°) `qokar` [začátek 1–2 z 4] + `tal` ← P3 #29 (267,7°) `otal` [konec 2–3 z 3] | 1×; rozkladů s nejmenším počtem kusů: 2 |
| `otchdy` | 2 | `ot` ← P1 #26 (114,1°) `otey` [začátek 1–2 z 4] + `eedy` ← P1 #27 (123,0°) `dshdy` [konec 3–6 z 6, položka čtena `dseedy`] | zapsáno `ot{ee}dy`; 1×; rozkladů s nejmenším počtem kusů: 3 |
| `qokey` | 2 | `qo` ← P1 #40 (222,3°) `qokar` [začátek 1–2 z 4] + `key` ← P1 #13 (21,8°) `okey` [konec 2–4 z 4] | 1×; rozkladů s nejmenším počtem kusů: 3 |
| `olkeol` | 2 | `olk` ← S (196,0°) `olkeedal` [začátek 1–3 z 7] + `eol` ← P3 #10 (32,1°) `lkeeol` [konec 4–6 z 6] | 1×; rozkladů s nejmenším počtem kusů: 2 |
| `cheoky` | 3 | `ee` ← P1 #46 (258,7°) `shkeal` [začátek 1–2 z 6, položka čtena `eeskeal`] + `eo` ← P4 #32 (248,8°) `oteeody` [uvnitř 4–5 z 7] + `ky` ← P4 #31 (228,8°) `sheky` [konec 5–6 z 6, položka čtena `seeeky`] | zapsáno `{ee}eoky`; 1×; rozkladů s nejmenším počtem kusů: 4 |
| `ykchdy` | 3 | `y` ← P1 #24 (100,2°) `y` [celá] + `ke` ← P3 #24 (207,2°) `kedar` [začátek 1–2 z 4] + `edy` ← P1 #27 (123,0°) `dshdy` [konec 4–6 z 6, položka čtena `dseedy`] | zapsáno `yk{ee}dy`; 1×; rozkladů s nejmenším počtem kusů: 4; bez písmen nejde; pozpátku: 2 kusů (`yk` ← P4 #31 (228,8°) `sheky` [pozpátku, konec 5–6 z 6, položka čtena `seeeky`] + `eedy` ← P1 #27 (123,0°) `dshdy` [konec 3–6 z 6, položka čtena `dseedy`]) |
| `ldy` | 2 | `l` ← P1 #10 (9,4°) `l` [celá] + `dy` ← S (334,0°) `arkaldy` [konec 4–5 z 5] | 1×; rozkladů s nejmenším počtem kusů: 1; bez písmen nejde |
| `aiin` | 1 | `aiin` ← P3 #28 (256,1°) `aiin` [celá] | 1×; rozkladů s nejmenším počtem kusů: 1 |
| `sheeol` | 2 | `dee` ← P1 #27 (123,0°) `dshdy` [začátek 1–3 z 6, položka čtena `deesdy`] + `eeol` ← P3 #10 (32,1°) `lkeeol` [konec 3–6 z 6] | zapsáno `{e[s|r|d]e}eeol`; 1×; čtení `sh→dee`; rozkladů s nejmenším počtem kusů: 18 |
| `lchedy` | 3 | `l` ← P1 #10 (9,4°) `l` [celá] + `ee` ← P3 #4 (344,1°) `shes` [začátek 1–2 z 5, položka čtena `eeses`] + `edy` ← P1 #27 (123,0°) `dshdy` [konec 4–6 z 6, položka čtena `dseedy`] | zapsáno `l{ee}edy`; 1×; rozkladů s nejmenším počtem kusů: 4; bez písmen nejde; pozpátku: 2 kusů (`le` ← S (135,0°) `okeely` [pozpátku, uvnitř 4–5 z 6] + `eedy` ← P1 #27 (123,0°) `dshdy` [konec 3–6 z 6, položka čtena `dseedy`]) |
| `cheedy` | 2 | `ee` ← P1 #46 (258,7°) `shkeal` [začátek 1–2 z 6, položka čtena `eeskeal`] + `eedy` ← P1 #27 (123,0°) `dshdy` [konec 3–6 z 6, položka čtena `dseedy`] | zapsáno `{ee}eedy`; 1×; rozkladů s nejmenším počtem kusů: 3 |
| `shekol` | 2 | `deeek` ← P4 #31 (228,8°) `sheky` [začátek 1–5 z 6, položka čtena `deeeky`] + `ol` ← S (196,0°) `olkeedal` [začátek 1–2 z 7] | zapsáno `{e[s|r|d]e}ekol`; 1×; čtení `sh→dee`; rozkladů s nejmenším počtem kusů: 9 |
| `dalol` | 2 | `dal` ← P1 #34 (176,6°) `dal` [celá] + `ol` ← S (196,0°) `olkeedal` [začátek 1–2 z 7] | 1×; rozkladů s nejmenším počtem kusů: 1 |
| `lodaiin` | 3 | `l` ← P1 #10 (9,4°) `l` [celá] + `od` ← P3 #7 (8,1°) `okeeod` [konec 5–6 z 6] + `aiin` ← P4 #6 (337,1°) `aiin` [celá] | 1×; rozkladů s nejmenším počtem kusů: 2; bez písmen nejde; pozpátku: 2 kusů (`lo` ← P1 #19 (61,8°) `ofol` [pozpátku, konec 3–4 z 4] + `daiin` ← P3 #1 (305,6°) `daiin` [celá]) |
| `oteey` | 2 | `ot` ← P1 #26 (114,1°) `otey` [začátek 1–2 z 4] + `eey` ← P1 #30 (148,3°) `pchchy` [konec 4–6 z 6] | 1×; rozkladů s nejmenším počtem kusů: 3 |
| `ldaiin` | 2 | `l` ← P1 #10 (9,4°) `l` [celá] + `daiin` ← P3 #1 (305,6°) `daiin` [celá] | 1×; rozkladů s nejmenším počtem kusů: 1; bez písmen nejde |
| `okalchedy` | 3 | `okal` ← P1 #41 (233,3°) `okal` [celá] + `ee` ← P4 #31 (228,8°) `sheky` [začátek 1–2 z 6, položka čtena `eeseky`] + `edy` ← P1 #27 (123,0°) `dshdy` [konec 4–6 z 6, položka čtena `dseedy`] | zapsáno `okal{ee}edy`; 1×; rozkladů s nejmenším počtem kusů: 4 |
| `pchedy` | 2 | `pe` ← P1 #30 (148,3°) `pchchy` [začátek 1–2 z 6] + `eedy` ← P1 #27 (123,0°) `dshdy` [konec 3–6 z 6, položka čtena `dseedy`] | zapsáno `p{ee}edy`; 1×; rozkladů s nejmenším počtem kusů: 3 |
| `kody` | 2 | `k` ← P1 #49 (284,6°) `k` [celá] + `ody` ← P4 #32 (248,8°) `oteeody` [konec 5–7 z 7] | 1×; rozkladů s nejmenším počtem kusů: 1; bez písmen nejde |
| `qotchedy` | 3 | `qo` ← P1 #40 (222,3°) `qokar` [začátek 1–2 z 4] + `te` ← P3 #22 (181,9°) `tchor` [začátek 1–2 z 5] + `eedy` ← P1 #27 (123,0°) `dshdy` [konec 3–6 z 6, položka čtena `dseedy`] | zapsáno `qot{ee}edy`; 1×; rozkladů s nejmenším počtem kusů: 4 |
| `cphedy` | 2 | `pe` ← P1 #30 (148,3°) `pchchy` [začátek 1–2 z 6] + `eedy` ← P1 #27 (123,0°) `dshdy` [konec 3–6 z 6, položka čtena `dseedy`] | zapsáno `{pee|epe|eep}edy`; 1×; čtení `cph→pee`; rozkladů s nejmenším počtem kusů: 3 |
| `qoteoly` | 3 | `qo` ← P1 #40 (222,3°) `qokar` [začátek 1–2 z 4] + `teo` ← P4 #29 (175,2°) `teodar` [začátek 1–3 z 5] + `ly` ← S (124,0°) `oparairdly` [konec 6–7 z 7] | 1×; rozkladů s nejmenším počtem kusů: 1 |
| `raiin` | 2 | `r` ← P1 #32 (162,7°) `r` [celá] + `aiin` ← P3 #28 (256,1°) `aiin` [celá] | 1×; rozkladů s nejmenším počtem kusů: 1; bez písmen nejde; s `r`↔`s`: 1 kusů (`saiin` ← P1 #51 (297,6°) `saiin` [celá]) |
| `sheedy` | 2 | `dee` ← P1 #27 (123,0°) `dshdy` [začátek 1–3 z 6, položka čtena `deesdy`] + `eedy` ← P1 #27 (123,0°) `dshdy` [konec 3–6 z 6, položka čtena `dseedy`] | zapsáno `{e[s|r|d]e}eedy`; 1×; čtení `sh→dee`; rozkladů s nejmenším počtem kusů: 21 |
| `lkeol` | 2 | `lk` ← P3 #10 (32,1°) `lkeeol` [začátek 1–2 z 6] + `eol` ← P3 #10 (32,1°) `lkeeol` [konec 4–6 z 6] | 1×; rozkladů s nejmenším počtem kusů: 2 |
| `qokol` | 2 | `qok` ← P1 #40 (222,3°) `qokar` [začátek 1–3 z 4] + `ol` ← S (196,0°) `olkeedal` [začátek 1–2 z 7] | 1×; rozkladů s nejmenším počtem kusů: 1 |
| `dkar` | 2 | `dk` ← P1 #28 (133,3°) `dkals` [začátek 1–2 z 4] + `ar` ← P4 #19 (85,9°) `ar` [celá] | 1×; rozkladů s nejmenším počtem kusů: 2 |
| `lkeedy` | 2 | `lk` ← P3 #10 (32,1°) `lkeeol` [začátek 1–2 z 6] + `eedy` ← P1 #27 (123,0°) `dshdy` [konec 3–6 z 6, položka čtena `dseedy`] | 1×; rozkladů s nejmenším počtem kusů: 4 |
| `chety` | 1 | `eeety` ← P3 #18 (130,9°) `chety` [celá] | zapsáno `{ee}ety`; 1×; rozkladů s nejmenším počtem kusů: 1 |
| `shekaly` | 2 | `deeek` ← P4 #31 (228,8°) `sheky` [začátek 1–5 z 6, položka čtena `deeeky`] + `aly` ← S (255,0°) `otardaly` [konec 5–6 z 6] | zapsáno `{e[s|r|d]e}ekaly`; 1×; čtení `sh→dee`; rozkladů s nejmenším počtem kusů: 9 |
| `shckhar` | 2 | `deee` ← P1 #50 (289,0°) `sher` [začátek 1–4 z 5, položka čtena `deeer`] + `kear` ← S (224,0°) `okear` [konec 2–4 z 4] | zapsáno `{e[s|r|d]e}{kee|eke|eek}ar`; 1×; čtení `sh→dee`, `ckh→eke`; rozkladů s nejmenším počtem kusů: 27 |
| `otcheo` | 2 | `ote` ← P1 #26 (114,1°) `otey` [začátek 1–3 z 4] + `eeo` ← P3 #20 (154,3°) `deeodal` [uvnitř 2–4 z 6] | zapsáno `ot{ee}eo`; 1×; rozkladů s nejmenším počtem kusů: 2 |
| `otcheodaiin` | 3 | `ote` ← P1 #26 (114,1°) `otey` [začátek 1–3 z 4] + `eeod` ← P3 #7 (8,1°) `okeeod` [konec 3–6 z 6] + `aiin` ← P4 #6 (337,1°) `aiin` [celá] | zapsáno `ot{ee}eo,daiin`; spojeno přes nejistou mezeru; 1×; rozkladů s nejmenším počtem kusů: 4 |
| `chty` | 1 | `eety` ← P3 #18 (130,9°) `chety` [konec 2–5 z 5] | zapsáno `{ee}ty`; 1×; rozkladů s nejmenším počtem kusů: 1 |
| `ykees` | 2 | `y` ← P1 #24 (100,2°) `y` [celá] + `kees` ← P1 #6 (343,6°) `okees` [konec 2–5 z 5] | 1×; rozkladů s nejmenším počtem kusů: 1; bez písmen nejde; pozpátku: 1 kusů (`ykees` ← P4 #31 (228,8°) `sheky` [pozpátku, konec 2–6 z 6, položka čtena `eseeky`]) |
| `ykeeschem` | 4 | `y` ← P1 #24 (100,2°) `y` [celá] + `kees` ← P1 #6 (343,6°) `okees` [konec 2–5 z 5] + `eee` ← P3 #16 (102,4°) `chedaiin` [začátek 1–3 z 5] + `m` ← P2 #25 (77,4°, řada 8/2) `m` [celá] | zapsáno `ykees,{ee}em`; spojeno přes nejistou mezeru; 1×; rozkladů s nejmenším počtem kusů: 2; bez písmen nejde; pozpátku: 3 kusů (`ykeese` ← P4 #31 (228,8°) `sheky` [pozpátku, celá, položka čtena `eseeky`] + `ee` ← P4 #31 (228,8°) `sheky` [začátek 1–2 z 6, položka čtena `eeseky`] + `m` ← P2 #59 (247,2°, řada 8/4) `m` [celá]) |
| `chem` | 2 | `eee` ← P3 #16 (102,4°) `chedaiin` [začátek 1–3 z 5] + `m` ← P2 #25 (77,4°, řada 8/2) `m` [celá] | zapsáno `{ee}em`; 1×; rozkladů s nejmenším počtem kusů: 1; bez písmen nejde |

## Geometrie kusů

Ke každému kusu prvního rozkladu: kde položka leží a co je kolem ní. ¼ = čtvrtina řady (hranice v mezerách mezi kopiemi řady), od čáry = stupňů po směru hodin od začátku první čtvrtiny, řada = nejbližší znak řady sedmnácti (místo/čtvrtina), před / za = sousední položky téhož prstence, ven / dovnitř = položka na tomtéž paprsku o prstenec dál od středu / blíž ke středu (– = mezera), značky = nejbližší skupina značek před a za na tomtéž prstenci, zobáček = nejbližší `v`, vztah = jak kus leží proti kusu před ním (Δ° po směru hodin, Δ míst řady).

### `rary`

| kus | odkud | část | úhel | ¼ / od čáry | řada | před / za | ven / dovnitř | značky před / za | zobáček | vztah k předchozímu |
|---|---|---|---|---|---|---|---|---|---|---|
| `r` | P1 #32 (162,7°) `r` (48 míst) | celá | 162,7°–164,2° | 3 / 219,2° | `k` 7/3 | `a` / `opaiin` | – / – | `a` -4,0° / `v r` +35,9° | P2 `v` -8,4° |  |
| `ar` | P4 #19 (85,9°) `ar` (20 míst) | celá | 85,9°–93,3° | 2 / 145,3° | `169v` 10/2 | `171` / `o` | `aros` `s` / – | `d 170 e f s y l k x l r 171` -51,4° / `o r y t l s d y` +38,8° | P2 `169v` +0,7° | jiný prstenec, -73,8°, -14 míst řady |
| `y` | P3 #15 (96,3°) `y` (46 míst) | celá | 96,3°–99,0° | 2 / 153,4° | `t` 11/2 | `s` / `chedaiin` | `t` `r` / `o` | `s` -5,2° / `k` +28,7° | P2 `169v` -7,3° | jiný prstenec, +8,0°, +1 míst řady |

### `sals`

| kus | odkud | část | úhel | ¼ / od čáry | řada | před / za | ven / dovnitř | značky před / za | zobáček | vztah k předchozímu |
|---|---|---|---|---|---|---|---|---|---|---|
| `s` | P1 #23 (96,2°) `s` (49 míst) | celá | 96,2°–98,8° | 2 / 153,2° | `t` 11/2 | `yty` / `y` | – / `t` `r` | `sh` -40,6° / `y` +3,5° | P2 `169v` -7,2° |  |
| `als` | P1 #28 (133,3°) `dkals` | konec 3–4 z 4 | 133,3°–141,9° | 3 / 193,3° | `o` 1/3 | `dshdy` / `oty` | – / `o` `l` | `s y` -36,6° / `a r` +25,8° | P2 `v` +17,4° | o +5 položek, +40,1°, +7 míst řady |

### `qor`

| kus | odkud | část | úhel | ¼ / od čáry | řada | před / za | ven / dovnitř | značky před / za | zobáček | vztah k předchozímu |
|---|---|---|---|---|---|---|---|---|---|---|
| `qo` | P1 #40 (222,3°) `qokar` | začátek 1–2 z 4 | 222,3°–231,4° | 4 / 282,6° | `d` 3/4 | `daram` / `okal` | – / `l` `d` `r` | `v r` -27,6° / `d o l` +25,4° | P2 `v` +8,6° |  |
| `r` | P2 #55 (229,9°, řada 4/4) `r` (48 míst) | celá | 229,9°–232,6° | 4 / 287,0° | `r` 4/4 | `d` / `v` | `qokar` / `dal` | – / – | P2 `v` +4,2° | jiný prstenec, stejný paprsek, +4,4°, +1 míst řady |

### `dary`

| kus | odkud | část | úhel | ¼ / od čáry | řada | před / za | ven / dovnitř | značky před / za | zobáček | vztah k předchozímu |
|---|---|---|---|---|---|---|---|---|---|---|
| `dar` | P4 #28 (160,6°) `dar` (7 míst) | celá | 160,6°–172,4° | 3 / 222,2° | `k` 7/3 | `y` / `teodar` | `deeodal` / – | `o r y t l s d y` -38,1° / `x s l` +115,5° | P3 `vo` +9,8° |  |
| `y` | P4 #27 (151,9°) `y` (46 míst) | celá | 151,9°–154,2° | 3 / 208,8° | `v` 5/3 | `d` / `dar` | – / `oparairdly` | `o r y t l s d` -31,4° / `x s l` +128,9° | P2 `v` +1,9° | sousední položka, -13,4°, -2 míst řady |

### `ykeol`

| kus | odkud | část | úhel | ¼ / od čáry | řada | před / za | ven / dovnitř | značky před / za | zobáček | vztah k předchozímu |
|---|---|---|---|---|---|---|---|---|---|---|
| `y` | P1 #24 (100,2°) `y` (46 míst) | celá | 100,2°–101,9° | 2 / 156,8° | `r` 12/2 | `s` / `daiir` | – / `r` | `s` -3,6° / `a r` +62,4° | P2 `169v` -10,8° |  |
| `ke` | P3 #24 (207,2°) `kedar` (20 míst) | začátek 1–2 z 4 | 207,2°–220,3° | 3 / 269,5° | `e` 16/3 | `sh` / `dal` | `y` `e` `172` `o` / `otodal` | `sh` -12,6° / `172` +21,4° | P1 `v` -17,4° | jiný prstenec, +112,7°, +21 míst řady |
| `ol` | S (196,0°) `olkeedal` (3 míst) | začátek 1–2 z 7 | 196,0°–226,0° | 3 / 266,7° | `e` 16/3 | – / – | `teodar` `otodal` / – | – / – | P1 `v` -14,7° | jiný prstenec, stejný paprsek, -2,8°, +0 míst řady |

### `saly`

| kus | odkud | část | úhel | ¼ / od čáry | řada | před / za | ven / dovnitř | značky před / za | zobáček | vztah k předchozímu |
|---|---|---|---|---|---|---|---|---|---|---|
| `saly` | P1 #2 (311,6°) `saly` | celá | 311,6°–321,0° | 1 / 12,0° | `l` 2/1 | `v` / `soeos` | `dairal` / `l` `d` | `v` -7,2° / `vs ar` +23,3° | P1 `v` -7,2° |  |

### `salf`

| kus | odkud | část | úhel | ¼ / od čáry | řada | před / za | ven / dovnitř | značky před / za | zobáček | vztah k předchozímu |
|---|---|---|---|---|---|---|---|---|---|---|
| `sal` | P1 #2 (311,6°) `saly` | začátek 1–2 z 3 | 311,6°–321,0° | 1 / 12,0° | `l` 2/1 | `v` / `soeos` | `dairal` / `l` `d` | `v` -7,2° / `vs ar` +23,3° | P1 `v` -7,2° |  |
| `f` | P2 #9 (348,0°, řada 9/1) `f` (12 míst) | celá | 348,0°–352,1° | 1 / 45,8° | `f` 9/1 | `m` / `169v` | `okees` `o` / `shes` | – / – | P2 `169v` +6,6° | jiný prstenec, +33,8°, +7 míst řady |

### `fary`

| kus | odkud | část | úhel | ¼ / od čáry | řada | před / za | ven / dovnitř | značky před / za | zobáček | vztah k předchozímu |
|---|---|---|---|---|---|---|---|---|---|---|
| `f` | P1 #15 (37,0°) `f` (12 míst) | celá | 37,0°–40,1° | 1 / 94,3° | `172` 17/1 | `defo` / `o` | – / `e` | `l m` -25,8° / `o` +2,5° | P2 `v` +26,6° |  |
| `ar` | P4 #19 (85,9°) `ar` (20 míst) | celá | 85,9°–93,3° | 2 / 145,3° | `169v` 10/2 | `171` / `o` | `aros` `s` / – | `d 170 e f s y l k x l r 171` -51,4° / `o r y t l s d y` +38,8° | P2 `169v` +0,7° | jiný prstenec, +51,0°, +10 míst řady |
| `y` | P3 #15 (96,3°) `y` (46 míst) | celá | 96,3°–99,0° | 2 / 153,4° | `t` 11/2 | `s` / `chedaiin` | `t` `r` / `o` | `s` -5,2° / `k` +28,7° | P2 `169v` -7,3° | jiný prstenec, +8,0°, +1 míst řady |

### `qotesy`

| kus | odkud | část | úhel | ¼ / od čáry | řada | před / za | ven / dovnitř | značky před / za | zobáček | vztah k předchozímu |
|---|---|---|---|---|---|---|---|---|---|---|
| `qo` | P1 #40 (222,3°) `qokar` | začátek 1–2 z 4 | 222,3°–231,4° | 4 / 282,6° | `d` 3/4 | `daram` / `okal` | – / `l` `d` `r` | `v r` -27,6° / `d o l` +25,4° | P2 `v` +8,6° |  |
| `t` | P2 #62 (264,4°, řada 11/4) `t` (17 míst) | celá | 264,4°–269,2° | 4 / 322,6° | `t` 11/4 | `169v` / `r` | `shkeal` / `aiin` `otal` | – / – | P2 `169v` -6,2° | jiný prstenec, +40,0°, +8 míst řady |
| `es` | P1 #46 (258,7°) `shkeal` (25 míst) | začátek 1–2 z 6, položka čtena `esekeal` | 258,7°–268,1° | 4 / 319,1° | `169v` 10/4 | `l` / `dydas` | – / `169v` `t` | `d o l` -11,1° / `o k` +22,6° | P2 `169v` -2,8° | jiný prstenec, stejný paprsek, -3,4°, -1 míst řady |
| `y` | P2 #66 (289,9°, řada 15/4) `y` (46 míst) | celá | 289,9°–291,9° | 4 / 346,7° | `y` 15/4 | `171` / `e` | `sher` / – | – / – | P3 `v` +3,0° | jiný prstenec, +27,6°, +5 míst řady |

### `ykaly`

| kus | odkud | část | úhel | ¼ / od čáry | řada | před / za | ven / dovnitř | značky před / za | zobáček | vztah k předchozímu |
|---|---|---|---|---|---|---|---|---|---|---|
| `y` | P1 #24 (100,2°) `y` (46 míst) | celá | 100,2°–101,9° | 2 / 156,8° | `r` 12/2 | `s` / `daiir` | – / `r` | `s` -3,6° / `a r` +62,4° | P2 `169v` -10,8° |  |
| `k` | P2 #24 (74,8°, řada 7/2) `k` (42 míst) | celá | 74,8°–77,4° | 2 / 131,8° | `k` 7/2 | `x` / `m` | – / `yf` | – / – | P2 `v` -10,9° | jiný prstenec, -25,0°, -5 míst řady |
| `aly` | P1 #2 (311,6°) `saly` (2 míst) | konec 2–3 z 3 | 311,6°–321,0° | 1 / 12,0° | `l` 2/1 | `v` / `soeos` | `dairal` / `l` `d` | `v` -7,2° / `vs ar` +23,3° | P1 `v` -7,2° | jiný prstenec, -119,8°, -22 míst řady |

### `doly`

| kus | odkud | část | úhel | ¼ / od čáry | řada | před / za | ven / dovnitř | značky před / za | zobáček | vztah k předchozímu |
|---|---|---|---|---|---|---|---|---|---|---|
| `d` | P1 #8 (353,9°) `d` (80 míst) | celá | 353,9°–355,4° | 1 / 50,4° | `169v` 10/1 | `o` / `soefchees` | – / `169v` | `o` -2,8° / `l m` +18,1° | P2 `169v` +2,0° |  |
| `o` | P3 #5 (355,6°) `o` (58 míst) | celá | 355,6°–358,1° | 1 / 52,6° | `169v` 10/1 | `shes` / `d` | `169v` / `d` | – / `d` +5,9° | P2 `169v` -0,1° | jiný prstenec, +2,2°, +0 míst řady |
| `ly` | S (135,0°) `okeely` (2 míst) | konec 5–6 z 6 | 135,0°–135,0° | 3 / 190,7° | `o` 1/3 | – / – | – / – | – / – | P2 `v` +20,0° | jiný prstenec, +138,2°, +25 míst řady |

### `saiin`

| kus | odkud | část | úhel | ¼ / od čáry | řada | před / za | ven / dovnitř | značky před / za | zobáček | vztah k předchozímu |
|---|---|---|---|---|---|---|---|---|---|---|
| `saiin` | P1 #51 (297,6°) `saiin` | celá | 297,6°–306,1° | 4 / 357,6° | `172` 17/4 | `sher` / `v` | – / `172` | `o k` -15,8° / – | P4 `v` +5,3° |  |

### `qokal`

| kus | odkud | část | úhel | ¼ / od čáry | řada | před / za | ven / dovnitř | značky před / za | zobáček | vztah k předchozímu |
|---|---|---|---|---|---|---|---|---|---|---|
| `qo` | P1 #40 (222,3°) `qokar` | začátek 1–2 z 4 | 222,3°–231,4° | 4 / 282,6° | `d` 3/4 | `daram` / `okal` | – / `l` `d` `r` | `v r` -27,6° / `d o l` +25,4° | P2 `v` +8,6° |  |
| `kal` | P1 #41 (233,3°) `okal` (4 míst) | konec 2–3 z 3 | 233,3°–239,1° | 4 / 291,9° | `v` 5/4 | `qokar` / `okal` | – / `v` `x` | `v r` -36,9° / `d o l` +16,0° | P2 `v` -0,7° | sousední položka, +9,3°, +2 míst řady |

### `qolsa`

| kus | odkud | část | úhel | ¼ / od čáry | řada | před / za | ven / dovnitř | značky před / za | zobáček | vztah k předchozímu |
|---|---|---|---|---|---|---|---|---|---|---|
| `qo` | P1 #40 (222,3°) `qokar` | začátek 1–2 z 4 | 222,3°–231,4° | 4 / 282,6° | `d` 3/4 | `daram` / `okal` | – / `l` `d` `r` | `v r` -27,6° / `d o l` +25,4° | P2 `v` +8,6° |  |
| `l` | P2 #53 (222,3°, řada 2/4) `l` (18 míst) | celá | 222,3°–224,2° | 4 / 278,9° | `l` 2/4 | `o` / `d` | `qokar` / `dal` | – / – | P2 `v` +12,3° | jiný prstenec, stejný paprsek, -3,6°, -1 míst řady |
| `s` | P4 #34 (280,1°) `s` (49 míst) | celá | 280,1°–283,9° | 4 / 337,7° | `171` 14/4 | `x` / `l` | `daro` / `otardaly` | `x` -7,0° / `l` +4,2° | P3 `v` +12,0° | jiný prstenec, +58,7°, +12 míst řady |
| `a` | P1 #31 (158,6°) `a` (2 míst) | celá | 158,6°–160,3° | 3 / 215,2° | `x` 6/3 | `pchchy` / `r` | – / `x` | `s y` -58,4° / `r` +4,0° | P2 `v` -4,4° | jiný prstenec, -122,5°, -25 míst řady |

### `raral`

| kus | odkud | část | úhel | ¼ / od čáry | řada | před / za | ven / dovnitř | značky před / za | zobáček | vztah k předchozímu |
|---|---|---|---|---|---|---|---|---|---|---|
| `r` | P1 #32 (162,7°) `r` (48 míst) | celá | 162,7°–164,2° | 3 / 219,2° | `k` 7/3 | `a` / `opaiin` | – / – | `a` -4,0° / `v r` +35,9° | P2 `v` -8,4° |  |
| `aral` | S (57,0°) `aralarar` | začátek 1–2 z 4 | 57,0°–57,0° | 2 / 112,7° | `d` 3/2 | – / – | `x` / – | – / – | P2 `v` +8,2° | jiný prstenec, -106,4°, -21 míst řady |

### `pdaiin`

| kus | odkud | část | úhel | ¼ / od čáry | řada | před / za | ven / dovnitř | značky před / za | zobáček | vztah k předchozímu |
|---|---|---|---|---|---|---|---|---|---|---|
| `p` | P2 #43 (172,7°, řada 9/3) `p` (5 míst) | celá | 172,7°–177,8° | 3 / 230,9° | `p` 9/3 | `m` / `169v` | `opaiin` `dal` / `vo` | – / – | P3 `vo` +1,1° |  |
| `daiin` | P3 #27 (242,2°) `daiin` (3 míst) | celá | 242,2°–253,3° | 4 / 303,5° | `m` 8/4 | `172` / `aiin` | `k` `m` `p` / `sheky` `oteeody` | `172` -12,6° / `v` +46,2° | P2 `v` -12,3° | jiný prstenec, +72,6°, +16 míst řady |

### `oteedy`

| kus | odkud | část | úhel | ¼ / od čáry | řada | před / za | ven / dovnitř | značky před / za | zobáček | vztah k předchozímu |
|---|---|---|---|---|---|---|---|---|---|---|
| `ot` | P1 #26 (114,1°) `otey` (8 míst) | začátek 1–2 z 4 | 114,1°–119,9° | 2 / 172,7° | `171` 14/2 | `daiir` / `dshdy` | – / `171` `y` | `s y` -15,9° / `a r` +46,4° | P2 `169v` -26,7° |  |
| `eedy` | P1 #27 (123,0°) `dshdy` (3 míst) | konec 3–6 z 6, položka čtena `dseedy` | 123,0°–130,3° | 2 / 182,4° | `e` 16/2 | `otey` / `dkals` | – / `e` `172` | `s y` -25,6° / `a r` +36,8° | P2 `v` +28,4° | sousední položka, +9,7°, +2 míst řady |

### `opchedy`

| kus | odkud | část | úhel | ¼ / od čáry | řada | před / za | ven / dovnitř | značky před / za | zobáček | vztah k předchozímu |
|---|---|---|---|---|---|---|---|---|---|---|
| `op` | P1 #33 (166,1°) `opaiin` (2 míst) | začátek 1–2 z 3 | 166,1°–174,7° | 3 / 226,1° | `m` 8/3 | `r` / `dal` | – / `k` `m` `p` | `a r` -7,0° / `v r` +28,9° | P3 `vo` +5,9° |  |
| `ee` | P3 #18 (130,9°) `chety` (83 míst) | začátek 1–2 z 5 | 130,9°–141,6° | 3 / 192,0° | `o` 1/3 | `k` / `x` | `172` `o` `l` / `s` | `k` -10,0° / `x` +12,4° | P2 `v` +18,8° | jiný prstenec, -34,1°, -7 míst řady |
| `edy` | P1 #27 (123,0°) `dshdy` (6 míst) | konec 4–6 z 6, položka čtena `dseedy` | 123,0°–130,3° | 2 / 182,4° | `e` 16/2 | `otey` / `dkals` | – / `e` `172` | `s y` -25,6° / `a r` +36,8° | P2 `v` +28,4° | jiný prstenec, -9,6°, -2 míst řady |

### `chap`

| kus | odkud | část | úhel | ¼ / od čáry | řada | před / za | ven / dovnitř | značky před / za | zobáček | vztah k předchozímu |
|---|---|---|---|---|---|---|---|---|---|---|
| `ee` | P1 #46 (258,7°) `shkeal` (83 míst) | začátek 1–2 z 6, položka čtena `eeskeal` | 258,7°–268,1° | 4 / 319,1° | `169v` 10/4 | `l` / `dydas` | – / `169v` `t` | `d o l` -11,1° / `o k` +22,6° | P2 `169v` -2,8° |  |
| `a` | P1 #31 (158,6°) `a` (2 míst) | celá | 158,6°–160,3° | 3 / 215,2° | `x` 6/3 | `pchchy` / `r` | – / `x` | `s y` -58,4° / `r` +4,0° | P2 `v` -4,4° | o -15 položek, -104,0°, -21 míst řady |
| `p` | P2 #43 (172,7°, řada 9/3) `p` (5 míst) | celá | 172,7°–177,8° | 3 / 230,9° | `p` 9/3 | `m` / `169v` | `opaiin` `dal` / `vo` | – / – | P3 `vo` +1,1° | jiný prstenec, +15,8°, +3 míst řady |

### `chefchy`

| kus | odkud | část | úhel | ¼ / od čáry | řada | před / za | ven / dovnitř | značky před / za | zobáček | vztah k předchozímu |
|---|---|---|---|---|---|---|---|---|---|---|
| `ee` | P1 #46 (258,7°) `shkeal` (83 míst) | začátek 1–2 z 6, položka čtena `eeskeal` | 258,7°–268,1° | 4 / 319,1° | `169v` 10/4 | `l` / `dydas` | – / `169v` `t` | `d o l` -11,1° / `o k` +22,6° | P2 `169v` -2,8° |  |
| `ef` | S (224,0°) `ocfhor` (4 míst) | uvnitř 2–3 z 6, položka čtena `oefeor` | 224,0°–224,0° | 4 / 279,7° | `l` 2/4 | – / – | `otodal` / – | – / – | P2 `v` +11,5° | jiný prstenec, -39,4°, -8 míst řady |
| `eey` | P1 #38 (202,3°) `okeey` (3 míst) | konec 3–5 z 5 | 202,3°–209,3° | 3 / 261,5° | `y` 15/3 | `r` / `daram` | – / `171` `y` | `v r` -6,5° / `d o l` +46,5° | P1 `v` -9,5° | jiný prstenec, -18,2°, -4 míst řady |

### `shddy`

| kus | odkud | část | úhel | ¼ / od čáry | řada | před / za | ven / dovnitř | značky před / za | zobáček | vztah k předchozímu |
|---|---|---|---|---|---|---|---|---|---|---|
| `deeddy` | P1 #27 (123,0°) `dshdy` | celá, položka čtena `deeddy` | 123,0°–130,3° | 2 / 182,4° | `e` 16/2 | `otey` / `dkals` | – / `e` `172` | `s y` -25,6° / `a r` +36,8° | P2 `v` +28,4° |  |

### `ypches`

| kus | odkud | část | úhel | ¼ / od čáry | řada | před / za | ven / dovnitř | značky před / za | zobáček | vztah k předchozímu |
|---|---|---|---|---|---|---|---|---|---|---|
| `y` | P1 #24 (100,2°) `y` (46 míst) | celá | 100,2°–101,9° | 2 / 156,8° | `r` 12/2 | `s` / `daiir` | – / `r` | `s` -3,6° / `a r` +62,4° | P2 `169v` -10,8° |  |
| `pe` | P1 #30 (148,3°) `pchchy` | začátek 1–2 z 6 | 148,3°–156,2° | 3 / 208,0° | `r` 4/3 | `oty` / `a` | – / `r` `v` | `s y` -51,2° / `a r` +11,1° | P2 `v` +2,7° | o +6 položek, +51,2°, +9 míst řady |
| `ees` | P4 #31 (228,8°) `sheky` (15 míst) | začátek 1–3 z 6, položka čtena `eeseky` | 228,8°–243,8° | 4 / 292,1° | `v` 5/4 | `otodal` / `oteeody` | `dal` `172` `daiin` / – | `o r y t l s d y` -107,9° / `x s l` +45,6° | P2 `v` -0,8° | jiný prstenec, +84,0°, +18 míst řady |

### `cholpchd`

| kus | odkud | část | úhel | ¼ / od čáry | řada | před / za | ven / dovnitř | značky před / za | zobáček | vztah k předchozímu |
|---|---|---|---|---|---|---|---|---|---|---|
| `eeol` | P3 #10 (32,1°) `lkeeol` | konec 3–6 z 6 | 32,1°–45,9° | 1 / 94,7° | `172` 17/1 | `o` / `dkedar` | `e` `172` / `y` `l` `k` | `l o` -11,3° / `yf` +31,9° | P2 `v` +26,2° |  |
| `pe` | P1 #30 (148,3°) `pchchy` | začátek 1–2 z 6 | 148,3°–156,2° | 3 / 208,0° | `r` 4/3 | `oty` / `a` | – / `r` `v` | `s y` -51,2° / `a r` +11,1° | P2 `v` +2,7° | jiný prstenec, +113,3°, +21 míst řady |
| `ed` | P4 #31 (228,8°) `sheky` (25 míst) | začátek 1–2 z 6, položka čtena `edeeky` | 228,8°–243,8° | 4 / 292,1° | `v` 5/4 | `otodal` / `oteeody` | `dal` `172` `daiin` / – | `o r y t l s d y` -107,9° / `x s l` +45,6° | P2 `v` -0,8° | jiný prstenec, +84,0°, +18 míst řady |

### `okedals`

| kus | odkud | část | úhel | ¼ / od čáry | řada | před / za | ven / dovnitř | značky před / za | zobáček | vztah k předchozímu |
|---|---|---|---|---|---|---|---|---|---|---|
| `ok` | P1 #6 (343,6°) `okees` (9 míst) | začátek 1–2 z 5 | 343,6°–350,1° | 1 / 42,6° | `m` 8/1 | `ar` / `o` | – / `m` `f` | `vs ar` -7,3° / `o d` +7,8° | P2 `169v` +9,8° |  |
| `ed` | P3 #4 (344,1°) `shes` (25 míst) | začátek 1–2 z 5, položka čtena `edees` | 344,1°–353,1° | 1 / 44,3° | `f` 9/1 | `ofchey` / `o` | `m` `f` / `aiin` `d` | – / `o d` +14,1° | P2 `169v` +8,1° | jiný prstenec, stejný paprsek, +1,8°, +1 míst řady |
| `als` | P1 #28 (133,3°) `dkals` | konec 3–4 z 4 | 133,3°–141,9° | 3 / 193,3° | `o` 1/3 | `dshdy` / `oty` | – / `o` `l` | `s y` -36,6° / `a r` +25,8° | P2 `v` +17,4° | jiný prstenec, +149,0°, +26 míst řady |

### `sair`

| kus | odkud | část | úhel | ¼ / od čáry | řada | před / za | ven / dovnitř | značky před / za | zobáček | vztah k předchozímu |
|---|---|---|---|---|---|---|---|---|---|---|
| `s` | P1 #23 (96,2°) `s` (49 míst) | celá | 96,2°–98,8° | 2 / 153,2° | `t` 11/2 | `yty` / `y` | – / `t` `r` | `sh` -40,6° / `y` +3,5° | P2 `169v` -7,2° |  |
| `air` | S (124,0°) `oparairdly` (2 míst) | uvnitř 4 z 7 | 124,0°–156,0° | 3 / 195,7° | `l` 2/3 | – / – | `t` `l` `s` `d` `y` / – | – / – | P2 `v` +15,0° | jiný prstenec, +42,5°, +8 míst řady |

### `shekey`

| kus | odkud | část | úhel | ¼ / od čáry | řada | před / za | ven / dovnitř | značky před / za | zobáček | vztah k předchozímu |
|---|---|---|---|---|---|---|---|---|---|---|
| `deee` | P1 #50 (289,0°) `sher` (3 míst) | začátek 1–4 z 5, položka čtena `deeer` | 289,0°–295,9° | 4 / 348,1° | `y` 15/4 | `k` / `saiin` | – / `y` `e` | `o k` -6,4° / – | P3 `v` +1,6° |  |
| `key` | P1 #13 (21,8°) `okey` | konec 2–4 z 4 | 21,8°–26,9° | 1 / 80,0° | `171` 14/1 | `sos` / `defo` | – / `171` | `l m` -11,6° / `f o` +16,8° | P2 `169v` -27,6° | o +14 položek, +91,9°, +16 míst řady |

### `qokeedar`

| kus | odkud | část | úhel | ¼ / od čáry | řada | před / za | ven / dovnitř | značky před / za | zobáček | vztah k předchozímu |
|---|---|---|---|---|---|---|---|---|---|---|
| `qok` | P1 #40 (222,3°) `qokar` | začátek 1–3 z 4 | 222,3°–231,4° | 4 / 282,6° | `d` 3/4 | `daram` / `okal` | – / `l` `d` `r` | `v r` -27,6° / `d o l` +25,4° | P2 `v` +8,6° |  |
| `ee` | P4 #31 (228,8°) `sheky` (83 míst) | začátek 1–2 z 6, položka čtena `eeseky` | 228,8°–243,8° | 4 / 292,1° | `v` 5/4 | `otodal` / `oteeody` | `dal` `172` `daiin` / – | `o r y t l s d y` -107,9° / `x s l` +45,6° | P2 `v` -0,8° | jiný prstenec, stejný paprsek, +9,5°, +2 míst řady |
| `dar` | P4 #28 (160,6°) `dar` (7 míst) | celá | 160,6°–172,4° | 3 / 222,2° | `k` 7/3 | `y` / `teodar` | `deeodal` / – | `o r y t l s d y` -38,1° / `x s l` +115,5° | P3 `vo` +9,8° | o -3 položek, -69,8°, -15 míst řady |

### `okal`

| kus | odkud | část | úhel | ¼ / od čáry | řada | před / za | ven / dovnitř | značky před / za | zobáček | vztah k předchozímu |
|---|---|---|---|---|---|---|---|---|---|---|
| `okal` | P1 #41 (233,3°) `okal` (2 míst) | celá | 233,3°–239,1° | 4 / 291,9° | `v` 5/4 | `qokar` / `okal` | – / `v` `x` | `v r` -36,9° / `d o l` +16,0° | P2 `v` -0,7° |  |

### `okedy`

| kus | odkud | část | úhel | ¼ / od čáry | řada | před / za | ven / dovnitř | značky před / za | zobáček | vztah k předchozímu |
|---|---|---|---|---|---|---|---|---|---|---|
| `ok` | P1 #6 (343,6°) `okees` (9 míst) | začátek 1–2 z 5 | 343,6°–350,1° | 1 / 42,6° | `m` 8/1 | `ar` / `o` | – / `m` `f` | `vs ar` -7,3° / `o d` +7,8° | P2 `169v` +9,8° |  |
| `edy` | P1 #27 (123,0°) `dshdy` (6 míst) | konec 4–6 z 6, položka čtena `dseedy` | 123,0°–130,3° | 2 / 182,4° | `e` 16/2 | `otey` / `dkals` | – / `e` `172` | `s y` -25,6° / `a r` +36,8° | P2 `v` +28,4° | o +21 položek, +139,8°, +25 míst řady |

### `qokeedy`

| kus | odkud | část | úhel | ¼ / od čáry | řada | před / za | ven / dovnitř | značky před / za | zobáček | vztah k předchozímu |
|---|---|---|---|---|---|---|---|---|---|---|
| `qok` | P1 #40 (222,3°) `qokar` | začátek 1–3 z 4 | 222,3°–231,4° | 4 / 282,6° | `d` 3/4 | `daram` / `okal` | – / `l` `d` `r` | `v r` -27,6° / `d o l` +25,4° | P2 `v` +8,6° |  |
| `eedy` | P1 #27 (123,0°) `dshdy` (3 míst) | konec 3–6 z 6, položka čtena `dseedy` | 123,0°–130,3° | 2 / 182,4° | `e` 16/2 | `otey` / `dkals` | – / `e` `172` | `s y` -25,6° / `a r` +36,8° | P2 `v` +28,4° | o -13 položek, -100,2°, -21 míst řady |

### `qokshd`

| kus | odkud | část | úhel | ¼ / od čáry | řada | před / za | ven / dovnitř | značky před / za | zobáček | vztah k předchozímu |
|---|---|---|---|---|---|---|---|---|---|---|
| `qok` | P1 #40 (222,3°) `qokar` | začátek 1–3 z 4 | 222,3°–231,4° | 4 / 282,6° | `d` 3/4 | `daram` / `okal` | – / `l` `d` `r` | `v r` -27,6° / `d o l` +25,4° | P2 `v` +8,6° |  |
| `deed` | P1 #27 (123,0°) `dshdy` (2 míst) | začátek 1–4 z 6, položka čtena `deeddy` | 123,0°–130,3° | 2 / 182,4° | `e` 16/2 | `otey` / `dkals` | – / `e` `172` | `s y` -25,6° / `a r` +36,8° | P2 `v` +28,4° | o -13 položek, -100,2°, -21 míst řady |

### `ykshedy`

| kus | odkud | část | úhel | ¼ / od čáry | řada | před / za | ven / dovnitř | značky před / za | zobáček | vztah k předchozímu |
|---|---|---|---|---|---|---|---|---|---|---|
| `y` | P1 #24 (100,2°) `y` (46 míst) | celá | 100,2°–101,9° | 2 / 156,8° | `r` 12/2 | `s` / `daiir` | – / `r` | `s` -3,6° / `a r` +62,4° | P2 `169v` -10,8° |  |
| `ke` | P3 #24 (207,2°) `kedar` (20 míst) | začátek 1–2 z 4 | 207,2°–220,3° | 3 / 269,5° | `e` 16/3 | `sh` / `dal` | `y` `e` `172` `o` / `otodal` | `sh` -12,6° / `172` +21,4° | P1 `v` -17,4° | jiný prstenec, +112,7°, +21 míst řady |
| `deedy` | P1 #27 (123,0°) `dshdy` | konec 2–6 z 6, položka čtena `ddeedy` | 123,0°–130,3° | 2 / 182,4° | `e` 16/2 | `otey` / `dkals` | – / `e` `172` | `s y` -25,6° / `a r` +36,8° | P2 `v` +28,4° | jiný prstenec, -87,1°, -17 míst řady, stejné místo řady v jiné čtvrtině |

### `chady`

| kus | odkud | část | úhel | ¼ / od čáry | řada | před / za | ven / dovnitř | značky před / za | zobáček | vztah k předchozímu |
|---|---|---|---|---|---|---|---|---|---|---|
| `ee` | P1 #46 (258,7°) `shkeal` (83 míst) | začátek 1–2 z 6, položka čtena `eeskeal` | 258,7°–268,1° | 4 / 319,1° | `169v` 10/4 | `l` / `dydas` | – / `169v` `t` | `d o l` -11,1° / `o k` +22,6° | P2 `169v` -2,8° |  |
| `a` | P1 #31 (158,6°) `a` (2 míst) | celá | 158,6°–160,3° | 3 / 215,2° | `x` 6/3 | `pchchy` / `r` | – / `x` | `s y` -58,4° / `r` +4,0° | P2 `v` -4,4° | o -15 položek, -104,0°, -21 míst řady |
| `dy` | P1 #35 (182,7°) `karody` (13 míst) | konec 4–5 z 5 | 182,7°–192,2° | 3 / 243,2° | `t` 11/3 | `dal` / `v` | – / `169v` `t` `r` | `a r` -24,0° / `v r` +11,9° | P2 `169v` -6,7° | o +4 položek, +28,0°, +5 míst řady |

### `cthdy`

| kus | odkud | část | úhel | ¼ / od čáry | řada | před / za | ven / dovnitř | značky před / za | zobáček | vztah k předchozímu |
|---|---|---|---|---|---|---|---|---|---|---|
| `te` | P3 #22 (181,9°) `tchor` (5 míst) | začátek 1–2 z 5 | 181,9°–196,2° | 3 / 244,8° | `r` 12/3 | `vo` / `sh` | `169v` `t` `r` `170` / `teodar` | `vo` -12,7° / `sh` +12,1° | P1 `v` +7,3° |  |
| `edy` | P1 #27 (123,0°) `dshdy` (6 míst) | konec 4–6 z 6, položka čtena `dseedy` | 123,0°–130,3° | 2 / 182,4° | `e` 16/2 | `otey` / `dkals` | – / `e` `172` | `s y` -25,6° / `a r` +36,8° | P2 `v` +28,4° | jiný prstenec, -62,4°, -13 míst řady |

### `qokees`

| kus | odkud | část | úhel | ¼ / od čáry | řada | před / za | ven / dovnitř | značky před / za | zobáček | vztah k předchozímu |
|---|---|---|---|---|---|---|---|---|---|---|
| `qo` | P1 #40 (222,3°) `qokar` | začátek 1–2 z 4 | 222,3°–231,4° | 4 / 282,6° | `d` 3/4 | `daram` / `okal` | – / `l` `d` `r` | `v r` -27,6° / `d o l` +25,4° | P2 `v` +8,6° |  |
| `kees` | P1 #6 (343,6°) `okees` | konec 2–5 z 5 | 343,6°–350,1° | 1 / 42,6° | `m` 8/1 | `ar` / `o` | – / `m` `f` | `vs ar` -7,3° / `o d` +7,8° | P2 `169v` +9,8° | o +17 položek, +120,0°, +22 míst řady |

### `cheeo`

| kus | odkud | část | úhel | ¼ / od čáry | řada | před / za | ven / dovnitř | značky před / za | zobáček | vztah k předchozímu |
|---|---|---|---|---|---|---|---|---|---|---|
| `ee` | P1 #46 (258,7°) `shkeal` (83 míst) | začátek 1–2 z 6, položka čtena `eeskeal` | 258,7°–268,1° | 4 / 319,1° | `169v` 10/4 | `l` / `dydas` | – / `169v` `t` | `d o l` -11,1° / `o k` +22,6° | P2 `169v` -2,8° |  |
| `eeo` | P4 #32 (248,8°) `oteeody` (6 míst) | uvnitř 3–5 z 7 | 248,8°–269,0° | 4 / 314,6° | `169v` 10/4 | `sheky` / `x` | `daiin` `aiin` `otal` / `otardaly` | `o r y t l s d y` -130,5° / `x s l` +23,0° | P2 `169v` +1,7° | jiný prstenec, stejný paprsek, -4,5°, +0 míst řady |

### `okchody`

| kus | odkud | část | úhel | ¼ / od čáry | řada | před / za | ven / dovnitř | značky před / za | zobáček | vztah k předchozímu |
|---|---|---|---|---|---|---|---|---|---|---|
| `ok` | P1 #6 (343,6°) `okees` (9 míst) | začátek 1–2 z 5 | 343,6°–350,1° | 1 / 42,6° | `m` 8/1 | `ar` / `o` | – / `m` `f` | `vs ar` -7,3° / `o d` +7,8° | P2 `169v` +9,8° |  |
| `eeody` | P4 #32 (248,8°) `oteeody` | konec 3–7 z 7 | 248,8°–269,0° | 4 / 314,6° | `169v` 10/4 | `sheky` / `x` | `daiin` `aiin` `otal` / `otardaly` | `o r y t l s d y` -130,5° / `x s l` +23,0° | P2 `169v` +1,7° | jiný prstenec, -87,9°, -15 míst řady |

### `chekeey`

| kus | odkud | část | úhel | ¼ / od čáry | řada | před / za | ven / dovnitř | značky před / za | zobáček | vztah k předchozímu |
|---|---|---|---|---|---|---|---|---|---|---|
| `eee` | P3 #16 (102,4°) `chedaiin` (16 míst) | začátek 1–3 z 5 | 102,4°–120,0° | 2 / 166,9° | `171` 14/2 | `y` / `k` | `170` `171` `y` / `r` `y` `t` | `s y` -13,5° / `k` +15,1° | P2 `169v` -20,9° |  |
| `keey` | P1 #38 (202,3°) `okeey` | konec 2–5 z 5 | 202,3°–209,3° | 3 / 261,5° | `y` 15/3 | `r` / `daram` | – / `171` `y` | `v r` -6,5° / `d o l` +46,5° | P1 `v` -9,5° | jiný prstenec, +94,6°, +18 míst řady |

### `chedy`

| kus | odkud | část | úhel | ¼ / od čáry | řada | před / za | ven / dovnitř | značky před / za | zobáček | vztah k předchozímu |
|---|---|---|---|---|---|---|---|---|---|---|
| `ee` | P1 #46 (258,7°) `shkeal` (83 míst) | začátek 1–2 z 6, položka čtena `eeskeal` | 258,7°–268,1° | 4 / 319,1° | `169v` 10/4 | `l` / `dydas` | – / `169v` `t` | `d o l` -11,1° / `o k` +22,6° | P2 `169v` -2,8° |  |
| `edy` | P1 #27 (123,0°) `dshdy` (6 míst) | konec 4–6 z 6, položka čtena `dseedy` | 123,0°–130,3° | 2 / 182,4° | `e` 16/2 | `otey` / `dkals` | – / `e` `172` | `s y` -25,6° / `a r` +36,8° | P2 `v` +28,4° | o -19 položek, -136,8°, -28 míst řady |

### `chckhy`

| kus | odkud | část | úhel | ¼ / od čáry | řada | před / za | ven / dovnitř | značky před / za | zobáček | vztah k předchozímu |
|---|---|---|---|---|---|---|---|---|---|---|
| `ee` | P1 #46 (258,7°) `shkeal` (83 míst) | začátek 1–2 z 6, položka čtena `eeskeal` | 258,7°–268,1° | 4 / 319,1° | `169v` 10/4 | `l` / `dydas` | – / `169v` `t` | `d o l` -11,1° / `o k` +22,6° | P2 `169v` -2,8° |  |
| `eeky` | P4 #31 (228,8°) `sheky` (6 míst) | konec 3–6 z 6, položka čtena `seeeky` | 228,8°–243,8° | 4 / 292,1° | `v` 5/4 | `otodal` / `oteeody` | `dal` `172` `daiin` / – | `o r y t l s d y` -107,9° / `x s l` +45,6° | P2 `v` -0,8° | jiný prstenec, -27,1°, -5 míst řady |

### `shdy`

| kus | odkud | část | úhel | ¼ / od čáry | řada | před / za | ven / dovnitř | značky před / za | zobáček | vztah k předchozímu |
|---|---|---|---|---|---|---|---|---|---|---|
| `deedy` | P1 #27 (123,0°) `dshdy` | konec 2–6 z 6, položka čtena `ddeedy` | 123,0°–130,3° | 2 / 182,4° | `e` 16/2 | `otey` / `dkals` | – / `e` `172` | `s y` -25,6° / `a r` +36,8° | P2 `v` +28,4° |  |

### `qotedy`

| kus | odkud | část | úhel | ¼ / od čáry | řada | před / za | ven / dovnitř | značky před / za | zobáček | vztah k předchozímu |
|---|---|---|---|---|---|---|---|---|---|---|
| `qo` | P1 #40 (222,3°) `qokar` | začátek 1–2 z 4 | 222,3°–231,4° | 4 / 282,6° | `d` 3/4 | `daram` / `okal` | – / `l` `d` `r` | `v r` -27,6° / `d o l` +25,4° | P2 `v` +8,6° |  |
| `te` | P3 #22 (181,9°) `tchor` (5 míst) | začátek 1–2 z 5 | 181,9°–196,2° | 3 / 244,8° | `r` 12/3 | `vo` / `sh` | `169v` `t` `r` `170` / `teodar` | `vo` -12,7° / `sh` +12,1° | P1 `v` +7,3° | jiný prstenec, -37,8°, -8 míst řady |
| `dy` | P1 #35 (182,7°) `karody` (13 míst) | konec 4–5 z 5 | 182,7°–192,2° | 3 / 243,2° | `t` 11/3 | `dal` / `v` | – / `169v` `t` `r` | `a r` -24,0° / `v r` +11,9° | P2 `169v` -6,7° | jiný prstenec, stejný paprsek, -1,6°, -1 míst řady |

### `chdy`

| kus | odkud | část | úhel | ¼ / od čáry | řada | před / za | ven / dovnitř | značky před / za | zobáček | vztah k předchozímu |
|---|---|---|---|---|---|---|---|---|---|---|
| `eedy` | P1 #27 (123,0°) `dshdy` (3 míst) | konec 3–6 z 6, položka čtena `dseedy` | 123,0°–130,3° | 2 / 182,4° | `e` 16/2 | `otey` / `dkals` | – / `e` `172` | `s y` -25,6° / `a r` +36,8° | P2 `v` +28,4° |  |

### `qotedal`

| kus | odkud | část | úhel | ¼ / od čáry | řada | před / za | ven / dovnitř | značky před / za | zobáček | vztah k předchozímu |
|---|---|---|---|---|---|---|---|---|---|---|
| `qo` | P1 #40 (222,3°) `qokar` | začátek 1–2 z 4 | 222,3°–231,4° | 4 / 282,6° | `d` 3/4 | `daram` / `okal` | – / `l` `d` `r` | `v r` -27,6° / `d o l` +25,4° | P2 `v` +8,6° |  |
| `te` | P3 #22 (181,9°) `tchor` (5 míst) | začátek 1–2 z 5 | 181,9°–196,2° | 3 / 244,8° | `r` 12/3 | `vo` / `sh` | `169v` `t` `r` `170` / `teodar` | `vo` -12,7° / `sh` +12,1° | P1 `v` +7,3° | jiný prstenec, -37,8°, -8 míst řady |
| `dal` | P1 #34 (176,6°) `dal` (7 míst) | celá | 176,6°–180,7° | 3 / 234,4° | `169v` 10/3 | `opaiin` / `karody` | – / `p` `169v` | `a r` -15,2° / `v r` +20,7° | P2 `169v` +2,1° | jiný prstenec, -10,4°, -2 míst řady |

### `chcpheor`

| kus | odkud | část | úhel | ¼ / od čáry | řada | před / za | ven / dovnitř | značky před / za | zobáček | vztah k předchozímu |
|---|---|---|---|---|---|---|---|---|---|---|
| `eee` | P3 #16 (102,4°) `chedaiin` (16 míst) | začátek 1–3 z 5 | 102,4°–120,0° | 2 / 166,9° | `171` 14/2 | `y` / `k` | `170` `171` `y` / `r` `y` `t` | `s y` -13,5° / `k` +15,1° | P2 `169v` -20,9° |  |
| `pe` | P1 #30 (148,3°) `pchchy` | začátek 1–2 z 6 | 148,3°–156,2° | 3 / 208,0° | `r` 4/3 | `oty` / `a` | – / `r` `v` | `s y` -51,2° / `a r` +11,1° | P2 `v` +2,7° | jiný prstenec, +41,1°, +7 míst řady |
| `eor` | P3 #22 (181,9°) `tchor` (3 míst) | konec 3–5 z 5 | 181,9°–196,2° | 3 / 244,8° | `r` 12/3 | `vo` / `sh` | `169v` `t` `r` `170` / `teodar` | `vo` -12,7° / `sh` +12,1° | P1 `v` +7,3° | jiný prstenec, +36,8°, +8 míst řady |

### `ykady`

| kus | odkud | část | úhel | ¼ / od čáry | řada | před / za | ven / dovnitř | značky před / za | zobáček | vztah k předchozímu |
|---|---|---|---|---|---|---|---|---|---|---|
| `y` | P1 #24 (100,2°) `y` (46 míst) | celá | 100,2°–101,9° | 2 / 156,8° | `r` 12/2 | `s` / `daiir` | – / `r` | `s` -3,6° / `a r` +62,4° | P2 `169v` -10,8° |  |
| `k` | P2 #24 (74,8°, řada 7/2) `k` (42 míst) | celá | 74,8°–77,4° | 2 / 131,8° | `k` 7/2 | `x` / `m` | – / `yf` | – / – | P2 `v` -10,9° | jiný prstenec, -25,0°, -5 míst řady |
| `a` | P1 #31 (158,6°) `a` (2 míst) | celá | 158,6°–160,3° | 3 / 215,2° | `x` 6/3 | `pchchy` / `r` | – / `x` | `s y` -58,4° / `r` +4,0° | P2 `v` -4,4° | jiný prstenec, +83,4°, +16 míst řady |
| `dy` | P1 #35 (182,7°) `karody` (13 míst) | konec 4–5 z 5 | 182,7°–192,2° | 3 / 243,2° | `t` 11/3 | `dal` / `v` | – / `169v` `t` `r` | `a r` -24,0° / `v r` +11,9° | P2 `169v` -6,7° | o +4 položek, +28,0°, +5 míst řady |

### `dar`

| kus | odkud | část | úhel | ¼ / od čáry | řada | před / za | ven / dovnitř | značky před / za | zobáček | vztah k předchozímu |
|---|---|---|---|---|---|---|---|---|---|---|
| `dar` | P4 #28 (160,6°) `dar` (7 míst) | celá | 160,6°–172,4° | 3 / 222,2° | `k` 7/3 | `y` / `teodar` | `deeodal` / – | `o r y t l s d y` -38,1° / `x s l` +115,5° | P3 `vo` +9,8° |  |

### `qotey`

| kus | odkud | část | úhel | ¼ / od čáry | řada | před / za | ven / dovnitř | značky před / za | zobáček | vztah k předchozímu |
|---|---|---|---|---|---|---|---|---|---|---|
| `qo` | P1 #40 (222,3°) `qokar` | začátek 1–2 z 4 | 222,3°–231,4° | 4 / 282,6° | `d` 3/4 | `daram` / `okal` | – / `l` `d` `r` | `v r` -27,6° / `d o l` +25,4° | P2 `v` +8,6° |  |
| `tey` | P3 #2 (316,6°) `otey` (2 míst) | konec 2–4 z 4 | 316,6°–325,9° | 1 / 17,0° | `d` 3/1 | `daiin` / `ofchey` | `d` `r` / `l` `r` | – / `o d` +41,5° | P2 `v` +8,5° | jiný prstenec, +94,4°, +17 míst řady, stejné místo řady v jiné čtvrtině |

### `kolar`

| kus | odkud | část | úhel | ¼ / od čáry | řada | před / za | ven / dovnitř | značky před / za | zobáček | vztah k předchozímu |
|---|---|---|---|---|---|---|---|---|---|---|
| `kal` | P1 #41 (233,3°) `okal` (4 míst) | konec 2–3 z 3 | 233,3°–239,1° | 4 / 291,9° | `v` 5/4 | `qokar` / `okal` | – / `v` `x` | `v r` -36,9° / `d o l` +16,0° | P2 `v` -0,7° |  |
| `ar` | P4 #19 (85,9°) `ar` (20 míst) | celá | 85,9°–93,3° | 2 / 145,3° | `169v` 10/2 | `171` / `o` | `aros` `s` / – | `d 170 e f s y l k x l r 171` -51,4° / `o r y t l s d y` +38,8° | P2 `169v` +0,7° | jiný prstenec, -146,6°, -29 míst řady |

### `qokeeody`

| kus | odkud | část | úhel | ¼ / od čáry | řada | před / za | ven / dovnitř | značky před / za | zobáček | vztah k předchozímu |
|---|---|---|---|---|---|---|---|---|---|---|
| `qok` | P1 #40 (222,3°) `qokar` | začátek 1–3 z 4 | 222,3°–231,4° | 4 / 282,6° | `d` 3/4 | `daram` / `okal` | – / `l` `d` `r` | `v r` -27,6° / `d o l` +25,4° | P2 `v` +8,6° |  |
| `eeody` | P4 #32 (248,8°) `oteeody` | konec 3–7 z 7 | 248,8°–269,0° | 4 / 314,6° | `169v` 10/4 | `sheky` / `x` | `daiin` `aiin` `otal` / `otardaly` | `o r y t l s d y` -130,5° / `x s l` +23,0° | P2 `169v` +1,7° | jiný prstenec, +32,0°, +7 míst řady |

### `qokeody`

| kus | odkud | část | úhel | ¼ / od čáry | řada | před / za | ven / dovnitř | značky před / za | zobáček | vztah k předchozímu |
|---|---|---|---|---|---|---|---|---|---|---|
| `qok` | P1 #40 (222,3°) `qokar` | začátek 1–3 z 4 | 222,3°–231,4° | 4 / 282,6° | `d` 3/4 | `daram` / `okal` | – / `l` `d` `r` | `v r` -27,6° / `d o l` +25,4° | P2 `v` +8,6° |  |
| `eody` | P4 #32 (248,8°) `oteeody` | konec 4–7 z 7 | 248,8°–269,0° | 4 / 314,6° | `169v` 10/4 | `sheky` / `x` | `daiin` `aiin` `otal` / `otardaly` | `o r y t l s d y` -130,5° / `x s l` +23,0° | P2 `169v` +1,7° | jiný prstenec, +32,0°, +7 míst řady |

### `qokar`

| kus | odkud | část | úhel | ¼ / od čáry | řada | před / za | ven / dovnitř | značky před / za | zobáček | vztah k předchozímu |
|---|---|---|---|---|---|---|---|---|---|---|
| `qokar` | P1 #40 (222,3°) `qokar` | celá | 222,3°–231,4° | 4 / 282,6° | `d` 3/4 | `daram` / `okal` | – / `l` `d` `r` | `v r` -27,6° / `d o l` +25,4° | P2 `v` +8,6° |  |

### `sheky`

| kus | odkud | část | úhel | ¼ / od čáry | řada | před / za | ven / dovnitř | značky před / za | zobáček | vztah k předchozímu |
|---|---|---|---|---|---|---|---|---|---|---|
| `deeeky` | P4 #31 (228,8°) `sheky` | celá, položka čtena `deeeky` | 228,8°–243,8° | 4 / 292,1° | `v` 5/4 | `otodal` / `oteeody` | `dal` `172` `daiin` / – | `o r y t l s d y` -107,9° / `x s l` +45,6° | P2 `v` -0,8° |  |

### `kodary`

| kus | odkud | část | úhel | ¼ / od čáry | řada | před / za | ven / dovnitř | značky před / za | zobáček | vztah k předchozímu |
|---|---|---|---|---|---|---|---|---|---|---|
| `k` | P1 #49 (284,6°) `k` (42 míst) | celá | 284,6°–287,4° | 4 / 341,7° | `171` 14/4 | `o` / `sher` | – / `171` | `o` -3,7° / – | P3 `v` +8,0° |  |
| `odar` | P4 #29 (175,2°) `teodar` (2 míst) | konec 3–5 z 5 | 175,2°–197,8° | 3 / 242,2° | `t` 11/3 | `dar` / `otodal` | `vo` `tchor` / – | `o r y t l s d y` -58,0° / `x s l` +95,5° | P2 `169v` -5,8° | jiný prstenec, -99,5°, -20 míst řady |
| `y` | P2 #49 (206,2°, řada 15/3) `y` (46 míst) | celá | 206,2°–208,0° | 3 / 262,9° | `y` 15/3 | `171` / `e` | `okeey` / `kedar` | – / – | P1 `v` -10,8° | jiný prstenec, +20,6°, +4 míst řady |

### `ykeeody`

| kus | odkud | část | úhel | ¼ / od čáry | řada | před / za | ven / dovnitř | značky před / za | zobáček | vztah k předchozímu |
|---|---|---|---|---|---|---|---|---|---|---|
| `y` | P1 #24 (100,2°) `y` (46 míst) | celá | 100,2°–101,9° | 2 / 156,8° | `r` 12/2 | `s` / `daiir` | – / `r` | `s` -3,6° / `a r` +62,4° | P2 `169v` -10,8° |  |
| `ke` | P3 #24 (207,2°) `kedar` (20 míst) | začátek 1–2 z 4 | 207,2°–220,3° | 3 / 269,5° | `e` 16/3 | `sh` / `dal` | `y` `e` `172` `o` / `otodal` | `sh` -12,6° / `172` +21,4° | P1 `v` -17,4° | jiný prstenec, +112,7°, +21 míst řady |
| `eody` | P4 #32 (248,8°) `oteeody` | konec 4–7 z 7 | 248,8°–269,0° | 4 / 314,6° | `169v` 10/4 | `sheky` / `x` | `daiin` `aiin` `otal` / `otardaly` | `o r y t l s d y` -130,5° / `x s l` +23,0° | P2 `169v` +1,7° | jiný prstenec, +45,1°, +11 míst řady |

### `choekeey`

| kus | odkud | část | úhel | ¼ / od čáry | řada | před / za | ven / dovnitř | značky před / za | zobáček | vztah k předchozímu |
|---|---|---|---|---|---|---|---|---|---|---|
| `ee` | P1 #46 (258,7°) `shkeal` (83 míst) | začátek 1–2 z 6, položka čtena `eeskeal` | 258,7°–268,1° | 4 / 319,1° | `169v` 10/4 | `l` / `dydas` | – / `169v` `t` | `d o l` -11,1° / `o k` +22,6° | P2 `169v` -2,8° |  |
| `oe` | S (224,0°) `ocfhor` (4 míst) | začátek 1–2 z 6, položka čtena `oefeor` | 224,0°–224,0° | 4 / 279,7° | `l` 2/4 | – / – | `otodal` / – | – / – | P2 `v` +11,5° | jiný prstenec, -39,4°, -8 míst řady |
| `keey` | P1 #38 (202,3°) `okeey` | konec 2–5 z 5 | 202,3°–209,3° | 3 / 261,5° | `y` 15/3 | `r` / `daram` | – / `171` `y` | `v r` -6,5° / `d o l` +46,5° | P1 `v` -9,5° | jiný prstenec, -18,2°, -4 míst řady |

### `okeody`

| kus | odkud | část | úhel | ¼ / od čáry | řada | před / za | ven / dovnitř | značky před / za | zobáček | vztah k předchozímu |
|---|---|---|---|---|---|---|---|---|---|---|
| `ok` | P1 #6 (343,6°) `okees` (9 míst) | začátek 1–2 z 5 | 343,6°–350,1° | 1 / 42,6° | `m` 8/1 | `ar` / `o` | – / `m` `f` | `vs ar` -7,3° / `o d` +7,8° | P2 `169v` +9,8° |  |
| `eody` | P4 #32 (248,8°) `oteeody` | konec 4–7 z 7 | 248,8°–269,0° | 4 / 314,6° | `169v` 10/4 | `sheky` / `x` | `daiin` `aiin` `otal` / `otardaly` | `o r y t l s d y` -130,5° / `x s l` +23,0° | P2 `169v` +1,7° | jiný prstenec, -87,9°, -15 míst řady |

### `chekeody`

| kus | odkud | část | úhel | ¼ / od čáry | řada | před / za | ven / dovnitř | značky před / za | zobáček | vztah k předchozímu |
|---|---|---|---|---|---|---|---|---|---|---|
| `eeek` | P4 #31 (228,8°) `sheky` (3 míst) | uvnitř 2–5 z 6, položka čtena `seeeky` | 228,8°–243,8° | 4 / 292,1° | `v` 5/4 | `otodal` / `oteeody` | `dal` `172` `daiin` / – | `o r y t l s d y` -107,9° / `x s l` +45,6° | P2 `v` -0,8° |  |
| `eody` | P4 #32 (248,8°) `oteeody` | konec 4–7 z 7 | 248,8°–269,0° | 4 / 314,6° | `169v` 10/4 | `sheky` / `x` | `daiin` `aiin` `otal` / `otardaly` | `o r y t l s d y` -130,5° / `x s l` +23,0° | P2 `169v` +1,7° | sousední položka, +22,6°, +5 míst řady |

### `qokeey`

| kus | odkud | část | úhel | ¼ / od čáry | řada | před / za | ven / dovnitř | značky před / za | zobáček | vztah k předchozímu |
|---|---|---|---|---|---|---|---|---|---|---|
| `qo` | P1 #40 (222,3°) `qokar` | začátek 1–2 z 4 | 222,3°–231,4° | 4 / 282,6° | `d` 3/4 | `daram` / `okal` | – / `l` `d` `r` | `v r` -27,6° / `d o l` +25,4° | P2 `v` +8,6° |  |
| `keey` | P1 #38 (202,3°) `okeey` | konec 2–5 z 5 | 202,3°–209,3° | 3 / 261,5° | `y` 15/3 | `r` / `daram` | – / `171` `y` | `v r` -6,5° / `d o l` +46,5° | P1 `v` -9,5° | o -2 položek, -21,1°, -5 míst řady |

### `dyky`

| kus | odkud | část | úhel | ¼ / od čáry | řada | před / za | ven / dovnitř | značky před / za | zobáček | vztah k předchozímu |
|---|---|---|---|---|---|---|---|---|---|---|
| `dy` | P1 #27 (123,0°) `dshdy` (13 míst) | konec 5–6 z 6, položka čtena `dseedy` | 123,0°–130,3° | 2 / 182,4° | `e` 16/2 | `otey` / `dkals` | – / `e` `172` | `s y` -25,6° / `a r` +36,8° | P2 `v` +28,4° |  |
| `ky` | P4 #31 (228,8°) `sheky` (9 míst) | konec 5–6 z 6, položka čtena `seeeky` | 228,8°–243,8° | 4 / 292,1° | `v` 5/4 | `otodal` / `oteeody` | `dal` `172` `daiin` / – | `o r y t l s d y` -107,9° / `x s l` +45,6° | P2 `v` -0,8° | jiný prstenec, +109,7°, +23 míst řady |

### `chctho`

| kus | odkud | část | úhel | ¼ / od čáry | řada | před / za | ven / dovnitř | značky před / za | zobáček | vztah k předchozímu |
|---|---|---|---|---|---|---|---|---|---|---|
| `eee` | P3 #16 (102,4°) `chedaiin` (16 míst) | začátek 1–3 z 5 | 102,4°–120,0° | 2 / 166,9° | `171` 14/2 | `y` / `k` | `170` `171` `y` / `r` `y` `t` | `s y` -13,5° / `k` +15,1° | P2 `169v` -20,9° |  |
| `teo` | P4 #29 (175,2°) `teodar` | začátek 1–3 z 5 | 175,2°–197,8° | 3 / 242,2° | `t` 11/3 | `dar` / `otodal` | `vo` `tchor` / – | `o r y t l s d y` -58,0° / `x s l` +95,5° | P2 `169v` -5,8° | jiný prstenec, +75,3°, +14 míst řady |

### `rotaiin`

| kus | odkud | část | úhel | ¼ / od čáry | řada | před / za | ven / dovnitř | značky před / za | zobáček | vztah k předchozímu |
|---|---|---|---|---|---|---|---|---|---|---|
| `r` | P1 #32 (162,7°) `r` (48 míst) | celá | 162,7°–164,2° | 3 / 219,2° | `k` 7/3 | `a` / `opaiin` | – / – | `a` -4,0° / `v r` +35,9° | P2 `v` -8,4° |  |
| `ot` | P1 #29 (143,8°) `oty` (8 míst) | začátek 1–2 z 3 | 143,8°–147,7° | 3 / 201,5° | `d` 3/3 | `dkals` / `pchchy` | – / `d` | `s y` -44,7° / `a r` +17,7° | P2 `v` +9,3° | o -3 položek, -17,7°, -4 míst řady |
| `aiin` | P3 #28 (256,1°) `aiin` (7 míst) | celá | 256,1°–264,7° | 4 / 316,1° | `169v` 10/4 | `daiin` / `otal` | `p` `169v` `t` / `oteeody` | `172` -25,2° / `v` +33,6° | P2 `169v` +0,2° | jiný prstenec, +114,7°, +24 míst řady |

### `dsheol`

| kus | odkud | část | úhel | ¼ / od čáry | řada | před / za | ven / dovnitř | značky před / za | zobáček | vztah k předchozímu |
|---|---|---|---|---|---|---|---|---|---|---|
| `dde` | P1 #27 (123,0°) `dshdy` | začátek 1–3 z 6, položka čtena `ddeedy` | 123,0°–130,3° | 2 / 182,4° | `e` 16/2 | `otey` / `dkals` | – / `e` `172` | `s y` -25,6° / `a r` +36,8° | P2 `v` +28,4° |  |
| `eeol` | P3 #10 (32,1°) `lkeeol` | konec 3–6 z 6 | 32,1°–45,9° | 1 / 94,7° | `172` 17/1 | `o` / `dkedar` | `e` `172` / `y` `l` `k` | `l o` -11,3° / `yf` +31,9° | P2 `v` +26,2° | jiný prstenec, -87,7°, -16 míst řady |

### `okaiin`

| kus | odkud | část | úhel | ¼ / od čáry | řada | před / za | ven / dovnitř | značky před / za | zobáček | vztah k předchozímu |
|---|---|---|---|---|---|---|---|---|---|---|
| `ok` | P1 #6 (343,6°) `okees` (9 míst) | začátek 1–2 z 5 | 343,6°–350,1° | 1 / 42,6° | `m` 8/1 | `ar` / `o` | – / `m` `f` | `vs ar` -7,3° / `o d` +7,8° | P2 `169v` +9,8° |  |
| `aiin` | P4 #6 (337,1°) `aiin` (7 míst) | celá | 337,1°–348,4° | 1 / 38,5° | `k` 7/1 | `m` / `d` | `ofchey` `shes` / – | `o v l r m` -27,5° / `d 170 e f s y l k x l r 171` +55,4° | P1 `vs` -8,3° | jiný prstenec, stejný paprsek, -4,1°, -1 míst řady |

### `sheodaiin`

| kus | odkud | část | úhel | ¼ / od čáry | řada | před / za | ven / dovnitř | značky před / za | zobáček | vztah k předchozímu |
|---|---|---|---|---|---|---|---|---|---|---|
| `de` | P1 #14 (30,2°) `defo` (25 míst) | začátek 1–2 z 4 | 30,2°–35,1° | 1 / 88,4° | `e` 16/1 | `okey` / `f` | – / `y` `e` | `l m` -19,9° / `f o` +8,4° | P2 `v` +32,5° |  |
| `eeod` | P3 #7 (8,1°) `okeeod` (3 míst) | konec 3–6 z 6 | 8,1°–20,1° | 1 / 69,8° | `170` 13/1 | `d` / `l` | `r` `170` / `e` `f` | `o d` -11,4° / `l o` +13,6° | P2 `169v` -17,4° | jiný prstenec, -18,6°, -3 míst řady |
| `aiin` | P4 #6 (337,1°) `aiin` (7 míst) | celá | 337,1°–348,4° | 1 / 38,5° | `k` 7/1 | `m` / `d` | `ofchey` `shes` / – | `o v l r m` -27,5° / `d 170 e f s y l k x l r 171` +55,4° | P1 `vs` -8,3° | jiný prstenec, -31,4°, -6 míst řady |

### `tocpheey`

| kus | odkud | část | úhel | ¼ / od čáry | řada | před / za | ven / dovnitř | značky před / za | zobáček | vztah k předchozímu |
|---|---|---|---|---|---|---|---|---|---|---|
| `to` | P4 #30 (202,7°) `otodal` (2 míst) | uvnitř 2–3 z 5 | 202,7°–224,1° | 3 / 269,1° | `e` 16/3 | `teodar` / `sheky` | `sh` `kedar` `dal` / `olkeedal` `ocfhor` `okear` | `o r y t l s d y` -84,9° / `x s l` +68,6° | P1 `v` -17,0° |  |
| `peeeey` | P1 #30 (148,3°) `pchchy` | celá | 148,3°–156,2° | 3 / 208,0° | `r` 4/3 | `oty` / `a` | – / `r` `v` | `s y` -51,2° / `a r` +11,1° | P2 `v` +2,7° | jiný prstenec, -61,0°, -12 míst řady |

### `dol`

| kus | odkud | část | úhel | ¼ / od čáry | řada | před / za | ven / dovnitř | značky před / za | zobáček | vztah k předchozímu |
|---|---|---|---|---|---|---|---|---|---|---|
| `d` | P1 #8 (353,9°) `d` (80 míst) | celá | 353,9°–355,4° | 1 / 50,4° | `169v` 10/1 | `o` / `soefchees` | – / `169v` | `o` -2,8° / `l m` +18,1° | P2 `169v` +2,0° |  |
| `ol` | P3 #10 (32,1°) `lkeeol` (3 míst) | konec 5–6 z 6 | 32,1°–45,9° | 1 / 94,7° | `172` 17/1 | `o` / `dkedar` | `e` `172` / `y` `l` `k` | `l o` -11,3° / `yf` +31,9° | P2 `v` +26,2° | jiný prstenec, +44,3°, +7 míst řady |

### `kaody`

| kus | odkud | část | úhel | ¼ / od čáry | řada | před / za | ven / dovnitř | značky před / za | zobáček | vztah k předchozímu |
|---|---|---|---|---|---|---|---|---|---|---|
| `ke` | P3 #24 (207,2°) `kedar` (20 míst) | začátek 1–2 z 4 | 207,2°–220,3° | 3 / 269,5° | `e` 16/3 | `sh` / `dal` | `y` `e` `172` `o` / `otodal` | `sh` -12,6° / `172` +21,4° | P1 `v` -17,4° |  |
| `eody` | P4 #32 (248,8°) `oteeody` | konec 4–7 z 7 | 248,8°–269,0° | 4 / 314,6° | `169v` 10/4 | `sheky` / `x` | `daiin` `aiin` `otal` / `otardaly` | `o r y t l s d y` -130,5° / `x s l` +23,0° | P2 `169v` +1,7° | jiný prstenec, +45,1°, +11 míst řady |

### `qokshy`

| kus | odkud | část | úhel | ¼ / od čáry | řada | před / za | ven / dovnitř | značky před / za | zobáček | vztah k předchozímu |
|---|---|---|---|---|---|---|---|---|---|---|
| `qok` | P1 #40 (222,3°) `qokar` | začátek 1–3 z 4 | 222,3°–231,4° | 4 / 282,6° | `d` 3/4 | `daram` / `okal` | – / `l` `d` `r` | `v r` -27,6° / `d o l` +25,4° | P2 `v` +8,6° |  |
| `eedy` | P1 #27 (123,0°) `dshdy` (3 míst) | konec 3–6 z 6, položka čtena `dseedy` | 123,0°–130,3° | 2 / 182,4° | `e` 16/2 | `otey` / `dkals` | – / `e` `172` | `s y` -25,6° / `a r` +36,8° | P2 `v` +28,4° | o -13 položek, -100,2°, -21 míst řady |

### `qopaiin`

| kus | odkud | část | úhel | ¼ / od čáry | řada | před / za | ven / dovnitř | značky před / za | zobáček | vztah k předchozímu |
|---|---|---|---|---|---|---|---|---|---|---|
| `qo` | P1 #40 (222,3°) `qokar` | začátek 1–2 z 4 | 222,3°–231,4° | 4 / 282,6° | `d` 3/4 | `daram` / `okal` | – / `l` `d` `r` | `v r` -27,6° / `d o l` +25,4° | P2 `v` +8,6° |  |
| `paiin` | P1 #33 (166,1°) `opaiin` | konec 2–3 z 3 | 166,1°–174,7° | 3 / 226,1° | `m` 8/3 | `r` / `dal` | – / `k` `m` `p` | `a r` -7,0° / `v r` +28,9° | P3 `vo` +5,9° | o -7 položek, -56,5°, -12 míst řady |

### `dair`

| kus | odkud | část | úhel | ¼ / od čáry | řada | před / za | ven / dovnitř | značky před / za | zobáček | vztah k předchozímu |
|---|---|---|---|---|---|---|---|---|---|---|
| `dair` | V (317,0°) `dairal` | začátek 1–2 z 3 | 317,0°–317,0° | 1 / 12,7° | `d` 3/1 | – / – | – / `saly` | – / – | P1 `v` -7,8° |  |

### `yko`

| kus | odkud | část | úhel | ¼ / od čáry | řada | před / za | ven / dovnitř | značky před / za | zobáček | vztah k předchozímu |
|---|---|---|---|---|---|---|---|---|---|---|
| `y` | P1 #24 (100,2°) `y` (46 míst) | celá | 100,2°–101,9° | 2 / 156,8° | `r` 12/2 | `s` / `daiir` | – / `r` | `s` -3,6° / `a r` +62,4° | P2 `169v` -10,8° |  |
| `k` | P2 #24 (74,8°, řada 7/2) `k` (42 míst) | celá | 74,8°–77,4° | 2 / 131,8° | `k` 7/2 | `x` / `m` | – / `yf` | – / – | P2 `v` -10,9° | jiný prstenec, -25,0°, -5 míst řady |
| `o` | P4 #20 (97,6°) `o` (58 míst) | celá | 97,6°–101,2° | 2 / 155,1° | `r` 12/2 | `ar` / `r` | `y` / – | `d 170 e f s y l k x l r 171` -61,2° / `r y t l s d y` +29,0° | P2 `169v` -9,1° | jiný prstenec, +23,3°, +5 míst řady |

### `das`

| kus | odkud | část | úhel | ¼ / od čáry | řada | před / za | ven / dovnitř | značky před / za | zobáček | vztah k předchozímu |
|---|---|---|---|---|---|---|---|---|---|---|
| `das` | P1 #47 (269,9°) `dydas` | konec 3–5 z 5 | 269,9°–279,4° | 4 / 330,4° | `r` 12/4 | `shkeal` / `o` | – / `r` `170` | `d o l` -22,4° / `o k` +11,4° | P2 `169v` -14,0° |  |

### `okyd`

| kus | odkud | část | úhel | ¼ / od čáry | řada | před / za | ven / dovnitř | značky před / za | zobáček | vztah k předchozímu |
|---|---|---|---|---|---|---|---|---|---|---|
| `ok` | P1 #6 (343,6°) `okees` (9 míst) | začátek 1–2 z 5 | 343,6°–350,1° | 1 / 42,6° | `m` 8/1 | `ar` / `o` | – / `m` `f` | `vs ar` -7,3° / `o d` +7,8° | P2 `169v` +9,8° |  |
| `yd` | P1 #47 (269,9°) `dydas` | uvnitř 2–3 z 5 | 269,9°–279,4° | 4 / 330,4° | `r` 12/4 | `shkeal` / `o` | – / `r` `170` | `d o l` -22,4° / `o k` +11,4° | P2 `169v` -14,0° | o -10 položek, -72,2°, -13 míst řady |

### `dsholdaiir`

| kus | odkud | část | úhel | ¼ / od čáry | řada | před / za | ven / dovnitř | značky před / za | zobáček | vztah k předchozímu |
|---|---|---|---|---|---|---|---|---|---|---|
| `dd` | P1 #21 (78,2°) `ddal` (3 míst) | začátek 1–2 z 3 | 78,2°–85,1° | 2 / 137,4° | `m` 8/2 | `sar` / `yty` | – / `m` `f` | `sh` -24,7° / `s y` +19,4° | P2 `169v` +8,7° |  |
| `eeol` | P3 #10 (32,1°) `lkeeol` | konec 3–6 z 6 | 32,1°–45,9° | 1 / 94,7° | `172` 17/1 | `o` / `dkedar` | `e` `172` / `y` `l` `k` | `l o` -11,3° / `yf` +31,9° | P2 `v` +26,2° | jiný prstenec, -42,7°, -8 míst řady |
| `daiir` | P1 #25 (104,5°) `daiir` | celá | 104,5°–111,6° | 2 / 163,8° | `170` 13/2 | `y` / `otey` | – / `170` `171` | `s y` -7,0° / `a r` +55,4° | P2 `169v` -17,8° | jiný prstenec, +69,1°, +13 míst řady |

### `dalky`

| kus | odkud | část | úhel | ¼ / od čáry | řada | před / za | ven / dovnitř | značky před / za | zobáček | vztah k předchozímu |
|---|---|---|---|---|---|---|---|---|---|---|
| `dal` | P1 #34 (176,6°) `dal` (7 míst) | celá | 176,6°–180,7° | 3 / 234,4° | `169v` 10/3 | `opaiin` / `karody` | – / `p` `169v` | `a r` -15,2° / `v r` +20,7° | P2 `169v` +2,1° |  |
| `ky` | P4 #31 (228,8°) `sheky` (9 míst) | konec 5–6 z 6, položka čtena `seeeky` | 228,8°–243,8° | 4 / 292,1° | `v` 5/4 | `otodal` / `oteeody` | `dal` `172` `daiin` / – | `o r y t l s d y` -107,9° / `x s l` +45,6° | P2 `v` -0,8° | jiný prstenec, +57,7°, +12 míst řady |

### `shky`

| kus | odkud | část | úhel | ¼ / od čáry | řada | před / za | ven / dovnitř | značky před / za | zobáček | vztah k předchozímu |
|---|---|---|---|---|---|---|---|---|---|---|
| `deeky` | P4 #31 (228,8°) `sheky` | konec 2–6 z 6, položka čtena `edeeky` | 228,8°–243,8° | 4 / 292,1° | `v` 5/4 | `otodal` / `oteeody` | `dal` `172` `daiin` / – | `o r y t l s d y` -107,9° / `x s l` +45,6° | P2 `v` -0,8° |  |

### `qoky`

| kus | odkud | část | úhel | ¼ / od čáry | řada | před / za | ven / dovnitř | značky před / za | zobáček | vztah k předchozímu |
|---|---|---|---|---|---|---|---|---|---|---|
| `qo` | P1 #40 (222,3°) `qokar` | začátek 1–2 z 4 | 222,3°–231,4° | 4 / 282,6° | `d` 3/4 | `daram` / `okal` | – / `l` `d` `r` | `v r` -27,6° / `d o l` +25,4° | P2 `v` +8,6° |  |
| `ky` | P4 #31 (228,8°) `sheky` (9 míst) | konec 5–6 z 6, položka čtena `seeeky` | 228,8°–243,8° | 4 / 292,1° | `v` 5/4 | `otodal` / `oteeody` | `dal` `172` `daiin` / – | `o r y t l s d y` -107,9° / `x s l` +45,6° | P2 `v` -0,8° | jiný prstenec, stejný paprsek, +9,5°, +2 míst řady |

### `shekair`

| kus | odkud | část | úhel | ¼ / od čáry | řada | před / za | ven / dovnitř | značky před / za | zobáček | vztah k předchozímu |
|---|---|---|---|---|---|---|---|---|---|---|
| `deeek` | P4 #31 (228,8°) `sheky` | začátek 1–5 z 6, položka čtena `deeeky` | 228,8°–243,8° | 4 / 292,1° | `v` 5/4 | `otodal` / `oteeody` | `dal` `172` `daiin` / – | `o r y t l s d y` -107,9° / `x s l` +45,6° | P2 `v` -0,8° |  |
| `air` | V (317,0°) `dairal` (2 míst) | uvnitř 2 z 3 | 317,0°–317,0° | 1 / 12,7° | `d` 3/1 | – / – | – / `saly` | – / – | P1 `v` -7,8° | jiný prstenec, +80,7°, +15 míst řady |

### `choty`

| kus | odkud | část | úhel | ¼ / od čáry | řada | před / za | ven / dovnitř | značky před / za | zobáček | vztah k předchozímu |
|---|---|---|---|---|---|---|---|---|---|---|
| `ee` | P1 #46 (258,7°) `shkeal` (83 míst) | začátek 1–2 z 6, položka čtena `eeskeal` | 258,7°–268,1° | 4 / 319,1° | `169v` 10/4 | `l` / `dydas` | – / `169v` `t` | `d o l` -11,1° / `o k` +22,6° | P2 `169v` -2,8° |  |
| `oty` | P1 #29 (143,8°) `oty` | celá | 143,8°–147,7° | 3 / 201,5° | `d` 3/3 | `dkals` / `pchchy` | – / `d` | `s y` -44,7° / `a r` +17,7° | P2 `v` +9,3° | o -17 položek, -117,7°, -24 míst řady |

### `okeey`

| kus | odkud | část | úhel | ¼ / od čáry | řada | před / za | ven / dovnitř | značky před / za | zobáček | vztah k předchozímu |
|---|---|---|---|---|---|---|---|---|---|---|
| `okeey` | P1 #38 (202,3°) `okeey` | celá | 202,3°–209,3° | 3 / 261,5° | `y` 15/3 | `r` / `daram` | – / `171` `y` | `v r` -6,5° / `d o l` +46,5° | P1 `v` -9,5° |  |

### `ykol`

| kus | odkud | část | úhel | ¼ / od čáry | řada | před / za | ven / dovnitř | značky před / za | zobáček | vztah k předchozímu |
|---|---|---|---|---|---|---|---|---|---|---|
| `y` | P1 #24 (100,2°) `y` (46 míst) | celá | 100,2°–101,9° | 2 / 156,8° | `r` 12/2 | `s` / `daiir` | – / `r` | `s` -3,6° / `a r` +62,4° | P2 `169v` -10,8° |  |
| `k` | P2 #24 (74,8°, řada 7/2) `k` (42 míst) | celá | 74,8°–77,4° | 2 / 131,8° | `k` 7/2 | `x` / `m` | – / `yf` | – / – | P2 `v` -10,9° | jiný prstenec, -25,0°, -5 míst řady |
| `ol` | P1 #19 (61,8°) `ofol` (3 míst) | konec 3–4 z 4 | 61,8°–67,2° | 2 / 120,2° | `v` 5/2 | `sh` / `sar` | – / `r` `v` | `sh` -7,6° / `s y` +36,6° | P2 `v` +0,7° | jiný prstenec, -11,6°, -2 míst řady |

### `qocheky`

| kus | odkud | část | úhel | ¼ / od čáry | řada | před / za | ven / dovnitř | značky před / za | zobáček | vztah k předchozímu |
|---|---|---|---|---|---|---|---|---|---|---|
| `qo` | P1 #40 (222,3°) `qokar` | začátek 1–2 z 4 | 222,3°–231,4° | 4 / 282,6° | `d` 3/4 | `daram` / `okal` | – / `l` `d` `r` | `v r` -27,6° / `d o l` +25,4° | P2 `v` +8,6° |  |
| `eeeky` | P4 #31 (228,8°) `sheky` (3 míst) | konec 2–6 z 6, položka čtena `seeeky` | 228,8°–243,8° | 4 / 292,1° | `v` 5/4 | `otodal` / `oteeody` | `dal` `172` `daiin` / – | `o r y t l s d y` -107,9° / `x s l` +45,6° | P2 `v` -0,8° | jiný prstenec, stejný paprsek, +9,5°, +2 míst řady |

### `shcthy`

| kus | odkud | část | úhel | ¼ / od čáry | řada | před / za | ven / dovnitř | značky před / za | zobáček | vztah k předchozímu |
|---|---|---|---|---|---|---|---|---|---|---|
| `de` | P1 #14 (30,2°) `defo` (25 míst) | začátek 1–2 z 4 | 30,2°–35,1° | 1 / 88,4° | `e` 16/1 | `okey` / `f` | – / `y` `e` | `l m` -19,9° / `f o` +8,4° | P2 `v` +32,5° |  |
| `eeety` | P3 #18 (130,9°) `chety` | celá | 130,9°–141,6° | 3 / 192,0° | `o` 1/3 | `k` / `x` | `172` `o` `l` / `s` | `k` -10,0° / `x` +12,4° | P2 `v` +18,8° | jiný prstenec, +103,6°, +19 míst řady |

### `dalal`

| kus | odkud | část | úhel | ¼ / od čáry | řada | před / za | ven / dovnitř | značky před / za | zobáček | vztah k předchozímu |
|---|---|---|---|---|---|---|---|---|---|---|
| `dal` | P1 #34 (176,6°) `dal` (7 míst) | celá | 176,6°–180,7° | 3 / 234,4° | `169v` 10/3 | `opaiin` / `karody` | – / `p` `169v` | `a r` -15,2° / `v r` +20,7° | P2 `169v` +2,1° |  |
| `al` | P1 #34 (176,6°) `dal` (24 míst) | konec 2 z 2 | 176,6°–180,7° | 3 / 234,4° | `169v` 10/3 | `opaiin` / `karody` | – / `p` `169v` | `a r` -15,2° / `v r` +20,7° | P2 `169v` +2,1° | stejná položka |

### `shedy`

| kus | odkud | část | úhel | ¼ / od čáry | řada | před / za | ven / dovnitř | značky před / za | zobáček | vztah k předchozímu |
|---|---|---|---|---|---|---|---|---|---|---|
| `de` | P1 #14 (30,2°) `defo` (25 míst) | začátek 1–2 z 4 | 30,2°–35,1° | 1 / 88,4° | `e` 16/1 | `okey` / `f` | – / `y` `e` | `l m` -19,9° / `f o` +8,4° | P2 `v` +32,5° |  |
| `eedy` | P1 #27 (123,0°) `dshdy` (3 míst) | konec 3–6 z 6, položka čtena `dseedy` | 123,0°–130,3° | 2 / 182,4° | `e` 16/2 | `otey` / `dkals` | – / `e` `172` | `s y` -25,6° / `a r` +36,8° | P2 `v` +28,4° | o +13 položek, +94,0°, +17 míst řady, stejné místo řady v jiné čtvrtině |

### `chetar`

| kus | odkud | část | úhel | ¼ / od čáry | řada | před / za | ven / dovnitř | značky před / za | zobáček | vztah k předchozímu |
|---|---|---|---|---|---|---|---|---|---|---|
| `eeet` | P3 #18 (130,9°) `chety` | začátek 1–4 z 5 | 130,9°–141,6° | 3 / 192,0° | `o` 1/3 | `k` / `x` | `172` `o` `l` / `s` | `k` -10,0° / `x` +12,4° | P2 `v` +18,8° |  |
| `ar` | P4 #19 (85,9°) `ar` (20 míst) | celá | 85,9°–93,3° | 2 / 145,3° | `169v` 10/2 | `171` / `o` | `aros` `s` / – | `d 170 e f s y l k x l r 171` -51,4° / `o r y t l s d y` +38,8° | P2 `169v` +0,7° | jiný prstenec, -46,6°, -8 míst řady |

### `sheod`

| kus | odkud | část | úhel | ¼ / od čáry | řada | před / za | ven / dovnitř | značky před / za | zobáček | vztah k předchozímu |
|---|---|---|---|---|---|---|---|---|---|---|
| `de` | P1 #14 (30,2°) `defo` (25 míst) | začátek 1–2 z 4 | 30,2°–35,1° | 1 / 88,4° | `e` 16/1 | `okey` / `f` | – / `y` `e` | `l m` -19,9° / `f o` +8,4° | P2 `v` +32,5° |  |
| `eeod` | P3 #7 (8,1°) `okeeod` (3 míst) | konec 3–6 z 6 | 8,1°–20,1° | 1 / 69,8° | `170` 13/1 | `d` / `l` | `r` `170` / `e` `f` | `o d` -11,4° / `l o` +13,6° | P2 `169v` -17,4° | jiný prstenec, -18,6°, -3 míst řady |

### `shokaiir`

| kus | odkud | část | úhel | ¼ / od čáry | řada | před / za | ven / dovnitř | značky před / za | zobáček | vztah k předchozímu |
|---|---|---|---|---|---|---|---|---|---|---|
| `dee` | P1 #27 (123,0°) `dshdy` (14 míst) | začátek 1–3 z 6, položka čtena `deesdy` | 123,0°–130,3° | 2 / 182,4° | `e` 16/2 | `otey` / `dkals` | – / `e` `172` | `s y` -25,6° / `a r` +36,8° | P2 `v` +28,4° |  |
| `ok` | S (135,0°) `okeely` (9 míst) | začátek 1–2 z 6 | 135,0°–135,0° | 3 / 190,7° | `o` 1/3 | – / – | – / – | – / – | P2 `v` +20,0° | jiný prstenec, +8,3°, +2 míst řady |
| `aiir` | P1 #25 (104,5°) `daiir` | konec 2 z 2 | 104,5°–111,6° | 2 / 163,8° | `170` 13/2 | `y` / `otey` | – / `170` `171` | `s y` -7,0° / `a r` +55,4° | P2 `169v` -17,8° | jiný prstenec, -26,9°, -5 míst řady |

### `chckhey`

| kus | odkud | část | úhel | ¼ / od čáry | řada | před / za | ven / dovnitř | značky před / za | zobáček | vztah k předchozímu |
|---|---|---|---|---|---|---|---|---|---|---|
| `eee` | P3 #16 (102,4°) `chedaiin` (16 míst) | začátek 1–3 z 5 | 102,4°–120,0° | 2 / 166,9° | `171` 14/2 | `y` / `k` | `170` `171` `y` / `r` `y` `t` | `s y` -13,5° / `k` +15,1° | P2 `169v` -20,9° |  |
| `keey` | P1 #38 (202,3°) `okeey` | konec 2–5 z 5 | 202,3°–209,3° | 3 / 261,5° | `y` 15/3 | `r` / `daram` | – / `171` `y` | `v r` -6,5° / `d o l` +46,5° | P1 `v` -9,5° | jiný prstenec, +94,6°, +18 míst řady |

### `dard`

| kus | odkud | část | úhel | ¼ / od čáry | řada | před / za | ven / dovnitř | značky před / za | zobáček | vztah k předchozímu |
|---|---|---|---|---|---|---|---|---|---|---|
| `dar` | P4 #28 (160,6°) `dar` (7 míst) | celá | 160,6°–172,4° | 3 / 222,2° | `k` 7/3 | `y` / `teodar` | `deeodal` / – | `o r y t l s d y` -38,1° / `x s l` +115,5° | P3 `vo` +9,8° |  |
| `d` | P4 #26 (144,2°) `d` (80 míst) | celá | 144,2°–148,2° | 3 / 202,0° | `d` 3/3 | `s` / `y` | `x` / `oparairdly` | `o r y t l s` -24,6° / `y` +6,8° | P2 `v` +8,8° | o -2 položek, -20,2°, -4 míst řady |

### `shor`

| kus | odkud | část | úhel | ¼ / od čáry | řada | před / za | ven / dovnitř | značky před / za | zobáček | vztah k předchozímu |
|---|---|---|---|---|---|---|---|---|---|---|
| `de` | P1 #14 (30,2°) `defo` (25 míst) | začátek 1–2 z 4 | 30,2°–35,1° | 1 / 88,4° | `e` 16/1 | `okey` / `f` | – / `y` `e` | `l m` -19,9° / `f o` +8,4° | P2 `v` +32,5° |  |
| `eor` | P3 #22 (181,9°) `tchor` (3 míst) | konec 3–5 z 5 | 181,9°–196,2° | 3 / 244,8° | `r` 12/3 | `vo` / `sh` | `169v` `t` `r` `170` / `teodar` | `vo` -12,7° / `sh` +12,1° | P1 `v` +7,3° | jiný prstenec, +156,4°, +30 míst řady |

### `sheodal`

| kus | odkud | část | úhel | ¼ / od čáry | řada | před / za | ven / dovnitř | značky před / za | zobáček | vztah k předchozímu |
|---|---|---|---|---|---|---|---|---|---|---|
| `de` | P1 #14 (30,2°) `defo` (25 míst) | začátek 1–2 z 4 | 30,2°–35,1° | 1 / 88,4° | `e` 16/1 | `okey` / `f` | – / `y` `e` | `l m` -19,9° / `f o` +8,4° | P2 `v` +32,5° |  |
| `eeodal` | P3 #20 (154,3°) `deeodal` | konec 2–6 z 6 | 154,3°–169,1° | 3 / 217,4° | `x` 6/3 | `x` / `vo` | `v` `x` `k` `m` / `dar` | `x` -13,1° / `vo` +14,6° | P2 `v` -6,7° | jiný prstenec, +129,1°, +24 míst řady |

### `sholdy`

| kus | odkud | část | úhel | ¼ / od čáry | řada | před / za | ven / dovnitř | značky před / za | zobáček | vztah k předchozímu |
|---|---|---|---|---|---|---|---|---|---|---|
| `de` | P1 #14 (30,2°) `defo` (25 míst) | začátek 1–2 z 4 | 30,2°–35,1° | 1 / 88,4° | `e` 16/1 | `okey` / `f` | – / `y` `e` | `l m` -19,9° / `f o` +8,4° | P2 `v` +32,5° |  |
| `eol` | P3 #10 (32,1°) `lkeeol` | konec 4–6 z 6 | 32,1°–45,9° | 1 / 94,7° | `172` 17/1 | `o` / `dkedar` | `e` `172` / `y` `l` `k` | `l o` -11,3° / `yf` +31,9° | P2 `v` +26,2° | jiný prstenec, stejný paprsek, +6,3°, +1 míst řady |
| `dy` | S (334,0°) `arkaldy` (13 míst) | konec 4–5 z 5 | 334,0°–334,0° | 1 / 29,7° | `x` 6/1 | – / – | `m` / – | – / – | P1 `vs` +0,4° | jiný prstenec, -65,0°, -11 míst řady |

### `qokchedy`

| kus | odkud | část | úhel | ¼ / od čáry | řada | před / za | ven / dovnitř | značky před / za | zobáček | vztah k předchozímu |
|---|---|---|---|---|---|---|---|---|---|---|
| `qo` | P1 #40 (222,3°) `qokar` | začátek 1–2 z 4 | 222,3°–231,4° | 4 / 282,6° | `d` 3/4 | `daram` / `okal` | – / `l` `d` `r` | `v r` -27,6° / `d o l` +25,4° | P2 `v` +8,6° |  |
| `ke` | P3 #24 (207,2°) `kedar` (20 míst) | začátek 1–2 z 4 | 207,2°–220,3° | 3 / 269,5° | `e` 16/3 | `sh` / `dal` | `y` `e` `172` `o` / `otodal` | `sh` -12,6° / `172` +21,4° | P1 `v` -17,4° | jiný prstenec, -13,1°, -4 míst řady |
| `eedy` | P1 #27 (123,0°) `dshdy` (3 míst) | konec 3–6 z 6, položka čtena `dseedy` | 123,0°–130,3° | 2 / 182,4° | `e` 16/2 | `otey` / `dkals` | – / `e` `172` | `s y` -25,6° / `a r` +36,8° | P2 `v` +28,4° | jiný prstenec, -87,1°, -17 míst řady, stejné místo řady v jiné čtvrtině |

### `qopchy`

| kus | odkud | část | úhel | ¼ / od čáry | řada | před / za | ven / dovnitř | značky před / za | zobáček | vztah k předchozímu |
|---|---|---|---|---|---|---|---|---|---|---|
| `qo` | P1 #40 (222,3°) `qokar` | začátek 1–2 z 4 | 222,3°–231,4° | 4 / 282,6° | `d` 3/4 | `daram` / `okal` | – / `l` `d` `r` | `v r` -27,6° / `d o l` +25,4° | P2 `v` +8,6° |  |
| `pe` | P1 #30 (148,3°) `pchchy` | začátek 1–2 z 6 | 148,3°–156,2° | 3 / 208,0° | `r` 4/3 | `oty` / `a` | – / `r` `v` | `s y` -51,2° / `a r` +11,1° | P2 `v` +2,7° | o -10 položek, -74,6°, -16 míst řady |
| `ey` | P1 #30 (148,3°) `pchchy` (6 míst) | konec 5–6 z 6 | 148,3°–156,2° | 3 / 208,0° | `r` 4/3 | `oty` / `a` | – / `r` `v` | `s y` -51,2° / `a r` +11,1° | P2 `v` +2,7° | stejná položka |

### `qoty`

| kus | odkud | část | úhel | ¼ / od čáry | řada | před / za | ven / dovnitř | značky před / za | zobáček | vztah k předchozímu |
|---|---|---|---|---|---|---|---|---|---|---|
| `qo` | P1 #40 (222,3°) `qokar` | začátek 1–2 z 4 | 222,3°–231,4° | 4 / 282,6° | `d` 3/4 | `daram` / `okal` | – / `l` `d` `r` | `v r` -27,6° / `d o l` +25,4° | P2 `v` +8,6° |  |
| `ty` | P1 #29 (143,8°) `oty` (3 míst) | konec 2–3 z 3 | 143,8°–147,7° | 3 / 201,5° | `d` 3/3 | `dkals` / `pchchy` | – / `d` | `s y` -44,7° / `a r` +17,7° | P2 `v` +9,3° | o -11 položek, -81,1°, -17 míst řady, stejné místo řady v jiné čtvrtině |

### `chedaiir`

| kus | odkud | část | úhel | ¼ / od čáry | řada | před / za | ven / dovnitř | značky před / za | zobáček | vztah k předchozímu |
|---|---|---|---|---|---|---|---|---|---|---|
| `eee` | P3 #16 (102,4°) `chedaiin` (16 míst) | začátek 1–3 z 5 | 102,4°–120,0° | 2 / 166,9° | `171` 14/2 | `y` / `k` | `170` `171` `y` / `r` `y` `t` | `s y` -13,5° / `k` +15,1° | P2 `169v` -20,9° |  |
| `daiir` | P1 #25 (104,5°) `daiir` | celá | 104,5°–111,6° | 2 / 163,8° | `170` 13/2 | `y` / `otey` | – / `170` `171` | `s y` -7,0° / `a r` +55,4° | P2 `169v` -17,8° | jiný prstenec, stejný paprsek, -3,1°, -1 míst řady |

### `chees`

| kus | odkud | část | úhel | ¼ / od čáry | řada | před / za | ven / dovnitř | značky před / za | zobáček | vztah k předchozímu |
|---|---|---|---|---|---|---|---|---|---|---|
| `eeees` | P1 #9 (357,8°) `soefchees` | konec 5–9 z 9 | 357,8°–8,4° | 1 / 58,8° | `t` 11/1 | `d` / `l` | – / `169v` `t` | `o d` -8,4° / `l m` +9,7° | P2 `169v` -6,4° |  |

### `kardy`

| kus | odkud | část | úhel | ¼ / od čáry | řada | před / za | ven / dovnitř | značky před / za | zobáček | vztah k předchozímu |
|---|---|---|---|---|---|---|---|---|---|---|
| `kar` | P1 #35 (182,7°) `karody` (2 míst) | začátek 1–2 z 5 | 182,7°–192,2° | 3 / 243,2° | `t` 11/3 | `dal` / `v` | – / `169v` `t` `r` | `a r` -24,0° / `v r` +11,9° | P2 `169v` -6,7° |  |
| `dy` | P1 #35 (182,7°) `karody` (13 míst) | konec 4–5 z 5 | 182,7°–192,2° | 3 / 243,2° | `t` 11/3 | `dal` / `v` | – / `169v` `t` `r` | `a r` -24,0° / `v r` +11,9° | P2 `169v` -6,7° | stejná položka |

### `qokchey`

| kus | odkud | část | úhel | ¼ / od čáry | řada | před / za | ven / dovnitř | značky před / za | zobáček | vztah k předchozímu |
|---|---|---|---|---|---|---|---|---|---|---|
| `qok` | P1 #40 (222,3°) `qokar` | začátek 1–3 z 4 | 222,3°–231,4° | 4 / 282,6° | `d` 3/4 | `daram` / `okal` | – / `l` `d` `r` | `v r` -27,6° / `d o l` +25,4° | P2 `v` +8,6° |  |
| `eeey` | P1 #30 (148,3°) `pchchy` (2 míst) | konec 3–6 z 6 | 148,3°–156,2° | 3 / 208,0° | `r` 4/3 | `oty` / `a` | – / `r` `v` | `s y` -51,2° / `a r` +11,1° | P2 `v` +2,7° | o -10 položek, -74,6°, -16 míst řady |

### `qokaiir`

| kus | odkud | část | úhel | ¼ / od čáry | řada | před / za | ven / dovnitř | značky před / za | zobáček | vztah k předchozímu |
|---|---|---|---|---|---|---|---|---|---|---|
| `qok` | P1 #40 (222,3°) `qokar` | začátek 1–3 z 4 | 222,3°–231,4° | 4 / 282,6° | `d` 3/4 | `daram` / `okal` | – / `l` `d` `r` | `v r` -27,6° / `d o l` +25,4° | P2 `v` +8,6° |  |
| `aiir` | P1 #25 (104,5°) `daiir` | konec 2 z 2 | 104,5°–111,6° | 2 / 163,8° | `170` 13/2 | `y` / `otey` | – / `170` `171` | `s y` -7,0° / `a r` +55,4° | P2 `169v` -17,8° | o -15 položek, -118,8°, -24 míst řady |

### `cheky`

| kus | odkud | část | úhel | ¼ / od čáry | řada | před / za | ven / dovnitř | značky před / za | zobáček | vztah k předchozímu |
|---|---|---|---|---|---|---|---|---|---|---|
| `eeeky` | P4 #31 (228,8°) `sheky` (3 míst) | konec 2–6 z 6, položka čtena `seeeky` | 228,8°–243,8° | 4 / 292,1° | `v` 5/4 | `otodal` / `oteeody` | `dal` `172` `daiin` / – | `o r y t l s d y` -107,9° / `x s l` +45,6° | P2 `v` -0,8° |  |

### `daly`

| kus | odkud | část | úhel | ¼ / od čáry | řada | před / za | ven / dovnitř | značky před / za | zobáček | vztah k předchozímu |
|---|---|---|---|---|---|---|---|---|---|---|
| `daly` | S (255,0°) `otardaly` | konec 4–6 z 6 | 255,0°–306,0° | 4 / 336,2° | `170` 13/4 | – / – | `o` `v` `oteeody` `x` `s` `l` / – | – / – | P3 `v` +13,5° |  |

### `daiin`

| kus | odkud | část | úhel | ¼ / od čáry | řada | před / za | ven / dovnitř | značky před / za | zobáček | vztah k předchozímu |
|---|---|---|---|---|---|---|---|---|---|---|
| `daiin` | P3 #1 (305,6°) `daiin` (3 míst) | celá | 305,6°–314,8° | 1 / 5,9° | `o` 1/1 | `v` / `otey` | `o` `l` / `v` `l` | – / `o d` +52,5° | P1 `v` -1,1° |  |

### `dalshedy`

| kus | odkud | část | úhel | ¼ / od čáry | řada | před / za | ven / dovnitř | značky před / za | zobáček | vztah k předchozímu |
|---|---|---|---|---|---|---|---|---|---|---|
| `dal` | P1 #34 (176,6°) `dal` (7 míst) | celá | 176,6°–180,7° | 3 / 234,4° | `169v` 10/3 | `opaiin` / `karody` | – / `p` `169v` | `a r` -15,2° / `v r` +20,7° | P2 `169v` +2,1° |  |
| `de` | P3 #20 (154,3°) `deeodal` (25 míst) | začátek 1–2 z 6 | 154,3°–169,1° | 3 / 217,4° | `x` 6/3 | `x` / `vo` | `v` `x` `k` `m` / `dar` | `x` -13,1° / `vo` +14,6° | P2 `v` -6,7° | jiný prstenec, -16,9°, -4 míst řady |
| `eedy` | P1 #27 (123,0°) `dshdy` (3 míst) | konec 3–6 z 6, položka čtena `dseedy` | 123,0°–130,3° | 2 / 182,4° | `e` 16/2 | `otey` / `dkals` | – / `e` `172` | `s y` -25,6° / `a r` +36,8° | P2 `v` +28,4° | jiný prstenec, -35,1°, -7 míst řady |

### `lkarol`

| kus | odkud | část | úhel | ¼ / od čáry | řada | před / za | ven / dovnitř | značky před / za | zobáček | vztah k předchozímu |
|---|---|---|---|---|---|---|---|---|---|---|
| `lk` | P3 #10 (32,1°) `lkeeol` (2 míst) | začátek 1–2 z 6 | 32,1°–45,9° | 1 / 94,7° | `172` 17/1 | `o` / `dkedar` | `e` `172` / `y` `l` `k` | `l o` -11,3° / `yf` +31,9° | P2 `v` +26,2° |  |
| `ar` | P4 #19 (85,9°) `ar` (20 míst) | celá | 85,9°–93,3° | 2 / 145,3° | `169v` 10/2 | `171` / `o` | `aros` `s` / – | `d 170 e f s y l k x l r 171` -51,4° / `o r y t l s d y` +38,8° | P2 `169v` +0,7° | jiný prstenec, +50,6°, +10 míst řady |
| `ol` | P1 #19 (61,8°) `ofol` (3 míst) | konec 3–4 z 4 | 61,8°–67,2° | 2 / 120,2° | `v` 5/2 | `sh` / `sar` | – / `r` `v` | `sh` -7,6° / `s y` +36,6° | P2 `v` +0,7° | jiný prstenec, -25,1°, -5 míst řady |

### `ol`

| kus | odkud | část | úhel | ¼ / od čáry | řada | před / za | ven / dovnitř | značky před / za | zobáček | vztah k předchozímu |
|---|---|---|---|---|---|---|---|---|---|---|
| `ol` | P1 #19 (61,8°) `ofol` (3 míst) | konec 3–4 z 4 | 61,8°–67,2° | 2 / 120,2° | `v` 5/2 | `sh` / `sar` | – / `r` `v` | `sh` -7,6° / `s y` +36,6° | P2 `v` +0,7° |  |

### `cheeky`

| kus | odkud | část | úhel | ¼ / od čáry | řada | před / za | ven / dovnitř | značky před / za | zobáček | vztah k předchozímu |
|---|---|---|---|---|---|---|---|---|---|---|
| `ee` | P1 #46 (258,7°) `shkeal` (83 míst) | začátek 1–2 z 6, položka čtena `eeskeal` | 258,7°–268,1° | 4 / 319,1° | `169v` 10/4 | `l` / `dydas` | – / `169v` `t` | `d o l` -11,1° / `o k` +22,6° | P2 `169v` -2,8° |  |
| `eeky` | P4 #31 (228,8°) `sheky` (6 míst) | konec 3–6 z 6, položka čtena `seeeky` | 228,8°–243,8° | 4 / 292,1° | `v` 5/4 | `otodal` / `oteeody` | `dal` `172` `daiin` / – | `o r y t l s d y` -107,9° / `x s l` +45,6° | P2 `v` -0,8° | jiný prstenec, -27,1°, -5 míst řady |

### `daiir`

| kus | odkud | část | úhel | ¼ / od čáry | řada | před / za | ven / dovnitř | značky před / za | zobáček | vztah k předchozímu |
|---|---|---|---|---|---|---|---|---|---|---|
| `daiir` | P1 #25 (104,5°) `daiir` | celá | 104,5°–111,6° | 2 / 163,8° | `170` 13/2 | `y` / `otey` | – / `170` `171` | `s y` -7,0° / `a r` +55,4° | P2 `169v` -17,8° |  |

### `chky`

| kus | odkud | část | úhel | ¼ / od čáry | řada | před / za | ven / dovnitř | značky před / za | zobáček | vztah k předchozímu |
|---|---|---|---|---|---|---|---|---|---|---|
| `eeky` | P4 #31 (228,8°) `sheky` (6 míst) | konec 3–6 z 6, položka čtena `seeeky` | 228,8°–243,8° | 4 / 292,1° | `v` 5/4 | `otodal` / `oteeody` | `dal` `172` `daiin` / – | `o r y t l s d y` -107,9° / `x s l` +45,6° | P2 `v` -0,8° |  |

### `axor`

| kus | odkud | část | úhel | ¼ / od čáry | řada | před / za | ven / dovnitř | značky před / za | zobáček | vztah k předchozímu |
|---|---|---|---|---|---|---|---|---|---|---|
| `a` | P1 #31 (158,6°) `a` (2 míst) | celá | 158,6°–160,3° | 3 / 215,2° | `x` 6/3 | `pchchy` / `r` | – / `x` | `s y` -58,4° / `r` +4,0° | P2 `v` -4,4° |  |
| `x` | P2 #40 (158,6°, řada 6/3) `x` (7 míst) | celá | 158,6°–162,1° | 3 / 216,1° | `x` 6/3 | `v` / `k` | `a` / `deeodal` | – / – | P2 `v` -5,3° | jiný prstenec, stejný paprsek, +0,9°, +0 míst řady |
| `or` | P3 #22 (181,9°) `tchor` (4 míst) | konec 4–5 z 5 | 181,9°–196,2° | 3 / 244,8° | `r` 12/3 | `vo` / `sh` | `169v` `t` `r` `170` / `teodar` | `vo` -12,7° / `sh` +12,1° | P1 `v` +7,3° | jiný prstenec, +28,7°, +6 míst řady |

### `akar`

| kus | odkud | část | úhel | ¼ / od čáry | řada | před / za | ven / dovnitř | značky před / za | zobáček | vztah k předchozímu |
|---|---|---|---|---|---|---|---|---|---|---|
| `a` | P1 #31 (158,6°) `a` (2 míst) | celá | 158,6°–160,3° | 3 / 215,2° | `x` 6/3 | `pchchy` / `r` | – / `x` | `s y` -58,4° / `r` +4,0° | P2 `v` -4,4° |  |
| `kar` | P1 #35 (182,7°) `karody` (2 míst) | začátek 1–2 z 5 | 182,7°–192,2° | 3 / 243,2° | `t` 11/3 | `dal` / `v` | – / `169v` `t` `r` | `a r` -24,0° / `v r` +11,9° | P2 `169v` -6,7° | o +4 položek, +28,0°, +5 míst řady |

### `akarsh`

| kus | odkud | část | úhel | ¼ / od čáry | řada | před / za | ven / dovnitř | značky před / za | zobáček | vztah k předchozímu |
|---|---|---|---|---|---|---|---|---|---|---|
| `a` | P1 #31 (158,6°) `a` (2 míst) | celá | 158,6°–160,3° | 3 / 215,2° | `x` 6/3 | `pchchy` / `r` | – / `x` | `s y` -58,4° / `r` +4,0° | P2 `v` -4,4° |  |
| `kar` | P1 #35 (182,7°) `karody` (2 míst) | začátek 1–2 z 5 | 182,7°–192,2° | 3 / 243,2° | `t` 11/3 | `dal` / `v` | – / `169v` `t` `r` | `a r` -24,0° / `v r` +11,9° | P2 `169v` -6,7° | o +4 položek, +28,0°, +5 míst řady |
| `dee` | P3 #20 (154,3°) `deeodal` (14 míst) | začátek 1–3 z 6 | 154,3°–169,1° | 3 / 217,4° | `x` 6/3 | `x` / `vo` | `v` `x` `k` `m` / `dar` | `x` -13,1° / `vo` +14,6° | P2 `v` -6,7° | jiný prstenec, -25,7°, -5 míst řady |

### `sh`

| kus | odkud | část | úhel | ¼ / od čáry | řada | před / za | ven / dovnitř | značky před / za | zobáček | vztah k předchozímu |
|---|---|---|---|---|---|---|---|---|---|---|
| `dee` | P1 #27 (123,0°) `dshdy` (14 míst) | začátek 1–3 z 6, položka čtena `deesdy` | 123,0°–130,3° | 2 / 182,4° | `e` 16/2 | `otey` / `dkals` | – / `e` `172` | `s y` -25,6° / `a r` +36,8° | P2 `v` +28,4° |  |

### `shy`

| kus | odkud | část | úhel | ¼ / od čáry | řada | před / za | ven / dovnitř | značky před / za | zobáček | vztah k předchozímu |
|---|---|---|---|---|---|---|---|---|---|---|
| `eedy` | P1 #27 (123,0°) `dshdy` (3 míst) | konec 3–6 z 6, položka čtena `dseedy` | 123,0°–130,3° | 2 / 182,4° | `e` 16/2 | `otey` / `dkals` | – / `e` `172` | `s y` -25,6° / `a r` +36,8° | P2 `v` +28,4° |  |

### `y`

| kus | odkud | část | úhel | ¼ / od čáry | řada | před / za | ven / dovnitř | značky před / za | zobáček | vztah k předchozímu |
|---|---|---|---|---|---|---|---|---|---|---|
| `y` | P1 #24 (100,2°) `y` (46 míst) | celá | 100,2°–101,9° | 2 / 156,8° | `r` 12/2 | `s` / `daiir` | – / `r` | `s` -3,6° / `a r` +62,4° | P2 `169v` -10,8° |  |

### `pchof`

| kus | odkud | část | úhel | ¼ / od čáry | řada | před / za | ven / dovnitř | značky před / za | zobáček | vztah k předchozímu |
|---|---|---|---|---|---|---|---|---|---|---|
| `pee` | P1 #30 (148,3°) `pchchy` | začátek 1–3 z 6 | 148,3°–156,2° | 3 / 208,0° | `r` 4/3 | `oty` / `a` | – / `r` `v` | `s y` -51,2° / `a r` +11,1° | P2 `v` +2,7° |  |
| `of` | S (224,0°) `ocfhor` (3 míst) | začátek 1–2 z 6, položka čtena `ofeeor` | 224,0°–224,0° | 4 / 279,7° | `l` 2/4 | – / – | `otodal` / – | – / – | P2 `v` +11,5° | jiný prstenec, +71,7°, +15 míst řady |

### `sholfosdaiin`

| kus | odkud | část | úhel | ¼ / od čáry | řada | před / za | ven / dovnitř | značky před / za | zobáček | vztah k předchozímu |
|---|---|---|---|---|---|---|---|---|---|---|
| `de` | P1 #14 (30,2°) `defo` (25 míst) | začátek 1–2 z 4 | 30,2°–35,1° | 1 / 88,4° | `e` 16/1 | `okey` / `f` | – / `y` `e` | `l m` -19,9° / `f o` +8,4° | P2 `v` +32,5° |  |
| `eol` | P3 #10 (32,1°) `lkeeol` | konec 4–6 z 6 | 32,1°–45,9° | 1 / 94,7° | `172` 17/1 | `o` / `dkedar` | `e` `172` / `y` `l` `k` | `l o` -11,3° / `yf` +31,9° | P2 `v` +26,2° | jiný prstenec, stejný paprsek, +6,3°, +1 míst řady |
| `fo` | P1 #14 (30,2°) `defo` (3 míst) | konec 3–4 z 4 | 30,2°–35,1° | 1 / 88,4° | `e` 16/1 | `okey` / `f` | – / `y` `e` | `l m` -19,9° / `f o` +8,4° | P2 `v` +32,5° | jiný prstenec, stejný paprsek, -6,3°, -1 míst řady |
| `sd` | P1 #27 (123,0°) `dshdy` | uvnitř 4–5 z 6, položka čtena `deesdy` | 123,0°–130,3° | 2 / 182,4° | `e` 16/2 | `otey` / `dkals` | – / `e` `172` | `s y` -25,6° / `a r` +36,8° | P2 `v` +28,4° | o +13 položek, +94,0°, +17 míst řady, stejné místo řady v jiné čtvrtině |
| `aiin` | P3 #28 (256,1°) `aiin` (7 míst) | celá | 256,1°–264,7° | 4 / 316,1° | `169v` 10/4 | `daiin` / `otal` | `p` `169v` `t` / `oteeody` | `172` -25,2° / `v` +33,6° | P2 `169v` +0,2° | jiný prstenec, +133,8°, +28 míst řady |

### `qotar`

| kus | odkud | část | úhel | ¼ / od čáry | řada | před / za | ven / dovnitř | značky před / za | zobáček | vztah k předchozímu |
|---|---|---|---|---|---|---|---|---|---|---|
| `qo` | P1 #40 (222,3°) `qokar` | začátek 1–2 z 4 | 222,3°–231,4° | 4 / 282,6° | `d` 3/4 | `daram` / `okal` | – / `l` `d` `r` | `v r` -27,6° / `d o l` +25,4° | P2 `v` +8,6° |  |
| `tar` | S (255,0°) `otardaly` | uvnitř 2–3 z 6 | 255,0°–306,0° | 4 / 336,2° | `170` 13/4 | – / – | `o` `v` `oteeody` `x` `s` `l` / – | – / – | P3 `v` +13,5° | jiný prstenec, +53,6°, +10 míst řady |

### `otalor`

| kus | odkud | část | úhel | ¼ / od čáry | řada | před / za | ven / dovnitř | značky před / za | zobáček | vztah k předchozímu |
|---|---|---|---|---|---|---|---|---|---|---|
| `otal` | P3 #29 (267,7°) `otal` | celá | 267,7°–278,0° | 4 / 328,6° | `r` 12/4 | `aiin` / `daro` | `t` `r` `170` / `oteeody` `x` | `172` -37,7° / `v` +21,1° | P2 `169v` -12,2° |  |
| `or` | S (224,0°) `ocfhor` (4 míst) | konec 5–6 z 6, položka čtena `ofeeor` | 224,0°–224,0° | 4 / 279,7° | `l` 2/4 | – / – | `otodal` / – | – / – | P2 `v` +11,5° | jiný prstenec, -48,9°, -10 míst řady |

### `fchedys`

| kus | odkud | část | úhel | ¼ / od čáry | řada | před / za | ven / dovnitř | značky před / za | zobáček | vztah k předchozímu |
|---|---|---|---|---|---|---|---|---|---|---|
| `fe` | P1 #9 (357,8°) `soefchees` (4 míst) | uvnitř 4–5 z 9 | 357,8°–8,4° | 1 / 58,8° | `t` 11/1 | `d` / `l` | – / `169v` `t` | `o d` -8,4° / `l m` +9,7° | P2 `169v` -6,4° |  |
| `eedy` | P1 #27 (123,0°) `dshdy` (3 míst) | konec 3–6 z 6, položka čtena `dseedy` | 123,0°–130,3° | 2 / 182,4° | `e` 16/2 | `otey` / `dkals` | – / `e` `172` | `s y` -25,6° / `a r` +36,8° | P2 `v` +28,4° | o +18 položek, +123,6°, +22 míst řady |
| `s` | P4 #25 (135,3°) `s` (49 míst) | celá | 135,3°–139,4° | 3 / 193,1° | `o` 1/3 | `l` / `d` | `chety` / `oparairdly` `okeely` | `o r y t l` -24,4° / `d y` +15,7° | P2 `v` +17,7° | jiný prstenec, +10,7°, +2 míst řady |

### `odair`

| kus | odkud | část | úhel | ¼ / od čáry | řada | před / za | ven / dovnitř | značky před / za | zobáček | vztah k předchozímu |
|---|---|---|---|---|---|---|---|---|---|---|
| `o` | P1 #7 (351,2°) `o` (58 míst) | celá | 351,2°–352,5° | 1 / 47,6° | `f` 9/1 | `okees` / `d` | – / `f` | `vs ar` -12,3° / `d` +2,8° | P2 `169v` +4,8° |  |
| `dair` | V (317,0°) `dairal` | začátek 1–2 z 3 | 317,0°–317,0° | 1 / 12,7° | `d` 3/1 | – / – | – / `saly` | – / – | P1 `v` -7,8° | jiný prstenec, -34,9°, -6 míst řady |

### `ofaram`

| kus | odkud | část | úhel | ¼ / od čáry | řada | před / za | ven / dovnitř | značky před / za | zobáček | vztah k předchozímu |
|---|---|---|---|---|---|---|---|---|---|---|
| `of` | P1 #19 (61,8°) `ofol` (3 míst) | začátek 1–2 z 4 | 61,8°–67,2° | 2 / 120,2° | `v` 5/2 | `sh` / `sar` | – / `r` `v` | `sh` -7,6° / `s y` +36,6° | P2 `v` +0,7° |  |
| `aram` | S (43,0°) `otodaram` (2 míst) | konec 5–6 z 6 | 43,0°–72,0° | 2 / 113,2° | `d` 3/2 | – / – | `k` `x` `l` `r` / – | – / – | P2 `v` +7,7° | jiný prstenec, stejný paprsek, -7,0°, -2 míst řady |

### `dalcheeeky`

| kus | odkud | část | úhel | ¼ / od čáry | řada | před / za | ven / dovnitř | značky před / za | zobáček | vztah k předchozímu |
|---|---|---|---|---|---|---|---|---|---|---|
| `dal` | P1 #34 (176,6°) `dal` (7 míst) | celá | 176,6°–180,7° | 3 / 234,4° | `169v` 10/3 | `opaiin` / `karody` | – / `p` `169v` | `a r` -15,2° / `v r` +20,7° | P2 `169v` +2,1° |  |
| `ee` | P3 #18 (130,9°) `chety` (83 míst) | začátek 1–2 z 5 | 130,9°–141,6° | 3 / 192,0° | `o` 1/3 | `k` / `x` | `172` `o` `l` / `s` | `k` -10,0° / `x` +12,4° | P2 `v` +18,8° | jiný prstenec, -42,4°, -9 míst řady |
| `eeeky` | P4 #31 (228,8°) `sheky` (3 míst) | konec 2–6 z 6, položka čtena `seeeky` | 228,8°–243,8° | 4 / 292,1° | `v` 5/4 | `otodal` / `oteeody` | `dal` `172` `daiin` / – | `o r y t l s d y` -107,9° / `x s l` +45,6° | P2 `v` -0,8° | jiný prstenec, +100,1°, +21 míst řady |

### `sheol`

| kus | odkud | část | úhel | ¼ / od čáry | řada | před / za | ven / dovnitř | značky před / za | zobáček | vztah k předchozímu |
|---|---|---|---|---|---|---|---|---|---|---|
| `de` | P1 #14 (30,2°) `defo` (25 míst) | začátek 1–2 z 4 | 30,2°–35,1° | 1 / 88,4° | `e` 16/1 | `okey` / `f` | – / `y` `e` | `l m` -19,9° / `f o` +8,4° | P2 `v` +32,5° |  |
| `eeol` | P3 #10 (32,1°) `lkeeol` | konec 3–6 z 6 | 32,1°–45,9° | 1 / 94,7° | `172` 17/1 | `o` / `dkedar` | `e` `172` / `y` `l` `k` | `l o` -11,3° / `yf` +31,9° | P2 `v` +26,2° | jiný prstenec, stejný paprsek, +6,3°, +1 míst řady |

### `dairody`

| kus | odkud | část | úhel | ¼ / od čáry | řada | před / za | ven / dovnitř | značky před / za | zobáček | vztah k předchozímu |
|---|---|---|---|---|---|---|---|---|---|---|
| `dair` | V (317,0°) `dairal` | začátek 1–2 z 3 | 317,0°–317,0° | 1 / 12,7° | `d` 3/1 | – / – | – / `saly` | – / – | P1 `v` -7,8° |  |
| `ody` | P4 #32 (248,8°) `oteeody` (2 míst) | konec 5–7 z 7 | 248,8°–269,0° | 4 / 314,6° | `169v` 10/4 | `sheky` / `x` | `daiin` `aiin` `otal` / `otardaly` | `o r y t l s d y` -130,5° / `x s l` +23,0° | P2 `169v` +1,7° | jiný prstenec, -58,1°, -10 míst řady |

### `chekchy`

| kus | odkud | část | úhel | ¼ / od čáry | řada | před / za | ven / dovnitř | značky před / za | zobáček | vztah k předchozímu |
|---|---|---|---|---|---|---|---|---|---|---|
| `eee` | P3 #16 (102,4°) `chedaiin` (16 míst) | začátek 1–3 z 5 | 102,4°–120,0° | 2 / 166,9° | `171` 14/2 | `y` / `k` | `170` `171` `y` / `r` `y` `t` | `s y` -13,5° / `k` +15,1° | P2 `169v` -20,9° |  |
| `keey` | P1 #38 (202,3°) `okeey` | konec 2–5 z 5 | 202,3°–209,3° | 3 / 261,5° | `y` 15/3 | `r` / `daram` | – / `171` `y` | `v r` -6,5° / `d o l` +46,5° | P1 `v` -9,5° | jiný prstenec, +94,6°, +18 míst řady |

### `shed`

| kus | odkud | část | úhel | ¼ / od čáry | řada | před / za | ven / dovnitř | značky před / za | zobáček | vztah k předchozímu |
|---|---|---|---|---|---|---|---|---|---|---|
| `de` | P1 #14 (30,2°) `defo` (25 míst) | začátek 1–2 z 4 | 30,2°–35,1° | 1 / 88,4° | `e` 16/1 | `okey` / `f` | – / `y` `e` | `l m` -19,9° / `f o` +8,4° | P2 `v` +32,5° |  |
| `eed` | P3 #4 (344,1°) `shes` (12 míst) | začátek 1–3 z 5, položka čtena `eedes` | 344,1°–353,1° | 1 / 44,3° | `f` 9/1 | `ofchey` / `o` | `m` `f` / `aiin` `d` | – / `o d` +14,1° | P2 `169v` +8,1° | jiný prstenec, -44,1°, -7 míst řady |

### `ykesho`

| kus | odkud | část | úhel | ¼ / od čáry | řada | před / za | ven / dovnitř | značky před / za | zobáček | vztah k předchozímu |
|---|---|---|---|---|---|---|---|---|---|---|
| `y` | P1 #24 (100,2°) `y` (46 míst) | celá | 100,2°–101,9° | 2 / 156,8° | `r` 12/2 | `s` / `daiir` | – / `r` | `s` -3,6° / `a r` +62,4° | P2 `169v` -10,8° |  |
| `ke` | P3 #24 (207,2°) `kedar` (20 míst) | začátek 1–2 z 4 | 207,2°–220,3° | 3 / 269,5° | `e` 16/3 | `sh` / `dal` | `y` `e` `172` `o` / `otodal` | `sh` -12,6° / `172` +21,4° | P1 `v` -17,4° | jiný prstenec, +112,7°, +21 míst řady |
| `deeo` | P3 #20 (154,3°) `deeodal` | začátek 1–4 z 6 | 154,3°–169,1° | 3 / 217,4° | `x` 6/3 | `x` / `vo` | `v` `x` `k` `m` / `dar` | `x` -13,1° / `vo` +14,6° | P2 `v` -6,7° | o -4 položek, -52,0°, -10 míst řady |

### `l`

| kus | odkud | část | úhel | ¼ / od čáry | řada | před / za | ven / dovnitř | značky před / za | zobáček | vztah k předchozímu |
|---|---|---|---|---|---|---|---|---|---|---|
| `l` | P1 #10 (9,4°) `l` (18 míst) | celá | 9,4°–11,1° | 1 / 66,0° | `r` 12/1 | `soefchees` / `m` | – / `r` | `o d` -15,6° / `m` +2,5° | P2 `169v` -13,6° |  |

### `lor`

| kus | odkud | část | úhel | ¼ / od čáry | řada | před / za | ven / dovnitř | značky před / za | zobáček | vztah k předchozímu |
|---|---|---|---|---|---|---|---|---|---|---|
| `l` | P1 #10 (9,4°) `l` (18 míst) | celá | 9,4°–11,1° | 1 / 66,0° | `r` 12/1 | `soefchees` / `m` | – / `r` | `o d` -15,6° / `m` +2,5° | P2 `169v` -13,6° |  |
| `or` | S (224,0°) `ocfhor` (4 míst) | konec 5–6 z 6, položka čtena `ofeeor` | 224,0°–224,0° | 4 / 279,7° | `l` 2/4 | – / – | `otodal` / – | – / – | P2 `v` +11,5° | jiný prstenec, -146,3°, -27 míst řady |

### `sheor`

| kus | odkud | část | úhel | ¼ / od čáry | řada | před / za | ven / dovnitř | značky před / za | zobáček | vztah k předchozímu |
|---|---|---|---|---|---|---|---|---|---|---|
| `de` | P1 #14 (30,2°) `defo` (25 míst) | začátek 1–2 z 4 | 30,2°–35,1° | 1 / 88,4° | `e` 16/1 | `okey` / `f` | – / `y` `e` | `l m` -19,9° / `f o` +8,4° | P2 `v` +32,5° |  |
| `eeor` | P3 #22 (181,9°) `tchor` (2 míst) | konec 2–5 z 5 | 181,9°–196,2° | 3 / 244,8° | `r` 12/3 | `vo` / `sh` | `169v` `t` `r` `170` / `teodar` | `vo` -12,7° / `sh` +12,1° | P1 `v` +7,3° | jiný prstenec, +156,4°, +30 míst řady |

### `cheal`

| kus | odkud | část | úhel | ¼ / od čáry | řada | před / za | ven / dovnitř | značky před / za | zobáček | vztah k předchozímu |
|---|---|---|---|---|---|---|---|---|---|---|
| `ee` | P1 #46 (258,7°) `shkeal` (83 míst) | začátek 1–2 z 6, položka čtena `eeskeal` | 258,7°–268,1° | 4 / 319,1° | `169v` 10/4 | `l` / `dydas` | – / `169v` `t` | `d o l` -11,1° / `o k` +22,6° | P2 `169v` -2,8° |  |
| `eal` | P1 #46 (258,7°) `shkeal` (9 míst) | konec 5–6 z 6, položka čtena `seekeal` | 258,7°–268,1° | 4 / 319,1° | `169v` 10/4 | `l` / `dydas` | – / `169v` `t` | `d o l` -11,1° / `o k` +22,6° | P2 `169v` -2,8° | stejná položka |

### `dorshedy`

| kus | odkud | část | úhel | ¼ / od čáry | řada | před / za | ven / dovnitř | značky před / za | zobáček | vztah k předchozímu |
|---|---|---|---|---|---|---|---|---|---|---|
| `d` | P1 #8 (353,9°) `d` (80 míst) | celá | 353,9°–355,4° | 1 / 50,4° | `169v` 10/1 | `o` / `soefchees` | – / `169v` | `o` -2,8° / `l m` +18,1° | P2 `169v` +2,0° |  |
| `or` | S (224,0°) `ocfhor` (4 míst) | konec 5–6 z 6, položka čtena `ofeeor` | 224,0°–224,0° | 4 / 279,7° | `l` 2/4 | – / – | `otodal` / – | – / – | P2 `v` +11,5° | jiný prstenec, -130,7°, -25 míst řady |
| `de` | P4 #31 (228,8°) `sheky` (25 míst) | začátek 1–2 z 6, položka čtena `deeeky` | 228,8°–243,8° | 4 / 292,1° | `v` 5/4 | `otodal` / `oteeody` | `dal` `172` `daiin` / – | `o r y t l s d y` -107,9° / `x s l` +45,6° | P2 `v` -0,8° | jiný prstenec, +12,3°, +3 míst řady |
| `eedy` | P1 #27 (123,0°) `dshdy` (3 míst) | konec 3–6 z 6, položka čtena `dseedy` | 123,0°–130,3° | 2 / 182,4° | `e` 16/2 | `otey` / `dkals` | – / `e` `172` | `s y` -25,6° / `a r` +36,8° | P2 `v` +28,4° | jiný prstenec, -109,7°, -23 míst řady |

### `okar`

| kus | odkud | část | úhel | ¼ / od čáry | řada | před / za | ven / dovnitř | značky před / za | zobáček | vztah k předchozímu |
|---|---|---|---|---|---|---|---|---|---|---|
| `okar` | P1 #40 (222,3°) `qokar` | konec 2–4 z 4 | 222,3°–231,4° | 4 / 282,6° | `d` 3/4 | `daram` / `okal` | – / `l` `d` `r` | `v r` -27,6° / `d o l` +25,4° | P2 `v` +8,6° |  |

### `kcheody`

| kus | odkud | část | úhel | ¼ / od čáry | řada | před / za | ven / dovnitř | značky před / za | zobáček | vztah k předchozímu |
|---|---|---|---|---|---|---|---|---|---|---|
| `ke` | P3 #24 (207,2°) `kedar` (20 míst) | začátek 1–2 z 4 | 207,2°–220,3° | 3 / 269,5° | `e` 16/3 | `sh` / `dal` | `y` `e` `172` `o` / `otodal` | `sh` -12,6° / `172` +21,4° | P1 `v` -17,4° |  |
| `eeody` | P4 #32 (248,8°) `oteeody` | konec 3–7 z 7 | 248,8°–269,0° | 4 / 314,6° | `169v` 10/4 | `sheky` / `x` | `daiin` `aiin` `otal` / `otardaly` | `o r y t l s d y` -130,5° / `x s l` +23,0° | P2 `169v` +1,7° | jiný prstenec, +45,1°, +11 míst řady |

### `chxar`

| kus | odkud | část | úhel | ¼ / od čáry | řada | před / za | ven / dovnitř | značky před / za | zobáček | vztah k předchozímu |
|---|---|---|---|---|---|---|---|---|---|---|
| `ee` | P1 #46 (258,7°) `shkeal` (83 míst) | začátek 1–2 z 6, položka čtena `eeskeal` | 258,7°–268,1° | 4 / 319,1° | `169v` 10/4 | `l` / `dydas` | – / `169v` `t` | `d o l` -11,1° / `o k` +22,6° | P2 `169v` -2,8° |  |
| `x` | P4 #33 (272,1°) `x` (7 míst) | celá | 272,1°–277,8° | 4 / 330,7° | `r` 12/4 | `oteeody` / `s` | `otal` / `otardaly` | `o r y t l s d y` -146,5° / `s l` +11,2° | P2 `169v` -14,3° | jiný prstenec, +11,6°, +2 míst řady |
| `ar` | P4 #19 (85,9°) `ar` (20 míst) | celá | 85,9°–93,3° | 2 / 145,3° | `169v` 10/2 | `171` / `o` | `aros` `s` / – | `d 170 e f s y l k x l r 171` -51,4° / `o r y t l s d y` +38,8° | P2 `169v` +0,7° | o -14 položek, +174,7°, +32 míst řady |

### `fchdar`

| kus | odkud | část | úhel | ¼ / od čáry | řada | před / za | ven / dovnitř | značky před / za | zobáček | vztah k předchozímu |
|---|---|---|---|---|---|---|---|---|---|---|
| `fee` | P1 #9 (357,8°) `soefchees` (3 míst) | uvnitř 4–6 z 9 | 357,8°–8,4° | 1 / 58,8° | `t` 11/1 | `d` / `l` | – / `169v` `t` | `o d` -8,4° / `l m` +9,7° | P2 `169v` -6,4° |  |
| `dar` | P4 #28 (160,6°) `dar` (7 míst) | celá | 160,6°–172,4° | 3 / 222,2° | `k` 7/3 | `y` / `teodar` | `deeodal` / – | `o r y t l s d y` -38,1° / `x s l` +115,5° | P3 `vo` +9,8° | jiný prstenec, +163,4°, +30 míst řady |

### `cheor`

| kus | odkud | část | úhel | ¼ / od čáry | řada | před / za | ven / dovnitř | značky před / za | zobáček | vztah k předchozímu |
|---|---|---|---|---|---|---|---|---|---|---|
| `ee` | P1 #46 (258,7°) `shkeal` (83 míst) | začátek 1–2 z 6, položka čtena `eeskeal` | 258,7°–268,1° | 4 / 319,1° | `169v` 10/4 | `l` / `dydas` | – / `169v` `t` | `d o l` -11,1° / `o k` +22,6° | P2 `169v` -2,8° |  |
| `eor` | S (224,0°) `ocfhor` (3 míst) | konec 4–6 z 6, položka čtena `ofeeor` | 224,0°–224,0° | 4 / 279,7° | `l` 2/4 | – / – | `otodal` / – | – / – | P2 `v` +11,5° | jiný prstenec, -39,4°, -8 míst řady |

### `cheoraly`

| kus | odkud | část | úhel | ¼ / od čáry | řada | před / za | ven / dovnitř | značky před / za | zobáček | vztah k předchozímu |
|---|---|---|---|---|---|---|---|---|---|---|
| `ee` | P1 #46 (258,7°) `shkeal` (83 míst) | začátek 1–2 z 6, položka čtena `eeskeal` | 258,7°–268,1° | 4 / 319,1° | `169v` 10/4 | `l` / `dydas` | – / `169v` `t` | `d o l` -11,1° / `o k` +22,6° | P2 `169v` -2,8° |  |
| `eor` | S (224,0°) `ocfhor` (3 míst) | konec 4–6 z 6, položka čtena `ofeeor` | 224,0°–224,0° | 4 / 279,7° | `l` 2/4 | – / – | `otodal` / – | – / – | P2 `v` +11,5° | jiný prstenec, -39,4°, -8 míst řady |
| `aly` | S (255,0°) `otardaly` (2 míst) | konec 5–6 z 6 | 255,0°–306,0° | 4 / 336,2° | `170` 13/4 | – / – | `o` `v` `oteeody` `x` `s` `l` / – | – / – | P3 `v` +13,5° | jiný prstenec, +56,5°, +11 míst řady |

### `aly`

| kus | odkud | část | úhel | ¼ / od čáry | řada | před / za | ven / dovnitř | značky před / za | zobáček | vztah k předchozímu |
|---|---|---|---|---|---|---|---|---|---|---|
| `aly` | P1 #2 (311,6°) `saly` (2 míst) | konec 2–3 z 3 | 311,6°–321,0° | 1 / 12,0° | `l` 2/1 | `v` / `soeos` | `dairal` / `l` `d` | `v` -7,2° / `vs ar` +23,3° | P1 `v` -7,2° |  |

### `ry`

| kus | odkud | část | úhel | ¼ / od čáry | řada | před / za | ven / dovnitř | značky před / za | zobáček | vztah k předchozímu |
|---|---|---|---|---|---|---|---|---|---|---|
| `r` | P1 #32 (162,7°) `r` (48 míst) | celá | 162,7°–164,2° | 3 / 219,2° | `k` 7/3 | `a` / `opaiin` | – / – | `a` -4,0° / `v r` +35,9° | P2 `v` -8,4° |  |
| `y` | P4 #27 (151,9°) `y` (46 míst) | celá | 151,9°–154,2° | 3 / 208,8° | `v` 5/3 | `d` / `dar` | – / `oparairdly` | `o r y t l s d` -31,4° / `x s l` +128,9° | P2 `v` +1,9° | jiný prstenec, -10,3°, -2 míst řady |

### `shckheody`

| kus | odkud | část | úhel | ¼ / od čáry | řada | před / za | ven / dovnitř | značky před / za | zobáček | vztah k předchozímu |
|---|---|---|---|---|---|---|---|---|---|---|
| `deeek` | P4 #31 (228,8°) `sheky` | začátek 1–5 z 6, položka čtena `deeeky` | 228,8°–243,8° | 4 / 292,1° | `v` 5/4 | `otodal` / `oteeody` | `dal` `172` `daiin` / – | `o r y t l s d y` -107,9° / `x s l` +45,6° | P2 `v` -0,8° |  |
| `eeody` | P4 #32 (248,8°) `oteeody` | konec 3–7 z 7 | 248,8°–269,0° | 4 / 314,6° | `169v` 10/4 | `sheky` / `x` | `daiin` `aiin` `otal` / `otardaly` | `o r y t l s d y` -130,5° / `x s l` +23,0° | P2 `169v` +1,7° | sousední položka, +22,6°, +5 míst řady |

### `dal`

| kus | odkud | část | úhel | ¼ / od čáry | řada | před / za | ven / dovnitř | značky před / za | zobáček | vztah k předchozímu |
|---|---|---|---|---|---|---|---|---|---|---|
| `dal` | P1 #34 (176,6°) `dal` (7 míst) | celá | 176,6°–180,7° | 3 / 234,4° | `169v` 10/3 | `opaiin` / `karody` | – / `p` `169v` | `a r` -15,2° / `v r` +20,7° | P2 `169v` +2,1° |  |

### `qokor`

| kus | odkud | část | úhel | ¼ / od čáry | řada | před / za | ven / dovnitř | značky před / za | zobáček | vztah k předchozímu |
|---|---|---|---|---|---|---|---|---|---|---|
| `qok` | P1 #40 (222,3°) `qokar` | začátek 1–3 z 4 | 222,3°–231,4° | 4 / 282,6° | `d` 3/4 | `daram` / `okal` | – / `l` `d` `r` | `v r` -27,6° / `d o l` +25,4° | P2 `v` +8,6° |  |
| `or` | S (224,0°) `ocfhor` (4 míst) | konec 5–6 z 6, položka čtena `ofeeor` | 224,0°–224,0° | 4 / 279,7° | `l` 2/4 | – / – | `otodal` / – | – / – | P2 `v` +11,5° | jiný prstenec, stejný paprsek, -2,9°, -1 míst řady |

### `al`

| kus | odkud | část | úhel | ¼ / od čáry | řada | před / za | ven / dovnitř | značky před / za | zobáček | vztah k předchozímu |
|---|---|---|---|---|---|---|---|---|---|---|
| `al` | V (317,0°) `dairal` (24 míst) | konec 3 z 3 | 317,0°–317,0° | 1 / 12,7° | `d` 3/1 | – / – | – / `saly` | – / – | P1 `v` -7,8° |  |

### `shes`

| kus | odkud | část | úhel | ¼ / od čáry | řada | před / za | ven / dovnitř | značky před / za | zobáček | vztah k předchozímu |
|---|---|---|---|---|---|---|---|---|---|---|
| `deees` | P3 #4 (344,1°) `shes` | celá, položka čtena `deees` | 344,1°–353,1° | 1 / 44,3° | `f` 9/1 | `ofchey` / `o` | `m` `f` / `aiin` `d` | – / `o d` +14,1° | P2 `169v` +8,1° |  |

### `psheody`

| kus | odkud | část | úhel | ¼ / od čáry | řada | před / za | ven / dovnitř | značky před / za | zobáček | vztah k předchozímu |
|---|---|---|---|---|---|---|---|---|---|---|
| `pe` | P1 #30 (148,3°) `pchchy` | začátek 1–2 z 6 | 148,3°–156,2° | 3 / 208,0° | `r` 4/3 | `oty` / `a` | – / `r` `v` | `s y` -51,2° / `a r` +11,1° | P2 `v` +2,7° |  |
| `de` | P3 #20 (154,3°) `deeodal` (25 míst) | začátek 1–2 z 6 | 154,3°–169,1° | 3 / 217,4° | `x` 6/3 | `x` / `vo` | `v` `x` `k` `m` / `dar` | `x` -13,1° / `vo` +14,6° | P2 `v` -6,7° | jiný prstenec, stejný paprsek, +9,4°, +2 míst řady |
| `eody` | P4 #32 (248,8°) `oteeody` | konec 4–7 z 7 | 248,8°–269,0° | 4 / 314,6° | `169v` 10/4 | `sheky` / `x` | `daiin` `aiin` `otal` / `otardaly` | `o r y t l s d y` -130,5° / `x s l` +23,0° | P2 `169v` +1,7° | jiný prstenec, +97,2°, +21 míst řady |

### `cfhol`

| kus | odkud | část | úhel | ¼ / od čáry | řada | před / za | ven / dovnitř | značky před / za | zobáček | vztah k předchozímu |
|---|---|---|---|---|---|---|---|---|---|---|
| `ee` | P1 #46 (258,7°) `shkeal` (83 míst) | začátek 1–2 z 6, položka čtena `eeskeal` | 258,7°–268,1° | 4 / 319,1° | `169v` 10/4 | `l` / `dydas` | – / `169v` `t` | `d o l` -11,1° / `o k` +22,6° | P2 `169v` -2,8° |  |
| `fol` | P1 #19 (61,8°) `ofol` | konec 2–4 z 4 | 61,8°–67,2° | 2 / 120,2° | `v` 5/2 | `sh` / `sar` | – / `r` `v` | `sh` -7,6° / `s y` +36,6° | P2 `v` +0,7° | o +24 položek, +161,1°, +29 míst řady |

### `shofol`

| kus | odkud | část | úhel | ¼ / od čáry | řada | před / za | ven / dovnitř | značky před / za | zobáček | vztah k předchozímu |
|---|---|---|---|---|---|---|---|---|---|---|
| `dee` | P1 #27 (123,0°) `dshdy` (14 míst) | začátek 1–3 z 6, položka čtena `deesdy` | 123,0°–130,3° | 2 / 182,4° | `e` 16/2 | `otey` / `dkals` | – / `e` `172` | `s y` -25,6° / `a r` +36,8° | P2 `v` +28,4° |  |
| `ofol` | P1 #19 (61,8°) `ofol` | celá | 61,8°–67,2° | 2 / 120,2° | `v` 5/2 | `sh` / `sar` | – / `r` `v` | `sh` -7,6° / `s y` +36,6° | P2 `v` +0,7° | o -8 položek, -62,1°, -11 míst řady |

### `qokaldy`

| kus | odkud | část | úhel | ¼ / od čáry | řada | před / za | ven / dovnitř | značky před / za | zobáček | vztah k předchozímu |
|---|---|---|---|---|---|---|---|---|---|---|
| `qo` | P1 #40 (222,3°) `qokar` | začátek 1–2 z 4 | 222,3°–231,4° | 4 / 282,6° | `d` 3/4 | `daram` / `okal` | – / `l` `d` `r` | `v r` -27,6° / `d o l` +25,4° | P2 `v` +8,6° |  |
| `kaldy` | S (334,0°) `arkaldy` | konec 2–5 z 5 | 334,0°–334,0° | 1 / 29,7° | `x` 6/1 | – / – | `m` / – | – / – | P1 `vs` +0,4° | jiný prstenec, +107,1°, +20 míst řady |

### `ytarody`

| kus | odkud | část | úhel | ¼ / od čáry | řada | před / za | ven / dovnitř | značky před / za | zobáček | vztah k předchozímu |
|---|---|---|---|---|---|---|---|---|---|---|
| `yt` | P1 #22 (89,5°) `yty` | začátek 1–2 z 3 | 89,5°–94,3° | 2 / 147,7° | `169v` 10/2 | `ddal` / `s` | – / `169v` `t` | `sh` -35,0° / `s y` +9,1° | P2 `169v` -1,6° |  |
| `arody` | P1 #35 (182,7°) `karody` | konec 2–5 z 5 | 182,7°–192,2° | 3 / 243,2° | `t` 11/3 | `dal` / `v` | – / `169v` `t` `r` | `a r` -24,0° / `v r` +11,9° | P2 `169v` -6,7° | o +13 položek, +95,5°, +18 míst řady |

### `dair`

| kus | odkud | část | úhel | ¼ / od čáry | řada | před / za | ven / dovnitř | značky před / za | zobáček | vztah k předchozímu |
|---|---|---|---|---|---|---|---|---|---|---|
| `dair` | V (317,0°) `dairal` | začátek 1–2 z 3 | 317,0°–317,0° | 1 / 12,7° | `d` 3/1 | – / – | – / `saly` | – / – | P1 `v` -7,8° |  |

### `sairol`

| kus | odkud | část | úhel | ¼ / od čáry | řada | před / za | ven / dovnitř | značky před / za | zobáček | vztah k předchozímu |
|---|---|---|---|---|---|---|---|---|---|---|
| `s` | P1 #23 (96,2°) `s` (49 míst) | celá | 96,2°–98,8° | 2 / 153,2° | `t` 11/2 | `yty` / `y` | – / `t` `r` | `sh` -40,6° / `y` +3,5° | P2 `169v` -7,2° |  |
| `air` | S (124,0°) `oparairdly` (2 míst) | uvnitř 4 z 7 | 124,0°–156,0° | 3 / 195,7° | `l` 2/3 | – / – | `t` `l` `s` `d` `y` / – | – / – | P2 `v` +15,0° | jiný prstenec, +42,5°, +8 míst řady |
| `ol` | S (196,0°) `olkeedal` (3 míst) | začátek 1–2 z 7 | 196,0°–226,0° | 3 / 266,7° | `e` 16/3 | – / – | `teodar` `otodal` / – | – / – | P1 `v` -14,7° | jiný prstenec, +71,0°, +14 míst řady |

### `cheody`

| kus | odkud | část | úhel | ¼ / od čáry | řada | před / za | ven / dovnitř | značky před / za | zobáček | vztah k předchozímu |
|---|---|---|---|---|---|---|---|---|---|---|
| `ee` | P1 #46 (258,7°) `shkeal` (83 míst) | začátek 1–2 z 6, položka čtena `eeskeal` | 258,7°–268,1° | 4 / 319,1° | `169v` 10/4 | `l` / `dydas` | – / `169v` `t` | `d o l` -11,1° / `o k` +22,6° | P2 `169v` -2,8° |  |
| `eody` | P4 #32 (248,8°) `oteeody` | konec 4–7 z 7 | 248,8°–269,0° | 4 / 314,6° | `169v` 10/4 | `sheky` / `x` | `daiin` `aiin` `otal` / `otardaly` | `o r y t l s d y` -130,5° / `x s l` +23,0° | P2 `169v` +1,7° | jiný prstenec, stejný paprsek, -4,5°, +0 míst řady |

### `dairaly`

| kus | odkud | část | úhel | ¼ / od čáry | řada | před / za | ven / dovnitř | značky před / za | zobáček | vztah k předchozímu |
|---|---|---|---|---|---|---|---|---|---|---|
| `dair` | V (317,0°) `dairal` | začátek 1–2 z 3 | 317,0°–317,0° | 1 / 12,7° | `d` 3/1 | – / – | – / `saly` | – / – | P1 `v` -7,8° |  |
| `aly` | P1 #2 (311,6°) `saly` (2 míst) | konec 2–3 z 3 | 311,6°–321,0° | 1 / 12,0° | `l` 2/1 | `v` / `soeos` | `dairal` / `l` `d` | `v` -7,2° / `vs ar` +23,3° | P1 `v` -7,2° | jiný prstenec, stejný paprsek, -0,7°, -1 míst řady |

### `dairal`

| kus | odkud | část | úhel | ¼ / od čáry | řada | před / za | ven / dovnitř | značky před / za | zobáček | vztah k předchozímu |
|---|---|---|---|---|---|---|---|---|---|---|
| `dairal` | V (317,0°) `dairal` | celá | 317,0°–317,0° | 1 / 12,7° | `d` 3/1 | – / – | – / `saly` | – / – | P1 `v` -7,8° |  |

### `dolarshydor`

| kus | odkud | část | úhel | ¼ / od čáry | řada | před / za | ven / dovnitř | značky před / za | zobáček | vztah k předchozímu |
|---|---|---|---|---|---|---|---|---|---|---|
| `d` | P1 #8 (353,9°) `d` (80 míst) | celá | 353,9°–355,4° | 1 / 50,4° | `169v` 10/1 | `o` / `soefchees` | – / `169v` | `o` -2,8° / `l m` +18,1° | P2 `169v` +2,0° |  |
| `ol` | P3 #10 (32,1°) `lkeeol` (3 míst) | konec 5–6 z 6 | 32,1°–45,9° | 1 / 94,7° | `172` 17/1 | `o` / `dkedar` | `e` `172` / `y` `l` `k` | `l o` -11,3° / `yf` +31,9° | P2 `v` +26,2° | jiný prstenec, +44,3°, +7 míst řady |
| `ar` | P4 #19 (85,9°) `ar` (20 míst) | celá | 85,9°–93,3° | 2 / 145,3° | `169v` 10/2 | `171` / `o` | `aros` `s` / – | `d 170 e f s y l k x l r 171` -51,4° / `o r y t l s d y` +38,8° | P2 `169v` +0,7° | jiný prstenec, +50,6°, +10 míst řady |
| `ee` | P3 #16 (102,4°) `chedaiin` (83 míst) | začátek 1–2 z 5 | 102,4°–120,0° | 2 / 166,9° | `171` 14/2 | `y` / `k` | `170` `171` `y` / `r` `y` `t` | `s y` -13,5° / `k` +15,1° | P2 `169v` -20,9° | jiný prstenec, +21,6°, +4 míst řady |
| `dyd` | P1 #47 (269,9°) `dydas` | začátek 1–3 z 5 | 269,9°–279,4° | 4 / 330,4° | `r` 12/4 | `shkeal` / `o` | – / `r` `170` | `d o l` -22,4° / `o k` +11,4° | P2 `169v` -14,0° | jiný prstenec, +163,4°, +32 míst řady |
| `or` | S (224,0°) `ocfhor` (4 míst) | konec 5–6 z 6, položka čtena `ofeeor` | 224,0°–224,0° | 4 / 279,7° | `l` 2/4 | – / – | `otodal` / – | – / – | P2 `v` +11,5° | jiný prstenec, -50,6°, -10 míst řady |

### `tosheo`

| kus | odkud | část | úhel | ¼ / od čáry | řada | před / za | ven / dovnitř | značky před / za | zobáček | vztah k předchozímu |
|---|---|---|---|---|---|---|---|---|---|---|
| `to` | P4 #30 (202,7°) `otodal` (2 míst) | uvnitř 2–3 z 5 | 202,7°–224,1° | 3 / 269,1° | `e` 16/3 | `teodar` / `sheky` | `sh` `kedar` `dal` / `olkeedal` `ocfhor` `okear` | `o r y t l s d y` -84,9° / `x s l` +68,6° | P1 `v` -17,0° |  |
| `de` | P4 #31 (228,8°) `sheky` (25 míst) | začátek 1–2 z 6, položka čtena `deeeky` | 228,8°–243,8° | 4 / 292,1° | `v` 5/4 | `otodal` / `oteeody` | `dal` `172` `daiin` / – | `o r y t l s d y` -107,9° / `x s l` +45,6° | P2 `v` -0,8° | sousední položka, +23,0°, +6 míst řady |
| `eeo` | S (224,0°) `ocfhor` (6 míst) | uvnitř 3–5 z 6, položka čtena `ofeeor` | 224,0°–224,0° | 4 / 279,7° | `l` 2/4 | – / – | `otodal` / – | – / – | P2 `v` +11,5° | jiný prstenec, -12,3°, -3 míst řady |

### `oky`

| kus | odkud | část | úhel | ¼ / od čáry | řada | před / za | ven / dovnitř | značky před / za | zobáček | vztah k předchozímu |
|---|---|---|---|---|---|---|---|---|---|---|
| `o` | P1 #7 (351,2°) `o` (58 míst) | celá | 351,2°–352,5° | 1 / 47,6° | `f` 9/1 | `okees` / `d` | – / `f` | `vs ar` -12,3° / `d` +2,8° | P2 `169v` +4,8° |  |
| `ky` | P4 #31 (228,8°) `sheky` (9 míst) | konec 5–6 z 6, položka čtena `seeeky` | 228,8°–243,8° | 4 / 292,1° | `v` 5/4 | `otodal` / `oteeody` | `dal` `172` `daiin` / – | `o r y t l s d y` -107,9° / `x s l` +45,6° | P2 `v` -0,8° | jiný prstenec, -115,5°, -21 míst řady |

### `kcheeky`

| kus | odkud | část | úhel | ¼ / od čáry | řada | před / za | ven / dovnitř | značky před / za | zobáček | vztah k předchozímu |
|---|---|---|---|---|---|---|---|---|---|---|
| `ke` | P3 #24 (207,2°) `kedar` (20 míst) | začátek 1–2 z 4 | 207,2°–220,3° | 3 / 269,5° | `e` 16/3 | `sh` / `dal` | `y` `e` `172` `o` / `otodal` | `sh` -12,6° / `172` +21,4° | P1 `v` -17,4° |  |
| `eeeky` | P4 #31 (228,8°) `sheky` (3 míst) | konec 2–6 z 6, položka čtena `seeeky` | 228,8°–243,8° | 4 / 292,1° | `v` 5/4 | `otodal` / `oteeody` | `dal` `172` `daiin` / – | `o r y t l s d y` -107,9° / `x s l` +45,6° | P2 `v` -0,8° | jiný prstenec, +22,6°, +6 míst řady |

### `okees`

| kus | odkud | část | úhel | ¼ / od čáry | řada | před / za | ven / dovnitř | značky před / za | zobáček | vztah k předchozímu |
|---|---|---|---|---|---|---|---|---|---|---|
| `okees` | P1 #6 (343,6°) `okees` | celá | 343,6°–350,1° | 1 / 42,6° | `m` 8/1 | `ar` / `o` | – / `m` `f` | `vs ar` -7,3° / `o d` +7,8° | P2 `169v` +9,8° |  |

### `oly`

| kus | odkud | část | úhel | ¼ / od čáry | řada | před / za | ven / dovnitř | značky před / za | zobáček | vztah k předchozímu |
|---|---|---|---|---|---|---|---|---|---|---|
| `o` | P1 #7 (351,2°) `o` (58 míst) | celá | 351,2°–352,5° | 1 / 47,6° | `f` 9/1 | `okees` / `d` | – / `f` | `vs ar` -12,3° / `d` +2,8° | P2 `169v` +4,8° |  |
| `ly` | S (135,0°) `okeely` (2 míst) | konec 5–6 z 6 | 135,0°–135,0° | 3 / 190,7° | `o` 1/3 | – / – | – / – | – / – | P2 `v` +20,0° | jiný prstenec, +143,1°, +26 míst řady |

### `todeeey`

| kus | odkud | část | úhel | ¼ / od čáry | řada | před / za | ven / dovnitř | značky před / za | zobáček | vztah k předchozímu |
|---|---|---|---|---|---|---|---|---|---|---|
| `tod` | P4 #30 (202,7°) `otodal` (2 míst) | uvnitř 2–4 z 5 | 202,7°–224,1° | 3 / 269,1° | `e` 16/3 | `teodar` / `sheky` | `sh` `kedar` `dal` / `olkeedal` `ocfhor` `okear` | `o r y t l s d y` -84,9° / `x s l` +68,6° | P1 `v` -17,0° |  |
| `eeey` | P1 #30 (148,3°) `pchchy` (2 míst) | konec 3–6 z 6 | 148,3°–156,2° | 3 / 208,0° | `r` 4/3 | `oty` / `a` | – / `r` `v` | `s y` -51,2° / `a r` +11,1° | P2 `v` +2,7° | jiný prstenec, -61,0°, -12 míst řady |

### `keody`

| kus | odkud | část | úhel | ¼ / od čáry | řada | před / za | ven / dovnitř | značky před / za | zobáček | vztah k předchozímu |
|---|---|---|---|---|---|---|---|---|---|---|
| `ke` | P3 #24 (207,2°) `kedar` (20 míst) | začátek 1–2 z 4 | 207,2°–220,3° | 3 / 269,5° | `e` 16/3 | `sh` / `dal` | `y` `e` `172` `o` / `otodal` | `sh` -12,6° / `172` +21,4° | P1 `v` -17,4° |  |
| `ody` | P1 #35 (182,7°) `karody` (2 míst) | konec 3–5 z 5 | 182,7°–192,2° | 3 / 243,2° | `t` 11/3 | `dal` / `v` | – / `169v` `t` `r` | `a r` -24,0° / `v r` +11,9° | P2 `169v` -6,7° | jiný prstenec, -26,3°, -5 míst řady |

### `shekeefy`

| kus | odkud | část | úhel | ¼ / od čáry | řada | před / za | ven / dovnitř | značky před / za | zobáček | vztah k předchozímu |
|---|---|---|---|---|---|---|---|---|---|---|
| `deeek` | P4 #31 (228,8°) `sheky` | začátek 1–5 z 6, položka čtena `deeeky` | 228,8°–243,8° | 4 / 292,1° | `v` 5/4 | `otodal` / `oteeody` | `dal` `172` `daiin` / – | `o r y t l s d y` -107,9° / `x s l` +45,6° | P2 `v` -0,8° |  |
| `eef` | S (224,0°) `ocfhor` | uvnitř 2–4 z 6, položka čtena `oeefor` | 224,0°–224,0° | 4 / 279,7° | `l` 2/4 | – / – | `otodal` / – | – / – | P2 `v` +11,5° | jiný prstenec, -12,3°, -3 míst řady |
| `y` | P2 #49 (206,2°, řada 15/3) `y` (46 míst) | celá | 206,2°–208,0° | 3 / 262,9° | `y` 15/3 | `171` / `e` | `okeey` / `kedar` | – / – | P1 `v` -10,8° | jiný prstenec, -16,9°, -4 míst řady |

### `shol`

| kus | odkud | část | úhel | ¼ / od čáry | řada | před / za | ven / dovnitř | značky před / za | zobáček | vztah k předchozímu |
|---|---|---|---|---|---|---|---|---|---|---|
| `de` | P1 #14 (30,2°) `defo` (25 míst) | začátek 1–2 z 4 | 30,2°–35,1° | 1 / 88,4° | `e` 16/1 | `okey` / `f` | – / `y` `e` | `l m` -19,9° / `f o` +8,4° | P2 `v` +32,5° |  |
| `eol` | P3 #10 (32,1°) `lkeeol` | konec 4–6 z 6 | 32,1°–45,9° | 1 / 94,7° | `172` 17/1 | `o` / `dkedar` | `e` `172` / `y` `l` `k` | `l o` -11,3° / `yf` +31,9° | P2 `v` +26,2° | jiný prstenec, stejný paprsek, +6,3°, +1 míst řady |

### `kedy`

| kus | odkud | část | úhel | ¼ / od čáry | řada | před / za | ven / dovnitř | značky před / za | zobáček | vztah k předchozímu |
|---|---|---|---|---|---|---|---|---|---|---|
| `ke` | P3 #24 (207,2°) `kedar` (20 míst) | začátek 1–2 z 4 | 207,2°–220,3° | 3 / 269,5° | `e` 16/3 | `sh` / `dal` | `y` `e` `172` `o` / `otodal` | `sh` -12,6° / `172` +21,4° | P1 `v` -17,4° |  |
| `dy` | P1 #35 (182,7°) `karody` (13 míst) | konec 4–5 z 5 | 182,7°–192,2° | 3 / 243,2° | `t` 11/3 | `dal` / `v` | – / `169v` `t` `r` | `a r` -24,0° / `v r` +11,9° | P2 `169v` -6,7° | jiný prstenec, -26,3°, -5 míst řady |

### `raiir`

| kus | odkud | část | úhel | ¼ / od čáry | řada | před / za | ven / dovnitř | značky před / za | zobáček | vztah k předchozímu |
|---|---|---|---|---|---|---|---|---|---|---|
| `r` | P1 #32 (162,7°) `r` (48 míst) | celá | 162,7°–164,2° | 3 / 219,2° | `k` 7/3 | `a` / `opaiin` | – / – | `a` -4,0° / `v r` +35,9° | P2 `v` -8,4° |  |
| `aiir` | P1 #25 (104,5°) `daiir` | konec 2 z 2 | 104,5°–111,6° | 2 / 163,8° | `170` 13/2 | `y` / `otey` | – / `170` `171` | `s y` -7,0° / `a r` +55,4° | P2 `169v` -17,8° | o -7 položek, -55,4°, -11 míst řady |

### `cheol`

| kus | odkud | část | úhel | ¼ / od čáry | řada | před / za | ven / dovnitř | značky před / za | zobáček | vztah k předchozímu |
|---|---|---|---|---|---|---|---|---|---|---|
| `ee` | P1 #46 (258,7°) `shkeal` (83 míst) | začátek 1–2 z 6, položka čtena `eeskeal` | 258,7°–268,1° | 4 / 319,1° | `169v` 10/4 | `l` / `dydas` | – / `169v` `t` | `d o l` -11,1° / `o k` +22,6° | P2 `169v` -2,8° |  |
| `eol` | P3 #10 (32,1°) `lkeeol` | konec 4–6 z 6 | 32,1°–45,9° | 1 / 94,7° | `172` 17/1 | `o` / `dkedar` | `e` `172` / `y` `l` `k` | `l o` -11,3° / `yf` +31,9° | P2 `v` +26,2° | jiný prstenec, +135,6°, +24 míst řady |

### `kal`

| kus | odkud | část | úhel | ¼ / od čáry | řada | před / za | ven / dovnitř | značky před / za | zobáček | vztah k předchozímu |
|---|---|---|---|---|---|---|---|---|---|---|
| `kal` | P1 #41 (233,3°) `okal` (4 míst) | konec 2–3 z 3 | 233,3°–239,1° | 4 / 291,9° | `v` 5/4 | `qokar` / `okal` | – / `v` `x` | `v r` -36,9° / `d o l` +16,0° | P2 `v` -0,7° |  |

### `sheody`

| kus | odkud | část | úhel | ¼ / od čáry | řada | před / za | ven / dovnitř | značky před / za | zobáček | vztah k předchozímu |
|---|---|---|---|---|---|---|---|---|---|---|
| `de` | P1 #14 (30,2°) `defo` (25 míst) | začátek 1–2 z 4 | 30,2°–35,1° | 1 / 88,4° | `e` 16/1 | `okey` / `f` | – / `y` `e` | `l m` -19,9° / `f o` +8,4° | P2 `v` +32,5° |  |
| `eeody` | P4 #32 (248,8°) `oteeody` | konec 3–7 z 7 | 248,8°–269,0° | 4 / 314,6° | `169v` 10/4 | `sheky` / `x` | `daiin` `aiin` `otal` / `otardaly` | `o r y t l s d y` -130,5° / `x s l` +23,0° | P2 `169v` +1,7° | jiný prstenec, -133,8°, -23 míst řady |

### `chcthedy`

| kus | odkud | část | úhel | ¼ / od čáry | řada | před / za | ven / dovnitř | značky před / za | zobáček | vztah k předchozímu |
|---|---|---|---|---|---|---|---|---|---|---|
| `eeet` | P3 #18 (130,9°) `chety` | začátek 1–4 z 5 | 130,9°–141,6° | 3 / 192,0° | `o` 1/3 | `k` / `x` | `172` `o` `l` / `s` | `k` -10,0° / `x` +12,4° | P2 `v` +18,8° |  |
| `eedy` | P1 #27 (123,0°) `dshdy` (3 míst) | konec 3–6 z 6, položka čtena `dseedy` | 123,0°–130,3° | 2 / 182,4° | `e` 16/2 | `otey` / `dkals` | – / `e` `172` | `s y` -25,6° / `a r` +36,8° | P2 `v` +28,4° | jiný prstenec, -9,6°, -2 míst řady |

### `chody`

| kus | odkud | část | úhel | ¼ / od čáry | řada | před / za | ven / dovnitř | značky před / za | zobáček | vztah k předchozímu |
|---|---|---|---|---|---|---|---|---|---|---|
| `eeody` | P4 #32 (248,8°) `oteeody` | konec 3–7 z 7 | 248,8°–269,0° | 4 / 314,6° | `169v` 10/4 | `sheky` / `x` | `daiin` `aiin` `otal` / `otardaly` | `o r y t l s d y` -130,5° / `x s l` +23,0° | P2 `169v` +1,7° |  |

### `kechody`

| kus | odkud | část | úhel | ¼ / od čáry | řada | před / za | ven / dovnitř | značky před / za | zobáček | vztah k předchozímu |
|---|---|---|---|---|---|---|---|---|---|---|
| `ke` | P3 #24 (207,2°) `kedar` (20 míst) | začátek 1–2 z 4 | 207,2°–220,3° | 3 / 269,5° | `e` 16/3 | `sh` / `dal` | `y` `e` `172` `o` / `otodal` | `sh` -12,6° / `172` +21,4° | P1 `v` -17,4° |  |
| `eeody` | P4 #32 (248,8°) `oteeody` | konec 3–7 z 7 | 248,8°–269,0° | 4 / 314,6° | `169v` 10/4 | `sheky` / `x` | `daiin` `aiin` `otal` / `otardaly` | `o r y t l s d y` -130,5° / `x s l` +23,0° | P2 `169v` +1,7° | jiný prstenec, +45,1°, +11 míst řady |

### `sshedy`

| kus | odkud | část | úhel | ¼ / od čáry | řada | před / za | ven / dovnitř | značky před / za | zobáček | vztah k předchozímu |
|---|---|---|---|---|---|---|---|---|---|---|
| `se` | P1 #46 (258,7°) `shkeal` (17 míst) | začátek 1–2 z 6, položka čtena `seekeal` | 258,7°–268,1° | 4 / 319,1° | `169v` 10/4 | `l` / `dydas` | – / `169v` `t` | `d o l` -11,1° / `o k` +22,6° | P2 `169v` -2,8° |  |
| `deedy` | P1 #27 (123,0°) `dshdy` | konec 2–6 z 6, položka čtena `ddeedy` | 123,0°–130,3° | 2 / 182,4° | `e` 16/2 | `otey` / `dkals` | – / `e` `172` | `s y` -25,6° / `a r` +36,8° | P2 `v` +28,4° | o -19 položek, -136,8°, -28 míst řady |

### `sheocthy`

| kus | odkud | část | úhel | ¼ / od čáry | řada | před / za | ven / dovnitř | značky před / za | zobáček | vztah k předchozímu |
|---|---|---|---|---|---|---|---|---|---|---|
| `deee` | P1 #50 (289,0°) `sher` (3 míst) | začátek 1–4 z 5, položka čtena `deeer` | 289,0°–295,9° | 4 / 348,1° | `y` 15/4 | `k` / `saiin` | – / `y` `e` | `o k` -6,4° / – | P3 `v` +1,6° |  |
| `oe` | S (224,0°) `ocfhor` (4 míst) | začátek 1–2 z 6, položka čtena `oefeor` | 224,0°–224,0° | 4 / 279,7° | `l` 2/4 | – / – | `otodal` / – | – / – | P2 `v` +11,5° | jiný prstenec, -68,4°, -13 míst řady |
| `ety` | P3 #18 (130,9°) `chety` | konec 3–5 z 5 | 130,9°–141,6° | 3 / 192,0° | `o` 1/3 | `k` / `x` | `172` `o` `l` / `s` | `k` -10,0° / `x` +12,4° | P2 `v` +18,8° | jiný prstenec, -87,7°, -18 míst řady |

### `olld`

| kus | odkud | část | úhel | ¼ / od čáry | řada | před / za | ven / dovnitř | značky před / za | zobáček | vztah k předchozímu |
|---|---|---|---|---|---|---|---|---|---|---|
| `ol` | P1 #19 (61,8°) `ofol` (3 míst) | konec 3–4 z 4 | 61,8°–67,2° | 2 / 120,2° | `v` 5/2 | `sh` / `sar` | – / `r` `v` | `sh` -7,6° / `s y` +36,6° | P2 `v` +0,7° |  |
| `l` | P4 #16 (60,4°) `l` (18 míst) | celá | 60,4°–63,8° | 2 / 117,8° | `r` 4/2 | `x` / `r` | `dkedar` / `otodaram` | `d 170 e f s y l k x` -37,9° / `r 171` +17,6° | P2 `v` +3,1° | jiný prstenec, stejný paprsek, -2,4°, -1 míst řady |
| `d` | P2 #20 (55,9°, řada 3/2) `d` (80 míst) | celá | 55,9°–57,8° | 2 / 112,5° | `d` 3/2 | `l` / `r` | `sh` / `dkedar` | – / – | P2 `v` +8,3° | jiný prstenec, -5,2°, -1 míst řady |

### `ld`

| kus | odkud | část | úhel | ¼ / od čáry | řada | před / za | ven / dovnitř | značky před / za | zobáček | vztah k předchozímu |
|---|---|---|---|---|---|---|---|---|---|---|
| `l` | P1 #10 (9,4°) `l` (18 míst) | celá | 9,4°–11,1° | 1 / 66,0° | `r` 12/1 | `soefchees` / `m` | – / `r` | `o d` -15,6° / `m` +2,5° | P2 `169v` -13,6° |  |
| `d` | P3 #6 (1,4°) `d` (80 míst) | celá | 1,4°–4,0° | 1 / 58,5° | `t` 11/1 | `o` / `okeeod` | `t` / `170` | `o` -5,9° / `l o` +25,0° | P2 `169v` -6,0° | jiný prstenec, -7,5°, -1 míst řady |

### `lshedy`

| kus | odkud | část | úhel | ¼ / od čáry | řada | před / za | ven / dovnitř | značky před / za | zobáček | vztah k předchozímu |
|---|---|---|---|---|---|---|---|---|---|---|
| `l` | P1 #10 (9,4°) `l` (18 míst) | celá | 9,4°–11,1° | 1 / 66,0° | `r` 12/1 | `soefchees` / `m` | – / `r` | `o d` -15,6° / `m` +2,5° | P2 `169v` -13,6° |  |
| `de` | P3 #4 (344,1°) `shes` (25 míst) | začátek 1–2 z 5, položka čtena `deees` | 344,1°–353,1° | 1 / 44,3° | `f` 9/1 | `ofchey` / `o` | `m` `f` / `aiin` `d` | – / `o d` +14,1° | P2 `169v` +8,1° | jiný prstenec, -21,7°, -3 míst řady |
| `eedy` | P1 #27 (123,0°) `dshdy` (3 míst) | konec 3–6 z 6, položka čtena `dseedy` | 123,0°–130,3° | 2 / 182,4° | `e` 16/2 | `otey` / `dkals` | – / `e` `172` | `s y` -25,6° / `a r` +36,8° | P2 `v` +28,4° | jiný prstenec, +138,1°, +24 míst řady |

### `chokeey`

| kus | odkud | část | úhel | ¼ / od čáry | řada | před / za | ven / dovnitř | značky před / za | zobáček | vztah k předchozímu |
|---|---|---|---|---|---|---|---|---|---|---|
| `ee` | P1 #46 (258,7°) `shkeal` (83 míst) | začátek 1–2 z 6, položka čtena `eeskeal` | 258,7°–268,1° | 4 / 319,1° | `169v` 10/4 | `l` / `dydas` | – / `169v` `t` | `d o l` -11,1° / `o k` +22,6° | P2 `169v` -2,8° |  |
| `okeey` | P1 #38 (202,3°) `okeey` | celá | 202,3°–209,3° | 3 / 261,5° | `y` 15/3 | `r` / `daram` | – / `171` `y` | `v r` -6,5° / `d o l` +46,5° | P1 `v` -9,5° | o -8 položek, -57,6°, -12 míst řady |

### `chekey`

| kus | odkud | část | úhel | ¼ / od čáry | řada | před / za | ven / dovnitř | značky před / za | zobáček | vztah k předchozímu |
|---|---|---|---|---|---|---|---|---|---|---|
| `eee` | P3 #16 (102,4°) `chedaiin` (16 míst) | začátek 1–3 z 5 | 102,4°–120,0° | 2 / 166,9° | `171` 14/2 | `y` / `k` | `170` `171` `y` / `r` `y` `t` | `s y` -13,5° / `k` +15,1° | P2 `169v` -20,9° |  |
| `key` | P1 #13 (21,8°) `okey` | konec 2–4 z 4 | 21,8°–26,9° | 1 / 80,0° | `171` 14/1 | `sos` / `defo` | – / `171` | `l m` -11,6° / `f o` +16,8° | P2 `169v` -27,6° | jiný prstenec, -86,9°, -17 míst řady, stejné místo řady v jiné čtvrtině |

### `chey`

| kus | odkud | část | úhel | ¼ / od čáry | řada | před / za | ven / dovnitř | značky před / za | zobáček | vztah k předchozímu |
|---|---|---|---|---|---|---|---|---|---|---|
| `eeey` | P1 #30 (148,3°) `pchchy` (2 míst) | konec 3–6 z 6 | 148,3°–156,2° | 3 / 208,0° | `r` 4/3 | `oty` / `a` | – / `r` `v` | `s y` -51,2° / `a r` +11,1° | P2 `v` +2,7° |  |

### `ysheeod`

| kus | odkud | část | úhel | ¼ / od čáry | řada | před / za | ven / dovnitř | značky před / za | zobáček | vztah k předchozímu |
|---|---|---|---|---|---|---|---|---|---|---|
| `yd` | P1 #47 (269,9°) `dydas` | uvnitř 2–3 z 5 | 269,9°–279,4° | 4 / 330,4° | `r` 12/4 | `shkeal` / `o` | – / `r` `170` | `d o l` -22,4° / `o k` +11,4° | P2 `169v` -14,0° |  |
| `ee` | P1 #46 (258,7°) `shkeal` (83 míst) | začátek 1–2 z 6, položka čtena `eeskeal` | 258,7°–268,1° | 4 / 319,1° | `169v` 10/4 | `l` / `dydas` | – / `169v` `t` | `d o l` -11,1° / `o k` +22,6° | P2 `169v` -2,8° | sousední položka, -11,2°, -2 míst řady |
| `eeod` | P3 #7 (8,1°) `okeeod` (3 míst) | konec 3–6 z 6 | 8,1°–20,1° | 1 / 69,8° | `170` 13/1 | `d` / `l` | `r` `170` / `e` `f` | `o d` -11,4° / `l o` +13,6° | P2 `169v` -17,4° | jiný prstenec, +110,7°, +20 míst řady |

### `qoteeod`

| kus | odkud | část | úhel | ¼ / od čáry | řada | před / za | ven / dovnitř | značky před / za | zobáček | vztah k předchozímu |
|---|---|---|---|---|---|---|---|---|---|---|
| `qo` | P1 #40 (222,3°) `qokar` | začátek 1–2 z 4 | 222,3°–231,4° | 4 / 282,6° | `d` 3/4 | `daram` / `okal` | – / `l` `d` `r` | `v r` -27,6° / `d o l` +25,4° | P2 `v` +8,6° |  |
| `teeod` | P4 #32 (248,8°) `oteeody` | uvnitř 2–6 z 7 | 248,8°–269,0° | 4 / 314,6° | `169v` 10/4 | `sheky` / `x` | `daiin` `aiin` `otal` / `otardaly` | `o r y t l s d y` -130,5° / `x s l` +23,0° | P2 `169v` +1,7° | jiný prstenec, +32,0°, +7 míst řady |

### `qotol`

| kus | odkud | část | úhel | ¼ / od čáry | řada | před / za | ven / dovnitř | značky před / za | zobáček | vztah k předchozímu |
|---|---|---|---|---|---|---|---|---|---|---|
| `qo` | P1 #40 (222,3°) `qokar` | začátek 1–2 z 4 | 222,3°–231,4° | 4 / 282,6° | `d` 3/4 | `daram` / `okal` | – / `l` `d` `r` | `v r` -27,6° / `d o l` +25,4° | P2 `v` +8,6° |  |
| `t` | P2 #62 (264,4°, řada 11/4) `t` (17 míst) | celá | 264,4°–269,2° | 4 / 322,6° | `t` 11/4 | `169v` / `r` | `shkeal` / `aiin` `otal` | – / – | P2 `169v` -6,2° | jiný prstenec, +40,0°, +8 míst řady |
| `ol` | S (196,0°) `olkeedal` (3 míst) | začátek 1–2 z 7 | 196,0°–226,0° | 3 / 266,7° | `e` 16/3 | – / – | `teodar` `otodal` / – | – / – | P1 `v` -14,7° | jiný prstenec, -55,8°, -12 míst řady |

### `qotolqoky`

| kus | odkud | část | úhel | ¼ / od čáry | řada | před / za | ven / dovnitř | značky před / za | zobáček | vztah k předchozímu |
|---|---|---|---|---|---|---|---|---|---|---|
| `qo` | P1 #40 (222,3°) `qokar` | začátek 1–2 z 4 | 222,3°–231,4° | 4 / 282,6° | `d` 3/4 | `daram` / `okal` | – / `l` `d` `r` | `v r` -27,6° / `d o l` +25,4° | P2 `v` +8,6° |  |
| `t` | P2 #62 (264,4°, řada 11/4) `t` (17 míst) | celá | 264,4°–269,2° | 4 / 322,6° | `t` 11/4 | `169v` / `r` | `shkeal` / `aiin` `otal` | – / – | P2 `169v` -6,2° | jiný prstenec, +40,0°, +8 míst řady |
| `ol` | S (196,0°) `olkeedal` (3 míst) | začátek 1–2 z 7 | 196,0°–226,0° | 3 / 266,7° | `e` 16/3 | – / – | `teodar` `otodal` / – | – / – | P1 `v` -14,7° | jiný prstenec, -55,8°, -12 míst řady |
| `qo` | P1 #40 (222,3°) `qokar` | začátek 1–2 z 4 | 222,3°–231,4° | 4 / 282,6° | `d` 3/4 | `daram` / `okal` | – / `l` `d` `r` | `v r` -27,6° / `d o l` +25,4° | P2 `v` +8,6° | jiný prstenec, stejný paprsek, +15,9°, +4 míst řady |
| `ky` | P4 #31 (228,8°) `sheky` (9 míst) | konec 5–6 z 6, položka čtena `seeeky` | 228,8°–243,8° | 4 / 292,1° | `v` 5/4 | `otodal` / `oteeody` | `dal` `172` `daiin` / – | `o r y t l s d y` -107,9° / `x s l` +45,6° | P2 `v` -0,8° | jiný prstenec, stejný paprsek, +9,5°, +2 míst řady |

### `chckhedy`

| kus | odkud | část | úhel | ¼ / od čáry | řada | před / za | ven / dovnitř | značky před / za | zobáček | vztah k předchozímu |
|---|---|---|---|---|---|---|---|---|---|---|
| `eeek` | P4 #31 (228,8°) `sheky` (3 míst) | uvnitř 2–5 z 6, položka čtena `seeeky` | 228,8°–243,8° | 4 / 292,1° | `v` 5/4 | `otodal` / `oteeody` | `dal` `172` `daiin` / – | `o r y t l s d y` -107,9° / `x s l` +45,6° | P2 `v` -0,8° |  |
| `eedy` | P1 #27 (123,0°) `dshdy` (3 míst) | konec 3–6 z 6, položka čtena `dseedy` | 123,0°–130,3° | 2 / 182,4° | `e` 16/2 | `otey` / `dkals` | – / `e` `172` | `s y` -25,6° / `a r` +36,8° | P2 `v` +28,4° | jiný prstenec, -109,7°, -23 míst řady |

### `shey`

| kus | odkud | část | úhel | ¼ / od čáry | řada | před / za | ven / dovnitř | značky před / za | zobáček | vztah k předchozímu |
|---|---|---|---|---|---|---|---|---|---|---|
| `de` | P1 #14 (30,2°) `defo` (25 míst) | začátek 1–2 z 4 | 30,2°–35,1° | 1 / 88,4° | `e` 16/1 | `okey` / `f` | – / `y` `e` | `l m` -19,9° / `f o` +8,4° | P2 `v` +32,5° |  |
| `eey` | P3 #3 (329,3°) `ofchey` (3 míst) | konec 4–6 z 6 | 329,3°–341,9° | 1 / 31,3° | `x` 6/1 | `otey` / `shes` | `v` `x` `k` / `m` `aiin` | – / `o d` +27,1° | P1 `vs` -1,2° | jiný prstenec, -57,1°, -10 míst řady |

### `dcheol`

| kus | odkud | část | úhel | ¼ / od čáry | řada | před / za | ven / dovnitř | značky před / za | zobáček | vztah k předchozímu |
|---|---|---|---|---|---|---|---|---|---|---|
| `de` | P1 #14 (30,2°) `defo` (25 míst) | začátek 1–2 z 4 | 30,2°–35,1° | 1 / 88,4° | `e` 16/1 | `okey` / `f` | – / `y` `e` | `l m` -19,9° / `f o` +8,4° | P2 `v` +32,5° |  |
| `eeol` | P3 #10 (32,1°) `lkeeol` | konec 3–6 z 6 | 32,1°–45,9° | 1 / 94,7° | `172` 17/1 | `o` / `dkedar` | `e` `172` / `y` `l` `k` | `l o` -11,3° / `yf` +31,9° | P2 `v` +26,2° | jiný prstenec, stejný paprsek, +6,3°, +1 míst řady |

### `cheo`

| kus | odkud | část | úhel | ¼ / od čáry | řada | před / za | ven / dovnitř | značky před / za | zobáček | vztah k předchozímu |
|---|---|---|---|---|---|---|---|---|---|---|
| `ee` | P1 #46 (258,7°) `shkeal` (83 míst) | začátek 1–2 z 6, položka čtena `eeskeal` | 258,7°–268,1° | 4 / 319,1° | `169v` 10/4 | `l` / `dydas` | – / `169v` `t` | `d o l` -11,1° / `o k` +22,6° | P2 `169v` -2,8° |  |
| `eo` | P4 #32 (248,8°) `oteeody` (9 míst) | uvnitř 4–5 z 7 | 248,8°–269,0° | 4 / 314,6° | `169v` 10/4 | `sheky` / `x` | `daiin` `aiin` `otal` / `otardaly` | `o r y t l s d y` -130,5° / `x s l` +23,0° | P2 `169v` +1,7° | jiný prstenec, stejný paprsek, -4,5°, +0 míst řady |

### `dor`

| kus | odkud | část | úhel | ¼ / od čáry | řada | před / za | ven / dovnitř | značky před / za | zobáček | vztah k předchozímu |
|---|---|---|---|---|---|---|---|---|---|---|
| `d` | P1 #8 (353,9°) `d` (80 míst) | celá | 353,9°–355,4° | 1 / 50,4° | `169v` 10/1 | `o` / `soefchees` | – / `169v` | `o` -2,8° / `l m` +18,1° | P2 `169v` +2,0° |  |
| `or` | S (224,0°) `ocfhor` (4 míst) | konec 5–6 z 6, položka čtena `ofeeor` | 224,0°–224,0° | 4 / 279,7° | `l` 2/4 | – / – | `otodal` / – | – / – | P2 `v` +11,5° | jiný prstenec, -130,7°, -25 míst řady |

### `ydaiin`

| kus | odkud | část | úhel | ¼ / od čáry | řada | před / za | ven / dovnitř | značky před / za | zobáček | vztah k předchozímu |
|---|---|---|---|---|---|---|---|---|---|---|
| `yd` | P1 #47 (269,9°) `dydas` | uvnitř 2–3 z 5 | 269,9°–279,4° | 4 / 330,4° | `r` 12/4 | `shkeal` / `o` | – / `r` `170` | `d o l` -22,4° / `o k` +11,4° | P2 `169v` -14,0° |  |
| `aiin` | P3 #28 (256,1°) `aiin` (7 míst) | celá | 256,1°–264,7° | 4 / 316,1° | `169v` 10/4 | `daiin` / `otal` | `p` `169v` `t` / `oteeody` | `172` -25,2° / `v` +33,6° | P2 `169v` +0,2° | jiný prstenec, -14,2°, -2 míst řady |

### `otchedy`

| kus | odkud | část | úhel | ¼ / od čáry | řada | před / za | ven / dovnitř | značky před / za | zobáček | vztah k předchozímu |
|---|---|---|---|---|---|---|---|---|---|---|
| `ote` | P1 #26 (114,1°) `otey` (3 míst) | začátek 1–3 z 4 | 114,1°–119,9° | 2 / 172,7° | `171` 14/2 | `daiir` / `dshdy` | – / `171` `y` | `s y` -15,9° / `a r` +46,4° | P2 `169v` -26,7° |  |
| `eedy` | P1 #27 (123,0°) `dshdy` (3 míst) | konec 3–6 z 6, položka čtena `dseedy` | 123,0°–130,3° | 2 / 182,4° | `e` 16/2 | `otey` / `dkals` | – / `e` `172` | `s y` -25,6° / `a r` +36,8° | P2 `v` +28,4° | sousední položka, +9,7°, +2 míst řady |

### `oteochey`

| kus | odkud | část | úhel | ¼ / od čáry | řada | před / za | ven / dovnitř | značky před / za | zobáček | vztah k předchozímu |
|---|---|---|---|---|---|---|---|---|---|---|
| `ote` | P1 #26 (114,1°) `otey` (3 míst) | začátek 1–3 z 4 | 114,1°–119,9° | 2 / 172,7° | `171` 14/2 | `daiir` / `dshdy` | – / `171` `y` | `s y` -15,9° / `a r` +46,4° | P2 `169v` -26,7° |  |
| `oe` | S (224,0°) `ocfhor` (4 míst) | začátek 1–2 z 6, položka čtena `oefeor` | 224,0°–224,0° | 4 / 279,7° | `l` 2/4 | – / – | `otodal` / – | – / – | P2 `v` +11,5° | jiný prstenec, +107,0°, +22 míst řady |
| `eey` | P1 #38 (202,3°) `okeey` (3 míst) | konec 3–5 z 5 | 202,3°–209,3° | 3 / 261,5° | `y` 15/3 | `r` / `daram` | – / `171` `y` | `v r` -6,5° / `d o l` +46,5° | P1 `v` -9,5° | jiný prstenec, -18,2°, -4 míst řady |

### `tolchedy`

| kus | odkud | část | úhel | ¼ / od čáry | řada | před / za | ven / dovnitř | značky před / za | zobáček | vztah k předchozímu |
|---|---|---|---|---|---|---|---|---|---|---|
| `t` | P2 #11 (1,7°, řada 11/1) `t` (17 míst) | celá | 1,7°–5,7° | 1 / 59,4° | `t` 11/1 | `169v` / `r` | `soefchees` / `d` | – / – | P2 `169v` -7,0° |  |
| `ol` | P3 #10 (32,1°) `lkeeol` (3 míst) | konec 5–6 z 6 | 32,1°–45,9° | 1 / 94,7° | `172` 17/1 | `o` / `dkedar` | `e` `172` / `y` `l` `k` | `l o` -11,3° / `yf` +31,9° | P2 `v` +26,2° | jiný prstenec, +35,3°, +6 míst řady |
| `ee` | P3 #4 (344,1°) `shes` (83 míst) | začátek 1–2 z 5, položka čtena `eeses` | 344,1°–353,1° | 1 / 44,3° | `f` 9/1 | `ofchey` / `o` | `m` `f` / `aiin` `d` | – / `o d` +14,1° | P2 `169v` +8,1° | o -6 položek, -50,4°, -8 míst řady |
| `edy` | P1 #27 (123,0°) `dshdy` (6 míst) | konec 4–6 z 6, položka čtena `dseedy` | 123,0°–130,3° | 2 / 182,4° | `e` 16/2 | `otey` / `dkals` | – / `e` `172` | `s y` -25,6° / `a r` +36,8° | P2 `v` +28,4° | jiný prstenec, +138,1°, +24 míst řady |

### `lsheody`

| kus | odkud | část | úhel | ¼ / od čáry | řada | před / za | ven / dovnitř | značky před / za | zobáček | vztah k předchozímu |
|---|---|---|---|---|---|---|---|---|---|---|
| `l` | P1 #10 (9,4°) `l` (18 míst) | celá | 9,4°–11,1° | 1 / 66,0° | `r` 12/1 | `soefchees` / `m` | – / `r` | `o d` -15,6° / `m` +2,5° | P2 `169v` -13,6° |  |
| `de` | P3 #4 (344,1°) `shes` (25 míst) | začátek 1–2 z 5, položka čtena `deees` | 344,1°–353,1° | 1 / 44,3° | `f` 9/1 | `ofchey` / `o` | `m` `f` / `aiin` `d` | – / `o d` +14,1° | P2 `169v` +8,1° | jiný prstenec, -21,7°, -3 míst řady |
| `eeody` | P4 #32 (248,8°) `oteeody` | konec 3–7 z 7 | 248,8°–269,0° | 4 / 314,6° | `169v` 10/4 | `sheky` / `x` | `daiin` `aiin` `otal` / `otardaly` | `o r y t l s d y` -130,5° / `x s l` +23,0° | P2 `169v` +1,7° | jiný prstenec, -89,7°, -16 míst řady |

### `qokydaiin`

| kus | odkud | část | úhel | ¼ / od čáry | řada | před / za | ven / dovnitř | značky před / za | zobáček | vztah k předchozímu |
|---|---|---|---|---|---|---|---|---|---|---|
| `qo` | P1 #40 (222,3°) `qokar` | začátek 1–2 z 4 | 222,3°–231,4° | 4 / 282,6° | `d` 3/4 | `daram` / `okal` | – / `l` `d` `r` | `v r` -27,6° / `d o l` +25,4° | P2 `v` +8,6° |  |
| `ky` | P4 #31 (228,8°) `sheky` (9 míst) | konec 5–6 z 6, položka čtena `seeeky` | 228,8°–243,8° | 4 / 292,1° | `v` 5/4 | `otodal` / `oteeody` | `dal` `172` `daiin` / – | `o r y t l s d y` -107,9° / `x s l` +45,6° | P2 `v` -0,8° | jiný prstenec, stejný paprsek, +9,5°, +2 míst řady |
| `daiin` | P3 #27 (242,2°) `daiin` (3 míst) | celá | 242,2°–253,3° | 4 / 303,5° | `m` 8/4 | `172` / `aiin` | `k` `m` `p` / `sheky` `oteeody` | `172` -12,6° / `v` +46,2° | P2 `v` -12,3° | jiný prstenec, stejný paprsek, +11,4°, +3 míst řady |

### `otam`

| kus | odkud | část | úhel | ¼ / od čáry | řada | před / za | ven / dovnitř | značky před / za | zobáček | vztah k předchozímu |
|---|---|---|---|---|---|---|---|---|---|---|
| `ot` | P1 #26 (114,1°) `otey` (8 míst) | začátek 1–2 z 4 | 114,1°–119,9° | 2 / 172,7° | `171` 14/2 | `daiir` / `dshdy` | – / `171` `y` | `s y` -15,9° / `a r` +46,4° | P2 `169v` -26,7° |  |
| `am` | S (43,0°) `otodaram` (3 míst) | konec 6 z 6 | 43,0°–72,0° | 2 / 113,2° | `d` 3/2 | – / – | `k` `x` `l` `r` / – | – / – | P2 `v` +7,7° | jiný prstenec, -59,5°, -11 míst řady |

### `tcheo`

| kus | odkud | část | úhel | ¼ / od čáry | řada | před / za | ven / dovnitř | značky před / za | zobáček | vztah k předchozímu |
|---|---|---|---|---|---|---|---|---|---|---|
| `te` | P3 #22 (181,9°) `tchor` (5 míst) | začátek 1–2 z 5 | 181,9°–196,2° | 3 / 244,8° | `r` 12/3 | `vo` / `sh` | `169v` `t` `r` `170` / `teodar` | `vo` -12,7° / `sh` +12,1° | P1 `v` +7,3° |  |
| `eeo` | P3 #22 (181,9°) `tchor` (6 míst) | uvnitř 2–4 z 5 | 181,9°–196,2° | 3 / 244,8° | `r` 12/3 | `vo` / `sh` | `169v` `t` `r` `170` / `teodar` | `vo` -12,7° / `sh` +12,1° | P1 `v` +7,3° | stejná položka |

### `oteody`

| kus | odkud | část | úhel | ¼ / od čáry | řada | před / za | ven / dovnitř | značky před / za | zobáček | vztah k předchozímu |
|---|---|---|---|---|---|---|---|---|---|---|
| `ot` | P1 #26 (114,1°) `otey` (8 míst) | začátek 1–2 z 4 | 114,1°–119,9° | 2 / 172,7° | `171` 14/2 | `daiir` / `dshdy` | – / `171` `y` | `s y` -15,9° / `a r` +46,4° | P2 `169v` -26,7° |  |
| `eody` | P4 #32 (248,8°) `oteeody` | konec 4–7 z 7 | 248,8°–269,0° | 4 / 314,6° | `169v` 10/4 | `sheky` / `x` | `daiin` `aiin` `otal` / `otardaly` | `o r y t l s d y` -130,5° / `x s l` +23,0° | P2 `169v` +1,7° | jiný prstenec, +141,9°, +30 míst řady |

### `lpchees`

| kus | odkud | část | úhel | ¼ / od čáry | řada | před / za | ven / dovnitř | značky před / za | zobáček | vztah k předchozímu |
|---|---|---|---|---|---|---|---|---|---|---|
| `l` | P1 #10 (9,4°) `l` (18 míst) | celá | 9,4°–11,1° | 1 / 66,0° | `r` 12/1 | `soefchees` / `m` | – / `r` | `o d` -15,6° / `m` +2,5° | P2 `169v` -13,6° |  |
| `pe` | P1 #30 (148,3°) `pchchy` | začátek 1–2 z 6 | 148,3°–156,2° | 3 / 208,0° | `r` 4/3 | `oty` / `a` | – / `r` `v` | `s y` -51,2° / `a r` +11,1° | P2 `v` +2,7° | o +20 položek, +142,0°, +26 míst řady |
| `eees` | P1 #9 (357,8°) `soefchees` (4 míst) | konec 6–9 z 9 | 357,8°–8,4° | 1 / 58,8° | `t` 11/1 | `d` / `l` | – / `169v` `t` | `o d` -8,4° / `l m` +9,7° | P2 `169v` -6,4° | o -21 položek, -149,2°, -27 míst řady |

### `lpcheesol`

| kus | odkud | část | úhel | ¼ / od čáry | řada | před / za | ven / dovnitř | značky před / za | zobáček | vztah k předchozímu |
|---|---|---|---|---|---|---|---|---|---|---|
| `l` | P1 #10 (9,4°) `l` (18 míst) | celá | 9,4°–11,1° | 1 / 66,0° | `r` 12/1 | `soefchees` / `m` | – / `r` | `o d` -15,6° / `m` +2,5° | P2 `169v` -13,6° |  |
| `pe` | P1 #30 (148,3°) `pchchy` | začátek 1–2 z 6 | 148,3°–156,2° | 3 / 208,0° | `r` 4/3 | `oty` / `a` | – / `r` `v` | `s y` -51,2° / `a r` +11,1° | P2 `v` +2,7° | o +20 položek, +142,0°, +26 míst řady |
| `eees` | P1 #9 (357,8°) `soefchees` (4 míst) | konec 6–9 z 9 | 357,8°–8,4° | 1 / 58,8° | `t` 11/1 | `d` / `l` | – / `169v` `t` | `o d` -8,4° / `l m` +9,7° | P2 `169v` -6,4° | o -21 položek, -149,2°, -27 míst řady |
| `ol` | P3 #10 (32,1°) `lkeeol` (3 míst) | konec 5–6 z 6 | 32,1°–45,9° | 1 / 94,7° | `172` 17/1 | `o` / `dkedar` | `e` `172` / `y` `l` `k` | `l o` -11,3° / `yf` +31,9° | P2 `v` +26,2° | jiný prstenec, +35,9°, +6 míst řady |

### `olar`

| kus | odkud | část | úhel | ¼ / od čáry | řada | před / za | ven / dovnitř | značky před / za | zobáček | vztah k předchozímu |
|---|---|---|---|---|---|---|---|---|---|---|
| `ol` | P1 #19 (61,8°) `ofol` (3 míst) | konec 3–4 z 4 | 61,8°–67,2° | 2 / 120,2° | `v` 5/2 | `sh` / `sar` | – / `r` `v` | `sh` -7,6° / `s y` +36,6° | P2 `v` +0,7° |  |
| `ar` | P4 #19 (85,9°) `ar` (20 míst) | celá | 85,9°–93,3° | 2 / 145,3° | `169v` 10/2 | `171` / `o` | `aros` `s` / – | `d 170 e f s y l k x l r 171` -51,4° / `o r y t l s d y` +38,8° | P2 `169v` +0,7° | jiný prstenec, +25,1°, +5 míst řady |

### `ar`

| kus | odkud | část | úhel | ¼ / od čáry | řada | před / za | ven / dovnitř | značky před / za | zobáček | vztah k předchozímu |
|---|---|---|---|---|---|---|---|---|---|---|
| `ar` | P4 #19 (85,9°) `ar` (20 míst) | celá | 85,9°–93,3° | 2 / 145,3° | `169v` 10/2 | `171` / `o` | `aros` `s` / – | `d 170 e f s y l k x l r 171` -51,4° / `o r y t l s d y` +38,8° | P2 `169v` +0,7° |  |

### `alkey`

| kus | odkud | část | úhel | ¼ / od čáry | řada | před / za | ven / dovnitř | značky před / za | zobáček | vztah k předchozímu |
|---|---|---|---|---|---|---|---|---|---|---|
| `al` | V (317,0°) `dairal` (24 míst) | konec 3 z 3 | 317,0°–317,0° | 1 / 12,7° | `d` 3/1 | – / – | – / `saly` | – / – | P1 `v` -7,8° |  |
| `key` | P1 #13 (21,8°) `okey` | konec 2–4 z 4 | 21,8°–26,9° | 1 / 80,0° | `171` 14/1 | `sos` / `defo` | – / `171` | `l m` -11,6° / `f o` +16,8° | P2 `169v` -27,6° | jiný prstenec, +67,3°, +11 míst řady |

### `otey`

| kus | odkud | část | úhel | ¼ / od čáry | řada | před / za | ven / dovnitř | značky před / za | zobáček | vztah k předchozímu |
|---|---|---|---|---|---|---|---|---|---|---|
| `otey` | P1 #26 (114,1°) `otey` (2 míst) | celá | 114,1°–119,9° | 2 / 172,7° | `171` 14/2 | `daiir` / `dshdy` | – / `171` `y` | `s y` -15,9° / `a r` +46,4° | P2 `169v` -26,7° |  |

### `ltsholy`

| kus | odkud | část | úhel | ¼ / od čáry | řada | před / za | ven / dovnitř | značky před / za | zobáček | vztah k předchozímu |
|---|---|---|---|---|---|---|---|---|---|---|
| `l` | P1 #10 (9,4°) `l` (18 míst) | celá | 9,4°–11,1° | 1 / 66,0° | `r` 12/1 | `soefchees` / `m` | – / `r` | `o d` -15,6° / `m` +2,5° | P2 `169v` -13,6° |  |
| `tee` | P3 #22 (181,9°) `tchor` (2 míst) | začátek 1–3 z 5 | 181,9°–196,2° | 3 / 244,8° | `r` 12/3 | `vo` / `sh` | `169v` `t` `r` `170` / `teodar` | `vo` -12,7° / `sh` +12,1° | P1 `v` +7,3° | jiný prstenec, +178,8°, +34 míst řady, stejné místo řady v jiné čtvrtině |
| `so` | P1 #3 (323,5°) `soeos` (3 míst) | začátek 1–2 z 5 | 323,5°–330,8° | 1 / 22,9° | `r` 4/1 | `saly` / `vs` | – / `r` `v` | `v` -18,0° / `vs ar` +12,4° | P2 `v` +2,6° | jiný prstenec, +138,1°, +26 míst řady |
| `ly` | S (135,0°) `okeely` (2 míst) | konec 5–6 z 6 | 135,0°–135,0° | 3 / 190,7° | `o` 1/3 | – / – | – / – | – / – | P2 `v` +20,0° | jiný prstenec, +167,9°, +31 míst řady |

### `shecthy`

| kus | odkud | část | úhel | ¼ / od čáry | řada | před / za | ven / dovnitř | značky před / za | zobáček | vztah k předchozímu |
|---|---|---|---|---|---|---|---|---|---|---|
| `dee` | P1 #27 (123,0°) `dshdy` (14 míst) | začátek 1–3 z 6, položka čtena `deesdy` | 123,0°–130,3° | 2 / 182,4° | `e` 16/2 | `otey` / `dkals` | – / `e` `172` | `s y` -25,6° / `a r` +36,8° | P2 `v` +28,4° |  |
| `eeety` | P3 #18 (130,9°) `chety` | celá | 130,9°–141,6° | 3 / 192,0° | `o` 1/3 | `k` / `x` | `172` `o` `l` / `s` | `k` -10,0° / `x` +12,4° | P2 `v` +18,8° | jiný prstenec, +9,6°, +2 míst řady |

### `rol`

| kus | odkud | část | úhel | ¼ / od čáry | řada | před / za | ven / dovnitř | značky před / za | zobáček | vztah k předchozímu |
|---|---|---|---|---|---|---|---|---|---|---|
| `r` | P1 #32 (162,7°) `r` (48 míst) | celá | 162,7°–164,2° | 3 / 219,2° | `k` 7/3 | `a` / `opaiin` | – / – | `a` -4,0° / `v r` +35,9° | P2 `v` -8,4° |  |
| `ol` | S (196,0°) `olkeedal` (3 míst) | začátek 1–2 z 7 | 196,0°–226,0° | 3 / 266,7° | `e` 16/3 | – / – | `teodar` `otodal` / – | – / – | P1 `v` -14,7° | jiný prstenec, +47,6°, +9 míst řady |

### `qocthedy`

| kus | odkud | část | úhel | ¼ / od čáry | řada | před / za | ven / dovnitř | značky před / za | zobáček | vztah k předchozímu |
|---|---|---|---|---|---|---|---|---|---|---|
| `qo` | P1 #40 (222,3°) `qokar` | začátek 1–2 z 4 | 222,3°–231,4° | 4 / 282,6° | `d` 3/4 | `daram` / `okal` | – / `l` `d` `r` | `v r` -27,6° / `d o l` +25,4° | P2 `v` +8,6° |  |
| `te` | P3 #22 (181,9°) `tchor` (5 míst) | začátek 1–2 z 5 | 181,9°–196,2° | 3 / 244,8° | `r` 12/3 | `vo` / `sh` | `169v` `t` `r` `170` / `teodar` | `vo` -12,7° / `sh` +12,1° | P1 `v` +7,3° | jiný prstenec, -37,8°, -8 míst řady |
| `eedy` | P1 #27 (123,0°) `dshdy` (3 míst) | konec 3–6 z 6, položka čtena `dseedy` | 123,0°–130,3° | 2 / 182,4° | `e` 16/2 | `otey` / `dkals` | – / `e` `172` | `s y` -25,6° / `a r` +36,8° | P2 `v` +28,4° | jiný prstenec, -62,4°, -13 míst řady |

### `qokedy`

| kus | odkud | část | úhel | ¼ / od čáry | řada | před / za | ven / dovnitř | značky před / za | zobáček | vztah k předchozímu |
|---|---|---|---|---|---|---|---|---|---|---|
| `qok` | P1 #40 (222,3°) `qokar` | začátek 1–3 z 4 | 222,3°–231,4° | 4 / 282,6° | `d` 3/4 | `daram` / `okal` | – / `l` `d` `r` | `v r` -27,6° / `d o l` +25,4° | P2 `v` +8,6° |  |
| `edy` | P1 #27 (123,0°) `dshdy` (6 míst) | konec 4–6 z 6, položka čtena `dseedy` | 123,0°–130,3° | 2 / 182,4° | `e` 16/2 | `otey` / `dkals` | – / `e` `172` | `s y` -25,6° / `a r` +36,8° | P2 `v` +28,4° | o -13 položek, -100,2°, -21 míst řady |

### `lchey`

| kus | odkud | část | úhel | ¼ / od čáry | řada | před / za | ven / dovnitř | značky před / za | zobáček | vztah k předchozímu |
|---|---|---|---|---|---|---|---|---|---|---|
| `l` | P1 #10 (9,4°) `l` (18 míst) | celá | 9,4°–11,1° | 1 / 66,0° | `r` 12/1 | `soefchees` / `m` | – / `r` | `o d` -15,6° / `m` +2,5° | P2 `169v` -13,6° |  |
| `eeey` | P3 #3 (329,3°) `ofchey` (2 míst) | konec 3–6 z 6 | 329,3°–341,9° | 1 / 31,3° | `x` 6/1 | `otey` / `shes` | `v` `x` `k` / `m` `aiin` | – / `o d` +27,1° | P1 `vs` -1,2° | jiný prstenec, -34,7°, -6 míst řady |

### `qokaly`

| kus | odkud | část | úhel | ¼ / od čáry | řada | před / za | ven / dovnitř | značky před / za | zobáček | vztah k předchozímu |
|---|---|---|---|---|---|---|---|---|---|---|
| `qok` | P1 #40 (222,3°) `qokar` | začátek 1–3 z 4 | 222,3°–231,4° | 4 / 282,6° | `d` 3/4 | `daram` / `okal` | – / `l` `d` `r` | `v r` -27,6° / `d o l` +25,4° | P2 `v` +8,6° |  |
| `aly` | S (255,0°) `otardaly` (2 míst) | konec 5–6 z 6 | 255,0°–306,0° | 4 / 336,2° | `170` 13/4 | – / – | `o` `v` `oteeody` `x` `s` `l` / – | – / – | P3 `v` +13,5° | jiný prstenec, +53,6°, +10 míst řady |

### `qotal`

| kus | odkud | část | úhel | ¼ / od čáry | řada | před / za | ven / dovnitř | značky před / za | zobáček | vztah k předchozímu |
|---|---|---|---|---|---|---|---|---|---|---|
| `qo` | P1 #40 (222,3°) `qokar` | začátek 1–2 z 4 | 222,3°–231,4° | 4 / 282,6° | `d` 3/4 | `daram` / `okal` | – / `l` `d` `r` | `v r` -27,6° / `d o l` +25,4° | P2 `v` +8,6° |  |
| `tal` | P3 #29 (267,7°) `otal` | konec 2–3 z 3 | 267,7°–278,0° | 4 / 328,6° | `r` 12/4 | `aiin` / `daro` | `t` `r` `170` / `oteeody` `x` | `172` -37,7° / `v` +21,1° | P2 `169v` -12,2° | jiný prstenec, +46,0°, +9 míst řady |

### `otchdy`

| kus | odkud | část | úhel | ¼ / od čáry | řada | před / za | ven / dovnitř | značky před / za | zobáček | vztah k předchozímu |
|---|---|---|---|---|---|---|---|---|---|---|
| `ot` | P1 #26 (114,1°) `otey` (8 míst) | začátek 1–2 z 4 | 114,1°–119,9° | 2 / 172,7° | `171` 14/2 | `daiir` / `dshdy` | – / `171` `y` | `s y` -15,9° / `a r` +46,4° | P2 `169v` -26,7° |  |
| `eedy` | P1 #27 (123,0°) `dshdy` (3 míst) | konec 3–6 z 6, položka čtena `dseedy` | 123,0°–130,3° | 2 / 182,4° | `e` 16/2 | `otey` / `dkals` | – / `e` `172` | `s y` -25,6° / `a r` +36,8° | P2 `v` +28,4° | sousední položka, +9,7°, +2 míst řady |

### `qokey`

| kus | odkud | část | úhel | ¼ / od čáry | řada | před / za | ven / dovnitř | značky před / za | zobáček | vztah k předchozímu |
|---|---|---|---|---|---|---|---|---|---|---|
| `qo` | P1 #40 (222,3°) `qokar` | začátek 1–2 z 4 | 222,3°–231,4° | 4 / 282,6° | `d` 3/4 | `daram` / `okal` | – / `l` `d` `r` | `v r` -27,6° / `d o l` +25,4° | P2 `v` +8,6° |  |
| `key` | P1 #13 (21,8°) `okey` | konec 2–4 z 4 | 21,8°–26,9° | 1 / 80,0° | `171` 14/1 | `sos` / `defo` | – / `171` | `l m` -11,6° / `f o` +16,8° | P2 `169v` -27,6° | o +24 položek, +157,4°, +28 míst řady |

### `olkeol`

| kus | odkud | část | úhel | ¼ / od čáry | řada | před / za | ven / dovnitř | značky před / za | zobáček | vztah k předchozímu |
|---|---|---|---|---|---|---|---|---|---|---|
| `olk` | S (196,0°) `olkeedal` | začátek 1–3 z 7 | 196,0°–226,0° | 3 / 266,7° | `e` 16/3 | – / – | `teodar` `otodal` / – | – / – | P1 `v` -14,7° |  |
| `eol` | P3 #10 (32,1°) `lkeeol` | konec 4–6 z 6 | 32,1°–45,9° | 1 / 94,7° | `172` 17/1 | `o` / `dkedar` | `e` `172` / `y` `l` `k` | `l o` -11,3° / `yf` +31,9° | P2 `v` +26,2° | jiný prstenec, -172,0°, -33 míst řady |

### `cheoky`

| kus | odkud | část | úhel | ¼ / od čáry | řada | před / za | ven / dovnitř | značky před / za | zobáček | vztah k předchozímu |
|---|---|---|---|---|---|---|---|---|---|---|
| `ee` | P1 #46 (258,7°) `shkeal` (83 míst) | začátek 1–2 z 6, položka čtena `eeskeal` | 258,7°–268,1° | 4 / 319,1° | `169v` 10/4 | `l` / `dydas` | – / `169v` `t` | `d o l` -11,1° / `o k` +22,6° | P2 `169v` -2,8° |  |
| `eo` | P4 #32 (248,8°) `oteeody` (9 míst) | uvnitř 4–5 z 7 | 248,8°–269,0° | 4 / 314,6° | `169v` 10/4 | `sheky` / `x` | `daiin` `aiin` `otal` / `otardaly` | `o r y t l s d y` -130,5° / `x s l` +23,0° | P2 `169v` +1,7° | jiný prstenec, stejný paprsek, -4,5°, +0 míst řady |
| `ky` | P4 #31 (228,8°) `sheky` (9 míst) | konec 5–6 z 6, položka čtena `seeeky` | 228,8°–243,8° | 4 / 292,1° | `v` 5/4 | `otodal` / `oteeody` | `dal` `172` `daiin` / – | `o r y t l s d y` -107,9° / `x s l` +45,6° | P2 `v` -0,8° | sousední položka, -22,6°, -5 míst řady |

### `ykchdy`

| kus | odkud | část | úhel | ¼ / od čáry | řada | před / za | ven / dovnitř | značky před / za | zobáček | vztah k předchozímu |
|---|---|---|---|---|---|---|---|---|---|---|
| `y` | P1 #24 (100,2°) `y` (46 míst) | celá | 100,2°–101,9° | 2 / 156,8° | `r` 12/2 | `s` / `daiir` | – / `r` | `s` -3,6° / `a r` +62,4° | P2 `169v` -10,8° |  |
| `ke` | P3 #24 (207,2°) `kedar` (20 míst) | začátek 1–2 z 4 | 207,2°–220,3° | 3 / 269,5° | `e` 16/3 | `sh` / `dal` | `y` `e` `172` `o` / `otodal` | `sh` -12,6° / `172` +21,4° | P1 `v` -17,4° | jiný prstenec, +112,7°, +21 míst řady |
| `edy` | P1 #27 (123,0°) `dshdy` (6 míst) | konec 4–6 z 6, položka čtena `dseedy` | 123,0°–130,3° | 2 / 182,4° | `e` 16/2 | `otey` / `dkals` | – / `e` `172` | `s y` -25,6° / `a r` +36,8° | P2 `v` +28,4° | jiný prstenec, -87,1°, -17 míst řady, stejné místo řady v jiné čtvrtině |

### `ldy`

| kus | odkud | část | úhel | ¼ / od čáry | řada | před / za | ven / dovnitř | značky před / za | zobáček | vztah k předchozímu |
|---|---|---|---|---|---|---|---|---|---|---|
| `l` | P1 #10 (9,4°) `l` (18 míst) | celá | 9,4°–11,1° | 1 / 66,0° | `r` 12/1 | `soefchees` / `m` | – / `r` | `o d` -15,6° / `m` +2,5° | P2 `169v` -13,6° |  |
| `dy` | S (334,0°) `arkaldy` (13 míst) | konec 4–5 z 5 | 334,0°–334,0° | 1 / 29,7° | `x` 6/1 | – / – | `m` / – | – / – | P1 `vs` +0,4° | jiný prstenec, -36,3°, -6 míst řady |

### `aiin`

| kus | odkud | část | úhel | ¼ / od čáry | řada | před / za | ven / dovnitř | značky před / za | zobáček | vztah k předchozímu |
|---|---|---|---|---|---|---|---|---|---|---|
| `aiin` | P3 #28 (256,1°) `aiin` (7 míst) | celá | 256,1°–264,7° | 4 / 316,1° | `169v` 10/4 | `daiin` / `otal` | `p` `169v` `t` / `oteeody` | `172` -25,2° / `v` +33,6° | P2 `169v` +0,2° |  |

### `sheeol`

| kus | odkud | část | úhel | ¼ / od čáry | řada | před / za | ven / dovnitř | značky před / za | zobáček | vztah k předchozímu |
|---|---|---|---|---|---|---|---|---|---|---|
| `dee` | P1 #27 (123,0°) `dshdy` (14 míst) | začátek 1–3 z 6, položka čtena `deesdy` | 123,0°–130,3° | 2 / 182,4° | `e` 16/2 | `otey` / `dkals` | – / `e` `172` | `s y` -25,6° / `a r` +36,8° | P2 `v` +28,4° |  |
| `eeol` | P3 #10 (32,1°) `lkeeol` | konec 3–6 z 6 | 32,1°–45,9° | 1 / 94,7° | `172` 17/1 | `o` / `dkedar` | `e` `172` / `y` `l` `k` | `l o` -11,3° / `yf` +31,9° | P2 `v` +26,2° | jiný prstenec, -87,7°, -16 míst řady |

### `lchedy`

| kus | odkud | část | úhel | ¼ / od čáry | řada | před / za | ven / dovnitř | značky před / za | zobáček | vztah k předchozímu |
|---|---|---|---|---|---|---|---|---|---|---|
| `l` | P1 #10 (9,4°) `l` (18 míst) | celá | 9,4°–11,1° | 1 / 66,0° | `r` 12/1 | `soefchees` / `m` | – / `r` | `o d` -15,6° / `m` +2,5° | P2 `169v` -13,6° |  |
| `ee` | P3 #4 (344,1°) `shes` (83 míst) | začátek 1–2 z 5, položka čtena `eeses` | 344,1°–353,1° | 1 / 44,3° | `f` 9/1 | `ofchey` / `o` | `m` `f` / `aiin` `d` | – / `o d` +14,1° | P2 `169v` +8,1° | jiný prstenec, -21,7°, -3 míst řady |
| `edy` | P1 #27 (123,0°) `dshdy` (6 míst) | konec 4–6 z 6, položka čtena `dseedy` | 123,0°–130,3° | 2 / 182,4° | `e` 16/2 | `otey` / `dkals` | – / `e` `172` | `s y` -25,6° / `a r` +36,8° | P2 `v` +28,4° | jiný prstenec, +138,1°, +24 míst řady |

### `cheedy`

| kus | odkud | část | úhel | ¼ / od čáry | řada | před / za | ven / dovnitř | značky před / za | zobáček | vztah k předchozímu |
|---|---|---|---|---|---|---|---|---|---|---|
| `ee` | P1 #46 (258,7°) `shkeal` (83 míst) | začátek 1–2 z 6, položka čtena `eeskeal` | 258,7°–268,1° | 4 / 319,1° | `169v` 10/4 | `l` / `dydas` | – / `169v` `t` | `d o l` -11,1° / `o k` +22,6° | P2 `169v` -2,8° |  |
| `eedy` | P1 #27 (123,0°) `dshdy` (3 míst) | konec 3–6 z 6, položka čtena `dseedy` | 123,0°–130,3° | 2 / 182,4° | `e` 16/2 | `otey` / `dkals` | – / `e` `172` | `s y` -25,6° / `a r` +36,8° | P2 `v` +28,4° | o -19 položek, -136,8°, -28 míst řady |

### `shekol`

| kus | odkud | část | úhel | ¼ / od čáry | řada | před / za | ven / dovnitř | značky před / za | zobáček | vztah k předchozímu |
|---|---|---|---|---|---|---|---|---|---|---|
| `deeek` | P4 #31 (228,8°) `sheky` | začátek 1–5 z 6, položka čtena `deeeky` | 228,8°–243,8° | 4 / 292,1° | `v` 5/4 | `otodal` / `oteeody` | `dal` `172` `daiin` / – | `o r y t l s d y` -107,9° / `x s l` +45,6° | P2 `v` -0,8° |  |
| `ol` | S (196,0°) `olkeedal` (3 míst) | začátek 1–2 z 7 | 196,0°–226,0° | 3 / 266,7° | `e` 16/3 | – / – | `teodar` `otodal` / – | – / – | P1 `v` -14,7° | jiný prstenec, -25,4°, -6 míst řady |

### `dalol`

| kus | odkud | část | úhel | ¼ / od čáry | řada | před / za | ven / dovnitř | značky před / za | zobáček | vztah k předchozímu |
|---|---|---|---|---|---|---|---|---|---|---|
| `dal` | P1 #34 (176,6°) `dal` (7 míst) | celá | 176,6°–180,7° | 3 / 234,4° | `169v` 10/3 | `opaiin` / `karody` | – / `p` `169v` | `a r` -15,2° / `v r` +20,7° | P2 `169v` +2,1° |  |
| `ol` | S (196,0°) `olkeedal` (3 míst) | začátek 1–2 z 7 | 196,0°–226,0° | 3 / 266,7° | `e` 16/3 | – / – | `teodar` `otodal` / – | – / – | P1 `v` -14,7° | jiný prstenec, +32,4°, +6 míst řady |

### `lodaiin`

| kus | odkud | část | úhel | ¼ / od čáry | řada | před / za | ven / dovnitř | značky před / za | zobáček | vztah k předchozímu |
|---|---|---|---|---|---|---|---|---|---|---|
| `l` | P1 #10 (9,4°) `l` (18 míst) | celá | 9,4°–11,1° | 1 / 66,0° | `r` 12/1 | `soefchees` / `m` | – / `r` | `o d` -15,6° / `m` +2,5° | P2 `169v` -13,6° |  |
| `od` | P3 #7 (8,1°) `okeeod` (7 míst) | konec 5–6 z 6 | 8,1°–20,1° | 1 / 69,8° | `170` 13/1 | `d` / `l` | `r` `170` / `e` `f` | `o d` -11,4° / `l o` +13,6° | P2 `169v` -17,4° | jiný prstenec, stejný paprsek, +3,8°, +1 míst řady |
| `aiin` | P4 #6 (337,1°) `aiin` (7 míst) | celá | 337,1°–348,4° | 1 / 38,5° | `k` 7/1 | `m` / `d` | `ofchey` `shes` / – | `o v l r m` -27,5° / `d 170 e f s y l k x l r 171` +55,4° | P1 `vs` -8,3° | jiný prstenec, -31,4°, -6 míst řady |

### `oteey`

| kus | odkud | část | úhel | ¼ / od čáry | řada | před / za | ven / dovnitř | značky před / za | zobáček | vztah k předchozímu |
|---|---|---|---|---|---|---|---|---|---|---|
| `ot` | P1 #26 (114,1°) `otey` (8 míst) | začátek 1–2 z 4 | 114,1°–119,9° | 2 / 172,7° | `171` 14/2 | `daiir` / `dshdy` | – / `171` `y` | `s y` -15,9° / `a r` +46,4° | P2 `169v` -26,7° |  |
| `eey` | P1 #30 (148,3°) `pchchy` (3 míst) | konec 4–6 z 6 | 148,3°–156,2° | 3 / 208,0° | `r` 4/3 | `oty` / `a` | – / `r` `v` | `s y` -51,2° / `a r` +11,1° | P2 `v` +2,7° | o +4 položek, +35,3°, +7 míst řady |

### `ldaiin`

| kus | odkud | část | úhel | ¼ / od čáry | řada | před / za | ven / dovnitř | značky před / za | zobáček | vztah k předchozímu |
|---|---|---|---|---|---|---|---|---|---|---|
| `l` | P1 #10 (9,4°) `l` (18 míst) | celá | 9,4°–11,1° | 1 / 66,0° | `r` 12/1 | `soefchees` / `m` | – / `r` | `o d` -15,6° / `m` +2,5° | P2 `169v` -13,6° |  |
| `daiin` | P3 #1 (305,6°) `daiin` (3 míst) | celá | 305,6°–314,8° | 1 / 5,9° | `o` 1/1 | `v` / `otey` | `o` `l` / `v` `l` | – / `o d` +52,5° | P1 `v` -1,1° | jiný prstenec, -60,1°, -11 míst řady |

### `okalchedy`

| kus | odkud | část | úhel | ¼ / od čáry | řada | před / za | ven / dovnitř | značky před / za | zobáček | vztah k předchozímu |
|---|---|---|---|---|---|---|---|---|---|---|
| `okal` | P1 #41 (233,3°) `okal` (2 míst) | celá | 233,3°–239,1° | 4 / 291,9° | `v` 5/4 | `qokar` / `okal` | – / `v` `x` | `v r` -36,9° / `d o l` +16,0° | P2 `v` -0,7° |  |
| `ee` | P4 #31 (228,8°) `sheky` (83 míst) | začátek 1–2 z 6, položka čtena `eeseky` | 228,8°–243,8° | 4 / 292,1° | `v` 5/4 | `otodal` / `oteeody` | `dal` `172` `daiin` / – | `o r y t l s d y` -107,9° / `x s l` +45,6° | P2 `v` -0,8° | jiný prstenec, stejný paprsek, +0,1°, +0 míst řady |
| `edy` | P1 #27 (123,0°) `dshdy` (6 míst) | konec 4–6 z 6, položka čtena `dseedy` | 123,0°–130,3° | 2 / 182,4° | `e` 16/2 | `otey` / `dkals` | – / `e` `172` | `s y` -25,6° / `a r` +36,8° | P2 `v` +28,4° | jiný prstenec, -109,7°, -23 míst řady |

### `pchedy`

| kus | odkud | část | úhel | ¼ / od čáry | řada | před / za | ven / dovnitř | značky před / za | zobáček | vztah k předchozímu |
|---|---|---|---|---|---|---|---|---|---|---|
| `pe` | P1 #30 (148,3°) `pchchy` | začátek 1–2 z 6 | 148,3°–156,2° | 3 / 208,0° | `r` 4/3 | `oty` / `a` | – / `r` `v` | `s y` -51,2° / `a r` +11,1° | P2 `v` +2,7° |  |
| `eedy` | P1 #27 (123,0°) `dshdy` (3 míst) | konec 3–6 z 6, položka čtena `dseedy` | 123,0°–130,3° | 2 / 182,4° | `e` 16/2 | `otey` / `dkals` | – / `e` `172` | `s y` -25,6° / `a r` +36,8° | P2 `v` +28,4° | o -3 položek, -25,6°, -5 míst řady |

### `kody`

| kus | odkud | část | úhel | ¼ / od čáry | řada | před / za | ven / dovnitř | značky před / za | zobáček | vztah k předchozímu |
|---|---|---|---|---|---|---|---|---|---|---|
| `k` | P1 #49 (284,6°) `k` (42 míst) | celá | 284,6°–287,4° | 4 / 341,7° | `171` 14/4 | `o` / `sher` | – / `171` | `o` -3,7° / – | P3 `v` +8,0° |  |
| `ody` | P4 #32 (248,8°) `oteeody` (2 míst) | konec 5–7 z 7 | 248,8°–269,0° | 4 / 314,6° | `169v` 10/4 | `sheky` / `x` | `daiin` `aiin` `otal` / `otardaly` | `o r y t l s d y` -130,5° / `x s l` +23,0° | P2 `169v` +1,7° | jiný prstenec, -27,1°, -4 míst řady |

### `qotchedy`

| kus | odkud | část | úhel | ¼ / od čáry | řada | před / za | ven / dovnitř | značky před / za | zobáček | vztah k předchozímu |
|---|---|---|---|---|---|---|---|---|---|---|
| `qo` | P1 #40 (222,3°) `qokar` | začátek 1–2 z 4 | 222,3°–231,4° | 4 / 282,6° | `d` 3/4 | `daram` / `okal` | – / `l` `d` `r` | `v r` -27,6° / `d o l` +25,4° | P2 `v` +8,6° |  |
| `te` | P3 #22 (181,9°) `tchor` (5 míst) | začátek 1–2 z 5 | 181,9°–196,2° | 3 / 244,8° | `r` 12/3 | `vo` / `sh` | `169v` `t` `r` `170` / `teodar` | `vo` -12,7° / `sh` +12,1° | P1 `v` +7,3° | jiný prstenec, -37,8°, -8 míst řady |
| `eedy` | P1 #27 (123,0°) `dshdy` (3 míst) | konec 3–6 z 6, položka čtena `dseedy` | 123,0°–130,3° | 2 / 182,4° | `e` 16/2 | `otey` / `dkals` | – / `e` `172` | `s y` -25,6° / `a r` +36,8° | P2 `v` +28,4° | jiný prstenec, -62,4°, -13 míst řady |

### `cphedy`

| kus | odkud | část | úhel | ¼ / od čáry | řada | před / za | ven / dovnitř | značky před / za | zobáček | vztah k předchozímu |
|---|---|---|---|---|---|---|---|---|---|---|
| `pe` | P1 #30 (148,3°) `pchchy` | začátek 1–2 z 6 | 148,3°–156,2° | 3 / 208,0° | `r` 4/3 | `oty` / `a` | – / `r` `v` | `s y` -51,2° / `a r` +11,1° | P2 `v` +2,7° |  |
| `eedy` | P1 #27 (123,0°) `dshdy` (3 míst) | konec 3–6 z 6, položka čtena `dseedy` | 123,0°–130,3° | 2 / 182,4° | `e` 16/2 | `otey` / `dkals` | – / `e` `172` | `s y` -25,6° / `a r` +36,8° | P2 `v` +28,4° | o -3 položek, -25,6°, -5 míst řady |

### `qoteoly`

| kus | odkud | část | úhel | ¼ / od čáry | řada | před / za | ven / dovnitř | značky před / za | zobáček | vztah k předchozímu |
|---|---|---|---|---|---|---|---|---|---|---|
| `qo` | P1 #40 (222,3°) `qokar` | začátek 1–2 z 4 | 222,3°–231,4° | 4 / 282,6° | `d` 3/4 | `daram` / `okal` | – / `l` `d` `r` | `v r` -27,6° / `d o l` +25,4° | P2 `v` +8,6° |  |
| `teo` | P4 #29 (175,2°) `teodar` | začátek 1–3 z 5 | 175,2°–197,8° | 3 / 242,2° | `t` 11/3 | `dar` / `otodal` | `vo` `tchor` / – | `o r y t l s d y` -58,0° / `x s l` +95,5° | P2 `169v` -5,8° | jiný prstenec, -40,4°, -9 míst řady |
| `ly` | S (124,0°) `oparairdly` (2 míst) | konec 6–7 z 7 | 124,0°–156,0° | 3 / 195,7° | `l` 2/3 | – / – | `t` `l` `s` `d` `y` / – | – / – | P2 `v` +15,0° | jiný prstenec, -46,5°, -9 míst řady |

### `raiin`

| kus | odkud | část | úhel | ¼ / od čáry | řada | před / za | ven / dovnitř | značky před / za | zobáček | vztah k předchozímu |
|---|---|---|---|---|---|---|---|---|---|---|
| `r` | P1 #32 (162,7°) `r` (48 míst) | celá | 162,7°–164,2° | 3 / 219,2° | `k` 7/3 | `a` / `opaiin` | – / – | `a` -4,0° / `v r` +35,9° | P2 `v` -8,4° |  |
| `aiin` | P3 #28 (256,1°) `aiin` (7 míst) | celá | 256,1°–264,7° | 4 / 316,1° | `169v` 10/4 | `daiin` / `otal` | `p` `169v` `t` / `oteeody` | `172` -25,2° / `v` +33,6° | P2 `169v` +0,2° | jiný prstenec, +97,0°, +20 míst řady |

### `sheedy`

| kus | odkud | část | úhel | ¼ / od čáry | řada | před / za | ven / dovnitř | značky před / za | zobáček | vztah k předchozímu |
|---|---|---|---|---|---|---|---|---|---|---|
| `dee` | P1 #27 (123,0°) `dshdy` (14 míst) | začátek 1–3 z 6, položka čtena `deesdy` | 123,0°–130,3° | 2 / 182,4° | `e` 16/2 | `otey` / `dkals` | – / `e` `172` | `s y` -25,6° / `a r` +36,8° | P2 `v` +28,4° |  |
| `eedy` | P1 #27 (123,0°) `dshdy` (3 míst) | konec 3–6 z 6, položka čtena `dseedy` | 123,0°–130,3° | 2 / 182,4° | `e` 16/2 | `otey` / `dkals` | – / `e` `172` | `s y` -25,6° / `a r` +36,8° | P2 `v` +28,4° | stejná položka |

### `lkeol`

| kus | odkud | část | úhel | ¼ / od čáry | řada | před / za | ven / dovnitř | značky před / za | zobáček | vztah k předchozímu |
|---|---|---|---|---|---|---|---|---|---|---|
| `lk` | P3 #10 (32,1°) `lkeeol` (2 míst) | začátek 1–2 z 6 | 32,1°–45,9° | 1 / 94,7° | `172` 17/1 | `o` / `dkedar` | `e` `172` / `y` `l` `k` | `l o` -11,3° / `yf` +31,9° | P2 `v` +26,2° |  |
| `eol` | P3 #10 (32,1°) `lkeeol` | konec 4–6 z 6 | 32,1°–45,9° | 1 / 94,7° | `172` 17/1 | `o` / `dkedar` | `e` `172` / `y` `l` `k` | `l o` -11,3° / `yf` +31,9° | P2 `v` +26,2° | stejná položka |

### `qokol`

| kus | odkud | část | úhel | ¼ / od čáry | řada | před / za | ven / dovnitř | značky před / za | zobáček | vztah k předchozímu |
|---|---|---|---|---|---|---|---|---|---|---|
| `qok` | P1 #40 (222,3°) `qokar` | začátek 1–3 z 4 | 222,3°–231,4° | 4 / 282,6° | `d` 3/4 | `daram` / `okal` | – / `l` `d` `r` | `v r` -27,6° / `d o l` +25,4° | P2 `v` +8,6° |  |
| `ol` | S (196,0°) `olkeedal` (3 míst) | začátek 1–2 z 7 | 196,0°–226,0° | 3 / 266,7° | `e` 16/3 | – / – | `teodar` `otodal` / – | – / – | P1 `v` -14,7° | jiný prstenec, stejný paprsek, -15,9°, -4 míst řady |

### `dkar`

| kus | odkud | část | úhel | ¼ / od čáry | řada | před / za | ven / dovnitř | značky před / za | zobáček | vztah k předchozímu |
|---|---|---|---|---|---|---|---|---|---|---|
| `dk` | P1 #28 (133,3°) `dkals` (3 míst) | začátek 1–2 z 4 | 133,3°–141,9° | 3 / 193,3° | `o` 1/3 | `dshdy` / `oty` | – / `o` `l` | `s y` -36,6° / `a r` +25,8° | P2 `v` +17,4° |  |
| `ar` | P4 #19 (85,9°) `ar` (20 míst) | celá | 85,9°–93,3° | 2 / 145,3° | `169v` 10/2 | `171` / `o` | `aros` `s` / – | `d 170 e f s y l k x l r 171` -51,4° / `o r y t l s d y` +38,8° | P2 `169v` +0,7° | jiný prstenec, -48,0°, -8 míst řady |

### `lkeedy`

| kus | odkud | část | úhel | ¼ / od čáry | řada | před / za | ven / dovnitř | značky před / za | zobáček | vztah k předchozímu |
|---|---|---|---|---|---|---|---|---|---|---|
| `lk` | P3 #10 (32,1°) `lkeeol` (2 míst) | začátek 1–2 z 6 | 32,1°–45,9° | 1 / 94,7° | `172` 17/1 | `o` / `dkedar` | `e` `172` / `y` `l` `k` | `l o` -11,3° / `yf` +31,9° | P2 `v` +26,2° |  |
| `eedy` | P1 #27 (123,0°) `dshdy` (3 míst) | konec 3–6 z 6, položka čtena `dseedy` | 123,0°–130,3° | 2 / 182,4° | `e` 16/2 | `otey` / `dkals` | – / `e` `172` | `s y` -25,6° / `a r` +36,8° | P2 `v` +28,4° | jiný prstenec, +87,7°, +16 míst řady |

### `chety`

| kus | odkud | část | úhel | ¼ / od čáry | řada | před / za | ven / dovnitř | značky před / za | zobáček | vztah k předchozímu |
|---|---|---|---|---|---|---|---|---|---|---|
| `eeety` | P3 #18 (130,9°) `chety` | celá | 130,9°–141,6° | 3 / 192,0° | `o` 1/3 | `k` / `x` | `172` `o` `l` / `s` | `k` -10,0° / `x` +12,4° | P2 `v` +18,8° |  |

### `shekaly`

| kus | odkud | část | úhel | ¼ / od čáry | řada | před / za | ven / dovnitř | značky před / za | zobáček | vztah k předchozímu |
|---|---|---|---|---|---|---|---|---|---|---|
| `deeek` | P4 #31 (228,8°) `sheky` | začátek 1–5 z 6, položka čtena `deeeky` | 228,8°–243,8° | 4 / 292,1° | `v` 5/4 | `otodal` / `oteeody` | `dal` `172` `daiin` / – | `o r y t l s d y` -107,9° / `x s l` +45,6° | P2 `v` -0,8° |  |
| `aly` | S (255,0°) `otardaly` (2 míst) | konec 5–6 z 6 | 255,0°–306,0° | 4 / 336,2° | `170` 13/4 | – / – | `o` `v` `oteeody` `x` `s` `l` / – | – / – | P3 `v` +13,5° | jiný prstenec, +44,1°, +8 míst řady |

### `shckhar`

| kus | odkud | část | úhel | ¼ / od čáry | řada | před / za | ven / dovnitř | značky před / za | zobáček | vztah k předchozímu |
|---|---|---|---|---|---|---|---|---|---|---|
| `deee` | P1 #50 (289,0°) `sher` (3 míst) | začátek 1–4 z 5, položka čtena `deeer` | 289,0°–295,9° | 4 / 348,1° | `y` 15/4 | `k` / `saiin` | – / `y` `e` | `o k` -6,4° / – | P3 `v` +1,6° |  |
| `kear` | S (224,0°) `okear` | konec 2–4 z 4 | 224,0°–224,0° | 4 / 279,7° | `l` 2/4 | – / – | `otodal` / – | – / – | P2 `v` +11,5° | jiný prstenec, -68,4°, -13 míst řady |

### `otcheo`

| kus | odkud | část | úhel | ¼ / od čáry | řada | před / za | ven / dovnitř | značky před / za | zobáček | vztah k předchozímu |
|---|---|---|---|---|---|---|---|---|---|---|
| `ote` | P1 #26 (114,1°) `otey` (3 míst) | začátek 1–3 z 4 | 114,1°–119,9° | 2 / 172,7° | `171` 14/2 | `daiir` / `dshdy` | – / `171` `y` | `s y` -15,9° / `a r` +46,4° | P2 `169v` -26,7° |  |
| `eeo` | P3 #20 (154,3°) `deeodal` (6 míst) | uvnitř 2–4 z 6 | 154,3°–169,1° | 3 / 217,4° | `x` 6/3 | `x` / `vo` | `v` `x` `k` `m` / `dar` | `x` -13,1° / `vo` +14,6° | P2 `v` -6,7° | jiný prstenec, +44,7°, +9 míst řady |

### `otcheodaiin`

| kus | odkud | část | úhel | ¼ / od čáry | řada | před / za | ven / dovnitř | značky před / za | zobáček | vztah k předchozímu |
|---|---|---|---|---|---|---|---|---|---|---|
| `ote` | P1 #26 (114,1°) `otey` (3 míst) | začátek 1–3 z 4 | 114,1°–119,9° | 2 / 172,7° | `171` 14/2 | `daiir` / `dshdy` | – / `171` `y` | `s y` -15,9° / `a r` +46,4° | P2 `169v` -26,7° |  |
| `eeod` | P3 #7 (8,1°) `okeeod` (3 míst) | konec 3–6 z 6 | 8,1°–20,1° | 1 / 69,8° | `170` 13/1 | `d` / `l` | `r` `170` / `e` `f` | `o d` -11,4° / `l o` +13,6° | P2 `169v` -17,4° | jiný prstenec, -102,9°, -18 míst řady |
| `aiin` | P4 #6 (337,1°) `aiin` (7 míst) | celá | 337,1°–348,4° | 1 / 38,5° | `k` 7/1 | `m` / `d` | `ofchey` `shes` / – | `o v l r m` -27,5° / `d 170 e f s y l k x l r 171` +55,4° | P1 `vs` -8,3° | jiný prstenec, -31,4°, -6 míst řady |

### `chty`

| kus | odkud | část | úhel | ¼ / od čáry | řada | před / za | ven / dovnitř | značky před / za | zobáček | vztah k předchozímu |
|---|---|---|---|---|---|---|---|---|---|---|
| `eety` | P3 #18 (130,9°) `chety` | konec 2–5 z 5 | 130,9°–141,6° | 3 / 192,0° | `o` 1/3 | `k` / `x` | `172` `o` `l` / `s` | `k` -10,0° / `x` +12,4° | P2 `v` +18,8° |  |

### `ykees`

| kus | odkud | část | úhel | ¼ / od čáry | řada | před / za | ven / dovnitř | značky před / za | zobáček | vztah k předchozímu |
|---|---|---|---|---|---|---|---|---|---|---|
| `y` | P1 #24 (100,2°) `y` (46 míst) | celá | 100,2°–101,9° | 2 / 156,8° | `r` 12/2 | `s` / `daiir` | – / `r` | `s` -3,6° / `a r` +62,4° | P2 `169v` -10,8° |  |
| `kees` | P1 #6 (343,6°) `okees` | konec 2–5 z 5 | 343,6°–350,1° | 1 / 42,6° | `m` 8/1 | `ar` / `o` | – / `m` `f` | `vs ar` -7,3° / `o d` +7,8° | P2 `169v` +9,8° | o -18 položek, -114,2°, -21 míst řady |

### `ykeeschem`

| kus | odkud | část | úhel | ¼ / od čáry | řada | před / za | ven / dovnitř | značky před / za | zobáček | vztah k předchozímu |
|---|---|---|---|---|---|---|---|---|---|---|
| `y` | P1 #24 (100,2°) `y` (46 míst) | celá | 100,2°–101,9° | 2 / 156,8° | `r` 12/2 | `s` / `daiir` | – / `r` | `s` -3,6° / `a r` +62,4° | P2 `169v` -10,8° |  |
| `kees` | P1 #6 (343,6°) `okees` | konec 2–5 z 5 | 343,6°–350,1° | 1 / 42,6° | `m` 8/1 | `ar` / `o` | – / `m` `f` | `vs ar` -7,3° / `o d` +7,8° | P2 `169v` +9,8° | o -18 položek, -114,2°, -21 míst řady |
| `eee` | P3 #16 (102,4°) `chedaiin` (16 míst) | začátek 1–3 z 5 | 102,4°–120,0° | 2 / 166,9° | `171` 14/2 | `y` / `k` | `170` `171` `y` / `r` `y` `t` | `s y` -13,5° / `k` +15,1° | P2 `169v` -20,9° | jiný prstenec, +124,3°, +23 míst řady |
| `m` | P2 #25 (77,4°, řada 8/2) `m` (6 míst) | celá | 77,4°–81,5° | 2 / 135,2° | `m` 8/2 | `k` / `f` | `ddal` / `aros` | – / – | P2 `169v` +10,8° | jiný prstenec, -31,7°, -6 míst řady |

### `chem`

| kus | odkud | část | úhel | ¼ / od čáry | řada | před / za | ven / dovnitř | značky před / za | zobáček | vztah k předchozímu |
|---|---|---|---|---|---|---|---|---|---|---|
| `eee` | P3 #16 (102,4°) `chedaiin` (16 míst) | začátek 1–3 z 5 | 102,4°–120,0° | 2 / 166,9° | `171` 14/2 | `y` / `k` | `170` `171` `y` / `r` `y` `t` | `s y` -13,5° / `k` +15,1° | P2 `169v` -20,9° |  |
| `m` | P2 #25 (77,4°, řada 8/2) `m` (6 míst) | celá | 77,4°–81,5° | 2 / 135,2° | `m` 8/2 | `k` / `f` | `ddal` / `aros` | – / – | P2 `169v` +10,8° | jiný prstenec, -31,7°, -6 míst řady |

