# 2026-11-24 e_placeholder_repeat

```toml
jmeno = "e_placeholder_repeat"
datum = 2026-11-24
co = "Opakování I380 (S8: běh `e` jako zástup za nepsané sousedy v řadě f57v) beze změny registrace na půlkách jazyka A po stránkách střídavě a po rukách; a nová registrace předem pro variantu z místa, kde se I380 láme: `ch` je zápis znaku místa 16 a jeho nepsaný pravý soused `172` dovolí jedno `e` za `ch`"
otazka = "Drží řada f57v mezi nejlepšími přeskládanými řadami na obou půlkách A zvlášť a po rukách? Opraví pravidlo „za `ch` jedno `e`“, naladěné na lichých stránkách A, zlom v B a drží na sudých stránkách A, které nevidělo?"
mira = "Jako I380: V = podíl běhů `e` delších než mez z nepsaných sousedů v řadě (16=e, orientace left, součet stran), p = pořadí řady f57v mezi přeskládanými řadami. Varianta `ch`: `ch` je znak místa 16 (psaný), holé `e` je jen běh, mez za `ch` = jeho praví nepsaní sousedé (v řadě f57v `172`, tedy 1), ostatní jako I380."
nula = "přeskládání 17 míst řady na kruhu (stejný počet psaných a nepsaných), 5 000 losů (opakování), 2 000 (varianta `ch`); místo 16 se stěhuje i se svým pravidlem"
kontrola = "opakování: táž registrace (sha c0867ff3…, týž skript e_placeholder.py, nová hlavička 05:15:00Z), plant 9 z 10, negativy 0 z 10 a 0 z 10; varianta `ch`: nová registrace e_placeholder_ch (sha 01bc4831…, 05:19:40Z) s předpovědí zapsanou po ladění na lichých stránkách A a před během, plant (každý běh oříznutý na mez tajné řady s týmž pravidlem) p <= 0,01 v 9 z 10, negativy (neplantovaný text, běhy přesunuté v rámci slova) 0 z 10; obě prošly"
skript = "workbench/b0/2026-11-24_znak/e_placeholder.py (beze změny; nové sady textu jen v common.py), workbench/b0/2026-11-24_znak/e_placeholder_ch.py (explore, judge)"
commit = "viz git log"
verdikt = "I380 drží na obou půlkách A i po rukách (p 0,0018 a 0,0008), ale naslepo to není: hypotéza vznikla na celém A; mimo A (B) dál slabé. Varianta `ch` drží na sudých stránkách A (p 0,001) a v B zlepší V z 0,35 na 0,18 a p z 0,10 na 0,019, pod 0,01 ale nejde: slabé. Po rukách: drží ruka 1 (i s lavicí čtenou jako holý vysoký znak), ruce 2 a 3 ne; uvnitř ruky 3 drží A stránky a B ne, takže vazba jde s jazykem jako chování lavice, ale čtení lavice ji nevysvětluje: dvě vlastnosti jazyka A, zda jeden mechanismus, otevřené"
vysledek = "opakování, kanon 16=e left sum: liché stránky A V 0,110, p 0,0018 (9. z 5 000), opravené 0,006; sudé V 0,098, p 0,0008 (4. z 5 000), opravené 0,002; ruka 1 p 0,0018; ostatní ruce A (ruka 3, 2 stránky, 167 běhů) p 0,0006; 16=c: 0,0016 / 0,0006. Varianta `ch` (vybraná na lichých stránkách: V 0,094, p 0,0025 proti I380 0,110, 0,0020): sudé stránky A V 0,075, p 0,0010; B V 0,176, p 0,019 (I380 0,346, 0,099); jeho stránky V 0,175, p 0,010 (I380 0,288, 0,044)"
fakta = ["I380"]
soubory = ["halves_run.txt", "ch_tune_run.txt", "ch_judge_run.txt", "hands_bench_run.txt", "hand3_b_run.txt", "hand_pages_run.txt"]
data_v_gitu = true
vyplneno = "subagentka agentky kola (worktree znak_1124), 24. 11. 2026"
```

**Otázka.** Agentka kola po zápisu I380 (24. 11. 2026): I380 je první kladná vazba pořadí řady na text, ale hypotéza vznikla na jazyce A a registrace se opravovala, když už byla čísla rukopisu vidět. Než se na ni něco postaví, má ji zopakovat tatáž registrace na datech, která neviděla.

