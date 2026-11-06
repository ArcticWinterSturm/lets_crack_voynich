# 2026-11-06 seam_shape

```toml
jmeno = "seam_shape"
datum = 2026-11-06
co = "Tvar švu napasovaný na kolo (položka 9 plánu vlákna kola, navazuje na I288): funkce kroku jako tabulka, poslední jednotka napsaného kusu → místo řady (0–67), na které se namíří zobáček, nebo „nech polohu“ (pravidlo `wheel_rules` `aim:table`, gen pro každou jednotku včetně `a`, `i`, `n`, `ch`, `sh`, `q`, `171'`). Hledání tvaru švu (tabulka švu plantů psaných VM proti I145) mělo běžet jen pod tvrdými podmínkami: pokrytí slov f58r ≥ 0,90 (bez výplně nutná podmínka, I287) a ztráta písmen plantu ≤ 0,2. Napřed se ověřilo, jestli podmínku pokrytí nějaká tabulka vůbec splní."
otazka = "Dá se v prostoru krátkých programů položky 7 najít tabulka kroku, pod kterou program napíše f58r aspoň z 90 %? Jen tam má smysl hledat, jestli krok vyrobí tvar švu knihy."
mira = "Strop pokrytí každé knihy položky 7 (libovolná poloha u každého kusu, horní mez přes jakoukoli funkci kroku), menší ze stránek f58r a f66r. Pro 6 knih se stropem ≥ 0,90 a nejvyšším holým pokrytím f58r: pokrytí f58r pod tabulkou, kterou našlo hledání `search_table` s pokrytím jako fitness (start „nech polohu“ všude, 1 500 zkušebních tabulek, rodina zobáčku volná na odstavec, stav nesený přes slova, nenapsané slovo ho uvolní, jako I288). Vedle toho dolní mez ztráty přes všechny kroky a klíče: nejmenší váha 17 − n(T) nejvzácnějších tříd latiny přes polohy T, n(T) = kolik písmen poloha napíše."
nula = "žádná: bez výplně je pokrytí nutná podmínka (I283, I287); strop je horní mez, nula ho nesnižuje"
kontrola = "plant psaný VM pod tabulkou (latina v 17 třídách, bez výplně) touž mírou pokrytí 1,000 a VM ho přečte celý (test); tabulka „nech polohu“ všude = program bez kroku; kontrola hledání tvaru švu (zasazená tabulka, nula z rozdaných slov) je napsaná, ale neběžela: pod podmínkou pokrytí nemá hledání přípustný bod"
skript = "scripts/bruteforcers/short_programs/seam_shape.py (`bound`); operace scripts/bruteforcers/short_programs/wheel_rules.py (Rules.aim_table, table_keys, aim_targets)"
commit = "728a29a0"
verdikt = "ne v prostoru (mez pro 19 097 knih, hledání pro 6 ze 124 knih z prstence 1): q1–q4, 1–3 kroky, výstupy `item`, `sign` a pevné řezy"
vysledek = "V prostoru krátkých programů tabulka kroku f58r nad 0,90 nenapsala: 19 097 z 19 221 knih má strop pokrytí pod 0,90 pro jakýkoli krok; zbylých 124 (všechny `…+thread1+sign` nebo `unit`, výstup z prstence 1) meze nevylučují, u 6 s nejvyšším holým pokrytím našlo hledání tabulku nejvýš 0,59–0,67 (bez kroku 0,55–0,64), 118 nehledáno. Hledání tvaru švu se proto nepustilo."
fakta = ["I289"]
soubory = ["bound_run.txt"]
data_v_gitu = true
```

**Operace.** Po každém kusu se poloha T (místo řady, na které míří zobáček; 68 míst, čtyři rodiny zobáčku jako ve `wheel_rules`) nastaví podle tabulky: klíč je poslední jednotka kusu (29 jednotek vesmíru, každá svůj gen, i `a`, `i`, `n`, `ch`, `sh`, `q`, `171'` a lavice), hodnota je jedno z 68 míst řady, nebo „nech polohu“. Tabulka je jedna pro VM (čtení, zápis plantu) i pro pokrytí (`aim_targets`).

