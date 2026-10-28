# Co dál

Otevřené úkoly v hustém tvaru; plné znění (varianty, návody, zdůvodnění) je v [archivu](docs/archiv/TODO_2026-10-13.md). „T n“ = n-tá odrážka oddílu [Teď](docs/archiv/TODO_2026-10-13.md#ted) v archivu, „N n“ = číslovaný bod za ní; oddíly 1 až 9 mají v archivu stejné nadpisy (např. [4](docs/archiv/TODO_2026-10-13.md#4-zachytne-body-zvenku)). Úklid 17. 10. (hotové body, dlouhá těla): [archiv](docs/archiv/TODO_2026-10-17.md). Hotové pokusy `EXPERIMENTY.md`, změny `ZMENY.md`, hypotézy `HYPOTEZY.md`. Teorie o šifře a kole s tím, kdo je řekl, jestli se zkoušely pořádně a s jakým verdiktem: [rejstřík teorií](docs/teorie/README.md) (data v [`teorie.toml`](docs/teorie/teorie.toml)).

Každá otevřená položka nese datum posledního pohledu a stav: běží / čeká na X / nikdo na tom nedělá. Priority: P0 vede k přečtení, P1 zúží hledání, P2 kód a pořádek.

## Kde to stojí

Kolo na f57v je šifrovací pomůcka, text nese obsah, slova na sebe nenavazují (axiomy RemoteFox). Stroj ([šifra](remotefox/remotefox_sifra_zjisteni.md)): kolo nastavené pro stránku, uvnitř řádku pomalý stav a jemné počítadlo, šev; slovo = rám (začátek, koncovka) + jádro (vysoký znak, běh `e`). Kolo jako tabulka, ze které písař opisuje kusy, data nepodporují (I140, I182, I188, I197); jde se po RemoteFoxově postupu: geometrické hledání se čtením zpět ([rodina](docs/rodiny/geometricke_hledani.md); vlna 1 a popisky nepřečteny, slabé; vlna 2 běží) a interpret kola v C ([rodina](docs/rodiny/wheel_vm.md)). Tvrdá pravidla programu od 26. 10.: P-A program projde jiným prstencem, P-B žádné „najdi tentýž znak na prstenci“, P-C každé `q` jen z `qokar`. Souhrn [KARTA.md](KARTA.md), abeceda [remotefox_abeceda.md](remotefox/remotefox_abeceda.md).

## Teď

### Od RemoteFoxe (co zadal; pohled 27. 10.)

Pravidlo jeho [stránky teorie](remotefox/remotefox_teorie.md#jak-se-to-ma-vyzkouset): teorie `postup_kolo_2026_10_26` je vyloučená až po všech hodnotách všech os s prošlou kontrolou, když nic nepřečte nad maximum tří nul; „ne“ u osy jen z testu, který postup vidí (čtení zpět, nula přeházené kolo se svázaným klíčem).

- **P0 · Vlna 2 geometrického hledání na f66r** (jeho postup; `geo_readback2`, [rodina](docs/rodiny/geometricke_hledani.md)). Hotovo: fáze A (síla po třídách 2a, podlaha Timma po strojích, síto σ_e / σ_i), B (P-C jako pravděpodobnost nula ve skóre: nan, nevyhodnotitelná), B2 (kotva: `q` = skok na `qokar`, 2aq 307 152 strojů; kontrola 5 z 5 pod registrací 5ad18b1c) a C2: f66r **slabé**, nepřečteno ([I238](docs/EXPERIMENTY.md#geometricke-hledani-se-ctenim-zpet-vlna-2-na-f66r-faze-b-b2-c2-i238); excess −665, nad podlahou −715). Zbývá: síla pod kotvou (dnes jen fáze A bez kotvy, „ne“ pro 105 z 540 tříd smí stát jen jako „ne pod sílou fáze A“); pravítko jako samostatný písař (vlna 3, řádek níž); prostor 2b bez verdiktu (P-C ho vylučuje). · 27. 10.: C2 hotová, zbytek nikdo nedělá.
- **Vlna 3 · Pravítko jako samostatný písař** (`geo_readback2`): zapisovač pravítka píše jen první čáru (`Wheel.write_cell` bere `psis[0]` = čára niti), plant psaný pravítkem je po znacích plant psaný nití; ve vlně 3 ať písař pravítka losuje stranu čáry po písmenu. Síla pravítka z fáze A (řádek tvar × kus ve výpisu síly; tvar se losuje po plantu, není to třída) je proto spodní odhad (konzervativní); floor B2 bere kontrolu „batch až na jednotku, thread za ruler“ (beak je jiný písař, ten se nezaměňuje) (`data/geo_readback2b2_floor2_run.txt`).
- **P0 · Lavice: co v postupu vyrobí vysoký znak v lavici** (26. 10.: „tohle prostě potřebujeme ověřit … má jít do todo a na testování“; „první písmeno, co opisuju najednou z kruhu 2/4, dám do lavice, abych to zdůraznil“). Hotovo: T1 (pravopis padá, `ch` proti `ee` po stránkách je kresba pod kanonem), T1b nerozlišitelné (I216), T2 slabé, skok kolem lavice není (I217), T3 a T4 ✔ (I215: lavice = tvar běhu `e` za vysokým znakem; `sh` je táž lavice), lavice proti rozepsanému `e` slabě po stránkách (I218), předponu volí místo lavicového tahu (I218), lavice jako značka přechodu mezi kruhy ne (I241: na přepnutí prstence nestojí častěji než nula, ani varianta 2/4; kanon `e X e` nerozhodnuto). Otevřené: proč lavice na začátku slova. · 27. 10.: přechod mezi kruhy hotovo (ne, I241); zbývá lavice na začátku slova.
- **P0 · Síto s kotvami `q`** (`q_jen_z_qokar`, 26. 10.: „q je na kole jedno, tak těžko přijde někde jinde“). Hotovo kroky 1 až 3 (`scripts/q_anchor_sieve.py`, `data/q_anchor_sieve_run.txt`): `q` nikdy nenapíše 10 368 z 10 368 strojů vlny 1, 529 920 z 837 072 vlny 2 (63,3 %; celý prostor 2b) a 134 028 z 214 812 programů interpretu (62,4 %); dohromady 674 316 z 1 062 252 (63,5 %). Kinematicky (ukazatel na slovo nezávislý na otevřeném textu) drží `q`-řádky rukou 1 až 3 při kusu s `q`, který sedí na slovo, 35 / 34 / 34 tříd z 625 a 19,5 / 19,4 / 19,5 ze 68 počátků řádku (asi 2 bity na `q`-řádek); kontrola (plant1, plant17, plantW2) prošla. P-C už je ve vlně 2 (fáze B a C) a v interpretu (programy bez `q` mrtvé, maska kotev ve čtení zpět, výchozí vypnutá). Zbývá: síto přepojit na `wheel_vm.writes_q` (dnes stará kopie geometrie) a pustit znovu. · 27. 10.: nikdo na tom nedělá; ve vlně 2 je P-C kotva (skok na `qokar`, I238).
- **P0 · Obrácený test: nastavení kola z počtu `e` a `i` na stránce** (26. 10.: „jak by muselo být kolo nastaveno či používáno, aby se tohle objevovalo“): pro stroje vlny 1 pod rozlišením (I224: opis kusů počet `i` měnit nemůže); ve vlně 2 dává σ_i v pásmu rukopisu jen prostor 2b (805 z 8 520 pisatelů, `e` + `i` + šev 12), který `q` nenapíše; mezi q-pisateli 2aq σ_i v pásmu 0 z 3 564, σ_e 92. Počet `i` ze stavu tedy chybí strojům, které smí psát `q`. · 27. 10.: nikdo na tom nedělá.
- **P0 · Počet `i` a koncovka `n` / `r` jako instrukce** (26. 10.: „počet kroků kola, kdy točíš doprava/doleva, nebo z jakého kola čteš“; „co následuje za i? … musí se měřit per stránku“). Hotovo (`scripts/icount_instruction.py`): koncovka po stránkách slabé, ruce 2+3 spíš jedno nastavení, nerozhodnuto (I239); prstenec dalšího slova v rukou 1 a 2 ne, ruka 3 slabé (I240). Zbývá: směr `n`/`r` (doprava / doleva) s plantem; krok kola o počet `i` statistika nerozliší (žije ve švu, nula ho drží), jen stroj (osa níž).
- **P1 · Kanon: `sh` = lavice s `d`, `s`, `r` nebo `y`, všechny čtyři × tři pořadí jako alternativy** (26. 10.: žádné rozhodnutí ani pořadí; „sh je možná dsry, ne e“): `canon_alphabet.unit_readings` pro `sh` rozšířit z 9 na 12 (přidat `y`), ne zužovat; pak deploy a skill `voynich` kanon bod 1–2. Čekalo na sloučení vlny 1 a popisků (obojí hotovo, I223, I227). · 27. 10.: odblokované, nikdo na tom nedělá; mění čtení strojů, takže ne uprostřed běžící vlny 2. Totéž v `box.sources.CANON` (`sh` jen s|r|d, krabička `y` chybí; `bench_switch` ho přidal ručně, I241).
- **P1 · Kanon: `chckhy` / `chcthy` na skenu** (z I218): když tah `ee`/`sh` končí předponu, je vysoký znak v lavici v 88–96 %. Výřezy pár desítek slov (vzor `label_crops.py`) pro jeho oči: dvě lavice za sebou, nebo jedna lavice s vysokým znakem? Pokud jedna, má kanonické čtení o dvě `e` víc než pergamen a I202 se u těch slov posune. · 27. 10.: nikdo na tom nedělá (výřezy nevznikly).
- **P1 · Počet `e` / `i` po stránkách jako stopa nastavení** (26. 10.: „v nějakých nastaveních leze z ciphertextu víc e … to dává vhled do nastavení a algoritmu“): (a) síto pro stroje: vlna 2 fáze A vypsala, kdo kolísání zopakuje (2a: `e` 471 z 8 424, `i` 0; 2b: `e` 603, `i` 805, obojí 65 z 8 520); (b) f66r: počet `e` / `i` v řádku proti znaku sloupce pod rozlišením, dál jen přes stroj s nastavením ze sloupce (obrácený test výš). · 27. 10.: (a) hotovo jako výpis, (b) čeká na obrácený test.
- **P1 · Růžice jako kotva nastavení** (26. 10.): entropie a blízkost slov růžic k položkám kola (celá položka / spoj dvou sousedních) proti zbytku knihy a přeházenému kolu; natočení řady, při kterém se růžice nejvíc blíží kolu = kandidát nastavení. Vzácné tvary: `shsh` (3×), `ddss` (1×, fRos.14), samostatné `or` po stránkách, slova s `x` / `z` → „glyf jako operace“. Útoky na mapu (I229) a popisky mapy pod vlnou 1 (I227) tohle nezkoušely: byly to záměny bez kroku přes jiný prstenec, nebo stroje vlny 1. · 27. 10.: nikdo na tom nedělá.
- **P1 · Ruka 5 jako druhé svědectví f66r** (26. 10.: „kolo a 66 napsal ten samej člověk“ → kolo f57v jako ruka 5, I228): ruka 5 má 929 slov na f41r, f41v, f48r, f48v, f57r (druhá strana listu s kolem), f66r, f66v. Stroj, který přečte f66r, musí číst i f57r a f66v. Rozšířeno („vem i ty další stránky, kde se vyskytuje x“): všech 17 stránek s `x` (ZL): fRos 9, f57v 7, f66r 5, f46r 3, f55r / f105v / f111r / f115v po 2, f94r, f104r, f105r, f106v, f107r, f108r, f108v, f113v, f114v po 1. Po sondě přeřazení (níž, P1 dvojčata) je víc stránek téže ruky nutnost, ne doplněk. · 27. 10.: nikdo na tom nedělá.
- **P2 · Pořadí v lavici: `kee`, nebo `eke`?** (26. 10.: „ckh může být reálně eek, kee, nebo eke“). Tři podoby `ckhy` / `kchy` / `keey` se po stránkách dělí různě, test ale neodliší jiné slovo od jiné podoby téhož slova (I221, zčásti); `eek` sedí nejhůř (I215). Zbývá `sh` proti `s`+`ee` / `ee`+`s`. · 27. 10.: nikdo na tom nedělá.
- **P1 · Režim F a prostor programů po auditu 25. 10. (I188):** inventář kola pokryje text po jednotkách, programy s pevným výstupem a otočením na stránku nebo slovo jen 0,11 až 0,18 (I140); rukopis by podle I140 měl 82 až 89 % cizích kusů. Rozhodnout s RemoteFoxem: prostor s jednotkou = znak a otočením po písmenu nebo volbou výskytu, nebo F 0,8 až 0,9. Hrubá síla po programech a síto se od 26. 10. nepouštějí; totéž teď platí pro plant interpretu (F 0,1). Celý audit: předávka controllera `audit_2026-10-25.md`. · 27. 10.: čeká na RemoteFoxe.
- **P2 · `q` ze slova sloupce f66r** (RemoteFox 27. 10.: „je to zajímavá hypotéza, moc jí nevěřím, ale dej ji na todo k prověření“; nápad controllera): na kole je `q` jen v `qokar` (prstenec 1, 222,30 až 231,45°), ve sloupci f66r začínají na `q` čtyři slova (`qor`, `qotesy`, `qokal`, `qolsa`; `qokal` se od `qokar` liší posledním znakem). Bere-li se klíč ze sloupce, `q` v textu může jít ze slova sloupce, ne z kola; dnes nic nečte slova sloupce jako zdroj znaků (vlna 2 bere ze sloupce jen znak u řádku). Druhá podoba (controller): slovo sloupce nastaví start kola pro svůj blok. Kde se dívat napřed: f66r ř. 5, první řádek bloku `qor` (RemoteFox 27. 10.: „to, že ciphertext najednou napíše řádku plnou q, je fakt divný“): `q o k ee o d y · q o k e o d y · q o k e o d y · q o k ar · sh e k y · q o k ee o d y · o k e d y · k o d ar y`, kusy z okna prstence 1 kolem `qokar` (místa 34 až 45), `kodary` = přesmyčka `karody` (34); ř. 6 a 7 téhož bloku tak plné `q` nejsou. · 27. 10.: nikdo na tom nedělá.

### Geometrické hledání, interpret a stavba slova (P0, P1)

- **P0 · f66r ř. 5 a paprsek `qokar`** ([celé pozorování](docs/pozorovani/f66r_radek5_qokar.md); RemoteFox 28. 10.: „tohle chce dát celý na todo … abys to na mě mohla vybalit“): řádek `y qokeeody qokeody qokeody qokar sheky qokeeody okedy kodary` celý z výseče 183–269° prstenců 1 a 4 přes hranici čtvrtin 3/4, `sheky` napříč od `qokar`, nápis `ocfhor okear` míří na `qokar`. Gramatika tahů na 8 q-řádcích slabé (z +1,9, síla 0,17), „napříč = nit“ kandidát. Další krok (jeho očekávání): „u jiných řádků to možná nevychází, protože jiný písmeno před řádkem otočí kolo jinak“ → otočení disku podle znaku u řádku. · 28. 10.: čeká.
- **P1 · Střed jako mapa skoků** (výklad controllera z jeho čtení paprsků nápisů, [analýza kola](remotefox/remotefox_analyza_kola.md#cary-ze-stredu-skrz-napisy); RemoteFox 28. 10.: „tak tohle určitě do todo na ověření“): nápis psaný paprskem = pojmenovaný skok, paprsek ukazuje cíl — `ocfhor okear` (4 → 2, jediný s lavicí) → `qokar` (225,5°, osa slova → `okal`, `sheky`), `aralarar` (2 → 4) → `sh` prstenec 1 (57°), `arkaldy` (1 → 3) → `soeos` (327°), `okeely` (3 → 1) → `dkals` / `oty`, `pchchy`. Předpověď: slova na `sh` se chovají jako slova na `q` (kusy z okolí `sh` na 57°, opakování za sebou, po `-y`?); totéž pro `soe…`, `dkal…`. Test proti zamíchanému kolu a stránce. Souvisí: f66r ř. 5 celý z výseče 183–269° přes hranici čtvrtin 3/4 (smyčka 3 ↔ 4 jeho grafu). · 28. 10.: změřeno (`jump_map.py`): `sh` se jako `q` nechová v žádné míře (spouštěč opačný), opakování q-slov se stránkou a švem ~1,2×; skok jako posun stavu text nepotvrzuje, `q` zůstává kotvou výběru kusu.
- **P1 · Osa strojů: vstupní prstenec 2 / 4** (RemoteFox 26. 10.: vstup latinkou na řadě 2 — „4× se opakuje“ — nebo 4; 28. 10.: „nemusí to být latinka na 2, možná je na 4, ale spíš na 2“): v návrhu os (vstup × 2) byl, do `geo_readback2` / `geo_readback3` se nedostal (`Batch` nemá vstupní prstenec, písmeno vždy na řadě prstence 2) → verdikty vln 2 a 3 platí jen pro vstup na 2; vstup na 4 = osa další vlny. · 28. 10.: nikdo na tom nedělá.
- **P1 · Osa strojů: krok kola o počet `i` posledního kusu** (navrhla agentka, ne RemoteFox; z I240: krok žije ve švu, statistika ho nevidí): do vlny 3 / interpretu `wheel_vm`.
- **P1 · Interpret `wheel_vm` na víc losech** (I230 na jednom losu: A 3., B 7., C 4.): `wheel_vm_power` (20 losů × 3 fáze; úspěch = vítěz přečte ≥ 0,3 písmen a ≥ 2× náhoda). Try losu 0: čte 1 ze 3 losů (C), v A a B vyhraje dvojče o osu vedle (`data/wheel_vm_power_try_run.txt`). Losy 1 až 10 doběhly ([výpis](data/wheel_vm_power_run.txt)): vítěz čte v A 6 z 10, v B 3 z 10, v C 6 z 10; slučovač: nerozhodnuto (síla nedeklarovaná). · 27. 10.: čeká na zápis výsledku; losy 11 až 20 se nepouštějí.
- **P1 · Rozlišit dvojčata patra 1 čtením jiného textu.** Sonda přeřazení (c089d1f4, `data/wheel_vm_power_rerank_probe_run.txt`, `…_bound_run.txt`): žádné skóre dekódovaného proudu jedné stránky nenese. Trigram, zisk trigramu nad bigramem ani plochý dekód nevidí ani strop (pravý program při vylosovaném nastavení) proti stránkám náhodných slov; slovník strop vidí (z 3,99), ale dvojče dá nad pravý program (nejhorší −3,30). Mez: f66r nese 525 až 746 písmen, čtení s polovinou písmen špatně nevidí žádné skóre (z nejvýš 2,1). Další krok: dvojčata odliší jen jiný text téhož nastavení (druhá stránka téže ruky, popisky), ≥ 4 stránky na los. Rozdělaný `wheel_vm_power_rerank` (větev `fable`, nesloučený) stojí. · 27. 10.: nikdo na tom nedělá.
- **P1 · Osa zobáčků v interpretu** (I231, I233: statistikou nerozhodnuto). Hotovo (5dcbd5b5): prstenec 1 se točí s ukazatelem pod 1|2|34 jako ve vlně 2, programy bez `q` mrtvé (61 812 živých z 769 824), maska kotev `q`. Chybí osa „zobáček prstence 1 jako ukazatel“ (tři zobáčky 308 / 332 / 195°, ve vlně 2 jen u T234) a tvar „zobáček“ bere u všech prstenců vzorec vlny 1. · 27. 10.: nikdo na tom nedělá.
- **P1 · Hrubá síla s interpretem** (RemoteFox 26. 10.: „kotouče asi první“): nezařazovat, dokud losy `wheel_vm_power` neukážou sílu patra 1 a dvojčata nepůjdou rozlišit. · 27. 10.: čeká na verdikt vlny 2 (ta čeká na opravu nuly P-C) a na rozlišení dvojčat.
- **P1 · Znak řady bez protějšku jako operace** (Fable 26. 10., `bez_find`): `169v 170 171` stojí jen v řadě, nemůžou být písmeno opsané z výstupního prstence; osa interpretu „znak řady bez protějšku = pokyn“. · 27. 10.: nikdo na tom nedělá.
- **P0 · Čtyři rychlé testy z modelu stavu** (Fable, `predavky/model_stavu_tri_urovne_2026-10-26.md`; řeknou, které registry interpretu jsou mrtvé): (1) znaky před řádky (508) proti jednoznakovým slovům, χ²; (2) `k`/`t` proti posunu `e` a `i` po stránkách, stroj I222; (3) šev rozvrstvený podle počtu `e` a `i` předchozího slova, stroj I145; (4) reset po `o`: první slova po `o` a popisky proti ostatním, stroj I219. Lokálně, minuty každý. · 27. 10.: nikdo na tom nedělá.
- **P1 · Varianta „jeden znak z kola“ potřebuje jiný test:** ve vlně 1 jsou glyph stroje mimo maximum (přečtou cokoli ze slovníku stránky), f66r o nich neřekne nic. · 27. 10.: nikdo na tom nedělá.
- **P1 · Druhé svědectví:** stránka téže ruky a sekce; f49v pro pravidlo znak → nastavení. Popisky hotovo (I227). Jiná sekce = nová vlna, ne vyvrácení. Nápisy středu jako osa. · 27. 10.: čeká na kandidáta vlny 2 (bod (a) jde na popisky).
- **Předtest 3 · spoj uvnitř slova = šev mezi slovy** (tabulka přechodů na řezech kusů proti I145): měl vzniknout jako výpis ve vlně 1. · 27. 10.: neověřeno, že vznikl; nikdo na tom nedělá.
- **P1 · Spojené `ch` proti rozepsanému `ee` po stránkách: konfigurace kola, nebo přepisovač ZL?** (z T1 lavice, `bench_shape_page`: z 5,3 / 7,1 / 4,1 nad počet `e`): porovnat ZL s jiným přepisem a s jeho čtením (f66r rozlišuje `(ch)` a `ee`). · 27. 10.: nikdo na tom nedělá.
- **P1 · Proč má ruka 1 slabší šev** (I214: 0,106 proti 0,22 / 0,24): jiné zařízení, nebo menší vzorek? Šev ruky 1 na stejném počtu tokenů po sekcích. · 27. 10.: nikdo na tom nedělá.
- **P2 · Lavice na začátku slova v ruce 1** (0,91 proti 0,28–0,50; I218): konfigurace kola v ruce 1, nebo lavice nese něco jiného? · 27. 10.: nikdo na tom nedělá.
- **P1 · Loupání dál (I226):** týž test bez slov před `ain`, registrovaný předem; `or ain` / `s ain` / `r ain` jako jeden celek rozdělený mezerou (souvisí s jeho samostatným `or`). · 27. 10.: nikdo na tom nedělá.
- **P2 · Substituce po kroku kola** (větev `subst_wheel`, nesloučená): stojí na stroji, který P-A vyškrtává (84 % kusů = znak řady); obecný řešič přepojit na čtení zpět strojů vlny 1 a 2 (třída = místo řady o prstenec vedle pod paprskem). · 27. 10.: nikdo na tom nedělá.

### Z noci 25./26. 10. (pohled 26. 10. 08:30, znovu 27. 10.)

Směr: kolo je pomůcka, ne generátor kusů textu; RemoteFoxovo čtení z 6. 10. „kolo = abeceda nastavení, střed = transpozice ve slově, malá sada pravidel přepisu“ (`remotefox/remotefox_analyza_kola.md` ř. 249, 1713–1717, 1745, 1885–1913) je jediné čtení kola, kterému data neodporují.

- **P0 · Kódová slova s přiřazením jinak než podle délky** (po I206, I207): častý typ → plný rám, rám podle jádra, rám volený jako dvojice; nová osa a pravidlo úspěchu předem. · 27. 10.: nikdo na tom nedělá (od 26. 10. jde hlavní práce přes geometrické hledání).
- **P0 · Atlas: tahy, které nemá** (`scripts/wheel_atlas.py`): rám z dvojice značek s jádrem odjinud, počet `e` jako parametr s místem, „pod čím po otočení“ (dva disky), směr zobáčků. Rozklad sám je k postupu slepý. · 27. 10.: nikdo na tom nedělá (dva disky a zobáčky zkouší vlna 2 jinou cestou).
- **P0 · Reverse constraint nad atlasem**: neznámá = pravidlo z malé gramatiky tahů, stav = místo na kole po slově, slova řádku za sebou jedním pravidlem. · 27. 10.: čeká na tahy výš (šablony ✖, I197).
- **P1 · Přepočítat vazbu slov bez okrajových slov řádku** (I208): I162 a závěry ze starého `word_link` / `word_link_check` na řádcích bez prvního a posledního slova. · 27. 10.: nikdo na tom nedělá.
- **P1 · Síto s podílem cizích kusů do režimu rukopisu** · kontrola neprošla (I205): kept set i podle specifity; `lamac_sito` čte mimo kanon, opravit před dalším během. · 27. 10.: nikdo na tom nedělá; síto se od 26. 10. nepouští.
- **P1 · Vnější kotvy**: roh f66r ve vyšším rozlišení, `u en mue clef` čtené naslepo, paleograf na číslice f49v. · 27. 10.: čeká (lidé zvenku).
- **P1 · Testovací sada bez dockeru**: `test_lamac_native`, `test_key_cap`, `test_lamac_hruba_s3` padají při sběru bez dockeru → skip v `conftest.py`, když `docker` chybí; celá sada se nevejde do 120 s → rychlá a pomalá část (marker); nestabilní `test_wheel_atlas_page_turn.py::test_dealt_keeps_page_sizes_and_the_multiset_of_tokens` (pořadí klíčů ve slovníku). · 27. 10.: nikdo na tom nedělá.
- **P1 · Runner: `make_room` nekontroluje `failed_at` čekající úlohy** (`lamac_queue.py:1203`) → přeskočit úlohu ve `failed_at`, test. · 27. 10.: nikdo na tom nedělá.
- **P2 · Lavice: jedna definice** (`sh` za: 77 % proti 63 % mezi `bench_neighbours` a `bench_shape_page --after`): `bench_shape_page` ať volá `bench_neighbours.occurrences()`, pak přepočítat I215 u `sh`. · 27. 10.: nikdo na tom nedělá.
- **P2 · Složení dvojlistů do `box.sources`** (`$Q $B $F`; dnes čte `bifolio_page_memory` přes `pages.voynich_pages`, rohatka to nevidí). · 27. 10.: nikdo na tom nedělá.
- **P2 · `geo_readback` a `label_readback` na `box.report`** (dashboard u nich ukazuje „no status yet“). · 27. 10.: nikdo na tom nedělá.
- **P2 · Třídová vazba slov** (volitelné, předregistrovat): typy do k = 17 a 9 tříd (Brown), kalibrace na plantu s pevným stavem. Čekalo na A23 a popisky (hotovo). · 27. 10.: nikdo na tom nedělá.
- **P2 · Přepočítat staré výsledky nad f66r s jeho čtením** (ze 42 skriptů `f66r_*` jelo 35 nad ZL): jen ty, na kterých stojí platný závěr; ostatní označit „nad ZL“. · 27. 10.: nikdo na tom nedělá.
- **P2 · Čtení RemoteFoxe jako výchozí zdroj**: hotovo v `box.sources` (výchozí jeho čtení, ZL jen výslovně; rohatka `tests/box` shodí skript, který otevře surový zdroj sám). Zbývá: vrstvy `corpus` na jeho stránkách se všemi alternativami, `lamac_sito` na novou abecedu. · 27. 10.: nikdo na tom nedělá.
- **P2 · Architektura po krabičkách**: hotové `box.sources`, `box.control`, `box.report`, `box.wheel`. Zbývá: řetězení pater, checkpoint, úloha, rejstříky jako data (TODO, FAKTA a VLASTNOSTI z toml s poli kontrola, zdroj textu, model), `try`, který si vyzvedne svůj výsledek sám. · 27. 10.: nikdo na tom nedělá.
- **P2 · Archiv starých skriptů a testů, struktura repa** (vstupy / odvozené / výsledky po pokusech / archiv, README v každém adresáři). · 27. 10.: návrh hotov, nikdo na tom nedělá.
- **P2 · TODO jako data** (`docs/todo/todo.toml`: priorita, stav, kdo, naposledy viděno; `TODO.md` generovaný). · 27. 10.: v návrhu, nikdo na tom nedělá.

### Starší (projde se při převodu na data; pohled 27. 10.: stojí, nikdo na tom nedělá, pokud u položky není jinak)

- **Přeměřit po změně čtení kola** (T3, T4, T16): `saly` jedno slovo (8. 10.), `y` místo `a` ve 4. prstenci, `m` místo `g` v 1., `e` na 16. místě řady, `c` 4. prstence a znaku f66r u řádku 70 (11. 10.), `chety` místo `eeety` ve 3. (12. 10.). Dotčené: I61 až I91 (I37, I74, I76, I85, I87; I88/I89 s 0,5 %, 3,5 %, 3,39 bitu; pokusy 26, 27), osm skriptů mimo `f57v_reading.joined()` (`f57v_mark_pairs.py`, `f57v_marks_seam.py`, `f57v_items.py`, `f57v_device.py`, `f57v_wheel.py`, `wheel_alphabet.py`, `owed_tests.py`, `ring_strips.py`), `scribe_transitions.py`, `images/spojeni/`, a šestnáct řádků tabulek na starém čtení korpusu (`docs/pozorovani/audit_verzi_korpusu.md`) přes pět podob. Výpisy v `data/` jsou staré.
- **Projít přepis znovu** (RemoteFox, 9. 10.): 16 míst kola, kde soubor čte jinak než sken; vše stojí na jednom přepisu ZL3b. Opravy jako vrstva; vlastní čtení ze skenu (kolo, sloupce f49v a f66r, popisky); ZL proti Takahashi (v101) a šev s koncovkami na obou; seznam podezřelých míst ze slov mimo `docs/gramatika/`; `z` a další vzácné znaky na skenu. (T2) Čeká na jeho čtení f58r, f85r1, f85r2 (šablony v `remotefox/cteni/`).
- **Složené znaky** (RemoteFox, 11. a 16. 10.): `ckh`, `cth`, `cph`, `cfh` jsou všechny `e` + vysoký znak + `e`, pořadí otevřené. `sh` nejspíš lavice s vepsaným `d`, `s`, `r` nebo `y` (26. 10., kanon výš). Převod bere všechna čtení jako alternativy (`canon_alphabet.unit_readings`). (T2)
- **Rodina `a`** (P52, `docs/gramatika/rodina_a.md`): jeden znak je rozhodnuto; otevřené: `ain`/`aiin` dva znaky, nebo stav (I220, I225); patří tam běh `e` s koncem `s`, `g`, `b`? (T2)
- **Patka za `o`:** nese `r` (2 185krát) proti `s` (409krát) informaci (slovo před, za, ruka, místo)? `-or`/`-os` na skenu. (T2)
- **Skripty f66r:** `f66r_ring_stretch_of_line.his_lines()` bere znak bez řádku jako další řádek; opravit `f66r_setting_by_sign.py` a `f66r_ring_stretch_of_line.py` před novým během. (T5)
- **Čtení od 4. prstence** (RemoteFox, 11. 10.): jeho `o` a zobáček `v` jako poloha. (T5)
- **Oko RemoteFox na skenu:** f66r: `t`,`o`,195 u řádků 73/74; .65 `ry`/`sy`; `pchchy`; řádek 60 (`air`); 9. znak sloupce (169/170); .58 `okeey`/`okchy`; `cholpchd` .50; háčky `r`/`s` (I79); f49v.38 (`g`/`d`). Kolo: `ar` za 171; `lkeeol`; `oty`+`pchchy`; 3. slovo 3. prstence; „dvojka“ `@192` (f1r.19, f72r3, 4. prstenec 104° až 108°; zatím `r?`); `saii` f67v1.27; f86v6.36/40/42. (T5, T6) · 27. 10.: čeká na RemoteFoxe.
- **Menší pohledy z pokusů 26, 27:** `qo` v kruhu a odstavci téže ruky (f67 až f73, f85/86); smyčka vysokého znaku f72v2.1, f71r.1; `ee` po vysokém znaku po arších; znaky, kterými kniha nepíše, podle míst řady; vnitřní kolo 157° (f66r.50, f86v5.7, f43r.7); řezy 1. a 3. prstence; `daiin otey ofchey`; kruhy f85r2, f86v4; f34v.7, f103r.45, f108v.5, f107v.14; 472 slov s `l` před vysokým znakem; `pydaiin`; f75v, f76r. Pokus 27 bez zápisu ve spisu a řádků FAKTA. (T5)
- **Kolo po hře 8./9. 10.:** roztřídit samostatné znaky podle tvaru; hlouček pod 171; druhá poloha 3. prstence (63,5°); prostředek čtvrtiny jako přepínač `k`/`t`, `p`/`f`; znak před řádkem jako šev (f66r 11/16, f76r 3/7). **`v` na vnějším prstenci** (RemoteFox, 9. 10.): vsuvka, špičatější `v` pod `dairal`, nebo hvězdička (`v r` = „cokoliv `-r`“)? Vyříznout všechna `v`, změřit, předem říct, co by `vs`, `v r` vybíraly. (T6)
- **Kolo psané jako ruka 4** (I88, I89): od I228 je kolo pro testy ruka 5 (jeden písař s f66r); písmo proti rukám 1 a 4 na skenu; překreslit `kolo_druh.png`. (T7)
- **Nálezy o kole 7./8. 10. (I61 až I70, I76, I79, I81, I84, I85, I87) bez kontroly a recenze:** shluk vzácných slov proti jinému kruhu; `vor` f3r; čáry u `d`, čára na začátku z inkoustu; spoj prstenců 1 a 3 na jiných kruzích; rodina `o…od`/`l…ol`; směr čtení; obrázek f66r druhým čtenářem; hypotézy 7 až 9; háčky `r`/`s` 4. prstence; 169/170, 195/172; dvojice značek a skupiny jako kusy slov testem, který vidí stav; `sa l y` jedno slovo, nebo tři (čtení na RemoteFox); recenze `f57v_quarters.py`, `f57v_words.py`, `f57v_ring_order.py`, `f57v_rewrite_rule.py`, `f57v_reading_direction.py`. (T8)
- **Bucket korpus:** čtení (značka, bucket) v `scripts/corpus.py` a testy stavu nad ním; `machines_rerank.py` a `extreme_corpora.py machines` na bucketu; `table_solver.py --form`; práh 60 % pro `al`, `sal`, `sol`, `sor`; kus lepený dozadu; recenze vrstvy; A11 v `mechanismus.md`. (T9)
- **Šev a vazba:** lamač bez začátků slov (F29) nemá recenzi (T10); ruka 1 má nad šev vazbu jen u souseda (F25) (T12); nula se švem má držet i místo v řádku (F23, F24, I35) (T14). **Tabulka se stavem** (I36): stav z celé koncovky, délky, místa v řádku; lamač tabulkové šifry (F27, F29, F30). (T13, T15)

Dál v tomhle pořadí (pohled 27. 10.: stojí, nikdo na tom nedělá):

2. **Znak navíc na začátku řádku** (I34, I48, A35, A23): jen delší kus textu; za kresbou uprostřed řádku totéž; sloupec značek podél kresby, `<->`/`<~>`; oddělit `y`, `d` před `ch`, `sh` od slov na `to-`, `so-`, `ta-`; f49v řádek po řádku. (N2)
3. **Popisky, klíč nad celým slovem** (I28, I29): klíč měnící celé slovo; 20+ lidských párů; recenze `scripts/label_key.py`. (N3)
4. **Tři dluhy:** „koncovka → další jádro“ s nulou držící okraje (A 0,054, B 0,112 místo 0,030, 0,082) a opravit `docs/FAKTA.md`, `mechanismus.md`; perioda po arších (E24, E25) jinak než počítáním slov; vnitřky strojů O, P, W a T1 až T7. (N4)
5. **Konec řádku `-am`** (A30 až A33): záměna, nebo jiná slova? Sousedé, paralely (`docs/gramatika/PARALELY.md`), sken. (N5)
6. **Koncovky měnící strany obliby:** recenze `ending_swap.py`; `aiin`/`ain`; arch H2 ruky 3 (`am` 17 z 34); ruka 2 (6 % v lázních, 22 % jinde). (N6)
7. **Slova psaná jednou** (A36 až A44, P48): „slité“ proti „dlouhé“ (šířka mezer ze skenů, paralely); A40, A41; výklad C. (N7)
8. **Po přepočtu** (`docs/pozorovani/krajni_korpusy.md`): „text beze slov“ bez řetězu řádu 2, P46, pravítko A/B, jazyky (~590), šifra se samosrovnáním do tabulky rozlišujících měr, hesla ve zkratce, šev u šesti jazyků. (N8)
9. **Kola podle f57v** (I32, I33): list jako schéma s obsahem z textu, nebo čtení dávající kolu víc místa; `f`/`p` na 9. místě řady; kam končí ruce; stopa u f49v přeměřit nezávisle. (N9)
10. **List f66r proti kolu** (RemoteFox, 7. 10.): plné rozlišení, sloupec znak po znaku, `dairal`, `saly`, `okees` v knize, uložení f57 a f66 v archu, ruce ze skenu. (N11)

## 1. Korpusy a systém měření

Pohled 27. 10.: stojí, nikdo na tom nedělá.

- **Řez se učí i z f57v:** kus `d` jen z 5 míst kola (9,2 % proti 4,3 %, práh 5 %); rozhodnout, zda bez f57v (I88, I89).
- **Další vrstvy korpusu:** počet čárek, pravopis ruky, začátek podle předchozího konce ([korpusy](docs/system/korpusy.md#co-jeste-neni-vrstva)); desetina slov mimo vzorec po řezu (A18); zadní řez a opakovaný řez.
- **Do sady měr:** „co text žádá po zařízení“, dosah švu na vysoký znak (D18), rozsahy z víc kusů (`data/metrics/machines.jsonl`), rozsah pro „slov známých z B“.
- **Míra návaznosti** pro písma se třemi a více tvary (`scripts/todo_scripts.py order`).

## 2. Řádek a jeho začátek

Pohled 27. 10.: stojí, nikdo na tom nedělá.

- **Písmeno na začátku řádku:** posun koncovek ruky 3; základ proti popiskům; směr střídání po rukách a oddílech (`scripts/setting_marks.py`); kalibrace „vyhýbá se řádku nad sebou“ na jiných textech.

## 3. Stroje a šifry

Pohled 27. 10.: stojí, nikdo na tom nedělá.

- **[Šev](VLASTNOSTI.md#sev-mezi-slovy) za prvním znakem** (D18): srovnávací texty; poslední znak, nebo koncovka; zbytek nad nulou; slovo psané s mezerou.
- **Písmeno na slovo s homofony:** symbol ze tří rysů, výběr podle slova před (`SIFRA.md`); lamač slévání i štěpení písmen (`homophone_solver.py`); lamač přísné záměny na víc textech.
- **Mřížka mimo test periody** (`scripts/grille_test.py`): přední proti přednímu kusu, nad znaky, políčko = kus, velikost po arších.

## 4. Záchytné body zvenku

Pohled 27. 10.: stojí; paleograf a páry od lidí čekají na lidi zvenku.

- **Sloupec f49v a kruh 17 znaků na f57v:** proč místa 1, 4, 9, 12, 15; kde řada začíná vůči postavám; číslice 1 až 5 u sloupce f49v mají tvar jako foliace (RemoteFox 24. 10., okem: pravděpodobně pozdější ruka foliátora, nerozhodnuto; inkoust měřen stejně sytý jako sloupec, `cisla.md`), jistotu dá jen paleograf (`docs/pozorovani/rada_znacek.md`, `skeny_dluhy.md`, `cisla.md`).
- **Herbář v plném rozlišení** (dnes 1 500 bodů v `data/scans/`). **Páry „táž rostlina dvakrát“ od lidí:** 20+ předem. **Popisky ve skutečných rukopisech:** dobové popsané obrázky (v projektu nejsou).
- **„Stav archu“ v literatuře dřív** (Sterneck, Polish a Bowern 2021)? **Tabulka `LINE` ve `scripts/glossary_f66r.py`** podle `data/f66r_sloupce.tsv` (znaky 26, 32).

## 5. Popisky a názvy

Pohled 27. 10.: stojí, nikdo na tom nedělá.

- **Popisky na skenech:** 878 z 1 037 (`data/labels/`), druhý čtenář u nejistých; paralela f76r.17 ↔ f83r.24 (čísla řádků, náhodnost); svislá vzdálenost popisku a řádku (f82v) chce souřadnice řádků.
- **Názvy hrubou silou** s volnějším zápisem, rozetami, farmacií a zodiakem proti [jménům rostlin](EXPERIMENTY.md#utok-pres-jmena-rostlin).

## 6. Obrázky očima

Pohled 27. 10.: stojí, nikdo na tom nedělá.

- **Herbář stránku po stránce, vztah kresby a textu, jaká kniha to je** (dobové herbáře, lázně; obrázky nejsou), **co je divné, herbář ruky 2 proti jejím lázním.** Pozorování, ne závěry.
- **Vyprávěcí hypotézy z obrázků** (RemoteFox, 5. 10.; I30): další kolo s oříznutými snímky, rolemi a měřitelnou předpovědí; růžice, kosmologické kruhy, farmacie.

## 7. Čísla

Pohled 27. 10.: stojí, nikdo na tom nedělá.

- **[Číslovky psané slovy](EXPERIMENTY.md#daji-se-najit-cislovky-psane-slovy):** síla 6 až 13 %; lepší metoda, nebo vzdát.

## 8. Prezentace

Pohled 27. 10.: stojí, nikdo na tom nedělá.

- **Vzhled v prohlížeči** nezkontrolován; **kliknutí na obrázek** vede na `data/`; **původ obrázků** doplnit do `IMAGE_ORIGINS` v `scripts/build_site.py` a sken pro 5 obrázků listů 85, 86.
- **Přepis nad skenem:** řádky má 194 z 227 listů (`scripts/line_boxes.py`); chybí f75r, 6 listů se sloupci, 4 v kruhu, 20 bez odstavců; hledač zahazuje krátká slova (`SHORTEST`, `without_margin`), oprava bez délek lokusů; zkouška konců (`line_box_ends.py`) nevidí vybledlá slova (f58r.9, f104v.11, f105r.36); ověřit na telefonu.
- **Odkaz stroj ↔ výsledky** (`mechanismus.md` ↔ `docs/system/vysledky_stroju.md`). **Znak navíc u prvního slova: 24,1 % (A21) proti 18,4 % (A35)** v `docs/FAKTA.md`: proč.

## 9. Údržba

Pohled 27. 10.: stojí, nikdo na tom nedělá. Hrubá síla po programech, síto a kostra se od 26. 10. nepouštějí (test síly I199, I205; opis kusů kola odporuje I224); jejich položky níž čekají, až se k nim směr vrátí.

- **`ruff`/`black`** nejsou.
- **Mimo axiom, nedělá se, dokud RemoteFox neřekne** ([archiv](docs/archiv/TODO_2026-10-13.md#ted)): úkoly o tom, zda je to šifra či generátor a zda slova navazují: N1 stroj, kde pravidla padají sama; N10 šev proti jazykům; T11 přeházení slov v řádku (F25, F28); N9 (c) kolo jako návod bez obsahu; oddíl 3: stroj lepící kusy, zdroj vzácných tvarů, obliba archu, kontrola s umělým vstupem, lokalita bez obsahu, M10, návod pro písaře.
- **Otisky mechanismu jako soudce** místo 36 měr (I128): kontrola prošla jen s pevným startem řádku, se startem podle odstavce ne; běh nad vzorkem chybí ([síto se stavem](docs/rodiny/sito_stavove.md)).
- **Page Key (I129): jazykový soudce s prošlou kontrolou** (dnes zasazený klíč nenajde: 5,95 bitu proti 3,06 otevřeného textu).
- **Zbylé 4 testy z auditu** ([studie e](docs/studie/e_audit_testu_lamacu.md)); test 2 hotový jako I127.
- **Otočení per řádek na f66r, v2 a dva zbylé řezy** ([studie c](docs/studie/f66r_c_rotace_per_radek.md); v1 řez 2/3 záporný).
- **Rosetta (I129) na řezech 23+12 / 23+34** (`f66r_stateful_wheel.py --cuts … --second-turn T`): řez 2/3 plným během 0 zásahů; druhý řez × 68 nastavení, napřed cena jednoho kusu.
- **Pevná tichá písmena**: kontrola patra 3 s tichou sadou samohlásek prošla (I132); zbývá nápis f66r bez samohlásek (`uen mue clef` → `n m clf`) a sady `top<N>`.
- **Hrubá síla s3b, po prevword:** indikátor + krok skórem s3b (kontrola prošla, I141; úlohy `data/hruba_s3b_indicator_jobs.txt`); kandidát = rank ≥ +0,15 po vyřazení tabulek, pak π-nula, čtení `cap1` i `cap2` a opakování na druhé půlce rukopisu.
- **Práh pro homofony:** plant s homofony při F 0,8 dává +0,145, těsně pod +0,15 (I143); ověřit na víc programech, než se práh pro rodiny s homofony použije.
- **Hrubá síla s3b, pokrytí 0,2 až 0,4:** hlavní běh žíhá jen programy s pokrytím ≥ 0,4, řídká šifra pod ním je slepá skvrna (kontrola k3 měla 0,27); doplněk `--min-cover 0.2 --max-cover 0.4` (stránka: `data/hruba_s3b_page_cov20to40_jobs.txt`).
- **Hrubá síla s3b, nula z jednoho losu je hlučná** (21. 10.): zisk úlohy stojí na jednom losu `regrouped_cells`; kandidáti se ověřují `scripts/hruba_s3b_cells_check.py` přes 20 losů (dosud 0 ze 4 nad +0,15). Skóre s3c (nula z úlomků programu, obsazení přesně, K = 5, překryv > 0,25 = neměřitelné; kontroly 12/12, `data/hruba_s3c_check_run.txt`): z 23 kandidátů s3b 21 neměřitelných, 2 kolem nuly; na rukopisu změří page ~71 %, indikátor k0 44 % / k3 73 %, prevword jen ~1 % programů. Rozhodnout: indikátor a komplement za s3c, a pro prevword jiná nula (π-nula míst testuje pravidlo otočení). Třetí vada: žíhání nuly uvízne, losy jsou dvouvrcholové (frm prevword k1 sh93: 13 losů +0,24, 7 kolem 0) → nejlepší los z K nebo delší žíhání nuly; týká se i s3c.
- **Krok po řadě, k = 13** (po I146: krok +1 ne): skrytá poloha bere ve všech rukou k = 13, ale nuly švu a místa v řádku trhají řádek; změřit k = 13 jen pod nulou, která drží šev i řádek (`scripts/seam_row_step.py`).
- **Síto strojů, model písaře** (po I152): patro 3 vyřadí všechny stroje gramatiky na `q` na začátku slova a podílu hapaxů; do gramatiky přidat `q-` jako začátek slova (od 26. 10.: `q` jen z `qokar`, P-C) a uzavřenější slovník, pak test dosažitelnosti.
- **Prevring** (I153): kontrola prošla 3 ze 4, rukopis neměří (4 z 1 119 programů); čeká na skóre, které rukopis změří.
- **Síto měření 3** (čtenář s jazykem, I185 až I187): řez `l2u3` dojel, `l2u3merge` ukončen 26. 10. večer nedokončený (RemoteFox: vyhodit, co odporuje tomu, co děláme). Zbývá souhrn `l2u3` po rukách bez verdiktu o kole (`sieve_pool.py summary --measure 3`); každého přeživšího ověřit luštěním (`sieve_survivor_read.py`, verze 2).
- **Zbytek osy `l2u` a `l2uo`:** job soubory hotové (`data/sieve_pool_l2u3*_cut_jobs.txt`, `data/sieve_pool_l2uo3*_cut_jobs.txt`), nepouští se.
- **Obrácené síto bez klíče** (24. 10., I178): vazba slov jako skóre kontrolou neprošla. Netestované záchrany: srovnání při stejném pokrytí; token odolný proti jedné chybné buňce. Funguje pokrytí (pravý 1. v 10/16) a `cover_x` → levné předsíto.
- **Doplněk síta l2x: nejdřív vzorek** (23. 10.): pod měřením 2 odhad ~21 dní poolu (I180); po řezu vzorek doplňku (~3 %) a podle přeživších rozhodnout.
- **Sloupec f49v jako nastavení stroje** (RemoteFox 23. 10.: znaky nalevo od řádků mohou být napsané nastavení, nebo číslování; viz Albertiho indexové písmeno): každý řádek f49v dešifrovat se znakem sloupce jako nastavením proti řádkům s přeházenými znaky sloupce. Dnes nejblíž vlna 2 geometrického hledání (klíč ze sloupce f66r); dosavadní „ne“ (I72, I99, I100) je z EVA a jednoduchých modelů kola.
- **Periodický skip jako osa síta** (I172): Rosetta ho od nul neodliší, pilot síta +11,8 % nad šumem jen ze 17 párů; větší pilot, než se osa přidá.
- **Čtení zpět jako tvrdá podmínka síta** (I158): ze 23 zasazených strojů projde 1; ověřit, že nevyřezává správné stroje s homofony.
- **Vazba slovo → slovo jako standard?** (I162, I163, zkušební míra RemoteFoxe 23. 10.): slepá ke klíči, všechno dosavadní `degenerate`; okrajová slova řádku překlápí exces do záporu (I208).
- **Adaptér hrubé síly na programy gramatiky síta**: přeživší síta přeložit na programy lamače hrubé síly.
- **Přeměřit závěry na vadném hodnocení nebo čtení** (RemoteFox 21. 10.): seznam s prioritami `data/remeasure_audit_2026-10-21.md`, pak přepočty podle priority 1.
- **Programy `first1` / `last1` v hrubé síle** (s3, kontrola napřed): písař vezme z položky jen první nebo poslední znak.
- **Otočení po každém písmenu** (teorie RemoteFoxe) jako pravidlo otáčení: kolo otočené po písmenu nepíše stavbu slova (I189); ve vlně 2 je krok po písmenu osa (síla 0,1 až 0,8).
- **Kostra, patro 2, míra v3:** `k2c23copy4wholernearest` ne (I144); souhrn přes zařízení; krok 0 se švem vynechat z verdiktu. Patra 2 a 3 v4 se nepouštějí (opis kusů kola, odporuje I224).
- **Kostra, druhá vlna** (zapsáno 20. 10. na jeho pokyn): podoba A a skupiny 1 až 4 (`data/kostra_p2v2_rest_jobs.txt`), kde něco vystoupí kroky 5 až 16, švy 0,8 a 0,6, `--folds sent`, `q` strip jako parametr, 19 nul místo 5; patro 5 (`kostra_anneal`) po opravě skóre; patro 1 ne jako síto. Nepouští se (I224).
- **Kostra, skupina `word`:** vnitřní kontrola na zasazeném textu nepřečte nic (`kostra_unwind.py` ř. 203, 222, 420, 451), 298 hotových dílů nic nevylučuje; zjistit proč, než se skupina znovu pustí.
- **Otočení řádku podle značky f66r + krok** (go RemoteFox 14. 10.): první jednotka řádku (indikátor) a poslední znak předchozího slova; dnes to nese vlna 2 geometrického hledání (klíč ze sloupce, nastavení na řádek).
