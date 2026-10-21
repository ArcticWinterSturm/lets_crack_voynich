# Voynichův rukopis: kde to stojí

Stav k 13. 10. 2026. Vstupní stránka: co platí, jedním řádkem na fakt, s kódem řádku v `docs/FAKTA.md`. Plné znění starší karty: `docs/archiv/KARTA_2026-10-13.md`.

## Axiomy

- Kolo na f57v je šifrovací pomůcka. Text nese obsah. Není to generátor. Otázka je jen „jak se tím šifruje“ a kde obsah sedí.
- Slova na sebe nenavazují, protože to šifra smazala. Neměří se to znovu.
- Co šifra nesmazala: šev (konec slova → začátek dalšího) a stavba slova (začátek, jádro, koncovka). To se pasuje na kolo.

## Co číst a v jakém pořadí

| soubor | co v něm je | velikost |
|---|---|---|
| [`remotefox/remotefox_load_instructions.md`](remotefox/remotefox_load_instructions.md) | vstup pro agenta: co číst, kolo f57v a f66r v datech, rejstřík analýzy kola | krátké |
| [`remotefox/remotefox_sifra_zjisteni.md`](remotefox/remotefox_sifra_zjisteni.md) | pracovní obraz stroje a slovníček | 9 kB |
| [`remotefox/remotefox_abeceda.md`](remotefox/remotefox_abeceda.md) | **kanon abecedy**, znak po znaku | 43 kB |
| [`remotefox/remotefox_analyza_kola.md`](remotefox/remotefox_analyza_kola.md) | popis stroje: kolo f57v a list f66r, s obrázky | 272 kB |
| [`remotefox/remotefox_teorie.md`](remotefox/remotefox_teorie.md) | teorie RemoteFox, co ji podporuje a co ne | 13 kB |
| [`SIFRA.md`](SIFRA.md) | vlastnosti šifry s kódy | krátké |
| [`VLASTNOSTI.md`](VLASTNOSTI.md) | co text dělá | krátké |
| [`docs/HYPOTEZY.md`](docs/HYPOTEZY.md) | hypotézy se stavem | krátké |
| [`TODO.md`](TODO.md) | co je otevřené | krátké |
| [`ZMENY.md`](ZMENY.md) | log: co je nového, jen čerstvé dny | 38 kB |
| [`RUKOPIS.md`](RUKOPIS.md), [`PISARI.md`](PISARI.md), [`SYSTEM.md`](SYSTEM.md), [`DIVNE.md`](DIVNE.md) | rukopis a přepis, pět rukou, jak měříme, zvláštnosti | 9 až 25 kB |

Nečíst celé, hledat podle kódu nebo nadpisu: `docs/FAKTA.md` (tabulky měření), `docs/EXPERIMENTY.md`, `remotefox/remotefox_analyza_kola_pokusy.md`, `remotefox/remotefox_analyza_spojeni_dokumentu.md` (zápisy pokusů), `docs/hypotezy_agenti/mechanismus.md` (74 strojů), `docs/archiv/` (i starý log, `log_01.md` až `log_07.md`).

## Abeceda (kanon: `remotefox/remotefox_abeceda.md`)

- Lavice `ch` = `ee` spojené čárkou; `sh` = `ee` s háčkem, jeden znak (I107).
- `cth`, `ckh`, `cph`, `cfh` = vysoký znak, který si nese `e`; pořadí uvnitř (`ete`, `eet`, `tee`) otevřené (I106).
- Rodina `a`: `aiin`, `ain`, `ar`, `al`, `am`, `air`, `aiir` je jeden znak; drží 96 % všech `a` (P52).
- Znaky nejsou: `g` (= `m`), holé `h` (= `e`), `b` (= `-in`), `u` (= `-an`), `j` (= `d`, někdy `l`), `I` (= `e`). Holé `c` je načatá lavice (I111). `z` nerozhodnuto.
- Čtení znaků 16. 10.: všechny `cXh` = `e` + vysoký znak + `e` (pořadí spíš `tee`), `sh` nejspíš lavice s vepsaným `s`/`r`/`d`, `I` a holé `c` = `e`; nástroje porovnávají v abecedě kola (`scripts/canon_alphabet.py`).
- Přepis bez těch znaků: `data/ZL3b-n_normalized.txt`. Měření do 12. 10. jsou počítaná v EVA.
- Na kole chybí: `a` jako písmeno, `q`, `ch`, `n`, `p` samo, vysoké znaky v lavici, `al`, `am`.

## Stroj

