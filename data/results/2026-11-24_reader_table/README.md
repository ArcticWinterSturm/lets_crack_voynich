# 2026-11-24 reader_table

```toml
jmeno = "reader_table"
datum = 2026-11-24
co = "Čtenář: kus slova najde na prstencích 1, 3, 4 a po paprsku přečte znak řady pod ním (vstupní abeceda, kterou text nepíše); tabulka slovo → rozklady → místa kusu → znaky řady pro f66r a jeho tři další stránky, co by muselo říct nastavení řádku (čtvrtina, půlka, prstenec, otočení disku), proud znaků z jednoznačných kusů a baterie"
otazka = "Má kus slova na kole jediné místo, nebo ho zjednoznační jedna informace na řádek (čtvrtina, půlka f/p, prstenec, otočení disku 34 nebo dvou disků), a souvisí ta informace se znakem sloupce f66r? Nese slovo jedno písmeno (jeden jednoznačný kus) a rám je pravopis?"
mira = "Slova s jediným čtením na řadě a bity, které řádku chybí (součet log2 počtu posloupností znaků řady přes slova); u nastavení nejlepší hodnota na řádek; u otočení 68 zastávek (68 × 68 u dvou otočení); u H1 podmíněná entropie rámu a baterie na proudu znaků."
nula = "Kolo rozdané `matched` (`box.wheel.dealt_items.dealt_rings`, položka na místo položky se stejným počtem znaků, značky stojí), týmž kódem a se stejnou volností (100 losů u A a C, 20 u otočení na f66r, 10 až 20 na ostatních stránkách); slova stránky rozdaná mezi řádky (20 losů); znak sloupce rozdaný mezi řádky (10 000 permutací); u rámu kus, předchozí konec a poloha rozdané mezi slova (200 losů); baterie s nulou `dealt`."
kontrola = "zasazená latina: doslovný postup (položka nad znakem řady → kus) se zpět NEPŘEČTE ani pisateli (není prostý); pisatel `clean` (kus, který v čtvrtině čte jen svůj znak) se přečte celý (238/238, 263/265, 169/170 slov) a test sloupce zasazenou vazbu najde (p < 0,0001); otočení: kontrola nemá sílu (viz Výsledek); H1: zasazené písmeno = kus jednoho místa v náhodném rámu se čte zpět z 0,87 až 0,93 a baterie ho čte jako latinu (A z 4,6 až 6,1, C z 3,5 až 6,8)"
skript = "workbench/b0/2026-11-24_ctenar/reader_table.py (table, settings, read, control), reader_turns.py (lines, pages, control; H2), reader_frame.py (frame, stream; H1)"
commit = "viz git log"
verdikt = "ne: na f66r i jeho stránkách se čte jednoznačně 3 až 15 % slov; žádná jedna informace na řádek (čtvrtina, půlka, prstenec, prstenec + čtvrtina, otočení `12|34`, `12|3|4`, `1|2|34`) řádek nepřečte a nic není nad kolem `matched`; se sloupcem nic; jeden jednoznačný kus má jen 20 až 38 % slov, rám jím daný není a proud znaků baterie nečte. Doslovný postup „písmeno → znak řady → položka nad ním → kus“ není prostý ani pro pisatele."
vysledek = "f66r: jedno čtení 32 / 19 / 18 slov (čtenář mid / head / tail); kus s víc místy pod týmž znakem 0,00 (rozdané 0,002 až 0,005); řádku chybí medián 33,6 / 37,4 / 16,9 bitu; nejlepší otočení ubere ~1 bit na řádek, součet 992,7 proti rozdanému 965,2 až 1 022,9; H(rám | kus) 1,82 proti 1,92 až 2,24 s kusem rozdaným; baterie na rukopisu C z −2,5 až 0,8"
fakta = ["I377", "I378", "I379"]
soubory = ["*_run.txt", "f66r_reader_table.tsv"]
data_v_gitu = true
vyplneno = "subagentka agentky kola (worktree ctenar_1124), 24. 11. 2026"
```

**Otázka.** RemoteFox 24. 11. 2026 (chat agentky kola, doslova): „pri desifrovani ctenar musi provadet reverzni operaci a _musi_ byt jasny co ma na kole kam vybrat / namapovat / udelat. a me to z toho textu proste jasny neni“; „vstupni pismeno musi vstoupit bud na 2 nebo 4. spis na 2. znaky co tam jsou a kniha je nepise jsou velmi zajimavy; vstupni abeceda, co je vymazana z textu knihy a nikdy se nebere.“

