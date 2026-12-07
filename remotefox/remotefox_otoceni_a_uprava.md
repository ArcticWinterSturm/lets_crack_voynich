# Otočení disku, úprava kmene a místní přepnutí režimu `-eody` / `-edy`

Stav k 7. 12. 2026. Lidský souhrn toho, co vyloučily prosincové čtecí stroje s kontrolní bránou, kde přesně v rukopise se přepíná místní režim vloženého `o` mezi během `e` a `d` (`f57r`, `f88v`, `f66r`, ruka 5 proti lázním), a co z toho zatím obstálo a co zůstává otevřené. Navazuje na [teorii](remotefox_teorie.md), [analýzu kola](remotefox_analyza_kola.md) a [odstup](remotefox_odstup.md).

Co tu je čí (původ čísel):

- **jeho slova** jsou v rámečcích doslova, s datem;
- **registrovaná zjištění projektu** mají přímo uvedený kód z `docs/FAKTA.md` (`I411` až `I420`, `I290`, `I359`, `I360`, `I398`, `A23`, `E19`, `word_link_bound`);
- **šest pracovních skriptů z prosincové sondy mimo `main`** (`syllabic_wheel_decoder.py`, `positional_slot_decoder.py`, `stego_single_slot_decoder.py`, `carrier_edit_decoder.py`, `sector_window_decoder.py`, `disc_offset_unrotator.py` — kód leží v pracovní větvi mimo `main` a zatím není zveřejněný ani nezávisle přeměřený do `FAKTA.md`) je u každého čísla výslovně označeno jménem souboru.

---

## 1. Dvě věty, ze kterých to celé vychází

> !! (RemoteFox, 4. 12. 2026) „no, tohle nebylo jasny? o tom mluvim celou dobu. "Kolo dává nosný kmen, zpráva sedí v jeho úpravě" zapis do skillu nebo nekam, tohle se snazim rict asi dva mesice v kuse :D“

A jako otevřená otázka po přepočítání, kolik informace unese samotná předpona a přípona bez výběru základu slova:

> !! (RemoteFox, 4. 12. 2026) „mno pokud hlavni cast zpravy vybira zaklad slova tak je to rotace na disku ne?“

---

## 2. Co vyškrtaly čtecí stroje s kontrolní bránou

Každý ze zkoušených čtecích strojů musel nejdřív projít **kontrolní bránou** se zasazenou latinou a teprve pak dostal rukopis proti dobovým jazykům (latina, italština, okcitánština, horní němčina).

> !! **Výhrada k síle krátkých bran (`I419`):** První čtyři sondy níže běžely na kratších úsecích (`289` až `1 000` slov) se zasazeným textem bez zahazování vzácných slov, kde brána prošla na 93–100 %. Přísnější přeměření v `I419` (zasazený text přesně na rukopisném tvaru četností tříd, kde polovina slov padne mimo nejčastějších `K` tříd, a nuly držící řádek s plným hledáním) ale ukázalo, že na délkách do ~1 500 slov taková čtečka nepozná ani zasazenou latinu a spolehlivě vidí až od **12 stran** (`4 481` a `5 589` slov). První čtyři řádky proto škrtají čisté 1-na-1 / bezstavové varianty bez rozředění, zatímco rozředěné mnoho-na-1 čtení rozhodují až `I419` a `I420` na 12 stranách.

