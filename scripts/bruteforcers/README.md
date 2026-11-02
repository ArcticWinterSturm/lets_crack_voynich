# Lamače: `bruteforcers/`

Lamač = složka s README a ověřovačem teorému; zbytek (zdroje, kolo, kontrola, průběh, skóre) bere z `box/` (plán: [docs/distributed/refaktor/plan.md](../../docs/distributed/refaktor/plan.md)). Runner na strojích spouští lamač podle prefixu řádku úlohy (`lamac_queue.SCRIPTS`, cesta pod `scripts/`); `try` pustí hlavní skript sám z dočasné složky, takže lamač importuje svoje moduly absolutně z kořene `scripts/` (`from bruteforcers.geo_readback import geo_readback2 as g2`).

| lamač | co dělá |
|---|---|
| [geo_readback](geo_readback/README.md) | Čtení kola zpátky po geometrii (vlny 1 až 3): stroj píše slovo z kroků kola, čtečka ho čte zpět; úlohy poolu `geo_readback:`, `geo_readback2:`, `geo_readback3:`, verdikty vln (floory) a kontroly před během. |
| [f58r_blind](f58r_blind/README.md) | Slepé čtení prvního odstavce f58r na VM2: každý program VM2 pod každým nastavením odstavce, všechna čtení slova, 75 dobových jazyků; zisk jazyka nad nulou téhož kódu; úlohy poolu `f58r_blind:`. |
| [short_programs](short_programs/README.md) | Krátké programy (1 až 3 kroky písaře nad polem kola) nad f58r: čtení VM2 bez abecedy, rovnák najde záměnu, nastavení odstavců i čtení; zisk nad týmiž kusy bez pořadí; úlohy poolu `short_programs:`. |
| [label_readback](label_readback/README.md) | Čtení zpátky nad popisky (blok popisku = jeho řádek dvakrát); úlohy poolu `label_readback:`. |

`wheel_vm_power` (úlohy `wheel_vm_power:`) zůstává s VM na toplevelu `scripts/` (zamčené do VM2).