Úvaha agentky kola (ne jeho slova): čtenář má jen napsané slovo a znak sloupce. Kus najde na prstenci 1, 3 nebo 4 a po paprsku přečte znak řady (prstenec 2), tedy písmeno ve vstupní abecedě. Aby to šlo, musí mít kus jediné místo, nebo ho musí zjednoznačnit nastavení řádku (práce sloupce f66r). H1 a H2 jsou hypotézy subagentky z anomálií první části, zadané agentkou kola.

**Čísla řádků:** lokusy jeho čtení f66r, `f66r.50` = první řádek textu, `f66r.54` = ř. 5 (I290). Přiřazení znaků sloupce: po pořadí (`f66r.50` `y`, `.51` `o` … `.81` `d`) a geometricky (`box.sources.f66r.column`, nejbližší řádek na skenu); vedené obě.

**Výsledek.**

- **Doslovný postup není prostý ani pro pisatele.** Pisatel „písmeno → znak řady → položka nad ním → kus“ dá na jednom prstenci a v jedné čtvrtině ze 17 písmen jen 6 až 12 různých kusů, když opisuje celou položku, 10 až 17, když opisuje hlavu, a 9 až 17, když opisuje konec. Kotva čtenáře na pisatelově vlastním místě vrátí pravé místo řady u 178 z 204 (hlava) a u 109 z 204 (celá položka). Zasazený text takového pisatele se zpět nepřečte ani s pravým prstencem a čtvrtinou: správně 59 / 94 / 58 slov z 271 / 271 / 173. Aby čtenář četl, musí pisatel brát kus, který je pod svým znakem jednoznačný (`clean`), a to je krok výběru navíc. Některá písmena takový kus v dané čtvrtině nemají (38 až 197 ztracených písmen) (`control_run.txt`).
- **A. Tabulka** (`f66r_reader_table.tsv`, `table_run.txt`): f66r má 289 slov a 18 je mimo kolo, všechna s lavicí (`cthdy`, `chckhy`, `chcpheor`…).
  - Jedno čtení: 32 / 19 / 18 slov (mid / head / tail).
  - Kus s jediným místem (asi třetina výskytů):
    - `qok` / `qo` / `q` (r1 `qokar`) → `l` q4;
    - `eeody` / `eody` (r4 `oteeody`) → `169v` q4;
    - `ky` (r4 `sheky`) → `x` q4;
    - `or` (r3 `tchor`) → `170` q3;
    - `ched` (r3 `chedaiin`) → `170` q2;
    - u čtenáře head `dy` (r1 `dydas`) → `s` q4, 74 výskytů.
  - Kus s víc místy neleží NIKDY dvakrát pod stejným znakem řady (0,00). U rozdaného kola je to 0,002 až 0,005 (průměr přes 100 losů), takže jde o geometrii (51 / 31 / 36 položek proti 68 místům řady), ne o návrh kola.
  - Nejednoznačné jsou hlavně krátké kusy. `o` má 23 míst pod 13 znaky, `d` 20 míst pod 14 znaky, `che` stojí pod `170` q2 (`chedaiin`) i pod `o` q3 (`chety`).
  - Ostatní stránky: jedno čtení 3 až 15 % slov (f49v, f58r, f85r1).
- **B. Nastavení jednou informací** (`settings_run.txt`): řádku chybí v mediánu 33,6 / 37,4 / 16,9 bitu. Bez ztráty slova je čtvrtina přípustná ve 14 / 1 / 0 řádcích z 32 a prstenec + čtvrtina v 7 / 0 / 0; celý řádek nepřečte žádná. Se znakem sloupce: p 0,25 až 0,99, po pořadí i geometricky. Řádky se stejným znakem sdílejí nejlepší půlku f/p méně než náhodně (0,48 proti 0,61 při znacích rozdaných mezi řádky).
- **C. Co čtenář přečte** (`read_run.txt`): `f66r.54` (mid) je celý v q4.
  - `qokeeody` = `qok` → `l` + `eeody` → `169v`; `qokar` → `d`; `sheky` → `v`.
  - Posloupnost je tedy `l 169v | l 169v | l 169v | d | v | l 169v`. Opakuje se, protože se opakuje slovo.
  - `f66r.55` a `.56` jsou skoro celé nejednoznačné (`ykeeody` 432 posloupností), kromě `dsheol` = `dsh` → `e` q2 + `eol` → `172` q1.
  - Druhy znaků, entropie, zvláštní znaky, opakování a kroky po řadě jsou proti rozdanému kolu všechny |z| ≤ 2,0 (18 čísel).
