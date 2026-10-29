# Lamač: jak běží

Stav k 23. 10. 2026. Tahle stránka je pro člověka, který systém nikdy neviděl: třeba pro někoho, kdo půjčuje stroj, nebo kdo chce vědět, kde se počítá. Lamače běží naráz na strojích poolu (kolem osmi, od 2 do 14 míst). Nemají sdílenou složku ani se na ně nechodí přes ssh: všechno jde přes frontu a úložiště v rfox_api (osobní API RemoteFoxe). Řídí je controller, jeden stroj, na kterém běží hlavní vlákno Claude. Co lamače měří a co vyšlo, je na stránce [Lamač: co měří a co vyšlo](remotefox_bruteforcer.md); jak do toho zapadá čtení rukopisu a gramatika strojů, je v [Jak měříme](../SYSTEM.md). Dohody z 13. 10., podle kterých vznikl první lamač, jsou v [archivu](../docs/archiv/lamac_design_2026-10-15.md).

## Celek

![Architektura: dole stroje poolu, na každém jedna služba voynich-lamac-queue; uprostřed rfox_api se třemi úložišti: fronta voynich_lamac (témata, zprávy v letu, výsledky, pády), kv (balík kódu, stroje, pauza, rozkazy, checkpointy) a metriky (jádro-čas, fronta v čase). Stroje si z fronty berou úlohy a vracejí hotové i pády, z kv čtou rozkazy a kód a píšou do něj checkpointy a tepy, do metrik hlásí jádro-čas; při připojení si stáhnou bootstrap a datový balík ze storage. Nahoře controller: Claude ovládá řídicí rovinu lamac_api.py (add do fronty, rozkazy deploy, pause, nice, slots, drain do kv) a dělá hodinovou kontrolu, collect-results přenese výsledky a checkpointy do data/checkpoints/ a Claude je ověří a zapíše do zápisů a stránek. Přehled lamac_dashboard.py čte API co 30 s a zapisuje frontu v čase.](images/lamac/architektura.svg)

Úloha je jeden řádek argumentů lamače, například `hruba: --shard 1 --shards 75 --lang latin --cap 1 --turns prevring --score s3c --sample 18 …` nebo `sieve_pool: run --space l2 --readback cut --shard 0 --shards 17323 …`. Řádek se pošle do fronty a první volné místo na kterémkoli stroji si ho vezme. Stroj počítá a průběžně ukládá checkpoint do úložiště, takže úlohu může dopočítat kdokoli jiný. Hotový výsledek čeká ve frontě výsledků, než si ho vyzvednu a zapíšu.

## Stroje

Strojů je kolem osmi: velký stroj se 14 jádry, notebook, který počítá, když je zapnutý, několik malých VPS (některé půjčené od kamarádů, s 2 až 8 jádry) a dvě Raspberry Pi 5 se 4 místy. Jeden z nich je zároveň controller. Stroj, který má na sobě i jinou práci, dostane míst schválně míň než jader; stroj, který majitel vypíná, se nehlídá.

Runner nepustí víc úloh, než má stroj jader (bez `--all-cores` nechá jedno jádro volné; rozkaz `slots all` povolí všechna, `slots spare` vrátí jedno volné). Další úlohu spustí jen tehdy, když se vejde do paměti: každé kolo čte paměť běžících úloh a pro každou rodinu si pamatuje nejvyšší špičku, kterou kdy ukázala (sdílí ji přes úložiště, takže nový stroj začne s tím, co se pool už naučil). Úloha se pustí, když její rodina vejde do volné paměti nad malou rezervou pro systém; na to, co běžící úlohy ještě můžou nabrat, se nerezervuje nic (RemoteFox 20. 10.: „když to chcípne, tak to chcípne“). Každá úloha má `oom_score_adj` 1000, takže když dojde paměť, jádro zabije úlohu, ne runner ani API vedle.

## Fronta a úložiště

V rfox_api jsou tři fronty a úložiště klíč → hodnota:

