# Kolo jako disky, které se otáčejí po úhlech: `box.wheel`

Základ, na kterém se zkoušejí hypotézy o kole f57v (RemoteFox 26. 10. 2026: „position-aware buffery v paměti … rotovat ty buffery posunama, akorát ne po buňkách, ale po úhlech“; „nit do středu kola, nebo pravítko, a opisovat, co je na druhé straně, a půlku z toho slova“). Prstenec je buffer položek a každá jednotka v nich nese změřený oblouk (`box.sources.wheel.glyphs`, měření `scripts/f57v_glyph_angles.py`). Disk je souvislá skupina prstenců, která se točí jako jeden kus.

## Co importovat na co

| chci | import | poznámka |
|---|---|---|
| co leží pod čarou na jednom prstenci (položka nebo mezera, znak pod čarou) | `cut.cross(ring, úhel, atom)` | úhel v nakresleném rámu prstence; z otočeného kola ho dá `Wheel.frame(ring, theta, side)` |
| co čára z položky vyřízne | `cut.pieces(crossing, rule)`, `cut.split(crossing, rule)` | pravidlo `cut.Rule(atom, under)` se vždy jmenuje, výchozí není |
| kde musí čára stát, aby vyřízla daný kus | `cut.where(ring, rule)` | odvozené z `cross` a `pieces`, žádný vlastní vzorec |
| kolo s otočenými disky, nit, pravítko | `disc.Wheel(discs).rotate(d, stupně)`, `.thread(theta)`, `.ruler(theta)` | řezy po jednotkách kanonu |
| slovo z kusů jedné čáry a při jakém otočení | `compose.pieces(wheel, sides, rule)`, `compose.placements(...)` | |
| zobáčky, zamíření, běhy značek, tabulky pro C jádro VM2 | `geometry_vm` (`aim`, `Rotation`, `pointer`, `build_tables(..., under=…)`) | tabulka = `cut` předpočítaný pro všechna otočení; test hlídá shodu |
| průnik, posun a slití oblouků | `arcs` | jediné místo |
| úhel jako lidské nastavení („zobáček na `170 q4`“) | `thread.point_at`, `thread.row_place`, `thread.row_place_named`, `thread.beak`, `thread.turn_of` | zobáček je hrot holého `v` disku (`thread.beak_tip`, `thread.beak_ring`: u disku 34 `v` prstence 3), ne čára začátku disku `ROW_ZERO` 308,55° (od 23. 11. 2026; ta zůstává jen souřadnicí natočení) |

## Řez: jedno místo (`cut`, 10. 11. 2026)

Co čára protne a co vyřízne, říká jen `box.wheel.cut`; `disc`, `compose`, `geometry_vm` i `thread` stojí na něm (do 10. 11. to každý počítal po svém a s jiným pravidlem pro znak pod čarou).

- **Fakt** (`cross`): položka pod čarou nebo mezera mezi dvěma, atomy položky, atom, kterým čára prochází, kolik středů atomů už minula. Žádná volba písaře.
- **Atom** = co čára nedělí: `GLYPH` (glyf, jak je změřený na skenu), `SIGN` (znak kola: `ch`, `sh`, `169v` jeden znak), `UNIT` (jednotka kanonu: `aiin` vcelku).
- **Pravidlo pro atom pod čarou** (`under`): `BEFORE` jde ke kusu před čarou, `AFTER` ke kusu za čarou, `NEARER` na stranu, kde ho leží víc, `BOTH` obě možnosti jako alternativy, `SKIP` vynechá se z obou kusů (RemoteFox 8. 11.: „pokud jo, tak vynecháš znak“).
- **Před čarou / za čarou** je ve směru čtení položky, ne vlevo / vpravo, takže to znamená totéž na obou stranách pravítka.
- **Čára:** nit (`THREAD`) jde od středu ven, pravítko (`RULER`) přes celé kolo; zadní strana pravítka je táž čára o 180° dál (`cut.frame(theta, turn, BACK)`).
- **Příklad** (f66r ř. 5, I290): nit středem `d` čtvrté čtvrtiny řady prochází na prstenci 1 glyfem `a` slova `qokar`. Pod `AFTER` a `NEARER` řeže `qok` | `ar`, pod `BEFORE` `qoka` | `r`, pod `SKIP` `qok` + `r`.
- Testy `tests/box/wheel/test_cut.py`: vymyšlené úseky s kulatými čísly, fakta přečtená očima ze skenu (pásy `images/teorie/f57v_strips_q*.jpg`), vlastnosti přes každý glyf, mezeru a pravidlo, otočené disky, zobáček na znak řady, pravítko, shoda tabulek pro VM s jádrem.

## Jak to zavolat

`scripts/` na `sys.path` jako u každého skriptu projektu (z kořene `PYTHONPATH=scripts`, z `data/` `PYTHONPATH=../scripts`).

```python
from box import wheel

state = wheel.Wheel(discs="12|34", stacked=False)   # prstence 1, 2 (+ dairal) stojí, 3, 4 (+ střed) jeden disk
state = state.rotate(1, 5.3)                        # vnitřní disk o 5,3° po směru hodin; vrací nový stav
print(state.ruler(202.3).describe())                # pravítko: co leží na 202,3° a 22,3° na každém prstenci
state.thread(202.3)                                 # nit ze středu ven: jen 202,3°
state.at(202.3)                                     # řezy na jedné straně
found = wheel.placements(word.readings(), wheel.pieces(state), most=2)   # kde jedna čára složí slovo
```

