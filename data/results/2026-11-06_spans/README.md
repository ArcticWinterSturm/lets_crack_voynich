# 2026-11-06 spans

```toml
jmeno = "spans"
datum = 2026-11-06
co = "Kus mezi dvěma nitěmi (položka 1 plánu vlákna kola): písmeno = znaky výstupního prstence mezi nití písmena a nití dalšího písmena, 1–10 znaků, bez výplně; operace VM `steps.Composer.span_book`, plant touž knihou, přísné čtení, kontrola a rodina programů q1–q4 na f58r a f66r."
otazka = "Píše kolo text tak, že písař opíše, co leží na výstupním prstenci mezi nitěmi dvou po sobě jdoucích písmen? Vidí to míra I281 na plantu a napíše některý program rukopis?"
mira = "dV = V(text) − V(atoms), dW = přečtená slova textu − atomů (I281) přes `scoring.score_program` s přísným čtením (registr slibu dalšího písmene); na rukopisu podíl slov, která program vůbec napíše (přísné ploché čtení, nejlepší tabulka odstavce), a plochý dW každého programu rodiny; žvatlání = podíl sousedních slov stejných a lišících se o jednu jednotku."
nula = "atoms (jednotky odstavce rozdané mezi jeho slova, týž kód a volnost); rodinová nula = nejlepší program rodiny na druhém rozdání atomů; na plantu falešné programy téže rodiny. Pokrytí je bez výplně nutná podmínka a nulu nepotřebuje."
kontrola = "Plant bez výplně (F = 0) psaný pravým programem `q3+thread4+arc_one`, tvar f58r, latina v 17 třídách, losy příznivý (1) a platný (11), čistě i se 4 % chyb písaře, ztráta písmen ≤ 0,2 na odstavec; pravda 1. z 5 podle dW i dV na všech 4 plantech."
skript = "scripts/bruteforcers/short_programs/spans.py, spans_check.py, spans_page.py; operace steps.py (span_book), čtení reading.py (read_walking)"
commit = "d5c9a435, 0e82764b, e4cd8c9c"
verdikt = "ne v prostoru: kratší cestou i jen po směru hodin, vstup q1–q4, 0–2 kroky, výstup prstenec 1/3/4"
vysledek = "Bez výplně musí pravý program napsat skoro každé slovo (plant 95–100 %); programy kratší cesty (`arc_one`, `arc_item`, `arc_next`, po 285) napíšou na f58r a f66r jen 3–13 % slov, takže žádný není pravý. Nezávisle: kratší cesta předpovídá 38–46 % sousedních slov lišících se o jednotku, f58r má 4,9 %, f66r 3,6 %. Jen po směru hodin neudrží mez ztráty (nejlíp 0,23 až 0,46 v nejhorším odstavci) a slovo by bylo souvislý úsek prstence, což má jen ~15 % slov rukopisu, stejně jako přeházené kolo; totéž platí pro `any`."
fakta = ["I283"]
soubory = ["spans_check_run.txt", "spans_loss_probe_run.txt", "spans_page_f58r_run.txt", "spans_page_f66r_run.txt", "spans_page_f58r_arc_item_run.txt", "spans_page_f58r_arc_next_run.txt"]
data_v_gitu = true
```

**Operace.** Písmeno najde své místo na řadě (pevná čtvrtina q1–q4) a natáhne se niť. 0–2 kroky ji převedou na výstupní prstenec 1, 3 nebo 4 (P-A). Písmeno napíše znaky výstupního prstence mezi svou nití a nití dalšího písmene, přes hranice položek, 1–10 znaků. Delší nebo prázdný kus znamená ztracené písmeno. Poslední písmeno slova je osa: `*_one` jeden znak za nití, `*_item` od niti do konce položky, `*_next` po niť prvního písmene dalšího slova. Směr je osa taky: `span_*` jen po směru hodin, `arc_*` kratší cestou (oblouk ≤ půl kruhu, čtený po směru hodin od dřívější niti; zdvojené písmeno opíše jeden znak za nití). Kniha je `[nastavení, 17, 18]`, sloupec = další písmeno. Plant i čtení stojí na téže knize. Přísné čtení (`spans.SpanWalk`) drží v registru slíbené další písmeno a jiné písmeno odmítne (FAIL). Slovo, které nepřečte, přeskočí jako skrytá písmena (`slip exact`). Volné čtení téže knihy (libovolný kus u písmene) čte cokoli, jako I262 (sonda na `q2+thread4+span_one`, mimo výpisy: plant 1,00, atomy 0,992).

