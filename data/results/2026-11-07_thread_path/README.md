# 2026-11-07 thread_path

```toml
jmeno = "thread_path"
datum = 2026-11-07
co = "Cesta niti: kolik po sobě jdoucích slov řádku složí jedna poloha kola (jeden úhel niti, jedno otočení vnitřního disku) a z kterých kusů; tvar „po vnějším prstenci k niti, skok dolů, po vnitřním od niti“ proti zrcadlu a ostatním dvoukusovým tvarům na všech slovech f66r a f58r"
otazka = "Složí jedna poloha kola (nit, řez 12|34) několik sousedních slov řádku f66r a f58r? Je slovo nahoře od začátku položky k niti a dole od niti do konce položky (jedna cesta, nit = místo, kde se přeskakuje prstenec)? Složí ten tvar víc slov stránky než zrcadlo (nahoře od niti, dole k niti)?"
mira = "žádná: pozorování. První výpis: běhy po sobě jdoucích slov, jejichž umístění (do 3 kusů, každé čtení kanonu) sdílejí jeden box úhel niti × psi disku, a řetěz s nejmenším počtem kusů. Druhý výpis: počet slov stránky, která složí dvoukusové umístění daného tvaru (pravidlo, zrcadlo, před+před, za+za), otočení disku volné na slovo a jedno otočení na odstavec (nejlepší pro každý tvar zvlášť)."
nula = "žádná (pozorování); zrcadlový tvar týmž kódem na všech slovech stránky stojí místo nuly tvaru; přeházené kolo chybí"
kontrola = "žádná; skládání kusů z kola testují testy box.wheel; ch a sh znaky kola (WheelSigns), lavice v kanonu"
skript = "scripts/analysis/kolo/thread_path.py"
verdikt = "pozorování"
vysledek = "f66r, odstavec 1, řádek 4: první čtyři slova `qokeeody qokeody qokeody qokar` složí jedna poloha kola, nit 224,6 až 231,4°, vnitřní disk otočený o −32,7 až −24,6°; slovo = nahoře `qok` (`qokar` k niti) + dole `eeody` (`oteeody` od niti), `qokeody` totéž s glyfem pod nití nechaným nahoře (společný box 1,1°), `qokar` celá položka; šesté slovo `qokeeody` táž poloha, `sheky` (celá položka prstence 4) ji přeruší. Týž tvar u dvoukusových umístění `okedy`, `okeody`, `qokaldy`, `shedy`; `psheody` do tří kusů nesloží. Jako pravidlo stránky ne: při otočení volném na slovo pravidlo f66r 126 z 287 (0,439), f58r 113 z 373 (0,303), zrcadlo 112 (0,390) a 130 (0,349), ostatní dvoukusové tvary 0,15 až 0,26; při jednom otočení na odstavec pravidlo 57 (0,199) a 54 (0,145), zrcadlo 45 (0,157) a 58 (0,155), hluboko pod 0,90; `ch` a `sh` jako znaky kola"
fakta = ["I290"]
soubory = ["thread_path_run.txt"]
data_v_gitu = true
vyplneno = "ručně (Fable, agentka kola 2, 7. 11. 2026); přepočítáno 7. 11. s ch, sh jako znaky kola"
```

**Co je vidět.** RemoteFox 7. 11.: „žádná druhá nit, to je sračka na použití a zamotá se ti to. jsou to kroky“; „co ti způsobí že uřízneš jednou levou část a podruhé pravou?“. Na f66r, odstavec 1, řádek 4 jeho čtení (`qokeeody qokeody qokeody qokar sheky qokeeody okedy kodary`) složí první čtyři slova jedna poloha kola (řez 12|34, nit): nit 224,6 až 231,4° (znak řady `d` čtvrté čtvrtiny, 225 až 228°), vnitřní disk (prstence 3 + 4) otočený o −32,7 až −24,6° proti kresbě. Pod nití: prstenec 1 (pevný) `qokar`, nit prochází jeho `a`; prstenec 4 `oteeody`, nit prochází jeho prvním `e`; prstenec 3 začátek `aiin`. Slovo = nahoře od začátku položky k niti (`qok`) + dole od niti do konce položky (`eeody`) = `qokeeody`. `qokeody` = totéž, glyf pod nití (`e`) nechaný nahoře; společný box obou umístění je 1,1° (pětina kliku). `qokar` = celá položka. Jedna cesta: po vnějším prstenci k niti, skok dolů, po vnitřním prstenci od niti dál; nit je místo, kde se přeskakuje prstenec. Žvatlání (sousední slova o glyf jiná) v téhle poloze = glyf, kterým nit prochází, patří nahoru nebo dolů; žádná druhá nit, žádná změna znaku uprostřed. Páté slovo `sheky` je celá položka prstence 4 a chce jiné otočení (psi 228,8 až 243,8), šesté `qokeeody` je zase v téže poloze jako první čtyři.

