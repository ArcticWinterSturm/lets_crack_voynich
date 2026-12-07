# Otočení disku a úprava kmene: kde ve slově sedí zpráva

Stav k 5. 12. 2026. Lidský souhrn toho, co vyloučily prosincové zkoušky čtecích strojů s kontrolní bránou (zasazenou latinou), co drží v rukopise a na skenech listů `f57v`, `f57r`, `f66r`, `f86v5`, `f88v` a `f108v`, a co z toho zatím obstálo a co zůstává otevřené. Navazuje na [teorii](remotefox_teorie.md), [analýzu kola](remotefox_analyza_kola.md) a [odstup](remotefox_odstup.md).

Co tu je čí (původ čísel):

- **jeho slova** jsou v rámečcích doslova, s datem;
- **registrovaná zjištění projektu** mají přímo uvedený kód z `docs/FAKTA.md` (`I412`, `I417`, `I290`, `A23`, `E19`, `word_link_bound`);
- **nové prosincové zkoušky z větve `scripts/analysis/agy_flow/`** (čtyři čtecí stroje a odtáčeč disků, vždy proti kontrole se zasazeným otevřeným textem a nulovému rozdělení se stejným rozpočtem hledání) jsou u každého čísla výslovně označené jménem skriptu — zatím nejsou nezávisle zopakované a zapsané do `FAKTA.md`.

---

## 1. Dvě věty, ze kterých to celé vychází

> !! (RemoteFox, 4. 12. 2026) „no, tohle nebylo jasny? o tom mluvim celou dobu. "Kolo dává nosný kmen, zpráva sedí v jeho úpravě" zapis do skillu nebo nekam, tohle se snazim rict asi dva mesice v kuse :D“

A jako otevřená otázka po přepočítání, kolik informace unese samotná předpona a přípona bez výběru základu slova:

> !! (RemoteFox, 4. 12. 2026) „mno pokud hlavni cast zpravy vybira zaklad slova tak je to rotace na disku ne?“

---

## 2. Co vyškrtaly čtecí stroje s kontrolní bránou (`scripts/analysis/agy_flow/`)

Každý ze zkoušených čtecích strojů (dosud neregistrováno ve `FAKTA.md`) musel nejdřív projít **kontrolní bránou**: dostal stejně dlouhý úsek skutečné latiny (289 až 1 000 písmen, i s 5 % písařských chyb) zašifrovaný podle daného pravidla a musel ho naslepo rozluštit zpět na čitelný text (úspěšnost 93 až 100 %). Teprve pak dostal skutečné stránky rukopisu (`f66r`, `f76r`, složku Q13) proti čtyřem dobovým jazykům (latina, italština, okcitánština, raná horní němčina z roku 1401).

Všechny tyhle slepé uličky vyšly v rukopise čistě záporně:

| Co se zkoušelo (`agy_flow/`) | Kontrolní brána na zasazené latině | Rukopis | Co to lidsky znamená |
|---|---|---|---|
| **1 znak kola = 1 písmeno / souhláska / slabika** (`syllabic_wheel_decoder.py`) | 100 % rozluštěno (`z = +11` až `+48`) | čistá nula (`z = −4,1` až `+2,0`) | Znaky na prstenci 2 se v textu nečtou jako přímá abeceda ani slabikář 1-na-1 se stálým přiřazením. |
| **3 poziční abecedy bez stavu** — zvlášť začátek, střed a konec slova, 1 slovo = 2 až 4 písmena (`positional_slot_decoder.py`) | 96 až 100 % rozluštěno (`z = +41` až `+88`) | čistá nula (`z = −2,6` až `−3,0`) | Krátké voynichovské slovo nejsou 3 písmena latinky slepená z pevné tabulky začátků, středů a konců. |
| **Steganografie v jedné části slova** — 1 písmeno na slovo schované jen v příponě, jen v jádru, v prvním nebo posledním znaku; čteno zleva, zprava, hadovitě i po sloupcích (`stego_single_slot_decoder.py`) | 96 % rozluštěno (`z = +12` až `+43`), chytá i Vigenèra s periodou 2–20 a sloupce | čistá nula (`z = −1,3` až `+0,8`), perioda 2–20 plochá | V textu není schovaná pevná perioda (opakované heslo délky 2 až 20) ani prostý zápis po sloupcích, kde by zbytek slova byl jen mrtvá vata. |
| **Samotná úprava po odříznutí kmene** (`carrier_edit_decoder.py`, `sector_window_decoder.py`) | 93 až 96 % rozluštěno (`z = +36` až `+40`) | čistá nula (`z = −4,4` až `+1,8`) | Samotná obálka slova bez výběru kmene celé písmeno na slovo neunese — viz hned další oddíl (`I412`). |

