# Systém: jak měříme a jak to běží

Systém má dvě části. **Dešifrování** je hlavní: stroje kola z f57v, postavené z gramatiky lidských operací, čtou rukopis v abecedě kola a hledá se, který z nich ho přečte jako jazyk líp než nula. Běží v poolu jako rodiny úloh a každá rodina má kontrolu se zasazeným textem. **Popis textu** je starší a slouží dál: jedna sada měr přes několik podob korpusu, kterou se srovná cokoli s čímkoli (kus rukopisu, stroj, skutečný jazyk). Z popisu vznikly podmínky síta strojů. Měření má smysl jen jako zúžení hrubé síly; cíl je rukopis přečíst (RemoteFox 19. 10.).

Co lamače měří a co vyšlo, je na stránce [Bruteforcer](bruteforcer.md); tahle stránka říká, jak měříme a jak pool běží. Dohody z 13. 10., podle kterých vznikl první lamač, jsou v [archivu](../archiv/lamac_design_2026-10-15.md).

## Řetěz dešifrování

1. **[Čtení rukopisu podle kanonu](#cteni-rukopisu).** Přepis ZL3b se nikdy nečte jako holá EVA: slovo se skládá z kroků kola a každé slovo nese všechna svá čtení jako alternativy.
2. **[Stroj z gramatiky](#gramatika-stroju).** Program kola (vstup, pohyb nebo úprava kusu, výstup), pravidlo otočení, jednotka otevřeného textu, klíč a písař. Co k mechanismu řekl RemoteFox, je pevné; co doplnil agent nebo kód, je osa hledání, ne pevná volba.
3. **[Rodina v poolu](#rodiny-uloh).** Jedna představa o šifrování a nástroj, který ji projde celou: hrubá síla po programech, síto strojů, kostra kola se stavem, měkký solver. Úlohy jsou kusy do hodiny a běží na strojích poolu ([jak to běží](#jak-bezi-pool)).
4. **[Kontrola se zasazeným textem](#kontrola).** Nástroj musí naslepo najít náš text zašifrovaný známým strojem, ve tvaru rukopisu, s cizími kusy a s lokálními chybami písaře. Dokud kontrola neprojde, „rukopis nečte“ znamená jen „slabé“.
5. **[Soudci čteného textu](#soudci-cteneho-textu).** Trigramy a slovník dobových jazyků, vazba slovo → slovo a rozmanitost slov proti pásmu jazyků téhož tvaru.
6. **Verdikt a zápis.** Zisk rukopisu nad nulou spočítanou týmž kódem, kandidát jako odlehlá hodnota proti celé rodině; výsledek jde do [EXPERIMENTY](../archiv/EXPERIMENTY_do_2026-10-29.md), [FAKTA](../FAKTA.md), [rejstříku teorií](../teorie/README.md) a na stránku rodiny ([rodiny pokusů](rodiny/README.md)).

## Čtení rukopisu

Kanon je [Abeceda](../../remotefox/remotefox_abeceda.md); kód je jedna sdílená knihovna, `scripts/canon_alphabet.py` (`unit_readings`), a `scripts/archive/fingerprints.py` (`readings`, abeceda jednotek). Rukopis se čte ze souboru `data/ZL3b-n.txt`, jak ho čte `scripts/figures/label_pages.py`, ne přes sloučení v korpusu.

- **Jednotky slova:** rodina `a` (`ain`, `aiin`, `air`, `ar`, `al`, `am` …) je jedna jednotka, jak je psána; jiný běh `i` je `i`.
- **Lavice:** `ch` = `e e`; znak vepsaný do lavice (`ckh`, `cth`, `cph`, `cfh`) = `e` + znak + `e` ve všech třech pořadích; `sh` = lavice s `s`, `r` nebo `d` (devět čtení).
- **Ostatní:** holé `c` je `e`, před holým vysokým znakem i načatá lavice s ním (I111); `g` = `m`, holé `h` a `I` = `e`, `j` = `d`, `b` = `i n`, `u` = `an`; číslovaný znak jeden znak.
- **`k` a `t` jsou dvě písmena**, `p` a `f` zvlášť, sloučení jen jako volba (`merge_pf`). **`r` a `s` jsou dvě písmena**, ale přepis je plete; měření, na kterých něco stojí, se uvádějí i s `rs_hook` (holé `r`/`s` jako obě čtení).
- **Alternativy po výskytu:** slovo bere to čtení, které program kola složí (nejméně nepokrytých glyfů, pak nejméně kusů); jedno pevné čtení na celou knihu jen jako výslovně zapsaná dočasná mez.

Kusy, které píše kolo, jdou týmž převodem. Lamač, síto nebo měření, které čte přepis jinak, do poolu nejde.

## Gramatika strojů

Stroj je program kola a pravidlo otočení (`scripts/archive/analysis/sieve_grammar.py`, s osami `scripts/archive/sieve_axes.py`):

| díl | co volí | kolik |
|---|---|---|
| vstup | prstenec 1 až 4 × zrno (položka, jen jednoznakové položky, jednotka uvnitř položky); buňka klíče je znak, ne položka: všechny položky téhož znaku nesou totéž písmeno | 12 |
| pohyb | posun polohy před výstupem: pod, nad, naproti, čtvrtina, proti, další, předchozí, dvojče | 8 |
| úprava | co se z kusu napíše: půlka, první nebo poslední 1 až 3 jednotky, značka, řez před nebo za jednotkou, přepis krajní jednotky položkou o prstenec výš nebo níž | 43 |
| výstup | prstenec 1 až 4 × kde (na paprsku, kus sousedního prstence nad nebo pod položkou, přesně pod obloukem písmene) | 12 a víc |
| otočení | kdy a o kolik: žádné, na stránku, na řádek, po slově, po písmenu, podle poslední jednotky předchozího slova, indikátor řádku; krok k 0 až 16 | |

Program je vstup, 0 až 2 pohyby nebo úpravy a výstup: délky 2, 3 a 4 dávají 144, 7 344 a 374 544 programů. Nad tím stojí osy, které se prochází, ne volí:

- **buňka:** kterou položku znaku písař vezme (kteroukoli, první, nejbližší zobáčku, ve čtvrtině 1);
- **automat čtvrtin:** graf přechodů mezi čtyřmi čtvrtinami středu (nápisy, ruce, pohledy, volný), spouštěný písmenem, slovem nebo řádkem, řídí vstup, výstup nebo obojí;
- **písař:** jednotka otevřeného textu (písmeno, skupina 1 až 3 písmen, slabika, slovo), podíl cizích kusů F 0,14 až 0,5 a kam jdou (uvnitř slova, celé slovo, slovo nesoucí šev), jestli cizí kus posune stav, odkud `q` (jen z kola, před `o` po slově na `-y`, před `o` s `k`, `t`, `p`, `f` za ním), značka nastavení (první znak řádku, první nebo poslední znak slova; stavová, nebo pseudonáhodná);
- **chyby písaře jen lokální:** špatný kus nebo chyba opisu uvnitř kusu, ~4 % písmen; nikdy uklouznuté otočení ani vynechaný krok, které by rozhodily stav pro zbytek řádku (RemoteFox 22. 10.: co rozhodí řádek, písař seškrabe a přepíše);
- **ruka:** každý písař mohl mít své nastavení a svůj postup, podmínky se proto soudí po rukách 1, 2 a 3; ruce 4 a 5 mají na podmínky málo textu a nikdy se neřežou.

Osy teorií (A vstup stavu až L směr obcházení a start) a pravidlo „co řekl RemoteFox vs co doplnil agent“ jsou v [rejstříku teorií](../teorie/README.md).

## Rodiny úloh

Rodina = jedna představa o tom, jak se kolem šifruje, s nástrojem a kontrolou. Rejstřík je `docs/distributed/rodiny/rodiny.toml`: vzor jména úlohy, stránka, stav, a pole `remotefox` (co k mechanismu řekl RemoteFox, s datem) a `agent` (co doplnil agent nebo vynutil kód: osa hledání, ne pevná volba). Přehled poolu bere rodinu podle první shody vzoru; úlohu, kterou žádný vzor nezná, ukáže nahoře. Prefix řádku úlohy (`hruba:`, `sieve_pool:`, `kostra_p2v4:` …) určuje script, který úlohu pustí. Stránky a verdikty jsou v [rodinách pokusů](rodiny/README.md). Dnes běží nebo stojí na řadě:

- **[Hrubá síla po programech](rodiny/hruba_sila.md)** (`scripts/archive/lamac_hruba.py`): každý program kola dá tabulku kusů, rukopis se do ní rozseká a klíč (položka → písmeno) se žíhá pod trigramy jazyka, v devíti dobových jazycích; v poolu po střípcích programů. Skóre s3c: zisk na napsaný kus proti nule, která kusy programu přeskupí do buněk se stejným obsazením, průměr přes pět losů; program, u kterého se nula od vlastního rozdělení nedostane dál, je neměřitelný. Skóre s2 částečnou šifru nevidí (I140), s3b má hlučnou nulu z jednoho losu. Každý záznam nese i vazbu slovo → slovo (pole `wl_*`: přebytek vzájemné informace sousedních slov v řádku nad přeházením pro celá slova, vnitřek, jádro, délku a 20 nejčastějších, jeho z, rozmanitost slov a třída `degenerate` / `garbage` / `language` / `none` proti pásmu dobových jazyků téhož tvaru); pořadí programů pole nemění. Při vyzvednutí výsledků se hlídá, jestli se nějaké čtení dostalo mimo `degenerate` (zatím vždy artefakt, ne čtení).
- **[Síto strojů](rodiny/sito_stroju.md)** (`scripts/archive/sieve_pool.py`): stroje z gramatiky se všemi osami, které nemůžou napsat text s vlastnostmi rukopisu, hrubá síla nemusí zkoušet. Patro 1 bez klíče a textu na programu, čtení zpět (čtenář s kolem, klíčem a nastavením musí text rozsekat jednoznačně, `scripts/archive/analysis/sieve_readback.py`), patra 2 a 3 na vygenerovaném textu proti pásmu rukopisu po rukách. Podmínky M1 až M28 měří `scripts/archive/analysis/sieve_targets.py` v hrubé abecedě, ve které alternativy kanonu splynou, s tolerancí z rozdílu sudých a lichých stránek; kontrola nechala 13 (I168). V poolu po stovkách jader na úlohu: napřed řez jen nad stroji, které jde přečíst zpět, za ním doplněk nad ostatními. Cíle síta jedou s balíkem kódu jako `scripts/archive/sieve_targets.json`.
- **[Kostra kola se stavem](rodiny/kostra.md)** (`scripts/kostra_*.py`): jeden postup z dílů kola pro celou knihu, mění se jen nastavení; patra od nejlevnějšího, patro 4 je nápis latinkou na f66r (Rosetta).
- **[Měkký solver](rodiny/solver.md)** (`scripts/archive/solver_kolo.py`, `scripts/archive/solver_kolo_motion.py`): HMM s polohou na kole pod každým slovem a pohybem mezi slovy.
- **Lamač klíče podle stavu** (`scripts/archive/lamac.py`, ze 13. 10.): klíč znak → písmena pro každý stav zařízení; čte znaky jako glyfy přepisu, ne v kanonu, takže dnes do poolu nejde.

Do poolu se rodina dostane přes [`try`](#rychla-zkouska-try) (kontrolní běh a změření času kusu) a job soubor `data/<rodina>_jobs.txt`; zařazuje controller po nasazení kódu.

## Kontrola

Než cokoli jde do poolu, musí nástroj najít zasazený stroj (`--plant`, kontroly `check` v sítu):

- **plant ve tvaru rukopisu:** stránky a počty slov v řádcích z rukopisu, délky slov v kusech jako v rukopisu, otevřený text přes hranice slov;
- **částečná šifra:** cizí kusy vložené mezi písmena (F 0,3 až 0,8), vzaté z rukopisu, aby pokrytí programu vypadalo jako na rukopisu;
- **lokální chyby písaře** (~4 %); tolerance, která dovolí uklouznout stav, dělá falešné zásahy (Rosetta 22. 10.: všech 990 zásahů stálo na uklouznutí);
- plant musí vyjít první se zřetelným ziskem, zamíchaný text nesmí vyhrát; předpověď se píše do výpisu před rukopisem. Neprojde-li, opravuje se nástroj.

Verdikt je zisk rukopisu nad nulou spočítanou stejným kódem (zamíchaný text, přeskupené buňky, zamíchaná kola, nula švu, která drží šev, nula stránky). Kandidát z velké rodiny je odlehlá hodnota proti rozložení celé rodiny (z přes medián a MAD, s počtem programů); „signifikantní“ až po druhé půlce rukopisu nebo v příbuzném jazyce. Počítají se různé programy, ne záznamy.

## Soudci čteného textu

- **Jazykový model** (`scripts/language_model.py`): skupina textů z `data/period` přes středověké sloučení abecedy; bity na symbol pod trigramy, rozsekání na slova slovníku, index koincidence; tichá sada (písař vynechal třeba samohlásky) jako volba.
- **Vazba slovo → slovo** (`scripts/word_link.py`, zkušební míra RemoteFoxe z 23. 10.): vzájemná informace sousedních slov v řádku (celá slova, vnitřek bez krajních jednotek, jádro bez dvou jednotek z každé strany, délka, 20 nejčastějších) nad přeházením slov v řádku nebo nad nulou, která drží šev; vedle ní rozmanitost slov proti pásmu dobových jazyků stejného tvaru. Třída `degenerate` (opakování typu `aiai aiaia`) a `garbage` (nad horní hranou pásma) se nikdy nepovyšuje. Míra vidí správnost stavu a otočení, ke klíči je slepá (I162); rukopis sám má vazbu ~0 a všechna dosavadní čtení lamačů jsou `degenerate` (I163). Jestli bude standardem, se rozhodne podle falešných poplachů v hrubé síle.

## Jak běží pool

Stránka pro člověka, který systém nikdy neviděl: třeba pro někoho, kdo půjčuje stroj, nebo kdo chce vědět, kde se počítá. Lamače běží naráz na strojích poolu (kolem osmi, x86 i aarch64, od 2 do 14 míst). Nemají sdílenou složku a nechodí se na ně přes ssh: všechno jde přes frontu úloh a úložiště klíč → hodnota, které stojí mimo pool. Řídí je controller, jeden stroj, na kterém běží hlavní vlákno Claude.

### Celek

![Architektura: dole stroje poolu, na každém jeden runner; uprostřed fronta a úložiště: fronta úloh (témata, zprávy v letu, výsledky, pády), kv (balík kódu, stroje, pauza, rozkazy, checkpointy) a metriky (jádro-čas, fronta v čase). Stroje si z fronty berou úlohy a vracejí hotové i pády, z kv čtou rozkazy a kód a píšou do něj checkpointy a tepy, do metrik hlásí jádro-čas; při připojení si stáhnou bootstrap a datový balík ze storage. Nahoře controller: Claude ovládá řídicí rovinu lamac_api.py (zařazení do fronty, rozkazy, nasazení kódu) a dělá hodinovou kontrolu, vyzvednutí výsledků přenese výsledky a checkpointy do data/checkpoints/ a Claude je ověří a zapíše do zápisů a stránek. Přehled lamac_dashboard.py čte frontu co 30 s a zapisuje frontu v čase.](../../images/lamac/architektura.svg)

Úloha je jeden řádek argumentů lamače, například `hruba: --shard 1 --shards 75 --lang latin --cap 1 --turns prevring --score s3c --sample 18 …` nebo `sieve_pool: run --space l2 --readback cut --shard 0 --shards 17323 …`. Řádek se pošle do fronty a první volné místo na kterémkoli stroji si ho vezme. Stroj počítá a průběžně ukládá checkpoint do úložiště, takže úlohu může dopočítat kdokoli jiný. Hotový výsledek čeká ve frontě výsledků, než si ho controller vyzvedne a zapíše.

### Stroje

Jeden ze strojů poolu je zároveň controller. Stroj, který má na sobě i jinou práci, dostane míst schválně míň než jader; stroj, který majitel vypíná, se nehlídá.

Runner nepustí víc úloh, než má stroj jader (výchozí nechá jedno jádro volné). Další úlohu spustí jen tehdy, když se vejde do paměti: každé kolo čte paměť běžících úloh a pro každou rodinu si pamatuje nejvyšší špičku, kterou kdy ukázala (sdílí ji přes úložiště, takže nový stroj začne s tím, co se pool už naučil). Úloha se pustí, když její rodina vejde do volné paměti nad malou rezervou pro systém; na to, co běžící úlohy ještě můžou nabrat, se nerezervuje nic (RemoteFox 20. 10.: „když to chcípne, tak to chcípne“). Každá úloha má `oom_score_adj` 1000, takže když dojde paměť, jádro zabije úlohu, ne runner.

### Fronta a úložiště

| kde | co tam je | jak dlouho |
|---|---|---|
| fronta úloh | zpráva = řádek úlohy + téma | do hotova; vzatá zpráva se po 48 h vrátí sama |
| fronta výsledků | hotová úloha: jméno, řádek, stroj, čas, poslední stav; u `try` celý výstup | než se vyzvedne |
| fronta pádů | úloha, která spadla: řádek, stroj, konec chybového výpisu | než se opraví a pošle znovu |
| úložiště, za úlohu | kdo ji drží (stroj, PID), tep, stav pro přehled, checkpoint | tep 15 min, stav den, checkpoint 30 dní |
| úložiště, za stroj | tep stroje (místa, volná paměť, běží / pozastaven, verze kódu), posledních 200 řádků logu, čekající rozkaz | tep 2 min, log den |
| úložiště, za rodinu | nejvyšší paměťová špička rodiny | |
| úložiště, společné | priorita témat, balík kódu s manifestem, skripty `try` | `try` den |

**Témata** jsou pořadí, ve kterém se runner ptá fronty: rychlé zkoušky `try` vždy první, pak běžné úlohy, nakonec pomalé; úlohy, které potřebují data jen některých strojů (seznam programů kola, tabulky kola), si berou jen ty stroje. **Priorita** je zpráva v úložišti, kterou runner čte každé kolo: pořadí témat, které rodiny jsou pomalé (vezmou se jako poslední) a které se teď nemají brát vůbec (zaparkují se stranou a po změně se vrátí). Úloha, které chybí výsledek nižšího patra, chvíli počká a vrátí se sama; když nižší patro nepřijde do 12 hodin, jde do pádů.

**Na úlohu je 48 hodin.** Zpráva, kterou si runner vzal, se po 48 hodinách vrátí do fronty sama, i kdyby se všechno ostatní ztratilo. Proto žádná úloha nesmí běžet déle, a proto jsou úlohy rozřezané na kusy do hodiny (lépe 10 až 30 minut), které jedou naráz všude.

### Život jedné úlohy

![Život úlohy: ve frontě → vzatá (záznam v letu, tep každou minutu) → běží (checkpoint do store nejvýš jednou za minutu) → hotovo (zpráva do fronty výsledků) → vyzvednutá (collect-results) → zapsaná → odložená (lamac_put_aside.py). Zastavená, ztracená nebo po pádu opravená úloha se vrací do fronty a pokračuje z checkpointu.](../../images/lamac/zivot_ulohy.svg)

Úloha, která se zastaví (stroj se vypíná, nasazuje se nový kód, nebo čeká úloha vyššího tématu), uloží checkpoint a její zpráva jde zpět do fronty. Když stroj zmizí, jeho tep do čtvrt hodiny vyprší a zprávu vrátí kterýkoli jiný runner. Úloha, která spadne s chybou, jde do fronty pádů, ne zpátky: chyba by jinak obcházela stroje dokola. Úloha, kterou jádro zabije pro nedostatek paměti, se vrátí do fronty; při třetím zabití jde do pádů.

Než runner zprávu potvrdí nebo vrátí, přečte znovu záznam, kdo úlohu drží; jedná jen tehdy, když tam pořád stojí jeho stroj a PID. O tom, jestli je úloha hotová, rozhoduje checkpoint v úložišti, ne lokální soubor na stroji.

Každá úloha hlásí průběh jedním řádkem (`<úloha> @<stroj>  <část> k/n <popis>  NN %  … left N min  running M min`) přes `box.report`, nejvýš jednou za 20 s; přehled ho ukazuje u stroje, na kterém úloha běží.

### Runner: jeden na stroj

Na každém stroji běží právě jeden runner jako služba systému (`scripts/lamac_queue.py`). Každých 20 sekund:

1. Úlohy, které skončily: hotová se potvrdí, spadlá jde do fronty pádů, zabitá zpět do fronty.
2. Tep, stav a paměť každé běžící úlohy do úložiště.
3. Úlohy, jejichž držitel přestal tepat, vrátí do fronty.
4. Volná místa doplní podle priority, dokud se rodina vejde do paměti. Když jsou místa plná a čeká úloha vyššího tématu, zastaví jednu úlohu nejnižšího tématu a místo uvolní.
5. Přečte rozkaz, který pro něj čeká, a odpoví na něj.

Zastavení služby je slušné vypnutí: runner požádá všechny úlohy o uložení, po dvou minutách dorazí ty, které se neozvaly (jejich checkpoint je z posledního uložení), vrátí zprávy do fronty a skončí. Příznak pauzy po sobě nenechá: totéž posílá systém při každém vypnutí stroje, restartu služby i nasazení přes ssh, a stroj se má potom vrátit do poolu sám. Po startu si runner nejdřív přečte z úložiště pauzu, počet míst a jader; dokud úložiště neodpovídá, čeká (řekne to jednou) a nebere nic, ani podle výchozího počtu míst. Pak převezme úlohy svého stroje, které běží dál.

### Řídicí rovina a nový kód

Pool se ovládá zprávami z controlleru (`scripts/lamac_api.py`), ne přes ssh: pozastavit a zase pustit stroj, restart runneru, nasazení nové verze kódu, zastavení jedné úlohy, údržba (úlohy uložit, vrátit a skončit), priorita a počet míst. Runner drží na stroj jen jeden čekající rozkaz: druhý rozkaz témuž stroji první přepíše. Pauza i údržba zapíšou do úložiště příznak pauzy, který přežije restart runneru i stroje: stroj poslaný rozkazem z poolu po dalším startu nic nebere, dokud nepřijde `resume` (5. 11.: stroj ráno odešel údržbou, po poledni nastartoval a vzal si jedenáct úloh podle uloženého počtu míst).

**Nový kód:** všechny scripty (`scripts/*.py`), krabička `scripts/box/` a data, která úlohy čtou vedle nich (`scripts/*.json`, například cíle síta), se zabalí, ke každému souboru se zapíše sha256 do manifestu a balík jde do úložiště jako číslovaná verze. Jiné soubory balík neveze; úloha čte svá data přes `lamac.bundle_file(jméno)`, vedle nasazených scriptů, nikdy podle cesty svého hlavního skriptu. Runner balík stáhne, zkontroluje každý soubor proti manifestu, postaví vedle novou složku `scripts`, zkontroluje ji, vymění ji se starou jedním přejmenováním a zkontroluje znovu; když něco nesedí, vrátí starou. V úložišti zůstávají tři poslední verze jako návrat zpět. Stroj, který byl při nasazení vypnutý, si nový balík doinstaluje sám při startu; přehled označí stroj, který nejede na poslední verzi. Běžící úlohy dojedou se starým kódem, proto oprava měření jde jako pozastavit → nasadit → pustit.

### Rychlá zkouška: `try`

`scripts/lamac_api.py try [--hosts …] [--timeout s] <script.py> [args…]` pustí script na poolu bez nasazení: script jde do úložiště, řádek do fronty před vším ostatním, první volné místo ho stáhne, zkontroluje sha256 a spustí z dočasné složky s pracovním adresářem `data/` a nasazenými scripty na cestě importů. Výstup (stdout a stderr, nejvýš 40 000 znaků) jde do fronty výsledků a při vyzvednutí se uloží do `data/try/<jméno>.txt`. Checkpoint `try` nemá: zastavený se vrátí a začne znovu. Slouží ke kontrolnímu běhu nové rodiny a ke změření, jak dlouho trvá jeden kus; hromadná práce jde jako úlohy.

### Přehled

`scripts/lamac_dashboard.py` → `data/lamac_dashboard.html` je stránka, ze které se čte, co se děje: nahoře živý obrázek architektury (controller, fronta, úložiště a metriky, stroje s pláství po jádrech, poslední rozkaz), pod ním stroje a jejich jádra, výpočetní čas, fronta za 24 hodin (po tématech nebo po rodinách), co kde běží a rodiny úloh v pořadí, v jakém na ně runnery dojdou: co běží, co čeká, hotovo z celku, pády, odkaz na stránku rodiny. Generuje se každých 30 s na jednom stroji poolu; vedle času vygenerování červeně počítá, jak je obsah starý. Čtení fronty (jeden průchod za obnovení), checkpointy a postup úloh sdílí `scripts/pool/lamac_view.py`.

### Výsledky: od hotové úlohy k zápisu

Vyzvednutí výsledků (z `data/`) projde frontu výsledků: checkpoint každé hotové úlohy zkopíruje z úložiště do `data/checkpoints/`, výstup `try` do `data/try/`, zprávu zapíše do `data/results_log.jsonl` a teprve potom ji z fronty potvrdí. Pak se výsledek ověří (výpis, kontrola prošla?, verdikt) a zapíše podle protokolu (EXPERIMENTY, FAKTA, ZMENY). Nakonec `scripts/pool/lamac_put_aside.py <úloha>`: nejdřív lokální kopie checkpointu, pak přesun do `data/checkpoints/zpracovano/`, a až potom smazání z úložiště. Úloha tím zmizí z přehledu.

**Pády** mají ve frontě pádů řádek úlohy, stroj a konec chybového výpisu. Příčina se opraví v kódu (s testem), nasadí a úloha jde zpátky do fronty.

### Jak se připojí nový stroj

Controller vydá stroji jméno a přístup. Na novém stroji (Debian nebo Ubuntu, Python 3.9 a víc, bez sudo) pak stačí pustit jeden skript, `scripts/pool/lamac_bootstrap.py`, který udělá sám, a při druhém spuštění jen aktualizuje:

1. nainstaluje uv do `~/.local/bin`;
2. zapíše přístupový soubor jen pro vlastníka;
3. stáhne balík kódu a zkontroluje každý soubor proti manifestu;
4. stáhne datový balík (texty jazyků, seznam programů kola) a zkontroluje jeho sha256;
5. `uv sync` (Python 3.14, jinak 3.13);
6. založí službu runneru: pro běžného uživatele jako uživatelskou službu, která běží i bez přihlášení;
7. nechá majiteli v domovském adresáři README a scripty na start, stop a počet míst;
8. vypíše stav služby a konec logu.

Kdo stroj půjčuje: úlohy běží pod jeho běžným uživatelem s nejnižší prioritou, berou nejvýš tolik míst, kolik má stroj jader, a když dojde paměť, padá úloha, ne jeho věci. Zastavit službu je kdykoli bezpečné: rozpracované úlohy se uloží a dopočítají jinde.

### Poučení, která daly systému tvar

- **Kusy na hodinu.** První běhy teorie trvaly na jednom jádru dny a týdny (RemoteFox 15. 10.: „22 dní na nic čekat nebudu“). Teď je každá fáze × seed vlastní úloha a verdikt skládá přehled; hrubá síla a síto jsou střípky po stovkách.
- **Jeden runner = jedna služba.** Restart je zastavení a spuštění služby, nic se nezabíjí podle PID. Dva runnery na jednom stroji se pak navzájem nevidí a úlohy běží dvakrát.
- **Zprávy místo ssh.** Zastavit, pustit, nasadit kód, číst log a pády jde přes rozkazy v úložišti; ssh je jen na připojení stroje a ladění.
- **O hotovosti rozhoduje úložiště.** 15. 10. odpoledne runnery na třech strojích odškrtly 43 kusů teorií jako hotové podle ranních lokálních kopií. Teď platí jen checkpoint v úložišti a lokální kopii, o které úložiště neví, runner smaže.
- **Data mazat až po vyzvednutí.** Výsledek se potvrdí až poté, co je jeho checkpoint u controlleru; z úložiště se maže až po zápisu.
- **Šetřit frontu.** Ráno 15. 10. stroje posílaly přes 80 dotazů za sekundu a fronta přestávala odpovídat. Teď drží runner jedno spojení, tepe z vlákna jednou za minutu a checkpoint pošle nejvýš jednou za minutu.
- **Paměť po rodinách.** Jedna společná špička dělala z každé nové rodiny tu nejtěžší (20. 10.: paměť hrubé síly jde za korpusem jazyka, 155 MB latina, 1 150 MB kastilština); teď má každá rodina svou a rezerva na růst se nedrží.
- **Data úlohy jedou s balíkem.** 22. 10. padly tři dávky síta, protože hledaly svůj soubor s cíli vedle skriptu, který `try` pustil z dočasné složky; od té doby balík veze i `scripts/*.json` a úlohy je hledají přes `lamac.bundle_file`.

## Popis textu jednou cestou

Text z kteréhokoli zdroje (kus rukopisu, stroj, skutečný jazyk) projde stejnou úpravou, změří se stejnou sadou měr a pak se dva takové texty srovnají: jeden dá rozsah, druhý se do něj má vejít. Každé políčko schématu vede na stránku, která ho popisuje. Tahle část čte přepis tak, jak je psán (EVA, `sh` a lavice jako jeden glyf), ne v kanonu; čísla jsou popis tvaru textu, ne test teorie. Podmínky síta z ní berou podoby korpusu a míry, ale měří je znovu v abecedě kola. Stránky jsou ve složce [Korpusy a míry](korpusy/korpusy.md).

![Schéma měření: zdroje textu, podoby textu, jedna sada měr, srovnání dvou zdrojů](korpusy/system.svg)

Tři zásady:

- **Mezery jsou nejméně spolehlivá věc v přepisu.** Slitá slova jsou zvyk písaře a za kresbou uprostřed řádku se začíná psát znovu jako na začátku řádku. Proto je tu podoba textu rozdělená na samostatná slova, příznak řádku přerušeného kresbou a tři vzorky, které drží souvislý a přerušený text zvlášť.
- **Podoba textu si místo musí zasloužit.** Než se proti nějaké podobě cokoli měří, musí v ní míry poznat rukopis od textu beze slov ([čtvrtá recenze](../pozorovani/recenze_2026-10-06_b.md): po rozdělení slov „až do konce“ vyjde podíl slov psaných jednou stejně pro rukopis i pro jeho znaky v náhodném pořadí). Rozdělení do konce tím neprošlo a korpusem není; mezery nalezené znovu neprošly kontrolou na jazycích. Obojí je popsané v [korpusech](korpusy/korpusy.md#co-se-korpusem-nestalo).
- **Srovnává se cokoli s čímkoli.** Srovnání je funkce dvou textů a v systému jsou i texty skutečných jazyků, také poškozené stejně jako rukopis (slepené, slepené a znovu rozdělené).

### Čtyři boxy

1. **Zdroje textu.** Kusy rukopisu (jazyk A a B, ruce, půlky, [souvislý a kresbou přerušený text](korpusy/korpusy.md#radky-prerusene-kresbou)), [stroje a šifry](korpusy/stroje.md) a [texty jazyků](korpusy/jazyky.md), jak jsou i slepené zvykem rukopisu.
2. **[Podoby textu](korpusy/korpusy.md).** Přepis se nemění. Všechna slova jsou v jedné tabulce (`data/corpus/tokens.tsv`) s polohou a s vrstvami úprav; podoba je seznam vrstev, které se zapnou. Je jich šest: jak je psán, očištěný, opatrně rozdělený, volně rozdělený, rozdělený na samostatná slova a [bucket korpus](korpusy/korpusy.md#bucket-korpus), kde je každá jednotka jeden bucket začátek, jádro, koncovka. Text stroje projde týmiž vrstvami; proti bucket korpusu stroje zatím změřené nejsou.
3. **[Míry](korpusy/miry.md).** Jedna funkce vezme text (odstavce, řádky, slova) a vrátí 38 čísel. Je jí jedno, kdo text napsal. U každé podoby je změřeno, [které míry v ní poznají rukopis od textu beze slov](korpusy/miry.md#ktere-miry-plati-ve-ktere-podobe).
4. **[Srovnání](korpusy/srovnani.md).** Rozsah se bere z toho, jak se liší celek a dvě půlky téhož textu. Výsledkem je počet měr, které druhý text v rozsahu má, a seznam těch, které nemá; počítá se oběma směry. Hotové výsledky: [tabulky rukopisu](korpusy/tabulky.md), [stroje](korpusy/vysledky_stroju.md) (822 běhů: 66 strojů z [přehledu strojů](../hypotezy_agenti/mechanismus.md), dvě podoby šifry Naibbe, návod pro písaře a čtyři kontroly), [jazyky](korpusy/vysledky_jazyku.md).

### Pojistky

- **Stejný text jako dřív.** Korpus „jak je psán“ dává do slova stejné odstavce jako starý čtenář přepisu (`tests/test_corpus.py`). Staré sloupce tabulky slov jsou po přidání nových bajt po bajtu stejné a staré buňky tabulek měr také.
- **Uložené běhy strojů jdou zopakovat.** Stroje mají pevná semínka; při přidání nové podoby se staré podoby nepočítají znovu. Ověřeno na prvním textu každého ze 73 strojů ve starých podobách: každé číslo vyšlo stejně.
- **Každá vrstva má kontrolu na textu se známou odpovědí.** Znak navíc: 24,1 % prvních slov řádku proti 2,1 % u druhých slov. Opatrný řez: 85 až 90 % hranic správně. Řez na samostatná slova: 74 % slepených dvojic správně, 9 % jinak, 12 % nechá celé. Bucket korpus: 96,8 % pravých jednotek vrácených celých, 78,1 % slitých hranic nalezeno, 77,7 % zvlášť psaných kusů přilepeno; dvojici slepenou přes mezeru píše rukopis jinde jako jedno slovo v 64 %, u kontrolních slov ve 23 %.
- **Škála má změřené reference.** Stejnorodý vzorek téhož textu (každá druhá stránka B) má 36 měr z 36, mimo vzorek 30 až 35; jiná část rukopisu 21 až 28; jazyk A 17 až 24; dvě díla v téže skutečné řeči 18 až 25, nepříbuzné jazyky 8 až 12 ([srovnání](korpusy/srovnani.md#pravitko-mezi-jazyky)). Text z řetězu znaků rukopisu má sám 17 až 23 (A46): škála z velké části měří tvar slova.
- **Rozsahy jsou z dat.** Od nejnižší po nejvyšší hodnotu textu a jeho dvou půlek, na obě strany rozšířeno o jejich rozpětí, nejméně o 5 % hodnoty.

## Jak se to pouští

Všechno z adresáře `data/`, před příkazem `PYTHONPATH=../scripts` a Python projektu (`uv run --project .. python`, nebo venv). Těžké běhy patří do poolu přes [`try`](#rychla-zkouska-try); výsledek přistane v `data/try/`.

| krok | příkaz | co vznikne |
|---|---|---|
| cíle síta (podmínky M1 až M28) | `../scripts/archive/analysis/sieve_targets.py` (`--add M28 …` jen nové) | `scripts/archive/sieve_targets.json`, jede s balíkem kódu na stroje |
| kontrola síta v poolu | `try ../scripts/archive/sieve_pool.py check --plants 0:5`, pak `sieve_pool.py check-summary try/…` | `data/results/2026-10-23_sieve_pool/2026-10-23_sieve_pool_check/sieve_pool_check_run.txt`, `scripts/archive/sieve_pool_check.json` |
| úlohy síta | `../scripts/archive/sieve_pool.py jobs --space l2 --cores-per-job 100` | job soubor; souhrn `sieve_pool.py summary` |
| kontrola hrubé síly | `try ../scripts/archive/lamac_hruba.py … --plant "<program>" --plant-shape manuscript --plant-foreign 0.8 --plant-foreign-mode insert --plant-errors 0.04` | výpis s FOUND / close / MISSED a rankem plantu |
| vazba slovo → slovo | `../scripts/archive/analysis/word_link_check.py` | kontrola, rukopis a zpětné čtení |
| postavit korpus | `../scripts/corpus.py build` | `data/corpus/tokens.tsv` |
| slovník po vrstvách | `../scripts/corpus.py table` | `data/corpus/table_run.txt` |
| změřit kusy rukopisu | `../scripts/metrics.py tables` | `data/metrics/tables/*.tsv` (asi čtyři minuty) |
| změřit stroje | `../scripts/metrics.py machines` | `data/metrics/machines.jsonl`; dopočítá jen podoby, které u běhu chybí, a text stroje si nechá v `data/metrics/texts/` (mimo git) |
| ověřit uložené běhy | `../scripts/metrics.py verify` | text stroje napíše znovu a čísla musí vyjít do posledního místa |
| změřit jazyky | `../scripts/metrics.py languages` | `data/metrics/languages.jsonl` (hodiny; navazuje, kde skončil) |
| srovnat výběr zdrojů oběma směry | `../scripts/metrics.py compare` | `data/metrics/sources.jsonl`, výpis `data/metrics/compare_run.txt` |
| seřadit stroje a jazyky | `../scripts/metrics.py summary` | `data/metrics/machines_*.tsv`, `data/metrics/languages_summary.txt` |
| stránky s tabulkami | `../scripts/metrics.py markdown` | `docs/distributed/korpusy/tabulky.md`, `vysledky_stroju.md`, `vysledky_jazyku.md` |
| kontrola podob | `../scripts/archive/analysis/extreme_corpora.py earn` | které míry kde poznají rukopis od textu beze slov |
| schéma popisu textu | `../scripts/figures/system_diagram.py` | `docs/distributed/korpusy/system.svg` (podoby bere ze seznamu v `metrics.py`) |

## Jak přidat další věc

- **Nová rodina úloh:** řádek v `docs/distributed/rodiny/rodiny.toml` s poli `remotefox` (co k mechanismu řekl on, s datem) a `agent` (co doplnil agent nebo kód: osa, ne pevná volba), prefix programu v `lamac_queue.SCRIPTS`, vzorek jména do testu přehledu; čtení přes `canon_alphabet`; kontrola se zasazeným textem; kusy do hodiny; data úlohy jako `scripts/<jméno>.json`, čtená přes `lamac.bundle_file`.
- **Nová teorie:** řádek v `docs/teorie/teorie.toml` (kdo, stav, verdikt, kódy FAKTA, osy).
- **Nová podmínka síta:** řádek v `CONDITIONS` ve `scripts/archive/analysis/sieve_targets.py`, `--add` ji dopočítá bez změny starých cílů; do síta až po kontrole, kterou projdou zasazené stroje v ≥ 95 %.
- **Nová úprava textu:** nový sloupec a vrstva v `scripts/corpus.py`, s kontrolou na textu se známou odpovědí. Pak ji zapsat do `STUDIED` v `scripts/metrics.py`, pustit `tables` a `extreme_corpora.py earn`. Do `STACKS` (a tím ke strojům i k cílům síta) patří, až když v ní míry poznají rukopis od jeho zamíchaných znaků.
- **Nová míra popisu:** řádek do funkce `measured` v `scripts/metrics.py` a český název do `MEASURES`.
- **Nový stroj popisu:** zápis do seznamu `MACHINES` v `scripts/archive/analysis/unglued_machines.py`; stačí funkce, která vrátí text jako odstavce řádků slov.
- **Nové srovnání:** `metrics.source_of(název, text, podoba)` pro oba texty a `metrics.similar(reference, text, podoba)`.

## Co v systému zatím není

- **Most mezi sítem a hrubou silou:** přeživší síta (programy gramatiky) se zatím nepřekládají na programy hrubé síly; hrubá síla jede nad svými rodinami programů zvlášť.
- **Vazba slovo → slovo v sítu:** M28 je změřené v cílech, do kontroly síta zatím nevstoupilo.
- **Ruce 4 a 5 v sítu:** 544 a 874 slov odstavců na podmínky nestačí, nerozhodnutelné.
- **Pokrytí 0,2 až 0,4 v hrubé síle:** hlavní běh žíhá jen programy, které napíšou aspoň 0,4 kusů rukopisu; řidší šifra je doplněk.
- **Tabulka „co text žádá po zařízení“** z `docs/hypotezy_agenti/mechanismus.md` (kotouče, políčka tabulky, skutečné archy). Čte skutečné archy a složky, které stroj nemá.
- **Jednorázové pokusy** v `EXPERIMENTY.md` zůstávají, jak byly, se svým čtením a svým výpisem; co stojí na čtení před kanonem nebo na vadném skóre, je v [auditu přeměření](../../data/results/2026-10-21_remeasure_audit_2026-10-21/remeasure_audit_2026-10-21.md).
- **Čtyři odvážnější vrstvy** (konec řádku, počet čárek, pravopis ruky, začátek slova podle předchozího konce) jsou popsané v [korpusech](korpusy/korpusy.md#co-jeste-neni-vrstva).
- **Stroje popisu proti bucket korpusu.** Podoba má tabulku a prošla kontrolou se zamíchanými znaky, ale uložené běhy strojů ji ještě nemají: dopočítá je `metrics.py machines` (jen chybějící podobu), pak `summary` a `markdown`. Do té doby skripty, které čtou výsledky strojů po všech podobách (`scripts/archive/analysis/machines_rerank.py`, `scripts/archive/analysis/extreme_corpora.py machines`), na podobě bez běhů spadnou.
- **Společná půda pro rukopis a jazyky.** Podoba, která by nezávisela na písařových mezerách ani na vzorci slova (mezery nalezené znovu), kontrolou neprošla; jazyky se proto srovnávají s rukopisem, jak je psán, a jako poškozené stejným zvykem.
- **Kus psaní jako řádek.** Vzorky přerušeného textu berou řádek, jak je v přepisu; část řádku po jedné straně kresby se jako samostatný řádek neměří.
- **Oprava jedné míry.** „Koncovka → další jádro“ se měří proti zamíchání, které nedrží první a poslední slovo řádku; přepočet je v `TODO.md`.

**Soubory:** `scripts/lamac_queue.py` (runner), `scripts/lamac_api.py` (fronta, úložiště, řídicí rovina, `try`, výsledky), `scripts/pool/lamac_api_setup.py`, `scripts/pool/lamac_bootstrap.py` (připojení stroje), `scripts/lamac_dashboard.py` (přehled), `scripts/pool/lamac_view.py` (co přehledy čtou), `scripts/pool/lamac_metrics.py` (jádro-čas a fronta v čase), `scripts/pool/lamac_put_aside.py` (odložení po zápisu), `scripts/pool/lamac_deploy.py` (záložní nasazení, když řídicí rovina leží), `scripts/archive/lamac_hruba_resplit.py` (dělení hrubé síly na hodinové střípky), `scripts/archive/lamac_hruba_read.py` (čtení záznamů hrubé síly), `docs/distributed/rodiny/rodiny.toml` (rodiny úloh); obrázky `scripts/figures/lamac_system_figures.py` → `images/lamac/`.

## Jak pokusy spustit

Skripty jsou ve `scripts/`, každý má v hlavičce, co měří. Pouštějí se ze složky `data/`, protože cesty k datům jsou relativní k ní; výpis jde do vlastní složky `data/results/YYYY-MM-DD_<jmeno>/` (s `README.md` výsledku):

```
cd data && mkdir -p results/$(date +%F)_<jmeno> && PYTHONPATH=../scripts uv run --project .. python ../scripts/<skript>.py > results/$(date +%F)_<jmeno>/<jmeno>_run.txt
timeout -s KILL 300 uv run pytest -q tests/<dotčená část>   # ne celou sadu: agent pouští jen testy svého kódu, celou sadu controller při slévání
```

Závislosti jsou v `pyproject.toml` (`uv sync`). Testy ve `tests/` jsou [síto faktů](../archiv/EXPERIMENTY_do_2026-10-29.md#sito-faktu): 21 změřených vlastností Voynichu B s rozsahy, kterými musí projít obě půlky textu.

Sdílené moduly, na kterých stojí skoro všechno:

- `scripts/q_marker.py`: čtení přepisu (formát IVTFF).
- `scripts/lines.py`: odstavce, řádky a dělení slova na znaky.
- `scripts/pages.py`: stránky s oddílem, rukou, složkou a archem.
- `scripts/word_parts.py`: dělení slova na začátek, jádro a koncovku.
- `scripts/variants.py`: slučování volných tvarů.
- `scripts/archive/facts.py`: síto faktů.
- `scripts/lm_gain.py`: návaznost slov a čtení srovnávacích textů.

Generované stránky: `scripts/archive/part_catalog.py` ([katalog částí slova](../gramatika/KATALOG.md)), `scripts/archive/analysis/parallels.py` ([paralelní místa](../gramatika/PARALELY.md)), `scripts/figures/label_pages.py` ([popisky](../popisky/PREHLED.md)), `scripts/archive/gen_e.py recipe` ([návod pro písaře](../gramatika/navod_pisare.md)), `scripts/tools/corpus_table.py` (přehled srovnávacích textů); [FAKTA](../FAKTA.md) a [TODO](../../TODO.md) z `docs/fakta/fakta.toml` a `docs/todo/todo.toml` (ručně se píše jen do TOML), [Pokusy](../POKUSY.md) z hlaviček README výsledků. Prezentaci staví `uv run python scripts/build_site.py` z kořene projektu; po změně dokumentů se pouští znovu.

## Pasti při měření

- Bootstrap po stránkách s vracením je u měr o opakování slov a dvojic nepoužitelný: opakované stránky samy vyrobí opakovaná slova. Místo něj náhodné půlky stránek bez opakování.

Na čem jsme se spálili a co je dobré vědět, než se něco přeměří:

- Graph matching dvou půlek Voynichu je nestabilní (±10–20 bodů); nic nevyvozovat z menších rozdílů.
- Vzorek jazyka slepený z více děl kolísá víc než jednotlivý text (dvakrát to už zkreslilo závěr).
- EVA ≠ glyfy (`ch`, `sh`, `cth`, `iin`); mezera `.` jistá, `,` nejistá; `<->` přerušení obrázkem; odstavec `<%>`; lokus `P` odstavec, `L` popisek, `C` kruh, `R` paprsek; proměnné stránky `$L` jazyk, `$H` ruka, `$I` sekce (H herbář, B lázně, S hvězdy, P farmacie, Z zodiak, C kosmo, A astro, T text), `$Q` složka, `$B` arch, `$F` list.
- Model s volnými parametry si najde rytmus stavby slova a vydává ho za jazyk (útok `parts_hmm.py`, první běh): útok vždy s kalibrací a s kontrolou na textu bez obsahu.
- Wikimedia API vrací 429: jen s User-Agentem, po jednom, s pauzami.
- `.venv` se mezi stroji nepřenáší (Syncthing): `uv run` ho na novém stroji vytvoří znovu.
- Sloupec `letter` korpusu (znak navíc před řádkem) je prázdný u lokusů o jednom slově, protože pravidlo se počítá jen z delších řádků. Prázdno tam neznamená „znak navíc nemá“ (I48, noc na 7. 10. 2026: „1 z 29“ nebylo měření).
- Nula pro podmnožinu se rozdává uvnitř té podmnožiny. Rozdat přes celý text a pak vybrat druhá slova řádku dá falešný rozdíl, protože druhé slovo má jiné začátky než zbytek řádku (I59, první běh).
- „Rozdíl proti textu rozdanému znovu“ není zisk hádání. Stav s mnoha hodnotami (stránka) hádání samo zhorší a číslo jen říká, že stav nese něco, co vyváží řídké počty; a nula, která ruší všechno, připíše stavu i to, co má společného se stránkou nebo rukou (I57).
- Poměr šancí není poměr četností: „0,10“ u začátku `o` po `-o` je čtyřikrát řidčeji, ne desetkrát (I47).
- Jeden běh lamače na jednom rozdělení řádků kolísá o desítky procentních bodů (I58); stejně tak jedno rozdání zasazené kontroly o polovinu (I50, I51). Kontrolu aspoň třikrát.
- Zasazená kontrola se srovnává s náhodnými děleními téhož zasazeného textu, ne jen s pár jmenovanými špatnými (I50, I51).
- Než se něco změří, přečíst pozorování k témuž listu: mezery značek na kole stály v `docs/pozorovani/f57v_kotouc.md` od 2. 10. (I60).
