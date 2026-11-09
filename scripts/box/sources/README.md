# Odkud brát data: krabička 1, `box.sources`

**Každý nový skript bere rukopis, kolo f57v, list f66r a dobové korpusy odsud, ne ze souborů.** Surový zdroj (`data/ZL3b-n.txt`, `remotefox/cteni/`, `papir_prepis.txt`, `data/f57v_prstence.tsv`, `data/period/` …) otevírá jen tenhle balík; skript, který ho otevře sám, shodí test `tests/box/test_sources_only_door.py`.

- **Výchozí čtení je RemoteFoxovo** tam, kde stránku přečetl sám (`remotefox/cteni/*.txt`, dnes f49v a f66r), jinde ZL. ZL dostane jen ten, kdo napíše `reading="zl"`.
- **Alternativy po výskytu, všechny:** slovo nese každou variantu `{a|b}`, kterou RemoteFox zapsal, ne jen první, a každé čtení jednotek podle kanonu: `ch` a `sh` jsou znaky kola, jedna jednotka každý (T139, RemoteFox 1. 11.: „na kole jsou tak je řešit nebudeme a nebudou to ee a tak“; 7. 11.: „ch se nemá číst jako ee“), lavice s vysokým znakem (`ckh`, `cth`, `cph`, `cfh`) a holé `c` před vysokým znakem (`ct` …) jedna jednotka, jak je psaná (RemoteFox 9. 11.: „nechci cth nadále rozkládat na ete a tak podobně“); kolo pro ni položku nemá. Čtení před 9. 11. (lavice `e` + znak + `e` ve třech pořadích) je pojmenovaný profil `sources.BENCH_BEFORE_9NOV` (`bench="split"`), čtení před 7. 11. (navíc `ch` = `e e`, `sh` lavice s `s`, `r`, `d` nebo `y`, dvanáct čtení) `sources.BENCH_BEFORE_7NOV` (`sh_bench` + `ch_bench` + `bench="split"`), obojí pro reprodukci starých běhů; devět čtení bez `y` jako `Alphabet(sh_bench=True, ch_bench=True, sh_letters=SH_BEFORE_26OCT, bench="split")`. `word.readings()` je dá všechny, kanonické první.
- **Každý výstup nese zdroj** (`Source`: soubor, sha256, čtení, poznámka). První řádek každého výpisu je `sources.banner(...)`.
- **Cesty se berou od `__file__`** (`paths.py`), ne od pracovního adresáře: totéž z kořene repa, z `data/` i z jiné složky.
- **Zatím jen lokálně.** Runner už umí balík kódu s `scripts/box/**` (`.py`, `.json`, `.md`, `.tsv`), ale úloha pro pool na `box.sources` stát smí až po deployi balíku s `box/` (dvoufázový deploy, krok 1 návrhu architektury dat); ověří to sonda `scripts/pool/box_bundle_probe.py`.
- **Malá data, která datový balík poolu nenese, jedou v balíku kódu** ve `scripts/box/sources/data/` (`paths.BUNDLED`): tabulka úhlů glyfů f57v leží jen tam; `papir_prepis.json` je přesná kopie `papir_prepis.txt` (text a sha256 týchž bajtů). Originál v kořeni repa je pravda a zůstává, kde je; test `tests/box/test_sources_bundled_data.py` spadne, když se kopie rozejde, obnoví ji `python -m box.sources f66r copy`. Jiné přípony než `.py`, `.json`, `.md`, `.tsv` runner nerozbalí (test to hlídá).

## Jak to zavolat

`box` leží ve `scripts/` a importy jsou ploché, takže `scripts/` musí být na `sys.path` jako u každého skriptu projektu: z kořene repa `PYTHONPATH=scripts`, z `data/` `PYTHONPATH=../scripts`.

```python
from box import sources

text = sources.pages()                       # celý rukopis: stránky → odstavce → řádky → slova
print(sources.banner(text))                  # první řádek výpisu: zdroje se sha256 a abeceda
for word in text.words():
    word.readings()                          # všechna čtení slova v písmenech kola, kanonické první
```

## Co chci → co zavolat