| kde | co tam je | jak dlouho |
|---|---|---|
| fronta úloh | zpráva = řádek úlohy + téma | do hotova; vzatá zpráva se po 48 h vrátí sama |
| fronta výsledků | hotová úloha: jméno, řádek, stroj, čas, poslední stav; u `try` celý výstup | než ji vyzvednu |
| fronta pádů | úloha, která spadla: řádek, stroj, konec chybového výpisu | než ji opravím a pošlu znovu |
| úložiště, za úlohu | kdo ji drží (stroj, PID), tep, stav pro přehled, checkpoint | tep 15 min, stav den, checkpoint 30 dní |
| úložiště, za stroj | tep stroje (místa, volná paměť, běží / pozastaven, verze kódu), posledních 200 řádků logu, čekající rozkaz, poslední `nice` a `slots` | tep 2 min, log den |
| úložiště, za rodinu | nejvyšší paměťová špička rodiny | |
| úložiště, společné | priorita témat, balík kódu s manifestem, skripty `try` | `try` den |

**Témata** jsou pořadí, ve kterém se runner ptá fronty: `urgent` (rychlé zkoušky `try`, vždy první), `test`, `cpu`, `sito` a `hruba` (jen stroj, který má seznam programů kola), `hruba_<kolo>` (jen stroj s tabulkami toho kola), `pomalu` (nakonec). **Priorita** je zpráva v úložišti, kterou runner čte každé kolo: pořadí témat, které rodiny jsou pomalé (vezmou se jako poslední) a které se teď nemají brát vůbec (zaparkují se pod tématem `skipped`, které nikdo nečte; po změně se vrátí). Úloha, které chybí výsledek nižšího patra, jde na chvíli pod téma `later` a vrátí se sama; když nižší patro nepřijde do 12 hodin, jde do pádů.

**Na úlohu je 48 hodin.** Zpráva, kterou si runner vzal, se po 48 hodinách vrátí do fronty sama, i kdyby se všechno ostatní ztratilo. Proto žádná úloha nesmí běžet déle, a proto jsou úlohy rozřezané na kusy do hodiny (lépe 10 až 30 minut), které jedou naráz všude.

## Život jedné úlohy

![Život úlohy: ve frontě → vzatá (záznam v letu, tep každou minutu) → běží (checkpoint do store nejvýš jednou za minutu) → hotovo (zpráva do fronty výsledků) → vyzvednutá (collect-results) → zapsaná → odložená (lamac_put_aside.py). Zastavená, ztracená nebo po pádu opravená úloha se vrací do fronty a pokračuje z checkpointu.](images/lamac/zivot_ulohy.svg)

Úloha, která se zastaví (stroj se vypíná, nasazuje se nový kód, nebo čeká úloha vyššího tématu), uloží checkpoint a její zpráva jde zpět do fronty. Když stroj zmizí, jeho tep do čtvrt hodiny vyprší a zprávu vrátí kterýkoli jiný runner. Úloha, která spadne s chybou, jde do fronty pádů, ne zpátky: chyba by jinak obcházela stroje dokola. Úloha, kterou jádro zabije pro nedostatek paměti, se vrátí do fronty; při třetím zabití jde do pádů.

Než runner zprávu potvrdí nebo vrátí, přečte znovu záznam, kdo úlohu drží; jedná jen tehdy, když tam pořád stojí jeho stroj a PID. O tom, jestli je úloha hotová, rozhoduje checkpoint v úložišti, ne lokální soubor na stroji.

Každá úloha hlásí průběh jedním řádkem (`<úloha> @<stroj>  <část> k/n <popis>  NN %  … left N min  running M min`), nejvýš jednou za 20 s; přehled ho ukazuje u stroje, na kterém úloha běží.

## Runner: jedna služba na stroj

Na každém stroji běží právě jeden runner, systemd služba `voynich-lamac-queue` (`scripts/lamac_queue.py`). Každých 20 sekund:

