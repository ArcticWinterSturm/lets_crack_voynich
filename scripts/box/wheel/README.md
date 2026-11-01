# Kolo jako disky, které se otáčejí po úhlech: `box.wheel`

Základ, na kterém se zkoušejí hypotézy o kole f57v (RemoteFox 26. 10. 2026: „position-aware buffery v paměti … rotovat ty buffery posunama, akorát ne po buňkách, ale po úhlech“; „nit do středu kola, nebo pravítko, a opisovat, co je na druhé straně, a půlku z toho slova“). Prstenec je buffer položek a každá jednotka v nich nese změřený oblouk (`box.sources.wheel.glyphs`, měření `scripts/f57v_glyph_angles.py`). Disk je souvislá skupina prstenců, která se točí jako jeden kus.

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

- **Data:** položky prstenců 1–4 a změřené oblouky jejich glyfů z `box.sources.wheel.glyphs`. **Znak kola** = glyf, jen `ch`, `sh` a `169v` jsou jeden znak (`pchchy` = `p ch ch y`); čtení `units` se pro řez nepoužívá (nese ještě `ch` = `e e`).
- **Ukazatel** (RemoteFox 1. 11.: „dva druhy pointerů … pravítko a nit. a krokování pravítka a nitě jako program counter“, „krokovalo by se po řadě 2“): stojí na místě řady (prstenec 2, místa 0–67) a jde středem; **nit** protíná prstence na své straně (`front`), **pravítko** i naproti (`back`, +180°). Točí se s kotoučem prstence 2.
- **Bod položky**, kterým čára prochází: `point` = zlomek oblouku, výchozí 0 = **začátek položky**. Pásy `images/teorie/f57v_strips_q*.jpg` kreslí sloupec na začátku každého znaku řady a RemoteFox čte nad ním a pod ním; se středem položky by nad 169v ve čtvrtinách 2 a 4 bylo `yty` a `shkeal`, ne mezera, kterou čte.
- **Natočení**: rozvržení kotoučů z `disc.LAYOUTS` (výchozí `12|34`, nejvýš tři kotouče podle zadání; čtyři kód umí taky). Mezi každými dvěma sousedními kotouči je **pár**; jeho natočení je volba: 0 = kresba, jinak **zamíření** kotvy jednoho kotouče na položku druhého (`aim`). Otočení vnitřního kotouče páru proti vnějšímu = úhel hrotu kotvy − úhel bodu cíle (cíl se postaví pod hrot), v rozsahu (−180, 180]. **Hrot kotvy** = střed jejího glyfu `v` (změřený). Žádná mřížka 68 kroků. `Rotation.zero(layout)` = kolo, jak je nakreslené; `Rotation.of(layout, *aims)` = nejvýš jedno zamíření na pár; `Rotation.wheel()` dá touž polohu jako `disc.Wheel`.
- **Kotvy** `ANCHORS` (konfigurace, výchozí podle zadání): holé `v` u nuly r1:0 (308°), r4:1 (305°), r3:30 (292°); `vs` r1:3 (332°), `v` vedle `r` r1:35 (195°), `vo` r3:20 (173°); `v` řady r2:4, 21, 38, 55. Kotva míří jen na sousední kotouč; cíle = všechny položky prstenců `target_rings` druhého kotouče (výchozí 1–4).
- **Průsečík** (`Crossing`): položka (místo na prstenci od 0) nebo **mezera** (`GAP` = −1, s položkami vlevo a vpravo od čáry); `clearance` ve stupních: kladná uvnitř položky (k bližšímu konci), záporná v mezeře (k bližší položce). `tolerance` (výchozí 0) dovolí mezeru užší než tolik vzít jako bližší položku; průsečík si ale nechá zápornou `clearance` (`is_gap`), takže mezera zůstává rozpoznatelná (podmínka selhání pro lavici), nikdy tiše nejbližší položka.
- **Řez** (RemoteFox 1. 11.: „krokování po pozicích znaku nití by ti dávalo dobrý plán co nad/pod řadou za slovo rozseknout jak“): `cut` = počet znaků kola vlevo od čáry (před ní po směru hodin); znak, kterým čára prochází, jde na stranu, kde ho je víc. `through` = index znaku, kterým čára prochází (−1 = v mezeře inkoustu mezi znaky, čistý řez), `margin` = stupně k nejbližšímu středu znaku, kde by se řez překlopil (přesnost řezů ±0,1 až 0,35°, oddíl Přesnost). `Crossing.halves()` dá obě půlky.
- **Tahy** z libovolné položky (prstenec, místo): `thread` (týž úhel na prstenci k, `side=BACK` naproti přes střed), `above` / `below` (sousední prstenec ven / dovnitř, na pásech nad / pod), `opposite`, `step(crossing, k)` (k-tá položka vpravo, k < 0 vlevo; z mezery +1 = položka vpravo od čáry, −1 vlevo), `find_sign(text, ring, fold)` (položky téhož znaku, `fold` např. `{"p": "f"}`, výchozí bez sloučení). Krok po vstupním prstenci není (RemoteFox: „žádné rot1“).
- **Střed**: úhly jsou polární kolem `SCAN_CENTRE`; osm kružnic napasovaných na sken má střed 0,6 až 4 body vedle, což posune úhel nejvýš o 0,25° (prstenec 4), méně než přesnost řezů. Čára jde rovně přes `SCAN_CENTRE`.
- **Hrany**: úhly se zaokrouhlují na 1e-9°, aby čára přesně na začátku položky (zamíření cíl pod hrot, ukazatel na vlastní položce) padla deterministicky dovnitř.

