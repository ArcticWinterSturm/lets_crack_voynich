# 2026-11-24 paragraph_unit

```toml
jmeno = "paragraph_unit"
datum = 2026-11-24
co = "Odstavec jako jednotka nastavení: je předěl na hranici odstavce nastavení celého odstavce, nebo jen jeho hlavička (první slova, první řádek); předpovídá začátek odstavce jeho zbytek; je hranice odstavce hranicí nastavení, nebo textu"
otazka = "Drží vysoký znak (běh `e`, volbu, `ch`/`sh`) celý odstavec, daný na začátku, nebo předěl dělá jen začátek odstavce? Předpovídá první znak, první slovo nebo první řádek odstavce rozdělení vysokého znaku a běhu ve zbytku odstavce víc, než dá stránka? Mění se na hranici i obsah (první jednotka, koncovka, celé slovo)?"
mira = "dvě slova d slov od sebe (d 1 až 30): shoda nad shodou vlastní stránky dvojice v jednom odstavci minus přes hranici odstavce při stejném d (míra line_unit), s vynechanými prvními 1, 2, 3, 5 slovy odstavce a s vynechaným celým prvním řádkem; shoda se slovy prvního řádku podle vzdálenosti od začátku odstavce; vzájemná informace rysu začátku (první jednotka, první slovo, mod prvního řádku) a modu zbytku odstavce"
nula = "shoda vlastní stránky dvojice; začátky odstavců rozdané mezi odstavce téže stránky a téže ruky (200 losů)"
kontrola = "na slovech ZL rozdaných ve stránce, po 5 zasazeních: nastavení odstavce dané znakem začátku a držené (síla 0,3 / 0,5: hranice 5 z 5 a 5 z 5, začátek 5 z 5 a 5 z 5), totéž s driftem uvnitř (hranice 5 / 5, začátek 1 a 3 z 5), drift po slovech bez ohledu na odstavec (hranice 0 a 1 z 5, začátek 0 a 0 z 5); hlavička (jen první slovo odstavce `p`/`f`) zmizí po vynechání prvního slova (+0,020 → −0,001), držené nastavení zůstane i bez prvního řádku (+0,085, z +22)"
skript = "workbench/b0/2026-11-24_meze/meze_paragraph_unit.py; meze_first_line_map.py (první řádek přemapovaný)"
commit = "viz git log"
verdikt = "(0)/(1) ne: odstavec není jednotka nastavení, předěl vysokého znaku na hranici odstavce je celý v prvním řádku odstavce (hlavička), bez něj zmizí; (2) ne pro první znak a první slovo, slabé ano jen pro mod běhu `e` prvního řádku → zbytek (drift úseku, ne nastavení); (5) za hlavičkou zbude jen slabá hranice obsahu (volba, `ch`/`sh`, první jednotka, celé slovo), ne nastavení"
vysledek = "ZL v odstavci minus přes hranici, vysoký znak: všechna slova +0,0385 (z +15,1), bez 1 / 2 / 3 / 5 prvních slov +0,029 / +0,031 / +0,032 / +0,032, bez prvního řádku +0,0004 (z +0,1; bez krajních slov řádku +0,003, z +0,6); A +0,015 (z +1,8), B −0,005; začátek → zbytek: první jednotka z −0,4, první slovo +0,4, mod vysokého znaku prvního řádku +1,2 nad stránkou, mod běhu prvního řádku → běh zbytku +5,5 (B +4,1, ruka 3 +5,4, ostatní ≤ 1,4); bez prvního řádku hranice: vysoký znak +0,000, běh −0,005, volba +0,016 (z +4,5), `ch`/`sh` +0,011 (z +5,6), první jednotka +0,004 (z +3,0), celé slovo +0,0009 (z +2,7)"
fakta = ["I395", "I396"]
soubory = ["paragraph_unit_run.txt", "border_without_first_line_run.txt", "first_line_map_run.txt"]
data_v_gitu = true
vyplneno = "subagentka agentky kola (worktree meze_1124), 24. 11. 2026"
```

**Otázka.** Z `line_centre` (I394): vysoký znak drží úsek textu, ne řádek, a na hranici odstavce se přeruší (+0,056 bez krajních slov řádku). Jeho věta 10. 11.: „pismeno je realne nejaky nastaveni, ktery ti rika at pretocis kola na tohle … casto byva na zacatku odstavce a kdybych to delal ja, tak si udelam nastaveni presne tam“. Hypotéza subagentky (z anomálie v `line_centre`): odstavec je jednotka nastavení.

