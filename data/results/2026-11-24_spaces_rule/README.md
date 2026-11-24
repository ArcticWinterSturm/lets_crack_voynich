# 2026-11-24 spaces_rule

```toml
jmeno = "spaces_rule"
datum = 2026-11-24
co = "Mezera mezi slovy jako výstup pravidla nad proudem znaků: řádek slitý do proudu jednotek kanonu a nejjednodušší pravidla mezery vrací zpátky; totéž pravidlo na prstencích kola čtených dokola jako proud"
otazka = "Je mezera v textu výstup pravidla nad proudem znaků (pak „slovo“ není jednotka opisu z kola a nic se „nekrájí“), nebo nese vlastní informaci? RemoteFox 8. 11. 10:44 (`remotefox/loupani_obalky_teorie.toml`, L20): „voynichstina se da cela slejt dohromady, a nejaky relativne primitivni model umi obnovit mezery mezi slovy se skoro 100% uspesnosti“"
mira = "Přesnost a úplnost hranic slov a podíl slov vrácených celých (oba kraje nalezené, uvnitř žádná falešná hranice). Pravidla: (i) dvojice znak před · znak po, (ii) okno dvou znaků z každé strany, (iii) tři znaky z každé strany; mezera, kde ji učební text má ve víc než polovině mezer s tímž okolím, (ii) a (iii) ustupují na menší okno, když dané okolí neviděly aspoň dvakrát. Učí se na jedněch stránkách, měří na jiných."
nula = "Rukopis (ZL) s mezerami v každém řádku rozdanými znovu: týž proud, délky slov řádku v novém pořadí. Na prstencích: položky téhož prstence v novém pořadí (200)."
kontrola = "Týž kód na latině a na střední horní němčině (MHG) přepsaných do 17 tříd řady (`latin17.fold`) s jejich mezerami, a na latině jejími písmeny; po 35 tisících slov, učí se na jedněch blocích po 50 řádcích, měří na jiných. Kontrola prošla: jazyky ve 17 třídách mají úplnost pravidla dvojic 0,38 a 0,54, nula 0,003."
skript = "`workbench/b0/2026-11-24_zdi/spaces_rule.py measure | show | rings` (sonda, ne komponenta)"
commit = "viz git log"
verdikt = "platí z velké části: mezeru vrátí okolí dvou znaků s přesností 0,90 a úplností 0,88 (jazyky ve 17 třídách úplnost 0,38 až 0,78, nula 0,04 a níž); zbytek otevřený, není náhodný (`l` uvnitř slova, `y` před vysokým znakem, nejisté mezery přepisu)"
vysledek = "ZL, pravidlo dvojic 0,862 / 0,855, 68 % slov celých; okno 2+2 0,899 / 0,881, 74 %; f66r z papíru okno 0,904 / 0,922, 82 %; latina ve 17 třídách 0,735 / 0,378 (okno 0,808 / 0,649), MHG 0,723 / 0,544; nula 0,28 / 0,003. Nejisté mezery (`,`) pravidlo vrátí jen v 0,52. Falešná mezera za `l` uvnitř slova 0,187 mezer proti 0,032 průměru; hranice položek prstence 1 nejsou místem chyb (0,095 proti 0,129 u přeházených pořadí). Prstenec 1 jako proud: pravidlo klade mezery na hranice položek méně než na položkách v novém pořadí (0,53 proti 0,62, 197 z 200)"
fakta = ["I372"]
soubory = ["spaces_measure_run.txt", "spaces_show_run.txt", "spaces_rings_run.txt"]
data_v_gitu = true
vyplneno = "subagentka vlákna b0 (worktree `zdi_1124`), 24. 11. 2026; FAKTA zapíše agentka kola"
```

**Proč.** Inventura nosných předpokladů 24. 11.: všechny rodiny stojí na tom, že mezera je hranice jednotky (slova), a nikdo to nezkoušel shodit. RemoteFox 24. 11.: „nevim proc ti to bud kraji slova, nebo zpusobuje ze slova vypadaj jako voynichstina i bez krajeni“. Starý vzor `scripts/archive/analysis/found_spaces.py` a `space_info.py` (EVA, staré čtení: 94 až 96 % mezer ze dvou znaků z každé strany); tady v dnešním kanonu a s kontrolou jazyky.

**Text.** ZL, odstavce všech stránek (35 075 slov), stránky střídavě do dvou půlek, každá měřená pravidlem naučeným na druhé. Jeho čtení jen f49v (`remotefox/cteni`) a f66r (`papir_prepis.txt`, tj. `box.sources.f66r.lines("paper")`), měřené pravidlem naučeným na ZL bez nich. Jednotky kanonu z `box.sources` (první čtení slova): `ch`, `sh`, lavice a rodina `a` (`aiin`, `al`, `ar` …) po jedné jednotce. Zlom kresbou (`/`) dělí řádek na dva kusy; nejistá mezera (`,`) se počítá jako mezera a její úplnost je zvlášť.

**Výsledek** (`spaces_measure_run.txt`; přesnost / úplnost / slov celých):