```
PYTHONPATH=scripts ~/voynich_venv/bin/python3 -m box.wheel ruler 202.3 [--discs "1|2|34"] [--stacked] [--turn 1=5.3]
PYTHONPATH=scripts ~/voynich_venv/bin/python3 -m box.wheel thread 202.3
PYTHONPATH=scripts ~/voynich_venv/bin/python3 -m box.wheel word qokey [--most 3] [--thread]
PYTHONPATH=scripts ~/voynich_venv/bin/python3 -m box.sources wheel ruler 202.3      # totéž přes dveře k datům
```

## Disky a otočení

- **Rozvržení** je parametr, jedno z `LAYOUTS`: `1234`, `1|234`, `12|34`, `123|4`, `1|2|34`, `1|23|4`, `12|3|4`, `1|2|3|4` (prstence zvenku dovnitř, `|` mezi disky; RemoteFox 26. 10.: „možná jsou ty disky 3 … nevíme, která rotují spolu a která ne“). `dairal` (prstenec 5, vně prstence 1) jde s nejvnějším diskem, střed (prstenec 0) s nejvnitřnějším. Výchozí `12|34`.
- **Disk 0 (vnější) je referenční a stojí**; `rotate(0, …)` je chyba. Ostatní se otáčejí proti němu o libovolný úhel, kladně po směru hodin.
- **`stacked=False`**: každý disk se točí sám. **`stacked=True`**: disky pergamenu na sobě (RemoteFox 6. 10.: „pootočení spodního disku otočí i všechny disky nad ním“); spodní je vnější, větší, takže otočení disku otočí i všechny disky uvnitř něj. `turn(ring)` vrací výsledné otočení prstence.
- Stav je neměnný (`frozen`); `rotate` vrací nový.

## Řez, pravítko, nit

- `Cut`: prstenec, strana (`front` θ, `back` θ+180), položka (v mezeře `None` a `neighbours` = položky před a za čarou), jednotky **před** čarou, **na** ní a **za** ní v pořadí čtení; `angle` = kde čára protíná prstenec, jak je nakreslený; `fraction` = kde v jednotce na čáře; `halves()` = dvě půlky položky, jednotka na čáře jednou vlevo a jednou vpravo.
- Po prstenci a po oblouku (nápisy středu, `dairal`) se jednotky řadí po úhlu, po směru hodin. **Paprsek středu** (`aralarar`, `okeely`, `ocfhor okear`, `arkaldy`) se čte od středu ven: čára jde podél něj a „na čáře“ jsou všechny jednotky, jejichž úhlový rozsah ji obsahuje (u středu je písmeno široké mnoho stupňů).
- Prstence 1 až 4 dávají vždy jeden řez (položku nebo mezeru), střed tolik, kolik nápisů čára protne (zvenku dovnitř), `dairal` jen když ho čára protne.

## Slovo z kusů jedné čáry (`compose`)

- **Kus** (`Piece`) = co čára vyřízne z jedné položky: celá položka, půlka před čarou, půlka za ní (jednotka na čáře k jedné nebo druhé), u paprsku i jednotky na čáře. Každý kus nese oblouky ψ, kde ho čára vyřízne; ψ = θ − otočení jeho disku (pro disk 0 je ψ = θ).
- **Umístění** (`Placement`) = čtení slova složené z 1 až `most` kusů různých položek jedné čáry; pro každý disk, ze kterého bere, oblouk ψ (průnik oblouků jeho kusů). Disk, ze kterého nebere nic, je volný. Přesně, bez mřížky: oblouky jdou z konců jednotek.
- Pravítko v θ je totéž pravítko v θ+180 s prohozenými stranami; `placements` drží jen polovinu, kde první oblouk začíná pod 180°.
- **Krok** `step_between(a, b, discs)` = nejmenší pohyb z čáry, která skládá jedno slovo, na čáru, která skládá další: |změna θ| + součet |změn otočení disků| (otočení absolutní proti referenci).

## Přesnost (z `data/results/2026-10-26_f57v_glyph_angles/f57v_glyph_angles_run.txt`)

- Konce položek prstenců 1–4 jsou z tabulky prstenců (`box.sources.wheel.rings`). Na inkoustu sedí s mediánem 0,05–0,10° a v 90 % do 0,2–1,15°.
- Řezy uvnitř položek prstenců (pološířka údolí inkoustu kolem řezu): medián ±0,10–0,15°, 90 % do ±0,35°, nejvýš ±0,8°. Zhruba 40 % řezů leží v mezeře mezi glyfy, zbytek na spoji (lavice, šibenice se smyčkou nad sousedem). U spoje rozhoduje i odhad šířek glyfů. Kontrolní obrázky `data/f57v_glyph_angles_ring*.png` tam ukazují posun až o ~0,5° (např. `e|e` v `okeeod`), tedy víc, než je šířka údolí. Nápisy středu jsou horší: medián ±0,4°, 90 % do ±1,6°.
- Navíc střed úhlů: kružnice skenu mají středy do 4 bodů od `SCAN_CENTRE`, což dělá do 0,25° na prstencích a kolem 1° u středu.

## Geometrie pro VM2 (`geometry_vm`)