## Tabulky pro VM2

`build_tables(layout, anchors, target_rings, rings, point, tolerance)` → `Tables`; `save(path)` zapíše jeden `.npz` (`np.savez_compressed`), `Tables.load(path)` ho načte a odmítne jiný `format`.

**Natočení** = n-tice voleb, jedna na pár (pár j mezi kotoučem j−1 a j, volba 0 = kresba). Průsečík na prstenci k závisí jen na párech mezi kotoučem prstence 2 a kotoučem prstence k (`meta.rings[k].pairs`), proto má každý prstenec vlastní tabulku indexovanou jen jejich volbami (`np.ravel_multi_index`, první pár nejpomaleji). U dvou kotoučů je to jeden index volby; prstence na kotouči prstence 2 mají tabulku s jedním řádkem.

| pole v `.npz` | tvar | typ | co |
|---|---|---|---|
| `ring{k}_item` | [T_k, 68, 2] | int16 | místo položky na prstenci k (od 0), −1 mezera |
| `ring{k}_cut` | [T_k, 68, 2] | int8 | znaků kola vlevo od čáry (u položky vzaté tolerancí 0 nebo všechny) |
| `ring{k}_through` | [T_k, 68, 2] | int8 | znak, kterým čára prochází, −1 mezi znaky nebo mimo položku |
| `ring{k}_clearance` | [T_k, 68, 2] | float32 | stupně: + uvnitř položky, − v mezeře |
| `ring{k}_margin` | [T_k, 68, 2] | float32 | stupně k nejbližšímu středu znaku, NaN mimo položku |
| `ring{k}_left`, `ring{k}_right` | [T_k, 68, 2] | int16 | položka vlevo a vpravo od čáry (uvnitř položky ona sama) |
| `ring{k}_turn` | [T_k] | float64 | otočení kotouče prstence k proti kotouči prstence 2 |
| `same_sign` | [68, 4, w] | int16 | pro místo řady a prstenec 1–4 místa téhož znaku, doplněno −1 |
| `meta` | skalár | str | JSON níž |

Osy: T_k = kombinace voleb párů prstence k, 68 = místo řady, na kterém stojí ukazatel, 2 = strana (0 `front` = nit, 0 a 1 = pravítko). `meta`: `format` (`vm2_geometry/1`), `layout`, `discs`, `pointer_ring`, `sides`, `pointers` (`thread` [0], `ruler` [0, 1]), `point`, `tolerance`, `gap`, `anchors`, `target_rings`, `pairs` (každá volba: kotva, cíl s textem, otočení; volba 0 `null`), `rings` (pro každý prstenec `pairs`, `shape` a položky s místem, textem, druhem, obloukem a znaky kola s oblouky a kvalitou měření), `source` (sha tabulky prstenců a úhlů glyfů).

**Převod jedním krokem:** `Tables.dense(field)` → [rotace, 68, 2, 4] (rotace = rozvinuté volby všech párů, prstence 1–4 v posledním rozměru); `Tables.lookup(ring, choices, place, side)` jeden záznam.