| co chci | volání | zdroj | výchozí |
|---|---|---|---|
| rukopis po stránkách, rukou, jazycích | `sources.pages(hands="23", language="B", kind="P")` | jeho čtení + `data/corpus/tokens.tsv` (ZL) | jeho čtení, kde je |
| jednu stránku | `sources.page("f66r")` | totéž | jeho čtení, kde je |
| řádky / slova | `sources.lines(...)`, `sources.words(page="f66r", hand="1")` | totéž | totéž |
| jen ZL | `sources.pages(reading="zl")` | `data/corpus/tokens.tsv` (staví `corpus.py build` z `data/ZL3b-n.txt`) | – |
| vrstvy `corpus.py` | `sources.pages(reading="zl", layers=metrics.LAYERS["careful"])` | totéž | bez vrstev |
| které stránky přečetl | `sources.read_pages()` | `page_readings.READ_BY_REMOTEFOX` | – |
| jeho čtení proti ZL | `sources.diff("f66r")` | `page_readings.line_changes` | – |
| jiná abeceda | `alphabet=sources.RS_HOOK`, `sources.Alphabet(merge_pf=True)` | `canon_alphabet.unit_readings` | `sources.CANON` |
| zdroje nastavené přepisem a profilem (baterie analýz) | `sources.using("remotefox", "canon")` → `.pages(...)`, `.page`, `.lines`, `.words`, `.hooked()`, `.describe()`; profil podle jména `sources.alphabet.named("rs_hook+bench=mark")` | jako `pages`; pod `remotefox` vrstvy učené na textu (`bucket` …) jen na stránkách ZL, jeho stránky drží jeho dělení slov | `remotefox`, `canon` |
| profil abecedy (jméno a sha) | `sources.CANON.profile()` → `{"name": "canon", "sha": …}`; jméno = přepínače odlišné od kanonu (`rs_hook`, `bench=mark`) | sha256 kanonické podoby přepínačů (`Alphabet.switches()`) | `canon` |
| co je lavice (T128) | `sources.Alphabet(bench="mark")`, `bench="split"` | lavice = značka `^` + znak (`cth` = `^ t`; s `ch_bench` i `ch` = `^`) / `e` + znak + `e` ve třech pořadích (`BENCH_BEFORE_9NOV`) | `bench="unit"`: jednotka, jak je psaná (`cth`; s `ch_bench`, `sh_bench` i `ch`, `sh`) |
| kolo f57v, prstence 1 až 4 | `sources.wheel.rings()`, `items(2)` | `data/f57v_prstence.tsv` + `f57v_reading.joined` | jeho čtení kola |
| řada sedmnácti (68 položek) | `sources.wheel.row()` | totéž | totéž |
| geometrie, střed | `sources.wheel.geometry()`, `sources.wheel.centre()` | totéž, slova středu z `f57v_drawing` | totéž |
| stroj pro programy | `sources.wheel.device()` | `box.wheel.programs.Wheel` nad `rings()` | totéž |
| úhel každého glyfu a jednotky v položce (prstence 1–4, střed = 0, `dairal` = 5) | `sources.wheel.glyphs(1)`, `glyph_rings()` | `scripts/box/sources/data/f57v_glyph_angles.tsv` (změřeno na skenu, `scripts/f57v_glyph_angles.py`) | jeho čtení kola |
| pravítko, nit, otáčení disků | `box.wheel` (`scripts/box/wheel/README.md`) | nad `glyphs()` | disky `12\|34` |
| kde slovo stojí: kus řádku za kresbou, znak navíc před řádkem, typ lokusu (podtyp popisku), obrázek stránky | `word.part`, `word.sign` + `word.sign_kind` (`"L"` / `"P"`), `word.locus_type` (`P0`, `Lz`, `Lf` …), `page.picture` | ZL: `corpus` (`part`, vrstva `letters`), značka lokusu v `data/ZL3b-n.txt`; jeho stránky: jeho `/`, znak lokusu ze ZL | oddíl „Kde slovo stojí“ |
| oddělovač před slovem a dělení řádku u nejisté mezery (8. 11.; RemoteFox: „ty mezery jsou ve voynichu dost .. ambigious“) | `word.before` (`"\|"` začátek řádku, `" "` mezera, `","` nejistá mezera, `"/"` zlom kresbou; `"+"` vrstva slovo uřízla, vynechala nebo posunula slovo před ním, `"?"` `Word` postavený bez oddělovače; `sources.SEPARATORS`), `sources.divisions(line)` (všech 2^n dělení, napsané první, každá `,` jednou slitá), `sources.joined(words)` (sousedi přes `,` jako jedno slovo) | jeho `,` a `/` (`page_readings.parse_line`); ZL `.` `,` `<->` (`corpus.Token.before`); papír f66r jen mezera a `,` (jeho `/` je `{a/b}`) | jak je napsáno |
| f66r řádky | `sources.f66r.lines()`; `"paper"`, `"zl"` | `remotefox/cteni/f66r.txt`; `papir_prepis.txt`; ZL | `cteni` |
| f66r sloupce s výškami | `sources.f66r.column()` | `data/f66r_sloupce.tsv` + jeho texty z `cteni` | – |
| f66r bloky (slovo sloupce + znaky + řádky) | `sources.f66r.blocks()`; `by="height"` | dělení podle `papir_prepis.txt` (kde není, jeho kopie `scripts/box/sources/data/papir_prepis.json`); podle výšky na skenu | podle papíru |
| tři podoby jeho f66r | `sources.f66r.forms()` | `cteni`, `papir_prepis.txt`, `remotefox/remotefox_f66r_alt_prepis.md` | – |
| dobové korpusy | `sources.corpora.languages()`, `texts("latin")`, `words("latin")` | `data/period/*.txt` | tokenizace `metrics` |