| Co se zkoušelo | Kontrolní brána na zasazené latině | Rukopis | Co to lidsky znamená |
|---|---|---|---|
| **1 znak kola = 1 písmeno / souhláska / slabika** (`syllabic_wheel_decoder.py`, mimo `main`) | 100 % rozluštěno (`z = +11` až `+48` na `n = 289..1 000`) | čistá nula (`z = −4,1` až `+2,0`) | Znaky na prstenci 2 se v textu nečtou jako přímá abeceda ani slabikář 1-na-1 se stálým přiřazením. |
| **3 poziční abecedy bez stavu** — zvlášť začátek, střed a konec slova, 1 slovo = 2 až 4 písmena (`positional_slot_decoder.py`, mimo `main`) | 96 až 100 % rozluštěno (`z = +41` až `+88`) | čistá nula (`z = −2,6` až `−3,0`) | Krátké voynichovské slovo nejsou 3 písmena latinky slepená z pevné bezstavové tabulky začátků, středů a konců (viz též `I204`, `I398`). |
| **Steganografie v jedné části slova** — 1 písmeno na slovo jen v příponě, jádru, prvním či posledním znaku; zleva, zprava, hadovitě i po sloupcích (`stego_single_slot_decoder.py`, mimo `main`) | 96 % rozluštěno (`z = +12` až `+43`), chytá Vigenèra `p = 2..20` i sloupce | čistá nula (`z = −1,3` až `+0,8`), perioda `2..20` plochá | V textu není schovaná pevná perioda `2..20` ani prostý zápis po sloupcích, kde by zbytek slova byl mrtvá vata. |
| **Samotná úprava po odříznutí kmene** (`carrier_edit_decoder.py`, `sector_window_decoder.py`, mimo `main`) | 93 až 96 % rozluštěno (`z = +36` až `+40`) | čistá nula (`z = −4,4` až `+1,8`) | Samotná obálka slova bez výběru kmene celé písmeno na slovo neunese (`I412`). |
| **Mnoho-na-1 `(kmen + úprava) → 17 písmen` na 12 stranách** (`FAKTA I419 ✖`) | 16 ze 16 na 12 stranách (4 481 / 5 589 slov, slova mimo `K = 48/64` vynechaná); na ≤ 3 stranách slepé | **0 z 11 pohledů čte** (ruka 2 i 3 v nulách, 4 jazyky) | Jeden stálý klíč tříd slov za písmena přes 12 stran v rukopise není (dvojice `kmen + úprava` je přitom skoro totéž co typ slova: `452` vs. `454` tříd). |
| **Výběrové síto — čtou jen označená slova** (`FAKTA I420 ✖` pro šibenice) | Na 12 stranách projde v obou rukou jen filtr „slova se šibenicí `k/t/p/f`“ (`K = 48`); `qo-`, lavice, `-dy` a slova za `daiin` jsou krátká (slepé) | **Šibenice: čisté ne** (ruka 2 pod nulami, ruka 3 v nulách); ostatní 4 filtry nerozhodnuto | Samotný proud slov se šibenicí pod jedním klíčem na 12 stranách nečte (na `f66r.54–.55` má šibenici 15 slov ze 16). |

---

## 3. Proč samotné předpony a přípony na 1 písmeno na slovo nestačí (`I412`)

Když vezmeme voynichovské slovo (třeba `qokeody` nebo `opchedy`) a rozdělíme ho na **nosný kmen** (`k y`, `t y`, `daiin`, `otey`, `ofchey`…) a **úpravu kolem něj** (předponu `qo- / o- / y-`, délku běhů `e` a konec `-dy / -y / -aiin / -ain`), ukáže měření podmíněné entropie (`FAKTA I412`):

- Samotná úprava po odečtení kmene, okolí a švu nese v jazyce B jen zhruba **1,8 až 1,9 bitu na slovo** (v jazyce A **1,29 až 1,36 bitu**), zatímco jedno latinské písmeno potřebuje v souvislém textu asi **4,1 bitu**.
- Samotná předpona a přípona tedy uvezou nejvýš asi **0,4 písmene na slovo** (`I412`).
- Celé slovo má jako typ entropii kolem **9 až 10 bitů** (`I204`; v textu `I412` shrnutou po odečtení švu na ~6 až 7 bitů obsahu) — tedy kapacitu **2 až 3 písmen**, ne jednoho, přičemž většinu té volby nese kmen / vnitřní stavba slova (přesný podíl závisí na tom, kde se vede řez mezi kmenem a úpravou).

> ?? **Otevřená pracovní hypotéza:** Protože jeden pevný klíč `K = 48/64` tříd slov na 12 stran s vynecháním vzácných slov padl (`I419`) a samotná úprava bez kmene má jen ~1,8 až 1,9 bitu (`I412`), zbývají pro zprávu přirozeně buď víc písmen na slovo se stavem přeneseným přes mezeru (`I204`, `I214`), víc slov na jedno písmeno v úpravě (oddíl 7 níže), nebo nastavení měněné po stránkách či odstavcích.