1. Úlohy, které skončily: hotová se potvrdí, spadlá jde do fronty pádů, zabitá zpět do fronty.
2. Tep, stav a paměť každé běžící úlohy do úložiště.
3. Úlohy, jejichž držitel přestal tepat, vrátí do fronty.
4. Volná místa doplní podle priority, dokud se rodina vejde do paměti. Když jsou místa plná a čeká úloha vyššího tématu, zastaví jednu úlohu nejnižšího tématu a místo uvolní.
5. Přečte rozkaz, který pro něj čeká, a odpoví na něj.

`systemctl stop` je slušné vypnutí: runner požádá všechny úlohy o uložení, po dvou minutách dorazí ty, které se neozvaly (jejich checkpoint je z posledního uložení), vrátí zprávy do fronty a skončí. Po startu si runner převezme úlohy svého stroje, které běží dál.

## Řídicí rovina

Pool se ovládá zprávami z controlleru (`lamac_api.py command <stroj>|all <rozkaz>`), ne přes ssh. Runner drží na stroj jen jeden čekající rozkaz: druhý rozkaz témuž stroji první přepíše.

| rozkaz | co udělá |
|---|---|
| `pause` | úlohy uloží a vrátí, runner dál tepe a poslouchá, ale nic nebere; vydrží i restart |
| `resume` | bere zase |
| `restart` | runner se spustí znovu se stejnými argumenty; běžící úlohy jedou dál |
| `deploy <verze>` | nainstaluje balík kódu z úložiště a spustí se znovu |
| `stop <úloha>` | zastaví jednu úlohu; její zpráva se vrátí, tenhle stroj ji hodinu nebere |
| `drain` | úlohy uloží a vrátí, runner skončí (údržba) |
| `nice <n>` | priorita runneru a jeho úloh |
| `slots <n>`, `slots all`, `slots spare` | kolik míst stroj drží; po snížení zastaví přebytek po jedné úloze za kolo |

**Nový kód** (`lamac_api.py deploy`): všechny scripty (`scripts/*.py`) a data, která úlohy čtou vedle nich (`scripts/*.json`, například cíle síta), se zabalí, ke každému souboru se zapíše sha256 do manifestu a balík jde do úložiště jako verze `v<číslo>`. Jiné soubory balík neveze; úloha čte svá data přes `lamac.bundle_file(jméno)`, vedle nasazených scriptů, nikdy podle cesty svého hlavního skriptu. Runner balík stáhne, zkontroluje každý soubor proti manifestu, postaví vedle novou složku `scripts`, zkontroluje ji, vymění ji se starou jedním přejmenováním a zkontroluje znovu; když něco nesedí, vrátí starou. V úložišti zůstávají tři poslední verze jako návrat zpět. Stroj, který byl při deployi vypnutý, si nový balík doinstaluje sám při startu; přehled označí stroj, který nejede na poslední verzi. Běžící úlohy dojedou se starým kódem, proto oprava měření jde jako `pause` → `deploy` → `resume`. Log každého runneru (posledních 200 řádků) je v úložišti, `lamac_api.py logs <stroj>`.

## Rychlá zkouška: `try`

`lamac_api.py try [--hosts …] [--timeout s] <script.py> [args…]` pustí script na poolu bez deploye: script jde do úložiště, řádek pod téma `urgent` (před vším ostatním), první volné místo ho stáhne, zkontroluje sha256 a spustí z dočasné složky s pracovním adresářem `data/` a nasazenými scripty na cestě importů. Výstup (stdout a stderr, nejvýš 40 000 znaků) jde do fronty výsledků a `collect-results` ho uloží do `data/try/<jméno>.txt`. Checkpoint `try` nemá: zastavený se vrátí a začne znovu. Slouží ke kontrolnímu běhu nové rodiny a ke změření, jak dlouho trvá jeden kus; hromadná práce jde jako úlohy.

## Rodiny úloh