**Výsledek.**

- **Opakování beze změny** (`halves_run.txt`). Sha registrace je táž (c0867ff3). Řada f57v je mezi přeskládanými řadami:

  | sada | pořadí z 5 000 | p | opravené p |
  |---|---|---|---|
  | liché stránky A (57 stránek, 1 374 běhů) | 9. | 0,0018 | 0,006 |
  | sudé stránky A (57 stránek, 1 353 běhů) | 4. | 0,0008 | 0,002 |
  | ruka 1 | | 0,0018 | |
  | zbytek A (ruka 3, 2 stránky, 167 běhů) | | 0,0006 | |

  V je na obou půlkách 0,10 až 0,11, tedy předpověď V = 0 neplatí ani tady. **Naslepo to není:** kacířka hypotézu (řadu, nepsané znaky, orientaci left) vymyslela na celém A. Půlky ukazují, že vazba nestojí na několika stránkách, ne že by předpověděla neviděná data. Neviděná data jsou B a tam I380 zůstává slabé (p 0,099).
- **Varianta `ch` jako nová registrace** (`ch_tune_run.txt`, `ch_judge_run.txt`).
  - *Ladění*, jen na lichých stránkách A:

    | varianta | V | p |
    |---|---|---|
    | I380 | 0,110 | 0,0020 |
    | „`ch` = místo 16, za `ch` pravý soused“ | 0,094 | 0,0025 |
    | „`ch` = místo 16, left“ | 0,138 | 0,0070 |
    | „`ch` i `sh` = místo 16“ | 0,080 | 0,0030 |

    Vybrána předem vyslovená varianta jen s `ch`. V A pravidlo V sníží, ale nula s ním, takže pořadí řady se nezlepší.
  - *Soud*: na sudých stránkách A (ladění je nevidělo) p 0,0010, V 0,075. V B V 0,176, p 0,019; předpověď byla V 0,20 až 0,25 a p 0,02 až 0,10, takže V vyšlo líp, než se čekalo, a p na spodní hraně. Jeho stránky p 0,010.
  - B naslepo není: pravidlo vzniklo ze zlomu `ch_d` + `e` v B.

**Co s `ch`.** Čtení „`ch` je psaný znak místa 16 a za ním smí jedno `e` (soused `172`)“ odstraní nejčastější zlom v B a v A nic nezkazí. B se ale pod 0,01 nedostane: zbývá `sh_d` + `e` (748) a `t_d` + `ee` (258). Je to oprava jednoho zlomu, ne jazyk B.

**Proti výhradě v I380** (`2026-11-24_bench_choice`, `bench_row`: „`ch` jako zápis místa 16 nevyšlo, opravené p 0,27 až 0,39, drží v opačné orientaci než ostatní znaky“): nejde o rozpor, měří se jiná věc.
- Tady je orientace pevná a smíšená (left pro všechny znaky, za `ch` pravý soused), vybraná předem na lichých stránkách A, a p je pořadí bez opravy.
- S jednotnou orientací (`ch` = místo 16, left) vychází i tady hůř než I380 (liché stránky p 0,0070 proti 0,0020).
- Pravidlo tedy drží jen jako výjimka v opačné orientaci, přesně jak říká výhrada. Opravené p pro takovou výjimku by muselo započítat i volbu strany pro jeden znak, a to tu není.

Dál zkusit `sh` se svým místem (v A na lichých stránkách dalo 0,080 / 0,0030; v B je to druhý zlom) jako novou registraci s laděním na jedné půlce B a soudem na druhé.

## Po rukách, s lavicí podle ruky (doplnění)

Táž registrace (sha c0867ff3, `e_placeholder.py` beze změny). Lavice je čtená, jak se v ruce chová (`2026-11-24_bench_choice`, Doplněk 2): ruka 1 `cXh` = holý vysoký znak `X` (osa `X e`, protože vpravo `e` pohltí všechny ruce), ruce 2 a 3 `cXh` = `e X e`. Kanonické řádky jsou z `../2026-11-24_e_placeholder/e_placeholder_run.txt` (táž registrace).