## Profil abecedy a lavice (T128, 30. 10.)

Profil = `Alphabet` se jménem a sha (`profile()`): sha256 jeho přepínačů v kanonické podobě, jméno `canon` pro přepínače kanonu, jinak přepínače, které se od kanonu liší. Nese ho registrace běhu (`box.control` přes `fingerprint()["profile"]`), takže běh pod jinou abecedou je jiná registrace. VM2 ať staví tabulky z profilu a trace nese jeho jméno ([zadání VM2](../../../docs/distributed/vm/wheel_vm2_zadani_2026-10-29.md), doplněk 29. 10.).

Zástrčka pro hypotézy o lavici: přepínač `bench` (RemoteFox 28. 10., TODO T128: „toggle na interpretaci znaku v lavici“, tři výklady: lavice jako samostatná jednotka / `e` + znak + `e` / lavice jako značka; 9. 11.: „nechci cth nadále rozkládat na ete a tak podobně“; 29. 10.: co písař z kola pro lavici bere, „je zatim otevrena otazka … option na to ze az to zjistime, neco tam zapadne“). Mění jen lavice v textu (`ckh` `cth` `cph` `cfh`, holé `c` před šibenicí; `ch` a `sh` jen pod `ch_bench` a `sh_bench`, jinak jsou to znaky kola); všechno ostatní čte jako kanon. Pod `unit` (výchozí) a `mark` stojí v textu znaky, které kolo nemá (`cth`, `^`; jen střed má `ocfhor`): kterou položkou kola se píšou (jeho otázka 29. 10.: je `e` na kole písmeno, nebo `c` z `ch`, které posílá znak do lavice), je hypotéza lamače nebo VM, ne volba zdrojů. Test `tests/box/sources/test_sources_profile.py`. Nová hypotéza = nová hodnota v `BENCHES` a větev v `Alphabet.bench_readings`.

## Kde slovo stojí (30. 10. 2026)

Data o místě slova, ne čtení (čtení se tím nemění, jen se dá zeptat, kde slovo stojí; dřív to analýzy braly z `corpus.tokens()` mimo dveře):

| pole | co | ZL | jeho stránky |
|---|---|---|---|
| `word.part` | kus psaní řádku, ve kterém slovo stojí (řádek, nebo část řádku na jedné straně kresby; FAKTA A35: písař začíná za kresbou znovu), od 1 | `corpus` `part` (ZL `<->`) | jeho `/` v `remotefox/cteni` |
| `word.sign`, `word.sign_kind` | znak navíc před řádkem, který vrstva `letters` korpusu ubírá prvnímu slovu (FAKTA A23): `"L"` v řádku, `"P"` na prvním řádku odstavce; jen na prvním slově, které dá první token řádku, jinde `""` | `corpus` `letter` (`L:y`) | znak, který vrstva dá témuž lokusu v ZL (jeho první slovo jím začínat nemusí) |
| `word.locus_type` | typ lokusu v ZL: druh a písmeno za ním (`P0`, `Pb`, `Lz`, `Cc` …); podtypy popisků `Lz` `Ln` postava, `Lt` voda, `Ls` hvězda, `Lf` `Lp` rostlina, `Lc` nádoba, `L0` `La` `Lx` jiné | značka lokusu v `data/ZL3b-n.txt` (`manuscript.locus_types()`) | týž lokus v ZL |
| `page.picture` | obrázek stránky (`$I`: `H`, `A`, `Z`, `B` …) | `corpus` `picture` | ZL |

