# Lamač: jak běží

Stav k 15. 10. 2026, 16:30. Tahle stránka je pro člověka, který systém nikdy neviděl: třeba pro někoho, kdo půjčuje stroj, nebo kdo chce vědět, kde se počítá. Lamače běží naráz na sedmi strojích. Nemají sdílenou složku ani se na ně nechodí přes ssh: všechno jde přes frontu a úložiště v rfox_api (osobní API RemoteFox). Co lamače měří a co vyšlo, je na stránce [Lamač: co měří a co vyšlo](remotefox_bruteforcer.md). Dohody z 13. 10., podle kterých vznikl první lamač, jsou v [archivu](../docs/archiv/lamac_design_2026-10-15.md).

## Celek

![Architektura: dole sedm strojů s 53 jádry (rfoxstaging 14, t14 13, rfoxplayground 8, vps 7, jirkavpsfree 6, rpi5 3, shoggden 2), na každém jedna služba voynich-lamac-queue; uprostřed rfox_api se třemi úložišti: fronta voynich_lamac (témata, zprávy v letu, výsledky, pády), kv (balík kódu, stroje, pauza, rozkazy, checkpointy) a metriky (jádro-čas, fronta v čase). Stroje si z fronty berou úlohy a vracejí hotové i pády, z kv čtou rozkazy a kód a píšou do něj checkpointy a tepy, do metrik hlásí jádro-čas; při připojení si stáhnou bootstrap a datový balík ze storage. Nahoře Pi: Claude ovládá řídicí rovinu lamac_api.py (add do fronty, rozkazy deploy, pause, nice, slots, drain do kv), collect-results přenese výsledky a checkpointy do data/checkpoints/ a Claude je ověří a zapíše. Přehled lamac_dashboard.py čte API každých 30 s a zapisuje frontu v čase.](images/lamac/architektura.svg)

Úloha je jeden řádek argumentů lamače, například `teorie: --open 2 --out 13 --state page --lang ofr --sample 6 --phase rukopis:states --seed 2`. Řádek se pošle do fronty a první volné místo na kterémkoli stroji si ho vezme. Stroj počítá a průběžně ukládá checkpoint do úložiště, takže úlohu může dopočítat kdokoli jiný. Hotový výsledek čeká ve frontě výsledků, než si ho vyzvednu a zapíšu.

## Stroje

| stroj | míst | co to je |
|---|---|---|
| rfoxstaging | 14 | největší stroj |
| rfoxplayground | 8 | půjčený na měsíc od 15. 10. |
| vps | 7 | paměť ho drží na zhruba třech teoriích naráz |
| rpi5 | 3 | Raspberry Pi 5; tady běží i přehled, řídicí rovina a zápis výsledků |
| jirkavpsfree | 6 | VPS kamaráda, 8 jader, dvě nechává volná; od 15. 10. večer |
| shoggden | 2 | |
| t14 | 13 | notebook, počítá, když je zapnutý |
| bherzet | 2 | malá VPS; od rána 15. 10. mimo |

Míst je 36 a notebook navíc. Runner nepustí víc úloh, než má stroj jader (bez `--all-cores` nechá jedno jádro volné), a další úlohu spustí jen tehdy, když zůstane volných aspoň 1 200 MB paměti; jedna úloha teorie bere asi 1 GB.

## Fronta a úložiště

V rfox_api jsou tři fronty a úložiště klíč → hodnota:

| kde | co tam je | jak dlouho |
|---|---|---|
| fronta úloh | zpráva = řádek úlohy + téma (`test`, `cpu`, `sito`, `hruba`, `pomalu`) | do hotova; vzatá zpráva se po 48 h vrátí sama |
| fronta výsledků | hotová úloha: jméno, řádek, stroj, čas, poslední stav | než ji vyzvednu |
| fronta pádů | úloha, která spadla: řádek, stroj, konec chybového výpisu | než ji opravím a pošlu znovu |
| úložiště, za úlohu | kdo ji drží (stroj, PID), tep, stav pro přehled, checkpoint | tep 15 min, stav den, checkpoint 30 dní |
| úložiště, za stroj | tep stroje (místa, volná paměť, běží / pozastaven), posledních 200 řádků logu, čekající rozkaz | tep 2 min, log den |
| úložiště, společné | priorita témat, balík kódu s manifestem, seznamy programů | |

**Priorita** je zpráva v úložišti, kterou runner čte každé kolo: pořadí témat, ve kterém se ptá fronty, které rodiny jsou pomalé (vezmou se jako poslední) a které se teď nemají brát vůbec (zaparkují se pod tématem `skipped`). Téma `sito` a `hruba` bere jen stroj, který má seznam programů kola.

