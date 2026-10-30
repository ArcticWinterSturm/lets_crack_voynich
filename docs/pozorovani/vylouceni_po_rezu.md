# Čtyři vyloučení šifer po rozdělení slitých slov

*Pozorování, 5. 10. 2026. V tabulce „Co je jako šifra vyloučené“ v `SIFRA.md` zůstala u čtyř tříd poznámka „nepřeměřeno“: všechna vyloučení vznikla na textu, jak je psán, a slitá slova jsou zvyk v psaní mezer ([odlitý korpus](odlity_korpus.md), [korpusy](../distributed/korpusy/korpusy.md)). Tady jsou ta čtyři přeměřená na rozděleném textu, opatrným i volným řezem. Skript `scripts/archive/analysis/recheck_exclusions.py`, výpisy v `data/results/2026-10-04_recheck/`.*

## Krátce

| třída | verdikt | jednou větou |
|---|---|---|
| přeskládání slov a sloupců (E7, E8, E15) | **drží** | slova navazují vedle sebe ještě víc než dřív (sousedé 283 až 332 tisícin bitu místo 138), pod sebou nic (nejvýš 0,008 bitu proti 0,068 a víc u textů psaných po sloupcích) |
| výplň a rozvláčná záměna (A10) | **drží** | skoro jistých znaků je 9,6 % před řezem i po něm; řez přidává jen mezery, znaky uvnitř slov nemění |
| hesla ve zkratce | **drží stejně slabě jako dřív, ale jen mezi plnými slovy**; na celém rozděleném textu **test nemá sílu** | bez odříznutých kusů má rukopis 0,000 až 0,003 bitu a šifra medián 0,040; s kusy přestane míra měřit pořadí (šifra se zamíchanými slovy dá po řezu medián 0,065) |
| klíč po stránkách nebo arších (H17) | **drží pro klíč, který přejmenuje sadu koncovek nebo jader; „přesunuto 0“ už neplatí** | zasazené pootočení osmi koncovek test vidí pořád (z nad +90); po řezu si ale mezi stranami obliby vymění místa dvě až pět podobných koncovek (`al`, `am`, `ar`, `ol`, `or`, `aiin`), u volného řezu nad nulou |

Rozdělený text se opravdu četl: staré čtenáře přepisu vidí v podobě B 27 786 slov (opatrně) a 28 975 (volně) místo 23 188, u rukou 1 / 2 / 3 11 915 / 12 783 / 14 265 a 12 423 / 13 238 / 14 907 místo 10 481 / 10 806 / 11 703. Každý výpis ten počet nese v prvním řádku. Běh na textu, jak je psán, dal u všech starých skriptů stará čísla (u `group_keys.py` do znaku stejný výpis jako `data/results/2026-10-03_group_keys/group_keys_run.txt`).

## 1. Přeskládání slov a sloupců

| míra | jak je psán | opatrně | volně | kontrola |
|---|---|---|---|---|
| E8, podoba B: vazba slov vedle sebe / pod sebou (tisíciny bitu) | 178 / 20 | 372 / 40 | 435 / 39 | latina v řádcích 207 / 4, latina zapsaná po sloupcích 8 / 166 |
| E15: slovo nad → slovo pod, posun 0, celé slovo, A / B (bity) | 0,002 / 0,003 | 0,001 / 0,008 | 0,001 / 0,006 | 517 textů po sloupcích: 5 % 0,068, medián 0,186; tytéž texty po řádcích: 95 % 0,019 |
| E15: všechny posuny −3 až 3, slova i jádra, od začátku řádku | −0,009 až 0,008 | −0,015 až 0,012 | −0,006 až 0,008 | |
| E7, podoba B: vazba slov v řádku na vzdálenost 1 / 2 / 3 / 4 | 138 / 23 / 10 / −1 | 283 / 38 / 3 / −3 | 332 / 41 / 12 / −4 | tentýž text se slovy zamíchanými v řádku: 8 až 25 na všech vzdálenostech |
| E7, podoba A | 87 / 28 / −4 / 13 | 179 / 15 / −2 / −18 | 179 / 10 / −14 / −12 | zamíchaný v řádku 12 až 31 |
| E7, podoba B bez odříznutých kusů | 141 / 22 / 12 / 4 | | | |