Zároveň platí, že celá vícepísmenná slova napsaná na prstencích 1 a 3 (`daiin`, `otey`, `ofchey`, `otar`…) pokryjí v běžném textu jen zhruba **30 až 47 %** slov (dopočet v pracovní větvi nad ZL). Zbylá nadpoloviční většina běžných slov (`chedy`, `shedy`, `qokeedy`, `qotedy`, `chdy`, `shdy`) stojí na **jediném znaku z abecední řady kola** (`k`, `t`, `p/f`, `d`, `s`, `l`, `r` nebo lavici `ch/sh`) obaleném předponou, během `e` a koncovkou.

---

## 4. Pozorování na kole a začátcích odstavců (co drží a co je k ověření)

- **Po celém kruhu `0° → 360°` se při psaní řádku plynule nechodí (`FAKTA I411 ✖`):** V 72 variantách mapování kmenů na kolo nevychází monotónní chůze položku po položce po prstenci. Trojice z nuly prstence 3 (`daiin · otey · ofchey`) se v rukopise objevuje jak popředu (`|p|daiin · oteedy · opchedy` na `f66r.50`, `|p|daiin · qoteedy · opchey` na `f86v5.7`), tak pozpátku (`qopcheey · oty · daiin` na `f86v5.33`, `pcheey · qoty · daiin` na `f10v.1`), a čtvrtá položka `shes` za ní nenásleduje nikde (`I411`).
- **Úvodní šibenice odstavce jako značka nasazení:** Na `f108v.20` začíná odstavec tvarem `|p|olkeedal` (`p` + středový nápis `olkeedal` z paprsku `195,8°`) a pokračuje `lotedaiin · otedy · opchedaiin · otshedy`. V celém přepisu ZL platí (dopočet této relace bez zveřejněného kódu nad 880 odstavci začínajícími `p / t / k / f`), že po odříznutí této první odstavcové šibenice vyskočí shoda zbytku prvního slova se slovníkem uvnitř řádků ze **45,8 %** (403 z 880) na **73,9 %** (650 z 880).
- **Dvě pozorování z pracovní sondy k přímému ověření očima RemoteFoxe (nejsou ve `FAKTA`):**
  1. Dva výseky široké 55° po směru hodin za oběma holými zobáčky `v` prstence 1 (`308,25°` a `195,5°`, dohromady 30,6 % kruhu) nesou 60,5 % zásahů vícepísmenných kmenů (`p = 0,033` proti přeskupeným kolům) — šířka výseče však byla vybraná až po pohledu na data, takže je pod prahem vícenásobného testování.
  2. Na skenu `data/scans/f57v.jpg` v oblouku `215°–235°` působí oba výskyty znaku `172` (prstenec 2 na `216,8°` a prstenec 3 na `233°`) výrazně tmavším inkoustem než okolí; jinde na kole je naopak jiný výskyt `172` velmi bledý. Nutno posoudit přímo očima na skenu.

---

## 5. Místní přepnutí režimu `-eody` / `-edy` a kde přesně v knize leží (`I416`, `I417`, `I418`)

Na skenech ve vysokém rozlišení (`f57r.jpg`, `f66r_full.jpg`, `c_88v_and_89r.jpg`) je vidět, že přechod mezi tvary s vloženým `o` mezi během `e` a `d` (`qokeody`, `sheody`, `cheody`, `eodam`) a tvary bez `o` (`qokeedy`, `shedy`, `chedy`) nepíše jiná ruka ani dodatečný vpisek: sklon pera i hnědý inkoust jsou totožné a `o` je plnohodnotné kulaté písmeno v základním tahu řádku.

Průchod celé knihy (`FAKTA I416`, `I417`, `I418`; `I417` a `I418` jsou fakta počtů bez verdiktu o příčině) dává k vloženému `o` velmi ostrý zeměpis, který tady čteme jako stopu **místního přepnutí režimu** spíš než běžné písmeno otevřeného textu se stálým významem napříč rukopisem:

### A. Dva oddělené knoflíky mezi jazyky A a B (`I417`, `I418`)

V celém rukopise se nezávisle na sobě hýbou dvě věci:

1. **Hustota spojení `běh e + (o) + d`:** V jazyce A je vzácné (**2,8 %** slov, 318 z 11 321), zatímco v jazyce B je osmkrát častější (**22,7 %** slov, 5 264 z 23 179).
2. **Podíl vloženého `o` uvnitř tohoto spojení:** Kdykoli už jazyk A spojení `e … d` napíše, dá mezi ně `o` skoro vždy (**89,3 %**, 284 z 318 — `cheody`, `sheody`, `qokeody`). Naopak jazyk B píše `o` jen v **9,0 %** případů (473 z 5 264) a má obrovskou zásobu dvojčat **bez `o`**, která v A skoro vůbec neexistují (`chedy` A : B = `1 : 490`, `shedy` `2 : 420`, `qokeedy` `0 : 306`, `qokedy` `1 : 275`).

Tím pádem samotná slova s `o` (`cheody`, `sheody`, `okeody`, `qokeody`) patří do **společného slovníku obou jazyků A i B** (na tisíc slov má `cheody` v A 2,4 a v B 2,2 výskytu; `sheody` 1,2 a 1,1; `okeody` 0,6 a 0,6, `I418`). Rozdíl v tomto čtení dělá to, která z obou vlastností se v daném místě sejde.

### B. Kde v knize vložené `o` skoro vůbec není (`I416`, `I417`)

- **Lázně (složka M, ruka 2, `f75–f84`):** Na deseti listech má spojení `e … d` poměr s `o` ku bez `o` **`1 : 1 906`** — jediné `o` v celé složce leží na `f83v` (`I417`). Celá ruka 2 má podíl `o` jen **3,9 %** (`100 : 2 472`), ruka 3 (hvězdy, složka T) **12,0 %** (`280 : 2 044`).
- **V rukou 2 a 3 se `o` jako nastavení úseku přes různá slova nedrží (`I416 ✖`):** Dvě blízká slova *různých* těl (do 10 slov od sebe) mají v rukou 2 a 3 `o` obě jen v `52` případech z `5 786`, kde náhodné rozdání uvnitř stránky dá `52,4` (`p = 0,55`). V běžném textu rukou 2 a 3 jsou to jen ojedinělé výskyty, ne zapnutý režim odstavce.

### C. Jediné tři odstavce v celé knize, kde běží plný režim „hustota B + skoro samé `o`“ (`I417`, `I418`)

Když se v celém rukopise (prohlédnuto všech 488 odstavců B a 234 odstavců A, `I417–I418`) hledají odstavce, které mají zároveň **vysokou hustotu znaku `e+(o)+d` (přes 25 % slov, jako B)** a **převahu `o` (přes 60 %, jako A)**, vyjdou v celé knize jen **tři místa**:

| Místo v rukopise | Ruka a jazyk | Hustota znaku `e+(o)+d` | Poměr s `o` : bez `o` | Co se děje přímo na stránce |
|---|---|---|---|---|
| **`f57r.1–5`** (1. odstavec rubu listu s kolem, 41 slov) | ruka 5, B | **36,6 %** (15 ze 41) | **`15 : 0` (100 %)** | Jediný čistý odstavec v celém B (`I417`): `o` má všech 13 slov na `-eody` (6 různých těl: `sheody`, `qokeeody`, `qokeody`, `cheody`, `qoteeody`, `chteody`…) i `eodam` a `cheeodam`. **Hned za mezerou v 2. odstavci `f57r.6–11` (46 slov) zůstane hustota totožná (`37,0 %`, 17 slov), ale `o` spadne na `2 : 15`** (`tcheodal`, `oteeod`; zbytek je čisté `shedy`, `sheedy`, `qokeedy`, `tedy`, `chedy`). |
| **`f88v.15–20`** (3. odstavec u třetí lékárnické nádoby, 46 slov) | ruka 1, A (složka O) | **30,4 %** (14 ze 46) | **`13 : 1` (92,9 %)** | Ruka 1 v A náhle zvedne hustotu `e+d` na úroveň B a píše tatáž konkrétní slova jako `f57r.1–5` (`cheody` 4×, `qokeody` 3×, `oteody` 2×, `sheody`, `qoteody`; `I418`). |
| **`f105r.14–16`** (krátký úsek v oddílu hvězd) | ruka 3, B (složka T) | **29,0 %** (9 z 31) | **`6 : 3` (66,7 %)** | Hraniční krátký odstavec v ruce 3 (`I418`). |

