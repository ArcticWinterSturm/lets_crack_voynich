# Jak měříme

Systém má dvě části. **Dešifrování** je hlavní: stroje kola z f57v, postavené z gramatiky lidských operací, čtou rukopis v abecedě kola a hledá se, který z nich ho přečte jako jazyk líp než nula. Běží v poolu jako rodiny úloh a každá rodina má kontrolu se zasazeným textem. **Popis textu** je starší a slouží dál: jedna sada měr přes několik podob korpusu, kterou se srovná cokoli s čímkoli (kus rukopisu, stroj, skutečný jazyk). Z popisu vznikly podmínky síta strojů. Měření má smysl jen jako zúžení hrubé síly; cíl je rukopis přečíst (RemoteFox 19. 10.).

## Řetěz dešifrování

1. **[Čtení rukopisu podle kanonu](#cteni-rukopisu).** Přepis ZL3b se nikdy nečte jako holá EVA: slovo se skládá z kroků kola a každé slovo nese všechna svá čtení jako alternativy.
2. **[Stroj z gramatiky](#gramatika-stroju).** Program kola (vstup, pohyb nebo úprava kusu, výstup), pravidlo otočení, jednotka otevřeného textu, klíč a písař. Co k mechanismu řekl RemoteFox, je pevné; co doplnil agent nebo kód, je osa hledání, ne pevná volba.
3. **[Rodina v poolu](#rodiny-uloh).** Jedna představa o šifrování a nástroj, který ji projde celou: hrubá síla po programech, síto strojů, kostra kola se stavem, měkký solver. Úlohy jsou kusy do hodiny a běží na strojích poolu ([Lamač: jak běží](remotefox/lamac_design.md)).
4. **[Kontrola se zasazeným textem](#kontrola).** Nástroj musí naslepo najít náš text zašifrovaný známým strojem, ve tvaru rukopisu, s cizími kusy a s lokálními chybami písaře. Dokud kontrola neprojde, „rukopis nečte“ znamená jen „slabé“.
5. **[Soudci čteného textu](#soudci-cteneho-textu).** Trigramy a slovník dobových jazyků, vazba slovo → slovo a rozmanitost slov proti pásmu jazyků téhož tvaru.
6. **Verdikt a zápis.** Zisk rukopisu nad nulou spočítanou týmž kódem, kandidát jako odlehlá hodnota proti celé rodině; výsledek jde do [EXPERIMENTY](docs/EXPERIMENTY.md), [FAKTA](docs/FAKTA.md), [rejstříku teorií](docs/teorie/README.md) a na stránku rodiny ([rodiny pokusů](docs/rodiny/README.md)).

## Čtení rukopisu

Kanon je [Abeceda](remotefox/remotefox_abeceda.md); kód je jedna sdílená knihovna, `scripts/canon_alphabet.py` (`unit_readings`), a `scripts/fingerprints.py` (`readings`, abeceda jednotek). Rukopis se čte ze souboru `data/ZL3b-n.txt`, jak ho čte `scripts/label_pages.py`, ne přes sloučení v korpusu.

- **Jednotky slova:** rodina `a` (`ain`, `aiin`, `air`, `ar`, `al`, `am` …) je jedna jednotka, jak je psána; jiný běh `i` je `i`.
- **Lavice:** `ch` = `e e`; znak vepsaný do lavice (`ckh`, `cth`, `cph`, `cfh`) = `e` + znak + `e` ve všech třech pořadích; `sh` = lavice s `s`, `r` nebo `d` (devět čtení).
- **Ostatní:** holé `c` je `e`, před holým vysokým znakem i načatá lavice s ním (I111); `g` = `m`, holé `h` a `I` = `e`, `j` = `d`, `b` = `i n`, `u` = `an`; číslovaný znak jeden znak.
- **`k` a `t` jsou dvě písmena**, `p` a `f` zvlášť, sloučení jen jako volba (`merge_pf`). **`r` a `s` jsou dvě písmena**, ale přepis je plete; měření, na kterých něco stojí, se uvádějí i s `rs_hook` (holé `r`/`s` jako obě čtení).
- **Alternativy po výskytu:** slovo bere to čtení, které program kola složí (nejméně nepokrytých glyfů, pak nejméně kusů); jedno pevné čtení na celou knihu jen jako výslovně zapsaná dočasná mez.

Kusy, které píše kolo, jdou týmž převodem. Lamač, síto nebo měření, které čte přepis jinak, do poolu nejde.

## Gramatika strojů

Stroj je program kola a pravidlo otočení (`scripts/sieve_grammar.py`, s osami `scripts/sieve_axes.py`):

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

Osy teorií (A vstup stavu až L směr obcházení a start) a pravidlo „co řekl RemoteFox vs co doplnil agent“ jsou v [rejstříku teorií](docs/teorie/README.md).

## Rodiny úloh

Rodina = jedna představa o tom, jak se kolem šifruje, s nástrojem a kontrolou. Rejstřík je `docs/rodiny/rodiny.toml` (vzor jména úlohy, stránka, stav; přehled poolu z něj bere rodiny a předpoklady rodiny v polích `remotefox` a `agent`), stránky a verdikty v [rodinách pokusů](docs/rodiny/README.md). Dnes běží nebo stojí na řadě:

- **[Hrubá síla po programech](docs/rodiny/hruba_sila.md)** (`scripts/lamac_hruba.py`): každý program kola dá tabulku kusů, rukopis se do ní rozseká a klíč (položka → písmeno) se žíhá pod trigramy jazyka, v devíti dobových jazycích. Skóre s3c: zisk na napsaný kus proti nule, která kusy programu přeskupí do buněk se stejným obsazením, průměr přes pět losů; program, u kterého se nula od vlastního rozdělení nedostane dál, je neměřitelný. Skóre s2 částečnou šifru nevidí (I140), s3b má hlučnou nulu z jednoho losu. Každý záznam nese i vazbu slovo → slovo (pole `wl_*`), pořadí nemění.
- **[Síto strojů](docs/rodiny/sito_stroju.md)** (`scripts/sieve_pool.py`): stroje z gramatiky se všemi osami, které nemůžou napsat text s vlastnostmi rukopisu, hrubá síla nemusí zkoušet. Patro 1 bez klíče a textu na programu, čtení zpět (čtenář s kolem, klíčem a nastavením musí text rozsekat jednoznačně, `scripts/sieve_readback.py`), patra 2 a 3 na vygenerovaném textu proti pásmu rukopisu po rukách. Podmínky M1 až M28 měří `scripts/sieve_targets.py` v hrubé abecedě, ve které alternativy kanonu splynou, s tolerancí z rozdílu sudých a lichých stránek; kontrola nechala 13 (I168).
- **[Kostra kola se stavem](docs/rodiny/kostra.md)** (`scripts/kostra_*.py`): jeden postup z dílů kola pro celou knihu, mění se jen nastavení; patra od nejlevnějšího, patro 4 je nápis latinkou na f66r (Rosetta).
- **[Měkký solver](docs/rodiny/solver.md)** (`scripts/solver_kolo.py`, `scripts/archive/solver_kolo_motion.py`): HMM s polohou na kole pod každým slovem a pohybem mezi slovy.
- **Lamač klíče podle stavu** (`scripts/lamac.py`, ze 13. 10.): klíč znak → písmena pro každý stav zařízení; čte znaky jako glyfy přepisu, ne v kanonu, takže dnes do poolu nejde.

Do poolu se rodina dostane přes `try` (kontrolní běh a změření času kusu) a job soubor `data/<rodina>_jobs.txt`; zařazuje controller po deployi.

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

## Popis textu jednou cestou

Text z kteréhokoli zdroje (kus rukopisu, stroj, skutečný jazyk) projde stejnou úpravou, změří se stejnou sadou měr a pak se dva takové texty srovnají: jeden dá rozsah, druhý se do něj má vejít. Každé políčko schématu vede na stránku, která ho popisuje. Tahle část čte přepis tak, jak je psán (EVA, `sh` a lavice jako jeden glyf), ne v kanonu; čísla jsou popis tvaru textu, ne test teorie. Podmínky síta z ní berou podoby korpusu a míry, ale měří je znovu v abecedě kola.

![Schéma měření: zdroje textu, podoby textu, jedna sada měr, srovnání dvou zdrojů](docs/system/system.svg)

Tři zásady:

- **Mezery jsou nejméně spolehlivá věc v přepisu.** Slitá slova jsou zvyk písaře a za kresbou uprostřed řádku se začíná psát znovu jako na začátku řádku. Proto je tu podoba textu rozdělená na samostatná slova, příznak řádku přerušeného kresbou a tři vzorky, které drží souvislý a přerušený text zvlášť.
- **Podoba textu si místo musí zasloužit.** Než se proti nějaké podobě cokoli měří, musí v ní míry poznat rukopis od textu beze slov ([čtvrtá recenze](docs/pozorovani/recenze_2026-10-06_b.md): po rozdělení slov „až do konce“ vyjde podíl slov psaných jednou stejně pro rukopis i pro jeho znaky v náhodném pořadí). Rozdělení do konce tím neprošlo a korpusem není; mezery nalezené znovu neprošly kontrolou na jazycích. Obojí je popsané v [korpusech](docs/system/korpusy.md#co-se-korpusem-nestalo).
- **Srovnává se cokoli s čímkoli.** Srovnání je funkce dvou textů a v systému jsou i texty skutečných jazyků, také poškozené stejně jako rukopis (slepené, slepené a znovu rozdělené).

### Čtyři boxy

1. **Zdroje textu.** Kusy rukopisu (jazyk A a B, ruce, půlky, [souvislý a kresbou přerušený text](docs/system/korpusy.md#radky-prerusene-kresbou)), [stroje a šifry](docs/system/stroje.md) a [texty jazyků](docs/system/jazyky.md), jak jsou i slepené zvykem rukopisu.
2. **[Podoby textu](docs/system/korpusy.md).** Přepis se nemění. Všechna slova jsou v jedné tabulce (`data/corpus/tokens.tsv`) s polohou a s vrstvami úprav; podoba je seznam vrstev, které se zapnou. Je jich šest: jak je psán, očištěný, opatrně rozdělený, volně rozdělený, rozdělený na samostatná slova a [bucket korpus](docs/system/korpusy.md#bucket-korpus), kde je každá jednotka jeden bucket začátek, jádro, koncovka. Text stroje projde týmiž vrstvami; proti bucket korpusu stroje zatím změřené nejsou.
3. **[Míry](docs/system/miry.md).** Jedna funkce vezme text (odstavce, řádky, slova) a vrátí 38 čísel. Je jí jedno, kdo text napsal. U každé podoby je změřeno, [které míry v ní poznají rukopis od textu beze slov](docs/system/miry.md#ktere-miry-plati-ve-ktere-podobe).
4. **[Srovnání](docs/system/srovnani.md).** Rozsah se bere z toho, jak se liší celek a dvě půlky téhož textu. Výsledkem je počet měr, které druhý text v rozsahu má, a seznam těch, které nemá; počítá se oběma směry. Hotové výsledky: [tabulky rukopisu](docs/system/tabulky.md), [stroje](docs/system/vysledky_stroju.md) (822 běhů: 66 strojů z [přehledu strojů](docs/hypotezy_agenti/mechanismus.md), dvě podoby šifry Naibbe, návod pro písaře a čtyři kontroly), [jazyky](docs/system/vysledky_jazyku.md).

### Pojistky

- **Stejný text jako dřív.** Korpus „jak je psán“ dává do slova stejné odstavce jako starý čtenář přepisu (`tests/test_corpus.py`). Staré sloupce tabulky slov jsou po přidání nových bajt po bajtu stejné a staré buňky tabulek měr také.
- **Uložené běhy strojů jdou zopakovat.** Stroje mají pevná semínka; při přidání nové podoby se staré podoby nepočítají znovu. Ověřeno na prvním textu každého ze 73 strojů ve starých podobách: každé číslo vyšlo stejně.
- **Každá vrstva má kontrolu na textu se známou odpovědí.** Znak navíc: 24,1 % prvních slov řádku proti 2,1 % u druhých slov. Opatrný řez: 85 až 90 % hranic správně. Řez na samostatná slova: 74 % slepených dvojic správně, 9 % jinak, 12 % nechá celé. Bucket korpus: 96,8 % pravých jednotek vrácených celých, 78,1 % slitých hranic nalezeno, 77,7 % zvlášť psaných kusů přilepeno; dvojici slepenou přes mezeru píše rukopis jinde jako jedno slovo v 64 %, u kontrolních slov ve 23 %.
- **Škála má změřené reference.** Stejnorodý vzorek téhož textu (každá druhá stránka B) má 36 měr z 36, mimo vzorek 30 až 35; jiná část rukopisu 21 až 28; jazyk A 17 až 24; dvě díla v téže skutečné řeči 18 až 25, nepříbuzné jazyky 8 až 12 ([srovnání](docs/system/srovnani.md#pravitko-mezi-jazyky)). Text z řetězu znaků rukopisu má sám 17 až 23 (A46): škála z velké části měří tvar slova.
- **Rozsahy jsou z dat.** Od nejnižší po nejvyšší hodnotu textu a jeho dvou půlek, na obě strany rozšířeno o jejich rozpětí, nejméně o 5 % hodnoty.

## Jak se to pouští

Všechno z adresáře `data/`, před příkazem `PYTHONPATH=../scripts` a Python projektu (`uv run --project .. python`, nebo venv). Těžké běhy patří do poolu: `../scripts/lamac_api.py try [--timeout s] <skript>.py [args…]` pustí skript na stroji poolu bez deploye, výsledek přistane v `data/try/`.

| krok | příkaz | co vznikne |
|---|---|---|
| cíle síta (podmínky M1 až M28) | `../scripts/sieve_targets.py` (`--add M28 …` jen nové) | `scripts/sieve_targets.json`, jede s balíkem kódu na stroje |
| kontrola síta v poolu | `try ../scripts/sieve_pool.py check --plants 0:5`, pak `sieve_pool.py check-summary try/…` | `data/results/2026-10-23_sieve_pool/2026-10-23_sieve_pool_check/sieve_pool_check_run.txt`, `scripts/sieve_pool_check.json` |
| úlohy síta | `../scripts/sieve_pool.py jobs --space l2 --cores-per-job 100` | job soubor; souhrn `sieve_pool.py summary` |
| kontrola hrubé síly | `try ../scripts/lamac_hruba.py … --plant "<program>" --plant-shape manuscript --plant-foreign 0.8 --plant-foreign-mode insert --plant-errors 0.04` | výpis s FOUND / close / MISSED a rankem plantu |
| vazba slovo → slovo | `../scripts/archive/analysis/word_link_check.py` | kontrola, rukopis a zpětné čtení |
| postavit korpus | `../scripts/corpus.py build` | `data/corpus/tokens.tsv` |
| slovník po vrstvách | `../scripts/corpus.py table` | `data/corpus/table_run.txt` |
| změřit kusy rukopisu | `../scripts/metrics.py tables` | `data/metrics/tables/*.tsv` (asi čtyři minuty) |
| změřit stroje | `../scripts/metrics.py machines` | `data/metrics/machines.jsonl`; dopočítá jen podoby, které u běhu chybí, a text stroje si nechá v `data/metrics/texts/` (mimo git) |
| ověřit uložené běhy | `../scripts/metrics.py verify` | text stroje napíše znovu a čísla musí vyjít do posledního místa |
| změřit jazyky | `../scripts/metrics.py languages` | `data/metrics/languages.jsonl` (hodiny; navazuje, kde skončil) |
| srovnat výběr zdrojů oběma směry | `../scripts/metrics.py compare` | `data/metrics/sources.jsonl`, výpis `data/metrics/compare_run.txt` |
| seřadit stroje a jazyky | `../scripts/metrics.py summary` | `data/metrics/machines_*.tsv`, `data/metrics/languages_summary.txt` |
| stránky s tabulkami | `../scripts/metrics.py markdown` | `docs/system/tabulky.md`, `vysledky_stroju.md`, `vysledky_jazyku.md` |
| kontrola podob | `../scripts/archive/analysis/extreme_corpora.py earn` | které míry kde poznají rukopis od textu beze slov |
| schéma popisu textu | `../scripts/system_diagram.py` | `docs/system/system.svg` (podoby bere ze seznamu v `metrics.py`) |

## Jak přidat další věc

- **Nová rodina úloh:** řádek v `docs/rodiny/rodiny.toml` s poli `remotefox` (co k mechanismu řekl on, s datem) a `agent` (co doplnil agent nebo kód: osa, ne pevná volba), prefix programu v `lamac_queue.SCRIPTS`, vzorek jména do testu přehledu; čtení přes `canon_alphabet`; kontrola se zasazeným textem; kusy do hodiny; data úlohy jako `scripts/<jméno>.json`, čtená přes `lamac.bundle_file`.
- **Nová teorie:** řádek v `docs/teorie/teorie.toml` (kdo, stav, verdikt, kódy FAKTA, osy).
- **Nová podmínka síta:** řádek v `CONDITIONS` ve `scripts/sieve_targets.py`, `--add` ji dopočítá bez změny starých cílů; do síta až po kontrole, kterou projdou zasazené stroje v ≥ 95 %.
- **Nová úprava textu:** nový sloupec a vrstva v `scripts/corpus.py`, s kontrolou na textu se známou odpovědí. Pak ji zapsat do `STUDIED` v `scripts/metrics.py`, pustit `tables` a `extreme_corpora.py earn`. Do `STACKS` (a tím ke strojům i k cílům síta) patří, až když v ní míry poznají rukopis od jeho zamíchaných znaků.
- **Nová míra popisu:** řádek do funkce `measured` v `scripts/metrics.py` a český název do `MEASURES`.
- **Nový stroj popisu:** zápis do seznamu `MACHINES` v `scripts/unglued_machines.py`; stačí funkce, která vrátí text jako odstavce řádků slov.
- **Nové srovnání:** `metrics.source_of(název, text, podoba)` pro oba texty a `metrics.similar(reference, text, podoba)`.

## Co v systému zatím není

- **Most mezi sítem a hrubou silou:** přeživší síta (programy gramatiky) se zatím nepřekládají na programy hrubé síly; hrubá síla jede nad svými rodinami programů zvlášť.
- **Vazba slovo → slovo v sítu:** M28 je změřené v cílech, do kontroly síta zatím nevstoupilo.
- **Ruce 4 a 5 v sítu:** 544 a 874 slov odstavců na podmínky nestačí, nerozhodnutelné.
- **Pokrytí 0,2 až 0,4 v hrubé síle:** hlavní běh žíhá jen programy, které napíšou aspoň 0,4 kusů rukopisu; řidší šifra je doplněk.
- **Tabulka „co text žádá po zařízení“** z `docs/hypotezy_agenti/mechanismus.md` (kotouče, políčka tabulky, skutečné archy). Čte skutečné archy a složky, které stroj nemá.
- **Jednorázové pokusy** v `EXPERIMENTY.md` zůstávají, jak byly, se svým čtením a svým výpisem; co stojí na čtení před kanonem nebo na vadném skóre, je v [auditu přeměření](data/results/2026-10-21_remeasure_audit_2026-10-21/remeasure_audit_2026-10-21.md).
- **Čtyři odvážnější vrstvy** (konec řádku, počet čárek, pravopis ruky, začátek slova podle předchozího konce) jsou popsané v [korpusech](docs/system/korpusy.md#co-jeste-neni-vrstva).
- **Stroje popisu proti bucket korpusu.** Podoba má tabulku a prošla kontrolou se zamíchanými znaky, ale uložené běhy strojů ji ještě nemají: dopočítá je `metrics.py machines` (jen chybějící podobu), pak `summary` a `markdown`. Do té doby skripty, které čtou výsledky strojů po všech podobách (`scripts/archive/analysis/machines_rerank.py`, `scripts/archive/analysis/extreme_corpora.py machines`), na podobě bez běhů spadnou.
- **Společná půda pro rukopis a jazyky.** Podoba, která by nezávisela na písařových mezerách ani na vzorci slova (mezery nalezené znovu), kontrolou neprošla; jazyky se proto srovnávají s rukopisem, jak je psán, a jako poškozené stejným zvykem.
- **Kus psaní jako řádek.** Vzorky přerušeného textu berou řádek, jak je v přepisu; část řádku po jedné straně kresby se jako samostatný řádek neměří.
- **Oprava jedné míry.** „Koncovka → další jádro“ se měří proti zamíchání, které nedrží první a poslední slovo řádku; přepočet je v `TODO.md`.
