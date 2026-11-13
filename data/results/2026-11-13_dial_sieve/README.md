# 2026-11-13 dial_sieve

```toml
jmeno = "dial_sieve"
datum = 2026-11-13
co = "Dva otočné disky nastavené písmeny na kole 12|3|4 (RemoteFox 10. 11.: zobáček se nastaví na písmeno, další značky a otočení dalších disků říkají, co se z kterého slova uřízne): každý disk má značku, která se staví na znak písmene v jedné čtvrtině řady, disky se střídají, po písmenu se opíše jeden kus pod jedním nožem. Programy, které napíšou začátek ř. 5 f66r, a co tytéž programy píšou jinde."
otazka = "Které programy toho tvaru napíšou `qokeeody qokeody qokeody qokar` za sebou, a drží totéž o řádek níž a na dalších stránkách?"
mira = "Slovo je napsané, když jeho znaky jsou kusy nějaké řady písmen z polohy, na které skončilo slovo před ním (volná na začátku řádku a po nenapsaném slově). Bez klíče a bez jazyka: nutná podmínka bez výplně. Slovo s lavicí s vysokým znakem se počítá zvlášť a uvolní polohu. Značka leží kdekoli na znaku písmene (`--on sign`) nebo na jeho středu (`--on middle`)."
nula = "Žádná: je to výčet toho, co tvar napíše. Počet přes stránky bez rozdaného kola nebo rozdaných řádků neříká, jestli je to víc než náhoda."
kontrola = "tests/box/wheel/test_dialing.py (tabulka proti kolu otočenému rukou; `qok` z `qokar` se zobáčkem r3 na `d` q4; `eeody` se značkou 171' r4 na `o`, `eody` na sousedním `172`), tests/analysis/test_dial_sieve.py."
skript = "scripts/analysis/kolo/dial_sieve.py (line, read, list, run, jobs, summary); scripts/box/wheel/dialing.py"
commit = "viz git log"
verdikt = "ukázka zápisu ř. 5 ano; jako pravidlo o řádek níž ne (jeden nůž na disk); várka přes všechny postupy běží v poolu"
vysledek = "Z 67 174 400 programů tvaru napíše první čtyři slova ř. 5 za sebou 284 se značkou na středu znaku a 28 702 se značkou kdekoli na znaku (17 321 postupů bez ohledu na čtvrtiny; 10 040 programů napíše celý řádek). Program se dvěma kusy (`qok` nožem r3 na r1, druhý kus pevným zobáčkem r1 na r4) napíše `qokeeody qokeody qokeody`, `qokar` ne, a na čtyřech stránkách 206 z 1 082 slov bez lavice (0,19). Programy po jednom znaku napíšou až 0,76 slov, ale čtenář u nich písmeno rozezná na méně než polovině poloh."
fakta = []
soubory = ["dial_sieve_line_f66r54_run.txt", "dial_sieve_line_f66r54_sign_run.txt", "dial_sieve_list_run.txt", "dial_sieve_read_line5_program_run.txt", "dial_sieve_read_one_sign_program_run.txt", "probe_run.txt"]
data_v_gitu = true
vyplneno = "ručně (agentka kola, 13. 11. 2026)"
```

**Proč.** RemoteFox 13. 11. odsouhlasil návrh agentky kola („souhlasim s navrhem“): písmeno postaví značku svého disku na svůj znak řady, druhý disk zůstane, kde ho nechalo písmeno předtím, a opíše se kus, který značka jednoho disku uřízne na prstenci druhého (nebo pevná značka na prstenci otočného disku). Metoda je jeho z 8. 11.: hypotéza z jednoho místa, beze změny o řádek níž.

**Tvar.** Kolo `12|3|4`: prstence 1 a 2 stojí, 3 a 4 se točí každý sám. Značka nastavení je zvláštní znak prstence (r3: `x`, `v` z `vo`, `172`, `v`; r4: `v`, `170`, `x`, `171'`, `x`). Po písmenu disku se opíše část: nůž, který má ten disk na jedné straně, druh kusu (celá položka, znak pod značkou, kus před nebo za značkou se znakem pod ní, bez něj, nebo kam ho je víc). 320 nastavení × 2 pořadí disků × 320 × 328 částí = 67 174 400 programů.

