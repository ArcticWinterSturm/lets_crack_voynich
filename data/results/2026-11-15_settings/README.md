# 2026-11-15 settings

```toml
jmeno = "settings"
datum = 2026-11-15
co = "Natočení kola přečtené zpátky z každého slova zvlášť, bez vazby na sousedy: slova s nejvýš třemi způsoby v solveru bez programu (`box.wheel.ways`, kolo `12|3|4`, zapojení 1,2,2,0, až tři kusy při jedné poloze, lavice čtená jako holý vysoký znak), každý způsob s položkou, ze které je kus řezaný, a znaky, na kterých leží značky."
otazka = "Je stejný konec slov s různým začátkem (`tchedy`, `kchedy`, `pchedy`, `olchedy`) řezaný z jedné položky při jednom nastavení? Jsou slova s málo způsoby místa, kde polohu kola opravdu známe?"
mira = "Výpis slov seřazený podle konců; u každého způsobu kusy, položky a znak pod řezem."
nula = "žádná; výpis"
kontrola = "žádná; zasazený text ne. Test `tests/analysis/test_line_ways.py` (ř. 5 f66r: `qokeeody` a `qokeody` se liší jedním znakem `oteeody`)."
skript = "scripts/analysis/kolo/line_ways.py settings"
commit = "viz git log"
verdikt = "ne na obě otázky: stejný konec není jedno nastavení a slovo s málo způsoby většinou drží volný kus o jednom znaku, ne poloha kola"
vysledek = "126 slov s jedním až třemi způsoby (223 způsobů). 93 z nich má v každém způsobu kus o jediném znaku. Rodina `-chedy`: pět slov bere `ched` z `chedaiin` (prstenec 3) a `y` odkudkoli, dvě (`tchedy`, `pchedy`) `che` z `chety` a `dy` z `dydas` nebo `karody`."
fakta = ["I335"]
soubory = ["settings_four_pages_run.txt"]
data_v_gitu = true
vyplneno = "ručně (agentka kola, 15. 11. 2026)"
```

## Proč

Výpis `steps` ze 14. 11. ([lavice čtená skrz](../2026-11-14_bench_through/README.md)) říkal, že u 23 z 31 sousedních dvojic slov s nejvýš třemi způsoby jeden disk nestačí, a bez otočení vyšly jen tři dvojice. RemoteFox 15. 11. 2026 (chat agentky kola): „spravna otazka je proc je tenhle kus vyjimka, nebo jestli mame spravnou teorii ze“.

Ty tři dvojice jsou totéž slovo dvakrát (`qokeeody qokeody`, `qokeody qokeody`, `chokeey chekey`). Zbývalo se podívat, z čeho solver skládá slova, která mají stejný konec a jiný začátek, a jestli „málo způsobů“ znamená „známá poloha“.

## Co je vidět

Čtyři stránky v jeho čtení (f66r, f58r, f49v, f85r1). Zápis způsobu: `ched = before r3 chedaiin[a]` je kus `ched` z položky `chedaiin` prstence 3 před značkou, značka leží na `a`.

**Stejný konec není jedno nastavení.** Kolo položku s koncem `-edy` nemá, takže solver konec lepí:

| slovo | způsob |
|---|---|
| `kchedy` | `k` + `ched` z `chedaiin` + `y` (prstenec 4, řada nebo `okeey`) |
| `okchedy` | `ok` z `okey` nebo `okal` + `ched` z `chedaiin` + `y` |
| `okalchedy` | `okal` + `ched` z `chedaiin` + `y` z řady |
| `olchedy` | `ol` z `ofol` + `ched` z `chedaiin` + `y` z řady |
| `otchedy` (4×) | `ot` z `otey` + `ched` z `chedaiin` + `y` z `otey` |
| `tchedy` | `t` z řady + `che` z `chety` + `dy` z `dydas` |
| `pchedy` (2×) | `p` z řady + `che` z `chety` + `dy` z `karody` |

`tchedy` a `kchedy`, v textu sousedé lišící se jedním znakem, tedy solver skládá z úplně jiných položek. Proto mezi nimi „jeden disk nestačí“. O kole to neříká nic.

**Slovo s málo způsoby většinou není slovo se známou polohou.** 93 ze 126 slov má v každém způsobu kus o jediném znaku (`y`, `d`, `o`, `e`, `p`, `t` z řady nebo z prstence 4). Takový kus leží na kole na mnoha místech a slovo přišpendlí jen to, že zrovna jedno z nich sedí s ostatními dvěma kusy. Výběr „obě slova mají nejvýš tři způsoby“ ve `steps` tak nevybíral místa, kde polohu známe.

**Kde se poloha opravdu čte**, jsou slova ze dvou dlouhých kusů: začátek položky před značkou a konec jiné položky za značkou.

| slovo | začátek | konec |
|---|---|---|
| `qokeeody` (2×) | `qok` z `qokar` | `eeody` z `oteeody` |
| `qokeody` (4×) | `qok` z `qokar` | `eody` z `oteeody` |
| `shckheody` | `shk` z `shkeal` | `eody` z `oteeody` |
| `qoteeod` | `q` z `qokar` | `oteeod` z `oteeody` |
| `qokeol` | `qok` z `qokar` | `eol` z `lkeeol` |
| `qokchey` | `qok` z `qokar` | `chey` z `ofchey` |
| `qotcho` | `qo` z `qokar` | `tcho` z `tchor` |
| `chokeey` | `ch` z `chedaiin` | `okeey` celé |
| `cheeky` | `che` z `chety` | `eky` z `sheky` |
| `pchof` | `pch` z `pchchy` | `of` z `ofchey` |
| `sharam`, `ofaram` | `sh`, `of` | `aram` z `daram` |
| `odalaly`, `shekaly` | `odal`, `shek` | `aly` z `saly` |

Je to tvar ř. 5 (FAKTA I290): levá část jedné položky po značku a pravá část druhé od značky. `shckheody` je slovo s lavicí, které se s lavicí čtenou jako `k` píše stejně jako `qokeody`: jiný začátek (`shk` z `shkeal`), týž konec při téže značce.

## Co z toho plyne

- Výsledek `steps` na 31 dvojicích (14. 11.) neříká, že se kolo mezi sousedy hýbe víc disky. Říká, že solver skládá slova z volných krátkých kusů a každé jinak.
- „Slovo = dvě nastavení“ je v tomhle solveru totéž co „slovo ze dvou kusů“: kus z položky, která je na kole jednou, je nastavení (značka na jednom znaku té položky). Samo o sobě to není nový test; kolik slov dva dlouhé kusy napíšou, se měřilo 10. 11. (málo).
- Zůstává místo, kde se text od kola liší nejmíň, známé od 11. 11.: konec `-edy` / `-eedy` proti `-eody` / `-eeody` položky `oteeody`.

## Meze

- Jedno rozvržení, jedno zapojení, jedno pravidlo znaku pod značkou; všechno předpoklady solveru.
- Počet 93 ze 126 je spočítaný z výpisu (kus o jednom znaku kola v každém způsobu, `ch` a `sh` jako jeden znak), bez nuly; do 19. 11. tu stálo 94, přepočet při zápisu I335.

Spuštění (z `data/`): `PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../scripts/analysis/kolo/line_ways.py settings --pages f66r,f58r,f49v,f85r1 --wiring 1,2,2,0 --bench-as bare > results/2026-11-15_settings/settings_four_pages_run.txt`
