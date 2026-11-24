# 2026-11-24 codebook_state

```toml
jmeno = "codebook_state"
datum = 2026-11-24
co = "Kódovník slov se stavem jedné jednotky přes mezeru (hypotéza b z I387): slovo = hlava + tělo, tělo je kódové slovo otevřeného textu (jádro × koncovka z jeho čtyř stránek), hlavu dalšího slova píše stav z konce předchozího slova podle tabulky naučené z rukou 1 až 3; generátor, ne čtenář"
otazka = "Existuje člen, který dá všechny rysy knihy naráz (šev, návaznost celých slov, bity na slovo, délku, obnovu mezer pravidlem dvojic, pravidlo lavice I330 / I384), což kódovník bez stavu nedal? Když ano, který, a kolik bitů na slovo mu zbývá na obsah?"
mira = "tentýž kód jako I387 (meze_codebook_unit.py, zopakovaný ve skriptu): šev word_order.seam_bits (I145), okraj link_bound (I208), návaznost celých slov na řádcích bez krajních slov, H typu stream_bits (I119), délka, typy, mezery pravidlem dvojic (I372, F1 a slova celá); navíc podíl lavic mezi `k`/`t` po konci `n r s`, po `y o` a v prvním slově řádku, a H(první jednotka | poslední jednotka slova před). Člen sedí, když je každá míra v rozpětí rukou rozšířeném o 5 % jeho středu a lavice po `n r s` > po `y o` > v prvním slově"
nula = "slova řádku zamíchaná v řádku (20 losů), týž kód"
kontrola = "ruka 2 se slovy zamíchanými v řádku: šev −0,003 (zmizí); generátor bez vazby s hlavou pevnou pro typ: šev 0,016, návaznost 0,140, 9,979 bitu, 3 211 typů = čísla I387 (0,015, 0,139, 9,98, 3 211); bez vazby s hlavou losovanou na výskyt: šev −0,001"
skript = "workbench/b0/2026-11-24_meze/meze_codebook_state.py (run, content, show)"
commit = "viz git log"
verdikt = "ne v této rodině: žádný z 54 členů mřížky ani z 18 členů osy obsahu nedá všechny rysy naráz; nejblíž je stav z poslední jednotky, hlava = první jednotka + lavice podle stavu, vazba naučená z rukopisu, reset na řádku a obsah = latinská slabika (5 ze 7: šev, návaznost, délka, mezery F1, lavice), mimo jsou bity na slovo a slova nalezená z mezer; s obsahem = latinské slovo nesedí bity ani návaznost nikdy"
vysledek = "ruce šev 0,144 / 0,261 / 0,253, návaznost 0,056 / 0,127 / 0,077, H typu 9,81 / 9,22 / 10,14, délka 3,53 / 3,88 / 3,94, H(hlava | stav) 3,25 / 2,99 / 3,08; vazba naučená: šev 0,15 až 0,22, s obsahem slova 12,1 bitu a návaznost ~0,00, s obsahem slabiky 10,7 až 10,9 bitu a návaznost 0,05 až 0,07; deterministická vazba šev 0,64 až 1,59 (6× knihy); nejbližší člen šev 0,181, návaznost 0,060, 10,91 bitu, délka 3,71, slova z mezer 0,769, lavice 0,243 / 0,105 / 0,040; obsah na slovo odhadem H typu − H(hlava | stav) = 6,6 / 6,2 / 7,1 bitu"
fakta = ["I389"]
soubory = ["members_run.txt", "content_run.txt", "show_run.txt"]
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

**Soubory.** `members_run.txt` (54 členů, kontroly), `content_run.txt` (osa obsahu), `show_run.txt` (ukázka a rozdíly).