---

## 3. Proč samotné předpony a přípony na 1 písmeno na slovo nestačí (`I412`)

Když vezmeme voynichovské slovo (třeba `qokeody` nebo `opchedy`) a rozdělíme ho na **nosný kmen** (`k`, `t`, `ch`, `sh`, `daiin`, `otey`, `ofchey`…) a **úpravu kolem něj** (předponu `qo- / o- / y- / d- / s-`, počet `e` a koncovku `-dy / -ey / -y / -aiin / -al / -ar`), ukáže měření podmíněné entropie (`FAKTA I412`):

- Samotná úprava po odečtení kmene a švu nese v jazyce B jen zhruba **1,8 bitu na slovo** (v jazyce A **1,36 bitu**), zatímco jedno latinské písmeno potřebuje v souvislém textu asi **4,1 bitu**.
- Samotná předpona a přípona tedy uvezou nejvýš asi **0,4 písmene na slovo** (`I412`). Pokud má jedno voynichovské slovo nést aspoň jedno písmeno otevřeného textu, samotná úprava na to kapacitně nestačí.
- Samotný výběr kmene má hrubou entropii kolem **6 bitů na slovo** (přesné číslo závisí na tom, kde se vede řez mezi kmenem a obálkou, a entropie tvarů ještě neznamená, že celých 6 bitů nese zprávu — část může být mechanika kola).

> ?? **Otevřená pracovní hypotéza:** Buď hlavní část zprávy vybírá i samotný kmen — anebo v řádku nečte každé slovo samostatně (část slov je vodicí posun po kole), případně teprve **spřažená dvojice `(kmen + úprava)`** tvoří homofon pro jedno písmeno.

Zároveň platí, že celá vícepísmenná slova napsaná na prstencích 1 a 3 (`daiin`, `otey`, `ofchey`, `otar`…) pokryjí v běžném textu jen zhruba **30 až 47 %** slov (dopočet v této relaci nad ZL). Zbylá nadpoloviční většina běžných slov (`chedy`, `shedy`, `qokeedy`, `qotedy`, `chdy`, `shdy`) stojí na **jediném znaku z abecední řady kola** (`k`, `t`, `p/f`, `d`, `s`, `l`, `r` nebo lavici `ch/sh`) obaleném předponou a koncovkou.

---

## 4. Pozorování na kole a začátcích odstavců (co drží a co je k ověření)

- **Po celém kruhu `0° → 360°` se při psaní řádku plynule nechodí:** V 72 variantách mapování kmenů na kolo (měření druhého vlákna, `carrier_stem_walk`) nevychází monotónní obíhání kola v řádku. Trojice z nuly prstence 3 (`daiin · otey · ofchey`) se v rukopise objevuje jak popředu (`|p|daiin · oteedy · opchedy` na `f66r.50`, `|p|daiin · qoteedy · opchey` na `f86v5.7`), tak pozpátku (`qopcheey · oty · daiin` na `f86v5.33`, `pcheey · qoty · daiin` na `f10v.1`).
- **Úvodní šibenice odstavce jako značka nasazení:** Na `f108v.20` začíná odstavec tvarem `|p|olkeedal` (`p` + středový nápis `olkeedal` z paprsku `195,8°`) a pokračuje `lotedaiin · otedy · opchedaiin · otshedy`. V celém přepisu ZL platí (dopočet v této relaci nad 880 odstavci začínajícími `p / t / k / f`), že po odříznutí této první odstavcové šibenice vyskočí shoda zbytku prvního slova se slovníkem uvnitř řádků ze **45,8 %** (403 z 880) na **73,9 %** (650 z 880; viz též `FAKTA A23`).
- **Dvě pozorování z této relace k přímému ověření očima (nejsou ve `FAKTA`):**
  1. Dva výseky široké 55° po směru hodin za oběma holými zobáčky `v` prstence 1 (`308,25°` a `195,5°`, dohromady 30,6 % kruhu) nesou 60,5 % zásahů vícepísmenných kmenů (`p = 0,033` proti přeskupeným kolům) — šířka výseče však byla vybraná až po pohledu na data, takže je pod prahem vícenásobného testování.
  2. Na skenu `data/scans/f57v.jpg` v oblouku `215°–235°` působí oba výskyty znaku `172` (prstenec 2 na `216,8°` a prstenec 3 na `233°`) výrazně tmavším inkoustem než okolí; jinde na kole je naopak jiný výskyt `172` velmi bledý. Nutno ověřit přímo očima RemoteFoxe na skenu.

