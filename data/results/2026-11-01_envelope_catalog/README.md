# 2026-11-01 envelope_catalog

```toml
jmeno = "envelope_catalog"
datum = 2026-11-01
rodina = ""
co = "Katalog obálky: každé slovo f49v, f58r, f85r1 (jeho čtení) a textových řádků f66r (papír) rozložené na kusy prstenců 1–4 f57v, všechny rozklady všech variant s polohou každého kusu"
otazka = "Na jaké kusy, které na kole fyzicky stojí, se rozpadá každý token, kolik to stojí člověka (kusy, řezy, řezy rodiny a, celé položky) a kde každý kus stojí (prstenec, místo prstence, položka, úhel, čtvrtina)? Která slova se nerozloží?"
mira = "Žádná: počty variant a rozkladů, rozložení nejmenšího počtu kusů na slovo. Datový produkt pro hledání pravidel rozkladu, ne měření."
nula = "Žádná, záměrně (katalog ke čtení, bez verdiktu)."
kontrola = "tests/box/wheel/test_envelope.py na skutečných položkách kola: ytaipom = yt z yty (r1:21, 89,6–93,9°) + ai jen jako řez rodiny a + p + o + m; daiin celá položka r3:0 a r3:26 i d + aiin (r3:27, r4:5); ain na kole není, rain jen přes řez; sh + sh + dar (r4:27) tři celé položky; f jen ve čtvrtinách 1–2, p jen 3–4; kusy skládají variantu; každé slovo čtyř stránek rozložené nebo vypsané; žádné kotouče."
skript = "scripts/analysis/kolo/envelope_catalog.py"
skripty = ["scripts/analysis/kolo/envelope_catalog.py", "scripts/box/wheel/envelope.py"]
commit = "a3078226"
verdikt = "popis"
vysledek = "Všech 1 135 slov čtyř stránek se rozloží (4 300 variant, 408 258 rozkladů); nejméně kusů na slovo 1 / 2 / 3 / 4 / 5 / 6 u 270 / 583 / 244 / 31 / 6 / 1 slov. Bez rozkladu je jen 14 variant tří slov s jeho `_` (nepřečtený glyf). `q` stojí na prstencích 1–4 jen v `qokar` (r1:39), slova s `q` se rozloží přes jeho řez. `ain`, `dain`, `rain`, `aiiin`, `daiiin` bez řezu rodiny `a` nejdou."
fakta = []
soubory = ["envelope_catalog_run.txt", "envelope_summary.json", "envelope_locations.tsv", "f49v_envelope.txt", "f58r_envelope.txt", "f85r1_envelope.txt", "f66r_envelope.txt"]
data_v_gitu = true
vyplneno = "ručně (agentka envelope, 1. 11. 2026)"
```

**Otázka.** RemoteFox 1. 11.: „pokud bereme text jako ciphertext, tak ty tokeny které ho tvoří jsou obálka cleartextu“; „z těch pár listů, všechny varianty … vypíšeme každý řádek textu pod sebou v různých variantách“. Inverzní cesta ([obálka](../../../remotefox/remotefox_analyza_obalka.md)): bez latiny a bez programu rozložit každý token na kusy kola a říct, kde každý stojí.

**Zdroj textu.** f49v, f58r, f85r1: jeho čtení, text odstavců (`box.sources.page`, sloupec znaků f49v je lokus `L`, ven). f66r: 32 řádků textu z jeho čtení na papíře z 11. 10. (`box.sources.f66r.lines("paper")`), bez obou sloupců; v čitelném souboru u prvního řádku každého bloku slovo sloupce a jeho znaky.

**Kusy a abeceda.** Kus = souvislý běh písmen jednoho čtení jedné položky prstenců 1–4 (`box.sources.wheel.glyphs`; střed a `dairal` ne), 598 kusů na 1 482 místech. Slovo i položka týmž kanonem (`Alphabet.units`): `ch` = `e e`, lavice = `e` + znak + `e` v pořadí `tee` / `ete` / `eet`, `sh` = lavice s `s`, `r`, `d` nebo `y` (12 čtení). Rodina `a` je jeden znak, ale hranice kusu uvnitř ní je dovolená a počítá se jako řez rodiny `a` (na straně slova i položky). `k`/`t`, `f`/`p`, `r`/`s` zvlášť. Místo = vlastní index prstence od 0; úhel v nakresleném postavení a čtvrtina řady (nula 308,55°) jen jako pomůcka, prstence se do kotoučů neseskupují.

**Ceny.** Kusů; řezů (kus stojí na kole jen uvnitř položky); řezů rodiny `a`; celých položek. Rozklady jdou od nejlevnějšího: nejméně kusů, pak nejméně řezů, řezů `a`, nejvíc celých.

**Výsledek.** Viz hlavička; tabulky po stránkách, rodina `a` a `q` jsou v `envelope_summary.json` (direktiva `{obalka}` na webu). Nejvíc rozkladů mají slova se dvěma `sh` (144 čtení): `shofshedy` (f85r1.23) 62 436, `shefshoro` 42 764, `shetshdy` 40 864, `shshdar` 26 954; nic se neořezává.

**Meze.** Kus smí přejít hranici lavice (`seees` = celá položka `shes` r3:3 pro `{sh}{sh}…` čtené `see` + `ese`); kanon to dovoluje, cena to nevidí. Čitelný soubor ukazuje nejvýš 12 řádků na slovo (čtení lavic, která berou tatáž místa kola, jedním řádkem „xN readings“); úplný seznam je v TSV. Úhel je z nakresleného postavení; v čem se položky prstence liší mezi sebou při otočení, nese jen místo.

**Soubory.** `<stránka>_envelope.tsv` (řádek = rozklad: lokus, slovo, varianta, písmena, pořadí, kusy, řezy, řezy `a`, celé, kde slovo řeže rodinu `a`, kusy `+`, druhy kusů `w`/`c`/`a`; místa kusů přes `envelope_locations.tsv` podle kusu; 3,5 / 6,0 / 20,6 / 7,7 MB, mimo git, skript je postaví asi za minutu), `<stránka>_envelope.txt` (čitelný, 0,4 až 0,9 MB), `envelope_locations.tsv`, `envelope_summary.json`, `envelope_catalog_run.txt`. Načítání pro analýzy: `box.wheel.envelope.catalog(page)`.
