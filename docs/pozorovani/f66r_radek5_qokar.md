# f66r řádek 5: celý řádek z paprsku `qokar` (27.–28. 10. 2026)

Pozorování z rozhovoru RemoteFoxe s controllerem a dvě měření k němu. Stav: **otevřené, k prověření** (TODO P0 „f66r ř. 5 a paprsek `qokar`“). Čtení f66r je RemoteFoxovo z papíru (`papir_prepis.txt`, `box.sources.f66r.blocks(by="paper")`), kolo `box.sources.wheel`, kanon `sh` = lavice s `d`/`s`/`r`/`y`.

## Řádek

```
y   qokeeody  qokeody  qokeody  qokar  sheky  qokeeody  okedy  kodary
```

`y` je znak u řádku (blok `qor`, první řádek bloku; slovo sloupce `qor` je samo na `q`). Šest slov z osmi začíná `q`. RemoteFox: „to, že ciphertext najednou napíše řádku plnou q, je fakt divný“.

## Odkud řádek bere kusy

Rozpis z `scripts/analysis/f66r/qline_moves.py` (gramatika „both, skip 2“; `r1.39` = prstenec 1, místo 39; úhly písmen kusu ze skenu):

| slovo | tahy a kusy |
|---|---|
| `qokeeody` | `qok` z r1.39 `qokar` [222,3–226,2°] → nit na r4.29 `otodal` → skok +2 na r4.31 `oteeody` → `eeody` [256,1–269,0°] |
| `qokeody` (2×) | totéž, z `oteeody` jen `eody` [257,2–269,0°] |
| `qokar` | celá položka r1.39 |
| `sheky` | z `qokar` nit na r4.30 `sheky` [228,8–243,8°], celá položka |
| `okedy` | `ok` z `qokar` + `ed`, `y` ze `sheky` |
| `kodary` | `k` ze `sheky`, `odar` z r4.28 `teodar` [182,2–197,8°], `y` z r1.34 `karody` |

Celý řádek žije v jedné výseči kola, zhruba 183–269°, na prstencích 1 a 4. `sheky` (r4, 228,8–243,8°) leží přesně napříč od `qokar` (r1, 222,3–231,45°), na téže čáře ze středu.

## Výseč, čtvrtiny a střed kola

