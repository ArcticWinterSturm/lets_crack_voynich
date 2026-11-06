# 2026-11-06 frame_seam_turn

```toml
jmeno = "frame_seam_turn"
datum = 2026-11-06
co = "Rám a šev přes prstence pod otočením disků (položka 3 plánu vlákna kola): značky jednoho prstence ležící radiálně nad začátkem a koncem slova jiného prstence při každém natočení, rozdělení 12|34 a 1|2|34, nuly a kontrola zasazenými rámy a švy."
otazka = "Rámy (I68) a švy (I90) sedí jen uvnitř jednoho prstence. Sjednotí je natočení disku: oblékají a švují značky jednoho prstence slova jiného prstence, když disk stojí v určité poloze?"
mira = "Pro každý pár (slovo prstence 1/3/4, značky jiného prstence) a natočení (68 kliků řady): značka, kterou protne čára středem prvního (posledního) znaku slova (do půl kliku od znaku). Rám = slovo začíná značkou nad začátkem a končí značkou nad koncem. Silný šev = konec značky a první jednotka slova jsou silný šev tabulky I145 (lift ≥ 2, z ≥ 3, ≥ 20 výskytů, kritérium I193). Šev podle I90 (`seam_table.fit`) jen vypsaný. Součet přes páry napříč disky, maximum přes natočení."
nula = "Položky prstenců 1, 3, 4 rozdané mezi místa svého prstence (délky a pořadí mezer drží, řada stojí) a každý prstenec otočený o vlastní náhodný úhel (disky přestanou být pevné), po 200 losech; maximum přes stejná natočení."
kontrola = "Na rozdaném kole zasazeno 4 / 6 / 8 / 12 slov v jedné poloze (rám: první a poslední znak = značky nad nimi; šev: slovo kola, které se značkou tvoří silný šev), 5 základních kol, nuly 100 a 40 losů. Projde, když je zasazená poloha jediná první a nad 95. percentilem obou nul. 12|34: rám od 6 slov, silný šev od 8; 1|2|34: rám od 12, silný šev 12 jen 4 z 5. Šev podle I90 neprojde ani s 12."
skript = "scripts/analysis/kolo/frame_seam_turn.py"
commit = "aef2ddf8"
verdikt = "ne pro 12|34 (efekt ≥ 6 rámů / ≥ 8 silných švů); slabé pro 1|2|34 a pro menší efekt"
vysledek = "Žádné natočení nesjednotí rámy ani švy přes prstence. 12|34: nejlíp 2 rámy (nuly průměr 2,0 / 2,1, p 0,88 / 0,94) a 3 silné švy (nuly 3,9 / 3,9, p 1,0). 1|2|34: nejlíp 5 rámů (nuly 3,9 / 4,2, p 0,15 / 0,22) a 5 silných švů (p 0,99 / 1,0). V nakreslené poloze je přes prstence 0 rámů a 0 silných švů napříč disky; uvnitř prstence drží I68 (2 rámy) a I90 (13 ze 14)."
fakta = ["I286"]
soubory = ["frame_seam_turn_control.txt", "frame_seam_turn_run.txt"]
data_v_gitu = true
```

**Míra.** Každé slovo prstence X má první a poslední znak (znaky jako ve VM: `ch`, `sh`, `169v` jeden znak, `171'` vlastní, `r` ≠ `s`; úhly změřené na skenu). Při natočení d vede čára středem znaku na prstenec Y. Znak, do kterého padne (nebo nejbližší do půl kliku, 2,65°), je značka, když jeho položka je značka nebo číslovaný znak. Rám: slovo začíná značkou nad začátkem a končí značkou nad koncem. Šev podle I90: značka nad začátkem je konec předchozího slova a slovo má začátek, který text po tom konci píše nejčastěji (`seam_table.fit` ≥ 0,5; text rukou 1–3, odstavce, `box.sources` s jeho čtením, kanon). Silný šev: dvojice (konec značky, první jednotka slova) je v tabulce I145 silná (17 švů, `-s` > `aiin` 8,8×, `-o` > `l` 3,3×, `-o` > `k` 3,0×, …). Rozdělení `12|34`: prstence 3 a 4 se točí o a proti 1 a 2, páry napříč disky (1,3), (1,4), (3,1), (3,2), (4,1), (4,2). `1|2|34`: navíc prstenec 2 o b proti 1, 68 × 68 nastavení.

