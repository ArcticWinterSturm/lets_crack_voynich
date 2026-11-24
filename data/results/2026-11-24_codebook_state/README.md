# 2026-11-24 codebook_state

```toml
jmeno = "codebook_state"
datum = 2026-11-24
co = "Kódovník slov se stavem jedné jednotky přes mezeru (hypotéza b z I387): slovo = hlava + tělo, tělo je kódové slovo otevřeného textu (jádro × koncovka z jeho čtyř stránek), hlavu dalšího slova píše stav z konce předchozího slova podle tabulky naučené z rukou 1 až 3; generátor, ne čtenář"
otazka = "Existuje člen, který dá všechny rysy knihy naráz (šev, návaznost celých slov, bity na slovo, délku, obnovu mezer pravidlem dvojic, pravidlo lavice I330 / I384), což kódovník bez stavu nedal? Když ano, který, a kolik bitů na slovo mu zbývá na obsah?"
mira = "tentýž kód jako I387 (meze_codebook_unit.py, zopakovaný ve skriptu): šev word_order.seam_bits (I145), okraj link_bound (I208), návaznost celých slov na řádcích bez krajních slov, H typu stream_bits (I119), délka, typy, mezery pravidlem dvojic (I372, F1 a slova celá); navíc podíl lavic mezi `k`/`t` po konci `n r s`, po `y o` a v prvním slově řádku, a H(první jednotka | poslední jednotka slova před). Člen sedí, když je každá míra v rozpětí rukou rozšířeném o 5 % jeho středu a lavice po `n r s` > po `y o` > v prvním slově"
nula = "slova řádku zamíchaná v řádku (20 losů), týž kód"
kontrola = "ruka 2 se slovy zamíchanými v řádku: šev −0,003 (zmizí); generátor bez vazby s hlavou pevnou pro typ: šev 0,016, návaznost 0,140, 9,979 bitu, 3 211 typů = čísla I387 (0,015, 0,139, 9,98, 3 211); bez vazby s hlavou losovanou na výskyt: šev −0,001"
skript = "workbench/b0/2026-11-24_meze/meze_codebook_state.py (run, content, show), meze_neighbour_edit.py (slovo jako editace předchozího)"
commit = "viz git log"
verdikt = "ne v této rodině: žádný z 54 členů mřížky ani z 18 členů osy obsahu nedá všechny rysy naráz; nejblíž je stav z poslední jednotky, hlava = první jednotka + lavice podle stavu, vazba naučená z rukopisu, reset na řádku a obsah = latinská slabika (5 ze 7: šev, návaznost, délka, mezery F1, lavice), mimo jsou bity na slovo a slova nalezená z mezer; s obsahem = latinské slovo nesedí bity ani návaznost nikdy"
vysledek = "ruce šev 0,144 / 0,261 / 0,253, návaznost 0,056 / 0,127 / 0,077, H typu 9,81 / 9,22 / 10,14, délka 3,53 / 3,88 / 3,94, H(hlava | stav) 3,25 / 2,99 / 3,08; vazba naučená: šev 0,15 až 0,22, s obsahem slova 12,1 bitu a návaznost ~0,00, s obsahem slabiky 10,7 až 10,9 bitu a návaznost 0,05 až 0,07; deterministická vazba šev 0,64 až 1,59 (6× knihy); nejbližší člen šev 0,181, návaznost 0,060, 10,91 bitu, délka 3,71, slova z mezer 0,769, lavice 0,243 / 0,105 / 0,040; obsah na slovo odhadem H typu − H(hlava | stav) = 6,6 / 6,2 / 7,1 bitu"
fakta = ["I389", "I390"]
soubory = ["members_run.txt", "content_run.txt", "show_run.txt", "neighbour_edit_run.txt"]
data_v_gitu = true
vyplneno = "subagentka agentky kola (worktree meze_1124), 24. 11. 2026"
```