Slovo samo (`written`, `units`) se podle vrstev nemění: pod vrstvou `letters` je na stránkách ZL znak už ubraný (kmen), na jeho stránkách ne (naučené vrstvy na ně nesahají, `setting.py`). Testy `tests/box/sources/test_sources_placement.py` (každé slovo ZL proti svému tokenu `corpus`, jeho `/`, znak jeho lokusu, obrázek).

## Čtení a jeho meze

- **Jeho stránky.** Pravda je `remotefox/cteni/<stránka>.txt`, jediný soubor listu, který RemoteFox edituje sám. Načítá ho `page_readings` (na poolu ze `scripts/page_readings.json`; starý svazek proti souboru = chyba). Stránka, jejíž šablonu ještě nevyplnil (f58r, f85r1, f85r2), je ZL a zdroj to říká poznámkou „not filled yet (= ZL)“.
- **Slovo** (`sources.Word`): `written` = hlavní EVA, `variants` = všechny EVA podoby (u ZL jedna), `units` = jednotky hlavní podoby se všemi čteními, `alternatives` = jednotky každé podoby, `page`, `locus` (`f66r.50`), `line`, `index` (od 0), `hand`, `language`, `kind`, `uncertain` (jeho `?`), `source`, `before` (oddělovač před slovem). Varianty, které řežou slovo jinak (`dai{r|s}` = `d air` / `d a i s`), drží obojí.
- **Alternativa ZL** `[a:b]` vstupuje jako první, stejně jako v `corpus`.
- **Vrstvy `corpus.py`** (noise, letters, careful … merged) platí na slova ZL přesně jako `corpus.words_of`. Na jeho stránkách zatím jen vrstvy, které slovo vynechají (`unreadable`, `noise`). Ostatní se učí na celém textu a `corpus` je dnes učí jen na první variantě jeho slov, tedy by jeho alternativy zahodil; proto je to na jeho stránce chyba, ne tichá ztráta. Přijde v kroku 4 návrhu.
- **Starý `corpus.py` se nemění:** jeho výchozí čtení zůstává ZL pro všechny stávající skripty. Živé rodiny přejdou na `box.sources` později, s novým tagem `_rf` v jménu úlohy, aby se staré a nové výsledky nemíchaly.

## f66r: tři podoby jeho čtení

`remotefox/cteni/f66r.txt` je pravda. `papir_prepis.txt` (11. 10.) je jeho čtení z papíru ve vlastním zápisu (`(ch)`, `(sh)`, `{a/b}`, `|p|`) a dostaneš ho jako `f66r.lines("paper")`; kde kořen repa není (pool), čte se z přesné kopie v balíku a `Source` to říká jménem souboru (sha256 je táž, `f66r.paper_text()`). Stránka `remotefox/remotefox_f66r_alt_prepis.md` ho nese doslova. `sources.f66r.forms()` je porovná slovo po slovu i s oddělovači (stav 26. 10.: 32 řádků textu shodných; liší se znak 22 sloupce, papír `c`, `cteni` `e`, a v popisku pod kresbou papír `cheg`, `cteni` `chem` podle kanonu `g` = `m`; stránce `.md` chybí komentovaný konec souboru s popiskem).

## Z příkazové řádky

```
PYTHONPATH=scripts ~/voynich_venv/bin/python3 -m box.sources words f66r          # z kořene repa
PYTHONPATH=../scripts ~/voynich_venv/bin/python3 -m box.sources words f66r       # z data/
```

| příkaz | co vypíše |
|---|---|
| `words f66r [--reading zl] [--alts] [--rs-hook] [--kind L]` | slova stránky v písmenech kola; `--alts` všechna čtení `[a\|b]` |
| `pages [--hand 1] [--language B] [--reading zl]` | stránky: ruka, jazyk, řádky, slova, zdroj |
| `diff f66r` | jeho čtení proti ZL |
| `wheel rings [--ring 2] [--reading transliteration]`, `wheel geometry`, `wheel centre` | kolo |
| `wheel glyphs [--ring 5]` | úhel každé jednotky v položce |
| `wheel ruler 202.3`, `wheel thread 202.3` `[--discs 1\|2\|34] [--stacked] [--turn 1=5.3]` | co pravítko (θ a θ+180) nebo nit protne na každém prstenci (`box.wheel`) |
| `f66r blocks [--by height]`, `f66r column`, `f66r forms` | list f66r |
| `f66r copy` | obnoví kopii `papir_prepis.txt` v balíku kódu |
| `corpora list`, `corpora words latin [--limit 50] [--tokenizer model]` | korpusy |
| `where` | každý surový zdroj: soubor, sha256, čtení, dveře do něj |