- **H2: otočení disku jako nastavení řádku** (`turns_*_run.txt`). Výsledek je strukturní: kus s jediným místem čte při každém otočení jednoznačně, jen jiné písmeno. Míra nejednoznačnosti tak pozná otočení jen podle kusů, jejichž místa leží na dvou discích a při něm padnou pod jeden znak. V `12|34` je takových kusů 7 až 10 (mid: `fch`, `de`, `of`, `ol`, `otey`, `tey`, `dk`, `ody`, `as`), každý jen při 1 až 7 zastávkách, a rozdané kolo jich má stejně (6 až 14 ve dvou losech). Nejednoznačné kusy (`o`, `d`, `y`, `l`, `che`) mají víc míst na JEDNOM disku a ty otočení nesjednotí.
  - Kontrola proto nemá sílu. Pisatel s tajným otočením najde kus s místy na dvou discích sjednocený právě při něm jen pro 3 až 22 slov z ~270. Tajné otočení je nejlepší samo v 0 až 1 ze 32 řádků. Bez té podmínky (kusy jednoho místa) je tajné otočení mezi nejlepšími v 26 až 32 řádcích, ale nikdy samo.
  - Rukopis, `12|34`: nejlepší otočení ubere řádku ~1 bit. Součet nejlepších bitů je 992,7 (mid), u rozdaného kola průměr 1 002,3 a rozsah losů 965,2 až 1 022,9; slova přeházená mezi řádky 989,7 až 996,7. Totéž platí v `12|3|4` a `1|2|34` a na f49v, f58r, f85r1.
  - „Nejlepší“ otočení je většinou jedno pro celou stránku (55 u mid, 12 u head, 29 u tail), takže je to vlastnost kola, ne řádku. Rozdíl k další zastávce je 0,0 až 2,2 bitu.
  - Se sloupcem (absolutní poloha i změna od předchozího řádku, po pořadí i geometricky) je p 0,05 až 1,00. Jediné p 0,046 (head, `12|3|4`, změna, po pořadí) je mezi 36 testy.
  - Řádky se zvláštním znakem (`f66r.58` 169, `.59` x, `.71` 172, `.72` x, `.74` 195, `.79` x) nemají skok ani jinou změnu.
  - Jediný drobný vzor: slova svého řádku sdílejí nejlepší otočení trochu víc než slova přeházená. Slova s jedním čtením (mid, `12|34`) jsou 42 proti 38 až 41, součet bitů f58r mid 1 490,6 proti 1 490,7 až 1 503,0. Je to o 0,2 až 0,4 bitu na řádek a vysvětluje to podobnost slov v řádku, ne otočení.
- **H1: jeden kus nese písmeno, rám je pravopis** (`frame_h1_run.txt`, `stream_*_run.txt`).
  - (a) Jednoznačný kus s obsahem má jen 215 z 1 084 / 290 z 1 066 / 260 z 683 přečtených slov jeho čtyř stránek. Většina slov nemá žádný (mid 626) nebo jich má víc (mid 173).
  - Rám má 4,59 / 6,34 / 4,88 bitu a kus ho vysvětlí jen o něco víc než kus rozdaný: H(rám | kus) 1,82 proti 1,92 až 2,24 (mid), 3,03 proti 3,33 až 3,56 (head), 2,18 proti 2,47 až 2,75 (tail). Konec předchozího slova a poloha v řádku jsou v rozsahu rozdaných nebo těsně pod ním.
  - Rám tedy z okolí daný není: slovo nese víc než jedno písmeno, nebo rám určuje něco, co tu není (stav).
  - Ukázka: `or` (r3 `tchor`) má rámy `_` 10, `che_` 4, `_aiin` 4, `sh_` 3, `dal_` 3.
  - (b) Proud má 215 / 290 / 260 písmen. Druhy, entropie a sousedi stejní jsou v rozsahu rozdaného kola. U head je 122 z 290 `s`, a to jsou všechno `dy` z `dydas`.
  - Baterie na rukopisu: C z 0,8 / −2,5 / −0,2, A nejlepší jazyk z 1,1 / 2,0 / 0,7, E pokrytí z 0,3 / 0,4 / −4,6. Zasazený text stejného tvaru (písmeno = kus jednoho místa v náhodném rámu rukopisu) se čte zpět z 0,87 / 0,91 / 0,93 a baterie ho čte: A z 4,6 / 6,1 / 5,3, C z 6,8 / 4,1 / 3,5.
  - Ukázka `f66r.54` až `.56`: mid `d v s | x |`, head `r k s | s s |`, tail `l r s t | 169v x | 172 170`.
- **Co stojí na pisateli `clean`** (přídavek subagentky, ne jeho):
  - kontrola nástroje v A a B (že čtenář s pravým nastavením čte a test sloupce vazbu najde);
  - kontrola H2;
  - verdikty o rukopisu na něm nestojí.

  Zasazený text H1 je jiný: písmeno = kus jednoho místa, rám náhodný.