Zadání `docs/distributed/vm/wheel_vm2_zadani_2026-10-29.md`, „Požadavky 1. 11. 2026“. Písař vezme znak řady, jedním geometrickým tahem přejde na výstupní prstenec a opíše položku, řez nebo znak; kolo se natáčí zobáčky (RemoteFox 1. 11.: „vezmeš zobáček na 2 a nasměruješ ho na další písmeno na 3. Není to tabulka, nikdy to nebyla tabulka. Je to kolo.“).

- **Data:** položky prstenců 1–4 a změřené oblouky jejich glyfů z `box.sources.wheel.glyphs`. **Znak kola** = glyf, jen `ch`, `sh` a `169v` jsou jeden znak (`pchchy` = `p ch ch y`); čtení `units` se pro řez nepoužívá.
- **Ukazatel** (RemoteFox 1. 11.: „dva druhy pointerů … pravítko a nit. a krokování pravítka a nitě jako program counter“, „krokovalo by se po řadě 2“): stojí na místě řady (prstenec 2, místa 0–67) a jde středem; **nit** protíná prstence na své straně (`front`), **pravítko** i naproti (`back`, +180°). Točí se s kotoučem prstence 2.
- **Bod položky**, kterým čára prochází: `point` = zlomek oblouku, výchozí 0,5 = **střed** (RemoteFox 1. 11.: „defaultně bych šel na střed znaku. jakože ne začátek ani konec.“), 0 začátek, 1 konec. Platí pro ukazatel (nit / pravítko jde středem znaku řady) i pro zamíření (pod hrot zobáčku se postaví střed cíle); volba v Pythonu, v příkazové řádce (`--point`) i ve stavbě tabulek, `meta.point` nese použitý bod. Pásy `images/teorie/f57v_strips_q*.jpg` kreslí sloupce na začátcích znaků řady (bod 0): tam je nad 169v ve čtvrtinách 2 a 4 mezera, ve středu `yty` (`y|ty`) a `shkeal` (`sh|keal`); ve čtvrtině 3 padne střed 0,025° za konec `dal` do mezery `dal` | `karody` (pod přesností oblouků).
- **Natočení**: rozvržení kotoučů z `disc.LAYOUTS` (výchozí `12|34`, nejvýš tři kotouče podle zadání; čtyři kód umí taky). Mezi každými dvěma sousedními kotouči je **pár**; jeho natočení je volba: 0 = kresba, jinak **zamíření** kotvy jednoho kotouče na položku druhého (`aim`). Otočení vnitřního kotouče páru proti vnějšímu = úhel hrotu kotvy − úhel bodu cíle (cíl se postaví pod hrot), v rozsahu (−180, 180]. **Hrot kotvy** = střed jejího glyfu `v` (změřený). Žádná mřížka 68 kroků. `Rotation.zero(layout)` = kolo, jak je nakreslené; `Rotation.of(layout, *aims)` = nejvýš jedno zamíření na pár; `Rotation.wheel()` dá touž polohu jako `disc.Wheel`.
- **Běhy** (RemoteFox 1. 11.: „v + r není vr, ale samostatný znak v a samostatný znak r.“, „tohle platí pro všechny páry znaků na kole. je tam třeba ‚d o l‘. chce to umět obě možnosti ‚dol‘ i tři samostatné znaky“): **běh** = nejdelší posloupnost aspoň dvou sousedních položek s `kind == "mark"` (z `box.sources.wheel`) na jednom prstenci, mezi nimiž je mezera nejvýš `RunRule.gap` **výšek glyfu** prstence (medián vnější − vnitřní poloměr jeho glyfů; jedno pravidlo pro prstence různých poloměrů). Výchozí práh 1,2: všechny mezery mezi položkami prstenců 1, 3, 4 jsou nejvýš 0,91 výšky kromě dvou švů u nuly (r3 `v`|`daiin` 1,47, r4 `l`|`o` 1,50), takže běh nikdy nespojí konec a začátek prstence. Prstenec 2 (řada, prstenec ukazatele) běhy ve výchozím stavu nemá (`RunRule.rings` = 1, 3, 4). `runs(ring, rule)` → `Run` (místa, text, oblouk od začátku první po konec poslední položky, znaky, mezery). Výchozí běhy (`python -m box.wheel.geometry_vm runs`): r1 `vsar` (3–4), `od` (6–7), `lm` (9–10), `fo` (14–15), `sy` (22–23), `ar` (30–31), `vr` (35–36), `dol` (42–44), `ok` (47–48); r3 `od` (4–5), `lo` (7–8), `sy` (13–14); r4 `ovlrm` (0–4), `efsylkxlr` (8–16), `orytlsdy` (19–26), `xsl` (32–34).
- **Režim** `separate` / `joined` / `both` (výchozí `both`): `separate` každá položka zvlášť, `joined` běh jako jedna položka (text spojený, řez uvnitř po znacích kola jako u slova, mezera mezi dvěma položkami běhu je uvnitř běhu), `both` obě čtení jako alternativy. Každý průsečík nese obě: `Crossing.joined` (`RunCrossing` s během, `cut`, `through`, `clearance`, `margin`; `None` mimo běh) a `Crossing.readings(mode)`. Na běhu je čára, když samostatné čtení padne na jeho položku (i vzatou tolerancí) nebo do mezery mezi dvěma jeho položkami; slovo vedle běhu se za běh nikdy nevezme. Zamíření v `joined` cílí na položky mimo běhy a na běhy, v `both` na všechny položky a běhy (`targets`); `step(crossing, k, joined=True)` počítá běh jako jednu položku. Kotva zůstává položkou (`v` r1:35 míří hrotem svého `v`, `vr` je zároveň běh).
- **Kotvy** `ANCHORS` (konfigurace, výchozí podle zadání): holé `v` u nuly r1:0 (308°), r4:1 (305°), r3:30 (292°); `vs` r1:3 (332°), `v` vedle `r` r1:35 (195°), `vo` r3:20 (173°); `v` řady r2:4, 21, 38, 55. Kotva míří jen na sousední kotouč; cíle = položky a běhy prstenců `target_rings` druhého kotouče podle režimu (`targets`; výchozí prstence 1–4, režim `both`).
- **Průsečík** (`Crossing`): položka (místo na prstenci od 0) nebo **mezera** (`GAP` = −1, s položkami vlevo a vpravo od čáry); `clearance` ve stupních: kladná uvnitř položky (k bližšímu konci), záporná v mezeře (k bližší položce). `tolerance` (výchozí 0) dovolí mezeru užší než tolik vzít jako bližší položku; průsečík si ale nechá zápornou `clearance` (`is_gap`), takže mezera zůstává rozpoznatelná (podmínka selhání pro lavici), nikdy tiše nejbližší položka.
- **Řez** (RemoteFox 1. 11.: „krokování po pozicích znaku nití by ti dávalo dobrý plán co nad/pod řadou za slovo rozseknout jak“): `cut` = počet znaků kola vlevo od čáry (před ní po směru hodin); kam jde znak, kterým čára prochází, říká parametr `under` (výchozí `nearer` = na stranu, kde ho je víc; `before`, `after`; `meta.under` v tabulkách). `through` = index znaku, kterým čára prochází (−1 = v mezeře inkoustu mezi znaky, čistý řez), `margin` = stupně k nejbližšímu středu znaku, kde by se řez překlopil (přesnost řezů ±0,1 až 0,35°, oddíl Přesnost). `Crossing.halves()` dá obě půlky.
- **Tahy** z libovolné položky (prstenec, místo): `thread` (týž úhel na prstenci k, `side=BACK` naproti přes střed), `above` / `below` (sousední prstenec ven / dovnitř, na pásech nad / pod), `opposite`, `step(crossing, k, joined)` (k-tá položka vpravo, k < 0 vlevo; z mezery +1 = položka vpravo od čáry, −1 vlevo; `joined` běh jako jedna položka, zastupuje ho jeho první místo), `find_sign(text, ring, fold)` (položky téhož znaku, `fold` např. `{"p": "f"}`, výchozí bez sloučení). Krok po vstupním prstenci není (RemoteFox: „žádné rot1“).
- **Střed**: úhly jsou polární kolem `SCAN_CENTRE`; osm kružnic napasovaných na sken má střed 0,6 až 4 body vedle, což posune úhel nejvýš o 0,25° (prstenec 4), méně než přesnost řezů. Čára jde rovně přes `SCAN_CENTRE`.
- **Hrany**: úhly se zaokrouhlují na 1e-9°, aby čára přesně na začátku položky (zamíření cíl pod hrot, ukazatel na vlastní položce) padla deterministicky dovnitř.

