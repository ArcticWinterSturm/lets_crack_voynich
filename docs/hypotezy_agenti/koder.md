# Kodér: kde může sedět zpráva a jak ji hledat (2. 10. 2026)

Pohled teorie informace a kryptoanalýzy. Předpoklad zadání: za textem je běžný jazyk a kodér, který zvládne písař z hlavy (jedna až dvě malé tabulky, jedna až dvě operace na jednotku, stav viditelný na stránce nebo udržitelný v hlavě, volné volby „kostkou“). Čísla jsou z `VLASTNOSTI.md` a `docs/FAKTA.md`; kde počítám sám, je to označeno jako **odhad**. Nic jsem nespouštěl. Tabulky v příkladech jsou vymyšlené pro ukázku, ne nalezené.

Značení: slovo = Voynichovo slovo; jednotka = kus otevřeného textu (písmeno, slabika, slovo); ρ = podíl slov, která nesou zprávu; g = vzájemná informace sousedních jednotek otevřeného textu.

## A. Co plyne z faktů 3 a 4 dohromady

### A1. Základní nerovnost

Dekodér z hlavy je funkce `u = d(slovo, viditelný stav)` s popisem v desítkách položek. Proud `u` je pak otevřený text sám (nebo jeho zobrazení) a nese jeho závislosti v plné síle. Soukromá náhoda (kostka, homofony) pravou vzájemnou informaci nesnižuje, jen ji schová před odhadem, který počítá s celými slovy. Po sloučení slov do tříd dekodéru se vrátí. Proto platí:

- Kodér, který zachovává pořadí a píše jednotku do přihrádky, přenese do proudu té přihrádky závislost ρ² · g (obě sousední místa musí být nosná).
- Projekt změřil proud písmen 44 jazykových skupin: g = 0,28–0,93 bitu na vzdálenost 1, 0,09–0,33 na 2, 0,03–0,13 na 3. Proud slov: [held-out zisk](../archiv/EXPERIMENTY_do_2026-10-29.md#pomaha-predchozi-slovo-hadat-dalsi-zisk-slova) medián 0,25, minimum 0,020.
- Voynich: všech 81 políček „část → část“ na vzdálenost 2–4 leží v −0,020 až 0,017; na vzdálenost 1 je nenulový jen konec → začátek (0,03–0,11) a ten řídí znak, ne slovo (D5).

Z toho: písmenový proud v kterékoli jedné přihrádce má ρ ≤ √(0,02 / 0,28) = **0,27**. Slovní proud má ρ ≤ √(0,005 / 0,25) = **0,14** pro typický text a ρ ≤ 0,5 pro nejméně návazný text z 503.

Citlivost se dá zvednout. Pro tabulku k × k nad N = 30 000 dvojic je nulové očekávání vzájemné informace (k − 1)² / (2N ln 2): pro k = 5 je to 0,0004 bitu se směrodatnou odchylkou 0,00014; pro k = 16 je to 0,005 ± 0,0005 (**odhad**). Sdružený test přes celý rukopis tedy vidí závislost od 0,002 bitu a strop klesne na ρ ≤ √(0,002 / 0,28) = **0,085**.

### A2. Kam se poděje redundance

Písař z hlavy neumí komprimovat. Latina má asi 4,0 bitu na písmeno bez kontextu a 1,5–2 bity s kontextem; rozdíl se musí někde objevit jako závislost. Jsou jen čtyři cesty, jak ho neukázat:

1. **Klíč dlouhý jako zpráva.** Z hlavy nejde, leda je klíč vidět na stránce (předchozí slovo, řádek nad, značka řádku). Pak ho vidí i útočník a závislost se vrátí po podmínění klíčem.
2. **Zničit pořadí před šifrováním.** Hesla bez vět v náhodném pořadí. Pak g = 0 a žádná statistika pořadí nemá co najít.
3. **Zředit.** Zpráva jen v malém podílu míst, zbytek zvyk.
4. **Rozprostřít** jednotku přes vzdálená slova. Vzdálenosti 2–12 a svislý i šikmý směr jsou změřené nuly (F16, E15), takže zbývá jen krok delší než 12 slov mimo mřížku řádků. To z hlavy nejde.

### A3. Co říkají šev, shluky a počasí archu

- **[Šev](../../VLASTNOSTI.md#sev-mezi-slovy)** (konec → začátek dalšího slova, dopředný, platí i pro slova s jedním výskytem, totéž slovo má `qo-` po `-y` v 52 % a jinak v 17 %): předpona není vlastnost slova, ale místa. Přihrádka předpony (1,41 bitu) je tedy buď zvyk, nebo kanál klíčovaný viditelným stavem. Slovníkový obsah nenese.
- **Koncovka** se u téhož jádra střídá v jednom řádku (P3) a jde za archem (H4, H9). Jádro o ní ví 0,85 z 2,24 bitu. Volných zbývá asi 1,4 bitu a z nich 0,07–0,2 bere arch.
- **Shluky jader** (kostry slov se shlukují 1,5–1,7, H8): jádro nemůže být písmeno ani slabika pod pevnou tabulkou, protože četnosti písmen jsou v blocích po 200 slovech stálé (šifra s pevným klíčem 0,9–1,0). Jádro je buď jednotka velikosti slova (téma), nebo zvyk s pomalým stavem, nebo tabulka, která se mění po arších.
- **[Opakované řady 4 slov](../archiv/EXPERIMENTY_do_2026-10-29.md#opakovane-rady-tri-az-sesti-slov) 0–5,6 z 1000** proti mediánu 87: pevné zobrazení slova na slovo je vyloučené. Klíč s n stejně častými hodnotami sníží počet opakování n-krát; z mediánu 87 pod 5,6 je třeba n ≥ 16, z pátého percentilu (14) stačí n ≥ 3.
- **Řetězce 16 znaků se opakují jako v textech**: náhoda není na úrovni znaků. Volí se celé slovo nebo celá přihrádka.

### A4. Rozpočet po kanálech

| kanál | hrubá kapacita (bit/slovo) | co je změřeno | strop pro zprávu se zachovaným pořadím | strop pro zprávu bez pořadí |
|---|---|---|---|---|
| jádro | 5,26 | jádro → jádro ≈ 0 na 1–4; shlukuje se | 0,27 × 5,26 = **1,4**; po sdruženém testu 0,45 | asi 5 |
| koncovka | 2,24 (při známém zbytku 1,4) | proud koncovek 0,03 (písmena ≥ 0,22); počasí archu | **0,4–0,6** | asi 1,2 |
| předpona | 1,41 | jen šev 0,03–0,11 | **0,4**; s klíčem ze švu až 1,3 (rodina 4) | 0 (je to vlastnost místa) |
| [volné tvary](../archiv/EXPERIMENTY_do_2026-10-29.md#2-volne-varianty-dva-tvary-jedno-pismeno) `k/t`, `ch/sh`, `ain/aiin` | 0,6–0,9 (**odhad**: gallows v 43–54 % slov × entropie 0,91–0,98, `aiin` 0,1–0,16, zbytek `ch/sh`) | žádný kód pevné délky 3–8 (B8); setrvačnost 62,5 proti 57,5 % (B3) | **≤ 0,9**, jen kód proměnné délky | totéž |
| místo: mezery | asi 0,1 (**odhad**: volitelná mezera u 10–15 % slov × 0,77 bitu) | 94–96 % mezer dáno okolím | **≤ 0,1** | totéž |
| místo: začátek řádku | asi 0,1–0,2 | písmeno navíc dané následujícím znakem z 0,63–0,80 bitu; vazba jen o řádek | **≈ 0** jako proud; možný jako klíč (rodina 3) | — |
| řídká místa | ρ × 9 | proud vzácných slov 0,000 (F13) | značená místa: **vyloučeno** tam, kde se zkoušelo; neznačená: 0,14 × 9 = **1,3** | — |
| dlouhý dosah (arch) | asi 20 bitů na arch | 52 archů | **0,02** | — |

Součet pro zprávu, která drží pořadí: nejvýš asi **1–1,5 bitu na slovo**, tedy 0,25–0,35 písmene na slovo, v celém rukopise 10–13 tisíc písmen (asi 2 000 latinských slov). Po sdruženém testu s citlivostí 0,002 bitu by strop byl 0,35 bitu na slovo, asi 3 000 písmen. Plnou rychlostí (5–7 bitů na slovo) projde jen zpráva bez pořadí: pytel hesel.

## B. Rodiny kodérů

Pořadí podle toho, jak snadno by to dělal písař 15. století. U každé je řečeno, jak stojí proti měřením. Příklad: „Recipe radicem ireos et coque in aqua pluviali donec tertia pars consumatur“.

### 1. Zkratka nad heslovitým textem, koncovka volná

**Stav.** Poslední znak předchozího slova; [obliba koncovek na archu](../../VLASTNOSTI.md#stranka-arch-podoby-a-a-b).
**Vstup.** Text zbavený funkčních slov (vypadne `et`, `in`, `donec`); hesla bez větného pořadí.
**Tabulky.** A (první písmeno → přihrádka gallows, 8 tříd): `c g q → k`, `r l → t`, `p b f → p`, `a e o u → nic`, `i → l`, `t d → lk`, `s x → lt`, `m n → f`. B (druhé písmeno → střed): `a → ch`, `e → e`, `i → ee`, `o → sh`, `u → che`, `r l → she`, jiná souhláska `→ ched`. C (poslední písmeno → trojice koncovek): `a e → y dy edy`; `i o u → ey eey eedy`; `m n → ain aiin am`; `s → ol al l`; ostatní `→ ar or r`.
**Výstup.** A + B + jedna koncovka z trojice (ta, která sedí k dalšímu slovu a k oblibě archu); `o-/qo-` před gallows podle švu.
**Příklad.** recipe `tedy`, radicem `qotchaiin`, ireos `lsheol`, coque `okshedy`, aqua `chedy`, pluviali `psheey`, tertia `olkedy`, pars `pchol`, consumatur `okshor`. `coque` a `consumatur` mají stejné jádro: čtenář musí recept znát.
**Rychlost.** Jedno heslo na slovo; pevně dané asi 3 + 2,8 + 2,3 = 8 bitů, tedy 2 písmena na slovo z průměrných 5,5 (**odhad**).
**Dekodér.** Tři tabulky a znalost oboru; je to paměťová pomůcka, ne jednoznačný zápis.
**Proti měřením.** `head_ciphers.py` dal 16 z 21, ale jen nad zamíchaným seznamem. [Skutečné seznamy a recepty návaznost mají](../archiv/EXPERIMENTY_do_2026-10-29.md#maji-skutecne-seznamy-a-tabulky-navaznost-slov) (0,13–0,56, F11). Rodina tedy potřebuje, aby pořadí hesel bylo náhodné, a to žádný z 503 textů nemá.
**Test.** Shoda třídy koncovky u vzácných jader. Jednotky: dvojice výskytů téhož jádra s 2–6 výskyty a délkou ≥ 3 znaky. Statistika: podíl dvojic, jejichž koncovky padnou do stejné třídy, při nejlepším dělení 16 koncovek do 5 tříd (hledat dělení na polovině dat, měřit na druhé). Zpráva: ≥ 0,7 (slovo určuje poslední písmeno). `gen_d`: totéž hledání dá asi 0,3–0,4. Rozhodující je ale vnější kotva (oddíl C).

### 2. Nosná slova značená volným tvarem, zbytek výplň

**Stav.** Žádný; výplň se píše zvykem jako v `gen_d`.
**Vstup.** Písmeno.
**Tabulka.** Písmeno → koncovka (16 položek, abeceda stažená na 16): `e → y`, `i → aiin`, `a → edy`, `u → ol`, `t → ain`, `s → ar`, `r → dy`, `n → ey`, `o → or`, `m → al`, `c → eey`, `l → eedy`, `p → am`…
**Výstup.** Nosné slovo má gallows `t`, výplň má `k` nebo žádné gallows.
**Příklad.** RECIPE: `qokeedy` **`otdy`** `chedy qokain shedy` **`oty`** `ol` **`qoteey`** `chey daiin okal` **`otaiin`** `shedy qokedy` **`otam`** `chol` **`qoty`**.
**Rychlost.** Podíl slov s `t` je asi 0,18 (**odhad**: gallows 43–54 % × `t` 33–42 %), tedy 0,18 písmene na slovo, v rukopise asi 6 800 písmen.
**Dekodér.** Pravidlo značky a tabulka 16 položek.
**Proti měřením.** ρ = 0,18 je pod stropem 0,27 pro neznačený proud. Vybraný proud ale nikdo neměřil. Proti mluví B1 (okolí `k` a `t` podobné z 0,965–0,989) a B4 (podíl `aiin` [jde za rukou](../../PISARI.md)).
**Test.** Pro každý dvojtvar (`k/t`, `ch/sh`, `ain/aiin`, `e/ee`, `o/qo`, `p/f`) a obě polarity vybrat podposloupnost slov s danou hodnotou a spočítat held-out zisk koncovky (a prvního znaku jádra) z předchozího prvku podposloupnosti. Srovnání: 1000 náhodných podposloupností téže velikosti z týchž řádků. Zpráva: ≥ 0,2 bitu. Výplň: 0 ± 0,01. Totéž pro dalších asi 50 viditelných predikátů (slovo po značce řádku, slovo před `-m`, délka ≥ 7…); je to zobecnění F13.

### 3. Klíč řádku psaný značkou na jeho začátku

**Stav.** Řada r tabulky pro celý řádek; volí se volně, jen ne stejná jako nad ním (to je E12). Značka (`y s d o q` nebo nic) je klíč psaný otevřeně.
**Vstup.** Slovo otevřeného textu, zkrácené jako v rodině 1.
**Tabulka.** Tabulka A jako kruh `nic k t p l lk lt f`; značka určí posun (`nic` 0, `y` 1, `d` 2, `s` 3, `o` 4, `q` 5).
**Výstup.** Jako v rodině 1, jen přihrádka gallows posunutá o r.
**Příklad.** `recipe` (r → `t`): v řádku bez značky `tedy`, v řádku `y` posun 1 → `pedy`, v řádku `d` posun 2 → `ledy`. Stejná fráze vyjde stejně jen v řádcích se stejnou značkou.
**Rychlost.** Jako rodina 1, ale nad souvislým textem: 2 písmena na slovo.
**Dekodér.** Tabulka A a 6 posunů.
**Proti měřením.** Vysvětluje reset na konci řádku (E1) a vyhýbání se stejnému znaku pod sebou. Značek je účinně asi 6, opakované řady sníží z 87 na 14, ne pod 5,6; zisk slova z 0,25 nejvýš na 0,04. Projde jen s neobvykle málo návazným textem. Proti: písmeno navíc je z 0,63–0,80 bitu dané následujícím znakem (`y` před `t` v 93 %), což vypadá na pravopis, ne na klíč.
**Test.** Vzájemná informace mezi značkou řádku a prvním znakem jádra u slov na 3. a dalším místě řádku (první dvě slova vynechat kvůli E14), nad nulou získanou zamícháním značek mezi řádky téže stránky. Zpráva s posunem: 0,1–0,5 bitu. Zvyk: 0 ± 0,002. Druhý test: poměr četnosti společných řad 3 slov mezi dvojicemi řádků se stejnou a s různou značkou (při stejné vzdálenosti stránek). Zpráva: ≥ 5. Zvyk: 1.

### 4. Autoklíč ze švu

**Stav.** Poslední znak předchozího slova, g ∈ {`y`, `n`, `l`, `r/s`, jiné}. Koncovku si písař volí volně, čímž sám losuje klíč pro další slovo a píše ho otevřeně.
**Vstup.** Číslice 1–5; písmeno = dvě číslice ze čtverce 5 × 5 (řádek 1: `e i a u t`, 2: `s r n o m`, 3: `c l p d q`, 4: `b g f h x`).
**Tabulka.** 5 řad × 5 začátků. Po `y`: 1 `qo`, 2 `o`, 3 `ch`, 4 `d`, 5 `a`. Po `n`: 1 `ch`, 2 `o`, 3 `d`, 4 `a`, 5 `qo`. Po `r/s`: 1 `a`, 2 `ch`…
**Výstup.** Začátek slova podle tabulky, zbytek slova zvyk.
**Příklad.** R = (2,2), E = (1,1), začátek řádku se čte jako řada `y`: `okeedy` (2) `otain` (2; končí `n`) `chedy` (1 po `n`) `qokal` (1 po `y`). Nejčastější číslice 1 dá právě `qo` po `-y` a `ch` po `-n`, tedy tvar tabulky D15.
**Rychlost.** Nejvýš 1,3 bitu na slovo; jedno písmeno na dvě slova.
**Dekodér.** Tabulka 5 × 5 začátků a čtverec.
**Proti měřením.** Bez podmínění klíčem je začátek → začátek nula, i když zpráva existuje (klíč je náhodný a nezávislý), takže F17 tuhle rodinu nevylučuje. Čistá permutační tabulka ale žádá, aby seřazený profil pravděpodobností začátků byl po každém konci stejný; D15 dává vrcholy 31 % (po `y`), 41 % (po `n`), 43 % (po `s`), 24 % (po `r`), což stejný profil není. Čistá podoba je tím skoro vyřízená, zbývá podoba se šumem.
**Test.** (a) Shoda profilů: seřadit p(začátek | poslední znak) sestupně pro každou řadu, změřit Jensenovu–Shannonovu vzdálenost mezi řadami proti bootstrapu. Čistý autoklíč: 0 (šum vzorku asi 0,001 bitu). Zvyk: libovolné. (b) Odklíčování: pro každou řadu hledat permutaci začátků (5 řad × 7! možností, stoupáním), která maximalizuje vzájemnou informaci odklíčovaného proudu na vzdálenost 1 a 2; měřit na odložené polovině. Zpráva: ≥ 0,1 bitu a rozdíl mezi sudým a lichým zarovnáním. `gen_d` a text zamíchaný v řádku: 0 ± 0,01.

### 5. Délka běhu ve volném tvaru

**Stav.** Počítadlo do nejvýš asi 20.
**Vstup.** Písmeno s pořadím četnosti i (`e` 1, `i` 2, `a` 3, `u` 4, `t` 5, `s` 6, `r` 7, `n` 8, `o` 9, `m` 10, `c` 11, `l` 12, `p` 13…).
**Tabulka.** Jen pořadí písmen.
**Výstup.** i − 1 slov s `ch` a pak jedno se `sh` (počítají se jen slova, která `ch/sh` mají); slova sama jsou zvyk.
**Příklad.** RECIPE = běhy 7, 1, 11, 2, 13, 1: šest `ch`-slov a `sh`-slovo; hned `sh`-slovo; deset `ch` a `sh`; a tak dál. Celkem 35 slov s `ch/sh` na 6 písmen.
**Rychlost.** Asi 0,15 písmene na slovo s tímto znakem; v rukopise 1–2 tisíce písmen (**odhad**).
**Dekodér.** Pořadí abecedy.
**Proti měřením.** B8 testoval jen kód pevné délky, B3 jen shodu sousedů. Délky běhů nikdo neměřil. Proti: `ch/sh` se na začátku stránky volí jinak (B8) a volba má setrvačnost, jakou má ruka.
**Test.** Pro každý dvojtvar a obě polarity: posloupnost délek běhů mezi výskyty značeného tvaru; vzájemná informace sousedních délek (délky ≥ 12 sloučit). Zpráva: 0,28–0,93 bitu, protože běh je písmeno. Zvyk: geometrické rozdělení a 0 ± 0,01 po odečtení zamíchaných běhů v rámci stránky.

### 6. Kód dvojic (řádkové a sloupcové slovo), třída ze dvou přihrádek

**Stav.** Sudé nebo liché slovo.
**Vstup.** Písmeno jako (řádek, sloupec) ve čtverci 5 × 5.
**Tabulka.** Číslo začátku (jiné 0, `o` 1, `qo` 2, `ch/sh` 3, `d/s/y` 4) a číslo konce (`y` 0, `n` 1, `l` 2, `r` 3, jiné 4). Třída slova = součet modulo 5.
**Výstup.** První slovo dvojice má třídu řádku, druhé třídu sloupce. Každou třídu dá 5 kombinací, takže šev i počasí archu jde splnit zároveň.
**Příklad.** R = (2,2): `okain` (1 + 1), `cham` (3 + 4 = 7 → 2). E = (1,1): `otedy` (1 + 0), `raiin` (0 + 1).
**Rychlost.** 0,5 písmene na slovo.
**Dekodér.** Dvě řady po pěti a čtverec.
**Proti měřením.** Pro třídu podle jedné přihrádky je to vyloučené (F17, G9). Třída ze dvou přihrádek zkoušená nebyla. Sčítání modulo 5 u každého slova je pro písaře na hraně; rychlost 0,5 písmene na slovo je nad stropem z A, pokud třídu najdu.
**Test.** Přes všechna přiřazení čísel (dvě zobrazení do Z_m, m = 4–6, stoupáním) maximalizovat rozdíl: vzájemná informace tříd sousedních slov při sudém zarovnání od začátku řádku minus při lichém. Zpráva: 0,2 bitu (uvnitř písmene asi 0,3, přes hranici písmen asi 0,1) a k tomu 0,1–0,3 bitu na vzdálenost 2. Výplň: 0 ± 0,01 (kalibrovat stejným hledáním na `gen_d`).

### 7. Volitelná mezera

**Stav.** Žádný.
**Vstup.** Bit.
**Tabulka.** Žádná; bit = odtržená nebo přilepená koncovka (`otaram` / `otar am`, `sain` / `s ain`).
**Příklad.** Písmena R, E pěti bity (10001, 00101): deset míst s volitelnou mezerou, tedy asi 70–100 slov.
**Rychlost.** Nejvýš 0,1 bitu na slovo, 0,02 písmene na slovo, v rukopise několik set písmen.
**Dekodér.** Seznam odtržitelných kousků a pětibitová abeceda.
**Proti měřením.** `sain` 142 : `s ain` 41 je daleko od půl na půl; kód pevné délky by měl propad entropie na zarovnání.
**Test.** Proud rozhodnutí na místech, kde jsou obě podoby doložené aspoň 10×: rozdíl entropie skupin mezi zarovnáními pro délky 3–8 (jako `bit_channel.py`) a podíl odtržení po rukách. Zpráva: propad −0,3 až −0,5 a stejný podíl u všech rukou. Zvyk: propad do −0,06 a podíl podle ruky a archu.

### Shrnutí rodin

| rodina | písmen na slovo | stav vůči měřením | co chybí změřit |
|---|---|---|---|
| 1 zkratka nad hesly | 2 (jedno heslo) | projde jen s náhodným pořadím hesel | shoda tříd koncovek; vnější kotva |
| 2 značená nosná slova | 0,18 | nezkoušeno | zisk ve vybraných podposloupnostech |
| 3 klíč řádku | 2 | napjaté (málo klíčů, E14) | značka × vnitřek řádku |
| 4 autoklíč ze švu | 0,3 | čistá podoba skoro padá na D15 | profily a odklíčování |
| 5 délka běhu | 0,15 | nezkoušeno | vazba sousedních běhů |
| 6 kód dvojic ze dvou přihrádek | 0,5 | nezkoušeno, pro písaře těžké | rozdíl zarovnání |
| 7 volitelná mezera | 0,02 | nepravděpodobné | zarovnání a ruce |

## C. Rozhodující test

**Co statistika rozhodnout umí.** Každý kodér, který zachovává pořadí a má dekodér s malou tabulkou nad viditelným stavem, musí mít proud `d(slovo, stav)` se závislostí jazyka. Třída takových dekodérů je konečná a prohledatelná. Jeden program:

1. Parametrizovat `d` jako tabulku (předpona 7 × třída jádra asi 12 × koncovka 16) × (viditelný stav: poslední znak předchozího slova, značka řádku, místo v řádku, sudost) → třída z nejvýš 25, případně s výběrem podposloupnosti podle jednoho viditelného predikátu.
2. Hledat `d` maximalizující held-out vzájemnou informaci proudu tříd na vzdálenost 1–3.
3. Kalibrovat: každou z rodin 2–7 zasadit s latinským a italským textem do výstupu `gen_d` při ρ = 1, 0,3, 0,1 a ověřit, že ji hledání najde; totéž hledání na čistém `gen_d` dá hladinu šumu.

Je to rozšíření `letter_hmm.py` o podmínění viditelným stavem a o výběr podposloupnosti; právě tyhle dvě věci dosud chybí. Vyjde-li Voynich na hladině `gen_d`, je vyloučená každá zpráva se zachovaným pořadím nad asi 0,35 bitu na slovo (asi 3 000 písmen v celém rukopise) v celé povolené třídě.

**Co statistika rozhodnout neumí.** Dvě věci zůstanou:

- **Pytel hesel** (rodina 1 s náhodným pořadím). `gen_d` má malý slovník odstavce, a to je přesně model pytle. Rozdíl mezi „slova odstavce něco označují“ a „slova odstavce jsou vylosovaná“ ve statistice textu samotného není. Žádná míra pořadí, opakování ani shluků je neoddělí.
- **Zpráva pod stropem citlivosti** (pod 0,1 písmene na slovo, v neznačených místech).

Obráceně: statistika, kterou má generátor bez obsahu a zpráva mít nemůže, neexistuje. Kodér s volnými volbami může zvyk napodobit v každé přihrádce, kterou nepoužije.

**Kotva, která rozhodne.** Vzájemná informace mezi slovem a veličinou mimo text, při kontrole na arch:

1. **[Táž rostlina na dvou arších](../reserse/pharma_herbal_matches.md)** (I4): 5 silných párů dává p = 0,005, čtyři z nich test inspirovaly. Předem zapsaný seznam asi 20 nových párů od lidí, kteří popisky neviděli; statistika jako v `label_test.py`, srovnání s jinými popisky téže stránky a s jinými stránkami téhož herbářového archu. Generátor bez obsahu dá percentil 0,5. Při stejné síle efektu dá 20 párů p pod 10⁻⁴ (**odhad**).
2. **[Opravy písaře na skenech](../pozorovani/opravy.md).** Kdo píše výplň, nemá co opravovat. Opravy měnící jádro (ne tvar tahu) jsou doklad, že existovala správná podoba. Počítat: počet oprav na 1000 slov a která přihrádka se opravuje; srovnat s rodinami (rodina 1 opravuje jádro a třídu koncovky, rodiny 2 a 5 dvojtvary, rodina 4 začátky).

![f78r.29, vymazané slovo: setřená plocha mezi chy a ol](../../images/opravy/f78r.29.jpg)
3. **Chyby opisu** (přeskok oka mezi stejnými slovy, zdvojení řádku): doklad předlohy, ne obsahu, ale odliší psaní z hlavy od opisování.

Bez takové kotvy lze říct jen tohle: zpráva se zachovaným pořadím se vejde nejvýš do 1–1,5 bitu na slovo a po navrženém hledání do 0,35 bitu; všechno ostatní, co slovo nese (asi 7,5 bitu), je buď pytel hesel, nebo zvyk, a text sám mezi nimi nerozhodne.