**Co to říká.** Přeházené pořadí slov v řádku by křivku srovnalo naplocho (zamíchaný rukopis 8 až 25 na všech vzdálenostech; latina 13 / 0 / 13 / 24 místo 205 / 37 / 17 / 9). Rukopis má po řezu vrchol u sousedů dvakrát vyšší. Polovinu toho vrcholu dělá řez sám: z jednoho slova udělá dvojici sousedů, která se k sobě hodí. Bez odříznutých kusů je křivka stejná jako na psaném textu (141 / 22 / 12 proti 138 / 23 / 10), takže pořadí plných slov řez nezměnil. Pod sebou se nečte: vazba je aspoň osmkrát menší než u nejslabších pěti procent textů zapsaných po sloupcích.

**Síla testu.** Kontroly E8 a E15 jsou na latině a na 517 srovnávacích textech; rukopis nečtou, takže jsou stejné jako dřív (sken textů běžel znovu, jednou pro všechny tři podoby). U E7 je kontrola nová a jede na rozděleném textu samém (slova zamíchaná v řádku).

**Co se nepodařilo a co test nevidí.**
- E7 nemá skript (první noc, jen `docs/archiv/log_08.md`). Změřila jsem ho znovu vlastní mírou: informace mezi 200 nejčastějšími slovy nad slovy zamíchanými ve stránce, začátky `qo-`, `o-`, `q-` před vysokým znakem sejmuté. Stará čísla 146 / 45 / 33 a poměr 0,31 to přesně nedá (138 / 23 / 10, poměr 0,17): původní míra nejspíš nedržela stránku, takže jí na větších vzdálenostech zůstávalo téma stránky. Jazyky stejnou mírou: latina 205 / 37, čeština 247 / 40, italština 489 / 98.
- Svislá vazba v E8 po řezu vzrostla z 20 na 40. Nula tam míchá slova po stránce a nedrží místo slova v řádku; po řezu stojí krátké kusy na určitých místech řádku častěji. `grid_order.py`, který míchá uvnitř řádku, žádnou svislou vazbu nevidí. Samostatně jsem to nerozebírala.
- Kdyby byl text zapsaný po sloupcích tak, že políčkem je slovo, jak je psáno, řez políčka posune (v řádku přibude slovo zhruba na každém pátém místě). To pokrývá starý běh na psaném textu a posuny −3 až 3.
- Přeskládání písmen uvnitř slova tyhle tři testy neměří; to stojí na pevných místech znaků ve slově (A1, A2).
- Jako dřív: míra E15 ukazuje asi pětinu skutečné vazby, platí jen srovnání stejnou mírou; profil „od konce řádku“ nemá sílu.

## 2. Výplň a rozvláčná záměna

| míra | jak je psán | opatrně | volně | kontrola |
|---|---|---|---|---|
| skoro jisté znaky (pod 0,5 bitu z předchozího znaku), podoba B | 9,6 % | 9,6 % | 9,6 % | latina 1,8 %, němčina 3,1 %, italština 1,0 %, španělština 2,6 %, čeština 0,0 % |
| totéž po písmenech EVA | 8,7 % | 8,7 % | 8,7 % | |
| bity na znak (s mezerou) | 2,12 | 2,06 | 2,08 | latina 3,29, italština 3,14, čeština 3,52 |
| `slot_info.py`: znak ze zbytku slova, `i` / `n` / `q` (bity) | 0,03 / 0,20 / 0,30 | 0,03 / 0,21 / 0,28 | 0,07 / 0,24 / 0,30 | výplň la/ma 0,00, obsah 0,70 |
| totéž `l` / `r` | 1,62 / 1,91 | 1,07 / 1,79 | 1,09 / 1,80 | |
| totéž, začátek slova / průměr | 1,25 / 0,85 | 1,14 / 0,84 | 1,29 / 0,87 | latina průměr 0,35 |
| `padding.py`: bez `qo-` a `-ey` ubude znaků; bity na znak před → po | 13 %; 1,95 → 2,08 | 13 %; 1,89 → 1,99 | 13 %; 1,91 → 1,98 | čistá výplň by dala asi 2,24 |

**Co to říká.** Poznámka v `SIFRA.md` byla správně: řez přidává mezery a znaky uvnitř slov nechává, takže podíl skoro jistých znaků se nehnul ani o desetinu procenta (`q`→`o` 98 %, `ii`→`n` 95 %, `sh`→`e` 71 %). Na úroveň jazyka by jich muselo být asi 40 %; ten odhad je z první noci a přebírám ho. Znaky, které nesou informaci, ji nesou dál: jen `l` spadlo z 1,62 na 1,07, protože `l` jako samostatné slovo se hádá snáz.

