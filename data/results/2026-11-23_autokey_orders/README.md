# 2026-11-23 autokey_orders

```toml
jmeno = "autokey_orders"
datum = 2026-11-23
co = "Autoklíč na otevřené místo před s DANÝM pořadím abecedy na řadě, pod každým lidským pořadím ze seznamu (rodina pro pool; první várka, osm stránek a jeho čtyři stránky, doběhla 24. 11.)"
otazka = "Autoklíč „nastavím disk na poslední písmeno předchozího slova“ s abecedou na řadě v neznámém pořadí se z náhodného startu nenajde; s daným pořadím ano. Přečte se rukopis, když se pořadí vezme z ohraničeného seznamu pořadí, která si člověk se svíčkou pamatuje?"
mira = "Model: písmeno leží na místě řady 0..16 podle pořadí; místo písmene = řádek(symbol) + k × místo písmene před (mod 17), od každého řádku znovu (první symbol řádku na řádku = místo). Tabulka symbol → řádek se učí EM (přesné dopředné a zpětné součty) z náhodných startů, jazyk je bigram jazyka pořadí nad jeho třídami. Nalezeno = nejlepší start aspoň 0,15 bitu na symbol nad nejlepším ze dvou startů téhož hledání na slovech řádku v jiném pořadí; vedle toho odstup od mediánu startů a počet startů v nejlepší hladině. Nalezené jde přes baterii (box.battery, decrypt.measure s nulou words) a ukládá se přečtený text."
nula = "Slova každého řádku v jiném pořadí (řetěz autoklíče přerušený na každém slově), týmž kódem, dva starty."
kontrola = "Zasazený text ve tvaru rukopisu (délky řádků a slov), bez výplně a bez chyb písaře: (i) osm pořadí ze seznamu (ne abeceda popořadě) nalezeno a přečteno; (ii) latina v náhodném pořadí mimo seznam nenalezena žádným členem; (iii) zamíchaná slova zasazených textů nenalezena. Viz níž. tests/analysis/test_autokey_reader.py, test_autokey_orders.py"
skript = "scripts/analysis/slovo/autokey_orders.py nad scripts/analysis/slovo/autokey_reader.py"
commit = "viz git log"
verdikt = "ne na osmi stránkách, slabé ne na jeho čtyřech: z 12 224 členů žádný nad prahem (nejvýš +0,090, práh 0,15, zasazené od +0,48) a žádný nemá dvě hladiny startů; ZL A a B nezařazeno"
vysledek = "191 pořadí, 24 448 členů, 2 775 dílů, ~1 094 jádro-hodin; kontrola: 8 z 8 zasazených pořadí ze seznamu nalezeno (+0,48 až +0,89 nad nulou, 0,97 až 1,00 písmen zpátky), pořadí mimo seznam 0 z 28 členů (do +0,04), zamíchaná slova 0 z 8 (do +0,006); rukopis v poolu: 12 224 členů, nalezeno 0, nejvýš +0,090; zasazené texty dílů nalezeny v 743 ze 788 (osm stránek 274 z 278, čtyři stránky 469 z 510)"
fakta = ["I366"]
soubory = ["autokey_orders_run.txt", "orders_run.txt", "rates_*_run.txt", "check_*_run.txt", "sample_*_run.txt", "probe_run.txt", "probe.json", "probe_zl_a_run.txt", "probe_zl_a.json"]
data_v_gitu = true
vyplneno = "agentka kola, 23. a 24. 11. 2026"
```

**Otázka.** RemoteFox 10. 11. 2026: „co když prostě nastavíš něco (budu říkat zobáček …) na písmeno co chceš zašifrovat“ a „nastavím disk na poslední písmeno předchozího slova, nebo tak něco“; 19. 11.: „pak bruteforce po autoklicich na X ruznych variant“; 23. 11. ~10:00 agentce kola: „zbytek pak udelej“. Sondy agentky kola z 23. 11. (`workbench/b0/2026-11-23_autokey/`): z náhodného startu pořadí abecedy nenajde žádné ze šesti hledání (0 z ~50 startů); s daným pořadím EM tabulku najde. Tady se tedy pořadí nehledá, ale bere ze seznamu a každé se přečte.

**Seznam pořadí** (osy agentky kola, ne jeho; celý výpis s původem každého `orders_run.txt`): 191 pořadí po sloučení těch, která jdou na sebe otočením, zrcadlem nebo krokem řady (ta tabulka s k pohltí, až na první symbol řádku).

