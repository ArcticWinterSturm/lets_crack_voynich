# Lamač: co máme a co vyšlo (archiv)

> Doslovné znění stránky `remotefox/remotefox_bruteforcer.md` do 15. 10. 2026. Současný stav je na [nové stránce](../../remotefox/remotefox_bruteforcer.md).

Stav k 13. 10. 2026 večer. Lamač je sada programů, které zkoušejí rodinu po rodině, jestli je text knihy jazyk zapsaný nějakým postupem; každý postup se měří proti nule (co dá stejná volnost bez struktury) a prověřuje kontrolou (jazyk zašifrovaný tím postupem, který lamač musí najít naslepo). Dohody a plán jsou na stránce [Lamač: design a dohody](../../remotefox/lamac_design.md), pojmy ve slovníčku na stránce [Šifra: co o ní odhadujeme](../../remotefox/remotefox_sifra_zjisteni.md).

## Jak to číst

Přehled všech úloh na všech strojích:

```
watch -n 30 ~/voynich_venv/bin/python3 scripts/lamac_prehled.py
```

Jedna řádka na variantu × jazyk. **Jazykovost** v procentech: 0 % = text bez struktury, 100 % = skutečný text jazyka. **Bez kola** (jen u kolových rodin) = totéž pro jeden volný klíč bez kola; vychází kolem 97 %, protože volný klíč znak → písmena si četnosti vždycky napasuje, a proto se u rukopisu nikdy nečtou bity samy, ale rozdíly. Kolo, které čte hůř než žádné kolo, je vyřízené bez ohledu na zisk nad nulou. **Zisk** = o kolik procentních bodů je hledaný postup lepší než nula. **Slovník** = kolik rozluštěného textu pokryjí skutečná slova od pěti písmen. **Klíč vrácen** = kolik písmen zkušebního textu se v kontrole vrátilo správně. **Šance** 0 až 100 = jedno číslo za celý řádek: jak moc se rukopis chová jako kontrola. 100 = zisk rukopisu nad nulou je stejný, jako dala tahle šifra zasazená do skutečného jazyka; 0 = žádný zisk, nebo kolo čte hůř než žádné kolo; pomlčka = ještě se počítá, nebo kontrola neprošla (pak číslo nemá smysl). Nad 50 stojí za pohled, pod 20 je vyřízeno. Dvě věty na konci: **KONTROLA prošla / neprošla** (jestli by lamač tuhle šifru vůbec našel; o Voynichu nic neříká) a **VOYNICH: …** (co to říká o rukopisu). Hotová úloha zůstane v přehledu, dokud ji nepřečtu a nezapíšu; pak zmizí (`--put-aside`). Bity jen na `--table --bits`.

Kolik rodin: řádově dvacet. Miliony konkrétních klíčů prohledá lamač uvnitř každé; rodina je jeden postup.

## Rodiny a jejich stav