Velikost (výchozí kotvy, všechny cíle; v paměti všechna pole, soubor komprimovaný):

| řez | volby párů | natočení | tabulky | v paměti | soubor |
|---|---|---|---|---|---|
| `12\|34` | 820 | 820 | r3, r4 [820, 68, 2] | 3,6 MB | 0,84 MB |
| `1\|234` | 760 | 760 | r1 [760, 68, 2] | 1,7 MB | 0,41 MB |
| `123\|4` | 466 | 466 | r4 [466, 68, 2] | 1,0 MB | 0,26 MB |
| `1\|2\|34` | 409 × 469 | 191 821 | r1 [409, …], r3, r4 [469, …] | 3,0 MB | 0,71 MB |
| `1\|23\|4` | 604 × 310 | 187 240 | r1 [604, …], r4 [310, …] | 2,0 MB | 0,50 MB |
| `12\|3\|4` | 456 × 102 | 46 512 | r3 [456, …], r4 [46 512, …] (přes oba páry) | 103 MB | 24 MB |

Jedna kotva (holé `v` r1:0) na prstenec 3 u `12|34`: 32 natočení (31 + kresba). Stavba všech tabulek pod 4 s; `12|3|4` ~200 MB špičky (po kusech po 2 048 natočeních).

## Co tu zatím není

- nula pro skládání (otočené prstence, položky přeházené mezi místy, slova řádku v jiném pořadí; návrh na konci `data/results/2026-10-26_f76r_ruler_line/f76r_ruler_line_run.txt`);
- řez uvnitř jednotky (lavice `ch` = `e e` rozříznutá napůl): dnes jde jednotka na čáře celá do jedné půlky;
- pool: jako `box.sources` zatím jen lokálně.

## Soubory

| soubor | co dělá |
|---|---|
| `disc.py` | `Wheel` (rozvržení, `stacked`, `rotate`, `turn`, `at`, `ruler`, `thread`), `Cut`, `Ruler`, `LAYOUTS` |
| `compose.py` | `pieces`, `placements`, `step_between`; `Piece`, `Placement` |
| `envelope.py` | obálka (RemoteFox 1. 11.): `index(mode, rings)` každý souvislý běh písmen každého čtení každé položky výstupních prstenců (výchozí 1–4; bez prstence 2 = řada jen vstup) → `Location` (prstenec, místo prstence od 0, položka, písmena a glyfy v položce, celá / řez, řez rodiny `a`, číslovaný znak, úhel a čtvrtina jen jako pomůcka, otvírák); `decompose(word, mode, rings)`, `decompose_spellings(...)` → `Envelope` s `Variant` (svaz kusů, čtení lavic, spojené úseky ligatur, `count()`, `fewest()`, `decompositions()` od nejlevnější pro člověka); `catalog(page, mode, rings)` pro f49v, f58r, f85r1, f66r (papír). Slovo i položka touž funkcí `unit_options` v módu `wheel` (výchozí: `sh`, `ch` znaky kola; lavice s vysokým znakem jako kanon `e` X `e`, otvírák `c` = místo 16 řady + X, ligatura X `ee` / X `ch` v jednom kusu; holé `c` i jako otvírák) nebo `bench` (kanon do 1. 11.: `ch` = `ee`, `sh` = lavice); rodina `a` jeden znak, ale řez uvnitř dovolený a počítaný; žádné kotouče ani otočení. Testy `tests/box/wheel/test_envelope.py` |
| `geometry_vm.py` | geometrie kola jako data pro VM2, vrstva 1 (oddíly „Geometrie pro VM2“ a „Tabulky pro VM2“ níž): kotvy `ANCHORS`, `aim`, `Rotation`, `pair_choices`, `rotation_count`; tahy `thread`, `above`, `below`, `opposite`, `step`, `find_sign`, `pointer` (nit / pravítko na místě řady); `Crossing` (položka nebo mezera, řez po znacích kola); `build_tables` → `Tables` (`save`, `load`, `lookup`, `dense`). Příkazová řádka `python -m box.wheel.geometry_vm pointer 2`, `count --layout 1\|2\|34`, `tables out.npz --layout 12\|34`. Testy `tests/box/wheel/test_geometry_vm.py` |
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
