# Studie: nápis latinkou na f66r jako otevřený text nápisu nad ním

Nápad (a) RemoteFox, 16. 10. 2026 ~05:00 (`TODO.md`, „Tři nápady RemoteFox k f66r“). Jen proveditelnost; měření na vzorku, skript mimo repo.

## 1. Co je co

| | text | lokus / zdroj | délka |
|---|---|---|---|
| nápis latinkou | `u en mue clef` (pracovně); fórum `den mus del` | jen sken, v ZL není jako lokus; [kapitola](../../remotefox/remotefox_analyza_kola.md#napis-latinkou-u-kresby-dvou-kol-na-f66r-u-en-mue-clef) | 3 slova pod šipkou, 10 písmen, 7 různých (`e` 3×, `u` 2×) |
| čtení písmen | 1. `jen aen alen uen clen aien dan len` (+ `-u`), 2. `mvo muo mus mua mue`, 3. `glep glef clef clep del` | tabulka v kapitole | 15 × 4 × 5 = 300 čtení (`v` = `u`, přidané `den`) |
| nápis nad ním | `otcheo,daiin.chty.ykees,cheg` (`g` = `m`) | `<f66r.82,@Lx>` v `data/ZL3b-n.txt`, „text above female figure“ | 5 slov, 20 glyfů (`GLYPHS`) |
| kus nad latinkou | `otcheo daiin chty` (levá část nad kruhy, pod `otcheo` šipka) | tamtéž | 3 slova, 5 + 4 + 3 = 12 glyfů |

Tři slova latinkou pod třemi slovy vlevo: zarovnání slovo na slovo je dané kresbou, ne volné.

## 2. Co o něm říká vlastní teorie

- `remotefox_analyza_kola.md`, kapitola výš: hypotéza (12. 10.), „kde se v tom mění klíč“; jisté jen `m` a `mue clef`; věta stojí na třech sporných písmenech; bod 4 „co by rozhodlo“ je přesně tenhle test („jediné místo knihy, kde stojí šifra a její čtení u sebe“).
- [`remotefox_analyza_kola.md`, „Nápis latinkou u kresby dvou kol na f66r“](../../remotefox/remotefox_analyza_kola.md#napis-latinkou-u-kresby-dvou-kol-na-f66r-u-en-mue-clef): totéž, stav „hypotéza“; `remotefox_analyza_spojeni_dokumentu.md`, pokus o kresbě dole: kolo jako dvě kola po dvou pásech, nakreslená poloha není zvláštní.
- `remotefox_teorie.md`, „Latinka na řadě“: latinka 17 míst (`a b c d e f g i l m n o p r s t v`), slovo nese 2 až 3 písmena. Tady 10 písmen na 3 slova = 3,3 písmena na slovo, 1,2 glyfu na písmeno.

## 3. Prostor

| složka | rozsah | zdroj |
|---|---|---|
| program (start, cesta, výpis, druhá cesta, `cat`/`or`) | 631 256 (seznam v2) | `wheel_programs.py`, `data/wheel_programs_list_v2.jsonl` |
| otočení na řádek | 17 (řez 2/3); 289 (2/3 + 1/2 nebo 2/3 + 3/4) | `lamac_kolo.TURNS`, `lamac_sito.CUTS` |
| „konfigurace znaků“ = klíč písmeno → položka startovního prstence | 7 písmen do 31 až 68 položek: 68⁷ ≈ 6,7·10¹² na konfiguraci | prstence 51 / 68 / 31 / 35 položek |
| homofony | písmeno → až H položek téhož textu (`--homophones`, `choose cycle/prev/pos`) | `lamac_sito.homophone_slots` |
| čtení nápisu | 300 | tabulka 1 |

Dopředná hrubá síla (všechny klíče, zašifrovat, porovnat): 6,7·10¹² × 10,7·10⁶ konfigurací, neproveditelné. Klíč se ale nemusí hádat: inverze (jako `reverzni_solver.py`) rozseká každé ze tří slov na kusy, které program při daném otočení píše, a klíč je constraint problem (injektivní písmeno → položka, opakované písmeno = tentýž kus). Klíč tím mizí z prostoru; zbývá program × otočení × čtení.

## 4. Test a cena (měřeno 16. 10., Pi pod zátěží, skript `/tmp/f66r_csp.py`)

- **Shoda:** přesná, slovo = slepené kusy jeho písmen, otočení jedno na celý nápis. Striktně: každé písmeno píše kus. Volně: písmeno smí mlčet (jako `lamac_sito.encipher`, kus `None` se zahodí).
- **Analyticky, striktně, bez běhu:** `mue` končí na `e`, takže kus `e` je konec `daiin` (`n`, `iin`, `aiin`, …), a ten musí stát i v `otcheo` a `chty`. Nestojí. **`uen mue clef` → `otcheo daiin chty` je v modelu „písmeno = jedna položka“ nemožné pro každý program, otočení a klíč.** Totéž `u` (začátek `otcheo`, uvnitř `daiin`). Volně to jde jen s `e` i `u` němými.
- Vzorek 316 programů (každý 2000. ze v2) × 17 otočení = 5 372 konfigurací × 300 čtení = 1 611 600 dvojic, striktně: **rukopis 0, nula prstenců 0**. 123 µs na dvojici.
- Vzorek 32 programů, 544 konfigurací, volně: rukopis 2 konfigurace / 32 dvojic (16 čtení, všechna `aien mu{o,s} …`, `uen mue clef` 0), **nula prstenců 4 / 99**, 5 náhodných trojic slov z textu 0. Volný režim se vyrovná nule: nemá zuby.
- Stavba tabulek kusů: 100 ms na program (17 otočení, všechny položky) → 17,5 jádrohodiny pro v2 a řez 2/3; nebo číst hotové `wheel_programs_tables.jsonl` (676 MB, mimo strom).
- Celý prostor, řez 2/3, striktně, 300 čtení: 10,7·10⁶ konfigurací; s předfiltrem „každé ze tří slov jde rozsekat“ (jedno rozsekání na konfiguraci, čtení až na přeživších) asi 5 až 10 jádrohodin + tabulky. Řezy na dvou místech: × 17 (289 otočení), asi 100 až 300 jádrohodin na variantu.
- Homofony H = 2: `e` smí mít dvě položky, analytický zákaz padá; prostor klíčů roste, CSP zůstává stejně levný (zkouší se H položek místo jedné).

## 5. Kontroly

- **Nula prstenců:** totéž na `lamac_sito.shuffled_wheel` (aspoň 3 seedy); verdikt = počet zásahů rukopisu proti rozdělení nuly, ne holý zásah.
- **Nula cíle:** 100 náhodných trojic sousedních slov odstavců se stejnými délkami v glyfech (5, 4, 3); a nápis `otcheo daiin chty` proti náhodným trojslovím latinky (starofrancouzský text ze `data/period`) se stejným vzorem opakování písmen (`e` 3×, `u` 2×).
- **Kontrola zasazením:** trojslovní věta zašifrovaná `lamac_sito.encipher` známým programem a otočením musí vyjít s tím programem a otočením (a s homofony H = 2 také).
- Čekaný počet náhodných zásahů: na vzorku 0 v 1,6·10⁶ dvojicích obou stran, tedy pod ~2·10⁻⁶ na dvojici; na 3,2·10⁹ dvojicích celého prostoru může náhoda dát stovky až tisíce. Jen nula ze stejného běhu řekne, co zásah znamená.

## 6. Verdikt

- **Striktní model s `uen mue clef`: neběžet, je vyloučený vzorem písmen** (bod 4). Platí pro všech 631 256 programů i pro řezy na dvou místech; neplatí pro čtení bez `e` na konci druhého slova (`muo`, `mus`, `mua`), ani s homofony.
- **Volný model (němá písmena): neběžet,** na vzorku má nula víc zásahů než rukopis.
- **Stojí za malý PoC:** striktní inverze přes celý seznam v2, řez 2/3, 300 čtení, H = 1 a H = 2, rukopis + 3 nuly prstenců + nula cíle + zasazení. Otázka: vyjde nějaké čtení s nějakým programem jen na rukopisu a ne na nulách?
- **PoC:** `scripts/f66r_napis_inverze.py`; vstupy `data/wheel_programs_list_v2.jsonl` (nebo tabulky), `data/ZL3b-n.txt` lokus `f66r.82`, 300 čtení z tabulky 1; výstup `data/f66r_napis_inverze_run.txt` (zásahy per čtení, per program, proti nulám). Cena asi 25 jádrohodin = 8 až 9 h na třech jádrech, nebo hodinové střípky po programech (32 kusů).
- **Meze:** jeden nápis, 12 glyfů, 3 opakovaná písmena: test unese jen „nejde“ nebo „jde i na nule“; pozitivní zásah bez čistých nul nic neříká. Čtení latinky je samo nejisté (první slovo otevřené).
