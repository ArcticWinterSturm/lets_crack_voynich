# Normalizovaný korpus

Jedna tabulka všech slov rukopisu s polohou a s vrstvami úprav. Přepis se nemění; každá úprava je vrstva, která jde zapnout a vypnout, a skript si řekne o text s těmi vrstvami, které chce. Postaveno 4. 10. 2026 (`scripts/corpus.py`, tabulka `data/corpus/tokens.tsv`, 39 026 slov).

Korpus je první box [systému měření](../distributed/system.md). Čtyři korpusy, které se z vrstev skládají (jak je psán, očištěný, opatrně rozdělený, volně rozdělený), popisuje [stránka o korpusech](../distributed/korpusy/korpusy.md).

## Krátce

- **Znak navíc před prvním slovem řádku je skutečný.** Pravidlo ho sejme u 24,1 % prvních slov řádku, u druhých slov řádku (kontrola) u 2,1 %. Jsou to `y`, `d`, `t`, `s`, `p`.
- **Vysoký znak před prvním slovem odstavce taky.** Pravidlo ho sejme u 45,5 % prvních slov odstavce: `p` 182krát, `t` 94krát, `k` 34krát, `f` 14krát.
- **Slovník se vrstvami zmenší na polovinu až třetinu, podíl slov psaných jednou skoro ne.** Prvních 20 000 slov B se sloučenými variantami: 3 342 různých slov a 65 % jednou, po všech vrstvách s opatrným řezem 1 708 a 63 %, s volným 1 317 a 53 %.
- **Odhad, že po odečtení slití a šumu zbyde 38 až 40 % slov psaných jednou, nevyšel.** Řez rozpustí i slova psaná víckrát a kusy po řezu dají nová slova psaná jednou, takže podíl drží. Klesá podíl ze všech slov textu: z 10,9 % na 5,4 % a 3,5 %.

## Vrstvy