**Jen po směru hodin.** Při pevné čtvrtině jde napsat jen dvojice písmen, kde niť dalšího leží ≤ 10 znaků po směru hodin za nití předchozího. Prstenec 1 má ~2,2 znaku na místo řady, prstenec 3 ~1,4, prstenec 4 ~0,85. Nejlepší příznivý los přes celé rodiny (119 / 285 / 285 programů) ztratí v nejhorším odstavci 0,46 (`span_next`), 0,33 (`span_one`) a 0,23 (`span_item`) písmen, mez je 0,2 (`spans_loss_probe_run.txt`). Slovo bez ztráty je navíc souvislý úsek výstupního prstence, nezávisle na nastavení, klíči i vstupu (i `any`). Agentka kola změřila na rukopisu, že takových slov je ~15 %, stejně jako u přeházeného kola (`~/.cache/kolo_pouziti_save/contiguous.py`, mimo repo).

**Kratší cestou: kontrola `arc_one` prošla** (`spans_check_run.txt`, pravý program `q3+thread4+arc_one`, F = 0):

| los | chyby písaře | ztráta po odstavcích | pravda dW / dV | falešné dW (4 programy) |
|---|---|---|---|---|
| příznivý 1 | 0 | 0,021 / 0 / 0,010 | +0,292 / +3 302 | −0,013 až +0,131 |
| příznivý 1 | 4 % | 0,021 / 0 / 0,010 | +0,287 / +3 220 | −0,019 až +0,137 |
| platný 11 | 0 | 0,072 / 0,109 / 0 | +0,341 / +3 997 | −0,019 až +0,019 |
| platný 11 | 4 % | 0,072 / 0,109 / 0 | +0,330 / +3 791 | −0,029 až +0,013 |

Pravda je 1. podle dW i dV ve všech čtyřech losech. Nejbližší falešné programy jsou příbuzná natočení prstence 4 (`q1+opposite+prev2+thread4`, `q1+opposite+find4`), odstup ~0,15 dW. Plant přečte 0,95 až 1,00 slov, atomy 0,62 až 0,71. Mez ztráty drží celá rodina s rezervou: nejlepší programy ztratí v nejhorším odstavci 0,03 až 0,14.

**Rukopis.** Bez výplně je pokrytí nutná podmínka: pravý program musí napsat skoro každé slovo, což plant dělá (0,95 až 1,00).

| stránka, osa | programů | slova napsatelná programem (medián / max) | atomy (medián) | plochý dW medián / max | rodinová nula max | žvatlání: stejná / o jednotku |
|---|---|---|---|---|---|---|
| f58r `arc_one` | 285 | 0,056 / 0,115 | 0,094 | −0,038 / −0,005 | +0,032 | 0,005 / 0,049 |
| f66r `arc_one` | 285 | 0,031 / 0,073 | 0,070 | −0,038 / −0,017 | +0,004 | 0,011 / 0,036 |
| f58r `arc_item` | 285 | 0,080 / 0,123 | 0,072 | +0,003 / +0,059 | +0,032 | |
| f58r `arc_next` | 285 | 0,072 / 0,134 | 0,088 | −0,021 / +0,016 | +0,032 | |
| plant `arc_one` (kontrola) | | 0,95–1,00 | 0,62–0,71 | +0,29 až +0,34 | | 0,003–0,024 / 0,38–0,46 |

Plný stupeň (4 nejlepší a 2 náhodné programy na stránku, `arc_one`) shodí levný filtr u všech 12 programů (f58r 4× `degenerate`, 2× `reads_too_little`; f66r 6× `reads_too_little`), latinka proto není.

**Co z toho plyne.** Kus mezi nitěmi s pevnou čtvrtinou píše malý slovník krátkých kusů z jedné čtvrtiny výstupního prstence. Rukopis tímhle slovníkem napsat nejde, program napíše 3 až 13 % jeho slov. Žvatlání, které hypotéza předpovídá, rukopis nemá (desetkrát méně sousedních slov o jednotku). Obojí platí bez klíče a pro f58r i f66r. Kladný plochý dW u `arc_item` (nejlepší +0,059) mění na nule nanejvýš tvar okrajů slov, na „ne“ nemá vliv, protože pokrytí zůstává 8 až 12 %. Poziční nulu proto agentka kola nechala nepouštět.

**Meze:** jen pevná čtvrtina q1–q4, 1–3 kroky, výstup 1/3/4, jedno nastavení na odstavec. `any` kratší cestou nezkoušené. Kontrola na jednom pravém programu ve 4 losech. `arc_item` a `arc_next` jen na f58r a jen levným stupněm. Ztráta po směru hodin je ze sondy před pravidlem zdvojeného písmene (ztrátu nesnižuje pod mez). Přísné čtení neumí skryté ztracené písmeno, slovo s ním se nepřečte.

**Soubory:** `spans_check_run.txt` (kontrola), `spans_loss_probe_run.txt` (ztráta po osách), `spans_page_f58r_run.txt`, `spans_page_f66r_run.txt` (rukopis `arc_one`), `spans_page_f58r_arc_item_run.txt`, `spans_page_f58r_arc_next_run.txt`.