**Otázka.** I387: kódovník bez stavu dá bity na slovo, délku i mezery knihy, ale jen desetinu až pětinu jejího švu. Hypotéza subagentky z I387 (ne jeho slova), kterou původní agentka kola vidí i z I388 („klidně stav“): konec slova nastaví stav, ze kterého se píše začátek dalšího, a obsah slova je na tom nezávislý.

**Generátor.** Otevřený text je zadržená latina baterie (`latin_bacon_secretum_secretorum`), 10 000 jednotek na řádcích ruky 2.

- Tělo je kódové slovo typu: jádro a koncovka z rozdělení slov jeho čtyř stránek (nezávislé části), nejčastější typy nejpravděpodobnější těla.
- Hlava dalšího slova se píše ze stavu podle P(hlava | stav) naučené na rukách 1 až 3 (30 000 slov). Stav, který je v rukopisu méně než 5×, couvne na třídu konce.

**Osy** (projité všechny, 3 × 3 × 3 × 2 = 54 členů, `members_run.txt`):

- **stav:** poslední jednotka / poslední dvě / třída konce (`y n r l s m o`, jiné);
- **co stav určuje:** první jednotku / první jednotku a lavici každého `k`/`t` těla (`ckh`/`cth` s P(lavice | stav), I330 / I384) / celou předponu před vysokým znakem v prvních třech jednotkách (volba `o`/`y`/`qo`/nic, jinak první jednotka);
- **vazba:** deterministická (nejčastější hlava stavu) / naučená (hlava losovaná z P(hlava | stav) rukopisu, tedy tabulka s jeho šumem) / napůl (polovina hlav z P(hlava) bez ohledu na stav);
- **reset:** první slovo řádku ze stavu „začátek řádku“ / ze slova na konci předchozího řádku.
- **Osa obsahu** je moje, mimo zadání (`content_run.txt`): latinské slovo / jeho kmen bez koncovky / latinská slabika. Prošla jen s vazbou naučenou a resetem (2 × 9 = 18 členů), protože jen tam šev sedí.

**Výsledek** (vybrané řádky; celé ve výpisech):

| text | šev | návaznost | H typu | délka | slova z mezer | lavice `nrs` / `yo` / první | sedí |
|---|---|---|---|---|---|---|---|
| ruka 1 | 0,144 | 0,056 | 9,81 | 3,53 | 0,655 | 0,298 / 0,168 / 0,059 | |
| ruka 2 | 0,261 | 0,127 | 9,22 | 3,88 | 0,678 | 0,193 / 0,064 / 0,035 | |
| ruka 3 | 0,253 | 0,077 | 10,14 | 3,94 | 0,690 | 0,099 / 0,037 / 0,032 | |
| ruka 2 zamíchaná v řádku | −0,003 | −0,005 | 9,19 | 3,88 | 0,751 | 0,108 / 0,089 / 0,113 | |
| bez vazby, hlava pevná pro typ (= I387) | 0,016 | 0,140 | 9,98 | 4,17 | 0,628 | 0,091 / 0,094 / 0,093 | |
| `last,first,det,reset` | 1,586 | 0,158 | 11,26 | 4,18 | 0,889 | | 0/7 |
| `last,first,learnt,reset` | 0,219 | 0,013 | 12,13 | 4,17 | 0,626 | 0,145 / 0,094 / 0,068 | 4/7 |
| `last,bench,learnt,reset` | 0,219 | 0,004 | 12,19 | 4,20 | 0,612 | 0,243 / 0,104 / 0,037 | 3/7 |
| `last,bench,learnt,reset,stem` | 0,206 | 0,006 | 11,76 | 3,98 | 0,683 | 0,244 / 0,112 / 0,026 | 5/7 |
| **`last,bench,learnt,reset,syllable`** | 0,181 | 0,060 | 10,91 | 3,71 | 0,769 | 0,243 / 0,105 / 0,040 | 5/7 |
| `class,first,learnt,reset,syllable` | 0,185 | 0,064 | 10,80 | 3,72 | 0,747 | 0,136 / 0,091 / 0,053 | 5/7 |

