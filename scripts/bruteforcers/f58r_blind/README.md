# Lamač `f58r_blind`: slepé čtení prvního odstavce f58r na VM2

RemoteFox 1. 11. 2026: „pak bych vybral jednu stránku, asi tu co jsem dělal včera s hodně textu. změna klíče po odstavcích. a zbruteforcil jí že nebude vědět jak se jmenuje. prostě komletní pokus o dekódování, prvně první odstavec, všechny možné algoritmy, posuny whatever, langdetect + pool.“

**Takhle jsem to pochopila:** každý program, který VM2 dnes umí, se pustí na f58r.1–15 pod každým nastavením kola, které platí pro celý odstavec (start abecedy na řadě, zobáček, u `1|2|3|4` posun druhého kotouče; u Programu 0 start a natočení z tabulky vrstvy 1), a odstavec se čte zpět do 17 tříd řady pod každým dobovým jazykem z `data/period`. Žádný tip na otevřený text. Rozhoduje, kolik jazyk přidá na odstavci proti téže práci na nule.

Rodina v [rodiny.toml](../../../docs/distributed/rodiny/rodiny.toml) (`f58r_blind`), úlohy `f58r_blind: run --wave 1 --part K --parts N --job f58r_blind_w1_NNNN`.

| soubor | co dělá |
|---|---|
| `f58r_blind.py` | úloha poolu (`run`), cena prostoru (`cost`), job soubor (`jobs`); planty jako text úlohy (`--text plant_latin`, `plant_enhg`, `plant_negative`, `--chunk N`) |
| `f58r_blind_floor.py` | verdikt nad checkpointy: z po jazycích přes rodinu, planty, čtení nejlepších vedle slov odstavce, ověření na f58r.16–25 |
| `space.py` | prostor programů (`human`, `wave1`, `program0`), cena pro člověka, varianty `reset` / `flow`, vlny |
| `search.py` | hledání jednoho programu: dva stupně, text a nula, míra `lift` |
| `readings.py` | mřížka VM2 přes všechna čtení slova (minimální automat), W pro svět legacy i vrstvy 1 |
| `paragraph.py` | odstavec z `box.sources`, atomy, nula |
| `plant.py` | planty ve tvaru odstavce |
| `languages.py` | 75 jazyků ve 17 třídách, společný model; balík `scripts/f58r_blind_languages.json` |

## Text

Jeho čtení f58r (`box.sources`, `remotefox/cteni/f58r.txt`, sha `470f1744f345`, `READ_BY_REMOTEFOX`), odstavec 1 = 15 řádků, 135 slov (čárka = nejistá mezera dělí slovo jako v `box.sources`), 26 slov s víc čteními. Každé slovo nese všechna čtení (`word.readings()`): jeho alternativy (`{e[s|r|d]e}`, `{r|s}`, `{y|a}`, `{i|_}` …) a kanon (`sh` = lavice s `s`/`r`/`d`/`y` ve třech pořadích, `ch` = `e e`; čtení kódu do T139). Kusy kola jdou týmž převodem (`readback.WheelTable` pro legacy, `box.sources.CANON.units` pro kusy vrstvy 1).

## Prostor

| rodina | co | programů | nastavení na program |
|---|---|---|---|
| `human` | živé kombinace `wheel_vm.HUMAN_AXES` (`--human K` = K-tá kombinace `human_space()`) | 61 812 | 17 × 68 (× 68 u `1\|2\|3\|4`) |
| `wave1` | vlna 1 geo_readback bez sloupce znaků (na f58r ho není): členové lišící se jen pravidlem sloupce jsou jeden program; klíč = nastavení odstavce | 864 | 17 × 68 |
| `program0` | Program 0 ze zadání VM2 na světě vrstvy 1: výstupní pohled (prstence 1, 3, 4 × celá / před / za, samostatně / spojený běh) × strana (nit / naproti) × řez (`12\|34`, `1\|2\|34`; natočení 0 = řez 0) × směr abecedy | 144 | 17 × natočení (1, 445, 497 nebo 896) |

Varianty: `reset` = kurzor na začátku každého řádku zpět na zobáček odstavce (jako f66r); řádek je úsek VM2, takže z týchž čtení vychází i varianta „zobáček po řádku“ (součet přes řádky nejlepšího B řádku, jen pod společným modelem). `flow` = kurzor jede přes řádky dál (blok LINE přesunutý do PAGE), jen u programů, jejichž kurzor se hýbe.

**Cena pro člověka** (RemoteFox: „nebude to úplně crazy kombinace. Musíme brát v úvahu, že to používali lidi“; „řez je drahý, znak levný“): bod za každou volbu nad nejprostší: řez kusu, kotouč navíc nad dva, krok ukazatele, značka počtu, čtvrtina po písmenu, graf, protiznak, místo 16 jako operace, jednotka `verbose` (agentky, ne jeho), u Programu 0 řez `1|2|34`, kus, spojený běh, strana, opačný směr. Vlny jdou od nejlevnějších. Nejlevnější živé programy jsou vzácné: živý program musí umět napsat `q` (jen `qokar` na prstenci 1), tedy výstup prstenec 1 nebo `i ring`.