**Stopa z ř. 5** (přímý výpočet, test). Pod pevným zobáčkem `v` r1:0 leží na prstenci 4 `oteeody`. Se značkou `171'` (r4:17) kdekoli na `o` třetí čtvrtiny řady leží zobáček na `t` a za ním zbude `eeody`; se značkou na sousedním `172` druhé čtvrtiny přejde zobáček konec `t` a obě `e`: `eeody`, `eody`, `ody`. Se zobáčkem `v` r4:1 jako značkou: `eeody` na `t` první čtvrtiny, `eody` na sousedním `169v`, `ar` na `v` nebo `x` druhé čtvrtiny. Znaky prstence 4 jsou široké 1,2 až 2,5° a značka sedí na znaku řady do asi 1° od středu, proto je přesný střed ostřejší než ruka i sken a výchozí je značka kdekoli na znaku.

**Program z ř. 5 o řádek níž** (`dial_sieve_read_line5_program_run.txt`, klíč `92.3.19.86`). Prstenec 3 se staví zobáčkem `vo` na znak čtvrté čtvrtiny a opisuje se kus prstence 1 před ním bez znaku pod ním; prstenec 4 se staví zobáčkem `v` na znak první čtvrtiny a opisuje se kus pod `v` r1:0 za ním bez znaku pod ním.

| disk | znak řady → kus |
|---|---|
| prstenec 3 | `l` → `q`, `d` → `qo` / `qok`, `r` → `qoka`, `v` → `o` / `ok`, `x` → `oka`, `k` → `o` / `ok` / `oka`, `169v` → `sh` / `shk`, `t` → `shk` / `shke` / `shkea`, `s` → `d` / `dy`, `170` → `dyd` / `dyda`, `e` → `sh` / `she`, `172` → `s`, `o` → `dara`; `m`, `p`, `171`, `y` nic |
| prstenec 4 | `t` → `eeody` / `teeody`, `169v` → `dy` / `eody` / `ody`, `171` → `eky` / `ky`, `172` → `al` / `dal`, `f` a `170` → `y`; ostatních 11 znaků nic |

Na f66r napíše `qokeeody qokeody qokeody` (ř. 5), `okal`, `qokal`, `okeody`, `qokeody`, `qokaldy`, `qoky`, `oky`, `shky`, `shdy`, `shedy`, `dyky`, `dal`, `dalshedy`. Nenapíše `qokar` (kus `ar` leží až ve druhé čtvrtině), `daiin`, nic s `ch`, `ol`, `okedy`, `chedy`, `dar`. Přes čtyři stránky s čtvrtinami volnými po řádku 206 z 1 082 slov bez lavice v řadě, nejdelší řada 3 slova, začátek řádku (3 slova) u 1 ze 134; se značkami na středech jde písmeno napsat na polovině poloh.

**Hledání přes celý tvar.** Se značkou na středu (`dial_sieve_line_f66r54_run.txt`, 13,5 min): 284 programů; třicet nejlepších píše jeden znak na písmeno a napíše v řadě nejvýš 447 z 1 082 slov (0,41). Se značkou kdekoli na znaku (`dial_sieve_line_f66r54_sign_run.txt`, 31 min): 28 702 programů, z nich po řádku dál 4 slova 12 827, 6 slov 4 806, 7 slov 1 029, celý řádek 10 040. Nejlepší program po jednom znaku (`dial_sieve_read_one_sign_program_run.txt`, klíč `91.4.9.65`) napíše s tolerancí 0,76 slov stránek, ale písmeno čtenář rozezná jen na 0,45 poloh; nepíše `ch`, `aiin`, `p`.

**Várka pro pool.** `scripts/dial_sieve_anchor.json`: 17 321 postupů (značky, pořadí disků, části; čtvrtiny volné), jejichž některý program napíše první čtyři slova ř. 5. `dial_sieve.py run` spočítá každý přes čtyři stránky: po řádku nejlepší čtvrtiny, slova v řadě, začátky řádků, a kapacitu (se značkami na středech: na kolika polohách písmeno něco napíše a na kolika ho čtenář rozezná). Ověřovací běh `probe_run.txt`: 6 postupů 185 s, 114 MB. Job soubor `data/dial_sieve_jobs.txt`, 600 dílů.

**Meze.** Slov s lavicí je na čtyřech stránkách 53 z 1 135. Slovo začíná vždy týmž diskem a každý disk má jeden nůž: to jsou volby agentky, ne jeho slova. Značka kdekoli na znaku nechává v buňce tabulky víc kusů, takže čtení tam není jednoznačné; je to širší strana nutné podmínky. Kotva je jeden řádek; postup, který ř. 5 nenapíše, ve várce není.