| text | dvojice | okno 2+2 | 3+3 |
|---|---|---|---|
| ZL, dvě půlky stránek | 0,862 / 0,855 / 0,681 | 0,899 / 0,881 / 0,744 | 0,901 / 0,876 / 0,738 |
| jeho f49v | 0,924 / 0,768 / 0,652 | 0,862 / 0,853 / 0,720 | 0,860 / 0,842 / 0,697 |
| jeho f66r (papír) | 0,830 / 0,878 / 0,666 | 0,904 / 0,922 / 0,815 | 0,903 / 0,914 / 0,801 |
| nula: mezery rozdané znovu | 0,283 / 0,003 / 0,008 | 0,277 / 0,022 / 0,013 | 0,271 / 0,037 / 0,017 |
| latina, 17 tříd | 0,735 / 0,378 / 0,177 | 0,808 / 0,649 / 0,439 | 0,838 / 0,667 / 0,474 |
| MHG, 17 tříd | 0,723 / 0,544 / 0,307 | 0,848 / 0,762 / 0,588 | 0,862 / 0,776 / 0,613 |
| latina, vlastní písmena | 0,792 / 0,346 / 0,163 | 0,824 / 0,650 / 0,446 | 0,850 / 0,667 / 0,477 |

Platí z velké části: mezera v rukopisu je dána okolím znaků mnohem víc než v jazycích. RemoteFoxovo „skoro 100 %“ nevyšlo, je to 0,88 až 0,90. Nejisté mezery přepisu (2 463 čárek) vrátí pravidlo jen v 0,52: pravidlo váhá tam, kde váhá přepis.

**Pravidlo dvojic jako seznam** (`spaces_show_run.txt`, naučené na ZL bez f49v a f66r): mezera vždy za `aiin aiiin ain n an`, vždy před `q`; nikdy za `ch sh e i k t p f d o q` a lavicemi, nikdy před `e i n an`. Rozhoduje druhá strana za `y` (mezera před `q o ch d l sh s …`, ne před `k t air`), za `l` (před `ch o d sh q l r` a lavicemi, ne před `k y s t aiin e ar al …`), za `r`, `ar`, `al`, `s`.

**f66r ř. 5 a 6** (`f66r.54`, `.55`, papír): `qokeeody qokeody qokeody qokar sheky qokeeody okedy kodary` vrátí pravidlo dvojic celé až na `okedy kodary` → `okedykodary` (`y|k`). Řádek pod ním `… dyky chctho rotaiin` → `chcthor otaiin` (`r|o` je u pravidla mezera). Na f66r chybuje dvojice hlavně u `l` (`ol ar al` → `olar al`, `lshedy` → `l shedy`, `dalcheeeky` → `dal cheeeky`) a na konci řádku (`dard` → `dar d`, `ry` → `r y`).

**Tvar selhání** (ZL, dvě půlky; míra vynechané / falešné mezery na mezeru daného druhu): všechny 0,034 / 0,032; první mezera řádku 0,038 / 0,045; poslední 0,040 / 0,071; vedle lavice 0,025 / 0,007; `l` uvnitř slova – / 0,187; hranice dvou sousedních položek prstence 1 0,048 / 0,047, ale proti prstenci 1 s položkami v novém pořadí 0,095 proti 0,129 (179 z 200 má aspoň tolik), takže hranice položek prstence 1 místem chyb nejsou; prstence 3 a 4 také ne (147 a 108 z 200). Nejvíc vynechaných mezer: `y|k` 526, `y|t` 356, `l|k` 259, `s|o` 230; nejvíc falešných: `l|ch` 616, `l|o` 360, `l|d` 284, `l|sh` 254, `y|ch` 229.

**Prstence jako proud dokola** (`spaces_rings_run.txt`, pravidla naučená na ZL bez f49v, f66r a na jeho dvou stránkách; mezery vedle číslovaných znaků 169 až 172 se nehodnotí):

| prstenec | pravidlo | přesnost / úplnost hranic položek | nová pořadí: úplnost, pořadí s aspoň tolik |
|---|---|---|---|
| 1 | dvojice | 0,87 / 0,53 | 0,62 (0,47 až 0,75), 197 z 200 |
| 1 | okno 2+2 | 0,89 / 0,61 | 0,63, 151 z 200 |
| 3 | dvojice | 0,83 / 0,52 | 0,53, 135 z 200 |
| 4 | dvojice | 1,00 / 0,50 | 0,45, 53 z 200 |
| 4 | 3+3 | 1,00 / 0,53 | 0,44, 14 z 200 |

Hranice položek prstence 1 čte pravidlo jako vnitřek slova (souhlasí s I327); z prstence 1 složí `vsaly`, `okeesodsoefchees`, `shofolsar`, `dol shkeal`, `dy dasoksher`. Prstenec 4 slabě obráceně, prstenec 3 nic.

**Co z toho plyne.** Mechanismus, který napíše proud znaků jako voynichština, napíše i mezery; samostatný krok „krájení slov“ není potřeba. Mezera nese vlastní informaci jen na pár místech (`l`, `r`, `y` před vysokým znakem), kde i přepis váhá. Pokračování (místa selhání proti spojům kola): `../2026-11-24_joint_spaces/`.

**Meze.** Jedno čtení slova (první čtení kanonu), alternativy ne. Kanon dělá rodinu `a` jednou jednotkou, takže slovo má v průměru asi 3,8 jednotky a mezera je 23 % mezer (latina 15 %, MHG 21 %): podíl mezer ovlivňuje přesnost. Jeho čtení jen f66r z papíru a f49v; ostatní je ZL. Práh pravidla (polovina) a ústup okna (aspoň dvakrát vidět) jsou volba. „Malý n-gram“ je okno 3+3 s ústupem, ne jazykový model se Viterbim. Na prstencích je pravidlo naučené na textu a kolo není text: měří se, jestli hranice položek leží tam, kde text klade mezeru, ne jestli je kolo psané jako text.

**Soubory.** `spaces_measure_run.txt` (a, b), `spaces_show_run.txt` (c), `spaces_rings_run.txt` (d); sonda `workbench/b0/2026-11-24_zdi/spaces_rule.py`, pouštěná z `data/`.
