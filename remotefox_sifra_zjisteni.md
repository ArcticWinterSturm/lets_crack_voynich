# Šifra: co o ní odhadujeme

Pracovní obraz šifry pro RemoteFox, stav k 12. 10. 2026 večer. Ne seznam pokusů (ten je v [zápisech pokusů](remotefox_analyza_kola_pokusy.md) a v `docs/FAKTA.md`), ale co z nich plyne pro stroj: co víme, co odhadujeme, co padlo, kde to stojí. Čísla jsou z FAKTA, kódy v závorkách.

## Axiomy

- Kolo na f57v je šifrovací pomůcka. Není to generátor; text nese obsah. Otázka je jen, jak se tím šifruje a kde obsah sedí.
- Slova na sebe nenavazují, protože to šifra z konstrukce smazala. Co prosakuje, je šev (konec slova před → začátek slova) a stavba slova (začátek, jádro, koncovka).

## Co stroj po řádku dělá (změřené)

1. **Stav se mění po slovech a na novém řádku začíná znovu** (I95, I96). Slova s `e` stojí u začátku řádku, slova s rodinou `a` u konce (33 → 52 %); uvnitř obou skupin `k` u začátku a `t` u konce (27 → 38 %), všechny tři ruce. Nula s přeházeným řádkem to nedá. Na kole leží totéž: `e` za čarou začátku, `a` před ní, `k` před `t`.
2. **Dvě nezávislé složky stavu.** Hrubá (třída slova, `e` → `a`) a jemná (počítadlo po řádku, `k` → `t`). Jemná se při změně třídy nenuluje a jde s místem v řádku, ne s během třídy (I101).
3. **Šev** (konec slova před → začátek slova, 0,26 bitu u rukou 2 a 3). Slovo je výstup svého stavu a posledního znaku slova před; přechod mezi stavy sám nic nenese, třída slova před nepřidá nad šev nic (Moore, ne Mealy; I101).
4. **Písmeno navíc na začátku řádku** nastavuje první slovo stejným směrem jako šev, ale ostřeji a nikdy před `q` (I99). Je tam proto, že na začátku řádku není slovo před, kterým by se nastavilo.
5. **Řádek má vlastní barvu** (I110): podíl rozptylu smyček vysokého znaku mezi řádky 0,19/0,19/0,17 proti 0,14/0,13/0,12 u slov přeházených napříč řádky (ruky 1/2/3, z +7/+11/+13), u počtu `e` z +5/+3/+6,5. A uvnitř řádku drží jádro jako číslo (smyčky × počet `e`) vazbu mezi slovy do vzdálenosti dvou až čtyř slov, nad to, co dá šev a místo v řádku (0,04 až 0,05 bitu). Tedy něco se nastavuje po řádcích a něco pomalu uvnitř řádku; po slovech se nemění všechno.

## Co je ve slově klíč a co obsah (odhad)

- **Klíč:** začátek slova a vysoký znak. Vázané na šev (první glyf 0,19 bitu, začátek 0,08, délka 0,05, smyčka 0,04) a na místo v řádku (I103).
- **Nejmíň vázané, kandidáti na obsah:** poslední glyf (0,009 bitu se švem), počet `e` (0,006), koncovka (0,02).
- **Ale obsah není jedno písmeno na slovo v pořadí slov** (I108): proudy posledních glyfů, koncovek, počtu `e` i jádra mají po nejlepší záměně stejné bity jako přeházené, ve všech rukách i po skupinách řádků se stejným prvním znakem. Pokud je obsah v jádru, nese ho jádro jako celek (číslo, víc písmen), ne po jednom písmenu za slovo; nebo se klíč mění po řádcích tak, že přes řádky nic nejde (bod 5 výš tomu nahrává).
- **Uvnitř slova je u vysokého znaku řez** ostřejší než mezera (I105): přes mezeru si text drží 5,8 % entropie dalšího glyfu (to je šev), přes `a` 2,2 %, `sh` 3,4 %, `t` 3,7 %, `k` 4,3 %. Co stojí před vysokým znakem a co za ním, je skoro nezávislé.

## Čtení znaků (odhad, zčásti změřené)

- `ch` se chová jako `ee` nebo `e` (dvojče v knize u 41–42 % výskytů), `sh` jako `ee`/`e` s něčím navíc, co se jako žádný glyf nepíše a táhne slovo k začátku řádku (I107). `eye` se v knize nepíše.
- Vysoký znak v lavici (`ckh`, `cth`) je vysoký znak, který si nese `e`: slova s ním stojí mezi slovy s `e` a slovy s holým vysokým, drift po řádku mají jako holé (I106). Tři čtvrtiny mají v knize dvojče s holým vysokým (`chckhy` ↔ `chky`); `e` sedí spíš za vysokým než před ním.
- `c` jako písmeno neexistuje; na kole je šestnácté místo řady `e` jen za předpokladu, že `c` = `e` (stejná úvaha, žádné nezávislé potvrzení).
- `q` na kole není a po písmenu navíc nikdy nestojí.

## Co padlo (nevracet se)

- Žádný text knihy není jazyk přepsaný znak za písmeno: sloupec f66r (19 jazyků, I92), střed kola (I97), prstence (I98), 126 kruhů, paprsků a popisků (I102).
- Řada jako abeceda po pořádku s otáčením podle švu, místa, čtvrtiny nebo písmene navíc (7040 hypotéz) f66r ani ruku 1 nečte (I109, I93).
- Nastavení kola znakem a čtení položky slovo vedle znaku nevyrábí, na listech ani v knize (825 teorií, I100).
- Přechodový graf středu není krok stroje (I101).
- Znaky před řádky na f49v, f76r a f66r neříkají nic o prvním slově ani o celém řádku (I99, I104). Nejsou to písmena navíc napsaná zvlášť.
- Čtvrtina kola jako stav tažený slovy před (I95: je to místo v řádku, ne stav).

## Kde to stojí

Stroj: po řádcích nastavení (barva řádku), uvnitř řádku pomalý stav držící několik slov, hrubá třída jdoucí dopředu, jemné počítadlo, šev. Slovo: rám (začátek, koncovka) + jádro (vysoký znak a běh `e`), rám je z větší části klíč. Obsah: nejspíš v jádru jako celku nebo v tom, co řádek nastavuje; ne písmeno za slovo.

Nejbližší kroky: dopočítat barvu řádku a profil po vzdálenostech pro ruky 2, 3 (běží na VPS); pak podle toho buď hledat, co řádek nastavuje (písmeno navíc, první slovo, délka řádku), nebo brát jádro jako číslo a hledat, co ta čísla dělají po řádku.