| osa | co | pořadí |
|---|---|---|
| a | latina popořadě pod jiným sloučením 23 písmen do 17 tříd (i/j, u/v, c/k/q, x, y, z sloučené nebo vynechané, h vynechané, p k f nebo k b); `a000` = latin17 = abeceda `state_sweep` (I358), kontrolní spoj | 22 |
| b | 26 dalších jazyků baterie, abeceda a až z (korpusy jsou bez diakritiky): třídy latin17, a vlastních 17 nejčastějších písmen, ostatní k sousedovi nebo vynechané | 52 |
| c | 27 jazyků, třídy latin17: samohlásky napřed (souhlásky napřed je totéž pootočené), a podle četnosti v jazyce | 54 |
| d | pět zvláštních míst řady (`v`, 169v, 170, 171, 172 = místa 4, 9, 12, 13, 16 v `box.sources.wheel.row()`): prázdná a latina po dvojicích na 12 psaných místech; nebo posledních pět (o r s t u), nebo prvních pět (a b c d e) tříd latin17 na zvláštních místech; kladeno obchůzkou řady z kteréhokoli místa oběma směry | 46 |
| e | samohlásky na zvláštních místech, 12 souhlásek latin17 na psaných (latin17 má právě 5 samohlásek a 12 souhlásek) | 17 |

Členy: pořadí × k (1 až 16) × řez (`core`, `front`) × text (`eight` osm stránek `state_sweep`, `four` jeho čtyři stránky `sources.read_pages()`, `zl_a` a `zl_b` stránky, kterým ZL dává jazyk A nebo B; všude jeho čtení, kde stránku přečetl) = 24 448 členů.

**Starty.** Kolik startů, aby aspoň jeden dosáhl hladiny pravdy s jistotou 0,95, z podílu úspěšných startů na zasazené latině (`rates_*_run.txt`, menší z řezů core a front): čtyři stránky 7 z 96 (40 startů), osm stránek 13 z 48 (10), ZL A a B 20 z 22 (2; větší text, víc startů dojde). Řez `across` (68 symbolů): 0 z 24 startů na osmi stránkách (pravda −5,28, starty −5,70), proto se nečte.

**Kontrola se zasazeným textem** (osm stránek, `core`, 3 815 symbolů; tvar rukopisu, bez výplně, bez chyb písaře; předpověď zapsaná ve výpisu před čísly; kód člena `judged`, jedno vlákno):

(i) `check_i_*_run.txt`: osm pořadí ze seznamu, každé s jiným k, všechna nalezena.

| pořadí | co | k | nad nulou | startů v hladině | písmen zpátky | baterie |
|---|---|---|---|---|---|---|
| a006 | latin17, `j` vlastní, `h` vynechané | 3 | +0,500 | 6/10 | 0,979 | E 0,65, C z +149; čte „in o c libro con te n t a cui liber dicitur secretum secretorum aristotilis siue liber de regimine princip…“ |
| b001 | italština, vlastních 17 písmen | 5 | +0,696 | 6/10 | 0,993 | latinský řešič nečte (E 0,46), test A okcitánština; ve třídách čte „de esse rema ngaten epre de ignoransia per pigrisia de scrivere ancene voglio fare“ |
| c000 | latin17, samohlásky napřed | 7 | +0,495 | 7/10 | 0,974 | E 0,66 (z +50), čte latinu jako výš |
| c001 | latin17 podle četnosti | 11 | +0,494 | 6/10 | 0,969 | E 0,65, čte latinu |
| d000 | latina po dvojicích, zvláštní místa prázdná | 13 | +0,888 | 9/10 | 1,000 (tříd) | E 0,42 (z +0,9): dvojice řešič nerozplete |
| d001 | latin17, posledních pět na zvláštních místech | 2 | +0,479 | 4/10 | 0,985 | E 0,66, čte latinu |
| d002 | latin17, prvních pět na zvláštních místech | 9 | +0,487 | 5/10 | 0,977 | E 0,66 (z +44), čte latinu |
| e000 | samohlásky na zvláštních místech | 16 | +0,487 | 4/10 | 0,982 | E 0,66, čte latinu |

(ii) `check_ii_*_run.txt`: latina (latin17) zasazená v náhodném pořadí `7 15 5 4 11 10 2 14 12 13 1 3 0 6 9 8 16` (na seznamu není), k = 5; čte ji 13 latinských pořadí ze seznamu při k = 5 a `a000` při každém jiném k (28 členů): odstup +0,020 až +0,039, žádný nalezen, všech 10 startů v jedné hladině.

(iii) `check_iii_run.txt`: zasazené texty z (i) se slovy každého řádku v jiném pořadí, čtené svým pořadím a k: odstup −0,001 až +0,006, nic nenalezeno.

Práh 0,15 tedy stojí mezi šumem (do +0,04 u cizího pořadí, do +0,06 u rukopisu, viz níž) a nálezem (+0,48 a víc).

**Vzorek rukopisu** (`sample_a000_eight_core_run.txt`, latin17 popořadě = spoj na I358, osm stránek, `core`, k 1 až 16): nejlepší start −3,99 až −4,02 bitu na symbol, nula −4,04 až −4,06, odstup +0,036 až +0,061 (práh 0,15), všech 10 startů v jedné hladině u každého k; nic nenalezeno, baterie neběžela. Totéž při k = 5 na ostatních textech (`sample_a000_k5_texts_run.txt`): čtyři stránky +0,030 (35 ze 40 startů v jedné hladině), ZL A +0,023, ZL B +0,050. Rukopis stojí v tomhle modelu o ~0,9 bitu na symbol výš než zasazená latina (−4,0 proti −4,9): je pravidelnější, než by byl autoklíč nad latinou, a dvě hladiny, které má zasazený text, na něm nejsou.

