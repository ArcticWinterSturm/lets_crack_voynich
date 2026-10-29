# Refaktoring scripts/ a data/: plán

Stav 29. 10. 2026. Manifest skriptů: [manifest_souhrn.md](manifest_souhrn.md) (data v `manifest.toml`). Manifest dat: [data_souhrn.md](data_souhrn.md) (D0), data v `data_manifest.toml` (přepočtený pro D1), mapa přesunu `data_moves.tsv`.

## Proč (RemoteFox 29. 10. 2026)

- „ve scripts je nablito na toplevelu stovky scriptu. chtel bych to rozdelit a strukturovat“
- „aby se v tom i ja vyznal a aby to i pro subagenty bylo jasne strukturovany a prehledny, aby se zahodil balast historie tohohle mesice“
- „rad bych se zacal trochu vic norit do kodu, zatim je to 100% vibecoded a architektonicky nam to trochu pada na hlavu“
- Boxy: „zadny agent nemusel vymyslet standardni komponenty a mohl je proste importovat“; nový lamač „importuje nacitani voynichstiny, pichne do toho svuj teorem overovac jako kod, pichne do toho progress bar a checkovani vystupu“.
- `analysis/`: „jedno misto kde jsou vsechny analyzy co delame modernima zpusobama nad mnou zvalidovanyma strankama … soucasny pohled formou kodu na voynicha“.
- Archiv: „to ze archiv prestane jit spustit je ok“.
- Testy: „chci aby agenti mohli pridat kod a spustit jen relativne maly subset testu co skonci pod pet minut“; „nema smysl pri pridani bruteforceru testovat znova nacitace abecedy … uz odladeny komponenty“.
- Data: „slozky po datumech ve kterych je jasny readme co to bylo, co to zmerilo, co je vysledek, mozna odkaz na script nebo bruteforcer“; `results/yyyy-mm-dd_jmeno/`, případně `results/yyyy-mm-dd_rodina/yyyy-mm-dd_jmeno/`; „data asi nemaj bejt v gitu. vysledky pokud jsou maly muzou byt“.
- VM a zdroje přepínají výklad abecedy (TODO T128, [zadání VM2](../vm/wheel_vm2_zadani_2026-10-29.md)); VM zůstává mimo box, na toplevelu `scripts/`.

## Cílový strom

```
scripts/
  lamac_queue.py        runner (systemd unity na strojích ho volají touto cestou)
  box/                  knihovna: sources, wheel, language, plaintext, score, control, report, memory, job, native
  bruteforcers/<jméno>/ lamač = README + ověřovač teorému; zbytek z box
  analysis/<téma>/      živé analýzy nad kanonem a jeho čteními
  wheel_vm/             VM (beze změny do VM2)
  pool/ figures/ tools/ glyphs/ plants/
  archive/ archive/analysis/   zamrzlý doklad, nespustitelný, README s řádkem na skript
tests/                  zrcadlí strom; agent pouští jen testy svého kódu
data/results/yyyy-mm-dd_jmeno/   README (co, míra, výsledek, skript, commit, FAKTA) + výpisy
```

## Rozhodnutí

| bod | rozhodnutí | proč |
|---|---|---|
| archiv | zamrzlý, nespustitelný; testy archivu do `tests/archive/`, pytest je nesbírá (RemoteFox: „testy asi můžeme přesunout do archivu taky, nemusíme je mazat“) | starý fakt se reprodukuje checkoutem commitu |
| importy | absolutní z kořene `scripts/` (`from box.language import lines`), každá složka balík, `PYTHONPATH=../scripts` beze změny | jedno pravidlo; žádné `PYTHONPATH` přes všechny složky (kolize jmen, skrytá struktura) |
| runner | zůstává na toplevelu | přesun = přepsat unity na strojích; samostatně po review (T130) |
| pool | balík nese všechny živé podsložky; mapa runneru s cestami; úloha bez prefixu = chyba (dnes spouští `lamac.py`, ten jde do archivu) | fail loud |
| odkazy v dokumentech | po každém přesunu se cesty (`scripts/X.py`, `data/…`) v dokumentech i `remotefox/` přepíšou podle manifestu (RemoteFox: „dokumenty i remotefox/ můžeš přepsat pokud jde o nějaké odkazy“); chybějící cíl = chyba buildu | agentky čtou markdown ze souborů, ne z webu: mapa jen v buildu by jim nechala staré cesty |
| `wheel_vm_power_merge` | zůstává ve `wheel_vm/` | `wheel_vm*` zamčené do VM2 |
| `verify_collect` | archiv | ověřuje jen checkpointy síta; obchůzka ve skillu se upraví |
| `fingerprints` | archiv | kanonická čtečka je `box.sources`; skill `voynich` (Kanon, bod 3) se upraví |
| výstupy | `data/results/…`; `checkpoints/`, `pool/`, `try/` zůstávají | píše do nich runner na strojích |
| testy | strom testů zrcadlí kód; skupina pod 5 min; celá sada při slévání do `main` | odladěné komponenty se znova netestují |