**Registrace.** Pravidlo, kontroly a předpověď registroval `box.control` před měřením (hlavička výpisu, sha256 `6324ccc6…`, 06:08:09 UTC). Oddíl (0) přidaný na pokyn agentky kola v předpovědi není: dopsala jsem ho, když už běžel první běh bez něj; výstup toho běhu jsem nečetla, přepsal ho druhý.

**(0) Hlavička, nebo nastavení?** (levný zabiják napřed; vysoký znak, v odstavci minus přes hranici odstavce):

| text | všechna slova | bez 1. slova | bez 2 | bez 3 | bez 5 | bez prvního řádku |
|---|---|---|---|---|---|---|
| ZL | +0,0385 (z +15,1) | +0,0289 | +0,0309 | +0,0321 | +0,0318 (z +9,7) | +0,0004 (z +0,1) |
| ZL bez krajních slov řádku | +0,0347 | +0,0347 | +0,0371 | +0,0381 | +0,0389 | +0,0031 (z +0,6) |
| ZL A | +0,0261 (z +4,6) | +0,0216 | +0,0248 | +0,0246 | +0,0250 | +0,0145 (z +1,8) |
| ZL B | +0,0432 (z +15,0) | +0,0319 | +0,0333 | +0,0346 | +0,0341 | −0,0049 (z −1,0) |
| jeho čtyři stránky | +0,0642 (z +4,5) | +0,0565 | +0,0555 | +0,0519 | +0,0244 | −0,0130 (z −0,6) |
| kontrola: hlavička (první slovo `p`/`f`) | +0,0195 (z +7,9) | −0,0008 | −0,0011 | −0,0010 | −0,0037 | −0,0098 |
| kontrola: nastavení odstavce držené | +0,0992 (z +40,6) | +0,0882 | +0,0881 | +0,0866 | +0,0840 | +0,0853 (z +22,0) |

- Kontrola hlavičku od nastavení rozliší: zasazená hlavička zmizí po prvním slově, zasazené nastavení zůstane i bez prvního řádku.
- Rukopis není ani jedno z obou: prvních pět slov nestačí, ale bez celého prvního řádku předěl zmizí.
- **Verdikt (0): hypotéza „odstavec je jednotka nastavení“ padá na levném zabijákovi.** Ne s kontrolou. Předěl na hranici odstavce je hlavička odstavce a hlavičkou je celý jeho první řádek (I321: první řádek odstavce je jiný režim). Meze: v A zůstává +0,015 (z +1,8), na hranici rozhodnutí; jeho čtyři stránky jsou malý vzorek.

**(1) Uvnitř odstavce.** Shoda vysokého znaku slova se slovy prvního řádku odstavce, nad stránkou, podle vzdálenosti od začátku odstavce ve slovech:

| text | 0 až 10 | 10 až 20 | 20 až 40 | 40 až 80 | 80 a dál |
|---|---|---|---|---|---|
| ZL | −0,154 | −0,146 | −0,166 | −0,194 | −0,205 |
| A | −0,218 | −0,175 | −0,195 | −0,199 | −0,244 |
| B | −0,086 | −0,132 | −0,151 | −0,193 | −0,198 |

Zasazená kontrola (síla 0,5): držené −0,089 / −0,016 / −0,028 / −0,049 / −0,065; s driftem −0,080 / −0,050 / −0,073 / −0,089 / −0,095.

- První řádek se zbytku odstavce nepodobá v žádné vzdálenosti (všude pod stránkou, −0,15 až −0,21). S odstupem se rozchází ještě o trochu víc, jako drift.
- Nastavení dané na začátku a držené by dalo plochou křivku blízko nuly, jako kontrola od 10 slov dál.
- **Verdikt (1): ne.** Uvnitř odstavce nic nedrží nastavení z prvního řádku; je tam jen pomalý drift úseku z `line_centre`.

**(2) Předpovídá začátek zbytek?** Vzájemná informace rysu začátku a modu zbytku odstavce, nad začátky rozdanými ve stránce (z) a v ruce (z):

| začátek → zbytek | ZL | A | B | ruce 1 / 2 / 3 |
|---|---|---|---|---|
| první jednotka → vysoký znak | −0,0027 (z −0,4; ruka 0,0) | z −1,1 | z −1,0 | z −1,0 / −0,1 / +0,1 |
| první slovo → vysoký znak | +0,0051 (z +0,4) | −0,3 | +0,5 | −0,1 / +0,2 / −0,8 |
| mod vysokého znaku 1. řádku → vysoký znak | +0,0082 (z +1,2; ruka +6,3) | 0,0 (ruka +5,0) | +0,5 (+2,3) | 0,0 / −0,4 / +1,7 |
| mod běhu 1. řádku → běh | +0,0284 (z +5,5; ruka +10,1) | +1,4 | +4,1 | +1,4 / +0,5 / +5,4 |