---

## 5. Přepínání `-eody` a `-edy` na `f57r`, `f88v` a `f66r` — kde je zlom ostrý a kde se mísí

Na skenech ve vysokém rozlišení (`f57r.jpg`, `f66r_full.jpg`, `c_88v_and_89r.jpg`) je vidět, že přechod mezi tvary s `o` (`qokeody`, `sheody`) a bez `o` (`qokeedy`, `shedy`) nepíše jiná ruka ani dodatečný vpisek: sklon pera i hnědý inkoust jsou totožné a `o` v `-eody` je plnohodnotné kulaté písmeno v základním tahu řádku.

### A. Rub listu s kolem (`f57r`, registrováno jako `FAKTA I417`) — ostrý zlom na hranici odstavce

- **1. odstavec (`f57r`, řádky 1–5):** Všech **15 z 15** slov tohoto typu má uvnitř `o` (`sheody`, `qokeeody`, `qokeody`, `cheody`…).
- **2. odstavec (`f57r`, řádky 6–11, za čistou mezerou odstavce):** Týž písař píše týmž perem převážně bez `o` — jen **2 ze 17** slov mají `-eody`, zbytek je `shedy`, `sheedy`, `qokeedy`, `tedy`, `chedy`.

### B. Lékárnické nádoby v jazyce A (`f88v`) — zlom od 3. odstavce

- První dva odstavce nemají `-eody`, zatímco od začátku třetího odstavce (řádek 15 vedle třetí nádoby) naskočí ve stejném rukopise řada slov s `-eody`.

### C. List naproti kolu (`f66r`) — ostrý skok u `qor`, ale smíšený střed stránky

Dopočet druhého vlákna po 15 blocích sloupce `f66r` (dosud neregistrováno ve `FAKTA.md`; čísla řádků podle pozic bloků na straně, kde beztextové řádky značek posouvají lokusy od `.67` dál) ukázal **dvojí chování**:

- **Nahoře a dole je přepnutí čisté:** První dva bloky `rary` (`0 : 5`) a `sals` (`0 : 4`) nemají jediné `-eody`. Hned u třetího slova sloupce **`qor`** (řádek `f66r.54`, uprostřed souvislého 1. odstavce bez odstavcové mezery, `FAKTA I290`) naskočí `qokeeody qokeody qokeody` a blok má poměr **`7 : 1`** (`dary` `1 : 0`, `ykeol` na ř. 10–12 opět `0 : 5`; úplně dole `qolsa` `0 : 7` a `raral` `0 : 2`).
- **Uprostřed stránky ale bloková čistota nedrží:** V blocích `salf` (ř. 14–16, `1 : 3`), `fary` (`3 : 3`), `qotesy` (`1 : 0` v dlouhých tvarech, s kratšími `1 : 2` na `.65` a `2 : 2` na `.67`), `ykaly` (`4 : 3`), `doly` (`1 : 4`), `saiin` (`2 : 3`) a `qokal` (`1 : 2`) stojí tvary s `-eody` a `-edy` **vedle sebe v týchž řádcích** — a to i na stejném kmeni `sh-` (`sheody` na `.69` a `lsheody` na `.73` vedle `shedy`). Kresba dole přitom do řádků `.65–.81` vůbec nezasahuje (`.65–.67` je krátký 2. odstavec u `qotesy`, `.68–.81` je souvislý 3. odstavec od `ykaly`).

