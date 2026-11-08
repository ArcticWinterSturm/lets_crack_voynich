# Web projektu: balík `tools.site`

Statický web bez serveru: `index.html` v kořeni repa, všechno ostatní v `site/` (není v gitu). Vstup zůstává `scripts/build_site.py` (volají ho skilly a lidi), kód je tady.

```
python3 scripts/build_site.py [--jobs N] [--full]
```

**Menu** je strom složek s dokumenty (`config.FOLDER_TITLES`, `MENU_ROOTS`): napřed kořen repa, Distributed analysis a RemoteFox analýza, pak ostatní; `README.md` složky je její stránka (odkaz na nadpisu složky), ne položka; ve složkách `OVERVIEW_FOLDERS` je navíc první položkou s popiskem „přehled“. Dokumenty složky jdou podle `document_sort_key` (připíchnuté, pak abecedně), ve složkách `NEWEST_FIRST_FOLDERS` od nejnovějšího po nejstarší podle data, kdy soubor vznikl v gitu (`git log --follow --diff-filter=A`, přes přesuny; necommitnutý = teď). `MENU_PLACEMENTS` ukáže dokument v menu jiné složky za daným dokumentem a ve vlastní složce už ne; soubor se nepřesouvá. **Data** (`data/`) na webu nejsou, kromě obrázků v galerii: odkaz na soubor nebo složku pod `data/` vede na GitHub, a jen na to, co by tam git ukázal (sledované, nebo nové a neignorované); jiný cíl je chybějící cíl. Build proto běží jen v git checkoutu. Stejně jako data se chovají soubory `config.GIT_ONLY_FILES` („v gitu ano, na webu ne“, např. `docs/teorie/README.md`): bez stránky, odkaz na ně vede na GitHub (složky nad nimi ne); soubor, který neexistuje, je chyba buildu.

Build je přírůstkový. Odkaz na neexistující cíl (markdown odkaz, obrázek, odkaz v SVG), rozbitý odkaz nebo kotva ve vygenerovaném HTML, skript v `IMAGE_ORIGINS`, který neexistuje, a každá chyba direktivy = chyba buildu (`ValueError`, návratový kód 1). Cesta v backtickách, která nikam nevede, chyba není (často jmenuje plánovaný nebo smazaný soubor); jen se neprolinkuje.

## Moduly

| modul | co dělá |
|---|---|
| `cli.py` | `main()` (argumenty, souhrn, chyba buildu) a `build()` (pořadí kroků; jako první napíše stránky `config.GENERATED_PAGES` z jejich rejstříků, dnes `remotefox/loupani_obalky.md` skriptem `scripts/tools/loupani_obalky.py`) |
| `site.py` | `Site`: stav celého webu a nalezení souborů projektu; skládá se z tříd modulů níž |
| `config.py` | co web tvoří: kam se píše, menu, dlaždice domovské stránky, dokumenty s kódy projektu, kdo kreslí které obrázky |
| `paths.py` | cesty projektu a webu, slugy, velikosti a časy |
| `markdown.py` | parser, `[toggle]`, prostý text tokenů, záznamy dokumentu (`Document`, `RenderedDocument` …) |
| `documents.py` | `Documents`: vykreslení markdownu (ve workerech, z cache), stránky dokumentů a souborů |
| `directives/` | direktivy v markdownu a jejich renderery (níž) |
| `links.py` | `Links`: odkazy, obrázky, cesty v kódu a kódy projektu (A1, M11, f57v) míří na vygenerované stránky |
| `link_check.py` | `LinkCheck`: kontrola každého `href` a `src` všech stránek proti souborům a kotvám |
| `scans.py` | `Scans`: který sken ukazuje kterou stránku, přepis pod skenem, řádky a popisky na skenu |
| `gallery.py` | `Gallery`: galerie, stránka obrázku, původ obrázku, popisky pod obrázky v dokumentech |
| `previews.py` | `Previews`: náhledy obrázků a jejich rozměry |
| `pages.py` | `Pages`: rám stránky, menu, index hledání, zápis souboru jen při změně; `assets/` = CSS a JS webu |
| `cache.py` | `BuildCache` a verze kódu |
| `workers.py` | forkovaní workeři |

Třídy modulů (`Documents`, `Links` …) nemají vlastní stav; sdílejí stav `Site` a dělí jeho práci podle tématu.

## Cache

`site/.cache/site.pickle`: dva pickly, napřed verze kódu (sha balíku bez rendererů direktiv, assetů a `label_pages.py`), pak `BuildCache`; jiná verze = cache se nepoužije. Klíče:

- markdown dokumentu: sha zdroje + otisk okolí (kam vede každý soubor a složka, kódy a tvrzení z `docs/fakta/fakta.toml`, stránka strojů, SVG, které obrázky mají náhled) + sha direktiv dokumentu (pro každou: jméno, pohled, argumenty, sha kódu rendereru a sha každé závislosti z `depends`);
- kotvy a odkazy vygenerované stránky: sha stránky;
- rozměry obrázku: velikost a mtime souboru; náhled se dělá znovu, jen když je obrázek novější.
- datum vzniku dokumentu v `NEWEST_FIRST_FOLDERS`: cesta, jen u souborů v HEAD (git na soubor ~0,4 s, studená cache se ptá paralelně); jiný soubor pod stejnou cestou mezi dvěma buildy (smazaný a hned znovu přidaný, přesunutý na místo starého) si nese staré datum do `--full`.

