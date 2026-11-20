# 2026-11-19 word_marks

```toml
jmeno = "word_marks"
datum = 2026-11-19
co = "Značky slova: úvodní `q`, `ch` / `sh` kdekoli a koncové `dy` vyndané ze slova; je zbytek častěji jeden kus kola, říkají značky něco o prstenci nebo čtvrtině, jak vypadá vysoké místo slova (`k t p f ch sh`) a jdou začátek a konec slova po položkách kola?"
otazka = "RemoteFox 19. 11. 2026 (chat agentky kola): „okay, pokracuj, pak to zkus nejak vyuzit ohledne pouziti kola“; 20. 11. 2026 před 00:26: „ok, dal s tim“"
mira = "`out`: podíl slov, jejichž zbytek po vyndání tří značek (začátek / znak kdekoli / koncovka) je jeden běh jedné položky (nebo celá položka), pořadí mezi všemi 1 716 trojicemi, které vyndají podobně znaků (±0,03). `use`: vzájemná informace značky s prstencem a čtvrtinou položky, ve které zbytek slova stojí, a se „stejným prstencem / čtvrtinou jako slovo před“. `high`: `k t p f ch sh` sloučené do jednoho znaku X v textu i na kole, podíl slov jako jeden běh; rámy položek s X a co text do X dává. `start_end`: začátek slova (po vysoké místo včetně, `q` stranou) jako začátek položky a konec jako konec položky; stejná položka, sousedé po prstenci (k = 1, 2), položka pod položkou při 68 pootočeních; totéž přes mezeru."
nula = "`out`: ostatní trojice značek, které vyndají podobně znaků; `use`: prstence a čtvrtiny rozdané mezi položky (1 000); `high`: šest jiných znaků sloučených stejně (400 losů z 18 znaků); `start_end`: otáčený prstenec s položkami v novém pořadí (120 pořadí pro chůzi, 40 pro položku pod položkou)."
kontrola = "Bez zasazeného textu: „ano“ i „ne“ jsou slabé."
skript = "scripts/analysis/kolo/word_marks.py out | use | high | start_end"
commit = "viz git log"
verdikt = "slabé ano pro `q`, `ch` a `dy` jako značky mimo kus kola (zbytek slova je jedním kusem dvakrát častěji, mezi trojicemi 3. z 397, 90. z 791, 1. z 259); značky prstenec ani čtvrtinu neříkají (ne); vysoké místo má čtyři hlavní začátky `ok`, `ot`, `ch`, `sh` a rámy jsou položky kola, sloučení šestice jen mírně nad náhodné šestice; začátek a konec slova po položkách kola ne, prstenec 4 přes mezeru je táž věc jako I327 / I328"
vysledek = "Slov jako jeden běh jedné položky: bez značek 0,20 / 0,27 / 0,21, s `q`, `ch`, `dy` ven 0,39 / 0,39 / 0,45 (čtyři stránky / A / B), se všemi čtyřmi (`q`, `ch`, `sh`, `dy`) 0,45 / 0,46 / 0,50. Značka proti prstenci a čtvrtině: nic nad rozdané (zbytek umístit jde u 0,14 až 0,16 slov). Šestice `k t p f ch sh` sloučená: 0,32 / 0,44 / 0,34 (s `q`, `dy` ven 0,47 / 0,50 / 0,57) proti jiným šesticím 0,27 / 0,35 / 0,29 (stejně dobrých 5 až 49 ze 400). Začátek + konec uvnitř slova nejlíp 1 až 3 ze 40."
fakta = ["I354", "I355", "I356", "I357"]
soubory = ["out_run.txt", "use_run.txt", "high_run.txt", "start_end_run.txt"]
data_v_gitu = true
vyplneno = "ručně (zápis, 20. 11. 2026)"
```

## Proč

Po rozsekání na kusy (`2026-11-19_joint_pieces`) je první kus slova nejčastěji jeden znak (`ch`, `sh`, `q`, `o`, `y`) a poslední krátký konec (`dy`, `y`, `ol`). Když takové znaky stojí mimo kus kola, jsou to značky: písař je přidá ke kusu, nebo je opíše odjinud. Pak se ptám, co značky o kole říkají. Text: jeho čtyři stránky (f66r, f58r, f49v, f85r1 v jeho čtení), zbytek rukopisu v přepisu ZL po jazycích A a B; lavice čtená jako holý vysoký znak.