První řádek každého výpisu je banner se zdroji a jejich sha256.

## Rohatka

`tests/box/test_sources_only_door.py` projde všechny `scripts/*.py` (bez `scripts/box/`) a hledá jména surových zdrojů. Dnešní porušení stojí v `tests/box/door_allowlist.txt` (dvojice skript, zdroj) a seznam smí jen ubývat:
- nový skript, který zdroj otevře sám, test shodí; seznam se o něj nerozšiřuje, skript se přepíše na `box.sources`;
- položka, jejíž skript už zdroj neotevírá, test shodí taky; smaže se. Příkaz v docstringu testu seznam přepíše bez ní (nikdy nic nepřidá).

Seznam programů (`wheel_programs_list`) rohatka zatím nehlídá, protože ho balík ještě nenabízí.

## Co tu zatím není (krok 4 a dál)

- seznam programů (`programs()`) a odvozené tabulky (šev I145, `seam_table()`);
- sloupec f49v (`f49v.column()`);
- tokenizace `period_battery` (bere celou složku naráz) a rozhodnutí o kanonické tokenizaci korpusů (do té doby `metrics`);
- vrstvy `corpus.py` nad jeho stránkami se všemi alternativami;
- alternativy ZL `[a:b]` jako varianty slova.

## Soubory balíku

| soubor | co dělá |
|---|---|
| `paths.py` | jediné místo s cestami k surovým souborům |
| `provenance.py` | `Source`, `banner()`, `fingerprint()` (abeceda, její profil (jméno, sha) + jedna sha256 přes čtecí vrstvu: moduly `box.sources`, jejich data, `canon_alphabet`, `corpus`, `page_readings` i s balíkem, `f57v_reading`, `f57v_drawing`; jde do registrace `box.control`) |
| `alphabet.py` | `Alphabet`, `CANON`, `RS_HOOK` nad `canon_alphabet.unit_readings`; `profile()` (jméno, sha), přepínač `bench` (`unit` / `split` / `mark`, `BENCH_MARK`, `bench_slots`), `BENCH_BEFORE_9NOV`, `BENCH_BEFORE_7NOV` |
| `setting.py` | `Sources`, `using()`: přepis + profil abecedy pro baterii analýz (`box.result`); smíšené vrstvy na jeho stránkách |
| `manuscript.py` | `pages`, `page`, `lines`, `words`, `read_pages`, `diff`, `locus_types`; `Word` (i kde stojí: `part`, `sign`, `locus_type`), `Page` (`picture`), `Text` nad `corpus` a `page_readings` |
| `wheel.py` | `rings`, `items`, `row`, `geometry`, `centre`, `device` nad `f57v_prstence.tsv` a `f57v_reading` (ten se nemění); `glyphs`, `glyph_rings`, `pieces`, `unit_spans` nad `f57v_glyph_angles.tsv` |
| `f66r.py` | `lines`, `column`, `blocks`, `forms` |
| `corpora.py` | `languages`, `texts`, `words` nad `metrics` a `language_model` |
| `__main__.py` | příkazová řádka |
| `data/` | data, která datový balík poolu nenese: `f57v_glyph_angles.tsv` (jediná kopie), `papir_prepis.json` (kopie originálu z kořene repa) |

Testy: `tests/box/test_sources_*.py` (výchozí čtení, alternativy, shoda se starými moduly, zdroje a příkazová řádka, rohatka, data v balíku kódu).

## Vytaženo ve fázi 1b refaktoringu (30. 10. 2026)

| modul | co | odkud |
|---|---|---|
| `labels` | popisky: `read()` (stránky → řádky → slova ze ZL), `SCANS`, `MINIMUM` | `label_pages.py` |
| `glue` | slepená slova: `Cutter`, `manuscript_cutter`, `cut_by`, `fits`, `glue`, `glue_rates` | `unglued.py` (archiv) |
| `ring_table` | `load_rings` (prstence s oblouky z `f57v_prstence.tsv`), `middle`, `CLICK`, `TURNS` | `lamac_kolo.py` (archiv) |
| `slot_cut` | `cut` slova do míst (`PATTERN`) | `slot_rings.py` (archiv) |

Nová čtení dat mají jít přes `sources.wheel`, `sources.pages` atd.; tyhle moduly drží staré čtečky doslova, dokud je jejich uživatelé nepřepíšou.
