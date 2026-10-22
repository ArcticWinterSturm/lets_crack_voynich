# Lamač: co měří a co vyšlo

Stav k 22. 10. 2026, 16:50. Lamač je sada programů, které zkoušejí, jak by se kolem z f57v dalo šifrovat. Každé číslo se čte jen jako odstup od **nuly** (stejný kód na kole se zamíchanými texty nebo na zamíchaném textu) a platí jen tam, kde prošla **kontrola** (náš vlastní text zašifrovaný známým klíčem, který lamač musí najít naslepo). Pojmy jsou ve slovníčku na stránce [Šifra: co o ní odhadujeme](remotefox_sifra_zjisteni.md), jednotlivé rodiny pokusů na stránce [Rodiny pokusů s kolem](../docs/rodiny/README.md). Starší znění téhle stránky je v archivu ([k 15. 10. 16:40](../docs/archiv/remotefox_bruteforcer_2026-10-18.md), [před ním](../docs/archiv/remotefox_bruteforcer_2026-10-15.md)).

## Kde jsme

- **Předpoklad.** Kolo z f57v je šifrovací pomůcka, text nese obsah. Šifra smazala, jak slova na sebe navazují; zůstal šev (konec slova → začátek dalšího, otisk stavu kola) a stavba slova (začátek, jádro, koncovka). Úkol je napasovat je na kolo a rukopis přečíst.
- **Čtení rukopisu.** Lamače čtou rukopis v abecedě jednotek ze sdílené knihovny (`canon_alphabet.unit_readings`), podle [kanonu abecedy](remotefox_abeceda.md): slovo se skládá z kroků kola; `ee` jsou dvě `e`; znak v lavici je `e` + znak + `e` ve všech třech pořadích; lavice s `s`, `r` nebo `d` má devět čtení; rodina `a` je jedna jednotka; holé `c` je `e`, nebo načatá lavice; `k`/`t` a `p`/`f` zvlášť (`p`/`f` sloučené jen parametrem). Všechna čtení slova jsou alternativy, slovo bere to, které kolo složí. Přepis často plete `r` a `s`; `rs_hook=True` čte holé `r`/`s` jako obojí a měření, kde na nich něco stojí, ho uvádějí vedle.
- **Dekóduj hrubou silou** ([hrubá síla](../docs/rodiny/hruba_sila.md)). Každý program kola je celý stroj; hledá se klíč a otočení, pod kterými se rukopis čte jako jazyk. Stupeň 1 (`lamac_hruba.py`) krátkým žíháním řadí všech 111 859 programů v 9 jazycích, stupeň 2 (`lamac_hruba_read.py`) čte vítěze naplno a vypisuje přečtené stránky.
  - Skóre s2 částečnou šifru nevidí (I140): všech 20 rodin s2 je slabých a nic nevylučuje. Skóre s3b (zisk jen na napsaných kusech) kontroly s částečnou šifrou tvaru rukopisu prošlo pro všechna tři pravidla otočení (I141).
  - Otočení jednou na stránku, s3b: **ne** (bez homofonů, pokrytí ≥ 0,4; max +0,145 pod prahem +0,15; I143).
  - Otočení z posledního znaku předchozího slova, s3b: **dojelo, nic nečte.** Nula s3b měla tři vady (jeden los, obsazení buněk při převládajícím kusu, uvíznuté žíhání), proto verdikt bez ní ([výpis](../data/hruba_family_verdict_run.txt), [podle zisku](../data/hruba_family_verdict_gain_run.txt)): (A) nejlepších 20 programů na rodinu a jazyk přečtených proti textu se zamíchanými slovy: „čitelné“ programy čtou kaši a zasazená částečná šifra práh většinou nepřejde, takže A je na ni slabé; po přeřazení podle samotného zisku 0 z 93 nových programů stránky; (B) π-nula (20 permutací míst řady): zasazené programy projdou v 106 ze 108 případů, programy rukopisu 22 ze 180 a 27 z 244 nových se ziskem v tisícinách bitu, jak čeká náhoda výběru. FAKTA řádek zatím není.
  - Skóre s3c: nula drží obsazení buněk přesně, průměr přes 5 losů, program, jehož nula se od něj nedostane, je „neměřitelný“; bez nuly zamíchaných slov, která jen snižovala pořadí a pravému plantu brala 15 až 45 % zisku. Kontroly prošly ([výpis](../data/hruba_s3c_check_run.txt)); na rukopisu změří otočení na stránku u ~71 % programů, indikátor u 44 až 73 %, předchozí slovo jen u ~1 %. Indikátor + krok a stránka s pokrytím 0,2 až 0,4 se skórem s3c **čekají na řadě**.
  - Pravidlo prevring (22. 10.): poslední jednotka předchozího slova se hledá na prstenci 1, 3 nebo 4 nebo na řadě přes háček `r`/`s`, každé místo je alternativa (`s` a rodina `a` na kole stojí; že se po nich kolo neotočí, byl předpoklad kódu prevword, ne RemoteFoxe). Kontrola prošla, ale skóre s3c na rukopisu změří jen nepatrnou část programů, stejně jako u předchozího slova: **nepuštěno**, dokud skóre neumí měřit. Otáčení podle napsaného znaku má změřit solver s naučeným pohybem (níž).