- Síla kontroly (první jednotka → vysoký znak zbytku, z ≥ 3): držené nastavení 5 z 5 při síle 0,3 i 0,5; s driftem uvnitř 1 a 3 z 5; drift po slovech 0 z 5.
- **Verdikt (2): ne pro první znak, první slovo a vysoký znak prvního řádku** (s kontrolou, která držené nastavení najde 5 z 5).
- Slabé ano jen pro délku běhu `e`: mod běhu prvního řádku předpoví mod běhu zbytku nad stránku (ZL z +5,5, nesou to B a ruka 3). To je drift úseku (první řádek sousedí se zbytkem), ne znak nastavení; ruka podmínku nemění (proti nule ruky z +10,1, tedy hlavně stránka).
- Hranice ruky a jazyka (I392) jsou vedené jako podmínka: A, B a ruce zvlášť i nula v téže ruce. Nic se tím nezmění.

**(4) f66r** (jeho čtení, odstavce ze zdroje: `.50`–`.56`, `.57`–`.62`, `.63`–`.66`, `.67`–`.69`, `.70`–`.81`; sloupec u prvního řádku geometricky). Pět odstavců je na test málo; je to obrázek, ne zkouška.

| odstavec | začátek | vysoký znak | běh 0 / 1 / 2 | sloupec u 1. řádku |
|---|---|---|---|---|
| `.50`–`.56` (7 ř.) | `pdaiin` | `k` 30, `t` 7, `p` 5, `f` 1 | 21 / 13 / 9 | slovo `rary`, znak `y` |
| `.57`–`.62` (6) | `tocpheey` | `k` 22, `t` 5, `p` 2 | 25 / 3 / 1 | slovo `dary`, znak `f` |
| `.63`–`.66` (4) | `pchof` | `k` 6, `f` 3, `t` 2, `p` 1 | 10 / 2 / 0 | slovo `salf`, znak `y` |
| `.67`–`.69` (3) | `psheody` | `k` 7, `f` 2, `t` 2, `p` 1 | 10 / 1 / 1 | znaky `o`, `d` |
| `.70`–`.81` (12) | `todeeey` | `k` 31, `t` 23, `p` 3 | 31 / 19 / 7 | slovo `ykaly`, znak `c` |

Odstavce začínající `t` (`tocpheey`, `todeeey`) mají víc `t` ve zbytku jen v posledním (23 z 57); `tocpheey` má `t` 5 z 29. Žádná pravidelnost, kterou by šlo bez testu tvrdit.

**(5) Hranice nastavení, nebo textu?**
- Čím by se lišily: hranice nastavení posune jen pozice, které úsek drží (vysoký znak, běh), slovník obsahu (první jednotka, koncovka, celé slovo) zůstane; hranice textu (jiné téma, jiný slovník) posune obsah a totožnost celých slov.
- Změřeno (`border_without_first_line_run.txt`, ZL, bez prvního řádku odstavce): vysoký znak +0,000 (z +0,1), běh −0,005 (z −1,1), volba před vysokým znakem +0,016 (z +4,5), `ch`/`sh` +0,011 (z +5,6), první jednotka +0,004 (z +3,0), koncovka +0,001 (z +0,8), celé slovo +0,0009 (z +2,7).
- **Verdikt (5): za hlavičkou je hranice odstavce slabá hranice obsahu a slovníku, ne nastavení.** Vysoký znak a běh se přes ni nemění; volba, `ch`/`sh`, první jednotka a celá slova o málo. Mez: efekty jsou setiny a hranice textu „jiné téma“ by čekala víc; je to spíš „trochu jiný slovník“.

**Osy rozhodnuté mnou:**
- vzdálenost 1 až 30 slov, shoda nad vlastní stránkou dvojice;
- hlavička jako 1, 2, 3, 5 slov nebo celý první řádek;
- vzdálenostní pásma 0 až 10 / 10 až 20 / 20 až 40 / 40 až 80 / 80+;
- rysy začátku (první jednotka, první slovo, mody prvního řádku), cíl = mody zbytku;
- zasazení: znak začátku `p` pro nastavení `k` a `f` pro `t`, drift uvnitř 0,05 na slovo, drift po slovech 0,035 na slovo.