**Rukopis v poolu** (`autokey_orders_run.txt`; první várka, díly 0 až 787 = osm stránek a jeho čtyři stránky, 12 224 členů, ~330 jádro-hodin, doběhla 24. 11. 2026): nalezeno 0. Žádný člen nestojí 0,15 bitu na symbol nad svou nulou a žádný nemá odstup nejlepšího startu od ostatních nad 0,15 (dvě hladiny, které má každý nalezený zasazený text).

| osa | osm stránek: medián, nejvýš | čtyři stránky: medián, nejvýš |
|---|---|---|
| a | +0,044, +0,070 | +0,036, +0,073 |
| b | +0,050, +0,076 | +0,038, +0,072 |
| c | +0,049, +0,088 | +0,037, +0,081 |
| d | +0,045, +0,090 | +0,037, +0,083 |
| e | +0,042, +0,065 | +0,033, +0,059 |

Nejvýš `d021 k7 front eight` +0,090. Celý vršek seznamu je řez `front` (začátek slova) a skoro celý osa d (latina po dvojicích, 12 tříd): je to tatáž stopa švu jako u vzorku, na menší abecedě o něco vyšší, ne čtení (čtení agentky kola; baterie neběžela nikde, protože práh nikdo nepřekročil).

Zasazený text prvního člena každého dílu: nalezen v 743 ze 788 dílů. Osm stránek 274 z 278 (nenalezené `d028 k13 core`, `b037 k5 front`, `d017 k15 front`, `e015 k15 front`). Čtyři stránky 469 z 510; nenalezené po osách: a 4 z 59, b 5 ze 139, c 3 ze 144, d 17 ze 122, e 12 ze 46. Na čtyřech stránkách je tedy „ne“ slabší, u os d a e znatelně: 40 startů tam pravdu mine v každém sedmém až čtvrtém případě, ne v každém dvacátém, jak se čekalo z podílu startů na latin17.

ZL A a B (díly 788 až 2774, ~760 jádro-hodin) nezařazeno: osm stránek má kontrolu 274 z 278 a nic, vzorek na ZL A a B při k = 5 dal +0,023 a +0,050, a model s jednou tabulkou na celý text na větším textu z víc konfigurací kola nemá důvod vyjít líp.

**Zkouška cesty úlohy** (`run` s checkpointem, jedno vlákno): díl 0 (`probe_run.txt`, `probe.json`, dva členy, osm stránek): první člen +0,061, nenalezen; jeho zasazený text +0,493 nad nulou, 0,973 písmen zpátky, baterie (díl 0 je každý 25.) E 0,66 (z +92), čte „in hoc libro contenta cui liber dicitur secretum secretorum aristotilis siue liber de regimine principum regum et dominorum“; první člen se vším 490 s, druhý 59 s. Díl 788 (`probe_zl_a_run.txt`, `probe_zl_a.json`, první díl ZL A): člen +0,020, jeho zasazený text +0,523, 0,988 zpátky, baterie neběží; 248 s oba. Verze `probe.json` je těsně před opravou, kvůli které baterie běžela na každém zasazeném textu (díl 0 to nemění).

**Cena** (`orders_run.txt`, časy člena na jednom jádře x86 z `sample_*_run.txt` a kontrol: osm stránek ~65 s, čtyři ~115 s, ZL A ~160 s, ZL B ~220 s; baterie ~7 min; díl ~25 min a navíc zasazený text prvního člena, každý 25. díl s baterií na něm): job soubor `data/autokey_orders_jobs.txt`, 2 775 řádků, celkem ~1 094 jádro-hodin. Po textech (řádky job souboru v tomhle pořadí): osm stránek 278 dílů, ~117 jádro-hodin (řádky 0 až 277); čtyři stránky 510 dílů, ~214 (278 až 787); ZL A 764 dílů, ~309 (788 až 1551); ZL B 1 223 dílů, ~454 (1552 až 2774). Numpy bez `OMP_NUM_THREADS=1` bere ~1,5 jádra.

**Meze.**
- Jedna tabulka na celý text; stránka jako úsek s vlastní tabulkou (konfigurace kola po stránkách) není postavená: jen osm kotev, na úsek stránky by tabulka neměla z čeho se učit.
- Klíčové slovo před abecedou není postavené: žádný malý ohraničený seznam slov.
- Osy d a e jen v latině; osa c jen ve třídách latin17.
- Řešič a slovník baterie jsou latinské: u jiných jazyků a u 12 tříd po dvojicích (d) rozhoduje odstup od nuly a text čtený v písmenech tříd, ne baterie (zasazená italština: čte „de esse rema ngaten epre de ignoransia per pigrisia de scrivere“, latinský řešič nesmysl; zasazené dvojice: třídy zpátky 1,000, baterie E 0,42, z +0,9).
- Baterie běží na prvních 4 000 místech čtení (na osmi stránkách ~7 minut, na celém ZL B by to byla skoro hodina).
- Model rekurze začíná každý řádek znovu (místo před = 0); pořadí, která se liší posunem, se tím liší na prvním symbolu řádku.