**Síla testu.** Kontrola la/ma je na češtině a rukopis nečte; přebírám ji (ve výpisech je znovu, 0,00 a 0,70).

**Co se nepodařilo a co test nevidí.**
- Číslo 8 % nemá skript. Změřila jsem ho znovu: znaky podle `lines.GLYPHS` dají 9,6 %, písmena EVA 8,7 % (starých 8 % bylo nejspíš tohle). Bity na znak vyšly u rukopisu i u jazyků na setinu stejně jako v `docs/archiv/log_08.md` (2,12; latina 3,29; italština 3,14), takže míra je táž.
- Míra hlídá výplň po znacích. Rozvláčnou záměnu, kde jednotkou je celý krátký kus (`ol`, `ar`) nebo celé slovo, nevidí; to je věc řádků „slovo za slovo“ a „slabika na slovo“.

## 3. Hesla ve zkratce

Míra je táž jako v páté recenzi (`scripts/archive/analysis/core_gain.py` nad `scripts/archive/keyword_cipher.py`): kolik říká jádro slova o jádru dalšího slova. 63 textů (první z každé jazykové skupiny), běžná slova psaná osmi značkami. Šifra se zapsala jako dřív (stejné tabulky, stejná semínka) a pak rozřízla stejnou funkcí jako stroje v `scripts/archive/analysis/unglued_machines.py`: kusy rukopisu, slova z vlastního výstupu.

| co se srovnává | rukopis A / B / ruce 1, 2, 3 | šifra, skutečné pořadí: nejméně / medián | šifra, slova před zápisem zamíchaná: nejméně / medián | textů nejvýš na úrovni B |
|---|---|---|---|---|
| jak je psán; šifra, jak ji zapsala | 0,000 / 0,003 / 0,000, 0,001, 0,001 | 0,009 / 0,047 | 0,000 / 0,000 | 0 z 63 |
| opatrný řez obojího | 0,002 / 0,011 / 0,002, 0,005, 0,003 | 0,084 / 0,150 | 0,007 / 0,065 | 0 z 63 |
| volný řez obojího | 0,001 / 0,012 / 0,000, 0,006, 0,002 | 0,106 / 0,164 | 0,089 / 0,138 | 0 z 63 |
| opatrný řez, odříznuté kusy vynechané | 0,001 / 0,003 / 0,000, 0,002, 0,001 | 0,005 / 0,040 | 0,000 / 0,000 | 0 z 63 |
| šifra psaná s tabulkami opatrně rozděleného textu (neřezaná) proti opatrně rozdělenému rukopisu | 0,002 / 0,011 | 0,011 / 0,044 | 0,000 / 0,000 | 1 z 63 |
| totéž, volný řez | 0,001 / 0,012 | 0,009 / 0,046 | 0,000 / 0,000 | 2 z 63 |

Slabší podoba hesel (200 nejčastějších slov vynecháno, 62 textů): jak je psán nejméně 0,004 a medián 0,034; bez odříznutých kusů nejméně 0,003 a medián 0,023, tři texty z 62 nejvýš na úrovni podoby B; šifra s tabulkami rozděleného textu má na úrovni rozděleného rukopisu osm textů z 62.

**Co to říká.**
- **Doslova zadaná cesta (šifra rozříznutá stejně jako rukopis) rukopis od šifry odliší, ale ne pořadím hesel.** Rukopis má 0,011 až 0,012, šifra nejméně 0,084. Jenže šifra, která žádné pořadí nemá (slova zamíchaná před zápisem), dá po řezu medián 0,065 a pod rukopisem leží jeden text z 63. Řez dělá z jednoho slova dvojici sousedních jader, která k sobě patří, a míra pak měří tohle, ne pořadí hesel. Na celém rozděleném textu tedy test sílu nemá. Že je šifra o tolik výš než rukopis, říká jen, že se její slova řezem rozpadají jinak (značková podoba 17 % slov opatrně a 64 % volně, podoba s vynechanými slovy 43 % a 60 %; rukopis 18 % a 24 %).
- **Mezi plnými slovy vyloučení drží jako dřív.** Když se odříznuté kusy vynechají, má rukopis 0,000 až 0,003 (podoba B 0,003, stejně jako před řezem) a šifra medián 0,040, nejméně 0,005; zamíchaná šifra 0,000 až 0,002, takže tady míra pořadí měří. Vzrůst rukopisu z 0,003 na 0,011 dělají jen odříznuté kusy.
- **Rukopis už neleží pod všemi jen v jednom srovnání**, a to v tom, které mu nadržuje nejmíň: šifra psaná rovnou tabulkami rozděleného textu žádné kusy neodřezává, takže jí chybí to, co rukopisu návaznost zvedlo. I tak je pod rukopisem nebo na jeho úrovni jeden až dva texty z 63.