- Výseč leží přes hranici čtvrtin 3 a 4 (čtvrtina 4 začíná na 219,85°): `karody` 183°, `okeey` 202° ve čtvrtině 3; `qokar`, `sheky`, `oteeody` ve čtvrtině 4. `qokar` je 2,5° za hranicí.
- Podle RemoteFoxova čtení středu ([analýza kola, přechodový graf](../../remotefox/remotefox_analyza_kola.md#prechodovy-graf-stredu), [ruce a pohledy](../../remotefox/remotefox_analyza_kola.md#ruce-a-pohledy-postav)) dávají pohledy postav řetěz 1 → 2 → 3 → 4 → 3, na konci smyčku 3 ↔ 4; oblouk mezi 3 a 4 je nápis `olkeedal`. Řádek 5 se drží právě této hranice.
- Paprsky nápisů ([čáry ze středu skrz nápisy](../../remotefox/remotefox_analyza_kola.md#cary-ze-stredu-skrz-napisy)): `ocfhor okear` (jediný nápis s lavicí, přechod 4 → 2) míří čárou ze středu na `qokar` (225,5°), osou slova na `okal` a `sheky` (236°). `aralarar` → `sh` (57°), `arkaldy` → `soeos` (327°), `okeely` → `dkals` / `oty`, `pchchy`.

## Opakování a spouštěč

- `qokeody qokeody`: dvakrát totéž slovo. Při kotvě `q` (každé q-slovo začíná od `qokar`) = dvakrát tatáž jednotka otevřeného textu, nebo (RemoteFox) při postupu z jednoho dvou tahů je výstupů kolem `qokar` málo a různá písmena se o slovo dělí. Celá kniha má 876 různých slov na `q` (ZL).
- Konec předchozího slova (ZL, celá kniha): po `-y` je další slovo na `q` ve 26,5 %, po `-d` 20 %, po ostatních 3–8 %. V řádku 5 vedou přechody po `-y` čtyřikrát ze šesti do `q`, po `-r` (`qokar` → `sheky`) ne.

## Co změřily agentky (28. 10.)

- **Gramatika tahů na 8 q-řádcích** (`scripts/analysis/f66r/qline_moves.py`, `data/results/2026-10-28_qline_moves/qline_moves_run.txt`): **slabé**. Zisk pravého `qokar` proti negativním textům z +1,9, proti přesunutému `qokar` z +1,6; síla na 8 řádcích jen 0,17. Kontrola prošla (plant 10/10, negativní 1/10). „Napříč = nit“ (týž úhel, jiný prstenec) je jediná osa nad negativy (z +3,2), pravítko nerozliší nic; 6 gramatik bez korekce na víc srovnání → kandidát na zúžení, ne nález. „`y` = skok na `qokar`“ na třech řádcích bez `q` se znakem `y` nesedí (start z `qokar` horší než volný).
- **Střed jako mapa skoků** (`scripts/analysis/kolo/jump_map.py`, `data/results/2026-10-28_jump_map/jump_map_run.txt`): předpověď „slova na `sh` se chovají jako slova na `q`“ **neplatí** v žádné ze tří měr (opakování, kusy u cíle 57°, spouštěč; `sh` má spouštěč opačný: nahoru po `-n`, `-r`, `-l`). Opakování q-slov za sebou je s nulou, která drží stránku a šev, jen ~1,2× (hrubých 3,8× bez stránky bylo skoro celé stránka). Kotvou zůstává `q` jako výběr kusu, ne posun stavu.

## Co čeká RemoteFox

> RemoteFox 28. 10.: „u jiných řádků to možná nevychází, protože jiný písmeno před řádkem otočí kolo jinak.“

Obě měření braly kolo tak, jak je nakreslené, bez otočení disků. Řádek 5 má znak `y` a sedí na kolo v nakresleném postavení. Pokud znak u řádku nastavuje otočení disků (vnitřní 3+4 proti vnějším), u jiných řádků leží `qokar` proti jiným položkám prstence 4 a „napříč“ dává jiné kusy. Test: pro každý řádek otočení disku podle znaku u řádku (osa: kolik míst a kterým směrem znak znamená) a týž rozpis „kde vezme“; předpověď je, že řádky s jiným znakem sednou až po svém otočení.

## Zobáček před úsekem

RemoteFox 28. 10.: „velmi podezřelé je, že před tím je zobáček r okeey daram qokar“. Prstenec 1: 35 `v` (zobáček, 195,5°), 36 `r` (198,5°), 37 `okeey` (202,3°), 38 `daram` (211,6°), hranice čtvrtin 3/4 (219,85°), 39 `qokar` (222,3°). Řádek 5 bere z úseku hned za třetím zobáčkem prvního prstence. Vlna 2 má osu `r1beak 195` (zobáček jako ukazatel a začátek; plant A1), zvlášť nevyhodnocená. Otázka: začínají i ostatní q-řádky od zobáčku (a od které značky za ním)?

RemoteFox dál: „možná nějak ten zobáček r tě dostane sem, a pak nějak vybereš začátek třetího slova?“ — za `v r` jsou slova `okeey` (1.), `daram` (2.), `qokar` (3.); začátek třetího slova je `q`. Hypotéza: `q` nevzniká opisem odkudkoli, ale instrukcí „zobáček + značka `r` → začátek třetího slova za nimi“; ověřit, jestli u ostatních zobáčků prvního prstence (`v` 308°, `vs` 332°) dává totéž pravidlo začátek, který se v knize chová podobně.