## Tabulky pro VM2

`build_tables(layout, anchors, target_rings, rings, point, tolerance, mode, rule)` → `Tables`; `save(path)` zapíše jeden `.npz` (`np.savez_compressed`), `Tables.load(path)` ho načte a odmítne jiný `format`.

**Natočení** = n-tice voleb, jedna na pár (pár j mezi kotoučem j−1 a j, volba 0 = kresba). Průsečík na prstenci k závisí jen na párech mezi kotoučem prstence 2 a kotoučem prstence k (`meta.rings[k].pairs`), proto má každý prstenec vlastní tabulku indexovanou jen jejich volbami (`np.ravel_multi_index`, první pár nejpomaleji). U dvou kotoučů je to jeden index volby; prstence na kotouči prstence 2 mají tabulku s jedním řádkem.

| pole v `.npz` | tvar | typ | co |
|---|---|---|---|
| `ring{k}_item` | [T_k, 68, 2] | int16 | místo položky na prstenci k (od 0), −1 mezera |
| `ring{k}_cut` | [T_k, 68, 2] | int8 | znaků kola vlevo od čáry pod pravidlem `meta.under` (`nearer`, `before` nebo `after`; u položky vzaté tolerancí 0 nebo všechny) |
| `ring{k}_through` | [T_k, 68, 2] | int8 | znak, kterým čára prochází, −1 mezi znaky nebo mimo položku |
| `ring{k}_first`, `ring{k}_last` | [T_k, 68, 2] | int8 | fakta řezu bez pravidla: `first` = kolik znaků leží celých před čarou, `last` = totéž i se znakem pod čarou (`first` = `last` mezi znaky). Každé pravidlo `box.wheel.cut` je volba mezi nimi: `before` řeže na `last`, `after` na `first`, `skip` bere kus před čarou po `first` a kus za čarou od `last`, `both` jsou obě možnosti |
| `ring{k}_clearance` | [T_k, 68, 2] | float32 | stupně: + uvnitř položky, − v mezeře |
| `ring{k}_margin` | [T_k, 68, 2] | float32 | stupně k nejbližšímu středu znaku, NaN mimo položku |
| `ring{k}_left`, `ring{k}_right` | [T_k, 68, 2] | int16 | položka vlevo a vpravo od čáry (uvnitř položky ona sama) |
| `ring{k}_turn` | [T_k] | float64 | otočení kotouče prstence k proti kotouči prstence 2 |
| `ring{k}_run` | [T_k, 68, 2] | int16 | běh, na kterém čára je (index běhu prstence k), −1 mimo běh |
| `ring{k}_run_cut`, `ring{k}_run_through`, `ring{k}_run_first`, `ring{k}_run_last` | [T_k, 68, 2] | int8 | totéž co `cut`, `through`, `first` a `last`, po znacích běhu (0 a −1 mimo běh) |
| `ring{k}_run_clearance`, `ring{k}_run_margin` | [T_k, 68, 2] | float32 | totéž co `clearance` a `margin`, k okrajům běhu a středům jeho znaků (NaN mimo běh) |
| `ring{k}_item_run` | [N_k] | int16 | pro každé místo prstence k jeho běh, −1 mimo běh |
| `ring{k}_runs` | [R_k, 2] | int16 | každý běh: první místo a počet položek (běh přes místo 0 pokračuje od 0) |
| `same_sign` | [68, 4, w] | int16 | pro místo řady a prstenec 1–4 místa téhož znaku, doplněno −1 |
| `meta` | skalár | str | JSON níž |