Vyloučení je tedy stejně silné jako před řezem („padlo slabě“): drží u značkové podoby, u podoby s vynechanými slovy je rukopis na dolním okraji (tři texty z 62).

**Síla testu.** Kontrola (zamíchaná slova) běžela znovu na všech podobách; právě ona ukázala, že na rozděleném textu s kusy míra neplatí.

**Co test nevidí.**
- Tabulky šifry jsou z rukopisu (z psaného, v posledních dvou řádcích z rozděleného); to je stejný kruh jako dřív.
- Šifra sama nic neslévá. Hesla psaná písařem, který by krátké kusy slíval stejným zvykem jako rukopis, jsem nestavěla; řádek „kusy vynechané“ je k tomu nejblíž.
- Druhý starý důvod (zkratka píše slova, která v rukopisu nejsou) jsem nepřeměřovala.

## 4. Klíč po stránkách nebo arších (H17)

`scripts/archive/analysis/group_keys.py` beze změny, všechny oddíly; ruce 1 / 2 / 3. Koncovky se párují mezi dvěma sadami řádků podle toho, s jakými jádry stojí; „přesunuto“ je počet koncovek spárovaných s jinou než se sebou.

| míra | jak je psán | opatrně | volně | bez odříznutých kusů | kontrola |
|---|---|---|---|---|---|
| strany obliby uvnitř ruky: přesunuto koncovek | 0 / 0 / 0 | 2 / 5 / 2 | 2 / 5 / 3 | 0 / 0 / 3 | zamíchané sady přesunou 1 až 3 |
| totéž, zisk párování | 0,000 / 0,000 / 0,000 | 0,006 / 0,041 / 0,000 | 0,013 / 0,104 / 0,046 | 0,000 / 0,000 / 0,047 | zasazené pootočení osmi koncovek: zisk 3,4 až 5,2 |
| totéž, z proti zamíchaným sadám | −0,9 / −0,5 / −0,6 | −0,2 / +1,3 / −0,8 | +0,8 / **+4,7** / **+7,9** | −0,7 / −0,8 / +2,2 | zasazené: z +112 až +737 |
| strany obliby: přesunuto jader | 0 / 0 / 0 | 0 / 0 / 2 | 0 / 0 / 4 (z +4,1) | 0 / 0 / 0 | zasazené z +68 až +1 406 |
| arch proti ostatním, koncovky: srovnání, medián z, nad +3 | 20; −0,2; M3 a T3 | 22; −0,2; T3 (+6,9) | 23; −0,1; T3 (+4,4) | 20; −0,1; M3 a T1 | zasazené z nejméně +13 / +91 / +67 |
| ruka 1 proti 2 a 3, koncovky: přesunuto, z | 6; +17,9 | 5; +12,8 | 5; +26,0 | 6; +11,4 | |
| ostrost koncovek po arších proti rozdání | +12,3 / +16,5 / +12,5 % | +11,8 / +15,1 / +12,2 % | +10,1 / +15,2 / +10,8 % | | |
| ostrost koncovek podle prvního znaku řádku | −0,1 / +0,8 / +1,0 % | −0,1 / +0,5 / +0,8 % | −0,3 / +0,8 / +0,7 % | | |

Jen stránky bez kreseb (oddíly S a T, ruka 3): strany obliby, koncovky, z −0,0 → **+10,7** (opatrně) → **+8,5** (volně); bez kusů +3,9. Přesunují se `al` ↔ `am`.

