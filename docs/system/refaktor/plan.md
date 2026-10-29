# Refaktoring scripts/ a data/: plán

Stav 29. 10. 2026. Manifest skriptů: [manifest_souhrn.md](manifest_souhrn.md) (data v `manifest.toml`). Manifest dat: připravuje se.

## Proč (RemoteFox 29. 10. 2026)

- „ve scripts je nablito na toplevelu stovky scriptu. chtel bych to rozdelit a strukturovat“
- „aby se v tom i ja vyznal a aby to i pro subagenty bylo jasne strukturovany a prehledny, aby se zahodil balast historie tohohle mesice“
- „rad bych se zacal trochu vic norit do kodu, zatim je to 100% vibecoded a architektonicky nam to trochu pada na hlavu“
- Boxy: „zadny agent nemusel vymyslet standardni komponenty a mohl je proste importovat“; nový lamač „importuje nacitani voynichstiny, pichne do toho svuj teorem overovac jako kod, pichne do toho progress bar a checkovani vystupu“.
- `analysis/`: „jedno misto kde jsou vsechny analyzy co delame modernima zpusobama nad mnou zvalidovanyma strankama … soucasny pohled formou kodu na voynicha“.
- Archiv: „to ze archiv prestane jit spustit je ok“.
- Testy: „chci aby agenti mohli pridat kod a spustit jen relativne maly subset testu co skonci pod pet minut“; „nema smysl pri pridani bruteforceru testovat znova nacitace abecedy … uz odladeny komponenty“.
- Data: „slozky po datumech ve kterych je jasny readme co to bylo, co to zmerilo, co je vysledek, mozna odkaz na script nebo bruteforcer“; `results/yyyy-mm-dd_jmeno/`, případně `results/yyyy-mm-dd_rodina/yyyy-mm-dd_jmeno/`; „data asi nemaj bejt v gitu. vysledky pokud jsou maly muzou byt“.
- VM a zdroje přepínají výklad abecedy (TODO T128, [zadání VM2](../wheel_vm2_zadani_2026-10-29.md)); VM zůstává mimo box, na toplevelu `scripts/`.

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
| archiv | zamrzlý, nespustitelný; testy archivu smazat | starý fakt se reprodukuje checkoutem commitu |
| importy | absolutní z kořene `scripts/` (`from box.language import lines`), každá složka balík, `PYTHONPATH=../scripts` beze změny | jedno pravidlo; žádné `PYTHONPATH` přes všechny složky (kolize jmen, skrytá struktura) |
| runner | zůstává na toplevelu | přesun = přepsat unity na strojích; samostatně po review (T130) |
| pool | balík nese všechny živé podsložky; mapa runneru s cestami; úloha bez prefixu = chyba (dnes spouští `lamac.py`, ten jde do archivu) | fail loud |
| odkazy v dokumentech | `build_site` najde `scripts/X.py` podle jména v novém stromu (jména zůstávají unikátní, test to hlídá) | 3 438 cest se nepřepisuje, `remotefox/` se nedotkne |
| `wheel_vm_power_merge` | zůstává ve `wheel_vm/` | `wheel_vm*` zamčené do VM2 |
| `verify_collect` | archiv | ověřuje jen checkpointy síta; obchůzka ve skillu se upraví |
| `fingerprints` | archiv | kanonická čtečka je `box.sources`; skill `voynich` (Kanon, bod 3) se upraví |
| výstupy | `data/results/…`; `checkpoints/`, `pool/`, `try/` zůstávají | píše do nich runner na strojích |
| testy | strom testů zrcadlí kód; skupina pod 5 min; celá sada při slévání do `main` | odladěné komponenty se znova netestují |

## Fáze

| fáze | co | kdy |
|---|---|---|
| 0 | manifest skriptů ✔ (uzávěr 0 / 0); manifest dat | 29. 10. |
| 1a | archiv všeho, co nemá vytahovaná jména ani řezané hrany; README archivu; pravidlo v `build_site` | hned |
| 1b | vytažení jmen (`vytahnout`) do boxu (`box/job` z `lamac.py`, `box/wheel` z `geo_readback`…), zbytek do archivu | po verdiktu vlny 3d a po deployi opravy runneru (sha registrace `geo_readback3`) |
| D | data podle manifestu dat | po 1a (stejné dokumenty) |
| 2 | box: language, plaintext, score (tři floory → jeden, test parity na hotových checkpointech), memory, job, native, profil abecedy | po resetu 30. 10. |
| 3 | `analysis/`, `bruteforcers/`, `pool/`, `figures/`, `tools/`; mapa runneru; deploy | mezi vlnami |
| 4 | šablona lamače, README všude, skilly | nakonec |

Každá fáze ve worktree; slévá controller, po slití build v hlavním checkoutu, celá sada testů, kontrola uzávěru 0.