**Strop pokrytí** (19 221 knih položky 7, menší ze stránek f58r / f66r):

| strop ≥ | knih | z nich dolní mez ztráty ≤ 0,2 |
|---|---|---|
| 0,81 | 126 | 96 |
| 0,90 | 124 | 96 |
| 0,95 | 115 | 95 |

**Pokrytí f58r pod tabulkou** (6 knih se stropem ≥ 0,90 a nejvyšším holým pokrytím; hledání, ne důkaz: jeden start, 1 500 tabulek, jeden průchod souřadnicového vzestupu, nedokonvergovaný):

| program | bez kroku | tabulka | strop |
|---|---|---|---|
| `q1+find3+opposite+thread1+sign` | 0,641 | 0,673 | 0,993 |
| `q4+opposite+find4+thread1+sign` | 0,635 | 0,665 | 0,993 |
| `q1+find4+opposite+thread1+unit` | 0,630 | 0,660 | 0,957 |
| `q4+above+find4+thread1+sign` | 0,579 | 0,654 | 0,993 |
| `q3+find4+find3+thread1+sign` | 0,558 | 0,617 | 0,993 |
| `q3+find4+find3+thread1+unit` | 0,552 | 0,590 | 0,936 |

Krok přidá 3–8 bodů. Nalezené tabulky u většiny jednotek polohu nechávají a míří jen u několika z nich.

**Ztráta písmen (pozorování).** Programy z prstence 1 se stropem ≥ 0,90 píšou v jedné poloze nejvýš 14 ze 17 písmen (mez ztráty přes jakýkoli krok a klíč je pak 0,032). Na plantech tvaru f58r s náhodným klíčem ztratí 0,23–0,33 (nejlepší z 10 klíčů) až 0,42–0,49 (medián) písmen bez kroku a 0,31–0,47 / 0,38–0,53 se čtyřmi náhodnými tabulkami (sonda na `q4+opposite+find4+thread1+sign`, čtyři rodiny, mimo výpis). Programy `sign` z prstenců 2–4 mají strop 0,81 a pod krokem ztrácejí 0,21–0,29 (I288). Že se pokrytí a ztráta vylučují pro každý klíč, z toho neplyne.

**Co zůstává otevřené.** Krok řízený textem vyrobí šev o síle knihy (I288). Tvar švu se dá hledat až v prostoru programů, který f58r napíše (≥ 0,95). Takový zatím nemáme. Ze 124 knih z prstence 1, které meze nevylučují (95 z nich má strop ≥ 0,95 a dolní mez ztráty ≤ 0,2), se tabulka hledala jen u 6, a to nedokonvergovaně; zbylých 118 se nehledalo. Kód hledání (fitness = vážená korelace log2 liftu tabulky švu plantů s cílem, kontrola se zasazenou tabulkou a nulou z rozdaných slov) je ve skriptu jako `control`, pro takový prostor.

**Meze:** jen q1–q4, 1–3 kroky, výstupy `item`, `sign` a pevné řezy (bez `any`, rozpětí a delších programů); tabulka míří absolutně na místo řady podle poslední jednotky kusu (ne posun, ne celý kus, ne místo na kole: volba agentky); pokrytí pod tabulkou je výsledek hledání u 6 knih, ne horní mez; jeho čtení f58r, čtení podle kódu před T139. Že strop pokrytí ≥ 0,90 má jen 124 knih z prstence 1, se dalo zjistit z dat položky 7 předem, ještě před zadáním hledání.

**Soubory:** `bound_run.txt` (třídy latiny, strop proti mezi ztráty, pokrytí pod tabulkou se vstupy tabulek).