**Nová hypotéza z anomálie.** Předěl nedělá ani první slovo, ani celý odstavec, ale právě první řádek. Ten se od zbytku liší ve vysokém znaku (`p`/`f`, I255), volbě a `ch`/`sh`. Hypotéza: první řádek odstavce je tentýž druh textu, psaný s jinou sadou vysokých znaků (`p` za `k`, `f` za `t`), ne jiný obsah. Zkouška: v prvních řádcích přemapovat `p`→`k` a `f`→`t` (lavice podle svých) a změřit, zda hranice vysokého znaku zmizí a zda typy slov prvního řádku začnou stát i ve zbytku odstavce častěji než bez přemapování; kontrola tímtéž přemapováním na řádcích uprostřed odstavce.

## První řádek odstavce = tentýž text psaný s `p` za `k` a `f` za `t`? (poslední krok)

Hypotéza subagentky z oddílu výš. Registrováno `box.control` před měřením (`first_line_map_run.txt`, hlavička). Výpis je druhý běh: v prvním měla kontrola uprostřed odstavce chybu (slovník obsahoval vlastní řádek slova, „před“ vyšlo 1,000); po opravě jsem pustila znovu s nezměněným pravidlem i předpovědí, registrace je proto z druhého běhu (06:15:59 UTC), čísla prvních řádků a zasazených kontrol se nezměnila.

**Co už o tom je:**
- I255 (`p`/`f` nese celý první řádek odstavce: 39,5 na tisíc jednotek proti 3,0 jinde);
- I392 (volba `f`/`p` jde s rukou a jazykem);
- `remotefox/remotefox_abeceda.md` ř. 139 („v prvním řádku odstavce píše kniha `p`/`f` tam, kde jinde `k`/`t`“).

Přemapování a to, co po něm zbude, nikdo neměřil. Tady se `p`→`k`, `f`→`t` (lavice `cph`→`ckh`, `cfh`→`cth`) v prvních řádcích provede a měří se předěl, slovník a rozdělení vysokého znaku. Osy: `p`→`t`, `f`→`k`; lavice nechané.

**Kontroly napřed.** Každý první řádek odstavce nahrazen běžným řádkem a v něm `k`→`p`, `t`→`f` (síla 0,8):
- (ii) řádkem téže stránky (tentýž text s `p`/`f`);
- (iii) řádkem stránky jiné ruky (jiný obsah s `p`/`f`).

Po zpětném `p`→`k`, `f`→`t`:

| | předěl | slova knihy | slova zbytku stránky | slova zbytku odstavce |
|---|---|---|---|---|
| (ii) běžný řádek téže stránky | +0,073 → −0,002 (z −0,8) | 0,230 → 0,986 | 0,039 → **0,967** | 0,011 → 0,316 |
| (iii) řádek cizí ruky | +0,065 → +0,013 (z +4,6) | 0,252 → 0,987 | 0,004 → **0,125** | 0,000 → 0,029 |
| **rukopis ZL** | +0,0385 → +0,0002 (z +0,1) | 0,302 → 0,552 | 0,015 → **0,099** | 0,002 → 0,037 |

- Kontrola oddělí „tentýž text“ od „jiného obsahu“ podílem slov vlastní stránky: 0,97 proti 0,13.
- Druhá registrovaná kontrola neprošla: totéž přemapování na slovech s `p`/`f` uprostřed odstavce zvedne podíl slov knihy taky (0,451 → 0,674, +0,223, skoro jako v prvních řádcích +0,250). Zisk slov knihy je proto nediagnostický (slova s `k` jsou prostě častá) a nečtu ho.

**(1) Rukopis** (ZL; osy vedle):
- (a) Předěl zmizí s `p`→`k`, `f`→`t` (+0,0385 → +0,0002, z +0,1). S `p`→`t`, `f`→`k` jen zčásti (+0,013, z +5,1); s nechanými lavicemi +0,004 (z +1,5).
- (c) Rozdělení vysokého znaku prvních řádků proti zbytku: celková variační vzdálenost 0,318 → 0,027 (`p`→`k`, `f`→`t`), 0,230 (`p`→`t`, `f`→`k`).
- (b) Slova vlastní stránky ale přemapováním skoro nepřibudou: 0,015 → 0,099 (`p`→`t`, `f`→`k` 0,103). To je úroveň řádku cizí ruky (0,125), ne přemapovaného řádku téže stránky (0,967).
- A a B: v B předěl zmizí (−0,003, z −1,2), v A zbude +0,016 (z +2,8) s kteroukoli osou; ruka 1 +0,015, ruce 2 a 3 ≈ 0.