Těsně pod prahem leží v A ještě celá stránka `f88v` (131 slov, hustota `19,1 %`, `o` `88,0 %`), `f87r.1–10` (`17,9 %`, `o` `91,7 %`) a `f102v1.19–24` (45 slov, `11 : 0` s `o`), a obecně pozdní složky ruky 1 (`G, O, Q, S` mají 32 až 81 slov s `eod` na tisíc slov proti 1 až 11 ve složkách `A–F`, `I418`). V B je blízko pod prahem velikosti (aspoň 5 znaků a ≥ 60 % s `o`) sedm krátkých úseků: `f104r.36–38` (`5 : 0`), `f113r.10–12` (`5 : 1`), `f104r.12–15` (`4 : 1`), `f86v3.15–17` (`4 : 2`), `f66r.67–69` (`3 : 2`), `f85r1.11–16` (`6 : 4`) a `f105v.32–38` (`6 : 4`, `I417`).

### D. Zvláštní chování ruky 5 a listu `f66r` naproti kolu (`I416`, `I417`)

Ruka 5 (která píše dvojlist s kolem `f57` + `f66` a listy `f41`, `f48`) má v celém B suverénně nejvyšší podíl `o` (**30,2 %**, `76 : 176`). Na třech jejích listech se podíl `o` výrazně posouvá i mezi lícem a rubem téhož listu (`f41r` `4 : 42` proti `f41v` `8 : 9`; `f48r` `7 : 14` proti `f48v` `4 : 34`, kde se ale na `f41v` tvary s `o` a bez `o` mísí na týchž řádcích, `I417`).

Na samotném návodovém listu **`f66r`** (celkem `26 : 48` v širším znaku `e+(o)+d`, v `-e(o)dy` `21 : 42`) ukazuje rozpis po 15 blocích sloupce (dopočet druhého vlákna, neregistrovaný ve `FAKTA.md`) **kombinaci ostrého skoku a smíšeného středu**:

- **Čistý začátek a čistý konec stránky:** První dva bloky `rary` (`0 : 5`) a `sals` (`0 : 4`) nemají jediné `-eody`. Přesně na řádku `f66r.54` u okrajového slova **`qor`** (uprostřed souvislého 1. odstavce bez mezery, `I290`) naskočí dávka **`7 : 1`** tažená hlavně jedním tělem `k y` (`qokeeody qokeody qokeody` na `.54`, `chekeody` na `.55`; `dary` `1 : 0`, `ykeol` na ř. 10–12 opět `0 : 5`). Stejně čisté jsou i poslední dva bloky dole nad kresbou: `qolsa` (`0 : 7`) a `raral` (`0 : 2`).
- **Smíšený střed stránky (`.62–.77`):** V prostředních blocích (`salf` ř. 14–16 `1 : 3`, `fary` `3 : 3`, `qotesy` s kratšími tvary `1 : 2` a `2 : 2`, `ykaly` `4 : 3`, `doly` `1 : 4`, `saiin` `2 : 3`, `qokal` `1 : 2`) stojí tvary s `-eody` a `-edy` vedle sebe v týchž řádcích, a to i na stejném kmeni `sh-` (`sheody` na `.69` a `lsheody` na `.73` vedle `shedy`). Kresba dole přitom do řádků `.65–.81` vůbec nezasahuje.

