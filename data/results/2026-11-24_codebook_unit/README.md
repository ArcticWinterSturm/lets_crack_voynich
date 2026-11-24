# 2026-11-24 codebook_unit

```toml
jmeno = "codebook_unit"
datum = 2026-11-24
co = "Jednotka (zeď P3): text, kde slovo rukopisu je kódová položka bez stavu pro slovo nebo slabiku otevřeného textu (kódovník rám × jádro × koncovka z rozdělení slov jeho čtyř stránek), změřený týmiž měrami jako rukopis"
otazka = "Vyrobí „slovo = kódová položka bez stavu“ šev o síle knihy a zároveň její ostatní rysy (bity na slovo, návaznost slov, obnovu mezer)? remotefox/remotefox_teorie.md (Co z dat sedí) říká, že šev unese i jednotka slabiky či kódu bez stavu"
mira = "šev word_order.seam_bits (I145), okraj link_bound na řádcích bez krajních slov (I208, seam_without_state), návaznost slov (MI sousedních typů bez krajních slov minus nula), H typu stream_bits (I119, I204), délka, počet typů, mezery nalezené znovu (P(mezera | jednotka před, za) na střídavých blocích 10 řádků: F1 a podíl slov nalezených celých)"
nula = "slova řádku zamíchaná v řádku (seam_bits 20 losů, link_bound 20 losů), týž kód pro všechny texty"
kontrola = "ruka 2 se slovy zamíchanými v řádku (šev −0,004, okraj −0,004, návaznost −0,007); latina po písmenech (každá záměna 17 písmen bez stavu)"
skript = "workbench/b0/2026-11-24_meze/meze_codebook_unit.py"
commit = "viz git log"
verdikt = "ne: žádný kódovník bez stavu nedá šev a ostatní rysy knihy naráz; šev o síle rukou 2 a 3 dá jen slabičný kódovník, jehož rám a koncovka nesou okrajová písmena slabiky, a ten má návaznost slov 7× až 20× vyšší a o 2 bity méně na slovo"
vysledek = "šev ruce 0,143 / 0,262 / 0,254; kódovník slov 0,015 až 0,051, slabik 0,045, slabik s okraji 0,316; návaznost ruce 0,044 / 0,125 / 0,074, kódovníky slov 0,137 až 0,144, slabik 0,962 a 0,965; H typu ruce 9,81 / 9,22 / 10,14, kódovníky slov 9,97 až 9,98, slabik 7,48; slova nalezená z mezer ruce 0,655 / 0,678 / 0,690, kódovníky slov 0,567 až 0,759, latina po písmenech 0,235"
fakta = ["I387"]
soubory = ["codebook_unit_run.txt"]
data_v_gitu = true
vyplneno = "subagentka agentky kola (worktree meze_1124), 24. 11. 2026"
```

**Otázka.** I204: slovo rukopisu nese 9 až 10 bitů jako typ, skoro jako slovo latiny. `seam_without_state` ukázal, že šev rukou 2 a 3 nevyrobí žádná šifra bez stavu po písmenech; řádek „jednotka 3 písmen bez stavu 0,23“ (`latin ends 3`) stojí za větou z jeho stránky teorií, že šev unese i jednotka slabiky či kódu bez stavu. Tady je to kódovník, ne `latin ends 3`.

**Kódovníky** (typ otevřeného textu má všude totéž kódové slovo, kódová slova různá). Části jsou ze slov jeho čtyř stránek (1 137 slov): rám = první jednotka (23 druhů: `o` 229, `ch` 207, `d` 142, `sh` 128, `q` 127), jádro = jednotky mezi (358 druhů), koncovka = poslední jednotka (21 druhů: `y` 459, `ar` 105, `l` 101, `aiin` 90).

- `word grammar`: latinské slovo → rám + jádro + koncovka losované podle podílů, nejčastější slova nejpravděpodobnější kódy (Zipf). Ukázka: `mathematica dicitur doctrinalis uel` → `tchey ry foky oar`.
- `word grammar rnd`: tatáž kódová slova rozdaná náhodně.
- `word types`: latinský typ pořadí r → typ rukopisu pořadí r (ruce 1 až 3), za jejich počtem gramatika.
- `stem + ending`: kmen → rám + jádro, latinská koncovka (`-ibus`, `-orum`, … `-m`) → koncovka rukopisu podle pořadí četnosti.
- `syllable`: latinská slabika → kódové slovo gramatiky; slovo rukopisu je slabika.
- `word edges`, `syllable edges`: rám je funkcí prvního písmene slova nebo slabiky, koncovka funkcí posledního (podle pořadí podílů), jádro losované.