Pole `ring{k}_run*`, `ring{k}_item_run` a `ring{k}_runs` jsou v tabulce jen v režimu `joined` a `both`; v `separate` chybí (`meta.runs.fields` prázdné). Prstenec bez běhů (výchozí prstenec 2) má `ring{k}_run` celé −1 a `ring{k}_runs` tvaru [0, 2].

Osy: T_k = kombinace voleb párů prstence k, 68 = místo řady, na kterém stojí ukazatel, 2 = strana (0 `front` = nit, 0 a 1 = pravítko), N_k = položky prstence k, R_k = jeho běhy. `meta`: `format` (`vm2_geometry/3`, od 10. 11. 2026 s poli `first` a `last`), `layout`, `discs`, `pointer_ring`, `sides`, `pointers` (`thread` [0], `ruler` [0, 1]), `point` (použitý bod, výchozí 0,5), `tolerance`, `under` (pravidlo pole `cut`), `runs` (`mode`, `gap` a `gap_unit` výšky glyfu, `rings`, `fields` pole běhů, `no_run` −1), `gap`, `anchors`, `target_rings`, `pairs` (každá volba: kotva, cíl s místem, textem a `run` = index běhu nebo −1, otočení; volba 0 `null`), `rings` (pro každý prstenec `pairs`, `shape`, položky s místem, textem, druhem, obloukem, znaky kola s oblouky a kvalitou měření a `run`, a `runs`: index, místa, text, oblouk, mezery ve výškách glyfu, znaky), `source` (sha tabulky prstenců a úhlů glyfů).

**Jak VM čte obě čtení:** `separate` bere jen `ring{k}_item` a spol.; `joined` tam, kde `ring{k}_run` ≥ 0, bere běh (`meta.rings[k].runs[run].text`, řez `run_cut`), jinde položku; `both` tam, kde `ring{k}_run` ≥ 0, má dvě alternativy (položka nebo mezera, a běh). Krok po položkách v `joined` z `ring{k}_item_run` a `ring{k}_runs` (běh = jedna položka).

**Převod jedním krokem:** `Tables.dense(field)` → [rotace, 68, 2, 4] (rotace = rozvinuté volby všech párů, prstence 1–4 v posledním rozměru); `Tables.lookup(ring, choices, place, side)` jeden záznam.

Velikost (výchozí kotvy, všechny cíle, režim `both`, bod 0,5; v paměti všechna pole, soubor komprimovaný):

| řez | volby párů | natočení | tabulky | v paměti | soubor |
|---|---|---|---|---|---|
| `12\|34` | 896 | 896 | r3, r4 [896, 68, 2] | 6,9 MB | 1,30 MB |
| `1\|234` | 844 | 844 | r1 [844, 68, 2] | 3,2 MB | 0,59 MB |
| `123\|4` | 514 | 514 | r4 [514, 68, 2] | 2,0 MB | 0,46 MB |
| `1\|2\|34` | 445 × 497 | 221 165 | r1 [445, …], r3, r4 [497, …] | 5,5 MB | 1,03 MB |
| `1\|23\|4` | 667 × 337 | 224 779 | r1 [667, …], r4 [337, …] | 3,8 MB | 0,76 MB |
| `12\|3\|4` | 495 × 113 | 55 935 | r3 [495, …], r4 [55 935, …] (přes oba páry) | 215 MB | 46 MB |

Tabulka je z 1. 11. 2026, na kole před změnou čtení z 2. 11. (prstenec 4 má teď 36 položek, `dar` je `d` `as`), přeměřená není.

Režim `separate` má volby bez běhů (`12|34` 820, `12|3|4` 456 × 102 = 46 512 natočení, 103 MB v paměti, 23 MB soubor) a pole běhů nemá. Jedna kotva (holé `v` r1:0) na prstenec 3 u `12|34` v `separate`: 32 natočení (31 + kresba). Stavba tabulek pod 1 s, `12|3|4` v `both` 8 s a ~340 MB špičky (po kusech po 2 048 natočeních).

## Co tu zatím není

