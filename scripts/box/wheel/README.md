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