**Co to říká.**
- **Klíč, který by přejmenoval sadu koncovek nebo jader, v rozděleném textu není.** Zasazené pootočení osmi koncovek o krok dá zisk 3,4 až 5,2; rukopis má nejvýš 0,104, tedy nejvýš třicetinu. Jádra se u rukou 1 a 2 nepřesouvají vůbec, u ruky 3 dvě až čtyři (`cheo` ↔ `cho`, `ai` ↔ `kai`, `cheo` ↔ `keeo`). Arch proti ostatním: medián z kolem nuly, vyskakuje jen známý arch T3.
- **„Přesunuto 0“ ale po řezu neplatí.** Mezi stranami obliby si vymění místa `al` ↔ `am` (ruka 1), `aiin` → `al` → `am` a `ol` ↔ `or` (ruka 2), `al` ↔ `ar` (ruka 3). U opatrného řezu je to v mezích zamíchaných sad (z −0,8 až +1,3), u volného řezu u rukou 2 a 3 nad nimi (z +4,7 a +7,9), na stránkách bez kreseb u ruky 3 i u opatrného (+10,7).
- **Je to stejný druh posunu jako známé `ain` ↔ `aiin` a `or` ↔ `ol`, ne otočený kotouč.** Vyměňují se jen koncovky, jejichž profily jsou skoro stejné (shoda 0,95 až 1,00 se sebou i s tou druhou), a jsou to zrovna ty, které řez odřezává jako samostatná slova (`al`, `ar`, `am`, `ol`, `or`). Bez odříznutých kusů zmizí u rukou 1 a 2 úplně a u ruky 3 zůstane slabé (z +2,2; na stránkách bez kreseb +3,9). Nejspíš se mezi stránkami liší, jak často který kus stojí sám; to je obliba, ne změna významu. Ověřeno 5. 10. ([Koncovky, které si mění strany obliby](koncovky_strany_obliby.md)): obliba to je, ale ne v tom, jak často kus stojí sám (samotné `al` je na obou stranách stejně časté, 30,7 a 29,1 na tisíc), nýbrž v delších slovech na `-al` (64,6 proti 25,5). Čísla „nad náhodou“ výš jsou proti nule, která rozdává jednotlivé řádky; proti textu se zasazenou oblibou vychází ruka 3 na +0,4 až +1,2 odchylky a ruka 2 u volného řezu na +3,2.
- Obliba archu (ostrost koncovek po arších) drží skoro beze změny.

**Síla testu.** Zasazená kontrola je součást skriptu a běžela na každé podobě textu znovu; vidí pootočení všude (nejslabší případ: jeden arch proti ostatním, z +13 na psaném textu, +91 a +67 na rozděleném).

**Co test nevidí.**
- Jako dřív: klíč nad celými slovy.
- Nově je vidět mez z druhé strany: přejmenování dvou tří koncovek s podobným profilem test od obliby neodliší. Zasazená kontrola otáčí osm koncovek naráz; kontrola, která by prohodila jen `al` a `am`, chybí.

## Co se pouštělo a jak

- `scripts/archive/analysis/recheck_exclusions.py` pustí staré skripty `transposition.py`, `grid_order.py`, `slot_info.py`, `padding.py` a `group_keys.py` beze změny, s přepisem podstrčeným přes `unglued.read_as_manuscript`, a jejich výpisy uloží do `data/results/2026-10-04_recheck/<skript>_<podoba>.txt` (podoby `written`, `careful`, `loose`, u klíčů i `rest`). Tři nové míry (E7, skoro jisté znaky, hesla) píše do `line_order.txt`, `certain_glyphs.txt` a `keyword_cores.txt` (jednotlivé texty v `keyword_cores.jsonl`).
- **Mezipaměti:** žádný z těch pěti skriptů ani čtenáři přepisu, které používají, si výsledky neukládá (prošla jsem je), takže nebylo co přesměrovat. Sledovaný soubor se nezměnil žádný.
- `grid_order.py` má `Pool(4)`; skript mu podstrčí vlastní, který srovnávací texty projde jednou se dvěma procesy a výsledek dá všem třem podobám. `core_gain.py` má `Pool(3)` a čte rukopis jen jak je psán, takže jeho `main` nepouštím a volám jeho funkce (`gain`, `cores`, `mixed`) se dvěma procesy.
- Nepodařilo se: E7 a podíl skoro jistých znaků nemají původní skript (viz výš); obojí je změřené znovu a rozdíl proti starým číslům je popsaný.
