# 2026-11-02 f58r_blind

```toml
jmeno = "f58r_blind"
datum = 2026-11-02
rodina = "f58r_blind"
co = "Slepé čtení prvního odstavce f58r na VM2: každý program VM2 pod každým nastavením odstavce, 75 dobových jazyků, kontrola se zasazeným textem před poolem"
otazka = "Přečte některý program kola, nastavený jednou na odstavec, f58r.1–15 do dobového jazyka lépe než totéž hledání na rozdaných atomech odstavce? Napřed: najde hledání zasazený text a jeho jazyk?"
mira = "Zisk jazyka nad nulou: log-věrohodnostní poměr jazyka L proti společnému modelu 75 jazyků na písmenech přečtených nejlepšími kandidáty (2 zobáčky × 17 startů), odstavec minus nula; z po jazycích přes rodinu. Holý zisk (skóre odstavce minus nuly pod společným modelem) vedle."
nula = "Atomy odstavce (místo slova s alternativami) rozdané mezi slova, stejný kód; u plantu jeho jednotky rozdané mezi slova."
kontrola = "Planty ve tvaru odstavce (latina a ENHG vynechané z modelů, náhodný program první vlny, 4 % lokálních chyb, F 0,1), negativ krokem +3 mimo prostor; každý na 6 programech se stejnými pohledy kolem pravého. Předpověď v hlavičce výpisů (box.control) před měřením."
skript = "scripts/bruteforcers/f58r_blind/f58r_blind.py"
skripty = ["scripts/bruteforcers/f58r_blind/f58r_blind.py", "scripts/bruteforcers/f58r_blind/f58r_blind_floor.py", "scripts/bruteforcers/f58r_blind/f58r_blind_power.py"]
commit = "0360dae3"
verdikt = "nerozhodnuto"
vysledek = "Kontrola neprošla: latinský plant má pravý program podle zisku jazyka 3. ze 6 (holý zisk +2 766 bitů, jazyk ne), ENHG 1. ze 6, ale s maorštinou a 0,00 písmen; negativ prošel. Samotný otevřený text latinského plantu (193 písmen) dá latině proti společnému modelu jen +3,0 bitu (spodní ocas: na 100 oknech po 193 písmenech medián +31,9, dno pro 10⁴ kandidátů +62, I258), ENHG +61,6. Rukopis se nečetl; do poolu ne."
fakta = []
soubory = ["f58r_blind_controls_run.txt", "f58r_blind_power_run.txt", "f58r_blind_cost_run.txt", "controls/", "probe/"]
data_v_gitu = true
vyplneno = "ručně (agentka f58r_blind, 2. 11. 2026)"
```

**Co se dělalo.** Lamač `scripts/bruteforcers/f58r_blind/` (README tam): prostor (živý lidský prostor 61 812 programů, vlna 1 bez sloupce znaků 864, Program 0 na vrstvě 1 144), nastavení na odstavec (start 17 × zobáček 68 [× D2 68], Program 0 start × natočení), varianta `reset` (kurzor po řádku zpět) a `flow`, všechna čtení slova jako minimální automat, dvoustupňové hledání, planty jako text úlohy, verdikt. Text: jeho čtení f58r (`box.sources`, sha `470f1744f345`), odstavec 1 = 15 řádků, 135 slov, 26 s víc čteními.

**Výsledek (nerozhodnuto, kontrola neprošla).** `f58r_blind_controls_run.txt`:

| plant | pravý program | pořadí podle zisku jazyka | jazyk vítěze | holý zisk pravého | písmena zpět |
|---|---|---|---|---|---|
| latina | human:4640 (12\|34, výstup prstenec 1, celá položka, zobáček, krok +17 po slově, místo 16 zobáček, značka e) | 3 ze 6 | manx | +2 766 | 0,00 (na pravém nastavení 0,378) |
| ENHG | human:121200 (12\|34, čtvrtiny po písmenu, protiznak glyf, výstup prstenec 1, celá položka, nit, místo 16 zobáček) | 1 ze 6 | maorština | +2 972 | 0,00 (na pravém nastavení 0,590) |
| negativ (krok +3) | human:5978 s krokem +1 přepsaným na +3 | – | – | +2 112 | nejlepší program 0,03 < 0,15: prošel |

Proč (`f58r_blind_power_run.txt`):

1. **Holý zisk nad nulou je shoda slov s kusy kola, ne čtení.** Programy se stejnými pohledy dostanou +2 300 až +3 300 bitů na plantu, který nečtou (sousedé pravého; u ENHG je soused 121212 nad pravým), a +1 644 až +3 385 na negativu (sonda s 20 nastaveními 1. 11.: +1 534). Na negativu přečte soused human:5980 0,24 písmen; prošel jen proto, že ho zisk jazyka dal na 5. místo.
2. **Bigram ve 17 třídách jazyk na jednom odstavci skoro nerozliší.** Samotný otevřený text latinského plantu: latina +3,0 bitu proti společnému modelu na 193 písmenech (1. ze 75); ENHG +61,6 na 161 písmenech (2. za `mhg`). Společný model 75 jazyků je skoro latinský.
3. **Čtení zpět vrací jen část písmen** i na pravém programu a nastavení: latina 0,378 s písařem / 0,642 bez něj, ENHG 0,590 / 0,696; pod společným modelem pak latina −45 bitů (28. ze 75), ENHG −16,5 (2.).
4. **Maximum přes 34 kandidátů × 75 jazyků dává šumové dno ~+35 bitů** (maorština, havajština na špatných startech), víc než signál ENHG na pravém startu.
5. **Ani „je to jazyk vůbec“ nerozliší**: pravý program latinského plantu čte text 0,695 bitu na písmeno nad rovnoměrným modelem, nulu 0,697; volnost čtení (cizí kusy, opakované položky) tvaruje řetěz písmen podle modelu.

Planty celými položkami prstence 1 navíc nemají tvar odstavce: 943 a 779 jednotek proti 579 (celé položky jsou delší než slova f58r; slovo nese ~1,2 až 1,4 písmene).

**První stavba míry** (`controls/first/`, kód před 0360dae3): jazyk jako nejlepší cesta pod každým jazykem. Neprošla taky: maximum přes skrytá písmena skluzů odmění ostrý model na čemkoli (složená vietnamština vyhrála každou nulu) a nula má víc skluzů než čtený text, takže latina pravého programu vyšla pod nulou (−109 bitů při holém zisku +2 665).

**Cena** (`f58r_blind_cost_run.txt`, odhad ze sondy `probe/`: 26 až 161 s na program na jednom jádře x86, paměť nejvýš 253 MB): celý prostor 14 581 jádro-hodin, první vlna (cena ≤ 4 u lidského prostoru bez `1|2|3|4` a `verbose`, vlna 1 a Program 0 do ceny 3) 13 409 programů, 431 jádro-hodin, 862 úloh po ~30 min (`data/f58r_blind_w1_jobs.txt`). Program 0 časově neměřený.

**Meze.** Planty jen ze dvou programů první vlny a na 6 programech kolem pravého, ne na celé vlně; profil legacy (`ch` = `ee`, `sh` = lavice); sonda rukopisu (`probe/`) změřena před opravou vah slov s víc čteními, slouží jen k času a paměti.

**Soubory.** `f58r_blind_controls_run.txt` (verdikt nad planty a sondou), `f58r_blind_power_run.txt` (anatomie neprošlé kontroly), `f58r_blind_cost_run.txt`, `controls/` (checkpointy a výpisy plantů nad 0360dae3), `controls/first/` (první stavba míry), `probe/` (3 programy části 0 rukopisu).