| ruka | kanon: p (V) | lavice podle ruky: p (V) | pořadí z 5 000 (lavice) |
|---|---|---|---|
| 1 (jen A) | 0,0020 (0,103) | `X` 0,0014 (0,101); `Xe` 0,0010 (0,093) | 7.; 5. |
| 2 (B) | 0,19 (0,374) | `eXe` 0,10 (0,325) | 507. |
| 3 celá | 0,047 (0,320) | `eXe` 0,026 (0,291) | 132. |
| 3, stránky A (2 stránky, 167 běhů) | 0,0006 (0,120) | – | 3. |
| 3, stránky B | 0,053 (0,327) | `eXe` 0,023 (0,298) | 117. |

Kontrola prošla ve všech třech bězích (plant 9 z 10, negativy 0 z 10).

**Ukázka** (`hand_pages_run.txt`). Stránky vybrané předem: v každé ruce stránka s nejvíc slovy textu odstavců (ZL); ruka 1 `f101r` (227 slov), ruka 2 `f76r` (561 slov). Mez podle řady f57v (16=e, left, součet stran).
- `f101r`: 105 započtených běhů, 9 přes mez (0,086), s lavicí `X` taky 9. Zlomy: `ch`/`sh` + `ee` + `o` (`ycheeo`, `sheeol` f101r.4, `sheeor` f101r.6, `olcheeol` f101r.10; mez 1 od `172`), `oleeey` (`l` + `eee` + `y`, mez 2), `chees` (mez 0). Sedí `yteol` (`t` + `e` + `o`, mez 2), `qkeey` (mez 4), `cheey` (mez 2).
- `f76r`: 247 započtených běhů, 106 přes mez (0,429), s lavicí `e X e` 115 z 312 (0,369). Zlomy skoro jen `ch`/`sh` + `e` + `d` (86 + 9): `dshedy`, `shedy` (f76r.2), `chedy` (f76r.3). Sedí `qokeey`, `qokeed`, `okedy`, `qotedy`, `otedy`.
- Rozdíl dělá `-edy` za `ch`/`sh`. Ruka 1 ho skoro nepíše, ruka 2 ho píše pořád. Lavice na tom nic nemění, protože zlom je u `ch`/`sh`, ne u vysokého znaku.

**Jedna věc, nebo dvě?** Obě vlastnosti jdou s jazykem, ne s rukou: i uvnitř ruky 3 drží I380 na stránkách A (p 0,0006) a na stránkách B ne (0,053), stejně jako se tam lavice chová podle jazyka. Jedna ale druhou nevysvětluje. Čtení lavice podle ruky vazbu v ruce 1 nevytvoří (kanon 0,0020, `X` 0,0014) a v rukách 2 a 3 ji nedoplní (0,10 a 0,026). Zlom v B leží na `ch`/`sh` + `e` + `d`, ne u lavice.

**Verdikt:** dvě vlastnosti jazyka A, které jdou spolu (v A se `e` řídí sousedy v řadě a lavice stojí bez `e` vlevo; v B ani jedno). Jedna druhou nevysvětluje, takže zda jde o jeden mechanismus (jiný způsob psaní `e` v A), je otevřené. Mez: stránky A mimo ruku 1 jsou jen dvě (167 běhů, 25 lavic bez síly).

**Osy, které rozhodla subagentka (ne on):**
- půlky po stránkách střídavě v pořadí ZL (liché = 1., 3., … stránka A);
- „ostatní ruce A“ = ruka 3 (dvě stránky);
- varianta `ch` jen s `ch` (bez `sh`), orientace left kromě strany za `ch`;
- `e` v ní není znak řady;
- 2 000 losů nuly u nové registrace.

**Meze:**
- Opakování na A nemůže být naslepo, protože hypotéza vznikla na celém A.
- Varianta `ch` v B není naslepo, protože vznikla ze zlomů B. Naslepo je jen na sudých stránkách A, kde ale pravidlo skoro nic nemění.
- Bez deklarované síly (pravidlo na pořadí), takže „slabé“ v B není „ne“.
- `ch_tune_run.txt` vypsal skript před jedinou změnou textu výpisu (popisek „scored runs“ → „runs“; čísla jsou všechny běhy).

**Soubory:** (v této složce; skripty ve `workbench/b0/2026-11-24_znak/`) `halves_run.txt` (opakování I380 na půlkách a rukách A), `ch_tune_run.txt` (ladění na lichých stránkách A), `ch_judge_run.txt` (nová registrace, soud na sudých stránkách A a v B), `hands_bench_run.txt` (ruce 1 až 3 s lavicí podle ruky), `hand3_b_run.txt` (B stránky ruky 3), `hand_pages_run.txt` (ukázka f101r a f76r).