Úlohy patří do rodin: rodina je jedna představa o tom, jak se kolem šifruje, s nástrojem a kontrolou ([Rodiny pokusů](../docs/rodiny/README.md)). Rejstřík je `docs/rodiny/rodiny.toml`: vzor jména úlohy, stránka, stav, a pole `remotefox` (co k mechanismu řekl RemoteFox) a `agent` (co doplnil agent nebo vynutil kód: osa hledání, ne pevná volba). Přehled bere rodinu podle první shody vzoru; úlohu, kterou žádný vzor nezná, ukáže nahoře. Prefix řádku (`hruba:`, `sieve_pool:`, `kostra_p2v4:` …) určuje script, který úlohu pustí.

Dnes v poolu jedou hlavně dvě:

- **Hrubá síla** (`hruba:`, `scripts/lamac_hruba.py`): střípky programů kola, každý program se žíhá pod jazykovým modelem a skóre s3c. Každý záznam nese i vazbu slovo → slovo (pole `wl_*`: přebytek vzájemné informace sousedních slov v řádku nad přeházením pro celá slova, vnitřek, jádro, délku a 20 nejčastějších, jeho z, rozmanitost slov a třída `degenerate` / `garbage` / `language` / `none` proti pásmu dobových jazyků téhož tvaru). Pořadí programů pole nemění; při vyzvednutí výsledků se hlídá, jestli se nějaké čtení dostalo mimo `degenerate` (zatím vždy artefakt, ne čtení).
- **Síto strojů** (`sieve_pool:`, `scripts/sieve_pool.py`): stroje z gramatiky se všemi osami po stovkách jader na úlohu; napřed řez jen nad stroji, které jde přečíst zpět (téma `sito`), za ním doplněk nad ostatními (`pomalu`). Cíle síta jedou s balíkem jako `scripts/sieve_targets.json`.

## Přehled

`scripts/lamac_dashboard.py` → `data/lamac_dashboard.html` je stránka, ze které se čte, co se děje: nahoře živý obrázek architektury (controller, fronta, úložiště a metriky, stroje s pláství po jádrech, poslední rozkaz), pod ním stroje a jejich jádra, výpočetní čas, fronta za 24 hodin (po tématech nebo po rodinách), co kde běží a rodiny úloh v pořadí, v jakém na ně runnery dojdou: co běží, co čeká, hotovo z celku, pády, odkaz na stránku rodiny. Generuje ji systemd timer na jednom stroji poolu každých 30 s; vedle času vygenerování červeně počítá, jak je obsah starý. Čtení z API (jeden průchod za obnovení), checkpointy a postup úloh sdílí `scripts/lamac_view.py`.

## Výsledky: od hotové úlohy k zápisu

`lamac_api.py collect-results` (z `data/`) projde frontu výsledků: checkpoint každé hotové úlohy zkopíruje z úložiště do `data/checkpoints/`, výstup `try` do `data/try/`, zprávu zapíše do `data/results_log.jsonl` a teprve potom ji z fronty potvrdí. Pak výsledek ověřím (výpis, kontrola prošla?, verdikt) a zapíšu podle protokolu (EXPERIMENTY, FAKTA, ZMENY). Nakonec `lamac_put_aside.py <úloha>`: nejdřív lokální kopie checkpointu, pak přesun do `data/checkpoints/zpracovano/`, a až potom smazání z úložiště. Úloha tím zmizí z přehledu.

**Pády** čtu `lamac_api.py dlq`: u každého je řádek úlohy, stroj a konec chybového výpisu. Příčinu opravím v kódu (s testem), nasadím a `dlq-retry <receipt>` pošle úlohu zpátky do fronty.

## Jak se připojí nový stroj

Na controlleru jeden příkaz vydá stroji jméno a token (`lamac_api_setup.py one --host <jméno>`). Na novém stroji (Debian nebo Ubuntu, Python 3.9 a víc, bez sudo) pak stačí jeden řádek, `curl … voynich_bootstrap.py | python3 - <jméno> <token>` (`scripts/lamac_bootstrap.py`). Script udělá sám, a při druhém spuštění jen aktualizuje:

1. nainstaluje uv do `~/.local/bin`;
2. zapíše přístupový soubor jen pro vlastníka;
3. stáhne balík kódu a zkontroluje každý soubor proti manifestu;
4. stáhne datový balík (texty jazyků, seznam programů kola) a zkontroluje jeho sha256;
5. `uv sync` (Python 3.14, jinak 3.13);
6. založí službu `voynich-lamac-queue`: pro běžného uživatele jako uživatelskou službu, která běží i bez přihlášení;
7. nechá majiteli v domovském adresáři README a scripty na start, stop a počet míst;
8. vypíše stav služby a konec logu.

Kdo stroj půjčuje: úlohy běží pod jeho běžným uživatelem s nejnižší prioritou, berou nejvýš tolik míst, kolik má stroj jader, a když dojde paměť, padá úloha, ne jeho věci. `systemctl --user stop voynich-lamac-queue` je kdykoli bezpečné: rozpracované úlohy se uloží a dopočítají jinde.

## Poučení, která daly systému tvar

- **Kusy na hodinu.** První běhy teorie trvaly na jednom jádru dny a týdny (RemoteFox 15. 10.: „22 dní na nic čekat nebudu“). Teď je každá fáze × seed vlastní úloha a verdikt skládá přehled; hrubá síla a síto jsou střípky po stovkách.
- **Jeden runner = jedna služba.** Restart je zastavení a spuštění služby, nic se nezabíjí podle PID. Dva runnery na jednom stroji se pak navzájem nevidí a úlohy běží dvakrát.
- **Zprávy místo ssh.** Zastavit, pustit, nasadit kód, číst log a pády jde přes rozkazy v úložišti; ssh je jen na připojení stroje a ladění.
- **O hotovosti rozhoduje úložiště.** 15. 10. odpoledne runnery na třech strojích odškrtly 43 kusů teorií jako hotové podle ranních lokálních kopií. Teď platí jen checkpoint v úložišti a lokální kopii, o které úložiště neví, runner smaže.
- **Data mazat až po vyzvednutí.** Výsledek se potvrdí až poté, co je jeho checkpoint tady; z úložiště se maže až po zápisu.
- **Šetřit API.** Ráno 15. 10. stroje posílaly přes 80 dotazů za sekundu a API přestávalo odpovídat. Teď drží runner jedno spojení, tepe z vlákna jednou za minutu a checkpoint pošle nejvýš jednou za minutu.
- **Paměť po rodinách.** Jedna společná špička dělala z každé nové rodiny tu nejtěžší (20. 10.: paměť hrubé síly jde za korpusem jazyka, 155 MB latina, 1 150 MB kastilština); teď má každá rodina svou a rezerva na růst se nedrží.
- **Data úlohy jedou s balíkem.** 22. 10. padly tři dávky síta, protože hledaly svůj soubor s cíli vedle skriptu, který `try` pustil z dočasné složky; od té doby balík veze i `scripts/*.json` a úlohy je hledají přes `lamac.bundle_file`.

**Soubory:** `scripts/lamac_queue.py` (runner), `scripts/lamac_api.py` (fronta, úložiště, řídicí rovina, `try`, výsledky), `scripts/lamac_api_setup.py`, `scripts/lamac_bootstrap.py` (připojení stroje), `scripts/lamac_dashboard.py` (přehled), `scripts/lamac_view.py` (co přehledy čtou), `scripts/lamac_metrics.py` (jádro-čas a fronta v čase), `scripts/lamac_put_aside.py` (odložení po zápisu), `scripts/lamac_deploy.py` (záložní nasazení, když řídicí rovina leží), `scripts/archive/lamac_hruba_resplit.py` (dělení hrubé síly na hodinové střípky), `scripts/lamac_hruba_read.py` (čtení záznamů hrubé síly), `docs/rodiny/rodiny.toml` (rodiny úloh); obrázky `scripts/lamac_system_figures.py` → `images/lamac/`.