- **Deterministická vazba dá šev 6× silnější než kniha** (0,64 až 1,59) a hlava pak nenese žádný bit (H(hlava | stav) 0 až 1,8). **Napůl vazba šev ztratí** (0,04 až 0,06). **Šev knihy dá jen vazba naučená z rukopisu** (0,13 až 0,23 ve všech osách). Kniha tedy píše hlavu ze stavu jen napůl: stav vysvětlí asi 0,25 z ~3,3 bitu první jednotky (H(hlava | stav) na rukou 2,99 až 3,25).
- **S obsahem = latinské slovo nesedí nikdy bity ani návaznost.** 12,1 bitu = 10 bitů slova + ~3,2 bitu hlavy, ruce 9,2 až 10,1. Návaznost ~0,00 proti 0,06 až 0,13: losované hlavy rozdrobí slova na 6 000 typů.
- **S obsahem = slabika** se návaznost vrátí do rozpětí knihy (0,05 až 0,07; bez stavu měl slabičný kódovník 0,96) a délka sedí (3,67 až 3,75). Bity zůstanou o 0,6 až 0,8 nad nejvyšší rukou a slova se z mezer obnoví lépe než v knize (0,72 až 0,78 proti 0,66 až 0,69).
- **Odhad obsahu.** Je-li hlava jen stav a šum, nese slovo rukopisu na obsah H typu − H(hlava | stav) = 6,6 / 6,2 / 7,1 bitu (ruce 1 / 2 / 3). To je méně než latinské slovo (10,0) a o něco méně než latinská slabika (7,5 v I387). Nese-li hlavu obsah, je to až 9,2 až 10,1 bitu, ale pak hlava není psaná stavem; stav vysvětlí jen ~0,25 bitu z ní.

**Ukázka** (`show_run.txt`, nejbližší člen, prvních 20 řádků; ř. 7 generátoru vedle `f66r.54` jeho čtení):

```
generátor 7   chokeey doeeedy ktar yypchey qtary ol leedy py oetshdy chokl ookeeody qar
generátor 15  qokey qair qal chty choar shary sheey lam chl ykal
f66r.54       qokeeody qokeody qokeody qokar sheky qokeeody okedy kodary
f66r.55       ykeeody choekeey okeody chekeody qokeey dyky chctho rotaiin
f66r.56       dsheol okaiin sheodaiin
```

**Kde se generátor viditelně liší** (co rukopis píše a generátor ne):

- **Žvatlání.** `f66r.54` píše `qokeeody qokeody qokeody … qokeeody`, sousedy skoro stejné. Generátor sousedy nespojuje: obsah je slabika latiny a stav jedna jednotka.
- **`q` mimo `qo`.** Generátor píše `qd`, `qtary`, `qkald`, `qal`, `qy`, `ql`. V rukopisu stojí `q` skoro jen před `o`: hlava a tělo se skládají bez vazby uvnitř slova.
- **`aiin` uprostřed slova.** Generátor píše `aiinoky`, `aiinoldy`, `aiinotedy`, které rukopis nemá.
- **Jednojednotková slova.** Generátor nikdy nenapíše `y`, `s`, `r`, `o`, `l` ani samotné `aiin`, `ar`, `al`, které ruka 2 píše často: hlava se vždy přilepí k tělu. Mezi častými slovy ruky 2 chybí generátoru `qokain qokeedy aiin qokaiin ar y s okaiin okeedy`.
- **Generátor navíc píše** `ooy oar oal oy oey qky doy`.
- **Podíly prvních jednotek** sedí: `o` 0,223 / 0,200, `q` 0,202 / 0,176, `ch` 0,130 / 0,149.

**Meze.**