## Baterie analýz (cíl fáze 3a)

RemoteFox 29. 10.: „ty analysis scripty by mozna melo jit nejak pustit vsechny. vsechny vrati nejaky vysledky. collector vezme vsechny vysledky a dumpne je do dvou souboru analysis_results.toml pro vas a analysis.md pro me, ktery bude nekde ve strance. to je ten pohled statistikou a analyzama na voynich. kdyz zformujeme novou hypotezu o interpretaci abecedy, nebo udelame cisty prepis stranek s chybama, tak to proste pustime znova, prectem si vysledky a dal s nima pracujeme“.

- Smlouva: každá analýza `run(sources) -> Result`; `sources` = `box.sources` s volbou přepisu (jeho čtení / ZL / nový přepis) a profilu abecedy (T128). `Result`: otázka, pojmenovaná čísla, nula a kontrola (prošla / ne), verdikt slovem, FAKTA kód. Skript jde pustit i sám.
- Runner `analysis/run_all.py --transcription … --alphabet … [--fast]`; těžké analýzy přes pool.
- Collector: `data/results/YYYY-MM-DD_analysis_<přepis>_<abeceda>/analysis_results.toml` (agenti) a `analysis.md` (RemoteFox, na webu), s diffem proti minulému běhu: co se pohnulo a kam.
- Analýza s neprošlou kontrolou je v `analysis.md` označená, její číslo není fakt.
- Jeden seznam stránek, které nesou výsledky (jeden TOML, ne u každé analýzy; RemoteFox: „to spis asi jeden list, treba toml se seznamem mist. idealne bych se casem chtel spousty stranek zbavit, na druhou stranu kdyz to prepocitame, tak v soucasnosti je chci updatovat“): po běhu baterie se podle něj aktualizují; hypotézy na jeho stránkách jen s jeho potvrzením. Seznam je zároveň mapa toho, které stránky časem zrušit.
- `Result` a collector jsou komponenta boxu (fáze 2), lamače hlásí stejným tvarem.
- Dva druhy stránek (RemoteFox 29. 10.): **wiki** = jen současný stav, nanejvýš odkaz na staré (FAKTA, KARTA, SIFRA, smer, TODO, abeceda…; analýza kola časem taky); **výzkum a log** = postupné zápisy s historií (ZMENY, log, EXPERIMENTY, pokusy o kole), časem do archivu. FAKTA jako wiki: baterie přepisuje čísla u kódu na současná, historie hodnot je v EXPERIMENTY a v gitu; stažené zůstávají ve FAKTA ve vlastním oddílu dole (RemoteFox: „je to v podstate neco jako vedecka metoda … ty stazeny by mely byt nekde dole at to neprudi ale je ok tam mit stazeni“). Seznam stránek s výsledky nese pole `druh = "wiki" | "log"`.
- První běh nad jeho čteními přepočítá i tabulku švu (I145; RemoteFox: „prepocitej znova, mas pravdu“) a výsledek jde jemu dřív, než se cokoli přepíše.

## Web: direktivy a build jako balík

RemoteFox 29. 10. k synced blokům a datům v markdownu: „idealni by bylo neco jako synced blocks, co se nejak berou z canonical source a zobrazuji jinde“; „v markdownu specialni snippet code, co zpusobi vlozeni toml dat … aby to nemuselo byt jen jako tabulka, ale treba vizualizace co se rebuilduje na zaklade dat. ale nechci tim zpomalovat generovani webu kdyz se source nezmenil“; k návrhu „souhlasim, dobry napad“; build „klidne muzes taky nejak zrefactorovat … rozdelit vic na podmoduly“.

- Direktiva = fenced blok s info stringem: `include` (oddíl jiné stránky podle kotvy nadpisu = synced block; kanonické místo zůstává, kde je), `fakta`, `todo`, `teorie` (řádky z TOML), `results` (výsledky baterie / hlavička README výsledku, `view = …`).
- Renderer = modul s `depends(args) -> [cesty]` a `render(args, data) -> html`; vedle README výsledku smí ležet `view.py` (vlastní pohled).
- Cache: klíč stránky = sha markdownu + sha závislostí + sha kódu rendereru; beze změny zdroje se nic nepočítá.
- Fail loud: neznámá direktiva, chybějící kotva, neexistující kód = chyba buildu.
- `FAKTA.md` a `TODO.md` = úvod + direktiva; ručně se píše jen TOML. Agentky: stav se píše jednou na kanonickém místě, jinde `include`.
- `build_site.py` (2 756 řádků v jednom souboru) → balík (cache, dokumenty, direktivy a renderery, odkazy, galerie a skeny, náhledy, CLI) s README a testy po částech. Po fázi 1a (ta mění pravidlo odkazů v `build_site.py`).

## Data (manifest [data_souhrn.md](data_souhrn.md))