**Proč silný šev.** Šev podle I90 sedí snadno. Po skoro každém konci je nejčastější začátek „nic“ nebo `o`, když je dané další písmeno (výhrada I90: „začátek nic sedí snadno“). Na rozdaném kole proto sedí 20 až 30 slov v každém nastavení a 12 zasazených se v tom ztratí (kontrola 0 z 5 při každé velikosti). Silný šev je vzácný (náhodné maximum 4 v 12|34).

**Kontrola** (`frame_seam_turn_control.txt`, rozdané kolo, poloha losovaná, 5 základů):

| rozdělení, míra | náhodné maximum (průměr / 95 %) | 4 | 6 | 8 | 12 |
|---|---|---|---|---|---|
| 12\|34 rám | 2,0 / 3 | 4 z 5 | 5 z 5 | 5 z 5 | 5 z 5 |
| 12\|34 silný šev | 4,0 / 5 | 1 z 5 | 2 z 5 | 5 z 5 | 5 z 5 |
| 12\|34 šev I90 | 21,2 / 23 | 0 | 0 | 0 | 0 |
| 1\|2\|34 rám | 3,8 / 5 | 1 z 5 | 4 z 5 | 4 z 5 | 5 z 5 |
| 1\|2\|34 silný šev | 6,2 / 7 | 0 | 1 z 5 | 1 z 5 | 4 z 5 |
| 1\|2\|34 šev I90 | 29,9 / 32 | 0 | 0 | 0 | 0 |

**Kolo** (`frame_seam_turn_run.txt`, nuly po 200 losech):

| rozdělení, míra | nejlepší (natočení) | nakreslená poloha | rozdané: průměr [rozsah], p | otočené zvlášť: průměr [rozsah], p |
|---|---|---|---|---|
| 12\|34 rám | 2 (6 natočení) | 0 | 2,00 [1 4], 0,88 | 2,14 [1 4], 0,94 |
| 12\|34 silný šev | 3 (16, 19, 35) | 0 | 3,88 [3 6], 1,00 | 3,87 [3 7], 1,00 |
| 12\|34 šev I90 | 23 z 38 (27) | 11 | 20,99 [18 25], 0,15 | 21,14 [19 25], 0,17 |
| 1\|2\|34 rám | 5 (60, 67) | 0 | 3,92 [3 6], 0,15 | 4,17 [3 5], 0,22 |
| 1\|2\|34 silný šev | 5 (11 nastavení) | 1 | 5,99 [4 9], 0,99 | 5,66 [4 7], 0,99 |
| 1\|2\|34 šev I90 | 28 z 48 | 15 | 30,05 [27 36], 0,98 | 29,50 [27 34], 0,95 |

Pět nejlepších natočení obou rozdělení se slovy, značkami a úhly je ve výpisu (pro pásy). Nejčastěji se opakuje: `okeeod` (prstenec 3) pod `o` … `d` řady druhé čtvrtiny (46,2° a 55,9°) a `otal` pod `o` … `l` řady čtvrté čtvrtiny (306,0° a 313,9°), obojí při natočení prstence 3 o 7 kliků (37°). Pár (3,2) má tam 2 rámy proti průměru 1,0 (p 0,02 pro jeden pár ze šesti, po opravě na počet párů ne). `1|2|34` k tomu přidá `daiir`, `yty`, `sos` na 5 a pořád je pod nulou.

**Co z toho plyne.** Rámy a švy nevznikají tak, že by značky jednoho prstence ležely nad slovy jiného prstence v jedné poloze disku. Rozdíl mezi dvěma rámy uvnitř prstence 3 a ostatními skupinami tedy otočení disku o kliky nevysvětlí, aspoň ne pro 6 rámů a víc (`12|34`). Na pevnou polohu do dalších programů z toho kandidát není.

**Meze:** síla jen pro efekt aspoň 6 rámů nebo 8 silných švů v `12|34` a 12 v `1|2|34`. Menší sjednocení (2–5 párů) test neodliší od náhody. Natočení jen po 68 klicích; mezipolohy kryje jen tolerance půl kliku, krok po stupni (`--grid 360`) neběžel. Značka jen přímo nad prvním a posledním znakem slova, ne skupina značek před slovem po obvodu jako v I68. Šev podle I90 nemá sílu a verdikt k němu není. Čtení `ch` = `ee` v tabulce švu (kód čte postaru, T139). Kontrola běžela nad verzí skriptu před doplněním výpisu (stejná míra, sha `d612220e`).

**Soubory:** `frame_seam_turn_control.txt` (kontrola), `frame_seam_turn_run.txt` (kolo).