| rodina | postup | stav |
|---|---|---|
| znak → písmena, klíč podle stavu slova (`lamac.py`) | třída slova (kde na kole leží) × půlka nebo čtvrtina řádku × poslední znak slova před; 64 nebo 144 tabulek, políčko 0 až 3 písmena | **ne** (I115) |
| totéž, klíč na stránku | 12 celých stránek, tabulka na stránku | **ne** (I115) |
| totéž, homofony (až 6 znaků na písmeno) | | kontrola neprošla, **neříká nic** |
| totéž, klíč na část slova (začátek, jádro, koncovka; 248 tabulek) | | **ne** (I117): nad nulou třída × část slova −0,02 až +0,03 |
| totéž, klíč úplně jiný v každém stavu (bez ceny za odchylku) | | **ne** (I116, I117): ofr +0,01, mhg +0,01 nad třídní nulou |
| primitivní pravidla z párů značek (`wheel_pair_rules.py`) | `o d` = `o` → `d` v začátku a jádru, ±6 políček | **ne** (I114) |
| kolo jako tabulka pravidel po úhlu (`wheel_table_rules.py`) | položka prstence ↔ místa řady nad ní, osm hypotéz (prstenec 3, 1, 4, dohromady, střídavě), oba směry | **ne** (I116): −0,07 až +0,09 proti zpřeházené tabulce, v šumu |
| kolo řada → řada (`lamac_kolo.py`) | místo řady → místo řady posunem nebo naproti, otočení per stav nebo per řádek, krok po znacích 0 / 1 / hledaný, dvanácté místo `r` nebo `s`; jeden volný klíč míst → písmena | kontrola vrací všechna otočení (zisk +0,54; dvanácté místo `s` +0,40); rukopis **běží** na VPS, Pi; per řádek s volným otočením kontrolu nevrací (3 až 13 %), nahrazeno posunem stránky + pořadím řádku na staging |
| kolo řada → kolo 4 → slovo podle části slova (`lamac_slozeny.py`) | řetěz RemoteFox | **padá počítáním** (viz níž); neběží |
| slovo = písmeno (`lamac_slovo.py`) | typ slova → jedno písmeno, tisíce typů na písmeno, nula = slova zpřeházená | **ne** (I117): latin +0,05, ofr +0,03 |
| hrubá síla přes postupy na kole (`wheel_programs.py`, `lamac_hruba.py`) | písmeno na kruhu 1 až 4, až dva tahy, opis kusu, případně dvě cesty; 111 859 tabulek | **ne** (I120): 0 z 3 909 programů čte líp než bez kola; dvojice s malým krytím běží dál |
| stroj podle [stránky teorie](../../remotefox/remotefox_teorie.md#latinka-na-rade-postup-sifrovani) (`lamac_teorie.py`) | kus slova → položka prstence 3 (nebo 1) → slot kola 4 pod ní napevno → místo řady nad ním při otočení řádku nebo stránky → písmeno podle čísla místa (nebo podle položky kola 4), jeden klíč; obcházení čtvrtin jen v kontrole (po znaku / po slově / po pohledech postav) | **ne** (I120) na 6 stránkách: kde kontrola prošla, čte kolo o 1,4 a 0,9 bitu hůř než bez kola |
| postup RemoteFox (b) (`lamac_prstenec3.py`) | kus slova → položka prstence 3 (nebo 1, nebo obou) → znak kola 4 pod ní při otočení řádku → písmeno jedním klíčem | počítáním: 15 ze 17 znaků řady má dvojníka, 10 až 17 výstupů na natočení; kusy prstence 3 skládají slova knihy ve 43,5 %, půlky dvaceti náhodných slov knihy 27 až 74 % (nejsou zvláštní); **běží** na staging |

## Co vyšlo (I115)

Lamač s klíčem podle stavu, 250 řádků rukou 2 a 3, milion tahů, nula třikrát:

| varianta | nad volnou nulou | nad nulou držící třídu | kontrola: písmen správně |
|---|---|---|---|
| 64 stavů (ofr / latin / mhg) | +0,14 / +0,16 / +0,19 | −0,03 / +0,03 / +0,07 | 49 / 34 / 20 % |
| 144 stavů | +0,20 / +0,14 / +0,19 | +0,06 / +0,06 / +0,05 | 28 / 24 / 18 % |
| 144 stavů, nula uvnitř třídy × půlky (ofr) | | +0,01 | |
| stav = stránka, 12 stránek | +0,05 / +0,02 / +0,02 | | 59 / 43 / 35 % |
| homofony | +0,12 / +0,10 / +0,13 | | 20 / 23 / 9 % (neprošla) |
| další jazyky, 64 stavů (enhg / me / occitan / italianmed / castilian) | +0,17 / +0,13 / +0,09 / +0,10 / +0,09 | | 38 / 34 / 24 / 56 / 12 % |
| místo ve slově (ofr / latin / frm / oldczech) | +0,28 / +0,33 / +0,32 / +0,30 | −0,02 / +0,03 / – / +0,02 (nula třída × část slova) | 16 / 18 / 17 / 17 % |
| klíč jiný v každém stavu (ofr / latin / mhg) | +0,16 / +0,09 / +0,19 | +0,01 / – / +0,01 | 40 / 38 / 20 % |
| stav = stránka, další jazyky (frm / oldczech) | +0,03 / +0,03 | | |
| slovo = písmeno (latin / ofr), nula zpřeházená slova | +0,05 / +0,03 | | 1 / 79 % |

Čtení: zisk nad volnou nulou je ve všech jazycích stejný a zmizí, jakmile nula míchá stavy jen uvnitř třídy slova. Stavy jsou dané obsahem slova (E má `e`, A má rodinu `a`), takže tabulka per stav vyhrává jen tím, že si přizpůsobí písmena znakům častým ve svém stavu. Rozluštěné řádky (`eeieetresiestsse…`) vypadají francouzsky stejně jako řádky z nuly; Gemini v nich čte věty, protože chce. Noční verze s lavicí čtenou `e e` dala totéž (I113).

Co lamač umí: ze zasazeného klíče po stavech vrátí 20 až 50 % písmen (s tří až osmi výskyty na políčko se víc nedá), zisk zasazené šifry je +0,2 až +0,3; homofonní šifru nevrátí.

## Co vyšlo: kolo řada → řada s otočením po stavech (13. 10. večer)

Devět hotových běhů, 250 řádků, otočení per stav (64 stavů); bity na znak:

| varianta | jazyk | kontrola (otočení vrácena) | bez kola | kolo s otočením | přeházené kolo (rozpětí) | zisk | slovník |
|---|---|---|---|---|---|---|---|
| posun, krok 0, `r` | ofr | prošla (62 z 62, +0,54) | 3,06 | 3,72 | 3,74 (0,18) | +0,02 | 3 % |
| posun, krok 0, `s` | ofr | prošla (62 z 62, +0,40) | 3,06 | 3,59 | 3,81 (0,21) | +0,22 | 4 % |
| naproti, krok 0 | ofr | prošla (43 z 62) | 3,06 | 3,80 | 3,93 (0,09) | +0,13 | 2 % |
| naproti, krok hledaný | ofr | neprošla (27 z 62) | 3,06 | 3,87 | 3,78 | −0,09 | 2 % |
| posun, krok hledaný | ofr | neprošla (15 z 62) | 3,06 | 3,72 | 3,78 | +0,06 | 2 % |
| posun, krok hledaný | latin | neprošla (17 z 62) | 3,18 | 3,89 | 3,79 | −0,10 | 8 % |
| posun, krok 0, `s` | latin | neprošla (10 z 62) | 3,17 | 3,96 | 3,94 | −0,02 | 3 % |
| naproti, krok 0 | latin | neprošla (14 z 62) | 3,18 | 3,93 | 3,90 | −0,03 | 4 % |
| naproti, krok hledaný | latin | neprošla (15 z 62) | 3,17 | 3,80 | 3,87 | +0,07 | 5 % |

Kde kontrola prošla, čte kolo na rukopisu o půl až tři čtvrtě bitu **hůř** než jeden klíč bez kola (v kontrole o 0,7 bitu líp); „zisk“ je jen, že přeházené kolo škodí ještě víc, a +0,22 je na hraně rozpětí nul. Kde kontrola neprošla (hledaný krok, latina: lamač otočení nevrátí), rukopis nic neříká. Rozluštění `liees eslit alese alese liees liees tiens liees`: pár tvarů dokola. **Tahle šifra to není.**

## Hrubá síla přes postupy na kole (I120)

RemoteFox 14. 10. v noci: „hrubá síla vymrdá řešení, chci VŠECHNO“. Program na kole = kde je písmeno (kruh 1, 2, 3, 4), až dva tahy (pod, nad, naproti, o čtvrtinu, zrcadlově, vedle, dvojník), co se opíše (celá položka, půlka, znak, průmět textu sousedního prstence nad položkou), případně druhá cesta a její kus přilepený. Programů 384 564, různých tabulek 111 859 (`scripts/wheel_programs.py`); každá tabulka je zařízení pro lamač kola, otočení vnitřního kola na stránku + pořadí řádku, jeden klíč položka → písmeno, 6 stránek, 20 000 tahů, nula = tentýž program na kole se zpřeházeným textem položek (`scripts/lamac_hruba.py`, střípky ve frontách; žebříček `scripts/lamac_hruba_rank.py`).

Verdikt na program ze dvou zisků: nad nulou (nula − program) a nad čtením bez kola (bez − program); hledaný program má oba kladné, kontrola lamače kola měla +0,5 a +0,7. Po 3 909 programech (všech 1 031 jednoduchých cest a dvojic s krytím ≥ 40 %): nad bez kola 0 z 3 909 kladných, nejlepší −0,44; nad nulou medián −0,02, nejvyšší +1,07 (jen proto, že přeházené kolo škodí ještě víc). **Žádné čtení kola po kusech nečte rukopis líp než žádné kolo.** Že to krátké hledání pozná, říká kalibrace: francouzština zašifrovaná jedním z programů (řada → políčko pod ním → průmět prstence 3) dá při týchž 20 000 tazích kolo 3,92 proti 4,24 bez kola, oba zisky kladné, všech 248 otočení vrácených. Platí pro tři jazyky (ofr, latin, italianmed); pro ostatní skupiny `data/period` se to má pustit zvlášť.

Stroj podle stránky teorie na 6 stránkách, 300 000 tahů (`lamac_teorie.py`, `_s6`), bity na kus:

| varianta | jazyk | kontrola | bez kola | kolo | přeházené | zisk |
|---|---|---|---|---|---|---|
| prstenec 3, otočení na stránku | latin | prošla (4 ze 6) | 3,33 | 4,69 | 4,21 | −0,48 |
| prstenec 3, stránka + řádek | ofr | prošla (248 z 248) | 3,27 | 4,14 | 4,62 | +0,48 |
| prstenec 3, stránka + řádek | latin | ne (127 z 248) | 3,36 | 4,57 | 4,53 | −0,04 |
| prstenec 3, otočení na stránku | ofr | ne (5 ze 6) | 3,24 | 4,65 | 4,36 | −0,29 |
| kruh 4 jako písmeno, prstence 1 + 3 | ofr / latin | ne (2 ze 6) | 3,18 / 3,29 | 4,02 / 4,22 | 4,44 / 4,35 | +0,42 / +0,13 |
| kruh 4 jako písmeno, prstenec 1 | ofr / latin | ne (2 ze 6) | 3,21 / 3,23 | 4,47 / 4,44 | 4,56 / 4,45 | +0,09 / +0,01 |
| kruh 4 jako písmeno, prstenec 3 (bez otočení) | ofr | ne | 3,35 | 4,52 | 4,55 | +0,04 |

Řada → řada se stránkou + řádkem (kontroly 484 až 520 z 520 otočení): ofr krok 0 3,07 / 4,32 / 4,30 (−0,03), ofr krok 1 3,04 / 4,23 / 4,33 (+0,09), latin krok 1 3,21 / 4,35 / 4,39 (+0,04). Postup (b) se stránkou + řádkem: kontroly neprošly nebo jen těsně (52 až 101 ze 150 řádků), kolo 4,57 až 5,17 proti 3,19 až 3,34 bez kola. Všude totéž: kolo čtení zhoršuje o bit a víc.

## Co padá počítáním, bez běhu

- Čtení kola po paprsku na prstence 1, 3 nebo 4 dá při jednom natočení jen 9 až 15 různých položek a žádnou ve všech natočeních; jazyk má 17 až 19 písmen. Jediné čtení se stálou abecedou je řada → řada po místech (17 míst, 16 různých znaků).
- Slovo z prstence 1 nebo 3 jako výstup: kolo má 60 slov, kniha 7 000 typů; z těch šedesáti píše 37, většinou do pěti výskytů.
- Pod otočeným místem řady leží samostatná položka jen u 2 až 9 míst ze 17 na čtvrtinu (prstenec 3: 3, 2, 2, 5; prstenec 4: 8, 9, 2, 2; prstenec 1: 8, 7, 5, 5); zbylá místa kryjí slova, která by chtěla přesně svoje dvě tři písmena za sebou. Kontrola složeného lamače má proto 79 % písmen nezapsatelných, i když slova prstenců šifrovat smí.

## Co běží

VPS a Pi: kolo řada → řada s otočením po stavech (posun / naproti × krok 0 / hledaný × ofr, latina; dvanácté místo `s`). Staging (14 jader): otočení = posun stránky + pořadí řádku, řada → řada (krok 0 / 1 × ofr, latina) a postup RemoteFox (b) přes prstenec 3, 1, oba (× ofr, latina).

**Soubory:** `scripts/lamac.py`, `scripts/lamac_kolo.py`, `scripts/lamac_teorie.py`, `scripts/lamac_prstenec3.py`, `scripts/lamac_slovo.py`, `scripts/lamac_slozeny.py`, `scripts/wheel_pair_rules.py`, `scripts/wheel_table_rules.py`, `scripts/lamac_queue.py`, `scripts/lamac_prehled.py`, `scripts/lamac_pull.py`; výpisy `data/lamac_*_run.txt`, `data/wheel_table_rules_*_run.txt`; testy `tests/test_lamac.py`, `tests/test_lamac_kolo.py`, `tests/test_lamac_teorie.py`. Obrázky stavu, znaků, architektury a tahu z noční verze: `images/teorie/lamac_*.jpg` (platí s tím, že lavice je dnes vlastní znak).
