# 2026-11-01 envelope_catalog

```toml
jmeno = "envelope_catalog"
datum = 2026-11-01
rodina = ""
co = "Katalog obálky: každé slovo f49v, f58r, f85r1 (jeho čtení) a textových řádků f66r (papír) rozložené na kusy prstenců 1–4 f57v, všechny rozklady všech variant s polohou každého kusu; výchozí mód kola (sh, ch znaky kola), mód lavice (kanon) vedle"
otazka = "Na jaké kusy, které na kole fyzicky stojí, se rozpadá každý token, kolik to stojí člověka (kusy, řezy, řezy rodiny a, celé položky) a kde každý kus stojí (prstenec, místo prstence, položka, úhel, čtvrtina)? Která slova se nerozloží? Co z toho stojí na prstenci 2 jako výstupu a jak si stojí tři čtení lavice s vysokým znakem?"
mira = "Žádná: počty variant a rozkladů, rozložení nejmenšího počtu kusů na slovo, nejlevnější rozklad s prstencem 2 a bez něj, nejlevnější rozklad v každém čtení lavice. Datový produkt pro hledání pravidel rozkladu, ne měření."
nula = "Žádná, záměrně (katalog ke čtení, bez verdiktu)."
kontrola = "tests/box/wheel/test_envelope.py na skutečných položkách kola: ytaipom = yt z yty (r1:21) + ai jen jako řez rodiny a + p + o + m; daiin celá položka r3:0 a r3:26 i d + aiin; ain na kole není; v módu kola sh + sh + dar tři celé položky a ch jen z pchchy, ofchey, soefchees, chedaiin, chety, tchor; každá lavice cth čtyř stránek má rozklad ligaturou přes tchor nebo oteeody, cthor = celá položka tchor (r3:21); otvírák = místo 16 řady (r2:15, 32, 49, 66) a místo 8 prstence 4 jako varianta, bez prstence 2 jediný otvírák; žádná šibenice nestojí za ch / ee; mód lavice dá přesně katalog z 1. 11. (598 kusů na 1 482 místech, 4 300 variant, 408 258 rozkladů, nejméně kusů 270 / 583 / 244 / 31 / 6 / 1); f jen ve čtvrtinách 1–2, p jen 3–4; kusy skládají variantu; každé slovo čtyř stránek rozložené nebo vypsané; žádné kotouče."
skript = "scripts/analysis/kolo/envelope_catalog.py"
skripty = ["scripts/analysis/kolo/envelope_catalog.py", "scripts/box/wheel/envelope.py"]
commit = "a3078226"
verdikt = "popis"
vysledek = "Mód kola (výchozí): všech 1 135 slov se rozloží (1 579 variant, 17 469 rozkladů), nejméně kusů na slovo 1 / 2 / 3 / 4 / 5 / 6 u 230 / 492 / 328 / 67 / 15 / 3 slov; mód lavice (kanon) 4 300 variant, 408 258 rozkladů, 270 / 583 / 244 / 31 / 6 / 1. Bez prstence 2 se rozloží pořád všechna slova a počet kusů ani rozkladů se nezmění; dražší (řez místo celé položky) je jen 27 slov s p (celé p stojí jen na řadě). Z 53 slov s lavicí s vysokým znakem dosáhne nejlevnějšího rozkladu kanon u 46, ligatura (X před ch / ee) u 42, otvírák u 7; ligatura s X za ch / ee nejde nikde."
fakta = []
soubory = ["envelope_catalog_run.txt", "envelope_summary.json", "envelope_locations.tsv", "f49v_envelope.txt", "f58r_envelope.txt", "f85r1_envelope.txt", "f66r_envelope.txt", "bench/envelope_summary.json", "bench/envelope_locations.tsv", "bench/f49v_envelope.txt", "bench/f58r_envelope.txt", "bench/f85r1_envelope.txt", "bench/f66r_envelope.txt"]
data_v_gitu = true
vyplneno = "ručně (agentka envelope, 1. 11. 2026; módy, prstenec 2 a lavice agentka bench, 1. 11. 2026)"
```

**Otázka.** RemoteFox 1. 11.: „pokud bereme text jako ciphertext, tak ty tokeny které ho tvoří jsou obálka cleartextu“; „z těch pár listů, všechny varianty … vypíšeme každý řádek textu pod sebou v různých variantách“. Inverzní cesta ([obálka](../../../remotefox/remotefox_analyza_obalka.md)): bez latiny a bez programu rozložit každý token na kusy kola a říct, kde každý stojí. Později téže noci: „na kole jsou tak je řešit nebudeme a nebudou to ee“ (výchozí mód kola), „myslím že kolo 2 je vstup, ale samozřejmě si tím jistý nejsem“ (prstenec 2 jen vstup jako druhé nastavení) a dvě vysvětlení lavice s vysokým znakem, „chtělo by to testovat obě“ (test: [bench_ligature_opener](../2026-11-01_bench_ligature_opener/README.md)).