Jediné `q` kola (`qokar`, 222,3 až 231,5°) leží nad místy `o l d r` čtvrté čtvrtiny; nit na nich dává slovo na `qo…`. Hypotéza k ověření: `qot-` ↔ nit na `l` (přes `o` z `qokar`, dole `ot…`), `qok-` ↔ `d` (přes `a`), `qoka-` ↔ `r`.

**Běhy slov z jedné polohy** (první výpis; nit = úhel niti, disk = otočení vnitřního disku proti kresbě; r1 až r4 = prstence, „před“ / „za“ = kus položky před nití / za nití, bez údaje = celá položka):

| řádek | slova | nit | disk | kusy |
|---|---|---|---|---|
| f58r 0/4 | `otar otar` | volná | psi 270,2 až 292,4 | střed `otardaly` před (`otar`), 2× |
| f58r 0/4 | `char ar` | 338,0 až 341,1° | +230,9 až +238,7° | `char` = r3 `chedaiin` před (`ch`) + r1 `ar` celá; `ar` = r1 `ar` celá |
| f58r 0/4 | `al` | 176,6 až 180,7° | volný | r1 `dal` za (`al`) |
| f58r 0/4 | `char ar` | 338,0 až 341,1° | +230,9 až +238,7° | jako slova 3 a 4 |
| f58r 0/4 | `ary ytalar` | 338,0 až 341,1° | +69,0 až +73,4° | `ary` = r1 `ar` celá + r4 `oteeody` za (`y`); `ytalar` = r4 `oteeody` za (`y`) + r3 `otal` za (`tal`) + r1 `ar` celá |
| f66r 0/4 | `qokeeody qokeody qokeody qokar` | 224,6 až 231,4° | −32,7 až −24,6° | r1 `qokar` před (`qok`) + r4 `oteeody` za (`eeody` / `eody`); `qokar` celá |
| f66r 0/4 | `sheky` | volná | psi 228,8 až 243,8 | r4 `sheky` celá |
| f66r 0/4 | `qokeeody` | 224,6 až 231,4° | −32,7 až −19,9° | r1 `qokar` před (`qok`) + r4 `oteeody` za (`eeody`) |
| f66r 0/4 | `okedy` | 346,4 až 348,2° | +79,6 až +88,4° | r1 `okees` před (`oke`) + r4 `oteeody` za (`dy`) |
| f66r 3/0 | `psheody` | – | – | do tří kusů žádné umístění (přeskočeno) |
| f66r 3/0 | `cfhol` | 37,0 až 40,1° | −2,0 až +4,9° | r1 `f` + r3 `lkeeol` za (`eeol`) |
| f66r 3/0 | `shofol` | 61,8 až 67,2° | −141,6 až −131,7° | r3 `sh` celá + r1 `ofol` celá |
| f66r 3/0 | `okeody` | 234,8 až 239,1° | −25,1 až −17,0° | r1 `okal` před (`ok`) + r4 `oteeody` za (`eody`) |
| f66r 3/0 | `qokaldy` | 224,2 až 226,2° | −96,0 až −90,8° | r1 `qokar` před (`qo`) + střed `arkaldy` za (`kaldy`) |
| f66r 3/0 | `ytarody` | 184,2 až 187,1° | +42,7 až +51,4° | r3 `chety` za (`y`) + r2 `t` + r1 `karody` za (`arody`) |
| f66r 3/0 | `shedy shedy dair` | 313,7 až 316,6° | −39,4 až −36,3° | `shedy` = r3 `shes` před (`she`) + r4 `d` + r1 `saly` za (`y`), 2×; `dair` = vně `dairal` před (`dair`) |