- nula pro skládání (otočené prstence, položky přeházené mezi místy, slova řádku v jiném pořadí; návrh na konci `data/results/2026-10-26_f76r_ruler_line/f76r_ruler_line_run.txt`);
- řez uvnitř jednotky (lavice `cth`, jedno písmeno ze tří glyfů): dnes jde jednotka na čáře celá do jedné půlky;
- pool: jako `box.sources` zatím jen lokálně.

## Soubory

| soubor | co dělá |
|---|---|
| `cut.py` | jádro řezu: `cross`, `Rule`, `split`, `pieces`, `where`, `frame`; vektorově `cross_many` nad `Layout` (pro tabulky) |
| `arcs.py` | oblouky: `arc`, `holds`, `meet`, `shifted`, `gap`, `merged` |
| `disc.py` | `Wheel` (rozvržení, `stacked`, `rotate`, `turn`, `frame`, `at`, `ruler`, `thread`), `Cut`, `Ruler`, `LAYOUTS` |
| `compose.py` | `pieces`, `placements`, `step_between`; `Piece`, `Placement` |
| `envelope.py` | obálka (RemoteFox 1. 11.): `index(mode, rings)` každý souvislý běh písmen každého čtení každé položky výstupních prstenců (výchozí 1–4; bez prstence 2 = řada jen vstup) → `Location` (prstenec, místo prstence od 0, položka, písmena a glyfy v položce, celá / řez, řez rodiny `a`, číslovaný znak, úhel a čtvrtina jen jako pomůcka, otvírák); `decompose(word, mode, rings)`, `decompose_spellings(...)` → `Envelope` s `Variant` (svaz kusů, čtení lavic, spojené úseky ligatur, `count()`, `fewest()`, `decompositions()` od nejlevnější pro člověka); `catalog(page, mode, rings)` pro f49v, f58r, f85r1, f66r (papír). Slovo i položka touž funkcí `unit_options` v módu `wheel` (výchozí: `sh`, `ch` a lavice s vysokým znakem znaky, jak jsou psané; lavici žádný výstupní prstenec nemá, slovo s ní se nerozloží a `Variant.off_wheel()` / `Envelope.off_wheel` ten znak jmenují), `wheel_before_9nov` (`SPLIT_MODE`, pro reprodukci: lavice jako kanon `e` X `e`, otvírák `c` = místo 16 řady + X, ligatura X `ee` / X `ch` v jednom kusu; holé `c` i jako otvírák) nebo `bench` (kanon do 1. 11.: `ch` = `ee`, `sh` = lavice); rodina `a` jeden znak, ale řez uvnitř dovolený a počítaný; žádné kotouče ani otočení. Testy `tests/box/wheel/test_envelope.py` |
| `geometry_vm.py` | geometrie kola jako data pro VM2, vrstva 1 (oddíly „Geometrie pro VM2“ a „Tabulky pro VM2“ níž): kotvy `ANCHORS`, `aim`, `Rotation`, `pair_choices`, `rotation_count`; tahy `thread`, `above`, `below`, `opposite`, `step`, `find_sign`, `pointer` (nit / pravítko na místě řady, výchozí bod střed); `Crossing` (položka nebo mezera, řez po znacích kola, `joined` čtení běhu, `readings(mode)`); běhy `RunRule`, `runs`, `Run`, `RunCrossing`, `targets`; `build_tables` → `Tables` (`save`, `load`, `lookup`, `dense`). Příkazová řádka `python -m box.wheel.geometry_vm pointer 2 --point 0`, `runs`, `count --layout 1\|2\|34 --mode joined`, `tables out.npz --layout 12\|34 --run-gap 1.2`. Testy `tests/box/wheel/test_geometry_vm.py` |
| `thread.py` | kusy pod jednou nití (`Spot`, `spots`), slovo z jedné niti s přesnými otočeními disků (`compositions`, `one_thread_turns`), úhel jako lidské nastavení (`point_at`, `row_place`); geometrie, žádná volba písaře |
| `ways.py` | způsoby a škrtání (10. 11. 2026): `wirings(layout)` (který disk nese značku řezající který prstenec), `Wired(layout, wiring, rule).ways(word, most)` (každý způsob, jak kolo o třech discích napíše slovo z jednoho až `most` kusů při jedné poloze), `left(rows, turning)` (co ze způsobů zbyde, když se mezi sousedními slovy otočí nejvýš jeden disk, a kde se řada trhá), `describe(way)` (co leží pod každým řezem). Testy `tests/box/wheel/test_ways.py` |
| `windows.py` | okno po prstenci (16. 11. 2026): souvislý běh znaků mezi dvěma čarami, který nehledí na konec položky. `ring_items(ring)`, `runs(items, longest)` (každý běh s položkou, kde začíná, a počtem hranic, které přejde), `ways(word, found, windows)` (slovo jako jedno až několik oken), `kind` (`INSIDE`: jde i uvnitř položek, `OVER`: jen přes hranici), `borders` (která sousedství slovo potřebuje). Testy `tests/box/wheel/test_windows.py` |
| `blocks.py` | prstenec jako bloky po kruhu (16. 11. 2026): položka s mezerou před sebou a znaky s úhly, takže jde položky rozdat v novém pořadí a prstenec znovu rozložit i s úhly. `blocks_of(ring)`, `origin_of(ring)` (úhel kola, od kterého se prstenec počítá: konec poslední položky), `dealt(wheel, rng)`, `laid(blocks)` (znaky, oblouky, blok každého znaku), `runs_of(laid, ending)` (každý běh znaků přes konce položek s obloukem, kde smí stát nit: před prvním znakem, nebo za posledním), `borders_of(blocks)` (hranice sousedních položek jako dvojice znaků s obloukem mezery), `turns_of(first, second)` (pootočení druhého prstence proti prvnímu, při kterých jedna nit stojí v obou obloucích). Testy `tests/box/wheel/test_blocks.py` |
| `dealt_items.py` | nula rozdaného kola na úrovni `cut` (21. 11. 2026), takže ji řeže všechno nad `cut.items` (dialing, knife, compose, disc): `dealt_rings(rings, rng, kept, pooled)` položky každého prstence rozdané mezi jeho místa (s `pooled` mezi místa všech daných prstenců), glyfy a jednotky natažené na oblouk místa, položky se značkou (`knife.SPECIAL`) stojí; `laid_onto`, `holds_mark`; `install(seed, rings, kept, pooled, matched)` nahradí `cut.items` pro celý proces a odmítne proces, který už řezal (kolo pak drží mezipaměti); s `matched` (22. 11. 2026) jde položka jen na místo položky se stejným počtem znaků (`of_one_length`), takže si znaky drží nakreslenou šířku: volně rozdané kolo položí jednoznakovou položku přes dlouhé místo a její znak pak zabere až 7 znaků řady (`pair_readable widths`). Obdoba `angle_rings.dealt` pro kolo podle úhlu. Testy `tests/box/wheel/test_dealt_items.py` |
| `rays.py` | co leží na paprsku kola v nakreslené poloze (7. 12. 2026; čtení „kmen dá paprsek, úprava prstenec“): paprsek jde středem položky řady na prstenci 2 (čtvrť 0 až 3, místo 0 až 16), `ray_angles()` jsou jejich úhly, `under(items, angle)` jednotka kánonu prstence, jejíž oblouk úhel drží (v mezeře ta s bližším okrajem), `table(rings)` znak na každém (čtvrť, místo, prstenec); prstenec 2 je řada sama, prstence 1, 3, 4 se čtou pod paprskem, s prstenci z `dealt_items.dealt_rings` tytéž paprsky přes rozdané kolo (nula: pevná poloha disků je jen pevná tabulka). `drawn_rings()` dá prstence ve tvaru pro `dealt_rings`. Testy `tests/box/wheel/test_rays.py` |
| `knife.py` | značka kola jako nůž, bez niti (10. 11. 2026): `markers` (znak položky jako čára; `SPECIAL` = zobáčky a znaky, které text nepíše), `knives(layout, …)` (značka a prstenec na jiném disku), `under(wheel, knife, atom)` (co pod značkou leží, jak kolo stojí), `reach(knife, rule)` (pro každý kus oblouky vzájemného otočení obou disků, z `cut.where`), `turns` a `writes(layout, program, word, rule)` (při kterém otočení vnitřního disku program napíše slovo; kolo o dvou discích). Kolo o třech discích: `stands(layout, program, word, rule)` (polohy jako oblouky tří vzájemných otočení, `Stand`), `standing` a `stood` (jedna poloha jako otočení disků pro `disc.Wheel`), `chains` (slova v řadě, mezi sousedy se pohne nejvýš jeden disk), `most_held` (nastavení dvou disků, při kterém vyjde nejvíc slov řady, třetí nese); `reach(…, moved)` posune položky prstence (nula). Na místě značky na jejím disku tam nezáleží. Testy `tests/box/wheel/test_knife.py` |
| `dialing.py` | disk nastavený značkou na znak řady (13. 11. 2026; RemoteFox 10. 11.: „určitě se nenastavují na uhel, ale na znak“): `place_angles` (68 míst řady, místo 0 = `o` na čáře začátku), `turns(dial)` (otočení disku, když jeho značka leží na každém místě), `table(knife, kind, rule, marker_dial, ring_dial)` (kus, který nůž uřízne při každé dvojici míst; druhy `whole`, `before`, `after`, `on`; pravidlo `both` odmítá), `crossed` (totéž jako fakt, s pamětí); kolo `12\|3\|4`, řada stojí |
| `two_discs.py` | kolo o dvou discích čtené po paprscích řady (7. 12. 2026; hypotéza vnější čtenářky, osa, ne fakt): prstence 1 a 2 stojí, vnitřní disk (3 + 4) je nastavený značkou (`drawn`, `v3`, `v4`) na znak řady (`turn` 0..67) a stojí. `Discs.drawn()` / `Discs.dealt(seed)` (nula `matched` jako data, víc kol v jednom procesu, nic se neinstaluje), `standing(turn, dial, reach)` → `Standing`: pro každé z 68 míst řady, co jeho paprsek potká na prstenci 1 a na prstencích 3 a 4 (`Lying`: položka, znak pod paprskem, počet znaků řady nad položkou po paprsek a od něj; `reach` = hnízdo, i sousední položky). `Shape(outer, inner, ring)` říká, co se opíše (celá položka, hlava / konec měřený počtem na řadě nebo znakem pod paprskem, znak řady sám), `Standing.table(shape)` → `Table`: šifrovač `write(letter, quarter)` a dešifrovač `read(word)` (množina písmen: jedno = přečteno, víc = nejednoznačné), `ways_at` (z které položky slovo je). Testy `tests/box/wheel/test_two_discs.py` Od 8. 12. 2026: krok vynechání `Skip(what, when)` na vnitřním kusu (`under`, `first`, `o`, `beak`, `row`; `always` nebo podle stavu `on1 on3 on4 off1 off3 off4`), `Standing.table(shape, skip)`; osy šířky paprsku ve `standing(turn, dial, reach, slack, nest, count)`: `count` = jak se počítá soused hnízda (`item` přes celou položku jako 7. 12., `edge` jeden znak řady), `nest` = hnízdo / tolerance na `both`, `outer`, `inner`, `slack` = tolerance paprsku ve zlomku místa řady (0,5 = ± půl místa); nuly, které hnou `oteeody`: `Discs.dealt(seed, matched=False)` a `Discs.dealt(seed, slip=True)` |
| `two_beats.py` | dva takty a dva ukazatele nad `two_discs` (8. 12. 2026; složení kusů z 4. až 8. 12., návrh vnější čtenářky, osa, ne fakt): takt vnějšího kmene je tabulka `two_discs` při natočení (`Cipher.outer(setting)`: slovo → písmena řady), takt okna je druhý ukazatel stojící na místě řady (`Window(anchor, width, bare)`), který na vnitřním disku vidí 1 až 3 sousední položky prstenců 3 a 4, a slovo je `ch` / `sh` (s `bare` i nic) + konec položky řezaný kdekoli (`Cipher.inner(setting)`: slovo → `Cut(prefix, ring, off, at)`); `Setting(turn, skip)` je stav úseku (natočení, vynechání `o`), `Bench(kind, steps)` + `settings_along` krok natočení na lavici (`step` jeden pro knihu, `sign` podle vysokého znaku, `skip` přepne vynechání, `none`), `beats_along` pořadí taktů po slovech řádku (lavice ho smí otočit); pár `Cipher.write(beat, symbol, setting)` / `read(beat, word, setting)`, `ambiguous`, `shown(discs, turn, anchor, width)`. `two_discs.py` se nemění (jeho otisk je v hotových registracích). Testy `tests/box/wheel/test_two_beats.py` |
| `readers.py` | **hypotézy o písaři, ne fakta o kole:** chamtivý čtenář (`greedy`, pravidla remíz), nejméně poloh niti (`fewest_positions`, `line_walk`, `movement_walk`); přesunuto z `thread.py` 10. 11. beze změny kódu |
| `moves.py` | **hypotézy o písaři, ne fakta o kole:** čtyři otočné disky mezi slovy řádku (RemoteFox 8. 11.: „budeme muset predpokladat ze se toci vsechny 4. nebo tri“), nit stojí, disky se točí: `shapes_of` / `inner_shapes` (tvary slova z jedné polohy pod seskupením, prořezané), `solve_free` (nejméně tahů na řádek, pak kusů; `holds` co drží ve všech řešeních), `Step` + `solve_step` (krok předepíše tahy a volbu tvaru podle stavu kola; nastavení, které napíše nejvíc slov, a u ostatních `breaks`: který disk a o kolik), `wheel_state` (co leží pod nití na každém prstenci, kam míří zobáčky), plant `plant_word` / `plant_line`. Přesně na intervalech, intervaly očíslované po discích (`DiscArcs`). Testy `tests/box/wheel/test_moves.py` |
| `__main__.py` | příkazová řádka `ruler`, `thread`, `word` |