> ?? **Co z toho plyne poctivě:** Protože na `.69` a `.73` stojí vedle `shedy` i `sheody / lsheody`, nejde střed `f66r` vysvětlit prostou „mezipolohou disku, kde `k/t` bere `o` a `sh` ne“. Stejně vyšla i přímá kontrola 68 kliknutí v `disc_offset_unrotator.py` (Fáze 2B): když každému bloku dovolíme vybrat libovolný úhel vnitřního disku `3+4`, trefí 90,1 % slov na skutečném kole `f57v`, ale **89,3 % i na náhodně zpřeházeném vnitřním disku (`z = +0,54`)**. Volný úhel po blocích má příliš mnoho volnosti; co přesně řídí přepínání `-eody ↔ -edy` mezi čistými odstavci (`f57r`) a smíšeným středem (`f66r`), zůstává otevřené.

---

## 6. Zkouška odtočení odstavců a diferenciálního kroku (`disc_offset_unrotator.py`)

Čtyřfázový skript `scripts/analysis/agy_flow/disc_offset_unrotator.py` (dosud neregistrováno ve `FAKTA.md`) otestoval přímo hypotézu „1 slovo = 1 písmeno v kmeni na prstenci 2 při pootáčení disku mezi odstavci nebo bloky“ v 17písmenné středověké abecedě **včetně všech pěti samohlásek** (`a b c d e f g i l m n o p r s t u` — sjednocené `i/j`, `u/v/w`, `c/k/q`, `x/z → s`, `y → i`, bez němého `h`; zachová přes 98 % běžící latiny):

1. **Kontrolní brána prošla naplno:** Na zasazené latině rozsekané na 5 odstavců tvaru `f57r + f66r` (`376` slov), 15 bloků `f66r` (`289` slov vázaných na znaky sloupce) i 10 odstavců (`1 000` slov), v každém úseku pootočené o tajné kliknutí `0..16` a pokažené 5 % písařských chyb, našel slepý odtáčeč **15 z 15 posunů bloků** (`95,2 %` písmen, `z = +21,7` proti zamíchaným slovům, `+17,1` proti zpřeházenému prstenci 2) i **10 z 10 posunů odstavců** (`94,8 %`, `z = +49,7`). Stejně čistě prošel i diferenciální krok ručičky `(pos_t − pos_{t−1}) mod 17` (`96,3 až 100 %`, `z = +29,5` až `+57,1`).
2. **Mezi odstavci se vnější kmenový prstenec Caesarovsky neposouvá (`d = 0`):** Porovnání četností 17 kmenů mezi 1. a 2. odstavcem `f57r` (`cos = 0,945` na `d = 0` proti `≤ 0,630` pro `d ≠ 0`), na `f88v` (`0,943`) i mezi `rary+sals` a `qor` na `f66r` (`0,898`) sedí na normální nulové shodě dvou kusů textu se stejným slovníkem. To **vylučuje, že by se mezi odstavci posouvala samotná abeceda kmenů po obvodu prstence 2** (`k` se nemění v `t` ani `s` — `sheody` má dvojče `shedy`, `qokeody` má `qokeedy`), ale samo o sobě to neříká nic o tom, co se děje na vnitřním disku.
3. **Samotný kmen `1 slovo = 1 písmeno` je v rukopise čisté „ne“:** Ani po odtočení odstavců a bloků (`z = −2,9` až `+2,4`), ani jako diferenciální krok mezi sousedními slovy po prstenci 2 (`r2_ord_z = +0,4` až `+2,9`) nevychází v rukopise v žádném ze čtyř jazyků čitelný text — naráží to na místní opakování téhož kmene (`qokeeody · qokeody · qokeody · qokar` na `f66r.54`), kde samotný kmen vidí čtyřikrát totéž `k`.

### Bezprostřední další tahy (předáno k ověření)

1. **Mnoho-na-1 `(kmen + úprava) → 17 písmen`:** Nezahazovat koncovku ani kmen, aby `qokeeody`, `qokeody`, `qokar`, `sheody` a `shedy` zůstaly odlišné symboly (homofony), a otestovat mnoho-na-1 mapování ~50 nejčastějších dvojic do 17písmenné latinky se samohláskami proti zamíchaným slovům i proti limitu `word_link_bound`.
2. **Výběrové síto označených slov:** Otestovat, zda písmena otevřeného textu nenesou jen vybraná „označená“ slova (např. jen slova s `qo-`, jen slova se šibenicí `k/t/p/f` nebo jen slova na `-dy`), zatímco neoznačená slova mezi nimi (`daiin`, `dal`, `ar`, `ol`) jsou vodicí kroky po kole.
