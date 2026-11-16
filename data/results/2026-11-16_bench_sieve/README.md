# 2026-11-16 bench sieve

```toml
jmeno = "bench_sieve"
datum = 2026-11-16
co = "Lavice na začátku slova (I330) jako síto programů písaře: program napíše dopředu text ve tvaru jazyka A a text jde sítem `box.language.bench_seam`. První rodina se stavem přes šev: krátký program o 1 až 3 krocích × operace, která píše lavici × pravidlo, které po napsaném kusu posune zobáček × kde začíná řádek."
otazka = "Napíše některý krátký program se stavem lavici na začátku slova tak jako rukopis: po `-n`, `-r`, `-s` skoro vždy, po `-y`, `-o` zřídka, první slovo řádku nikdy?"
mira = "Profil napsaného textu (podíl začátků s lavicí po `n, r, s`, po `y, o` a první v řádku), síto `passes` s prahy, jak stojí, a vzdálenost profilu od jazyka A (součet rozdílů tří podílů)."
nula = "Tentýž kód s pravidlem `aim:random` (stejně otáčení, vylosované jednou na buňku knihy, slepé k napsanému znaku) a člen bez stavu (`off`)."
kontrola = "Zasazený člen (pravidlo I330 vepsané z konstrukce do tabulky `aim:table`: po kusu na `n`, `r`, `s` zobáček na místo, kde vysoké znaky padnou do lavice, jinak a na začátku řádku na místo, kde ne) projde (1,00 / 0,00 / 0,00) a je první z 559 členů šesti základů; jeho text se slovy stránek zamíchanými neprojde (0 z 20); týž program bez stavu neprojde; nula 0 z 12. Testy `tests/bruteforcers/test_bench_sieve.py`."
skript = "scripts/bruteforcers/short_programs/bench_sieve.py list | control | run | summary | confirm | jobs"
commit = "viz git log"
verdikt = "nerozhodnuto: síto a rodina stojí a kontrola prošla, rodina sama neběžela (3 215 základů, asi 270 jádro-hodin; lokálně 14 základů). Ve vzorku neprošel žádný člen stabilně."
vysledek = "Rodina: 40 800 programů × 4 zobáčky = 163 200 knih, 3 215 různých píše lavici i holý vysoký znak na začátku kusu; 93 členů na základ, 298 995 členů. Lokální vzorek: 14 základů, 1 302 členů, sítem prošly 4 (0,003), všechny s pravidlem „zobáček na znak otevřeného písmene“ a s řádkem od startu stránky; nula 0 z 28, bez stavu 0 ze 14. Při jiném losu (klíč, otevřený text, starty stránek) prošly 2 ze 6, 1 ze 4 a 1 ze 4 losů, zamíchané nikdy (0 z 280). Kandidát agentky kola (míření na poslední napsaný znak + o místo dál + `sign_bench`) ve vzorku neprošel."
fakta = []
soubory = ["control_run.txt", "local_part0000_run.txt", "local_part0311_run.txt", "local_part0000.json", "local_part0311.json", "local_summary_run.txt", "confirm_first_run.txt", "confirm_local_run.txt"]
data_v_gitu = true
vyplneno = "ručně (agentka síta, 16. 11. 2026)"
```

## Proč

RemoteFox 16. 11. 2026: „mno hele mame nejaky ty baterie testu co poznaj jazyk, muzeme se dostat v dohledny dobe do bodu kdy budeme moct zkouset programy co lusti kolo?“ a po plánu agentky kola: „jo, udelej kroky k tomuhle, davam ti volnou ruku proste pracovat dokud se nedostanes k tomu ze muzeme rozjet bruteforce.“ K lavicím 14. 11.: „porad ignoujes cth a dalsi lavice; ty ti neco rikaj. nastaveni, jiny disk nez normalne, dalsi kvadrant, neco takovyho. chce to evalnout a pocitat s tim“; 16. 11.: „lavice imho nejsou jen tak pro srandu … obcas jsou v knize vedle vysokych znaku a ocividne to neco znamena“.