- Dvě kola po dvou pásech: vnější (prstenec 1 a řada sedmnácti čtyřikrát) stojí, vnitřní (prstence 3 a 4, střed) se točí. List f66r je druhá půlka téhož archu.
- Pět znaků jen na kole a f66r: `v`, 169, 170, 171, 172. Díly pomůcky, ne písmena.
- Skupina značek a slovo za ní na prstencích 1 a 3 je políčko tabulky švu: 12 skupin ze 14 (I90).
- Stav se mění po slovech a na novém řádku začíná znovu: slova s `e` u začátku řádku, s rodinou `a` u konce (33 % → 52 %); `t` mezi `k` a `t` 27 % → 38 % (I95, I96).
- Dvě nezávislé složky stavu: hrubá (třída slova) a jemná (počítadlo po řádku); výstup závisí na stavu, ne na přechodu (I101).
- Písmeno navíc na začátku řádku (`d`, `s`, `y`, `p`) nastavuje první slovo jako šev, nikdy před `q` (I99).
- Stránka má vlastní barvu (22 až 28 % rozptylu), řádek po odečtení stránky ne (I110, I112).
- Klíč ve slově: začátek a vysoký znak (I103). Kandidáti na obsah: poslední znak, počet `e`, koncovka. Obsah není jedno písmeno na slovo v pořadí slov (I108).
- U vysokého znaku je uvnitř slova řez ostřejší než mezera (I105).

## Text v číslech

- Návaznost slov 0,005 bitu; nejnižší z 83 textů 0,012 (C14). Slévání slov to nevyrobí (C12).
- Šev: konec slova o začátku dalšího 0,13 / 0,25 / 0,24 bitu u rukou 1 / 2 / 3 (D1, D18); přes konec řádku nic (E1). Tabulka: `images/teorie/sev_jako_tabulka.png`.
- Slovo = začátek + jádro + koncovka; čtyři jádra dělají 54 % slov. Začátek je svázán se svým jádrem 0,57 bitu, s koncovkou slova před sebou 0,12 (D19).
- Slitá slova jsou zvyk psaní mezer: `l` se píše dohromady v 90 %, `ol` v 71 %, `ar` v 31 % (P48).
- Řádek: znak navíc před 24,1 % prvních slov řádku (druhá slova 2,1 %), před 45,5 % prvních slov odstavce. `-am` 135 na tisíc posledních slov řádku, 5 uvnitř (A30). Za kresbou se začíná znovu (A35).
- Arch má svou oblibu koncovek a slov; je to četnost, ne klíč (H17).
- Slova psaná jednou: první slovo řádku 14,8 %, poslední 12,3 %, uvnitř 5,7 %, první slovo odstavce 35,5 %.
- Popisky: stejné slovo u úplně jiných věcí v 75 případech ze 121 (I28); znak navíc nemají častěji než slova uvnitř řádku (I34).
- Pět rukou píše podle stejných pravidel, styl jde za rukou ([`PISARI.md`](PISARI.md)).

## Vyloučeno

- Záměna znak ↔ písmeno: lamač rozlomí 463 srovnávacích textů, rukopis ne.
- Text knihy jako jazyk přepsaný znak za písmeno: sloupec f66r (I92), střed kola (I97), prstence (I98), 126 kruhů, paprsků a popisků (I102).
- Písmeno na slovo z tabulky v pořadí řeči do 45 % nulových slov (F25, F27, F29, F30, I36).
- Přeskládání písmen a pevné trasy slov přes mřížku (F26).
- Klíč posouvaný nebo přepínaný po slovech, řádcích, stránkách, arších nad koncovkami a jádry (A23, A24, H17).
- Řada sedmnácti jako abeceda s otáčením: 7040 kombinací (I109, I93). Nastavit kolo podle znaku a přečíst položku: 825 způsobů (I100).
- Kolo bez stavu (písmeno = položka, otočení jen na stránku a řádek) z francouzštiny text tvaru rukopisu nevyrobí: síto 743 tisíc programů ne, zasazená šifra proti rukopisu 5/36, nejlepší z 200 programů 8/36 (I122, I124, I127). Stav je nutný; síto se stavem zatím nemá míru, která otáčení vidí (I128).
- Znaky před řádky na f49v, f76r, f66r neříkají nic o řádku (I99, I104). Čtvrtina kola jako stav tažený slovy před: je to místo v řádku (I95).
- Řídká zpráva ve volných tvarech (B9), slabika jako slovo (C10, C11), gramatika jazyka (P46), číslice, popisky jako názvy.
- Ze 74 strojů nevyrobí rukopis celý žádný ([`mechanismus.md`](docs/hypotezy_agenti/mechanismus.md)).

Stažené závěry, ke kterým se nevrací: `docs/FAKTA.md`, oddíl N.

## Otevřené

- Kudy do slova vstupuje otevřený text.
- Rodiny otočení kola (jednou na stránku, indikátor + krok, z posledního znaku předchozího slova) nejsou vyvrácené, jen netestované správným skóre: hrubá síla se skórem s2 částečnou šifru nevidí (I140), s3b ji najde (I141); otočení jednou na stránku s3b nic nepřečetlo (I143), prevword a indikátor se přepočítávají.
- Co nastavuje stránku.
- Sudoku po stavech: volná záměna glyf → písmeno zvlášť pro každý stav ([`TODO.md`](TODO.md)).
