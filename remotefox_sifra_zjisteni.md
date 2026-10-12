# Šifra: co o ní odhadujeme

Pracovní obraz šifry pro RemoteFox, stav k 12. 10. 2026 v noci. Ne seznam pokusů (ten je v [zápisech pokusů](remotefox_analyza_kola_pokusy.md) a v `docs/FAKTA.md`), ale co z nich plyne pro stroj: co víme, co odhadujeme, co padlo, kde to stojí. Kódy jako I95 jsou řádky v `docs/FAKTA.md`, kde je každé číslo i se skriptem.

## Slovníček, aby byla čísla čitelná

- **Nula.** Text, ve kterém měřený jev být nemůže, aby bylo s čím srovnat. Nejčastěji: vezmu každý řádek a jeho slova náhodně přeházím. Slova zůstanou stejná, jen stojí jinde. Pak změřím totéž na přeházených řádcích, stokrát. Když skutečný text dá něco, co přeházený nedá nikdy, dělá to pořadí slov, ne slova sama. „Nula držící šev“ je jemnější: prohazuje slova jen mezi místy, kde stojí slovo se stejným prvním a posledním znakem, takže zachová vazbu konec slova → začátek dalšího a ukáže, co je nad ni.
- **z.** Kolikrát je skutečná hodnota dál od průměru nuly, než nula sama kolísá. z +2 je hrana, z +10 je jistota, z +0,5 je nic.
- **Bit.** Kolik nejistoty o jedné věci ubere znalost jiné věci. Když poslední znak slova před říká o prvním znaku slova 0,26 bitu, znamená to, že když ho znám, zbyde mi na uhodnutí prvního znaku o čtvrt bitu míň práce; 0 bitů je „neříká nic“, 1 bit je „ubere půlku možností“.
- **Šev.** Vazba konec slova → začátek dalšího slova. Po `-o` přichází `r`, `l`, `d`; po `-y` skoro nikdy `a`. Tohle šifra nesmazala, proto se měří.
- **Rám a jádro.** Slovo rozdělené na tři kusy: začátek (`qo`, `o`, `d`…), jádro (vysoký znak `k`/`t`/`p`/`f` a běh `e` za ním) a koncovka (`y`, `dy`, `aiin`, `ol`…). Rám = začátek + koncovka.
- **Vysoký znak, smyčky.** `k`, `t`, `p`, `f`. `k` a `f` mají jednu smyčku, `t` a `p` dvě.
- **Lavice.** `ch` a `sh`, a vysoký znak vepsaný do lavice: `ckh`, `cth`, `cph`, `cfh`.
- **Třída slova.** Co slovo má: E = má `e`, nemá rodinu `a` (`a`, `aiin`, `ar`, `al`, `am`); A = naopak; EA = obojí; N = nic z toho. Odpovídá tomu, co leží ve čtvrtinách kola.
- **Drift.** Něco, co roste nebo klesá po řádku: třeba podíl `t` mezi `k` a `t` je na začátku řádku 27 % a na konci 38 %.
- **Místo v řádku.** Kolikáté slovo v řádku to je, případně ve které čtvrtině řádku.

## Axiomy

- Kolo na f57v je šifrovací pomůcka. Není to generátor; text nese obsah. Otázka je jen, jak se tím šifruje a kde obsah sedí.
- Slova na sebe nenavazují, protože to šifra z konstrukce smazala. Co prosakuje, je šev a stavba slova (rám, jádro).

## Co stroj po řádku dělá (změřené)

1. **Stav se mění po slovech a na novém řádku začíná znovu** (I95, I96). Slova s `e` stojí u začátku řádku, slova s rodinou `a` u konce (podíl slov s `a` 33 % na druhém slově, 52 % na předposledním); uvnitř obou skupin `k` u začátku a `t` u konce (27 → 38 %), všechny tři ruce stejně. Nula s přeházenými řádky to nedá nikdy. Na kole leží totéž: slova s `e` za čarou začátku, s `a` před ní, `k` před `t`.
2. **Dvě nezávislé složky stavu.** Hrubá (třída slova, `e` → `a`) a jemná (počítadlo po řádku, `k` → `t`). Jemná se při změně třídy nenuluje: jde s tím, kolikáté slovo v řádku to je, ne s tím, kolikáté je ve své třídě (I101).
3. **Šev** (0,26 bitu u rukou 2 a 3). Slovo je dané svým stavem a posledním znakem slova před; třída slova před k tomu nepřidá nic (I101). Jinými slovy: výstup závisí na stavu, ne na přechodu mezi stavy.
4. **Písmeno navíc na začátku řádku** (`d`, `s`, `y`, `p` přilepené na první slovo) nastavuje první slovo stejným směrem jako šev, ale ostřeji, a nikdy před `q` (I99). Je tam proto, že na začátku řádku není slovo před, kterým by se nastavilo.
5. **Řádek má vlastní barvu** (I110). Řádky se liší v tom, kolik mají slov s dvěma smyčkami a kolik `e`, víc než kdyby se slova rozházela napříč řádky (u smyček z +7, +11, +13 v rukách 1, 2, 3). A uvnitř řádku si jádro jako číslo (smyčky × počet `e`) drží vazbu mezi sousedními slovy na dvě až čtyři slova, i když nula drží šev i místo v řádku (0,04 až 0,05 bitu). Tedy: něco se nastavuje po řádcích, něco drží uvnitř řádku několik slov; po slovech se nemění všechno.

## Co je ve slově klíč a co obsah (odhad)