## Co vyšlo

**Výsledek:** `q`, `ch` a `dy` se chovají jako značky mimo kus kola (slabé ano, bez zasazeného textu); prstenec ani čtvrtinu neříkají; začátek slova má čtyři hlavní hodnoty, které jsou rámy položek kola; začátek a konec slova po položkách kola nejdou.

### Značky ven (`out_run.txt`)

| | čtyři stránky | jazyk A | jazyk B |
|---|---|---|---|
| slov | 1 137 | 11 337 | 23 188 |
| jeden běh jedné položky, nic nevyndáno | 0,202 | 0,265 | 0,212 |
| `q` / `ch` / `dy` ven | 0,389 | 0,390 | 0,450 |
| pořadí mezi trojicemi, které vyndají podobně znaků | 3. z 397 | 90. z 791 | 1. z 259 |
| jen `q` | 0,219 | 0,282 | 0,251 |
| jen `ch` | 0,282 | 0,363 | 0,278 |
| jen `dy` | 0,249 | 0,269 | 0,296 |
| `q` / `sh` / `dy` | 0,347 | 0,351 | 0,420 |

Trojice jsou všechny kombinace 11 začátků × 12 znaků kdekoli × 13 koncovek. Počítáno na vyndaný znak je všude nejúčinnější vyndat `ch` na začátku a `sh` kdekoli (podíl slov jako jeden běh přibude o 1,66 / 1,87 / 1,72 na každý vyndaný znak). Se všemi čtyřmi značkami (`q`, `ch`, `sh`, `dy`) je jeden běh 0,454 / 0,456 / 0,502 slov (`use_run.txt`). V jazyce A trojice `q` / `ch` / `dy` mezi stejně těžkými nevyčnívá (90. z 791).

### Značky proti prstenci a čtvrtině (`use_run.txt`)

Se značkami venku stojí zbytek slova (2 a víc znaků) v jediné položce prstence 1, 3 nebo 4 u 159 slov čtyř stránek (0,14), 1 767 v A (0,16), 3 664 v B (0,16); ta slova dostanou prstenec a čtvrtinu. Žádná značka neříká prstenec ani čtvrtinu slova víc než prstence a čtvrtiny rozdané mezi položky (1 000 rozdání), ani to, jestli je slovo ze stejného prstence nebo čtvrtiny jako slovo před: ze 48 políček jediné na hranici 1 % (B, `dy` a „stejný prstenec jako slovo před“, 10 z 1 000; A totéž 17 z 1 000). `dy` k prstenci 4 a `q` k prstenci 1 je kruh přes slovník: koncové znaky leží na prstenci 4, `qokar` na prstenci 1.

`ch` / `sh` stojí před zbytkem slova nebo uvnitř hned za vysokým znakem, po zbytku skoro nikdy: `ch` 207 / 126 / 24 (před / uvnitř / za, čtyři stránky), A 2 161 / 1 537 / 20, B 3 402 / 2 299 / 339; uvnitř nejčastěji po `t` a `k` (A `t·ch` 134, `k·ch` 70; B `k·ch` 88, `t·ch` 58).

### Vysoké místo (`high_run.txt`)

`k t p f ch sh` sloučené do jednoho znaku X v textu i na kole:

| | čtyři stránky | jazyk A | jazyk B |
|---|---|---|---|
| jeden běh, slova jak jsou | 0,324 (jiné šestice 0,267; 30 ze 400 stejně) | 0,440 (0,352; 27) | 0,337 (0,289; 49) |
| totéž s `q` a `dy` venku | 0,474 (0,376; 12) | 0,503 (0,400; 25) | 0,570 (0,463; 5) |

Sloučení šestice je mírně nad náhodné šestice, ne ostře. Co je nové, jsou rámy: položka kola s X a co text do X dává (B):