> ?? **Co o tom dnes víme na kole a co zůstává otevřené (`I417`):** Na kole `f57v` mají spojení `e o d` čtyři položky uprostřed čtvrtin řady (`okeeod` a `deeodal` na prstenci 3, `teodar` a jediné `oteeody` na prstenci 4; prstenec 1 `e o d` nemá, má jen konec `-ody` v `karody`). Jednoduchý opis dvou kusů pod jednou nití (`I290`, disky `12|34`) však v 1. odstavci `f57r` napíše při jednom natočení nejvýš 4 slova z 15 (stejně jako rozdané kolo, `I417`), a volný výběr jednoho ze 68 kliknutí pro každý blok v `disc_offset_unrotator.py` (Fáze 2B) také nerozliší skutečný vnitřní disk `f57v` od zpřeházeného (`90,1 %` proti `89,3 %`, `z = +0,54`). Samotný jev na `f57r.1–5` proti `f57r.6–11` a jeho shoda s `f88v.15–20` jsou tvrdá fakta počtů (`I417`, `I418`); jaký přesný pohyb či přepínač na kole tenhle místní režim zapíná, zůstává otevřená otázka.

---

## 6. Zkouška odtočení kmenů a diferenciálního kroku (`disc_offset_unrotator.py`) a kde leží další nepokrytá mezera

Pracovní sonda `disc_offset_unrotator.py` (mimo `main`, dosud neregistrováno ve `FAKTA.md`) otestovala hypotézu „1 slovo = 1 písmeno v kmeni na prstenci 2 při pootáčení disku mezi odstavci nebo bloky“ v 17písmenné středověké abecedě **se všemi pěti samohláskami** (`a b c d e f g i l m n o p r s t u` — sjednocené `i/j/y`, `u/v/w`, `c/k/q`, `x/z → s`, bez němého `h`; zachová přes 98 % běžící latiny; stejné skládání je nyní v `main` jako `scripts/box/plaintext/folded17.py` z `I419`):

1. **Kontrolní brána (bez zahazování slov):** Na zasazené latině rozsekané na 15 bloků `f66r` (`289` slov vázaných na znaky sloupce) i 10 odstavců (`1 000` slov), v každém úseku pootočené o tajné kliknutí `0..16` a pokažené 5 % chyb, našel slepý odtáčeč **15 z 15 posunů bloků** (`95,2 %` písmen, `z = +21,7` proti zamíchaným slovům, `+17,1` proti zpřeházenému prstenci 2) i **10 z 10 posunů odstavců** (`94,8 %`, `z = +49,7`). Stejně prošel i diferenciální krok ručičky `(pos_t − pos_{t−1}) mod 17` po celých slovech (`96,3 až 100 %`, `z = +29,5` až `+57,1`).
2. **Mezi odstavci `f57r` a `f88v` se samotný prstenec kmenů Caesarovsky neposouvá (`d = 0`):** Shoda četností 17 kmenů mezi 1. a 2. odstavcem `f57r` (`cos = 0,945` na `d = 0` proti `≤ 0,630` pro `d ≠ 0`), na `f88v` (`0,943`) i mezi `rary+sals` a `qor` na `f66r` (`0,898`) sedí na normální nulové shodě dvou kusů textu se stejným slovníkem. To vylučuje, že by se při přepnutí `-eody ↔ -edy` mezi odstavci posouvala samotná abeceda kmenů po obvodu prstence 2 (`sheody` má za mezerou dvojče `shedy`, `qokeody` má `qokeedy`).
3. **1 slovo = 1 písmeno v rukopise nečte:** Ani po odtočení odstavců a bloků (`z = −2,9` až `+2,4`), ani jako diferenciální krok *mezi celými slovy* (`r2_ord_z = +0,4` až `+2,9`), ani jako pevný klíč mnoho-na-1 přes 12 stran (`I419 ✖`) či jen nad slovy se šibenicí (`I420 ✖`) čitelný jazyk nevychází.

### Kde po `I419`, `I420` a kontrole čtení po jednotkách zůstala chyba v předpokladech