Testy: `tests/box/test_wheel_ruler.py` (úhly rostou uvnitř položky, pravítko na 202,3° protne `okeey` a na 22,3° `okey`, `dairal` nad `v`, otáčení a skládání proti pravítku).

## Vytaženo ve fázi 1b refaktoringu (30. 10. 2026)

Moduly s jmény, která živý kód bral z lamačů a analýz; těla doslova, importuje se `from box.wheel import readback` apod. (balík je nere-exportuje, `box.wheel.Wheel` zůstává disk po úhlech).

| modul | co | odkud |
|---|---|---|
| `readback` | svět vlny 1: `World`, `Page`, `WheelTable`, `PieceTable`, `Batch`, `Member`, `Machine` (`BATCHES`, `MEMBERS`, `MACHINES`), `make_text`, `forward`, `word_move`, `Reader`, `decode`, `measure`, `null_draw`, `reading_report`, `top_table`, jazykové modely čtení | `geo_readback.py` |
| `machine_spaces` | stroje vlny 2: `SPACES`, `space_batches`, `space_members`, `Batch`, `Member`, `Machine`, `Wheel`, `real_wheel`, `r1beak_angles`, `events`, `write` | `geo_readback2.py` |
| `atlas` | atlas kola: `load_wheel`, `RINGS`, `word_readings`, `PieceIndex`, `PathTable` (čte tabulku prstenců a čtení sám, ne přes `box.sources`) | `wheel_atlas.py` |
| `icount` | počet `i` jako instrukce: `DISCS`, `codes`, `groups`, `Fit`, `Shim`, `within`, `plug_in_mi` | `icount_instruction.py` |
| `programs` | `Wheel` programů hrubé síly (`Program`, `cut_turn`) | `wheel_programs.py` (archiv) |
| `device_letters` | `fold` textu do písmen řady (`FOLD`, `LETTERS`) | `f57v_device.py` (archiv) |

Příklad: `from box.wheel import readback; world = readback.World.build(); page = readback.Page.of_f66r()`.