**Nula tvaru** (druhý výpis; všechna slova stránky v jeho čtení, dvoukusová umístění ze dvou různých prstenců, nit, řez 12|34; „otočení volné“ = disk se smí pro každé slovo otočit jinak, „jedno otočení“ = nejlepší jedno otočení na odstavec pro každý tvar zvlášť):

| stránka | tvar | otočení volné na slovo | jedno otočení na odstavec |
|---|---|---|---|
| f66r (287 slov, 5 odstavců) | pravidlo (nahoře k niti + dole od niti) | 126 (0,439) | 57 (0,199) |
| f66r | zrcadlo (nahoře od niti + dole k niti) | 112 (0,390) | 45 (0,157) |
| f66r | před + před | 75 (0,261) | 27 (0,094) |
| f66r | za + za | 53 (0,185) | 24 (0,084) |
| f58r (373 slov, 3 odstavce) | pravidlo | 113 (0,303) | 54 (0,145) |
| f58r | zrcadlo | 130 (0,349) | 58 (0,155) |
| f58r | před + před | 56 (0,150) | 19 (0,051) |
| f58r | za + za | 86 (0,231) | 38 (0,102) |

Jen pravidlem (zrcadlo nesloží) 47 slov f66r / 42 f58r, jen zrcadlem 33 / 59 (týmž kódem, mimo tenhle výpis). Slova na `q` jdou všechna jen pravidlem (24 ze 47 na f66r, 16 ze 42 na f58r), ale to je triviální: `q` stojí jen na začátku `qokar` na vnějším prstenci.

**Závěr.** Na jednom řádku f66r je cesta niti vidět, s `ch` a `sh` jako znaky kola beze změny (první čtyři slova a šesté v téže poloze, týmiž kusy); jako pravidlo celé stránky ne: zrcadlo pořád skládá stejně jako pravidlo, na f66r o málo méně (0,390 proti 0,439 při otočení volném na slovo, 0,157 proti 0,199 při jednom otočení na odstavec), na f58r o málo víc (0,349 proti 0,303, 0,155 proti 0,145), a pokrytí 0,145 až 0,199 při jednom otočení na odstavec je hluboko pod hranicí 0,90. Proti čtení `ch` = `ee` klesla všechna pokrytí o 0,01 až 0,09 (nejvíc za + za), pořadí pravidla a zrcadla na obou stránkách zůstalo.

**Meze.** Bez nuly přeházeným kolem; zrcadlo týmž kódem stojí místo nuly tvaru. `ch` a `sh` jsou znaky kola na obou stranách, v položkách i ve slovech, nikdy `ee` ani lavice (abeceda WheelSigns ve skriptu, RemoteFox 1. 11. a 7. 11.), lavice s vysokým znakem zůstávají v kanonu (`tee` / `ete` / `eet`). První výpis ukazuje jen řetěz s nejmenším počtem kusů ve společném boxu, ne všechna umístění slova; `ary` (f58r) tam stojí jako celá položka + za, `ytarody` (f66r) jako za + za, `shedy` (f66r 3/0) třemi kusy kvůli společné poloze s `dair`, přestože dvoukusové umístění tvaru pravidla má (`she` z `sher` + `dy` z `oteeody`). Tři řádky, slova zapsaná ve skriptu z jeho čtení (f58r 0/4, f66r 0/4, f66r 3/0): f66r 3/0 celý, f66r 0/4 bez posledního slova `kodary`, f58r 0/4 jen prostředek řádku (bez `qor dchairam` na začátku a `cham` na konci). Řetěz se po 400 kandidátech ořezává.

**Soubory.** `thread_path_run.txt` (oba výpisy). Skript `scripts/analysis/kolo/thread_path.py`.
