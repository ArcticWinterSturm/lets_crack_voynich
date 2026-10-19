# Lamač: co měří a co vyšlo

Stav k 19. 10. 2026, 08:20. Lamač je sada programů, které zkoušejí, jak by se kolem z f57v dalo šifrovat. Každé číslo se čte jen jako odstup od **nuly** (stejný kód na kole se zamíchanými texty nebo na zamíchaném textu) a platí jen tam, kde prošla **kontrola** (náš vlastní text zašifrovaný známým klíčem, který lamač musí najít naslepo). Pojmy jsou ve slovníčku na stránce [Šifra: co o ní odhadujeme](remotefox_sifra_zjisteni.md), jednotlivé rodiny pokusů na stránce [Rodiny pokusů s kolem](../docs/rodiny/README.md). Starší znění téhle stránky je v archivu ([k 15. 10. 16:40](../docs/archiv/remotefox_bruteforcer_2026-10-18.md), [před ním](../docs/archiv/remotefox_bruteforcer_2026-10-15.md)).

## Kde jsme

- **Předpoklad.** Kolo z f57v je šifrovací pomůcka, text nese obsah. Šifra smazala, jak slova na sebe navazují; zůstal šev (konec slova → začátek dalšího) a stavba slova (začátek, jádro, koncovka). Úkol je napasovat je na kolo.
- **Šifruj a porovnej.** Vezmu francouzštinu, zašifruju ji postupem na kole a dívám se, jestli z ní vyjde něco, co vypadá jako rukopis. Vylučuje: kolo, kde písmeno je jedna položka a kolo se otočí jen se stránkou nebo řádkem, z francouzštiny text tvaru rukopisu neudělá.
  - Síto přes všechny postupy na kole: **ne** ([I122](../docs/EXPERIMENTY.md#sito-programu-kola-sifruj-a-zmer-i122-bezi)).
  - Totéž, když písmeno smí mít dvě nebo tři položky: **ne** ([I124](../docs/EXPERIMENTY.md#homofonni-sito-i124)).
  - Kontrola síta na textu, který nezná: **platí**, správný postup pozná, a i tak se francouzština do rukopisu nepřiblíží ([I127](../docs/EXPERIMENTY.md#kontrola-sita-na-nevidenem-textu-a-proti-rukopisu-i127)).
  - Kolo, které se otáčí během psaní: **slabé**, měřítko síta otáčení nevidí ([I128](../docs/EXPERIMENTY.md#sito-se-stavem-i128)).
- **Dekóduj.** Vezmu rukopis a hledám klíč a otočení, pod kterými se čte jako jazyk, nebo nápis na f66r, ke kterému známe latinku. Vylučuje: písmeno = položka s otočením na stránku nebo řádek nečte rukopis v deseti jazycích; jádro slova není písmeno ani slabika; nápis na f66r nevznikne z latinky pod ním ani kolem, které se točí během psaní.
  - Stroj podle stránky teorie v deseti jazycích: **ne** (jeden běh nerozhodnuto, dva slabé; [I123](../docs/EXPERIMENTY.md#stroj-podle-teorie-s-proslou-kontrolou-i123)).
  - Jádro slova jako písmeno nebo slabika: **ne** ([I121](../docs/EXPERIMENTY.md#jadro-slova-jako-pismeno-nebo-slabika-i121)).
  - Rozsekat slova na kusy kola, otočení společné na řádku: **ne** ([I125](../docs/EXPERIMENTY.md#reverzni-solver-slova-rozsekana-na-polozky-kola-otoceni-sdilene-na-radku-i125-brana)), ani s tabulkou deseti postupů na slovo: **ne** ([I126](../docs/EXPERIMENTY.md#reverzni-solver-zebrik-volnosti-i126)).
  - Nápis na f66r z latinky `u en mue clef`, kolo se otáčí během psaní: **ne** ([I129](../docs/EXPERIMENTY.md#stateful-wheel-na-f66r-i129)).
  - Nápis na f66r kostrou kola z 300 čtení latinky: **ne** ([I130](../docs/EXPERIMENTY.md#napis-latinkou-na-f66r-kostrou-kola-se-stavem-i130)); ze čtení písmeno po písmenu: **ne** ([I131](../docs/EXPERIMENTY.md#napis-latinkou-na-f66r-kostrou-kola-cteni-pismeno-po-pismenu-i131)).
- **Rozbal a prosívej** ([kostra kola](../docs/rodiny/kostra.md)). Jeden postup pro celou knihu, mění se jen nastavení kola; každá volba (kruh, řez, co se opisuje, kdy se kolo otočí, šev) je parametr. Patra jdou od nejlevnějšího, každé dostane jen to, co předchozí nechalo stát. Vylučuje zatím: celé slovo otevřeného textu jako jedno slovo knihy (šev to nepustí) a nápis na f66r s klíčem písmeno → položka.
  - Patro 0, tabulka švu bez klíče: slovo jako jednotka **ne** ([I130](../docs/EXPERIMENTY.md#napis-latinkou-na-f66r-kostrou-kola-se-stavem-i130)); písmeno bez verdiktu.
  - Patro 1, otisky mechanismu (šev, drift po řádku) prosívají konfigurace: nemají co prosívat, dopředná brána nepustí žádné z 384 zařízení, **ne** ([I135](../docs/EXPERIMENTY.md#dopredna-brana-kostry-nepusti-zadne-zarizeni-i135)).
  - Patro 2, jestli se rukopis rozvine na místa kola jako jedna záměna: s dosahem „nejbližší položka“ i u 24 zařízení spojených z kusů **neměřitelné (pokrytí ≤ 0,477)** ([I133](../docs/EXPERIMENTY.md#patro-2-kostry-zarizeni-spojene-z-kusu-i133), [I134](../docs/EXPERIMENTY.md#patro-2-kostry-s-dosahem-nearest-nenecha-stat-nic-i134)); zbytek patra: dopředná brána nepustí žádné z 384 zařízení, **ne** ([I135](../docs/EXPERIMENTY.md#dopredna-brana-kostry-nepusti-zadne-zarizeni-i135)).
  - Patro 3, latinka na řadě sedmnácti po abecedě: nemá co číst, dopředná brána nepustí žádné z 384 zařízení, **ne** ([I135](../docs/EXPERIMENTY.md#dopredna-brana-kostry-nepusti-zadne-zarizeni-i135)); s plnou latinkou i bez samohlásek; s tichou sadou samohlásek kontrola **platí** (12 ze 13, bez sady 0 ze 4; [I132](../docs/EXPERIMENTY.md#ticha-pismena-pro-patro-3-kostry-latinka-bez-samohlasek-i132)).
  - Patro 4, nápis na f66r: **ne** (I130, I131); záměna podle párů z prstenců 1 a 3 čeká.
- **Co zbývá.**
  - Nastavení kola na každý řádek podle pravidla (první slovo, poslední znak předchozího řádku, značka f66r) a pak krok.
  - Patro 2 nad dosahem „další položka“ a čtením přes kruh 4 odpadá: dopředná brána nepustí žádné z 384 zařízení, **ne** ([I135](../docs/EXPERIMENTY.md#dopredna-brana-kostry-nepusti-zadne-zarizeni-i135)).
  - Zkratky písařů: neměřená hypotéza.

## Co je v plánu

Z `TODO.md`, blok lamače. Každá položka: co se zkusí, ke které větvi stromu patří, stav.

- **Dopočítat patra 1 a 2 kostry** (rozbal a prosívej): otisky a rozvinutí na místa kola přes všechna zařízení se stavem. Patro 2 s dosahem nearest 358 ze 370 shardů, 24 spojených zařízení: **neměřitelné (pokrytí ≤ 0,477)**; dopředná brána nepustí žádné z 384 zařízení, **ne** ([I135](../docs/EXPERIMENTY.md#dopredna-brana-kostry-nepusti-zadne-zarizeni-i135)).
- **Patro 2 nad dosahem „další položka“ a čtením přes kruh 4** (rozbal a prosívej): po patře 1 tam stojí 124 991 konfigurací, patro 3 nad nimi by stálo kolem 35 800 jádro-hodin na sadu, patro 2 je levnější síto. Konfigurace „blízko“ z patra 1 (9 626 v 547 shardech, kolem 800 jádro-hodin na všech shardech) i „daleko“ (123 112 konfigurací, kolem 10 000 jádro-hodin): dopředná brána nepustí žádné z 384 zařízení, **ne** ([I135](../docs/EXPERIMENTY.md#dopredna-brana-kostry-nepusti-zadne-zarizeni-i135)).
- **Patro 3 kostry: latinka na řadě sedmnácti po abecedě** (rozbal a prosívej): čte se jen to, co nechá stát patro 2 v2, dvakrát: plná latinka a latinka bez samohlásek (tichá sada); dopředná brána nepustí žádné z 384 zařízení, **ne** ([I135](../docs/EXPERIMENTY.md#dopredna-brana-kostry-nepusti-zadne-zarizeni-i135)).
- **Pevná tichá písmena** (rozbal a prosívej, nápis): kontrola na patře 3 **platí** (I132); zbývá nápis (`uen mue clef` → `n m clf`) a jiné sady než samohlásky. **Navrženo.**
- **Nápis na f66r se záměnou podle párů z prstenců 1 a 3** (dekóduj): za kolem smí být znak zaměněn za svůj pár; nula = stejně velká tabulka náhodných párů; napřed zkušební běh na cenu. **Čeká** (kontrola prošla).
- **Rosetta na dalších řezech** 2/3 + 1/2 a 2/3 + 3/4 (dekóduj): řez 2/3 dal 0 zásahů, druhý řez × 68 nastavení. **Navrženo**, napřed cena jednoho kusu.
- **f66r sama, otočení zvlášť na každý řádek** (dekóduj; nápad RemoteFoxe): stejná pravidla pro všech 32 řádků, jiná počáteční poloha kola na řádek; první seznam na řezu 2/3 nic, zbývá druhý seznam a dva řezy. **Navrženo.**
- **Nastavení kola na řádek podle pravidla** (dekóduj): otočení řádku jako funkce prvního slova, posledního znaku předchozího řádku nebo značky f66r, pak krok. **Čeká**: souhlas RemoteFoxe je, kód není.
- **Otisky mechanismu jako soudce síta se stavem** (šifruj a porovnej): kontrola prošla jen s pevným startem řádku, se startem podle odstavce ne; běh nad vzorkem chybí. **Navrženo.**
- **Jazykový soudce pro celou stránku f66r** (dekóduj): dnešní zasazený klíč nenajde (5,95 bitu proti 3,06 otevřeného textu); potřebuje soudce s prošlou kontrolou. **Navrženo.**
- **Zbylé čtyři testy z auditu lamačů** (všechny větve: vrátí se zasazený signál, drží nula, výstup není prázdný); druhý test je hotový jako I127. **Navrženo.**
- **Kolo jako malý program** (šifruj a porovnej): sada asi 15 instrukcí, program nejvýš 10 řádků jako hypotéza, hledání s kontrolou a cenou za délku, jen s dopřednou mírou. **Čeká na rozhodnutí** (návrh RemoteFox přijal, kód ne).
- **Hrubá síla jen nad programy se stavem a s vlastní kontrolou** (dekóduj): starý běh je stažený a nepřepočítaný. **Navrženo.**
- **Síto i pro další jazyky** (šifruj a porovnej): dnes jen stará francouzština. **Navrženo.**

## Jak to funguje v kódu

### Tok dat

```
data/ZL3b-n.txt ─ corpus ─┬─ word_parts (začátek, jádro, koncovka)
                          ├─ canon_alphabet.to_wheel (abeceda kola: ch → e e, cth → t e e, t → k, f → p)
                          └─ metrics.measured (38 měr) · fingerprints.measure (otisky)

f57v_prstence.tsv ─ lamac_kolo.load_rings ─ wheel_programs.Wheel ─┬─ Program → Wheel.run(prog, položka, otočení) → kus textu
                                                                   └─ kostra.Device(Skeleton) → tabulky kusů pro každé nastavení

data/period/*.txt ─ language_model.Language (trigramy, lexikon, held-out)

šifruj dopředu:    francouzština ─ lamac_sito.encipher ─ text ─ brána druhů ─ 36 měr ─ proti rozsahům B a proti nule (zamíchané kolo)
dekóduj pozpátku:  rukopis ─ lamac.Job / lamac_kolo.WheelJob (žíhání klíče a otočení) ─ Language.bits ─ proti nule
                   nápis f66r ─ f66r_stateful_wheel / kostra_inscription (hledání klíče s omezeními) ─ počet skládajících konfigurací ─ proti nulám
                   rukopis ─ reverzni_solver / lamac_solver (slovo → otočení, která ho napíšou) ─ řádky se čtením ─ proti nulám
rozbal a prosívej: kostra_fingerprints (patro 1) ─ kostra_unwind (patro 2) ─ kostra_alphabet (patro 3)
                   každé patro čte checkpoint patra pod sebou a měří jen konfigurace, které nechalo stát

jednotka práce:    jeden řádek argumentů skriptu (střípek programů, kus konfigurací, fáze × seed)
                   → checkpoint data/checkpoints/<úloha>.json → souhrn přes úlohy → verdikt → FAKTA
```

### Moduly

| modul | vstup → výstup | kdo ho volá |
|---|---|---|
| `corpus` | `data/ZL3b-n.txt` → slova jako tuple glyfů; `lines(layers, kind, hands, language)` řádky odstavců, vrstvy `careful`, `merged` a další | `metrics`, `fingerprints`, `kostra`, `reverzni_solver`, `f66r_stateful_wheel`, `seam_constraints` |
| `word_parts` | slovo → (začátek, jádro, koncovka) podle pevných seznamů `PREFIXES` (`qo o q d y s`) a `ENDINGS` (`edy dy y aiin ol ar …`, nejdelší napřed) | `lamac_sito` (druhy koncovek a rámů), `lamac_jadro`, `reverzni_solver`, `kostra` |
| `canon_alphabet` | glyfy přepisu → abeceda kola (`to_wheel`): `ch` → `e e`, `cth` → `t e e` (pořadí `tee`, volitelně `ete`, `eet`), `t` → `k`, `f` → `p`, běh `i` → `i`, `sh` zůstává | `lamac_sito`, `sito_check`, `sito_stateful`, `fingerprints`, `seam_constraints` |
| `lamac_kolo` (`kolo`) | `f57v_prstence.tsv` → `load_rings()`: čtyři prstence, každá položka s obloukem; `CLICK` = 360/68 stupně, `TURNS` = 17 poloh řady; `WheelJob` | `wheel_programs`, všechny lamače kola |
| `wheel_programs` | `Program(start k1–k4, cesta 1 ≤ 2 tahy, výpis 1, cesta 2?, výpis 2?, spoj cat/or)`; `Wheel.run(prog, položka, otočení)` → kus textu nebo `None`; tahy `below above opposite quarter facing next prev twin`, výpisy `whole half1 half2 sign first2/3 last2/3 proj_above proj_below`; `distinct()` sloučí programy se stejnou tabulkou (111 859 v prvním seznamu, 631 256 ve druhém) | `lamac_sito`, `lamac_hruba`, `reverzni_solver`, `lamac_solver`, `f66r_stateful_wheel`, `kostra` |
| `lamac.Job` | fáze (kontrola / rukopis × bez kola / se stavy / nuly) × seed; `anneal` žíhá klíč znak → 0 až 3 písmena pod `Scorer`; checkpoint po fázi, `verdict` slovem | `lamac_jadro`, `lamac_slovo`, `lamac_jednotky`, `lamac_slozeny`, `kostra_anneal` |
| `lamac_kolo.WheelJob` | `lamac.Job` s žíháním kola: `anneal_wheel` hledá otočení po stavech a jeden klíč; každý třetí tah prohodí dvě písmena klíče (`SWAP_SHARE`, `swapped`), start klíče podle četností (`frequency_key`); zahodit smí nejvýš čtvrtinu znaků, které v textu jsou (`lamac.allowed`) | `lamac_teorie`, `lamac_hruba`, `lamac_prstenec3` |
| `kostra` | `Skeleton` (kruh, řez, rodina, výpis, dosah, čtení, kdy se točí, krok, šev, prázdné písmeno, skupina, `p`/`f`, `r`/`s`, `q`, podoba) → `Device`: pro každé nastavení a položku vstupního kruhu kus nebo `None`, `stateful`, `writing`, `always`; `steps(device)` = kroky 0 až N − 1, u zařízení, které se otočením nemění, jen krok 0; `encipher` (otevřený text do rozvržení stránek rukopisu); `Unwinder` rozvine slovo na kandidátní položky písmen se švem odvinutým; `item_em`, `align_by_coverage`; nula `shuffled_device` | patra `kostra_fingerprints`, `kostra_unwind`, `kostra_alphabet`, `kostra_inscription`, `kostra_inscription_variants`, `kostra_anneal`; `kostra_p2v2_join` |
| `lamac_sito` | program × řez × jazyk → záznam: druhy koncovek a rámů, `inside`, `null_inside`, `gain`, `known_share`; `shuffled_wheel` (texty každého prstence zamíchané mezi jeho oblouky) je nula celé rodiny | `sito_check`, `sito_stateful`, `lamac_hruba`, `reverzni_solver`, `lamac_solver`, `f66r_stateful_wheel`, `kostra` |
| `f66r_stateful_wheel` | programy kruhu 2 a 4 s cestami do 5 tahů × pravidla otáčení (`rules_for`) × start → konfigurace, pod kterými latinka dá přesně nápis (hledání klíče s omezeními, klíč se nevyčísluje) | `lamac_f66r` (kusy), `sito_stateful` (pravidla otáčení), `kostra_inscription` (cíle) |
| `reverzni_solver` / `lamac_solver` | slovo rukopisu → masky otočení, při kterých ho postup napíše z kusů; řádek → průnik přes jeho slova; žebřík volnosti; `lamac_solver` = jeden střípek stupně 3a/3b se svými nulami a kontrolou | samostatné |
| `metrics` | text (odstavce → řádky → slova) → `measured(text, known)` 38 měr; `ranged` říká, které mají rozsah | `lamac_sito`, `sito_check`, `sito_stateful`, `fingerprints`, `kostra` |
| `fingerprints` | text → `measure` deset otisků; `distance` proti referenci | `kostra_fingerprints`, `sito_stateful`, `kostra`, `kostra_inscription` |

### Detektory jazyka a míry

**`language_model.Language(group, fold)`.** Učí se na textech `data/period/<group>_*.txt`, bez diakritiky, přes skládání abecedy (`medieval`: `v w` → `u`, `j y` → `i`, `k` → `c`, `z x` → `s`). Posledních 10 % slov se nikdy neučí (`HELD_OUT`), nebo se drží stranou celý jeden soubor (`held_out_from`).

- `ioc(stream)`: index koincidence, součet n·(n − 1) přes symboly děleno N·(N − 1); pořadí nevidí.
- `bits(stream)`: průměr −log₂ p na symbol, p = 0,6 · trigram + 0,3 · bigram + 0,1 · unigram, každý s přičtenou jedničkou. Jazyk vychází kolem 2 až 2,5 bitu, zamíchaný proud týchž písmen nad 4. Mezery nepotřebuje.
- `segment(stream, min_len=5)`: Viterbi řez proudu do slov lexikonu (slova trénovacího textu s aspoň 2 výskyty, cena slova −log₂ jeho četnosti, symbol mimo lexikon 12 bitů); vrací podíl symbolů ve slovech lexikonu délky aspoň 5. Drahé, jen pro kandidáty.
- `control(n, rng)`: okno n symbolů textu drženého stranou, materiál pro kontroly.
- `threshold(score, stream, rng)`: 5% kvantil skóre přes 100 zamíchání téhož proudu. Lamače práh nepoužívají, verdikt dává nula.

**`lamac.unigram_entropy(lang)` a cena zahození.** −Σ p · log₂ p přes četnosti písmen jazyka. `lamac.Scorer` počítá bity na **znak** rukopisu: všechna písmena, která znak dá, pod trigramy `Language`; znak, který nedá nic, stojí přesně tuhle entropii, tedy jako písmeno, které nic nepředpovídá (s cenou na písmeno lamač zahodil skoro vše a nechal `se`, `et`). Navíc cena za popis klíče: buňka s víc písmeny nebo zahozený znak log₂(písmen) jednou na buňku a půl písmene za buňku stavu, která se liší od nejčastější buňky téhož znaku. Kontrola `lamac.Job`: zasazený klíč, bity do 0,25 nad čistým textem a zisk aspoň 0,10 nad nulou; rukopis „ano“ jen se ziskem aspoň 0,10 a nad dvojnásobkem rozpětí nul, „ne“ pod 0,05 nebo v rozpětí nul.

**36 měr síta (`metrics.measured`, `lamac_sito`).** `metrics.measured` dá na vrstvě `careful` 38 měr (délky slov, opakování, šev, informace na znak, slova knihy …). Síto staví rozsahy znovu v abecedě kola z textů B, B1 a B2 (`lamac_sito.reference_of`: minimum až maximum, rozšířené o rozpětí) jen pro míry, které rozsah mají (`metrics.ranged`): to je 36. `metrics.inside` spočítá, kolik jich padne do rozsahu; „words found in B“ je podíl zašifrovaných slov, která jsou slovy knihy. Před měřením brána `lamac_sito.gate`: víc než 2× tolik druhů koncovek nebo rámů jako kniha = ven, napsáno méně než 30 % textu = ven, méně než 0,2× druhů = zdegenerovaný program. Klíče dva náhodné a jeden podle četností, platí ten, jehož počet rámů je nejblíž knize. Nula: tentýž program a klíč na `shuffled_wheel`, verdikt je zisk = `inside` − `null_inside`, nikdy holý počet. Rukopis sám 36 ze 36.

**Otisky mechanismu (`fingerprints`).** Deset čísel, která stroj nechá v textu bez ohledu na jazyk: bity švu nad zamícháním v blocích řádků, `q` po `-y`, vysoký znak po `-y`/`-n` proti `-l`, šev přes konec řádku, drift třídy A po řádku, drift `t` proti `k`, totéž uvnitř třídy, `t` podle běhu třídy, barva odstavce podle třídy A a podle `e`. Abeceda kola, ale `t` a `f` zůstávají zvlášť. Reference: stránky B v 8 skupinách po kroku, průměr a směrodatná odchylka přes skupiny. `distance` = odmocnina průměru z² přes otisky; otisk, který text mít nemůže, má |z| = 10. Míra pro síto se stavem i pro patro 1 kostry.

**Patro 1 kostry (`kostra_fingerprints`).** Bere 8 z 10 otisků (bez `q` po `-y`, které kolo nepíše, a driftu `t` uvnitř třídy). Text: stará francouzština zašifrovaná konfigurací do rozvržení stránek skupiny 0, 3 náhodné klíče, platí nejbližší. Práh: rukopis sám proti sobě, největší vzdálenost skupiny od reference ostatních skupin (B nejvýš 2,00). Konfigurace je blízko (stojí) nebo daleko; daleko vylučuje jen tam, kde prošla kontrola větve: zasazená konfigurace musí v 8 nových pokusech zůstat pod svým prahem. Síla (kolik z 8 jiných kroků a kroku 0 kontrola odliší) je 11 až 22 %.

**Patro 2 kostry, míra v1 (`kostra_unwind`, výchozí).** Stránky rozvinuté bez klíče, nastavení stránek zarovnané podle histogramů položek. Koncentrace = entropie (bity) sloučených položek: jedna záměna jazyka pod správnou konfigurací dá ostré rozdělení, špatná směs. Vystoupí = entropie pod každou ze 2 nul (zamíchané kolo) o aspoň 0,05 bitu. Kontinuita (jen vypisovaná): vzájemná informace položky posledního písmene slova a prvního písmene dalšího, jako z proti 20 zamícháním slov uvnitř řádku. Míra v1 je u části zařízení slepá: zarovnání ztratí pravá nastavení a rovné dělení písmene mezi 2,3 až 2,9 kandidátních položek dotlačí každé kolo ke stropu log₂(položek).

**Patro 2 kostry, míra v2 (`kostra_unwind --measure v2`).** Každá stránka na nastavení, které rozvine nejvíc jejích slov, shody rozhodne tvrdý EM (`kostra.align_by_coverage`). `kostra.item_em` najde rozdělení položek, pod kterým jsou písmena nejvěrohodnější (každé písmeno je jedna ze svých kandidátních položek; 30 iterací, k položce přičteno 0,01). Bity na písmeno = −log₂ věrohodnosti kandidátních množin pod tím rozdělením; nerozvinuté slovo platí průměrný počet písmen skupiny × log₂(položek). Nul je 19. Pro celé zařízení **max-statistika** (`kostra_unwind.max_statistic`, `kostra_p2v2_join`): nejlepší konfigurace pravého kola proti nejlepší konfiguraci každé nuly přes tytéž konfigurace; p = (1 + počet nul ≤ rukopis) / 20, nejmenší možné 0,05; odstup = nejnižší nula − rukopis. Bez kroku 0 (ten kolo neotočí) se počítá zvlášť. Zařízení bez stavu (`kostra.steps` = jen krok 0) v2 neměří: jejich nuly jsou jen přeznačené pravé kolo.

**Tichá sada (`Language(silent=…)`).** `silent="none" | "vowels" | "top<N>"`: písmena, která písař před kolem vůbec nepíše; `vowels` = třídy `a e i o u` středověkého skládání, `top<N>` = N nejčastějších tříd jazyka. Tichá písmena vypadnou z trénovacího textu, z textu drženého stranou i ze zasazené kontroly (`fold_word`, `stream`), takže model i kontrola vidí, co písař napsal. `silent_tag()` dá příponu jména úlohy a checkpointu (`_sv`, `_st<N>`). Kalibrace (`silent_vowels_calibration.py`): samohlásky vypadávají z latiny drženě stranou s pravděpodobností 0 až 1, detektor bez sady a bigramy patra 3 proti 5% kvantilu nul; text zůstává jazykem i bez všech samohlásek, odstup klesá z +1,24 na +0,29 (I132).

**Patro 3 kostry, bigramový Viterbi (`kostra_alphabet`).** Klíč se nehledá: latinka stojí na řadě sedmnácti po abecedě (`a b c d e f g i l m n o p r s t v`) a k ní 17 × 6 variant s jedním písmenem vyměněným za vzácné (`h k q x y z`), obě orientace, 68 posunů nastavení: 14 008 čtení. Jazyk = bigramy písmen trénovacího textu složeného na abecedu (přičtená polovina). Skóre = bity na písmeno nejlepší cesty Viterbiho algoritmu přes rozvinuté řádky: písmena řádku jdou za sebou, nerozvinuté slovo běh přeruší, písmeno smí být písmenem kterékoli své kandidátní položky. Napřed levné předskóre, Viterbi jen na nejlepších 20 čteních. Čtení se volí na sudých stránkách a měří na lichých a na lichých každé ruky zvlášť (ruka s aspoň 300 písmeny). Nuly: 2 zamíchaná kola a stejný počet náhodných pořadí abecedy, každá se stejnými 14 008 pokusy. Vystoupí = sudé, liché i každá ruka pod každou nulou o 0,05; kontrola navíc musí přečíst aspoň 30 % písmen správně. Jazyky `latin`, `ofr`, `italianmed`, `frm`. Nad patrem 2 v2 (`--after 2 --floor2 kostra_p2v2`, u shardu ve kusech `--floor2-parts N` per shard, kusy spojí `kostra_p2v2_join`) čte jen konfigurace, které patro 2 nechalo stát. `--silent S` dá bigramy z textu bez sady S; Viterbi vezme tiché písmeno jen tam, kde kandidátní množina nemá nic jiného. `--check --control-silent S` zasadí kontrolu bez S a soudí ji s `--silent`: tak se změří, jestli je sada potřeba (bez sady 0 ze 4, se sadou 12 ze 13).

**Patro 4 a Rosetta: přesná shoda.** `kostra_inscription` a `f66r_stateful_wheel` neměří statistiku: hledání klíče s omezeními (písmeno → položka prostě, opakované písmeno píše, co jeho položka píše v novém nastavení) buď nápis složí, nebo ne. Míra je počet skládajících konfigurací proti týmž na zamíchaných kolech a pro náhodné cíle (slova rukopisu s délkami slov nápisu).

**Reverzní solver.** Na řádek počet otočení, při kterých postup napíše každé slovo řádku; na text podíl řádků s aspoň jedním čtením a medián. Rukopis je oddělený, když je aspoň 2× od obou nul (slova zamíchaná přes celý text, zamíchané kolo) v podílu (aspoň 20 řádků) nebo v mediánu.

### Rodiny v kódu

**Síto (I122, I124, I127).** `lamac_sito.py`, kontrola `sito_check.py`.
- Otázka: vypadá francouzština zašifrovaná některým programem kola jako rukopis?
- Směr: šifruj dopředu. Detektor: 36 měr a slova knihy, napřed brána druhů. Nula: týž program na zamíchaném kole. Kontrola: `--plant` (rukopis nahrazen textem, který zašifrujeme sami) a `sito_check` (zasazený program na textu, ze kterého reference není; první z 201, 29 ze 36 proti nule 21).
- Jednotka práce: střípek programů (každý k-tý program seznamu) × řez × jazyk; homofonní varianta `--homophones 2|3 --choose cycle|prev|pos`.
- Verdikt: z každého programu jeden záznam (různé programy, ne záznamy), zisk nad nulou, nejlepší program. Stav: **ne** pro rodinu písmeno = položka; v1 tři řezy celé, v2 jen řez 2/3.

**Síto se stavem a otisky (I128).** `sito_stateful.py`, `fingerprints.py`.
- Otázka: dostane francouzština kolem, které se otáčí během psaní, tvar rukopisu?
- Směr: šifruj dopředu. Detektor: 36 měr proti rozsahům lichých stránek B, nebo otisky (`--measure fingerprints`). Nula: zamíchané kolo. Kontrola: zasazená stavová šifra jako reference, musí vyjít první a o kus před nulou.
- Jednotka práce: střípek programů × 145 pravidel otáčení × jednotka (slovo, slabika, kus) × 5 přepisů koncovek.
- Stav: **slabé**: zasazená šifra 27 ze 36 a její nula taky 27, 36 měr otáčení nevidí.

**Stroj podle teorie (I123).** `lamac_teorie.py` přes `lamac_kolo.WheelJob`.
- Otázka: čte se rukopis jako jazyk pod strojem ze stránky teorie (latinka na řadě, otočení na stránku nebo řádek)?
- Směr: dekóduj pozpátku. Detektor: `Language.bits` na kus. Nula: kolo s přeházenými texty. Kontrola: francouzština zašifrovaná zasazeným klíčem.
- Jednotka práce: fáze × seed (8 fází: kontrola bez kola, se stavy, s nulou; rukopis bez kola, se stavy, se třemi nulami; 4 nebo 12 seedů).
- Verdikt: z každé fáze nejlepší seed; kontrola prošla, když zisk ≥ 0,10, stavy do 0,25 od čistého textu a klíč zpět; rukopis jako `lamac.Job.verdict`. Stav: **ne** (20 běhů).

**Jádro (I121).** `lamac_jadro.py` přes `lamac.Job`.
- Otázka: je jádro slova jedno písmeno nebo slabika?
- Směr: dekóduj. Detektor: trigramové bity na slovo. Nula: jádra zamíchaná přes celý text. Kontrola: text psaný písmenem (slabikou) na slovo; zisk 0,10 a aspoň 30 % jednotek zpět.
- Jednotka práce: fáze × seed. Stav: **ne**.

**Reverzní solver (I125, I126).** `reverzni_solver.py`, `lamac_solver.py`.
- Otázka: dají se slova řádku složit z kusů kola při jednom společném otočení líp než zamíchaná slova?
- Směr: dekóduj (slovo → otočení). Detektor: řádky se čtením a medián otočení. Nuly: slova zamíchaná přes text, zamíchané kolo. Kontrola: zasazený text musí držet svá otočení.
- Jednotka práce: střípek = řez × pořadí uvnitř `cth` × seznam × stupeň 3a/3b × seed, každý se svými nulami a kontrolou (144 střípků).
- Stav: **ne** (odděleno 1 ze 144, zaseknuté žíhání nuly).

**Stateful Wheel na f66r (I129).** `f66r_stateful_wheel.py`, kusy `lamac_f66r.py`.
- Otázka: složí kolo, které se otáčí během psaní, z `u en mue clef` nápis nad ním?
- Směr: dekóduj (přesná shoda). Detektor: počet skládajících konfigurací. Nuly: 3 zamíchaná kola, 5 náhodných cílů. Kontrola: zasazená konfigurace musí být mezi nalezenými.
- Jednotka práce: kus programů kruhu 2 nebo 4 (715 kusů), uvnitř oba cíle, slitě i po slovech.
- Verdikt: součet přes kusy (`f66r_rosetta_summary.py`). Stav: **ne**, 0 z 3 881 740 016 slitě a 0 z 7 309 770 160 po slovech.

**Kostra kola se stavem (I130 až I135; patro 1 bez kódu).** `kostra.py` a patra.
- Otázka: poskládá jeden postup z dílů kola, kde se mění jen nastavení, rukopis nebo nápis na f66r?
- Směr: rozbal a prosívej (patra 1 až 3), přesná shoda (patro 4).
- Detektor: patro 0 tabulka švu (`seam_constraints`), 1 otisky, 2 míra v2, 3 bigramový Viterbi, 4 přesná shoda, 5 žíhaný klíč pod `Language.bits` (`kostra_anneal`).
- Nula: `kostra.shuffled_device` (zamíchané kolo; 2, 19 nebo 3 podle patra), u patra 3 i náhodná pořadí abecedy, u patra 4 náhodné cíle.
- Kontrola: každá větev (kdy se točí × prázdné písmeno × šev) zašifruje text známou konfigurací a patro ji musí poznat; kontrolní úloha jde první.
- Jednotka práce: shard = zařízení × skupina × podoba (patra 1 až 3) nebo zařízení (patro 4); velký shard se dělí na kusy (`--part i/n`) a `kostra_p2v2_join` je zpátky spojí, ověří, že žádná konfigurace nechybí ani není dvakrát, a spočítá max-statistiku.
- Verdikt per zařízení: vystoupí, když p ≤ 0,05 bez kroku 0 a všechny kontroly prošly; vyloučeno, když p > 0,05, kontroly prošly a nejmenší síla je aspoň 0,5; jinak slabé. Stav: patro 0 a 4 **ne**; patro 2 neměřitelné (I133, I134); dopředná brána nepustí žádné z 384 zařízení, **ne** ([I135](../docs/EXPERIMENTY.md#dopredna-brana-kostry-nepusti-zadne-zarizeni-i135)), patra 1 až 3 tedy nemají co měřit.

**Hrubá síla po programech.** `lamac_hruba.py`: každý program kola jako zařízení pro `WheelJob`, krátké žíhání. **Staženo**, nepřepočítáno: běhy jely před opravou kvóty a hledání; hrubá síla nemá vlastní kontrolu.

## Kostra: stav jednotlivých pater

- **Dopředná brána** (`kostra_gate.py`): 0 z 384 zařízení, 1 536 běhů ve starém čtení lavic ([I135](../docs/EXPERIMENTY.md#dopredna-brana-kostry-nepusti-zadne-zarizeni-i135)); pokrytí slov je přitom vlastnost tvaru kostry (skupina 2 až 4, kusy, které zařízení píše), u nejlepších zařízení stejné na zamíchaném kole, takže o obsahu kola nic neříká. Patra 1 až 3 nad tím nemají co měřit. Čtení lavic je od 19. 10. parametr kostry (`--sh bench --bench-order open`, výchozí).
- **Patro 1** (otisky): 2 739 hotových úloh z 3 382 (zařízení se stavem), bez verdiktu, souhrn až po doběhnutí.
- **Patro 2** (míra v2, otočení po slově, bez prázdných písmen): 3 012 hotových úloh; s dosahem nearest 358 ze 370 shardů hotových a nestojí v nich žádná konfigurace (I134). Kontrola prošla i v režimu rukopisu, kdy se zasazený text rozvine jen v tom podílu jako rukopis (20 až 37 %): 11 z 12 větví, neprošlo otáčení po písmenu u průmětu z kruhu 4 ([souhrn](../data/kostra_p2v2/summary.md)). První zařízení spojené z kusů, `k4c23copy3proj_abovernearest`, skupina 2 až 4, podoba B: 336 kusů, 6 032 konfigurací, nic nechybí; kontroly 13 ze 13, nejmenší síla 1,00, nejmenší odstup 1,537 bitu; rukopis bez kroku 0 p 0,60, odstup −0,081 → **neměřitelné (pokrytí ≤ 0,173)** (`scripts/kostra_p2v2_join.py`, `data/kostra_p2v2_join_run.txt`). Spojeno 24 dělených zařízení (2 465 kusů, 44 192 konfigurací), všechna **neměřitelná (pokrytí ≤ 0,477)**: kontroly 123 ze 123 s pokrytím 1,000 (`data/kostra_p2v2_join_*_run.txt`, `data/kostra_p2v2_coverage_run.txt`). Zbytek patra: dopředná brána nepustí žádné z 384 zařízení, **ne** ([I135](../docs/EXPERIMENTY.md#dopredna-brana-kostry-nepusti-zadne-zarizeni-i135)).
- **Patro 2 nad dosahem next a čtením přes kruh 4**: „blízko“ z patra 1 (547 shardů, 9 626 konfigurací) zařazené za patro 2, „daleko“ (6 757 kusů, 123 112 konfigurací) čeká.
- **Patro 3**: zařazené nad patrem 2 v2, plná latinka i bez samohlásek (1 kontrola + 370 shardů × 4 jazyky na sadu); kontrola bez samohlásek s tichou sadou 12 ze 13 (I132).
- **Patro 4**: 300 čtení a čtení písmeno po písmenu **ne** (0 z 2 950 272 a 0 z 11 801 088 konfigurací); záměna podle 12 párů z prstenců 1 a 3: kontrola 39×, 0 minuto, rukopis čeká.

## Stroj podle teorie: první verdikty s prošlou kontrolou

Bity na kus, nejlepší seed fáze; „bez kola“ = jeden klíč na kusech bez kola. Běhy `lamac_teorie.py`, 6 stránek: otevřená strana = číslo místa řady (`o2`), psaný prstenec 1 (`v1`) nebo 1 i 3 (`v13`), otočení na stránku (`page`) nebo posun stránky + pořadí řádku (`pageline`).

| běh | kontrola: kolo / nula / zisk | klíč zpět | rukopis: bez kola / kolo / nula / zisk (rozpětí nul) | verdikt |
|---|---|---|---|---|
| `o2_v1_page_s6_ofr` | 3,01 / 3,40 / +0,39 | 13 ze 17 písmen | 3,19 / 3,35 / 3,35 / −0,01 (0,10) | **ne** |
| `o2_v13_page_s6_ofr` | 3,03 / 3,48 / +0,46 | 6 z 6 otočení | 3,23 / 3,25 / 3,28 / +0,02 (0,05) | **ne** |
| `o2_v13_pageline_s6_ofr` | 3,03 / 3,53 / +0,50 | 248 z 248 otočení | 3,28 / 3,30 / 3,33 / +0,04 (0,02; 12 seedů) | **ne** |
| `o2_v13_page_s6_latin` | 3,27 / 3,69 / +0,42 | 6 z 6 otočení | 3,36 / 3,42 / 3,43 / +0,01 (0,10) | **ne** |
| `o2_v13_page_s6_castilian` | 3,10 / 3,69 / +0,59 | 6 z 6 | 3,33 / 3,40 / 3,39 / −0,01 (0,06) | **ne** |
| `o2_v13_page_s6_enhg` | 3,15 / 3,60 / +0,45 | 6 z 6 | 3,20 / 3,30 / 3,35 / +0,04 (0,08) | **ne** |
| `o2_v13_page_s6_frm` | 3,01 / 3,64 / +0,62 | 6 z 6 | 3,19 / 3,23 / 3,29 / +0,06 (0,03; 12 seedů) | **nerozhodnuto** |
| `o2_v13_page_s6_italianmed` | 3,14 / 3,76 / +0,62 | 6 z 6 | 3,38 / 3,46 / 3,47 / +0,00 (0,01; 12 seedů) | **ne** |
| `o2_v13_page_s6_me` | 3,36 / 3,79 / +0,42, neprošla | 6 z 6 | 3,34 / 3,44 / 3,50 / +0,06 (0,09) | **slabé** |
| `o2_v13_page_s6_mhg` | 3,21 / 3,52 / +0,32 | 6 z 6 | 3,19 / 3,30 / 3,31 / +0,01 (0,08) | **ne** |
| `o2_v13_page_s6_occitan` | 3,28 / 3,70 / +0,42 | 6 z 6 | 3,34 / 3,42 / 3,41 / −0,00 (0,03) | **ne** |
| `o2_v13_page_s6_oldczech` | 3,23 / 3,39 / +0,16 | 6 z 6 | 3,10 / 3,25 / 3,25 / +0,00 (0,03) | **ne** |
| `o2_v13_pageline_s6_castilian` | 3,11 / 3,73 / +0,62 | 248 z 248 | 3,32 / 3,42 / 3,43 / +0,01 (0,05) | **ne** |
| `o2_v13_pageline_s6_enhg` | 3,15 / 3,56 / +0,41 | 248 z 248 | 3,18 / 3,37 / 3,39 / +0,02 (0,05) | **ne** |
| `o2_v13_pageline_s6_frm` | 3,01 / 3,55 / +0,54 | 248 z 248 | 3,26 / 3,31 / 3,36 / +0,05 (0,02) | **ne** |
| `o2_v13_pageline_s6_italianmed` | 3,14 / 3,81 / +0,67 | 248 z 248 | 3,40 / 3,53 / 3,53 / −0,00 (0,06) | **ne** |
| `o2_v13_pageline_s6_me` | 3,36 / 3,77 / +0,41, neprošla | 248 z 248 | 3,37 / 3,54 / 3,54 / +0,00 (0,08) | **slabé** |
| `o2_v13_pageline_s6_mhg` | 3,12 / 3,54 / +0,41 | 248 z 248 | 3,20 / 3,36 / 3,37 / +0,01 (0,05) | **ne** |
| `o2_v13_pageline_s6_occitan` | 3,28 / 3,69 / +0,41 | 248 z 248 | 3,27 / 3,47 / 3,44 / −0,02 (0,03) | **ne** |
| `o2_v13_pageline_s6_oldczech` | 3,22 / 3,42 / +0,20 | 248 z 248 | 3,03 / 3,30 / 3,30 / −0,00 (0,07) | **ne** |

Kontrola prošla v 18 z 20; střední angličtina neprošla (stavy 3,36 nad dnem zasazeného klíče 3,08 + 0,25), proto slabé. `page` frm je nad nulami (+0,06 při rozpětí 0,03), ale pod 0,10, které vrací zasazený klíč: nerozhodnuto. Kolo čte všude hůř než jeden klíč bez kola.

## Co padá počítáním, bez běhu

- Čtení kola po paprsku na prstence 1, 3 nebo 4 dá při jednom natočení jen 9 až 15 různých položek a žádnou ve všech natočeních; jazyk má 17 až 19 písmen.
- Slovo z prstence 1 nebo 3 jako výstup: kolo má 60 slov, kniha 7 000 typů; z těch šedesáti píše 37, většinou do pěti výskytů.
- Kolo bez stavu nápis na f66r vylučuje úvahou: `e` na konci `mue` by muselo dát konec `daiin` a ten by musel stát i v `otcheo` a `chty` ([studie a](../docs/studie/f66r_a_latinsky_napis.md)).

**Soubory:** `scripts/language_model.py`, `scripts/lamac.py`, `scripts/lamac_kolo.py`, `scripts/wheel_programs.py`, `scripts/lamac_sito.py`, `scripts/sito_check.py`, `scripts/sito_stateful.py`, `scripts/fingerprints.py`, `scripts/lamac_teorie.py`, `scripts/lamac_jadro.py`, `scripts/lamac_hruba.py`, `scripts/reverzni_solver.py`, `scripts/lamac_solver.py`, `scripts/f66r_stateful_wheel.py`, `scripts/lamac_f66r.py`, `scripts/kostra.py`, `scripts/seam_constraints.py`, `scripts/kostra_fingerprints.py`, `scripts/kostra_unwind.py`, `scripts/kostra_p2v2_join.py`, `scripts/kostra_alphabet.py`, `scripts/kostra_inscription.py`, `scripts/kostra_inscription_variants.py`, `scripts/kostra_anneal.py`; výpisy `data/lamac_*_run.txt`, `data/kostra_*_run.txt`, `data/f66r_rosetta_summary_run.txt`.