**Verdikt: ne pro „tentýž text“, platí pro „`p`/`f` místo `k`/`t` v četnostech“.** Ne s kontrolou. První řádek odstavce píše `p` a `f` přesně v poměru, v jakém zbytek píše `k` a `t` (po přemapování předěl i rozdíl rozdělení zmizí). Jeho slova se ale po přemapování stanou slovy vlastní stránky jen v 10 % (přemapovaný běžný řádek téže stránky 97 %), jako řádek z jiné stránky. První řádek tedy není tentýž text stránky s vyměněnými písmeny, je to jiný obsah psaný s `p`/`f`. Meze: podíl slov stránky závisí na velikosti slovníku stránky; kontrola (iii) bere cizí ruku, ne „jiný druh textu“ obecně.

**(3) Co zbude po přemapování** (první řádek proti druhému řádku odstavce, ZL):
- délka slova 4,21 proti 3,78 jednotky (A 3,93 / 3,57, B 4,36 / 3,90);
- slov s `ch`/`sh` 0,466 proti 0,389;
- první slovo začíná po přemapování `k` (0,55) nebo `t` (0,27) proti `d o y s` druhého řádku: na místě znaku navíc stojí sám vysoký znak;
- `-m` na konci 0,183 proti 0,195 (žádný rozdíl);
- volba před vysokým znakem u druhého slova podobná.

„Jiný režim“ prvního řádku je tedy nad `p`/`f`: delší slova, víc `ch`/`sh` a první slovo začínající vysokým znakem místo `d`/`o`/`y`/`s`.

**(4) A proti B a po rukách** (podíl slov s `p` / `f` v prvních řádcích, která jsou slovy knihy): s `p` jak stojí 0,339, `p`→`k` 0,543, `p`→`t` 0,561; s `f` jak stojí 0,152, `f`→`t` 0,562, `f`→`k` 0,590. A: `f`→`t` 0,529, `f`→`k` 0,588; B: 0,572 / 0,591. Ruce stejně. Slovník `k` od `t` nerozliší (s oběma se slova stanou slovy knihy stejně často), takže „v A `f`→`t`, v B ne“ tím rozhodnout nejde. Rozlišuje předěl: v B `p`→`k`, `f`→`t` (−0,003) jasně líp než `p`→`t`, `f`→`k` (+0,013); v A obě stejně (+0,016).

**(5) f66r** (jeho čtení, před → po; slova, která se stanou slovy stránky nebo knihy):

| odstavec | před | po | nová slova stránky / knihy |
|---|---|---|---|
| `f66r.50` | `pdaiin oteedy opchedy chap chefchy shddy ypches cholpchd okedals` | `kdaiin oteedy okchedy chak chetchy shddy ykches cholkchd okedals` | `okchedy`, `chetchy` (kniha) |
| `f66r.57` | `tocpheey dol kaody qokeody qokshy qopaiin dair yko das okyd` | `tockheey … qokaiin …` | `qokaiin` (kniha) |
| `f66r.63` | `pchof sholfosdaiin qotar otalor fchedys chedy dar odair ofaram` | `kchot sholtosdaiin … tchedys … otaram` | `otaram` (kniha) |
| `f66r.67` | `psheody cfhol shofol okeody qokaldy ytarody shedy shedy dair` | `ksheody cthol shotol …` | `ksheody`, `cthol`, `shotol` (kniha) |
| `f66r.70` | `todeeey keody chdy keody shedy shekeefy chdy sheol shol kedy daly` | `… shekeety …` | žádné |

Žádné přemapované slovo se nestane slovem zbytku f66r; sedm se stane slovy knihy.

**Osy rozhodnuté mnou:**
- dvojí mapa (`p`→`k`, `f`→`t` / `p`→`t`, `f`→`k`) a lavice s ní i bez ní;
- slovník knihy = slova mimo první řádky odstavců;
- síla zasazení 0,8;
- cizí obsah = řádek stránky jiné ruky;
- „zbude“ měřeno proti druhému řádku odstavce.

**Nová hypotéza z anomálie.** Přemapovaný první řádek má vlastní stránku za slovník stejně málo jako řádek z cizí ruky, má delší slova, víc `ch`/`sh` a začíná vysokým znakem. Vypadá jako nadpis: jméno nebo popisek věci, ne pokračování textu stránky. Zkouška: jsou přemapovaná slova prvních řádků častěji slovy popisků (lokusy `L`, popisky rostlin a postav) než slova běžných řádků, proti řádkům cizí ruky jako nule?

**Soubory.** `paragraph_unit_run.txt` (registrace, body 0 až 4, kontroly), `border_without_first_line_run.txt` (bod 5 bez prvního řádku), `first_line_map_run.txt` (registrace, první řádek přemapovaný). Run from data/: `PYTHONPATH=../scripts python3 ../workbench/b0/2026-11-24_meze/meze_paragraph_unit.py`, jedno vlákno, ~6 min.