- **Měkký solver nad kolem** (`solver_kolo.py`): skrytá poloha na prstenci 2 pod každým slovem, krok k po slově, rámy vázané na to, co kolo ukazuje. **Krok k po slově: ne** ([I147](../docs/EXPERIMENTY.md#mekky-solver-nad-kolem-krok-k-po-slove-i147)): kontrola najde zasazený krok při F 0,5, při F 0,3 ne; stopa v ruce 2 (náskok 0,003 až 0,010 bitu na slovo nad zamíchaným kolem) se ve variantě s hlavou ze švu nezopakovala (pravé kolo 8. až 13. z 20), nejlepší k 34 je násobek 17 i u zamíchaných kol. **Solver s naučeným pohybem** (`solver_kolo_motion.py`) se pohyb neurčuje předem, ale učí: M1 jedna tabulka posunů, M2 tabulka podle poslední jednotky předchozího slova, M3 pohyb mezi glyfy; ve vývoji.
- **Síto strojů** (zužuje hrubou sílu; `scripts/sieve_grammar.py`, `scripts/sieve_targets.py`). Stroj z gramatiky lidských operací: vstup (prstenec a zrno) · 0 až 2 pohyby nebo úpravy kusu · výstup, nad tím pravidlo otočení; podmínky jsou zjištěné vlastnosti rukopisu změřené v hrubé abecedě, kterou sdílí rukopis i text stroje. Patro 1 (bez klíče) a patro 2 (podmínky na vygenerovaném textu, 9 z nich prošlo kontrolou se zasazenými stroji). Pilot ([výpis](../data/sieve_pilot_run.txt)): patro 1 odřízne 21,8 %, patro 2 72,4 % zbytku, skoro celé přes šev; **přežije 21,6 %** (340 z 1 576). Aritmetika z pilotu: gramatika 3,3 × 10⁷ strojů → 8,4 × 10⁶ po patrech 1 a 2, pořád ~3,8 × 10⁴ jádro-dní hrubé síly. Patro 3 (podmínky závislé na klíči) se dělá; hrubá síla programy gramatiky zatím neumí číst.
- **Šev jako podmínka.** Tabulka švu jako filtr programů bez klíče nezúží nic: tvar řádků švu, který program vyrobí, závisí na klíči. Jako podmínka na textu, který stroj s klíčem vygeneruje, zužuje (síto, podmínka M1).
- **Rozbal a prosívej** ([kostra kola](../docs/rodiny/kostra.md)). Jeden postup pro celou knihu, mění se jen nastavení kola; každá volba je parametr. Kontroly pater 1 až 3 v abecedě jednotek prošly (I139); patro 1 se vynechává.
  - Patro 2, míra v2, malá mřížka, skupina 2 až 4: nic měřitelného (pokrytí ≤ 0,4665 < 0,5; I142).
  - Patro 2, míra v3: `k2c23copy4wholernearest` **ne** (p 0,83; I144); zbylé díly (311) dojely bez nálezu nad náhodu. „Nic“ z v3 je ale **slabé**: zarovnání stránek na vlastní nastavení je na odložené půlce slov horší než jedno společné nastavení (pravé kolo 2,69 až 2,93 proti 1,50 až 1,58 bitu na rozsekané písmeno, [výpis](../data/kostra_page_setting_check_run.txt)); odlehlá hodnota `signs2sign` při kroku 0 (d −0,392) dělá volné nastavení po stránkách, ne šev ani otisk stránky ([výpis](../data/kostra_identity_check_run.txt)).
  - Patro 2, míra v4 (`kostra_sieve.py`): pravé kolo proti 19 nulovým kolům na témž textu, stránka dostane vlastní nastavení jen tehdy, když zkrátí popis, takže nikdy nevyjde hůř než jedno nastavení. Kontrola prošla (zasazený krok i krok 0 v 5 z 5 švů, [výpis](../data/kostra_p2v4_check_run.txt)); zamíchaný zasazený text ale vystoupí taky (správné zařízení se pozná ze složení kusů), proto se každý kandidát ověří na zamíchaném rukopisu. Patra 2 a 3 v4 **čekají na řadě**.
  - Skupina `word`: vnitřní kontrola na zasazeném textu nic nepřečte, hotové díly nic nevylučují.
  - Patro 4, nápis na f66r, Rosetta v kanonu (rodina `kostra_p4c`): RemoteFoxových 1 920 čtení latinky, cíl v jednotkách kanonu (`o t e e e o d aiin | e e t y | y k e e s e e e m`), za kolem substituční tabulka 12 párů z prstenců 1 a 3, nejvýš jedna písařská chyba (špatný kus, vynechaný kus, uklouznuté otočení). Kontrola prošla: zasazený nápis nalezen 168 ze 168 bez chyby i s chybou, vzorek rukopisu 0 z 256 ([výpis](../data/kostra_p4s_canon_check_run.txt)). **Běží**: prvních 91 ze 4 006 dílů (153 660 konfigurací) nápis nesložilo. Staré běhy p4, p4v a p4s četly cíl před kanonem, jejich 0 je slabá.
- **Rám je stav, jádro je obsah** ([rodina](../docs/rodiny/ram_stav.md), `scripts/lamac_ramstav.py`). `cap1` (jádro = jedno písmeno): kontrola prošla, rukopis v 9 jazycích −0,019 až +0,011, **ne**; `cap2`, `unit`, `frame` kontrolou neprošly. FAKTA řádek zatím není.
- **Šev a krok** (měření, která zužují hrubou sílu). Tabulka švu v abecedě kola: silné švy drží a zostří se, skupiny značek I90 12 ze 14 (I145). Krok +1 po řadě mezi začátky sousedních slov: **ne**; skrytá poloha bere k = 13, nerozhodnuto (I146).
- **Slabé, přepočítává se** ([audit](../data/remeasure_audit_2026-10-21.md)). Kolo, kde písmeno je jedna položka a kolo se otočí jen se stránkou nebo řádkem, a příbuzné rodiny četly rukopis před kanonem nebo stály na lamači před opravou 15. 10.:
  - stroj podle teorie v deseti jazycích (I123; čtení nad EVA);
  - jádro slova jako písmeno nebo slabika (I121);
  - rozsekat slova na kusy kola, otočení společné na řádku, i s tabulkou deseti postupů na slovo (I125, I126; sloučený korpus, čekání na 100 % rozsekání);
  - síto přes všechny programy (I122, I124, I127; převod před kanonem), zastavené; týž směr luští hrubá síla (I143);
  - nápis na f66r kostrou (I130, I131; cíl s řezanou rodinou `a`), přepočítává ho `kostra_p4c`.
  - Kolo, které se otáčí během psaní, 36 statistikami síta: **slabé** (I128). Nápis na f66r z `u en mue clef` Rosettou: **ne** (I129, na vadách auditu nestojí). Brány a testy tvaru (I133 až I138): **staženo** (FAKTA N20 až N25).

## Co je v plánu

Z `TODO.md` a z toho, co čeká na řadě. Každá položka: co se zkusí, ke které větvi patří, stav.

- **Rosetta f66r v kanonu, `kostra_p4c`** (rozbal a prosívej): **běží**; verdikt až po všech 4 006 dílech.
- **Indikátor + krok a stránka s pokrytím 0,2 až 0,4, skóre s3c** (dekóduj): kontroly prošly, **čeká na řadě**.
- **Prevring** (dekóduj): kontrola prošla, **zaparkované**, dokud skóre na rukopisu neumí měřit; úlohy připravené.
- **Solver s naučeným pohybem** (M1, M2, M3; dekóduj): otáčení podle posledního napsaného znaku, nula = zamíchaná kola. **Ve vývoji.**
- **Síto strojů, patro 3** (zužuje): podmínky závislé na klíči, pak čtení programů gramatiky v hrubé síle. **Ve vývoji.**
- **Kostra, patro 2 a 3 mírou v4** (rozbal a prosívej): **čeká na řadě**; druhá vlna (podoba A, skupiny 2, 3, 4, 1, širší mřížka) podle toho, co vystoupí; skupina `word` až po opravě vnitřní kontroly.
- **Práh pro homofony** (dekóduj): plant s homofony dává +0,145, těsně pod +0,15 (I143); ověřit na víc programech. **Navrženo.**
- **Krok po řadě k = 13** (zužuje): změřit pod nulou, která drží šev i řádek (`scripts/seam_row_step.py`). **Navrženo.**
- **Přepočty z auditu, priority 1** (dekóduj): vstup teorie (I123), solver (I125, I126), kolo jako pravidla (I116), řada jako abeceda (I109), nastavení znakem (I100), klíč podle stavu (I113 až I117), jádro (I121). **Čeká.**
- **Programy `first1` / `last1`** a **otočení po každém písmenu** (dekóduj): stejnou cestou, kontrola napřed. **Navrženo.**
- **Nastavení kola na řádek podle značky f66r + krok** (dekóduj): souhlas RemoteFoxe je, kód není. **Čeká.**
- **Rosetta na dalších řezech**, **f66r s otočením zvlášť na každý řádek**, **jazykový soudce pro f66r**, **otisky jako soudce síta se stavem**, **pevná tichá písmena na nápisu**, **zbylé testy z auditu lamačů**, **kolo jako malý program**: **navrženo**, bez změny.

## Jak to funguje v kódu

### Tok dat

```
data/ZL3b-n.txt ─ corpus ─┬─ word_parts (začátek, jádro, koncovka)
                          ├─ canon_alphabet.unit_readings (abeceda jednotek: všechna čtení slova jako alternativy)
                          └─ metrics.measured (38 měr) · fingerprints.measure (otisky)

f57v_prstence.tsv ─ lamac_kolo.load_rings ─ wheel_programs.Wheel ─┬─ Program → Wheel.run(prog, položka, otočení) → kus textu
                                                                   └─ kostra.Device(Skeleton) → tabulky kusů pro každé nastavení

data/period/*.txt ─ language_model.Language (trigramy, lexikon, held-out)

šifruj dopředu:    francouzština ─ lamac_sito.encipher ─ text ─ brána druhů ─ 36 měr ─ proti rozsahům B a proti nule (zamíchané kolo)
dekóduj pozpátku:  rukopis ─ lamac_hruba (stupeň 1: každý program krátce žíhaný, skóre s3b / s3c, pořadí) ─ lamac_verdict (top programy rodiny: čtení proti zamíchaným slovům, π-nula míst řady) ─ lamac_hruba_read (stupeň 2: vítěz, plné luštění, přečtené stránky)
                   rukopis ─ lamac_ramstav (jádra slov pevným klíčem, rám = stav) ─ Language.bits ─ proti nule (jádra zamíchaná uvnitř ruky × předního rámu × místa v řádku)
                   rukopis ─ solver_kolo (skrytá poloha na kole pod každým slovem, krok k, rámy jako to, co kolo ukazuje) ─ zisk nad volným modelem ─ proti zamíchaným kolům a nulám se švem
                   rukopis ─ solver_kolo_motion (táž skrytá poloha, pohyb mezi slovy naučený: M1 / M2 / M3) ─ tabulka posunů (ve vývoji)
                   rukopis ─ lamac.Job / lamac_kolo.WheelJob (žíhání klíče a otočení) ─ Language.bits ─ proti nule
                   nápis f66r ─ f66r_stateful_wheel / kostra_inscription / kostra_inscription_subst (hledání klíče s omezeními, tabulka párů, písařská chyba) ─ počet skládajících konfigurací ─ proti nulám
                   rukopis ─ reverzni_solver / lamac_solver (slovo → otočení, která ho napíšou) ─ řádky se čtením ─ proti nulám
rozbal a prosívej: kostra_fingerprints (patro 1) ─ kostra_unwind / kostra_sieve (patro 2, míra v3 / v4) ─ kostra_alphabet (patro 3), vše v abecedě jednotek
                   každé patro čte checkpoint patra pod sebou a měří jen konfigurace, které nechalo stát
zužuj:             sieve_grammar (stroj = vstup · pohyb / úprava · výstup + pravidlo otočení) ─ patro 1 bez klíče ─ patro 2 podmínky na vygenerovaném textu ─ proti cílům sieve_targets (rukopis v hrubé abecedě, s tolerancí)

jednotka práce:    jeden řádek argumentů skriptu (střípek programů, kus konfigurací, fáze × seed)
                   → checkpoint data/checkpoints/<úloha>.json → souhrn přes úlohy → verdikt → FAKTA
```

### Moduly

| modul | vstup → výstup | kdo ho volá |
|---|---|---|
| `corpus` | `data/ZL3b-n.txt` → slova jako tuple glyfů; `lines(layers, kind, hands, language)` řádky odstavců, vrstvy `careful`, `merged` a další | `metrics`, `fingerprints`, `kostra`, `reverzni_solver`, `f66r_stateful_wheel`, `seam_constraints` |
| `word_parts` | slovo → (začátek, jádro, koncovka) podle pevných seznamů `PREFIXES` (`qo o q d y s`) a `ENDINGS` (`edy dy y aiin ol ar …`, nejdelší napřed) | `lamac_sito` (druhy koncovek a rámů), `lamac_jadro`, `reverzni_solver`, `kostra` |
| `canon_alphabet` | slovo přepisu → abeceda jednotek (`unit_readings`): `UNIT` řeže slovo na jednotky (rodina `a` `ain`, `aiin`, `air`, `ar`, `al`, `am` jedna jednotka); `ch` → `e e`; `ckh`/`cth`/`cph`/`cfh` → lavice s `k`/`t`/`p`/`f` ve všech pořadích (`tee`, `ete`, `eet`); `sh` → lavice s `s`, `r` nebo `d` (devět čtení); holé `c` → `e`, před holým vysokým znakem i načatá lavice s ním; `k`, `t`, `p`, `f` zvlášť, `f` → `p` jen s `merge_pf`; `rs_hook=True` čte holé `r` a `s` jako obojí (přepis je plete), výchozí vypnuto; `g` → `m`, holé `h` → `e`, `j` → `d`, `b` → `i n`, `u` → `an`. Starší `to_wheel` (`t` → `k`, `f` → `p`, jedno čtení) zůstává jen pro síto | `fingerprints`, `lamac_hruba`, `kostra`; `to_wheel`: `lamac_sito`, `sito_check`, `sito_stateful`, `seam_constraints` |
| `lamac_kolo` (`kolo`) | `f57v_prstence.tsv` → `load_rings()`: čtyři prstence, každá položka s obloukem; `CLICK` = 360/68 stupně, `TURNS` = 17 poloh řady; `WheelJob` | `wheel_programs`, všechny lamače kola |
| `wheel_programs` | `Program(start k1–k4, cesta 1 ≤ 2 tahy, výpis 1, cesta 2?, výpis 2?, spoj cat/or)`; `Wheel.run(prog, položka, otočení)` → kus textu nebo `None`; tahy `below above opposite quarter facing next prev twin`, výpisy `whole half1 half2 sign first2/3 last2/3 proj_above proj_below`; `distinct()` sloučí programy se stejnou tabulkou (111 859 v prvním seznamu, 631 256 ve druhém) | `lamac_sito`, `lamac_hruba`, `reverzni_solver`, `lamac_solver`, `f66r_stateful_wheel`, `kostra` |
| `lamac.Job` | fáze (kontrola / rukopis × bez kola / se stavy / nuly) × seed; `anneal` žíhá klíč znak → 0 až 3 písmena pod `Scorer`; checkpoint po fázi, `verdict` slovem | `lamac_jadro`, `lamac_slovo`, `lamac_jednotky`, `lamac_slozeny`, `kostra_anneal` |
| `lamac_kolo.WheelJob` | `lamac.Job` s žíháním kola: `anneal_wheel` hledá otočení po stavech a jeden klíč; každý třetí tah prohodí dvě písmena klíče (`SWAP_SHARE`, `swapped`), start klíče podle četností (`frequency_key`); zahodit smí nejvýš čtvrtinu znaků, které v textu jsou (`lamac.allowed`) | `lamac_teorie`, `lamac_hruba`, `lamac_prstenec3` |
| `kostra` | `Skeleton` (kruh, řez, rodina, výpis, dosah, čtení, kdy se točí, krok, šev, prázdné písmeno, skupina, `p`/`f`, `r`/`s`, `q`, podoba) → `Device`: pro každé nastavení a položku vstupního kruhu kus nebo `None`, `stateful`, `writing`, `always`; `steps(device)` = kroky 0 až N − 1, u zařízení, které se otočením nemění, jen krok 0; `encipher` (otevřený text do rozvržení stránek rukopisu); `Unwinder` rozvine slovo na kandidátní položky písmen se švem odvinutým; `item_em`, `align_by_coverage`, `align_pages` (v4: start z nejlepšího společného nastavení, stránka odejde jen za kratší popis); nula `shuffled_device` | patra `kostra_fingerprints`, `kostra_unwind`, `kostra_sieve`, `kostra_alphabet`, `kostra_inscription`, `kostra_inscription_variants`, `kostra_inscription_subst`, `kostra_anneal`; `kostra_p2v2_join` |
| `lamac_hruba` / `lamac_hruba_read` | stupeň 1: program × střípek × jazyk → záznam se skórem `--score s2` / `s3` (tag `s3b`) / `s3c` a pořadím rank = min(zisk, zisk − zisk na zamíchaném textu) (u s3c bez zamíchaného textu jen zisk), pravidlo otočení `coverage` / `indicator` / `prevword` / `prevring --in-ring X`, `--min-cover` / `--max-cover`; stupeň 2: jeden program → klíč, otočení a přečtené stránky | `canon_alphabet`, `fingerprints`, `lamac_kolo`, `wheel_programs`; volají ho `lamac_hruba_rank`, `lamac_hruba_resplit`, `hruba_s3b_family_check`, `hruba_s3b_cells_check` |
| `lamac_verdict` / `hruba_family_verdict` / `hruba_family_verdict_gain` | pojmenované programy rodiny → (A) druhý stupeň na textu a na textu se slovy zamíchanými přes řádky, podíl písmen ve slovech lexikonu, „čitelné“ nad mediánem + 3 MAD rodiny; (B) zisk na pravých místech řady proti 20 permutacím míst, klíč žíhaný znovu; planty v obou | verdikt rodin s3b bez nuly s3b |
| `seam_ring_place` | poslední jednotka slova hledaná na prstenci 1, 3, 4 nebo na řadě (i přes háček `r`/`s`) → odhadnutelnost první jednotky dalšího slova z místa, I75 a I81 v kanonu; strana pravidla prevring bez klíče | `lamac_hruba.input_places` bere jeho vstupy |
| `hruba_s3b_cells_check` | program + argumenty úlohy → buňky, které program plní, a kolik míst drží; pro K losů nuly `regrouped_cells` plněné buňky, odchylka od obsazení programu a zisk proti průměru losů | ruční kontrola kandidátů s3b |
| `lamac_ramstav` | rukopis → jádro a rámy každého slova (`canon_alphabet.unit_readings`), posloupnost jader → žíhaný klíč jádro → písmeno pod `lamac.Scorer`; varianty `cap1` / `cap2` / `unit` / `frame`; nula jádra zamíchaná uvnitř ruky × předního rámu × místa v řádku; `--check` zasadí text jazyka do skutečných rámů | samostatné; `solver_kolo` bere jeho řez slova |
| `solver_kolo` | řádky rukopisu → skrytý Markovův model: poloha na prstenci 2 (68 stavů) pod každým slovem, krok k po slově se skluzy, emise prvního a posledního kusu rámu vázaná na položky kola (řada, prstenec 1, po otočení r i 3 a 4), varianta Bs s hlavou ze švu (poslední jednotka slova), EM; zisk nad volným modelem proti 19 zamíchaným kolům a nulám se švem a místem v řádku; `summary --variant` | samostatné (I147) |
| `solver_kolo_motion` | týž model, přechod mezi slovy naučený: posun d o w(d) nebo skok; M1 jedna tabulka, M2 tabulka pro každou poslední jednotku předchozího slova (stažená k společnému pohybu), M3 pohyb mezi glyfy; EM ze startů na každém posunu | samostatné, ve vývoji |
| `sieve_grammar` / `sieve_targets` | gramatika strojů (vstup 12 × 0 až 2 z pohybů 8 a úprav 43 × výstup 12, pravidlo otočení 7 × k 0 až 16) → text stroje; `sieve_targets` měří podmínky M1 až M27 na rukopisu v hrubé abecedě (lavice `e`+X+`e` jeden symbol, alternativy kanonu splynou) po rukách, svazcích a půlkách s tolerancí; patro 1 bez klíče, patro 2 podmínky na textu přes mřížku F | samostatné (pilot) |
| `lamac_sito` | program × řez × jazyk → záznam: druhy koncovek a rámů, `inside`, `null_inside`, `gain`, `known_share`; `shuffled_wheel` (texty každého prstence zamíchané mezi jeho oblouky) je nula celé rodiny | `sito_check`, `sito_stateful`, `lamac_hruba`, `reverzni_solver`, `lamac_solver`, `f66r_stateful_wheel`, `kostra` |
| `f66r_stateful_wheel` | programy kruhu 2 a 4 s cestami do 5 tahů × pravidla otáčení (`rules_for`) × start → konfigurace, pod kterými latinka dá přesně nápis (hledání klíče s omezeními, klíč se nevyčísluje) | `lamac_f66r` (kusy), `sito_stateful` (pravidla otáčení), `kostra_inscription` (cíle) |
| `reverzni_solver` / `lamac_solver` | slovo rukopisu → masky otočení, při kterých ho postup napíše z kusů; řádek → průnik přes jeho slova; žebřík volnosti; `lamac_solver` = jeden střípek stupně 3a/3b se svými nulami a kontrolou | samostatné |
| `metrics` | text (odstavce → řádky → slova) → `measured(text, known)` 38 měr; `ranged` říká, které mají rozsah | `lamac_sito`, `sito_check`, `sito_stateful`, `fingerprints`, `kostra` |
| `fingerprints` | text → `measure` deset otisků; `distance` proti referenci; `readings`, `read_word`, `piece_readings` dají čtení slova nebo kusu, s `alphabet="units"` přes `canon_alphabet.unit_readings` | `kostra_fingerprints`, `sito_stateful`, `kostra`, `kostra_inscription`, `lamac_hruba` |

### Detektory jazyka a míry

**`language_model.Language(group, fold)`.** Učí se na textech `data/period/<group>_*.txt`, bez diakritiky, přes skládání abecedy (`medieval`: `v w` → `u`, `j y` → `i`, `k` → `c`, `z x` → `s`). Posledních 10 % slov se nikdy neučí (`HELD_OUT`), nebo se drží stranou celý jeden soubor (`held_out_from`).

- `ioc(stream)`: index koincidence, součet n·(n − 1) přes symboly děleno N·(N − 1); pořadí nevidí.
- `bits(stream)`: průměr −log₂ p na symbol, p = 0,6 · trigram + 0,3 · bigram + 0,1 · unigram, každý s přičtenou jedničkou. Jazyk vychází kolem 2 až 2,5 bitu, zamíchaný proud týchž písmen nad 4. Mezery nepotřebuje.
- `segment(stream, min_len=5)`: Viterbi řez proudu do slov lexikonu (slova trénovacího textu s aspoň 2 výskyty, cena slova −log₂ jeho četnosti, symbol mimo lexikon 12 bitů); vrací podíl symbolů ve slovech lexikonu délky aspoň 5. Drahé, jen pro kandidáty.
- `control(n, rng)`: okno n symbolů textu drženého stranou, materiál pro kontroly.
- `threshold(score, stream, rng)`: 5% kvantil skóre přes 100 zamíchání téhož proudu. Lamače práh nepoužívají, verdikt dává nula.

**`lamac.unigram_entropy(lang)` a cena zahození.** −Σ p · log₂ p přes četnosti písmen jazyka. `lamac.Scorer` počítá bity na **znak** rukopisu: všechna písmena, která znak dá, pod trigramy `Language`; znak, který nedá nic, stojí přesně tuhle entropii, tedy jako písmeno, které nic nepředpovídá (s cenou na písmeno lamač zahodil skoro vše a nechal `se`, `et`). Navíc cena za popis klíče: buňka s víc písmeny nebo zahozený znak log₂(písmen) jednou na buňku a půl písmene za buňku stavu, která se liší od nejčastější buňky téhož znaku. Kontrola `lamac.Job`: zasazený klíč, bity do 0,25 nad čistým textem a zisk aspoň 0,10 nad nulou; rukopis „ano“ jen se ziskem aspoň 0,10 a nad dvojnásobkem rozpětí nul, „ne“ pod 0,05 nebo v rozpětí nul.

**36 měr síta (`metrics.measured`, `lamac_sito`).** `metrics.measured` dá na vrstvě `careful` 38 měr (délky slov, opakování, šev, informace na znak, slova knihy …). Síto staví rozsahy znovu v abecedě kola z textů B, B1 a B2 (`lamac_sito.reference_of`: minimum až maximum, rozšířené o rozpětí) jen pro míry, které rozsah mají (`metrics.ranged`): to je 36. `metrics.inside` spočítá, kolik jich padne do rozsahu; „words found in B“ je podíl zašifrovaných slov, která jsou slovy knihy. Před měřením brána `lamac_sito.gate`: víc než 2× tolik druhů koncovek nebo rámů jako kniha = ven, napsáno méně než 30 % textu = ven, méně než 0,2× druhů = zdegenerovaný program. Klíče dva náhodné a jeden podle četností, platí ten, jehož počet rámů je nejblíž knize. Nula: tentýž program a klíč na `shuffled_wheel`, verdikt je zisk = `inside` − `null_inside`, nikdy holý počet. Rukopis sám 36 ze 36.

**Otisky mechanismu (`fingerprints`).** Deset čísel, která stroj nechá v textu bez ohledu na jazyk: bity švu nad zamícháním v blocích řádků, `q` po `-y`, vysoký znak po `-y`/`-n` proti `-l`, šev přes konec řádku, drift třídy A po řádku, drift `t` proti `k`, totéž uvnitř třídy, `t` podle běhu třídy, barva odstavce podle třídy A a podle `e`. Abeceda kola, ale `t` a `f` zůstávají zvlášť. Reference: stránky B v 8 skupinách po kroku, průměr a směrodatná odchylka přes skupiny. `distance` = odmocnina průměru z² přes otisky; otisk, který text mít nemůže, má |z| = 10. Míra pro síto se stavem i pro patro 1 kostry.

**Patro 1 kostry (`kostra_fingerprints`).** Bere 8 z 10 otisků (bez `q` po `-y`, které kolo nepíše, a driftu `t` uvnitř třídy). Text: stará francouzština zašifrovaná konfigurací do rozvržení stránek skupiny 0, 3 náhodné klíče, platí nejbližší. Práh: rukopis sám proti sobě, největší vzdálenost skupiny od reference ostatních skupin (B nejvýš 2,00). Konfigurace je blízko (stojí) nebo daleko; daleko vylučuje jen tam, kde prošla kontrola větve: zasazená konfigurace musí v 8 nových pokusech zůstat pod svým prahem. Síla (kolik z 8 jiných kroků a kroku 0 kontrola odliší) je 11 až 22 %.

**Patro 2 kostry, míra v1 (`kostra_unwind`, výchozí).** Stránky rozvinuté bez klíče, nastavení stránek zarovnané podle histogramů položek. Koncentrace = entropie (bity) sloučených položek: jedna záměna jazyka pod správnou konfigurací dá ostré rozdělení, špatná směs. Vystoupí = entropie pod každou ze 2 nul (zamíchané kolo) o aspoň 0,05 bitu. Kontinuita (jen vypisovaná): vzájemná informace položky posledního písmene slova a prvního písmene dalšího, jako z proti 20 zamícháním slov uvnitř řádku. Míra v1 je u části zařízení slepá: zarovnání ztratí pravá nastavení a rovné dělení písmene mezi 2,3 až 2,9 kandidátních položek dotlačí každé kolo ke stropu log₂(položek).

**Patro 2 kostry, míra v2 (`kostra_unwind --measure v2`).** Každá stránka na nastavení, které rozvine nejvíc jejích slov, shody rozhodne tvrdý EM (`kostra.align_by_coverage`). `kostra.item_em` najde rozdělení položek, pod kterým jsou písmena nejvěrohodnější (každé písmeno je jedna ze svých kandidátních položek; 30 iterací, k položce přičteno 0,01). Bity na písmeno = −log₂ věrohodnosti kandidátních množin pod tím rozdělením, jen přes rozvinutá písmena; nerozvinuté slovo nestojí nic. Konfigurace, která rozvine méně než polovinu slov (`MIN_COVERAGE` 0,5), je neměřená, ne vyloučená, a do max-statistiky nejde. Nul je 19. Pro celé zařízení **max-statistika** (`kostra_unwind.max_statistic`, `kostra_p2v2_join`): nejlepší konfigurace pravého kola proti nejlepší konfiguraci každé nuly přes tytéž konfigurace; p = (1 + počet nul ≤ rukopis) / 20, nejmenší možné 0,05; odstup = nejnižší nula − rukopis. Bez kroku 0 (ten kolo neotočí) se počítá zvlášť. Zařízení bez stavu (`kostra.steps` = jen krok 0) v2 neměří: jejich nuly jsou jen přeznačené pravé kolo.

**Patro 2 kostry, míra v3 a v4.** v3 (`kostra_unwind --measure v3`): d = bity na rozsekané písmeno minus totéž zařízení na textu se slovy zamíchanými přes řádky, bez brány pokrytí; stránky zarovnává `align_by_coverage`, které se na rukopisu rozpadne na směs nastavení a na odložené půlce slov vychází hůř než jedno společné nastavení. v4 (`kostra_sieve`): popis textu v bitech na slovo (rozsekané písmeno −log₂ své položky, nerozsekané slovo písmena skupiny po log₂(položek), stránka s vlastním nastavením log₂(nastavení)); stránky zarovnává `align_pages` od nejlepšího společného nastavení, takže výsledek není nikdy delší než jedno nastavení. Pravé kolo proti 19 nulovým kolům na témž textu (p nejméně 0,05), navíc nejlepší krok svého zařízení a švu. Zamíchaný zasazený text vystoupí taky (zařízení se pozná ze složení kusů, krok ne), proto se kandidát ověří na zamíchaném rukopisu.

**Tichá sada (`Language(silent=…)`).** `silent="none" | "vowels" | "top<N>"`: písmena, která písař před kolem vůbec nepíše; `vowels` = třídy `a e i o u` středověkého skládání, `top<N>` = N nejčastějších tříd jazyka. Tichá písmena vypadnou z trénovacího textu, z textu drženého stranou i ze zasazené kontroly (`fold_word`, `stream`), takže model i kontrola vidí, co písař napsal. `silent_tag()` dá příponu jména úlohy a checkpointu (`_sv`, `_st<N>`). Kalibrace (`silent_vowels_calibration.py`): samohlásky vypadávají z latiny drženě stranou s pravděpodobností 0 až 1, detektor bez sady a bigramy patra 3 proti 5% kvantilu nul; text zůstává jazykem i bez všech samohlásek, odstup klesá z +1,24 na +0,29 (I132).

**Patro 3 kostry, bigramový Viterbi (`kostra_alphabet`).** Klíč se nehledá: latinka stojí na řadě sedmnácti po abecedě (`a b c d e f g i l m n o p r s t v`) a k ní 17 × 6 variant s jedním písmenem vyměněným za vzácné (`h k q x y z`), obě orientace, 68 posunů nastavení: 14 008 čtení. Jazyk = bigramy písmen trénovacího textu složeného na abecedu (přičtená polovina). Skóre = bity na písmeno nejlepší cesty Viterbiho algoritmu přes rozvinuté řádky: písmena řádku jdou za sebou, nerozvinuté slovo běh přeruší, písmeno smí být písmenem kterékoli své kandidátní položky. Napřed levné předskóre, Viterbi jen na nejlepších 20 čteních. Čtení se volí na sudých stránkách a měří na lichých a na lichých každé ruky zvlášť (ruka s aspoň 300 písmeny). Nuly: 2 zamíchaná kola a stejný počet náhodných pořadí abecedy, každá se stejnými 14 008 pokusy. Vystoupí = sudé, liché i každá ruka pod každou nulou o 0,05; kontrola navíc musí přečíst aspoň 30 % písmen správně. Jazyky `latin`, `ofr`, `italianmed`, `frm`. Nad patrem 2 v2 (`--after 2 --floor2 kostra_p2v2`, u shardu ve kusech `--floor2-parts N` per shard, kusy spojí `kostra_p2v2_join`) čte jen konfigurace, které patro 2 nechalo stát. `--silent S` dá bigramy z textu bez sady S; Viterbi vezme tiché písmeno jen tam, kde kandidátní množina nemá nic jiného. `--check --control-silent S` zasadí kontrolu bez S a soudí ji s `--silent`: tak se změří, jestli je sada potřeba (bez sady 0 ze 4, se sadou 12 ze 13).

**Patro 4 a Rosetta: přesná shoda.** `kostra_inscription` a `f66r_stateful_wheel` neměří statistiku: hledání klíče s omezeními (písmeno → položka prostě, opakované písmeno píše, co jeho položka píše v novém nastavení) buď nápis složí, nebo ne. Míra je počet skládajících konfigurací proti týmž na zamíchaných kolech a pro náhodné cíle (slova rukopisu s délkami slov nápisu). `kostra_p4c` (`kostra_inscription_subst`) čte cíl v jednotkách kanonu, za kolem smí každá jednotka přejít na svůj pár z prstenců 1 a 3 (12 párů) a připouští nejvýš jednu písařskou chybu; nula jsou náhodné tabulky párů se stejnými stupni, nález = pravá tabulka skládá víc než každá nulová.

**Reverzní solver.** Na řádek počet otočení, při kterých postup napíše každé slovo řádku; na text podíl řádků s aspoň jedním čtením a medián. Rukopis je oddělený, když je aspoň 2× od obou nul (slova zamíchaná přes celý text, zamíchané kolo) v podílu (aspoň 20 řádků) nebo v mediánu.

### Rodiny v kódu

**Síto (I122, I124, I127).** `lamac_sito.py`, kontrola `sito_check.py`.
- Otázka: vypadá francouzština zašifrovaná některým programem kola jako rukopis?
- Směr: šifruj dopředu. Detektor: 36 měr a slova knihy, napřed brána druhů. Nula: týž program na zamíchaném kole. Kontrola: `--plant` (rukopis nahrazen textem, který zašifrujeme sami) a `sito_check` (zasazený program na textu, ze kterého reference není; první z 201, 29 ze 36 proti nule 21).
- Jednotka práce: střípek programů (každý k-tý program seznamu) × řez × jazyk; homofonní varianta `--homophones 2|3 --choose cycle|prev|pos`.
- Verdikt: z každého programu jeden záznam (různé programy, ne záznamy), zisk nad nulou, nejlepší program. Stav: **ne** pro rodinu písmeno = položka; v1 tři řezy celé, v2 jen řez 2/3; čte převodem `to_wheel` (před kanonem), zastaveno 19. 10.

**Síto se stavem a otisky (I128).** `sito_stateful.py`, `fingerprints.py`.
- Otázka: dostane francouzština kolem, které se otáčí během psaní, tvar rukopisu?
- Směr: šifruj dopředu. Detektor: 36 měr proti rozsahům lichých stránek B, nebo otisky (`--measure fingerprints`). Nula: zamíchané kolo. Kontrola: zasazená stavová šifra jako reference, musí vyjít první a o kus před nulou.
- Jednotka práce: střípek programů × 145 pravidel otáčení × jednotka (slovo, slabika, kus) × 5 přepisů koncovek.
- Stav: **slabé**: zasazená šifra 27 ze 36 a její nula taky 27, 36 měr otáčení nevidí.

**Stroj podle teorie (I123).** `lamac_teorie.py` přes `lamac_kolo.WheelJob`.
- Otázka: čte se rukopis jako jazyk pod strojem ze stránky teorie (latinka na řadě, otočení na stránku nebo řádek)?
- Směr: dekóduj pozpátku. Detektor: `Language.bits` na kus. Nula: kolo s přeházenými texty. Kontrola: francouzština zašifrovaná zasazeným klíčem.
- Jednotka práce: fáze × seed (8 fází: kontrola bez kola, se stavy, s nulou; rukopis bez kola, se stavy, se třemi nulami; 4 nebo 12 seedů).
- Verdikt: z každé fáze nejlepší seed; kontrola prošla, když zisk ≥ 0,10, stavy do 0,25 od čistého textu a klíč zpět; rukopis jako `lamac.Job.verdict`. Stav: **slabé, přepočítává se** (20 běhů; čtení `lamac.lines_of` + `lines.GLYPHS` nad EVA, [audit](../data/remeasure_audit_2026-10-21.md) ř. 14).

**Jádro (I121).** `lamac_jadro.py` přes `lamac.Job`.
- Otázka: je jádro slova jedno písmeno nebo slabika?
- Směr: dekóduj. Detektor: trigramové bity na slovo. Nula: jádra zamíchaná přes celý text. Kontrola: text psaný písmenem (slabikou) na slovo; zisk 0,10 a aspoň 30 % jednotek zpět.
- Jednotka práce: fáze × seed. Stav: **slabé, přepočítává se** (jádro nad EVA, [audit](../data/remeasure_audit_2026-10-21.md) ř. 20); v abecedě kola zkouší totéž rám je stav.

**Reverzní solver (I125, I126).** `reverzni_solver.py`, `lamac_solver.py`.
- Otázka: dají se slova řádku složit z kusů kola při jednom společném otočení líp než zamíchaná slova?
- Směr: dekóduj (slovo → otočení). Detektor: řádky se čtením a medián otočení. Nuly: slova zamíchaná přes text, zamíchané kolo. Kontrola: zasazený text musí držet svá otočení.
- Jednotka práce: střípek = řez × pořadí uvnitř `cth` × seznam × stupeň 3a/3b × seed, každý se svými nulami a kontrolou (144 střípků).
- Stav: **slabé, přepočítává se** (odděleno 1 ze 144, zaseknuté žíhání nuly; vstup `corpus` `merged`, [audit](../data/remeasure_audit_2026-10-21.md) ř. 15); nahrazuje ho solver nad kolem.

**Stateful Wheel na f66r (I129).** `f66r_stateful_wheel.py`, kusy `lamac_f66r.py`.
- Otázka: složí kolo, které se otáčí během psaní, z `u en mue clef` nápis nad ním?
- Směr: dekóduj (přesná shoda). Detektor: počet skládajících konfigurací. Nuly: 3 zamíchaná kola, 5 náhodných cílů. Kontrola: zasazená konfigurace musí být mezi nalezenými.
- Jednotka práce: kus programů kruhu 2 nebo 4 (715 kusů), uvnitř oba cíle, slitě i po slovech.
- Verdikt: součet přes kusy (`f66r_rosetta_summary.py`). Stav: **ne**, 0 z 3 881 740 016 slitě a 0 z 7 309 770 160 po slovech.

**Kostra kola se stavem (I130 až I135; patro 1 bez kódu).** `kostra.py` a patra.
- Otázka: poskládá jeden postup z dílů kola, kde se mění jen nastavení, rukopis nebo nápis na f66r?
- Směr: rozbal a prosívej (patra 1 až 3), přesná shoda (patro 4).
- Detektor: patro 0 tabulka švu (`seam_constraints`), 1 otisky, 2 míra v2, 3 bigramový Viterbi, 4 přesná shoda, 5 žíhaný klíč pod `Language.bits` (`kostra_anneal`).
- Nula: `kostra.shuffled_device` (zamíchané kolo; 2, 19 nebo 3 podle patra), u patra 3 i náhodná pořadí abecedy, u patra 4 náhodné cíle.
- Kontrola: každá větev (kdy se točí × prázdné písmeno × šev) zašifruje text známou konfigurací a patro ji musí poznat; kontrolní úloha jde první.
- Jednotka práce: shard = zařízení × skupina × podoba (patra 1 až 3) nebo zařízení (patro 4); velký shard se dělí na kusy (`--part i/n`, na malé mřížce `_s8` dva díly) a `kostra_p2v2_join` je zpátky spojí, ověří, že žádná konfigurace nechybí ani není dvakrát, a spočítá max-statistiku.
- Malá mřížka `_s8` (`kostra_unwind.py --steps --seams --folds --qs --nulls`): `q` se nechává, `p`/`f` a `r`/`s` zvlášť, 5 podob švu, kroky 0 až 4 a čtvrtiny (17, 34, 51), 5 nul. Vnitřní kontrola skupiny (zasazený text zašifrovaný týmž zařízením) rozhoduje, zda se její díly hodnotí: skupina 2 až 4 ji má prošlou (13 ze 13), skupina `word` na zasazeném textu nic nepřečte (bity 0, pokrytí 0 u pravého kola i nul), takže její hotové díly jsou „slabé“ a nic nevylučují.
- Verdikt per zařízení: vystoupí, když p ≤ 0,05 bez kroku 0 a všechny kontroly prošly; vyloučeno, když p > 0,05, kontroly prošly a nejmenší síla je aspoň 0,5; jinak slabé. Čte v abecedě jednotek (`kostra.ALPHABET`), úlohy nesou příponu čtení: `_s8` malá mřížka, `_sb` stará mřížka přes všechny konfigurace. Stav: patro 0 **ne**, patro 4 ve starém čtení **slabé**, v kanonu (`kostra_p4c`) **běží**; patro 2 mírou v3 `k2c23copy4wholernearest` **ne** (I144), zbytek v3 bez nálezu a slabé, v4 čeká; patra 1 až 3 jinak bez verdiktu, kontroly v abecedě jednotek prošly (I139), patro 1 se vynechává, patra 2 a 3 za hrubou silou; patro 2 a dopředná brána ve starém čtení **staženo** (FAKTA N20 až N22).

**Hrubá síla po programech.** `lamac_hruba.py` (stupeň 1), `lamac_hruba_read.py` (stupeň 2), pořadí `lamac_hruba_rank.py`.
- Otázka: přečte některý program kola s nalezeným klíčem rukopis jako jazyk líp než nula a čtení bez kola?
- Směr: dekóduj. Čtení: rukopis (`ZL3b-n.txt`, nikdy sloučený korpus) i kusy tabulky přes `fingerprints.readings` v abecedě jednotek (`--sh bench --bench-order open`, jméno úlohy `_shbench_open`); slovo se rozseká ve čtení, které kusy programu složí (nejméně nepokrytých znaků, pak nejméně kusů).
- Skóre s2 (tag `s2`; slepé na částečnou šifru, I140): bity na kus (`lamac_kolo.WheelJob`); limit písmen na znak je invariant klíče (`--cap 1|2`, tag `cap1` / `cap2`), kus, který program v otočení nenapíše, se zahodí (`--foreign drop`), buňka klíče je znak (`--cells sign`: čtyři kopie místa řady jedna buňka, `p`/`f` na místě 9 jedna, jednoznakové značky téhož znaku na prstencích 1, 3 a 4 sdílejí buňku). Nula: týž program na kole se zamíchanými texty prstenců.
- Skóre s3b (`--score s3`, tag `s3b`): zisk jen na kusech, které program v otočení napíše; nula `regrouped_cells` přeskupí tytéž kusy do buněk se stejným obsazením (jeden los); `--null-text shuffled` (tag `nsh`) odečte týž program na textu se zamíchanými slovy. Vady: jeden los je hlučný (sd přes 20 losů 0,005 až 0,146) a nula nedrží obsazení, když jeden kus převládá.
- Skóre s3c (`--score s3c`, tag `s3c`, `--null-text none`): průměr přes `--null-draws K` (výchozí 5) přesných přeskupení, která dají každé buňce přesně tolik míst jako program; program s překryvem nuly a programu nad 0,25 je „neměřitelný“ a skóre nedostane. Nula zamíchaných slov vypuštěná: jen snižovala pořadí a pravému plantu brala 15 až 45 % zisku. Kontroly prošly; na rukopisu změří stránku u ~71 % programů, indikátor u 44 až 73 %, předchozí slovo u ~1 %.
- Otočení: jednou na stránku (posun, pod kterým program napíše nejvíc kusů stránky, a pořadí řádku; neumí se žíhat, počítá se) nebo `--turns indicator --step K [--direction -1]` (první jednotka řádku je indikátor, jeho místo v řadě prstence 2 plus `K` po každém kusu) a `--turns prevword --step K` (místo posledního znaku předchozího slova plus `K`) a `--turns prevring --in-ring X` (táž jednotka hledaná na prstenci 1, 3 nebo 4, na řadě přes háček `r`/`s`, každé místo alternativa; jednotka, která na vstupu není, kolo nechá stát). Tag nese pravidlo: `ind_k2`, `ind_km1_rev`, `prevword_k0`, `prevring_k0_inrowring4sign`.
- Kontrola: `--plant "k3 prev whole + next next proj_above"` zašifruje jazyk známým programem a čte ho jako rukopis, u pravidel otočení `--plant-errors 0.04` přidá písařské chyby (špatný kus, vynechaný kus, uklouznuté otočení); `--plant-shape manuscript` a `--plant-foreign F --plant-foreign-mode insert` dají částečnou šifru tvaru rukopisu; vypíše pořadí zasazeného programu a kolik písmen klíče se vrátilo. Kandidát (rank ≥ +0,15 po vyřazení tabulek) jde napřed přes `hruba_s3b_cells_check.py PROGRAM 20 1 <argumenty úlohy>`, pak π-nula a čtení.
- Jednotka práce: střípek programů (každý k-tý ze 111 859) × jazyk; program pod 40 % krytí textu se nežíhá.
- Pořadí: menší ze zisků nad nulou a nad čtením bez kola (`ranking_score`). Stupeň 2 žíhá vítěze naplno a vypisuje stránky pod řádky rukopisu; vítězové se vybírají bez programů, na jejichž otočení nezáleží.
- Verdikt rodiny bez nuly s3b (`lamac_verdict`, `hruba_family_verdict`): top programy přečtené proti zamíchaným slovům a π-nula míst řady, planty v obou.
- Stav: s2 všech 20 rodin slabé (I140); s3b otočení jednou na stránku ne (I143), předchozí slovo nic nečte (verdikt bez nuly s3b); s3c indikátor a stránka s pokrytím 0,2 až 0,4 čekají na řadě; prevring kontrolou prošel, nepuštěný (s3c na rukopisu skoro nic nezměří).

**Rám je stav, jádro je obsah.** `lamac_ramstav.py`.
- Otázka: čte se posloupnost jader slov pevným klíčem jako jazyk, když rám (začátek, koncovka) je jen stav kola?
- Směr: dekóduj. Detektor: trigramové bity na jádro (`lamac.Scorer`). Nula: jádra zamíchaná jen mezi slovy téže ruky se stejným předním rámem a místem v řádku (4 losy). Kontrola: skutečné řádky a rámy, jádra nahrazená textem jazyka pevným klíčem, výplň F 0,3 a 0,5, 4 % špatných jader, 2 % vynechaných písmen; a rukopis s jednou zamíchanými jádry (zisk ~0).
- Jednotka práce: varianta × jazyk (9 jazyků), 400 000 tahů.
- Stav: `cap1` **ne** (kontrola prošla, rukopis −0,019 až +0,011 v rozpětí nul); `cap2`, `unit`, `frame` kontrolou neprošly.

**Solver nad kolem.** `solver_kolo.py`.
- Otázka: stojí pod každým slovem řádku poloha na kole, posouvaná o k po slově a od začátku na každém řádku, tak, že rámy slov ukazují, co tam na kole stojí?
- Směr: dekóduj (měkká omezení, skluz písaře stojí jen věrohodnost). Detektor: zisk v bitech na slovo nad volným modelem, maximum přes k a otočení vnitřního kola. Nuly: slova přerozdaná uvnitř řádku, nula držící šev, nula držící místo v řádku, 19 zamíchaných kol. Kontrola: zasazený text s nulami a chybami.
- Jednotka práce: varianta (A, B, Bs) × ruka × podoba × stupeň; stupeň 2 čte checkpoint stupně 1.
- Stav: krok k po slově **ne** (I147; kontrola projde při F 0,5, při F 0,3 ne, pro řídkou šifru slabé). Solver s naučeným pohybem (`solver_kolo_motion.py`, M1 až M3): **ve vývoji**.

**Síto strojů.** `sieve_grammar.py`, cíle `sieve_targets.py`.
- Otázka: které stroje z gramatiky lidských operací nemůžou vyrobit text s vlastnostmi rukopisu, takže je hrubá síla nemusí zkoušet?
- Směr: zužuj (nutné podmínky, ne důkaz). Patro 1 bez klíče (stroj umí psát, kusy přes prázdné oblouky, délka kusů), patro 2 podmínky na textu stroje s náhodným klíčem a jazykem, F (podíl cizích kusů) jako osa mřížky; patro 3 podmínky závislé na klíči. Míra: hodnota podmínky v pásmu rukopisu (ruce, svazky, půlky) s tolerancí, v hrubé abecedě společné rukopisu i stroji.
- Kontrola: 23 zasazených strojů z gramatiky, podmínka zůstane, když ji každý projde aspoň v 95 % losů nového klíče a jazyka; zůstalo 9 podmínek patra 2.
- Stav: pilot pater 1 a 2: přežije 21,6 % (340 z 1 576), patro 2 řeže skoro jen přes šev (M1). Patro 3 se dělá.

## Kostra: stav jednotlivých pater

- **Patra 1 až 3** v abecedě jednotek (úlohy `_s8`): kontroly prošly (I139); patro 1 se vynechává, patro 2 běží na malé mřížce pro skupinu 2 až 4 a patro 3 čte, co nechalo stát patro 2.
- **Patro 2**: míra v2 bez pokuty za nerozsekané slovo, pod pokrytím 0,5 neměřeno; skupina 2 až 4 malé mřížky nic neměřila (I142). Míra v3 (d proti textu se zamíchanými slovy, bez brány): `k2c23copy4wholernearest` ne (p 0,83, I144), zbylé díly dojely bez nálezu, ale zarovnání stránek v3 je horší než jedno nastavení, takže slabé. Míra v4 (19 nulových kol na témž textu): kontrola prošla, čeká na řadě. Skupina `word`: vnitřní kontrola na zasazeném textu nepřečte nic, 298 hotových dílů je slabých a nic nevylučuje; čekající díly se nepouštějí. Ve starém čtení a se starou mírou (pokuta) **staženo** (I133, I134; FAKTA N20, N21).
- **Dopředná brána** (`kostra_gate.py`): **staženo** (I135; FAKTA N22), nepouští se.
- **Patro 3**: plná latinka i bez samohlásek; kontrola bez samohlásek s tichou sadou 12 ze 13 (I132).
- **Patro 4**: 300 čtení a čtení písmeno po písmenu 0 z 2 950 272 a 0 z 11 801 088 konfigurací, **slabé** (cíl s řezanou rodinou `a`); v kanonu se záměnou podle 12 párů z prstenců 1 a 3 a jednou písařskou chybou (`kostra_p4c`): kontrola 168 ze 168, **běží**.

## Stroj podle teorie: první verdikty s prošlou kontrolou

Všechny běhy četly rukopis nad EVA (`ee` a lavice jako glyfy, rodina `a` řezaná), verdikty „ne“ jsou proto slabé a přepočítávají se ([audit](../data/remeasure_audit_2026-10-21.md) ř. 14). Bity na kus, nejlepší seed fáze; „bez kola“ = jeden klíč na kusech bez kola. Běhy `lamac_teorie.py`, 6 stránek: otevřená strana = číslo místa řady (`o2`), psaný prstenec 1 (`v1`) nebo 1 i 3 (`v13`), otočení na stránku (`page`) nebo posun stránky + pořadí řádku (`pageline`).

| běh | kontrola: kolo / nula / zisk | klíč zpět | rukopis: bez kola / kolo / nula / zisk (rozpětí nul) | verdikt |
|---|---|---|---|---|
| `o2_v1_page_s6_ofr` | 3,01 / 3,40 / +0,39 | 13 ze 17 písmen | 3,19 / 3,35 / 3,35 / −0,01 (0,10) | **ne** |
| `o2_v13_page_s6_ofr` | 3,03 / 3,48 / +0,46 | 6 z 6 otočení | 3,23 / 3,25 / 3,28 / +0,02 (0,05) | **ne** |
| `o2_v13_pageline_s6_ofr` | 3,03 / 3,53 / +0,50 | 248 z 248 otočení | 3,28 / 3,30 / 3,33 / +0,04 (0,02; 12 seedů) | **ne** |
| `o2_v13_page_s6_latin` | 3,27 / 3,69 / +0,42 | 6 z 6 otočení | 3,36 / 3,42 / 3,43 / +0,01 (0,10) | **ne** |
| `o2_v13_page_s6_castilian` | 3,10 / 3,69 / +0,59 | 6 z 6 | 3,33 / 3,40 / 3,39 / −0,01 (0,06) | **ne** |
| `o2_v13_page_s6_enhg` | 3,15 / 3,60 / +0,45 | 6 z 6 | 3,20 / 3,30 / 3,35 / +0,04 (0,08) | **ne** |
| `o2_v13_page_s6_frm` | 3,01 / 3,64 / +0,62 | 6 z 6 | 3,19 / 3,23 / 3,29 / +0,06 (0,03; 12 seedů) | **nerozhodnuto** |
| `o2_v13_page_s6_italianmed` | 3,14 / 3,76 / +0,62 | 6 z 6 | 3,38 / 3,46 / 3,47 / +0,00 (0,01; 12 seedů) | **ne** |
| `o2_v13_page_s6_me` | 3,36 / 3,79 / +0,42, neprošla | 6 z 6 | 3,34 / 3,44 / 3,50 / +0,06 (0,09) | **slabé** |
| `o2_v13_page_s6_mhg` | 3,21 / 3,52 / +0,32 | 6 z 6 | 3,19 / 3,30 / 3,31 / +0,01 (0,08) | **ne** |
| `o2_v13_page_s6_occitan` | 3,28 / 3,70 / +0,42 | 6 z 6 | 3,34 / 3,42 / 3,41 / −0,00 (0,03) | **ne** |
| `o2_v13_page_s6_oldczech` | 3,23 / 3,39 / +0,16 | 6 z 6 | 3,10 / 3,25 / 3,25 / +0,00 (0,03) | **ne** |
| `o2_v13_pageline_s6_castilian` | 3,11 / 3,73 / +0,62 | 248 z 248 | 3,32 / 3,42 / 3,43 / +0,01 (0,05) | **ne** |
| `o2_v13_pageline_s6_enhg` | 3,15 / 3,56 / +0,41 | 248 z 248 | 3,18 / 3,37 / 3,39 / +0,02 (0,05) | **ne** |
| `o2_v13_pageline_s6_frm` | 3,01 / 3,55 / +0,54 | 248 z 248 | 3,26 / 3,31 / 3,36 / +0,05 (0,02) | **ne** |
| `o2_v13_pageline_s6_italianmed` | 3,14 / 3,81 / +0,67 | 248 z 248 | 3,40 / 3,53 / 3,53 / −0,00 (0,06) | **ne** |
| `o2_v13_pageline_s6_me` | 3,36 / 3,77 / +0,41, neprošla | 248 z 248 | 3,37 / 3,54 / 3,54 / +0,00 (0,08) | **slabé** |
| `o2_v13_pageline_s6_mhg` | 3,12 / 3,54 / +0,41 | 248 z 248 | 3,20 / 3,36 / 3,37 / +0,01 (0,05) | **ne** |
| `o2_v13_pageline_s6_occitan` | 3,28 / 3,69 / +0,41 | 248 z 248 | 3,27 / 3,47 / 3,44 / −0,02 (0,03) | **ne** |
| `o2_v13_pageline_s6_oldczech` | 3,22 / 3,42 / +0,20 | 248 z 248 | 3,03 / 3,30 / 3,30 / −0,00 (0,07) | **ne** |

Kontrola prošla v 18 z 20; střední angličtina neprošla (stavy 3,36 nad dnem zasazeného klíče 3,08 + 0,25), proto slabé. `page` frm je nad nulami (+0,06 při rozpětí 0,03), ale pod 0,10, které vrací zasazený klíč: nerozhodnuto. Kolo čte všude hůř než jeden klíč bez kola.

## Co padá počítáním, bez běhu

- Čtení kola po paprsku na prstence 1, 3 nebo 4 dá při jednom natočení jen 9 až 15 různých položek a žádnou ve všech natočeních; jazyk má 17 až 19 písmen.
- Slovo z prstence 1 nebo 3 jako výstup: kolo má 60 slov, kniha 7 000 typů; z těch šedesáti píše 37, většinou do pěti výskytů.
- Kolo bez stavu nápis na f66r vylučuje úvahou: `e` na konci `mue` by muselo dát konec `daiin` a ten by musel stát i v `otcheo` a `chty` ([studie a](../docs/studie/f66r_a_latinsky_napis.md)).

**Soubory:** `scripts/language_model.py`, `scripts/lamac.py`, `scripts/lamac_kolo.py`, `scripts/wheel_programs.py`, `scripts/lamac_sito.py`, `scripts/sito_check.py`, `scripts/sito_stateful.py`, `scripts/fingerprints.py`, `scripts/lamac_teorie.py`, `scripts/lamac_jadro.py`, `scripts/lamac_hruba.py`, `scripts/lamac_hruba_read.py`, `scripts/hruba_s3b_cells_check.py`, `scripts/hruba_s3b_family_check.py`, `scripts/lamac_ramstav.py`, `scripts/lamac_verdict.py`, `scripts/hruba_family_verdict.py`, `scripts/hruba_family_verdict_gain.py`, `scripts/seam_ring_place.py`, `scripts/solver_kolo.py`, `scripts/solver_kolo_motion.py`, `scripts/sieve_grammar.py`, `scripts/sieve_targets.py`, `scripts/seam_table_canon.py`, `scripts/seam_row_step.py`, `scripts/line_initial_units.py`, `scripts/reverzni_solver.py`, `scripts/lamac_solver.py`, `scripts/f66r_stateful_wheel.py`, `scripts/lamac_f66r.py`, `scripts/kostra.py`, `scripts/seam_constraints.py`, `scripts/kostra_fingerprints.py`, `scripts/kostra_unwind.py`, `scripts/kostra_sieve.py`, `scripts/kostra_page_setting_check.py`, `scripts/kostra_p2v2_join.py`, `scripts/kostra_alphabet.py`, `scripts/kostra_inscription.py`, `scripts/kostra_inscription_variants.py`, `scripts/kostra_inscription_subst.py`, `scripts/kostra_anneal.py`; výpisy `data/lamac_*_run.txt`, `data/hruba_s3b_*_run.txt`, `data/hruba_family_verdict*_run.txt`, `data/sieve_*_run.txt`, `data/solverkolo_*_summary_run.txt`, `data/ramstav_check_0627.txt`, `data/kostra_*_run.txt`, `data/f66r_rosetta_summary_run.txt`.