Dnešní I330 je první tvrdé pravidlo se stavem přes šev. Tady je z něj síto, kterým projde program dřív, než jde na baterii jazyka, a první rodina programů se stavem.

> ?? Co je osa agentek, ne RemoteFoxova volba: že lavice na začátku slova je stav po předchozím slově; které pravidlo stav posouvá; která operace lavici píše; kde začíná řádek; prahy síta.

## Co stroje umějí a co bylo potřeba dostavět

- Psaní dopředu se stavem (`wheel_rules.write`, `core.forward`) lavici na začátku slova podle stavu po předchozím slově vydat umí: kniha programu je tabulka poloha zobáčku × písmeno → kus a kus může být lavice `[X]`.
- Lavici píše krok `bench2` (poslední krok programu: kde nit padne do mezery, znak řady pod nití do lavice) a operace `sign_bench` z `instructions.py` (kde nit padne na `v` nebo číslovaný znak). Obě dávají jeden kus na písmeno a polohu. `sign_bench_any` a `bench_row` jsou volba písaře (víc kusů na buňku); psaní dopředu bere vždy první, takže do rodiny nepatří. Přepínač lavice v `vm2/program0.py` je jiný stroj (vrstva 4) a tady použitý není.
- Operace z `instructions.py` šly se stavovými pravidly složit jen zčásti: `wheel_rules.bind` teď přijme knihu operace bez stavu (`book=`). Operace s vlastním stavem (`bench_ring`, `sign_switch`: lavice nebo znak přepne výstupní prstenec) složit nejdou, program pravidel má jediný registr.
- Dostavěno v komponentách: `wheel_rules.bind(book=)`, `wheel_rules.writer` (stroj jednou pro mnoho textů), `Written.turns` (poloha po každém slově), `wheel_rules.eva` (jednotky → slovo v EVA, `[t]` → `cth`); `core.forward` hledá tabulku písmene jednou na řádek, ne na slovo.

## Rodina

Člen = základ | pravidlo | řádek.

- **Základ:** program ze `steps.programs` (jeden pevný kvadrant, výstup položka, znak nebo běh značek), operace lavice (`bench2`, nebo `sign_bench`) a zobáček (čtyři). Zůstaly knihy, které píšou lavici i holý vysoký znak na začátku kusu, jedna na různou knihu: 3 215 ze 163 200.
- **Pravidlo** (93 členů na základ s řádkem): zobáček na právě napsaný znak (8 způsobů), na místo opsaného kusu, na znak právě zašifrovaného písmene (5), každé samo a s krokem o jedno místo dál nebo zpět po slově; samotné otočení po slově o 1, −1 a čtvrtinu; `aim:random` jako nula; `off` bez stavu.
- **Řádek:** stav běží přes celou stránku, nebo se na každém řádku vrací na start stránky.
- Tabulky (autoklíč, `aim:table`) v seznamu nejsou: 68 hodnot na klíč je hledání, ne výčet. Zasazený člen je tabulka psaná rukou.

Kandidát agentky kola (RemoteFox ho neschválil): v řadě stojí za `r` hned `v` a za `s` hned `170`; zobáček na poslední napsaný znak, o místo dál, a číslovaný znak tam dá dalšímu slovu lavici. V rodině je jménem (`turn:word:1,aim:last.*` se `sign_bench`), vedle něj krok −1 a 0.

## Kontrola (`control_run.txt`)

| text | po `n, r, s` | po `y, o` | první v řádku | projde |
|---|---|---|---|---|
| jazyk A | 0,83 (309 z 371) | 0,30 (227 z 750) | 0,02 (5 z 294) | ano |
| zasazený člen | 1,00 (639 z 639) | 0,00 (0 z 1 147) | 0,00 (0 z 633) | ano, první z 559 |
| jeho text, slova stránek zamíchaná | 0,17 | 0,18 | 0,15 | 0 z 20 |
| týž program bez stavu | 0,23 (209 z 906) | 0,37 (66 z 180) | 0,25 (58 z 234) | ne |
| 540 členů se stavem z pěti dalších základů | | | | 0 |
| nula (`aim:random`), 12 členů | | | | 0 |