- Jeden latinský text a jedna gramatika těl (z jeho čtyř stránek).
- Tabulky hlav jsou naučené na týchž rukou, se kterými se srovnává (vazbu „naučenou“ tak dostane šev rukopisu skoro zadarmo; zkouší se, co s ní udělají ostatní rysy).
- Rozpětí „sedí“ je rozšířené o 5 % středu.
- Osa obsahu jen s vazbou naučenou a resetem.
- Rozpad slov s `l` (I374) neměřen.

**Nová hypotéza z anomálie.** Kniha má šev jen napůl ze stavu, žvatlání sousedních slov a slova, jejichž první jednotka nese ~3 bity, které konec předchozího slova nevysvětlí. Generátor nemá žvatlání a skládá hlavu a tělo bez vazby uvnitř slova (`qd`, `aiinoky`).

Hypotéza: stav přes mezeru není jen konec předchozího slova, ale celé předchozí slovo jako výchozí bod. Další slovo se píše jako malá změna předchozího (žvatlání, I290 `qokeeody` → `qokeody`), změnou nese obsah ~6 bitů a jeho první jednotka plyne z té změny. Zkouška: generátor „slovo = předchozí slovo + editace kódovaná obsahem“ proti týmž sedmi rysům a podílu blízkých sousedních dvojic (17 až 21 %, `neighbour_wheel_steps`).

**Slovo jako editace předchozího** (hypotéza z lomu výš, levný zabiják napřed; `neighbour_edit_run.txt`). Vzdálenost = editace na jednotkách kanonu (vlož, vypusť, zaměň jednu); „blízko“ = vzdálenost ≤ 1. Nuly: slova zamíchaná v řádku, slova rozdaná ve stránce, řádky stránky v jiném pořadí (20 losů).

| text | sousedé | týž řádek, nesousedé | další řádek | o 5 řádků | náhodná dvojice | sousedé: v řádku zamíchané (z) | ve stránce rozdané | bity nad řádek / nad stránku |
|---|---|---|---|---|---|---|---|---|
| jeho 4 stránky | 5,65 % | 4,30 % | 2,78 % | 3,44 % | 2,61 % | 4,39 % (+2,9) | 3,04 % | 0,030 / 0,007 |
| ZL ruka 1 | 7,86 % | 6,28 % | 6,09 % | 5,72 % | 4,35 % | 6,57 % (+6,6) | 5,58 % | 0,083 / 0,080 |
| ZL ruka 2 | 6,79 % | 6,51 % | 7,04 % | 5,70 % | 4,31 % | 6,36 % (+1,8) | 5,43 % | 0,140 / 0,157 |
| ZL ruka 3 | 6,21 % | 4,91 % | 5,20 % | 4,49 % | 3,29 % | 5,13 % (+5,5) | 3,97 % | 0,084 / 0,088 |
| ZL celé | 6,87 % | 5,70 % | 6,02 % | 5,21 % | 3,30 % | 5,95 % (+10,6) | 4,80 % | 0,135 / 0,150 |

