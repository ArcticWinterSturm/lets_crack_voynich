# 2026-11-14 bench_letter

```toml
jmeno = "bench_letter"
datum = 2026-11-14
co = "Lavice jako nastavení: je vysoký znak v lavici písmeno, které čtenář vidí, tedy znak řady, na který se staví značka disku, a kus hned za lavicí jeho kus? Rodina dvou otočných disků z 13. 11."
otazka = "Je kus napsaný ve slově hned za lavicí ten, který postup píše se značkou disku právě na znaku z lavice, a ne na jiném znaku řady?"
mira = "Pro postup `dial_sweep.py` a otočný disk: kusy, které disk opisuje po svém písmenu, když jeho značka leží na některé kopii znaku řady (druhý disk kdekoli). Lavice je napsaná, když zbytek jejího slova začíná takovým kusem znaku z lavice (`k` místo 7, `t` místo 11, `f`/`p` místo 9); druhá podoba `--whole`: zbytek slova je takový kus celý."
nula = "Vysoké znaky lavic čtené jako jiné znaky řady: každé přiřazení tří různých znaků ze 17 trojici `k`, `t`, `f`/`p` (4 080 přiřazení); podíl přiřazení, která napíšou aspoň tolik lavic. Přes postupy: rozložení toho podílu proti rovnoměrnému a proti témuž s vysokými znaky rozdanými znovu mezi zbytky slov."
kontrola = "tests/analysis/test_bench_letter.py; zasazený text ne"
skript = "scripts/analysis/kolo/bench_letter.py"
commit = "viz git log"
verdikt = "slabé ne: znaky z lavic nejsou u žádného postupu a disku mezi nejlepším procentem přiřazení; bez zasazeného textu, platí pro rodinu dvou disků z 13. 11."
vysledek = "2 318 dvojic postup a disk (1 159 semínek), 53 lavic. Kus jako začátek zbytku slova: podíl ≤ 0,01 nemá žádná dvojice (rovnoměrně by jich bylo 23, s rozdanými znaky 2), ≤ 0,05 má 119 (116; 85), medián 0,604 (rozdané 0,712), nejmenší podíl 0,019. Kus jako celý zbytek slova: ≤ 0,01 žádná (rozdané 1), ≤ 0,05 má 27 (rozdané 69), 769 dvojic nenapíše žádnou lavici, nejmenší podíl 0,022."
fakta = ["I323"]
soubory = ["bench_letter_run.txt", "bench_letter_whole_run.txt"]
data_v_gitu = true
vyplneno = "ručně (zápis, 14. 11. 2026)"
```

**Otázka.** RemoteFox 14. 11. 2026 (chat agentky kola): „porad ignoujes cth a dalsi lavice; ty ti neco rikaj. nastaveni, jiny disk nez normalne, dalsi kvadrant, neco takovyho. chce to evalnout a pocitat s tim“. Čtvrtinu a disk zkoušel `dial_quarters` (`data/results/2026-11-14_dial_quarters/`); tohle je „nastavení“. V rodině z 13. 11. písmeno staví značku svého disku na svůj znak řady a opíše se kus; písmeno samo se nepíše. Lavice ukazuje vysoký znak, který je znakem řady. Je-li to písmeno, které je výjimečně vidět, pak znaky za lavicí ve slově začínají kusem, který jeho disk opisuje se značkou na tom znaku. I251 z 1. 11. nechalo čtení „v lavici je otevřený text“ otevřené; nad dnešní rodinou zkoušené nebylo.

**Verdikt: slabé ne.** Znaky, které v lavicích stojí, se od jiných trojic znaků řady neliší: u žádného z 1 159 postupů a žádného z obou disků nejsou mezi nejlepším procentem přiřazení. Kdyby vysoký znak v lavici byl písmeno některého z těch postupů, stálo by vlastní čtení u něj první ze 4 080. Zasazený text zkouška nemá a platí jen pro tuhle rodinu.

**Čísla** (53 lavic se znaky za sebou ve slově: `k` 15, `t` 23, `f`/`p` 15; 2 318 dvojic postup a disk; „rovnoměrně“ = kolik dvojic by takový podíl mělo při špatném čtení; „rozdané“ = vysoké znaky rozdané znovu mezi zbytky slov, jedno rozdání na dvojici):

Kus jako začátek zbytku slova (`bench_letter_run.txt`):

| podíl přiřazení aspoň tak dobrých | lavice | rovnoměrně | rozdané |
|---|---|---|---|
| ≤ 0,001 | 0 | 2,3 | 0 |
| ≤ 0,01 | 0 | 23,2 | 2 |
| ≤ 0,05 | 119 | 115,9 | 85 |
| ≤ 0,2 | 456 | 463,6 | 322 |
| ≤ 0,5 | 745 | 1 159,0 | 742 |

Medián 0,604, rozdané 0,712; 17 dvojic nenapíše žádnou lavici. Nejmenší podíl 0,019 (`14.4.101.18`, prstenec 4: 19 lavic z 53, nejvíc při jakémkoli přiřazení 23; píše `t` → `y` 10×, `t` → `dy` 3×).

Kus jako celý zbytek slova (`bench_letter_whole_run.txt`):

| podíl přiřazení aspoň tak dobrých | lavice | rovnoměrně | rozdané |
|---|---|---|---|
| ≤ 0,001 | 0 | 2,3 | 0 |
| ≤ 0,01 | 0 | 23,2 | 1 |
| ≤ 0,05 | 27 | 115,9 | 69 |
| ≤ 0,2 | 307 | 463,6 | 276 |
| ≤ 0,5 | 462 | 1 159,0 | 492 |

769 dvojic nenapíše žádnou lavici (podíl 1). Nejmenší podíl 0,022 (`0.4.111.50`, prstenec 3: 22 lavic z 53, nejvíc při jakémkoli přiřazení 27; `t` → `y` 10×, `k` → `y` 7×, `t` → `ey` 3×, `k` → `ey` 2×; s rozdanými znaky 0,031).

**Na slovech.** Nejlepší postupy píšou po `k` i po `t` tentýž kus `y` (a `ey`, `dy`); slova, kterých se to týká, jsou `chckhy`, `chcthy`, `shcthy`, `qocthy` (z výpisu lavic `data/results/2026-11-14_paragraph_start/paragraph_start_benches_run.txt`; výpisy téhle zkoušky jmenují jen kusy, ne slova). To je to, co říká výpis lavic (`data/results/2026-11-14_paragraph_start/`): co ve slově následuje, nezávisí na tom, je-li v lavici `k`, nebo `t`. Značka na místě 7 a značka na místě 11 by musely dávat tytéž kusy; na kole je dávají i jiné dvojice míst, proto vlastní čtení nevyčnívá.

**Meze.** Zasazený text ne. Rodina dvou disků s jedním až dvěma noži na disk, semínka z 13. 11.; druhý disk je volný, takže zkouška neříká nic o postupu, kde kus po lavici určuje poloha obou disků naráz. `p` a `f` čtené jako jedno místo řady (9), kterákoli kopie. Účinek lavice na další slovo zkoušený není (v téhle rodině poloha po slově další slovo neomezuje, I316).

**Příkazy** (z `data/`): `PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../scripts/analysis/kolo/bench_letter.py run --seeds ../scripts/dial_sweep_seeds.json > results/2026-11-14_bench_letter/bench_letter_run.txt`; totéž s `--whole` do `bench_letter_whole_run.txt`.