Ani přechod na **2 až 4 písmena na slovo po jednotkách s vlastním klíčem na každou stránku** (`per_page_unit_decoder.py`, mimo `main`: lichý/sudý řádek téže stránky přes 6 jazyků na `f57r`, `f66r`, `f75r`, `f76r`, `f88v`, `f103r`; navazuje na bezstavové `I398`), ani **diferenciální krok po jednotkách po prstenci 2** (`(pos(u_t) − pos(u_{t−1})) mod 17`; na řezech slov měřil autoklíč se seznamem 191 pořadí už `FAKTA I366 ✖`, slepotu společného hledání pořadí a tabulky popsal `I367 ⚠`) nedaly nic nad Markovovou nulou dvojic `chain` a zpřeházeným prstencem 2 (`z = −2,25` až `+1,0`, zatímco jednostránková zasazená latina v téže čtečce vyskočila na `z = +5` až `+17,8`). Ruční kontrola přečtených řádků očima ukázala proč: z `f76r.3` (`yshey qokeey qokey qokeed okedy shky qotedy otedy`) leze pořád nezamaskované rýmované žvatlání (`test unst unst unso ensc ent unsc ensc`), a i po odečtení poloh na prstenci 2 dává `f66r.54` (`qokeeody qokeody qokeody qokar`) trojici rýmujících se dvojčat `auii · nauii · nauii`.

---

## 7. Proč žvatlání vylučuje Enigmu na celých slovech a jak funguje 1 písmeno v úpravě přes 2 až 3 slova

> !! (RemoteFox, 7. 12. 2026) „jo, souhlasim; tohle je moje intuice dva mesice, jen nevim jak. … tohle zapis, nema se to ztratit. pak to over“

Pohled přímo na žvatlavé řádky `qokeey · qokey · qokeed · okedy` (`f76r.3`) a `qokeeody · qokeody · qokeody · qokar` (`f66r.54`) totiž dává tvrdý informační filtr, který vrací hru přímo k jeho první větě (**„Kolo dává nosný kmen, zpráva sedí v jeho úpravě“**):

### Proč otočný disk typu Enigma žvatlání nikdy nevyrobí

V jakékoli deterministické šifře, kde celé slovo nese 2–4 písmena zprávy a mezi slovy se otáčí disk nebo běží autoklíč, otáčení disku povrchové opakování **rozbíjí** — z normální věty udělá pestrou směs, **nikdy ji nesrazí do čtyř skoro totožných slov za sebou ve 20 % všech sousedů v knize (`80×` častěji než v latině, `FAKTA I213`)**. Aby pootočený disk vypsal čtyřikrát za sebou `qok-`, musela by písmena otevřeného textu po celé knize neustále „odpočítávat“ přesně proti kroku disku. Samotná existence žvatlání tedy říká, že opakované `qok-` **není** přímý obraz zprávy, ale **volný nosič z kola**.

### Tři důvody, proč 1 písmeno rozložené do úpravy 2 až 3 sousedních slov sedí na data (a doposud unikalo všem čtečkám)

Čistou úpravu bez kmene jsme dříve odložili z jediného důvodu: `FAKTA I412` změřilo její kapacitu na **~1,8 bitu na slovo** (~0,45 písmene), takže **1 slovo = 1 celé písmeno** se do ní nevejde. Jenže když **1 písmeno otevřeného textu sedí v úpravě přes 2 nebo 3 sousední slova** (`2 × 2 bity = 4 bity → 16–17 písmen`, nebo 3 malé třístavové úpravy `3³ = 27 → 17 písmen`, klasický Trithemius / Bacon navlečený na nosná slova z kola), secvaknou se tři věci naráz:

1. **Délka textu dává smysl:** Při ~2,3 slova Voyniche na 1 písmeno nese jedna bylinářská stránka (~170 slov) asi **15 slov otevřeného textu** (krátký popisek účinku byliny) a hustá stránka lázní (~450 slov) asi **40 slov** (jeden recept).
2. **`qokeeody · qokeody · qokeody · qokar` přestane rýmovat v otevřeném textu:** Písař klidně nechá prst ležet na nosném kmeni `qok-` (nebo na začátku odstavce sjede po `daiin · otey · ofchey` z nuly prstence 3) a na čtyřech slovech za sebou jen nakliká čtyři drobné úpravy (`2e+ody`, `1e+ody`, `1e+ody`, `0e+ar` = čtyři malé číslice `2, 1, 1, 0` → **dvě úplně normální, různá písmena**). Ani dvě stejná `qokeody · qokeody` za sebou (`1, 1`) neznamenají v otevřeném textu zdvojené písmeno — je to buď jedna dvojice číslic pro jedno písmeno, nebo konec jednoho a začátek dalšího.
3. **Dosavadní měřidlo je k tomu v `FAKTA I413` prokazatelně 100% slepé:** V `I413` přesně takhle zasadili skutečnou latinu (1 písmeno = 3 trojkové číslice do úprav tří sousedních nesoucích slov ruky 2) a ukázalo se, že jak statistika sousedních oken (poznala jen 1 text z 20), tak **celá dešifrovací baterie na té skutečné zasazené latině vrátila `z = +0,23` (čistou nulu)** — protože četla slovo po slově a nikdo ty úpravy před řešičem **neseskupil po dvojicích `(2 slova = 1 písmeno)` ani po trojicích `(3 slova = 1 písmeno)`**. Na konci `I413` to zůstalo doslova jako nezměřená poznámka (*„o zprávě by nerozhodlo pořadí, ale čitelnost“* po seskupení číslic).

### Co ukázalo přímé ověření seskupených úprav (`grouped_edit_decoder.py`, mimo `main`)

1. **Seskupení před C řešičem slepotu `I413` skutečně odstranilo:** Na zasazené trojkové latině na kmenech ruky 2 (5 % chyb, kde stará neseskupená baterie měla `z = +0,23`) vyskočila čtečka po seskupení trojic (`k = 3`) na **`zOrd = +9,98` a `zC = +9,72` (`6/6` nad nulou rozdání úprav uvnitř kmene)**. Stejně čistě prošly i zasazené dvojice slov (`k = 2`, čtyřkově: `zOrd = +8,45`, `zE = +3,05`, `6/6`) a čtveřice slov (`k = 4`, Baconův 1 bit na slovo: `zOrd = +5,51`, `zC = +5,32`, `6/6`).
2. **Úprava po úplném zahození polohy kmene na kole ale v rukopise nečte:** Ve 14 seskupených variantách (`k = 2` dvojice o 16, 36 a 64 třídách, `k = 3` trojice na `S1`, `S2`, počtu `e`, koncovce i součtu knoflíků `mod 3`, a `k = 4` binární čtveřice; reset po řádku, odstavci i stránce) napříč 20 stranami ruky 2 i 20 stranami ruky 3 a 6 jazyky zůstaly bateriové míry `C` a `E` uvnitř nuly rozdání úprav po kmenech (`zC = −3,17` až `+2,43`, `zE = −3,80` až `+1,37`) a ruční výpis řádků `f66r`, `f57r` a `f76r` dává buď běhy `iii / uu` (u `k = 2`), nebo plochou směs písmen bez jazyka (`tancedlacrccaems` u `k = 3`, `eniedaosdemi` u `k = 4`).
3. **Co tím tenhle křížek přesně vyřízl a kam ukazuje na kole:** Pokud by úprava `qo + 1e + dy` znamenala všude tutéž číslici *bez ohledu na to, na kterém kmeni sedí*, čtenář by k dešifrování vůbec nepotřeboval kolo `f57v` — kmen by zahodil a počítal jen `qo / e / dy`. Aby bylo kolo k přečtení nutné a zároveň platilo *„kolo dává nosný kmen, zpráva sedí v jeho úpravě“*, musí nosný kmen dávat **výchozí místo na kole (`pos(kmen)`)** a úprava říkat **relativní posun od tohoto kmene (`cílové_místo = pos(kmen) + posun(úprava)`)**: když leží další písmeno do ±2–3 míst od `k`, písař nemusí zvedat prst z `qok-` a nakliká ho jen změnou úpravy (`qokeeody · qokeody · qokar` → různá sousední písmena kolem `k`, vznikne žvatlání!), a když leží jinde na kruhu, přesune prst na jiný nosný kmen (`daiin · oteedy · opchedy`).
