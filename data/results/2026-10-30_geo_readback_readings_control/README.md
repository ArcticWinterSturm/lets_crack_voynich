# 2026-10-30 geo_readback_readings_control

```toml
jmeno = "geo_readback_readings_control"
datum = 2026-10-30
rodina = ""
co = "Kontrola T135: geometrické hledání čte všechna čtení slova (vlny 2 a 3, `--readings all`) proti pevnému čtení (`legacy`, `Page.canonical`)"
otazka = "When the true machine writes benches (e + X + e, X in k t p f s r d y) in another order than the first canonical reading takes them (a bench eet, sh d e e), does the fixed reading (legacy, waves 1-3 as they ran) lose the plant, and does reading every reading of a word (all) find it?"
mira = "Per reader (legacy, all), the true machine only: its excess over its batch's 10 dealt wheels on which it picks qokar, z = excess / sd of the dealt wheels, its rank by score among the keys of its batch on the real wheel, the letters it reads back (decode, latin17.letters_back); gain = excess under all - excess under legacy; misread = words whose written reading is not the first canonical reading of what the page shows."
nula = "the dealt wheels (10, conditioned on qokar as in the waves' power), read by the same reader"
kontrola = "box.control geo_readback_readings_control (registration of 30 Oct, the same rule, script and sources in all three runs): words of one reading read alike (|gain| <= 0.001), drawn plants above their dealt wheels under all (z >= 3), all reads them back (>= 0.15), all reads a letter plant of benches better than legacy (gain > 0), the shuffled text is not read back (<= 0.1)."
skript = "scripts/geo_readback_readings_control.py"
skripty = ["scripts/geo_readback_readings_control.py", "scripts/box/wheel/readback.py", "scripts/geo_readback2.py", "scripts/geo_readback3.py"]
commit = "42f2a517"
verdikt = "platí"
vysledek = "platí: pevné čtení slova plant s lavicemi v jiném pořadí zhorší, všechna čtení ho najdou. Plné planty vln 2 a 3, jednotka `letter` (A1, A2, C1, C2, C4): zisk `all` nad `legacy` na plantu se všemi lavicemi +190 až +863 bitů (kreslený jako rukopis +184 až +560), čtení zpět 0,33 až 0,43 → 0,34 až 0,54; text s jedním čtením na slovo čtou obě čtečky stejně (zisk 0, 7 ze 7); zamíchaná slova zpět 0,02 až 0,07 (náhoda). Jednotka `verbose` (A3, C3) už pod `legacy` brala nejlepší čtení: zisk −59 až −136 bitů, z 12,1 až 12,8 → 12,8 až 14,3."
fakta = ["I248", "I223", "I238", "I244", "I246", "I247"]
soubory = ["geo_readback_readings_control_run.txt", "geo_readback_readings_control_plantC3_run.txt", "geo_readback_readings_control_plantC4_run.txt"]
data_v_gitu = true
vyplneno = "ručně"
```

Kontrola opravy T135 (rozbor VM 30. 10., `docs/distributed/vm/vm1_rozbor.md`): jednotka `letter` geometrického hledání brala z každého slova jen první kanonické čtení (lavice vždy `eet`, `sh` vždy `d e e`; 85 z 287 slov f66r má víc čtení), proti kanonu „alternativy po výskytu“. Oprava `--readings all`: čtení slova jako minimální automat všech jeho čtení, cesty vážené knižními jednotkami (P(slovo | stroj) / P(slovo | kniha) se součtem přes čtení), `verbose` vážený průměr místo maxima, krok po slově a otočení o počet po třídách konce čtení; planty a Timm kreslené jako rukopis (e + X + e pohromadě lavicí s pravděpodobností 0,5).

Text plantu napsaný jednou ve čtyřech podobách: `written` (jedno čtení na slovo, jako planty vln), `drawn` (lavice s pravděpodobností 0,5), `benches` (každý takový běh lavicí), `shuffled` (benches s rozdanými slovy).

**Výsledek:** platí. Na plantech jednotky `letter` (A1, A2 vlny 2, C1, C2, C4 vlny 3) pevné čtení špatně přečte 34 až 104 slov a pravý stroj ztratí: zisk `all` +190 / +257 / +753 / +863 / +763 bitů na `benches`, +201 / +184 / +554 / +560 / +558 na `drawn`; čtení zpět na `benches` 0,38 / 0,33 / 0,39 / 0,43 / 0,39 pod `legacy` proti 0,41 / 0,34 / 0,48 / 0,52 / 0,54 pod `all`; pravý klíč je první pod oběma. `written` čtou obě čtečky stejně na všech 7 plantech (zisk 0). Zamíchaný text se nečte zpět (0,02 až 0,07), pořadí pravého klíče padá (3 až 141). Všech pět kontrol prošlo.

**Meze:** jednotka `verbose` (A3, C3) četla pod `legacy` už všechna čtení (maximum po buňkách): `all` (vážený průměr) tam dává méně bitů (−59 / −76 na A3, −84 / −136 na C3), ale vyšší z (12,8 → 14,3; 12,1 → 12,8); kontrola zisku ji po kouřovém běhu samotného A3 nekryje (zapsáno v registraci). Zamíchaný text má pod `all` přebytek vyšší než pod `legacy` (+54 až +294 bitů): slovník kola, který při přepočtu chytá Timmova podlaha kreslená týmž písařem. Model písaře (lavice s pravděpodobností 0,5, kalibrace na f66r: 134 lavic ze 240 běhů e + X + e) je agentčin. f66r se tu neměří; vlny 1–3 platí jen pro pevné čtení (mez u I223, I238, I244, I246, I247), přepočet vln 2 a 3 pod `all` (job soubory `data/geo_readback2f_*_jobs.txt`, `data/geo_readback3e_*_jobs.txt`, model ≈ 2 190 jádrohodin) čeká na rozhodnutí.

**Soubory:** [geo_readback_readings_control_run.txt](geo_readback_readings_control_run.txt) (plantA1–A3, plantC1–C2, lokálně), [geo_readback_readings_control_plantC3_run.txt](geo_readback_readings_control_plantC3_run.txt) a [geo_readback_readings_control_plantC4_run.txt](geo_readback_readings_control_plantC4_run.txt) (přes `try`; tabulka C3 hlásí „control failed“ jen proto, že kontrola zisku nemá v běhu se samotným plantem `verbose` žádný řádek). Skript [scripts/geo_readback_readings_control.py](../../../scripts/geo_readback_readings_control.py).