- **Klíč:** začátek slova a vysoký znak. Jsou vázané na šev (první znak 0,19 bitu, začátek 0,08, délka 0,05, smyčky 0,04) a na místo v řádku (I103).
- **Nejmíň vázané, tedy kandidáti na obsah:** poslední znak (0,009 bitu se švem), počet `e` (0,006), koncovka (0,02).
- **Ale obsah není jedno písmeno na slovo v pořadí slov** (I108). Z textu jsem udělala proud, kde za každé slovo stojí jen jeho koncovka (nebo poslední znak, nebo počet `e`, nebo jádro), a hledala záměnu na písmena osmi jazyků. Nic: po nejlepší záměně vychází stejně jako na přeházeném proudu, ve všech rukách i jen na řádcích se stejným prvním znakem. Pokud je obsah v jádru, nese ho jádro jako celek (číslo, víc písmen naráz), ne jedno písmeno za slovo. Nebo se klíč mění po řádcích tak, že přes řádky nic nejde; bod 5 výš tomu nahrává.
- **Uvnitř slova je u vysokého znaku řez** ostřejší než mezera (I105). Měřila jsem, kolik si text pamatuje přes jeden znak: jak moc znak před `k` pomůže uhodnout znak za `k`. Přes mezeru mezi slovy si pamatuje 5,8 % (to je šev), přes `a` 2,2 %, `sh` 3,4 %, `t` 3,7 %, `k` 4,3 %. Co stojí před vysokým znakem a co za ním, je skoro nezávislé.

## Čtení znaků

- **Holé `c` není `e` na místě `e`, je to načatá lavice** (I111). V odstavcích je holých `c` 110; 48 % stojí na začátku slova a 64 % těsně před `t` nebo `k`, nikdy skoro za `e`. Jeho okolí je nejblíž okolí `cth` (vzdálenost 0,32), ne `e` (0,65; vzorek `e` proti sobě samému 0,07). Tedy přesně tvoje úvaha o tahu: je to první tah lavice kolem vysokého znaku, kterému chybí druhý tah, `ct…` je načaté `cth`. Jako samostatné písmeno `c` neexistuje.
- **`e` na kole.** RemoteFox na skenech (12. 10. v noci): holé `c` na začátku slova je v náhodném vzorku vždycky buď kus `ch`/`sh`/`cXh`, nebo `e`, nikdy třetí věc; to sedí s I111. Znak na šestnáctém místě řady je ale úplně jiný tah: má blízko k `e`, od `c` i od `e` je ale asi stejně daleko. Takže jistě je `e` na kole jen uvnitř slov prstenců 1 a 3 (`okees`, `okeey`, `lkeeol`, `chedaiin`); jestli ho má řada sedmnácti jako samostatný znak, jisté není, místo 16 je vlastní tah.
- **`ch`** se chová jako `ee` nebo `e`: když ho ve slově rozepíšu, u 41–42 % výskytů to slovo v knize existuje (`chedy` → `eeedy`, `eedy`) (I107). **`sh`** také jako `ee`/`e`, ale s něčím navíc: `eye` se v knize nikdy nepíše a slova se `sh` stojí v řádku výrazně vpředu. Ta kudrlinka na `sh` je značka, ne písmeno; z textu se nepozná, které (dvojčata má jen s `s` a `d`).
- **Vysoký znak v lavici** (`ckh`, `cth`) je vysoký znak, který si nese `e`: slova s ním stojí v řádku mezi slovy s `e` a slovy s holým vysokým, a `cth` proti `ckh` roste po řádku stejně jako `t` proti `k` (I106). Tři čtvrtiny výskytů mají v knize dvojče s holým vysokým (`chckhy` ↔ `chky`). Jestli je to `eke`, nebo `kee`, text neřekne: `e` se před vysoký znak skoro nepíše.
- **`q`** na kole není a po písmenu navíc nikdy nestojí.

## Co padlo (nevracet se)

- Žádný text knihy není jazyk přepsaný znak za písmeno: sloupec f66r (19 jazyků, I92), střed kola (I97), prstence (I98), 126 kruhů, paprsků a popisků (I102).
- Řada sedmnácti jako abeceda po pořádku, s otáčením podle švu, místa, čtvrtiny nebo písmene navíc: 7040 kombinací, f66r ani ruku 1 nečte (I109, I93).
- Nastavit kolo podle znaku a přečíst položku: 825 způsobů, žádný nevyrábí slovo vedle znaku, na listech ani v knize (I100).
- Přechodový graf ve středu kola není krok stroje: skoky mezi třídami jsou jako v nule (I101).
- Znaky před řádky na f49v, f76r a f66r neříkají nic o prvním slově ani o celém řádku (I99, I104). Nejsou to písmena navíc napsaná zvlášť.
- Čtvrtina kola jako stav, který táhnou slova před: ne, je to místo v řádku (I95).

## Kde to stojí

Stroj: po řádcích nastavení (barva řádku); uvnitř řádku pomalý stav držící dvě až čtyři slova; hrubá třída jdoucí dopředu; jemné počítadlo; šev. Slovo: rám (začátek, koncovka) + jádro (vysoký znak a běh `e`); rám je z větší části klíč. Obsah: nejspíš v jádru jako celku nebo v tom, co řádek nastavuje; ne písmeno za slovo.

Nejbližší krok: zjistit, co řádek nastavuje. Kandidáti, které už máme změřené zvlášť: písmeno navíc na začátku, první slovo, délka řádku, místo řádku v odstavci. Test je stejný jako u barvy řádku: podíl smyček a `e` v řádku proti každému z nich, s nulou přeházených řádků.
