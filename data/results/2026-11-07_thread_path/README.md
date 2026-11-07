# 2026-11-07 thread_path

```toml
jmeno = "thread_path"
datum = 2026-11-07
co = "Cesta niti: kolik po sobě jdoucích slov řádku složí jedna poloha kola (jeden úhel niti, jedno otočení vnitřního disku) a z kterých kusů; tvar „po vnějším prstenci k niti, skok dolů, po vnitřním od niti“ proti zrcadlu a ostatním dvoukusovým tvarům na všech slovech f66r a f58r"
otazka = "Složí jedna poloha kola (nit, řez 12|34) několik sousedních slov řádku f66r a f58r? Je slovo nahoře od začátku položky k niti a dole od niti do konce položky (jedna cesta, nit = místo, kde se přeskakuje prstenec)? Složí ten tvar víc slov stránky než zrcadlo (nahoře od niti, dole k niti)?"
mira = "žádná: pozorování. První výpis: běhy po sobě jdoucích slov, jejichž umístění (do 3 kusů, každé čtení kanonu) sdílejí jeden box úhel niti × psi disku, a řetěz s nejmenším počtem kusů. Druhý výpis: počet slov stránky, která složí dvoukusové umístění daného tvaru (pravidlo, zrcadlo, před+před, za+za), otočení disku volné na slovo a jedno otočení na odstavec (nejlepší pro každý tvar zvlášť)."
nula = "žádná (pozorování); zrcadlový tvar týmž kódem na všech slovech stránky stojí místo nuly tvaru; přeházené kolo chybí"
kontrola = "žádná; skládání kusů z kola testují testy box.wheel; compose čte ch = ee (staré čtení před T139)"
skript = "scripts/analysis/kolo/thread_path.py"
verdikt = "pozorování"
vysledek = "f66r, odstavec 1, řádek 4: první čtyři slova `qokeeody qokeody qokeody qokar` složí jedna poloha kola, nit 224,6 až 231,4°, vnitřní disk otočený o −32,7 až −24,6°; slovo = nahoře `qok` (`qokar` k niti) + dole `eeody` (`oteeody` od niti), `qokeody` totéž s glyfem pod nití nechaným nahoře (společný box 1,1°), `qokar` celá položka; šesté slovo `qokeeody` táž poloha, `sheky` (celá položka prstence 4) ji přeruší. Týž tvar u dvoukusových umístění `okedy`, `okeody`, `qokaldy`, `shedy`, `psheody`. Jako pravidlo stránky ne: při otočení volném na slovo pravidlo f66r 134 z 287 (0,467), f58r 122 z 373 (0,327), zrcadlo 125 (0,436) a 135 (0,362), ostatní dvoukusové tvary 0,17 až 0,30; při jednom otočení na odstavec pravidlo 62 (0,216) a 60 (0,161), zrcadlo 51 (0,178) a 62 (0,166), hluboko pod 0,90"
fakta = ["I290"]
soubory = ["thread_path_run.txt"]
data_v_gitu = true
vyplneno = "ručně (Fable, agentka kola 2, 7. 11. 2026)"
```

**Co je vidět.** RemoteFox 7. 11.: „žádná druhá nit, to je sračka na použití a zamotá se ti to. jsou to kroky“; „co ti způsobí že uřízneš jednou levou část a podruhé pravou?“. Na f66r, odstavec 1, řádek 4 jeho čtení (`qokeeody qokeody qokeody qokar sheky qokeeody okedy kodary`) složí první čtyři slova jedna poloha kola (řez 12|34, nit): nit 224,6 až 231,4° (znak řady `d` čtvrté čtvrtiny, 225 až 228°), vnitřní disk (prstence 3 + 4) otočený o −32,7 až −24,6° proti kresbě. Pod nití: prstenec 1 (pevný) `qokar`, nit prochází jeho `a`; prstenec 4 `oteeody`, nit prochází jeho prvním `e`; prstenec 3 začátek `aiin`. Slovo = nahoře od začátku položky k niti (`qok`) + dole od niti do konce položky (`eeody`) = `qokeeody`. `qokeody` = totéž, glyf pod nití (`e`) nechaný nahoře; společný box obou umístění je 1,1° (pětina kliku). `qokar` = celá položka. Jedna cesta: po vnějším prstenci k niti, skok dolů, po vnitřním prstenci od niti dál; nit je místo, kde se přeskakuje prstenec. Žvatlání (sousední slova o glyf jiná) v téhle poloze = glyf, kterým nit prochází, patří nahoru nebo dolů; žádná druhá nit, žádná změna znaku uprostřed. Páté slovo `sheky` je celá položka prstence 4 a chce jiné otočení (psi 228,8 až 243,8), šesté `qokeeody` je zase v téže poloze jako první čtyři.

Jediné `q` kola (`qokar`, 222,3 až 231,5°) leží nad místy `o l d r` čtvrté čtvrtiny; nit na nich dává slovo na `qo…`. Hypotéza k ověření: `qot-` ↔ nit na `l` (přes `o` z `qokar`, dole `ot…`), `qok-` ↔ `d` (přes `a`), `qoka-` ↔ `r`.

**Běhy slov z jedné polohy** (první výpis; nit = úhel niti, disk = otočení vnitřního disku proti kresbě; r1 až r4 = prstence, „před“ / „za“ = kus položky před nití / za nití, bez údaje = celá položka):