## Hledání (search.py)

1. Každé nastavení odstavce se čte zpět pod **společným modelem** (průměr podmíněných bigramů 75 jazyků), slepým k jazyku. Skóre S = nejlepší cesta `core.decode` (hodnota u posledního slova úseku) + konstanta čtení stránky: log2 P(písmena | model) · P(jednotky | stroj) / P(jednotky | kniha).
2. Dva nejlepší klíče (zobáček [a D2], u Programu 0 natočení) pod všemi 17 starty abecedy se přečtou znovu pod společným modelem a jejich písmena (slova, která program vysvětlí; skluz přeruší řetěz) se ohodnotí pod každým jazykem: log-věrohodnostní poměr jazyka L proti společnému modelu, nejlepší z 34 kandidátů.

**Míra = zisk jazyka nad nulou** (`search.lift`): ten poměr na odstavci minus na nule, týž program, varianta i kód. Holý zisk (S odstavce minus S nuly pod společným modelem) zůstává ve výpisu vedle; je to skoro celý shoda slov s kusy kola.

Proč ne nejlepší cesta pod každým jazykem (první stavba, 1. a 2. 11.): (a) holý zisk nad nulou dal sousedovi negativního plantu +1 534 bitů, ačkoli nečte nic; (b) maximum přes skrytá písmena skluzů a přes volnost čtení odmění ostrý model na čemkoli (složená vietnamština vyhrála každou nulu) a nula má víc skluzů než text, který program čte, takže latina pravého programu latinského plantu vyšla pod jeho nulou (holý zisk +2 665 bitů, zisk jazyka −109); (c) start abecedy jen přejmenuje písmena, společný model trefil zobáček (34), start ne (pravý 14 byl druhý). Proto druhý stupeň přes všechny starty a jazyk jako poměr pevného řetězu písmen. Výpisy první stavby: `data/results/2026-11-02_f58r_blind/controls/first/`.

**Nula:** atomy odstavce (místo slova s jeho alternativami; slovo psané ve variantách, které ho řežou jinak, je jeden atom) rozdané mezi slova, každé slovo drží počet atomů. Drží jednotky, jejich volnost čtení, počet a délky slov a řádky. Jeden los na úlohu, hledaný stejným kódem.

## Mřížka přes všechna čtení (readings.py)

`vm2.legacy.lattice_of` čte jedno čtení slova (`Page.canonical`: každé `sh` jako `d e e`). Tady je slovo minimální automat všech jeho čtení (`readback.minimal_automaton`), uzly v topologickém pořadí, úsek = cesta 1 až `longest` jednotek mezi dvěma uzly; dva úseky smí mít stejné `[a, b)` s jinými jednotkami. `vm2_decode` jede po úsecích podle `a`, takže Viterbi vybere nejlepší čtení bez zásahu do jádra. Váhy jako `readback.Lattice` v módu `all`. Na stránce s jedním čtením na slovo je to `legacy.lattice_of` bit po bitu; přes všechna čtení = maximum přes čtení vypsaná ručně (test).

## Meze

- Profil legacy (`ch` = `ee`, `sh` = lavice), ne kanon od 1. 11. (`sh`, `ch` jako znaky kola; T139).
- Blok WORD (délka, poslední jednotka, značky) čte kanonické čtení slova; cesta značky jen tam, kde všechna čtení končí jejími jednotkami.
- Jednotka `verbose` čte nejlepší čtení slova (legacy), ne vážený součet.
- Varianta „zobáček po řádku“ jen pod společným modelem (druhý stupeň by stál 68× víc).
- Program 0 píše znaky kola, ne jednotky textu: planty jen z rodiny `human`.
- Planty běží na kusu vlny (programy se stejnými pohledy kolem pravého), ne na celé vlně.

## Co by v jádru pomohlo (pro vrstvy 3 a 4)

- Součet přes cesty (dopředný algoritmus, polookruh součtu místo maxima): skutečná věrohodnost P(odstavec | program, jazyk) by srovnala jazyky bez zkreslení maxima přes volná písmena skluzů; dnes to driver obchází poměrem pevného řetězu písmen.
- Čtení zpět pod víc jazyky v jednom průchodu (K bigramů najednou), až bude součet.
- Volný počáteční stav úseku (log váha na stav místo stavu 0): zobáček odstavce by vstřebal Viterbi místo 68 volání.
- Mřížka přes všechna čtení jako vstup jádra (DAG s koncovými třídami); dnes ji driver skládá přes uzly a cesty značek mimo jediný řetěz zahazuje.
- `core.decode` alokuje pracovní pole a staví plán při každém volání; při ~10^4 voláních na program by se hodilo opakované volání nad týmž plánem s jinými dírami.
- `scripts/vm2/` na poolu (`BUNDLE_SUBDIRS` v `scripts/pool/lamac_bootstrap.py`).