**Na úlohu je 48 hodin.** Zpráva, kterou si runner vzal, se po 48 hodinách vrátí do fronty sama, i kdyby se všechno ostatní ztratilo. Proto žádná úloha nesmí běžet déle, a proto jsou úlohy rozřezané na kusy řádově na hodinu.

## Život jedné úlohy

![Život úlohy: ve frontě → vzatá (záznam v letu, tep každou minutu) → běží (checkpoint do store nejvýš jednou za minutu) → hotovo (zpráva do fronty výsledků) → vyzvednutá (collect-results) → zapsaná → odložená (--put-aside). Zastavená, ztracená nebo po pádu opravená úloha se vrací do fronty a pokračuje z checkpointu.](images/lamac/zivot_ulohy.svg)

Úloha, která se zastaví (stroj se vypíná, nasazuje se nový kód, nebo čeká úloha vyššího tématu), uloží checkpoint a její zpráva jde zpět do fronty. Když stroj zmizí, jeho tep do čtvrt hodiny vyprší a zprávu vrátí kterýkoli jiný runner. Úloha, která spadne s chybou, jde do fronty pádů, ne zpátky: chyba by jinak obcházela stroje dokola.

Než runner zprávu potvrdí nebo vrátí, přečte znovu záznam, kdo úlohu drží; jedná jen tehdy, když tam pořád stojí jeho stroj a PID. O tom, jestli je úloha hotová, rozhoduje checkpoint v úložišti, ne lokální soubor na stroji.

## Runner: jedna služba na stroj

Na každém stroji běží právě jeden runner, systemd služba `voynich-lamac-queue` (`scripts/lamac_queue.py`). Každých 20 sekund:

1. Úlohy, které skončily: hotová se potvrdí, spadlá jde do fronty pádů, zabitá zpět do fronty.
2. Tep a stav každé běžící úlohy do úložiště.
3. Úlohy, jejichž držitel přestal tepat, vrátí do fronty.
4. Volná místa doplní podle priority, dokud stačí paměť. Když jsou místa plná a čeká úloha vyššího tématu, zastaví jednu úlohu nejnižšího tématu a místo uvolní.
5. Přečte rozkaz, který pro něj čeká, a odpoví na něj.

`systemctl stop` je slušné vypnutí: runner požádá všechny úlohy o uložení, po dvou minutách dorazí ty, které se neozvaly (jejich checkpoint je z posledního uložení), vrátí zprávy do fronty a skončí. Po startu si runner převezme úlohy svého stroje, které běží dál.

## Řídicí rovina

Pool se ovládá zprávami z Pi (`lamac_api.py command <stroj>|all <rozkaz>`), ne přes ssh:

| rozkaz | co udělá |
|---|---|
| `pause` | úlohy uloží a vrátí, runner dál tepe a poslouchá, ale nic nebere; vydrží i restart |
| `resume` | bere zase |
| `restart` | runner se spustí znovu se stejnými argumenty; běžící úlohy jedou dál |
| `deploy <verze>` | nainstaluje balík kódu z úložiště a spustí se znovu |
| `stop <úloha>` | zastaví jednu úlohu; její zpráva se vrátí, tenhle stroj ji hodinu nebere |
| `drain` | úlohy uloží a vrátí, runner skončí (údržba) |

**Nový kód** (`lamac_api.py deploy`): všechny scripty se zabalí, ke každému souboru se zapíše sha256 do manifestu a balík jde do úložiště. Runner ho stáhne, zkontroluje každý soubor proti manifestu, postaví vedle novou složku `scripts`, zkontroluje ji, vymění ji se starou jedním přejmenováním a zkontroluje znovu; když něco nesedí, vrátí starou. Starší verze v úložišti slouží jako návrat zpět. Běžící úlohy dojedou se starým kódem, proto oprava měření jde jako `pause` → `deploy` → `resume`. Log každého runneru (posledních 200 řádků) je v úložišti, `lamac_api.py logs <stroj>`.

## Přehled

`scripts/lamac_prehled.py` je obrazovka, ze které se čte, co se děje. Jedno obnovení stojí 8 dotazů na API (dřív 368). Pořadí oddílů:

1. stroje podle počtu míst, pod každým jeho běžící úlohy: co počítají česky, pruh fáze, jak dlouho běží a kolik zbývá, a řádek „naděje“ (●●●● = úloha už něco říká o rukopisu);
2. čekající zprávy po rodinách, nedokončené checkpointy, které nikdo nepočítá, a zprávy v letu bez záznamu;
3. výsledky po rodinách: hrubá síla po jazycích, síto po řezech kola s nejlepšími programy nad jejich nulou;
4. teorie a jádra po kusech: z každé fáze nejlepší seed a verdikt kontroly a rukopisu;
5. na konci hotové úlohy, které čekají na zápis.

## Výsledky: od hotové úlohy k zápisu

`lamac_api.py collect-results` (z `data/`) projde frontu výsledků: checkpoint každé hotové úlohy zkopíruje z úložiště do `data/checkpoints/`, zprávu zapíše do `data/results_log.jsonl` a teprve potom ji z fronty potvrdí. Pak výsledek ověřím (výpis, kontrola prošla?, verdikt) a zapíšu podle protokolu (EXPERIMENTY, FAKTA, ZMENY). Nakonec `lamac_prehled.py --put-aside <úloha>`: nejdřív lokální kopie checkpointu, pak přesun do `data/checkpoints/zpracovano/`, a až potom smazání z úložiště. Úloha tím zmizí z přehledu.

## Jak se připojí nový stroj

Na Pi jeden příkaz vydá stroji jméno a token (`lamac_api_setup.py one --host <jméno>`). Na novém stroji (Debian nebo Ubuntu, Python 3.9 a víc, bez sudo) pak stačí jeden řádek, `curl … voynich_bootstrap.py | python3 - <jméno> <token>` (`scripts/lamac_bootstrap.py`). Script udělá sám, a při druhém spuštění jen aktualizuje:

1. nainstaluje uv do `~/.local/bin`;
2. zapíše přístupový soubor jen pro vlastníka;
3. stáhne balík kódu a zkontroluje každý soubor proti manifestu;
4. stáhne datový balík (texty jazyků, seznam programů) a zkontroluje jeho sha256;
5. `uv sync` (Python 3.14, jinak 3.13);
6. založí službu `voynich-lamac-queue`: pro běžného uživatele jako uživatelskou službu, která běží i bez přihlášení;
7. vypíše stav služby a konec logu.

Kdo stroj půjčuje: úlohy běží pod jeho běžným uživatelem s nejnižší prioritou, berou nejvýš tolik míst, kolik má stroj jader, a nechávají volnou paměť. `systemctl --user stop voynich-lamac-queue` je kdykoli bezpečné: rozpracované úlohy se uloží a dopočítají jinde.

## Poučení, která daly systému tvar

- **Kusy na hodinu.** První běhy teorie trvaly na jednom jádru dny a týdny (RemoteFox 15. 10.: „22 dní na nic čekat nebudu“). Teď je každá fáze × seed vlastní úloha a verdikt skládá přehled; hrubá síla a síto jsou střípky po stovkách.
- **Jeden runner = jedna služba.** Restart je zastavení a spuštění služby, nic se nezabíjí podle PID. Dva runnery na jednom stroji se pak navzájem nevidí a úlohy běží dvakrát.
- **Zprávy místo ssh.** Zastavit, pustit, nasadit kód, číst log a pády jde přes rozkazy v úložišti; ssh je jen na připojení stroje a ladění.
- **O hotovosti rozhoduje úložiště.** 15. 10. odpoledne runnery na třech strojích odškrtly 43 kusů teorií jako hotové podle ranních lokálních kopií. Teď platí jen checkpoint v úložišti a lokální kopii, o které úložiště neví, runner smaže.
- **Data mazat až po vyzvednutí.** Výsledek se potvrdí až poté, co je jeho checkpoint tady; z úložiště se maže až po zápisu.
- **Šetřit API.** Ráno 15. 10. stroje posílaly přes 80 dotazů za sekundu a API přestávalo odpovídat. Teď drží runner jedno spojení, tepe z vlákna jednou za minutu a checkpoint pošle nejvýš jednou za minutu.

**Soubory:** `scripts/lamac_queue.py` (runner), `scripts/lamac_api.py` (fronta, úložiště, řídicí rovina, výsledky), `scripts/lamac_api_setup.py`, `scripts/lamac_bootstrap.py` (připojení stroje), `scripts/lamac_prehled.py` (přehled), `scripts/lamac_deploy.py` (záložní nasazení, když řídicí rovina leží), `scripts/lamac_hruba_resplit.py` (dělení hrubé síly na hodinové střípky); obrázky `scripts/lamac_system_figures.py` → `images/lamac/`.