| rám | slov | co stojí v X |
|---|---|---|
| `Xe` | 1 035 | `ch` 493, `sh` 430, `t` 52, `k` 52, `p` 8 |
| `oXe` | 638 | `k` 393, `t` 231, `ch` 10, `sh` 3 |
| `oXaiin` | 601 | `k` 411, `t` 175, `p` 12, `ch` 1 |
| `oXee` | 579 | `k` 411, `t` 165, `sh` 2, `ch` 1 |
| `oXeey` | 519 | `k` 389, `t` 126, `ch` 3 |
| `Xey` | 478 | `ch` 247, `sh` 201, `t` 18, `k` 8 |

A: `Xol` 551 (`ch` 284, `sh` 121, `t` 72, `k` 53), `oXy` 192 (`k` 95, `t` 81, `ch` 5), `oXol` 175 (`k` 98, `t` 68, `ch` 5). Po `o` stojí v X jen `k` nebo `t`, bez `o` skoro jen `ch` nebo `sh`: začátek slova má čtyři hlavní hodnoty `ok`, `ot`, `ch`, `sh`. Doplňkovost `o` + vysoký znak proti `ch`/`sh` byla vidět už 17. 11.; nové je, že rámy jsou položky kola. Čtení textu jako symbolů (přední kus, konec) čtenáři se stavem padlo (I341); tohle je jen napojení na položky.

### Začátek + konec na kole (`start_end_run.txt`)

Slovo s vysokým místem v prvních třech znacích (čtyři stránky 825 z 1 137, A 7 995 z 11 337, B 16 949 z 23 188); začátek hledaný jako začátek položky a konec jako konec položky jde u 309 / 3 572 / 6 527 slov.

- **Uvnitř slova:** začátek a konec z téže položky 0,16 / 0,13 / 0,24; sousedé po prstenci ani položka pod položkou při pootočení o celé znaky řady nic nad jiné pořadí položek; nejlíp 1 až 3 ze 40, pokaždé jiná dvojice prstenců (čtyři stránky `3 > 1` 1 ze 40, A `4 > 1` 3, B `1 > 4` a `4 > 1` 2).
- **Přes mezeru** (konec slova → začátek dalšího): jediné, co se opakuje ve všech třech textech, je prstenec 4. Začátek dalšího slova na prstenci 4 pod koncem na prstenci 3 nebo 1: čtyři stránky 0 ze 40 v nakreslené poloze, A 0 ze 40 při čtyřech polohách, B 2 ze 40; sousedé po prstenci 4 o +1 a +2 na čtyřech stránkách 19 a 17 proti 4. To je táž věc jako I327 / I328 (hranice položek prstence 4 jako šev), která po kontrole proti četnostem jednotlivých znaků jako vazba neplatí; prstenec 4 jsou skoro samé jednotlivé znaky. Jako nález se to nebere.

**Meze:** bez zasazeného textu; značky jsou vybrané po pohledu na rozsekání (`q`, `ch`, `dy`), pořadí mezi trojicemi to jen zčásti vyrovná; rámy jsou popis bez nuly; „umístit“ jde jen slovo, jehož zbytek stojí v jediné položce, tedy desetina až šestina slov.

**Soubory:** `out_run.txt` (značky ven, všechny trojice), `use_run.txt` (značky proti prstenci a čtvrtině, místo `ch`/`sh`), `high_run.txt` (vysoké místo, rámy, co zůstane), `start_end_run.txt` (začátek + konec po položkách).

Sondy proběhly 19. 11. a v noci na 20. 11. mimo repo (`marks_out.py`, `marks_use.py`, `high_slot.py`, `start_end.py`); skript v repu dává tatáž čísla, výpisy jsou shodné do znaku. Výpis sondy `start_end` měl na začátku omylem i výpis `pieces_items` (modul se při importu pouštěl celý); v repu je jen `start_end`.

**Příkazy** (z `data/`):

```
PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../scripts/analysis/kolo/word_marks.py out
PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../scripts/analysis/kolo/word_marks.py use
PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../scripts/analysis/kolo/word_marks.py high
PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../scripts/analysis/kolo/word_marks.py start_end
```