- **Blízkost souseda je skoro celá slovník řádku a stránky.** ZL: náhodná dvojice 3,30 % → stránka 4,80 % → řádek 5,95 % → soused 6,87 %. Soused přidá nad řádek +0,9 bodu (ruka 2 +0,4, z +1,8). Bity, které předchozí slovo dá o slově nad to, co dá řádek: 0,03 až 0,14 bitu (návaznost celých typů bez krajních slov), tedy nejvýš 1,5 % z 9 až 10 bitů slova.
- **Další řádek je blíž než jiné řádky téže stránky.** ZL 6,02 % proti řádkům v jiném pořadí 5,18 % (z +6,9; ruka 2 +6,5, ruka 3 +7,6; jeho stránky −0,4) a skoro tak blízko jako slova téhož řádku (5,70 %).
- **Sada editací je velká a stejná jako mezi náhodnými slovy řádku.** 1 793 blízkých sousedních dvojic ZL má 303 druhů editace, dvanáct nejčastějších pokryje 0,28. Podíly jsou skoro stejné jako v zamíchaných řádcích (`-d` 0,031 / 0,035, `-e` 0,030 / 0,030, `+e` 0,029 / 0,031, `k>t` 0,020 / 0,016). Vyčnívá jen `s>aiin` (0,031 proti 0,005).
- **`f66r.54` až `.56`:**
  - Jedinou editací se spojí jen `qokeeody` → `qokeody` (vypuštěné `e` na 4. místě) a `qokeody` → `qokeody` (totéž).
  - `okeody` → `chekeody` jsou dvě editace (`+ch`, `o>e`).
  - `qokeody` → `qokar` jsou 4 editace, ostatní sousedé 3 až 6.
  - Žvatlání `qokeeody qokeody qokeody … qokeeody` je opakování v řádku, ne řetěz malých editací (`qokeeody` se vrací po třech jiných slovech).

**Rozříznuto po `l`** (I374: slovo s `l` uvnitř jsou dvě slova bez mezery; každé slovo rozříznuté za vnitřním `l` nebo `al`, ZL +4 073 slov). Přebytek souseda nad řádkem zmizí: ZL 8,39 % proti 8,44 % zamíchaným v řádku (z −0,5), ruka 1 +0,8 bodu (z +4,9), ruka 2 −1,0 bodu (z −5,4), ruka 3 +0,1 (z +0,5), jeho stránky +0,05 (z +0,1). Další řádek zůstane bližší než ostatní řádky stránky (ZL z +7,0, ruka 2 +6,0, ruka 3 +4,0). Bity nad řádek vzrostou na 0,10 až 0,26, protože půlky rozříznutého slova stojí vedle sebe ve stálých dvojicích (`l chedy`, I374). To je vazba dvojice, ne editace souseda.

**Čím se to liší od I213** (`scripts/analysis/lavice/neighbour_wheel_steps.py`, `2026-10-26_neighbour_wheel_steps`). I213 změřil blízké sousedy (vzdálenost 1 až 2) proti slovům zamíchaným ve stránce (ruce 0,207 / 0,193 / 0,184 proti 0,174 / 0,173 / 0,145) a jejich změny proti geometrii kola. Tady je nově nula slovníku řádku (slova zamíchaná v řádku), bity nad řádek, další řádek proti ostatním řádkům stránky, rozložení editací proti zamíchaným řádkům a text rozříznutý po `l`. Generátor (krok 2) jsem nestavěla, takže kontroly (a) až (c) nového generátoru (`q` jen před `o`, jednojednotková slova, rozpad po `l`) zatím nemají na čem stát.

**Verdikt k editaci.** Ne, jako hlavní mechanismus. Popis s nulami, bez zasazeného generátoru: krok 2 (generátor) jsem nestavěla, protože krok 1 nenechal prostor. Soused nese nad řádek jen ~0,9 bodu blízkosti (po rozříznutí po `l` nic) a ≤ 0,14 bitu, editací je mnoho druhů a rozložené jako mezi náhodnými slovy řádku. Zbývá **editace vůči něčemu, co drží řádek** (nastavení řádku): slova řádku jsou si blízká, protože stojí ve stejném řádku. To, že další řádek je blíž než ostatní řádky stránky, říká, že to „něco“ se mění po řádcích pomalu (drift nastavení z řádku na řádek, ne skok). Zkouška: najít pro každý řádek slovo nebo kostru, ke kterému jsou slova řádku nejblíž (střed řádku), a změřit, jak se ten střed mění od řádku k řádku a zda souvisí se znakem sloupce f66r tam, kde ho řádek má.

**Soubory.** `members_run.txt` (54 členů, kontroly), `content_run.txt` (osa obsahu), `show_run.txt` (ukázka a rozdíly), `neighbour_edit_run.txt` (slovo jako editace předchozího).