- 1 042 souborů a 60 složek: výsledky 764, job listy 132, vstupy 51, pool 48, err 30, odpad 9, cache 8. `results/`: 460 položek za 30 dní, 47 obalů rodin, 404 samostatných.
- Vstupy zůstávají na místě (48 má čtenáře, `ZL3b-n.txt` čte 87 skriptů); `input/` se nezakládá, dokud je čtenáři neberou přes `box.sources`.
- Odkazy: cesty v dokumentech i `remotefox/` se přepíšou podle manifestu (92 markdown odkazů, 1 368 cest v backtickách). Odkaz na chybějící cíl dnes build jen vypíše → bude chyba.
- Git (RemoteFox 29. 10.: „data asi nemaj bejt v gitu. vysledky pokud jsou maly muzou byt“, zúženo: „jo, přesně“): ven jen to, co roste nebo se přegenerovává — velké výsledky (práh listu 1 MB), mezipaměti, provozní snímky (checkpointy v gitu nejsou). Statické vstupy, které už v gitu jsou (skeny, `period/`, `plants/`, `kolo_pomucka`), zůstávají: historie se nepřepisuje, takže by `git rm --cached` nic neušetřil a klon by přišel o zdrojový materiál.
- Před změnou `.gitignore` musí `wt.py` linkovat do worktree i ignorované položky (dnes jen neverzované neignorované).
- Odpad (provozní snímky, `pytest_*` krom měření dob, 3 složky) smazat po výpisu nanečisto.
- Generátor a kontrola manifestu do `scripts/tools/refaktor/` (dnes mimo repo); před přesunem se manifest přepočítá (`data/` roste).
- **D1 (větev `data_d1`, 29. 10.):** 2 549 souborů a 18 složek do `data/results/` (694 běhů, 45 obalů rodin), README s hlavičkou u každé složky a katalog [data/results/README.md](../../../data/results/README.md); z gitu 1 516 souborů (68 MB: listy nad 1 MB a cache), statické vstupy zůstaly; vlna 3d a job listy se čtenáři (i přes f-string a konstantu modulu) zůstaly na toplevelu; odpad smazán. Po slití krok `data_move.py main` v hlavním stromu ([README nástrojů](../../../scripts/tools/refaktor/README.md)).

## Rohatka zdrojů

`tests/box/test_sources_only_door.py` (zdroje se čtou jen přes `box.sources`) dnes skenuje jen `scripts/*.py`; `scripts/tools/site/scans.py` a `scripts/tools/refaktor/` čtou ZL mimo její dohled a po fázi 3 by neviděla nic. Ve fázi 2: sken do hloubky (mimo `archive/`), výjimky pro nástroje jako pojmenované řádky s důvodem.

## Pořadí

1a archiv skriptů → balík `build_site` (direktivy, chybějící cíl = chyba) + přepis cest podle manifestů → D1 přesun dat (+ `wt.py`, `.gitignore`) → 1b (po verdiktu 3d a deployi runneru) → 2 → 3, 3a → 4.

## Fáze

| fáze | co | kdy |
|---|---|---|
| 0 | manifest skriptů ✔ (uzávěr 0 / 0); manifest dat | 29. 10. |
| 1a | archiv všeho, co nemá vytahovaná jména ani řezané hrany; README archivu; pravidlo v `build_site` | hned |
| 1b | vytažení jmen (`vytahnout`) do boxu (`box/job` z `lamac.py`, `box/wheel` z `geo_readback`…), zbytek do archivu | po verdiktu vlny 3d a po deployi opravy runneru (sha registrace `geo_readback3`) |
| D | data podle manifestu dat; D1 ve větvi `data_d1`, čeká na slití a krok `main` | po 1a (stejné dokumenty) |
| 2 | box: language, plaintext, score (tři floory → jeden, test parity na hotových checkpointech), memory, job, native, profil abecedy | po resetu 30. 10. |
| 3 | `analysis/`, `bruteforcers/`, `pool/`, `figures/`, `tools/`; mapa runneru; deploy | mezi vlnami |
| 3a | analýzy sjednotit na `box.sources` (jeho čtení, kde existují; RemoteFox: „tohle asi chce sjednotit a projet znova analýzy a pak updatovat dokumenty s měřeníma“): 23 z 55 čte text mimo box (21 jen `canon_alphabet` / `corpus` / `cipher_units` / `core_vocabulary`, 2 smíšeně; odhad z importů 29. 10.) → přepsat; pak všech 55 znovu, výstupy do `data/results/`, tabulka staré číslo → nové, změny do FAKTA, dokumentů a měření na jeho stránkách | po fázi 2 (box.language) |
| 4 | šablona lamače, README všude (oddíl „Jak to funguje v kódu“ [Bruteforceru](../bruteforcer.md#jak-to-funguje-v-kodu) přejde do README krabiček), skilly | nakonec |

Každá fáze ve worktree; slévá controller, po slití build v hlavním checkoutu, celá sada testů, kontrola uzávěru 0.