| vrstva | co dělá | kolik slov | jak je ověřená |
|---|---|---|---|
| `unreadable` | vynechá jen slovo s nečitelným znakem; tak čtou přepis staré skripty a tak je složený korpus „jak je psán“ | 308 slov | `tests/test_corpus.py`: do slova text starého čtenáře |
| `noise` | vynechá slovo s nečitelným znakem (308) nebo se vzácným znakem a rozpadlou ligaturou (588) | 2,3 % | jen příznak |
| `letters` | sejme znak před prvním slovem řádku nebo odstavce, když zbytek stojí uvnitř řádků aspoň pětkrát a desetkrát častěji než celé slovo | 1 125 slov | totéž pravidlo na druhém slově řádku: 2,1 % |
| `careful` | rozdělí slité slovo, jen kusy, které rukopis píše i zvlášť | 6 929 slov | `docs/pozorovani/odlity_korpus.md`: 85 až 90 % hranic správně |
| `loose` | rozdělí každé slovo, které jde rozdělit na dvě slova vzorce | 9 297 slov | tamtéž: 82 až 95 %, řeže i vedle |
| `standing` | od 5. 10.: rozdělí slovo mimo vzorec, jen když je celé řetízkem slov, která rukopis píše samostatně aspoň desetkrát; nezastaví se u dvou kusů. Podoba „na samostatná slova“ v systému měření | 4 522 slov | [korpusy](../distributed/korpusy/korpusy.md#rozdeleny-na-samostatna-slova): slepené dvojice slov vzorce vrátí správně v 74,0 %, jinak rozdělí 9,3 %, celé nechá 12,0 % |
| `pieces` | od 5. 10.: rozdělí každé slovo mimo vzorec na slova vzorce až do konce. Jen studie, do měření nepatří: po ní vyjde slovník rukopisu stejně jako slovník jeho zamíchaných znaků | 10 668 slov | [korpusy](../distributed/korpusy/korpusy.md#rozdeleny-do-konce-jen-studie): slepené dvojice vrátí správně v 93,7 %; kontrolou textem beze slov neprošla (`docs/FAKTA.md` A45) |
| `merged` | sloučí volné varianty (`t`→`k`, `f`→`p`, `sh`→`ch`, `ii`→`i`) | při čtení | oddíl 2 v `EXPERIMENTY.md` |

Znaky řádku se berou podle toho, kolikrát častěji začínají první slovo řádku než slovo uvnitř: `s` 4,9krát, `y` 4,8krát, `t` 3,6krát, `p` 2,7krát, `d` 2,2krát. U odstavce `p` 93krát, `f` 18krát, `t` 13krát, `k` 3krát. Příklady: `yshey` → `shey`, `dchar` → `char`, `schey` → `chey`; `pcheol` → `cheol`, `tchor` → `chor`.

## Co vrstvy udělají se slovníkem

Prvních 20 000 slov odstavců jazyka B, volné varianty sloučené (vzorek, proti kterému se měří stroje):

| text | různých slov | z nich jednou | jednou ze všech slov |
|---|---|---|---|
| jak je psán | 3 342 | 65 % | 10,9 % |
| bez šumu | 3 176 | 64 % | 10,1 % |
| a bez znaků navíc | 3 058 | 65 % | 9,9 % |
| a opatrně rozdělený | 1 708 | 63 % | 5,4 % |
| a volně rozdělený | 1 317 | 53 % | 3,5 % |

Celý rukopis, jak je přepsán (bez slučování): 8 291 různých slov a 70 % jednou; po všech vrstvách s opatrným řezem 4 648 a 67 %, s volným 3 603 a 55 %. Slov mimo vzorec je 28,4 %, pak 8,9 % a 1,9 %.

## Sloupce tabulky

| sloupec | význam |
|---|---|
| `page`, `locus` | stránka a číslo řádku přepisu |
| `kind` | druh textu: `P` odstavec, `L` popisek, `C` kruh, `R` paprsek |
| `mark` | značka lokusu z přepisu, hlavně `@`, `+`, `*`, `=`; `@` a `*` začínají nový odstavec. Sloupec přibyl dodatečně |
| `language`, `hand`, `picture`, `quire` | jazyk A nebo B, ruka, druh stránky, složka (z hlavičky stránky) |
| `place`, `length` | pořadí slova v řádku a počet slov řádku |
| `opens`, `closes` | řádek začíná nebo končí odstavec |
| `before`, `after` | co je před slovem a za ním: `.` jistá mezera, `,` nejistá, `/` přerušení kresbou, `\|` okraj řádku |
| `written` | slovo, jak je přepsáno |
| `noise` | `unreadable`, `rare`, nebo `-` |
| `letter`, `stem` | sejmutý znak (`L:y` řádek, `P:p` odstavec) a slovo bez něj |
| `careful`, `loose` | slovo po řezu, kusy oddělené mezerou |
| `careful_stem`, `loose_stem` | totéž na slově bez znaku navíc |
| `end`, `restored`, `careful_restored`, `loose_restored` | pomocná vrstva `ends` pro poslední slovo řádku na `-m` (viz [Co v korpusu není](#co-v-korpusu-neni)) |
| `broken` | od 5. 10.: řádek přerušuje kresba (značky `<->` a `<~>` přepisu) |
| `part` | kolikátý kus psaní v řádku to je; kus psaní je řádek nebo část řádku po jedné straně kresby |
| `part_place`, `part_length` | místo slova v kusu psaní a počet slov kusu |
| `pieces`, `standing` | slovo po řezu do konce a po řezu na samostatná slova, kusy oddělené mezerou |
| `pieces_stem`, `standing_stem` | totéž na slově bez znaku navíc |

Starých 26 sloupců je po přidání nových bajt po bajtu stejných. Popis nových sloupců a vzorků souvislého a přerušeného textu: [korpusy, řádky přerušené kresbou](../distributed/korpusy/korpusy.md#radky-prerusene-kresbou).

## Jak číst

```python
import corpus

text = corpus.lines(("noise", "letters", "careful", "merged"), kind="P", hands="23")
for token in corpus.tokens():
    words = corpus.words_of(token, ("letters", "loose"))

paragraphs = corpus.paragraphs(("unreadable", "merged"), language="B")
cleaned = corpus.letters_off(machine_text)
```

- `corpus.lines(layers, kind, hands, language)` vrací text po řádcích.
- `corpus.paragraphs(layers, language, hands)` vrací text odstavců jako odstavce řádků slov, řezaný stejně jako `lines.voynich_paragraphs`. Tenhle tvar berou míry v `scripts/metrics.py`.
- `corpus.letters_off(text)` použije pravidlo znaku navíc na text, který v tabulce není, tedy na výstup stroje. Bere odstavce řádků slov a pravidlo se učí z toho textu samotného.

Spouští se z `data/`: `PYTHONPATH=../scripts uv run --project .. python ../scripts/corpus.py build` postaví tabulku, `table` změří slovník.

## Co v korpusu není

Čtyři úpravy, které jsou samy hypotézou a každá potřebuje vlastní kontrolu:

- **Konec řádku.** Poslední slovo řádku je psané jednou dvakrát častěji než slovo uvnitř. Od 5. 10. má korpus pro konec řádku pomocnou vrstvu `ends` (sloupce `end`, `restored`, `careful_restored`, `loose_restored` v `data/corpus/tokens.tsv`): poslední slovo řádku na `-m`, jehož tvar na `-r` nebo `-l` je uvnitř řádků běžný, označí, a jen v 15 případech z 381 rozhodne, který znak by tam byl. Do korpusů měření nepatří, protože není jisté, že se na konci řádku něco mění ([dokument](konec_radku_m.md), `docs/FAKTA.md` A30, A31).
- **Počet čárek.** `aiin` proti `aiiin`, `ee` proti `eee`.
- **Pravopis ruky.** Ruka 1 píše `ain`, `or`, `cho`, kde ruce 2 a 3 píšou `aiin`, `ol`, `cheo` (H17).
- **Začátek slova podle předchozího konce.** `k`, `ok` a `qok` se střídají podle toho, čím končí slovo před nimi (D2).

Pravidlo pro znak navíc sejme jen znak, po kterém zbyde běžné slovo; znak před vzácným slovem nechá. Řez používá kusy naučené na textu se znaky navíc.