Zasazený člen: `q1+below+bench2+item`, zobáček rodiny 2; po kusu končícím `n`, `r`, `s` zobáček na místo 55, jinak a na začátku řádku na místo 9. Ukázka řádku: `tchor daiin cth shxchety tchor aiin daiin daiin otal`.

## Lokální vzorek rodiny

14 základů (tři zvlášť, díly 0 a 311 z 624 po šesti a pěti), 1 302 členů. Sítem prošly čtyři členy tří základů:

| člen | po `n, r, s` | po `y, o` | první v řádku | ztracených písmen | jiné losy |
|---|---|---|---|---|---|
| `q1+thread4+item`, `sign_bench`, zobáček 0, `aim:plain.q1`, řádek od startu (totéž `aim:place`) | 0,68 (54 z 79) | 0,23 (44 z 192) | 0,07 (25 z 363) | 0,46 | 2 ze 6 |
| `q2+thread4+next4+find4+run`, `sign_bench`, zobáček 1, `aim:plain.q4`, řádek od startu | 0,62 (63 z 102) | 0,01 (1 ze 70) | 0,00 (0 z 28) | 0,81 | 1 ze 4 |
| `q4+opposite+prev2+thread4+item`, `sign_bench`, zobáček 1, `aim:plain.q3` a o místo zpět, řádek od startu | 0,25 (337 z 1 346) | 0,08 (19 z 232) | 0,03 (8 z 317) | 0,56 | 1 ze 4 |

Zamíchaný text neprošel nikdy (0 z 280), takže to, co prošlo, je šev, ne nastavení stránky. Nula 0 z 28, členy bez stavu 0 ze 14.

## Co to říká

Síto pozná program, který pravidlo píše, a odmítne tentýž program bez stavu i jeho zamíchaný text. Z prvních 1 302 členů prošly čtyři a žádný stabilně: se stejným programem a jiným klíčem většinou neprojdou. Všechny čtyři míří zobáček na znak otevřeného písmene, ne na to, co bylo napsáno.

> ?? Hypotéza agentky síta: síto soudí dvojici program a klíč, ne program sám. U pravidel řízených otevřeným písmenem klíč rozhoduje, která písmena jsou vysoké znaky a po kterých koncích stojí; hrubá síla by proto měla člen, který projde, brát jako kandidáta s tím klíčem a před baterií jazyka ho potvrdit víc losy.

**Meze:**

- Rodina neběžela: 14 z 3 215 základů. „Neprošel“ platí pro vzorek, ne pro rodinu.
- Jeden los na člen. Průchod závisí na losu, jeden běh rodiny tedy podíl prošlých podhodnotí i nadhodnotí; rozhoduje `confirm`.
- Programy ztrácejí 15 až 85 % otevřených písmen (písmeno, které se v poloze nedá napsat, se vynechá). Síto na to nehledí; člen se ztrátou 0,81 není šifra, kterou čtenář přečte, a prošel. Podmínka na ztrátu do síta patří, práh jsem nenastavovala.
- Tvar textu je jazyk A v přepisu ZL; síto potřebuje aspoň 20 začátků v každé skupině.
- Psaní po řádcích dokončí řádek dřív, než začne další; `wheel_rules.write` na celé stránce po každém vynechaném písmenu začíná znovu, takže se v posledním slově řádku může lišit.
- Volba písaře (`bench_row`, `sign_bench_any`, kvadrant `any`), operace se stavem prstence a tabulky v rodině nejsou.

**Soubory:** `control_run.txt` (kontrola), `local_part0000_run.txt`, `local_part0311_run.txt` a jejich `.json` (dva díly), `local_summary_run.txt` (souhrn dílů), `confirm_first_run.txt`, `confirm_local_run.txt` (jiné losy a zamíchání). Job soubor `data/bench_sieve_jobs.txt` (1 072 řádků), seznam základů `scripts/bench_sieve.json`.