| řádek | slova | nit | disk | kusy |
|---|---|---|---|---|
| f58r 0/4 | `otar otar` | volná | psi 270,2 až 292,4 | střed `otardaly` před (`otar`), 2× |
| f58r 0/4 | `char ar al char ar ary` | 127,4 až 127,7° | −90,6 až −89,1° | `char` = r2 `e` + střed `okear` za (`ear`); `ar` = r3 `kedar` za; `al` = r4 `otodal` za; `ary` = r3 `kedar` za (`ar`) + r1 `dshdy` za (`y`) |
| f58r 0/4 | `ytalar` | 90,9 až 94,3° | −129,4 až −118,9° | r1 `yty` před (`yt`) + r4 `otodal` za (`al`) + r3 `kedar` za (`ar`) |
| f66r 0/4 | `qokeeody qokeody qokeody qokar` | 224,6 až 231,4° | −32,7 až −24,6° | r1 `qokar` před (`qok`) + r4 `oteeody` za (`eeody` / `eody`); `qokar` celá |
| f66r 0/4 | `sheky` | volná | psi 228,8 až 243,8 | r4 `sheky` celá |
| f66r 0/4 | `qokeeody` | 224,6 až 231,4° | −32,7 až −19,9° | r1 `qokar` před (`qok`) + r4 `oteeody` za (`eeody`) |
| f66r 0/4 | `okedy` | 346,4 až 348,2° | +79,6 až +88,4° | r1 `okees` před (`oke`) + r4 `oteeody` za (`dy`) |
| f66r 3/0 | `psheody` | 150,4 až 151,9° | −109,4 až −104,1° | r1 `pchchy` před (`pch`) + r2 `r` + r4 `oteeody` za (`eody`) |
| f66r 3/0 | `cfhol shofol` | 61,8 až 62,2° | −45,2 až −40,2° | r3 `chedaiin` před (`ch`) + r1 `ofol` za (`fol`); r3 `chedaiin` před (`ch`) + r2 `r` + r1 `ofol` celá |
| f66r 3/0 | `okeody` | 234,8 až 239,1° | −25,1 až −17,0° | r1 `okal` před (`ok`) + r4 `oteeody` za (`eody`) |
| f66r 3/0 | `qokaldy` | 224,2 až 226,2° | −96,0 až −90,8° | r1 `qokar` před (`qo`) + střed `arkaldy` za (`kaldy`) |
| f66r 3/0 | `ytarody` | 184,2 až 187,1° | +42,7 až +51,4° | r3 `chety` za (`y`) + r2 `t` + r1 `karody` za (`arody`) |
| f66r 3/0 | `shedy shedy` | 292,0 až 295,9° | +25,1 až +36,1° | r1 `sher` před (`she`) + r4 `oteeody` za (`dy`), 2× |
| f66r 3/0 | `dair` | 310,8 až 316,6° | volný | vně `dairal` před (`dair`) |

**Nula tvaru** (druhý výpis; všechna slova stránky v jeho čtení, dvoukusová umístění ze dvou různých prstenců, nit, řez 12|34; „otočení volné“ = disk se smí pro každé slovo otočit jinak, „jedno otočení“ = nejlepší jedno otočení na odstavec pro každý tvar zvlášť):

| stránka | tvar | otočení volné na slovo | jedno otočení na odstavec |
|---|---|---|---|
| f66r (287 slov, 5 odstavců) | pravidlo (nahoře k niti + dole od niti) | 134 (0,467) | 62 (0,216) |
| f66r | zrcadlo (nahoře od niti + dole k niti) | 125 (0,436) | 51 (0,178) |
| f66r | před + před | 87 (0,303) | 30 (0,105) |
| f66r | za + za | 78 (0,272) | 38 (0,132) |
| f58r (373 slov, 3 odstavce) | pravidlo | 122 (0,327) | 60 (0,161) |
| f58r | zrcadlo | 135 (0,362) | 62 (0,166) |
| f58r | před + před | 65 (0,174) | 23 (0,062) |
| f58r | za + za | 109 (0,292) | 46 (0,123) |

Jen pravidlem (zrcadlo nesloží) 44 slov f66r / 46 f58r, jen zrcadlem 35 / 59 (týmž kódem, mimo tenhle výpis). Výhradně slova na `q` jdou jen pravidlem, ale to je triviální: `q` stojí jen na začátku `qokar` na vnějším prstenci.

**Závěr.** Na jednom řádku f66r je cesta niti vidět; jako pravidlo celé stránky ne: zrcadlo složí stejně a pokrytí 0,16 až 0,22 při jednom otočení na odstavec je hluboko pod hranicí 0,90.

**Meze.** Bez nuly přeházeným kolem; zrcadlo týmž kódem stojí místo nuly tvaru. Compose čte `ch` jako `ee` (staré čtení před T139): `char`, `cfhol` a `shofol` ve výpisu jsou pod ním. První výpis ukazuje jen řetěz s nejmenším počtem kusů ve společném boxu, ne všechna umístění slova; `ary` (f58r) a `ytarody` (f66r) tam stojí jako za + za, ne jako pravidlo. Tři řádky, slova zapsaná ve skriptu z jeho čtení (f58r 0/4, f66r 0/4, f66r 3/0): f66r 3/0 celý, f66r 0/4 bez posledního slova `kodary`, f58r 0/4 jen prostředek řádku (bez `qor dchairam` na začátku a `cham` na konci). Řetěz se po 400 kandidátech ořezává.

**Soubory.** `thread_path_run.txt` (oba výpisy). Skript `scripts/analysis/kolo/thread_path.py`.