**Zdroj textu.** f49v, f58r, f85r1: jeho čtení, text odstavců (`box.sources.page`, sloupec znaků f49v je lokus `L`, ven). f66r: 32 řádků textu z jeho čtení na papíře z 11. 10. (`box.sources.f66r.lines("paper")`), bez obou sloupců; v čitelném souboru u prvního řádku každého bloku slovo sloupce a jeho znaky.

**Kusy a abeceda.** Kus = souvislý běh písmen jednoho čtení jedné položky výstupních prstenců (`box.sources.wheel.glyphs`; střed a `dairal` ne). Slovo i položka touž funkcí (`box.wheel.envelope.unit_options`):

- **mód kola** (výchozí, hlavní složka): `sh` a `ch` jsou znaky kola, každý jedno písmeno. Lavice s vysokým znakem (`ckh`, `cth`, `cph`, `cfh`) má tři čtení, u varianty označená: kanon (`e` X `e` v pořadí `tee` / `ete` / `eet`), otvírák (`c` = znak místa 16 řady, na pásu q1 při 34° otevřené `c` s tahem; místo 8 prstence 4 při 8° stejného tvaru jako varianta + X; zavírací půlka lavice kusem kola není), ligatura (X `ee` / X `ch` nebo `ee` X / `ch` X uvnitř jednoho kusu). 306 kusů na 896 místech.
- **mód lavice** (kanon do 1. 11., podsložka `bench/`): `ch` = `e e`, lavice = `e` + znak + `e`, `sh` = lavice s `s`, `r`, `d` nebo `y`. 598 kusů na 1 482 místech; výpis je bajt po bajtu katalog z 1. 11.

V obou je rodina `a` jeden znak, hranice kusu uvnitř ní je dovolená a počítá se jako řez rodiny `a`; `k`/`t`, `f`/`p`, `r`/`s` zvlášť. Místo = vlastní index prstence od 0; úhel a čtvrtina řady (nula 308,55°) jen jako pomůcka, prstence se do kotoučů neseskupují.

**Ceny.** Kusů; řezů (kus stojí na kole jen uvnitř položky); řezů rodiny `a`; celých položek. Rozklady jdou od nejlevnějšího: nejméně kusů, pak nejméně řezů, řezů `a`, nejvíc celých.

**Výsledek.** Viz hlavička; tabulky po stránkách, módy, prstenec 2, čtení lavic, rodina `a` a `q` jsou v `envelope_summary.json` (direktiva `{obalka}`: tabulky `mody`, `prstenec2`, `lavice` a pohled `radek` s argumentem `lokus` na jeden řádek z čitelného souboru). Prstenec 2 má jen jednoznakové položky a každé jeho písmeno stojí jinde aspoň jako řez, proto se bez něj nemění ani počet kusů, ani počet rozkladů; mění se jen to, co je celá položka (`p`).

**Meze.** Čitelný soubor ukazuje nejvýš 12 řádků na slovo (čtení lavic, která berou tatáž místa kola, jedním řádkem „xN readings“, čtení lavice ve složených závorkách); úplný seznam je v TSV. V módu kola má každé slovo s lavicí varianty, které se nerozloží (ligatura s X za `ch` / `ee`), ty se mezi „varianty bez rozkladu“ nepočítají; vypisují se jen varianty s písmenem, které kolo nemá (jeho `_`). Úhel je z nakresleného postavení; v čem se položky prstence liší mezi sebou při otočení, nese jen místo.

**Soubory.** Hlavní složka = mód kola, `bench/` = mód lavice: `<stránka>_envelope.tsv` (řádek = rozklad: lokus, slovo, varianta, písmena, pořadí, kusy, řezy, řezy `a`, celé, kde slovo řeže rodinu `a`, kusy `+`, druhy kusů `w`/`c`/`a`, čtení lavice; místa kusů přes `envelope_locations.tsv` podle kusu, sloupec `opener`; mimo git, skript postaví oba módy asi za minutu), `<stránka>_envelope.txt` (čitelný), `envelope_locations.tsv`, `envelope_summary.json`, `envelope_catalog_run.txt`. Načítání pro analýzy: `box.wheel.envelope.catalog(page, mode, rings)`.