Každá stránka se v paměti skládá při každém buildu a zapisuje se, jen když se změnil její text; menu, popisky a zpětné odkazy tak nezastarají. `--full` cache ignoruje.

## Direktivy

Fenced blok s info stringem ve složených závorkách, tělo = argumenty v TOML. Stojí na nejvyšší úrovni dokumentu (ne v seznamu ani v citaci).

````
```{fakta}
sekce = "A"
```
````

| direktiva | argumenty | co vloží |
|---|---|---|
| `include` | `stranka` (cesta od kořene), `kotva` (kotva nadpisu na webu), `uroven` (úroveň vloženého nadpisu; výchozí o jednu pod nadpisem, pod kterým direktiva stojí) | oddíl jiné stránky (synced block): od nadpisu po další nadpis stejné nebo vyšší úrovně, nadpisy posunuté, relativní odkazy přepsané od kořene, nahoře odkaz „zdroj“; kanonické místo zůstává tam, kde je |
| `fakta` | `kody`, nebo filtr `sekce`, `stav`, `stazeno`; `view = "tabulka"` (výchozí) / `"seznam"` | řádky `docs/fakta/fakta.toml` ve tvaru tabulek `FAKTA.md`: čtyři sloupce, oddíly O, P a N vlastní (`fakta.LAYOUTS`); řádky jdoucí po sobě se stejnými sloupci = jedna tabulka |
| `todo` | `id`, nebo filtr `priorita`, `oddil`, `remotefox`; `view = "seznam"` | položky `docs/todo/todo.toml` ve tvaru `TODO.md`: `- **P0 · název** co · pohled: stav`, `cislo` = číslovaná položka, `uvod` = odstavec před ní |
| `teorie` | `id`, nebo filtr `stav`, `kdo`; `view = "tabulka"` | řádky `docs/teorie/teorie.toml` |
| `results` | filtr `od` (první den, `"2026-10-20"`), `rodina` (id, nebo seznam); `view = "vety"` | běhy `data/results/` z hlaviček jejich README (parser `tools.refaktor.results_readme`) po dnech od nejnovějšího: věta `co — verdikt; FAKTA kódy · README` (odkaz na GitHub), běhy jednoho dne se stejnou větou v jedné; běhy bez výsledku ve skládacím oddílu dole, běhy jednoho obalu rodiny tam jedním řádkem |
| `obalka` | `tabulka` (jedna nebo seznam z `stranky`, `kusy`, `nerozlozena`, `q`, `rodina_a`, `znaky_a`, `nejvic`; bez ní všechny), `souhrn` (jiný souhrn, cesta od kořene); `view = "tabulky"` | čísla katalogu obálky z `data/results/2026-11-01_envelope_catalog/envelope_summary.json` (píše `scripts/analysis/kolo/envelope_catalog.py`) jako tabulky: stránky, nejméně kusů na slovo, nerozložená slova a varianty, `q`, slova rodiny `a` (ZL, celá položka, nejlevnější rozklad, bez řezu `a`), znaky rodiny `a` na kole, slova s nejvíc rozklady |

Renderer = modul v `directives/` s `depends(args) -> list[Path]` (cesty od kořene repa, jejichž obsah výstup určuje) a `render(args, data) -> str`, kde `data` je text každé závislosti; vrací markdown, který se vloží místo bloku a projde stejným zpracováním jako text dokumentu (odkazy, kódy, kotvy, hledání). Jméno direktivy a `view` vybírají renderer (`directives.RENDERERS`).

Chyba buildu: neznámá direktiva nebo pohled, neznámý argument, chybějící stránka nebo kotva, neexistující kód nebo id, filtr, který nic nevybere, direktiva mimo nejvyšší úroveň, direktiva ve výstupu jiné direktivy.

### Místo pro výsledky baterie analýz (zatím není)

- `results` nad výsledky baterie (`data/results/…/analysis_results.toml`): další pohled (`view = …`: tabulka čísel, srovnání s minulým během) vedle `vety`, který už čte hlavičky README.
- `view.py` vedle README výsledku: vlastní renderer téhož tvaru (`depends`, `render`), který si výsledek přinese; registruje se cestou, ne jménem, a sha jeho kódu jde do klíče stránky stejně jako u vestavěných rendererů.

Obojí přijde s baterií analýz (plán, fáze 3a); smlouva rendereru se pro ně nemění.

## Testy

`tests/tools/site/` po modulech (`test_site_cache.py`, `test_site_links.py`, `test_site_menu.py`, `test_site_markdown.py`, `test_site_gallery.py`, `test_site_directives.py`), celá skupina pod deset sekund:

```
timeout -s KILL 120 ~/voynich_venv/bin/python3 -m pytest -q tests/tools/site
```