**Hypotézy z anomálií** (nepostavené):
- Nejednoznačné jsou krátké kusy rámu, jednoznačné delší kusy s vysokým znakem a `ee`. Slovo tedy možná nese písmeno ve skupině vysokého znaku a čtenář potřebuje vědět jen to, který prstenec ji dává. Test: čtenář, který bere jen kusy obsahující `k` / `t` / `p` / `f`.
- Nastavení, které čtení zjednoznační, musí oddělit místa kusu na JEDNOM disku: číslo výskytu nebo směr čtení, ne otočení. Test: čtenář, který bere k-tý výskyt kusu po směru od zobáčku řádku.
- `dy` pod `s` (hlava `dydas` nad `s` q4) je u čtenáře head 42 % proudu. Koncovka `-dy` je možná značka konce slova, ne písmeno.

**Osy, které rozhodla subagentka (ne on):**
- prstence 1, 3, 4 (řada ven), mód `wheel`, kus = libovolný souvislý úsek položky;
- tři čtenáři: mid (střed kusu), head (hlava položky, kotva poslední znak), tail (konec položky, kotva první znak);
- znak řady pod kotvou = místo s nejbližším středem;
- rozklad na nejméně kusů;
- neškodná nejednoznačnost = stejný znak řady (místo mod 17);
- nastavení je přípustné, když řádek neztratí slovo;
- otočení po 68 zastávkách (střed místa 0 na střed místa k), rozvržení `12|34`, `12|3|4`, `1|2|34`;
- jednoznačný kus s obsahem = týž jediný kus jednoho místa ve všech rozkladech;
- baterie: oddíl = stránka, slovo = řádek proudu, nula `dealt`;
- pisatel `clean`;
- zasazený text H1 s rámem tahaným náhodně z rukopisu.

**Meze:**
- Kolo bez otočení v A až C; otočení jen jako jediné nastavení řádku.
- Rozklad na nejméně kusů (`--all` je napsané, ale nepuštěné).
- Lavice s vysokým znakem je mimo kolo (18 slov f66r).
- `quarters_run.txt` a `frame_run.txt` (čtvrtiny jednomístných kusů proti rozdanému kolu; poloha a délka jednoznačných kusů ve slově) jsou z jednorázových výpočtů nad funkcemi `reader_table.py`, ne z podpříkazu.
- Losů je 10 až 100.
- Proud pro baterii je krátký (215 až 290 písmen). Kontrola na stejné délce ale prošla.

**Soubory:**
- `control_run.txt`, `table_run.txt`, `settings_run.txt`, `read_run.txt`, `f66r_reader_table.tsv`: A až D (TSV: čtenář, řádek, slovo, rozklad, kus, počet míst, místa `r<prstenec>:<položka>@<znak> q<čtvrtina>`, znaky řady);
- `quarters_run.txt`, `frame_run.txt`: čtvrtiny a poloha jednoznačných kusů;
- `turns_lines_*_run.txt` (f66r po řádcích), `turns_pages_*_run.txt` (jeho stránky), `turns_control_*_run.txt`: H2;
- `frame_h1_run.txt`, `stream_<čtenář>_run.txt`: H1.

**Příkazy** (z `data/`, jedno vlákno: `OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1`):

```
PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../workbench/b0/2026-11-24_ctenar/reader_table.py control > results/2026-11-24_reader_table/control_run.txt
PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../workbench/b0/2026-11-24_ctenar/reader_table.py table > results/2026-11-24_reader_table/table_run.txt
PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../workbench/b0/2026-11-24_ctenar/reader_table.py settings > results/2026-11-24_reader_table/settings_run.txt
PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../workbench/b0/2026-11-24_ctenar/reader_table.py read > results/2026-11-24_reader_table/read_run.txt
PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../workbench/b0/2026-11-24_ctenar/reader_turns.py lines --layout "12|34" --seeds 20 > results/2026-11-24_reader_table/turns_lines_12_34_run.txt
PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../workbench/b0/2026-11-24_ctenar/reader_turns.py pages --layout "12|3|4" --seeds 10 > results/2026-11-24_reader_table/turns_pages_12_3_4_run.txt
PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../workbench/b0/2026-11-24_ctenar/reader_turns.py control --layout "12|34" > results/2026-11-24_reader_table/turns_control_12_34_run.txt
PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../workbench/b0/2026-11-24_ctenar/reader_frame.py frame > results/2026-11-24_reader_table/frame_h1_run.txt
PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../workbench/b0/2026-11-24_ctenar/reader_frame.py stream --reader head --seeds 20 --battery > results/2026-11-24_reader_table/stream_head_run.txt
```