**Výsledek** (10 000 slov na text, řádky ruky 2):

| text | šev | okraj | návaznost | H typu | délka | typy | mezery F1 | slova celá |
|---|---|---|---|---|---|---|---|---|
| ruka 1 | 0,143 | 0,135 | 0,044 | 9,81 | 3,53 | 2 742 | 0,848 | 0,655 |
| ruka 2 | 0,262 | 0,248 | 0,125 | 9,22 | 3,88 | 2 191 | 0,870 | 0,678 |
| ruka 3 | 0,254 | 0,255 | 0,074 | 10,14 | 3,94 | 2 893 | 0,869 | 0,690 |
| ruka 2, slova zamíchaná v řádku | −0,004 | −0,004 | −0,007 | 9,19 | 3,88 | 2 191 | 0,894 | 0,751 |
| latina po písmenech | 0,051 | 0,048 | 0,139 | 9,98 | 5,68 | 3 211 | 0,565 | 0,235 |
| kód: word grammar | 0,015 | 0,017 | 0,139 | 9,98 | 3,26 | 3 211 | 0,892 | 0,759 |
| kód: word grammar rnd | 0,028 | 0,024 | 0,143 | 9,98 | 4,66 | 3 211 | 0,826 | 0,616 |
| kód: word types | 0,017 | 0,013 | 0,142 | 9,98 | 3,82 | 3 211 | 0,858 | 0,684 |
| kód: stem + ending | 0,033 | 0,032 | 0,137 | 9,97 | 3,78 | 3 203 | 0,860 | 0,693 |
| kód: syllable | 0,045 | 0,042 | 0,962 | 7,48 | 2,91 | 510 | 0,932 | 0,846 |
| kód: word edges | 0,051 | 0,047 | 0,144 | 9,98 | 4,36 | 3 211 | 0,800 | 0,567 |
| kód: syllable edges | 0,316 | 0,307 | 0,965 | 7,48 | 4,29 | 510 | 0,836 | 0,596 |

- Kódovník slov (kterýkoli z pěti) dá bity na slovo (9,97 až 9,98 proti 9,22 až 10,14), délku a obnovu mezer jako ruce. Latina po písmenech obnovu mezer nedá (0,235 proti 0,66 až 0,69). Šev ale dá jen 0,015 až 0,051, desetinu až třetinu ruky 1 a pětinu rukou 2 a 3.
- Šev knihy dá jen `syllable edges` (0,316). Za cenu, kterou rukopis nemá: návaznost slov 0,965 (ruce 0,04 až 0,13), 7,48 bitu na slovo a 510 typů (ruce 2 191 až 2 893).
- Věta z jeho stránky teorií tedy drží jen pro šev sám. Pro šev spolu s ostatními rysy neplatí.

**Meze.** Jeden latinský text (zadržený text baterie), jedna gramatika (rám = první jednotka, koncovka = poslední, části nezávislé); kódovník slabik bez slabik delších slov; míra mezer je jednoduchý model sousedních jednotek, ne `found_spaces` (archiv); návaznost na řádcích bez krajních slov (pravidlo I208).

**Nová hypotéza z anomálie.** Rukopis má silný šev (0,25) a slabou návaznost celých slov (0,04 až 0,13). Informace přes mezeru tedy sedí jen v okrajových jednotkách, ne v tom, které slovo stojí vedle kterého. Bez stavu to nejde: slabiky s okraji nesou šev, ale táhnou s sebou i slovo. Hypotéza: konec slova nastaví stav, ze kterého se píše začátek dalšího (jeho axiom švu), a obsah slova je na tom nezávislý. Rozhodne ji kódovník slov, jehož rám se vybere podle koncovky předchozího kódového slova (stav jedné jednotky). Ten by měl dát šev ~0,25 při návaznosti ~0,1 a 10 bitech na slovo.

**Soubory.** `codebook_unit_run.txt`.
