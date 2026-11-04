# Analýza kola na f57v

Všechno, co o kole na listu f57v víme z vlastního čtení: co na něm stojí znak po znaku, kde ho čteme jinak než běžný přepis a proč, a co stojí na listu naproti. Co si o kole myslí RemoteFox, je na stránce [RemoteFoxova teorie](remotefox_teorie.md); měření a všechny pokusy jsou v [zápisech pokusů](remotefox_analyza_kola_pokusy.md).

> !! **RemoteFox:** Slova ve Voynichu na sebe nenavazují: z jednoho slova se nedá odhadnout další, jak to jde v každém jazyce ([Pořadí slov](VLASTNOSTI.md#poradi-slov)). Je tedy jasné, že je něco randomizuje na úrovni ciphertextu, takže vztahy mezi slovy mizí. A protože poslední znak předchozího slova ovlivňuje začátek následujícího podle nějakých pravidel ([šev mezi slovy](VLASTNOSTI.md#sev-mezi-slovy)), byla od začátku moje teorie, že klíčem je vždycky poslední písmeno předchozího slova. Na začátcích řádků se ke slovům doslova přidávají zvláštní písmena, aby bylo čím šifrovat ([znak navíc na začátku řádku](../docs/archiv/EXPERIMENTY_do_2026-10-29.md#ma-prvni-slovo-radku-znak-navic)). Nejasné bylo, jaký šifrovací algoritmus se použil ([přehled zkoušených strojů](docs/hypotezy_agenti/mechanismus.md)). A pak při zadání „najdi všechno, co by mohlo fungovat jako čísla“ narazím na tuhle totálně alien WTF stránku. Zcela očividně popisuje šifrovací stroj: čtyřikrát opakují abecedu a tak podobně.
>
> V celém Voynichu nedává smysl naprosto nic. Jakože nic, doslova se to vzpírá analýzám: stejné popisky stojí u různých věcí ([popisky a obrázky](VLASTNOSTI.md#popisky-a-obrazky)), slova mají gramatiku slova, ale nemají gramatiku věty. A pak tohle. Na tomhle dává smysl úplně všechno. A doslova to má na protější stránce tutoriál, lol ([list f66r](#list-naproti-kolu-f66r)). A speciální znaky, které jsou použité jen na těchhle dvou místech ([pět znaků](#pet-znaku-ktere-jsou-v-celem-rukopisu-jen-tady)).
>
> **Moje pointa: tohle je EXTRÉMNĚ podezřelé a vsadím se, že je to doslova algoritmus, kterým je to šifrované.**

> ++ **Co z RemoteFoxových intuicí obstálo (21. 10. 2026).** Intuice tu často předběhla měření, a kde ji měření mohlo vyvrátit, zatím nevyvrátilo:
>
> - **Písmo v řádku jde tak, jak je kolo rozložené** (rámeček níž; FAKTA I95, I96): slova s `e` stojí u začátku řádku, slova s rodinou `a` u konce, `k` před `t`, u všech tří rukou. Nula, která slova v řádku přehází, to nedá nikdy.
> - **Klíč z posledního písmene předchozího slova** potvrzený není, ale teprve teď se dá poctivě zkoušet. Hrubá síla ho do 20. 10. najít nemohla, ani kdyby platil: skóre bralo jako výhru program, který napíše skoro všechno, a šifru, která kolem napíše jen část kusů, tím trestalo. Zasazený text navíc měl slova čtyřikrát delší než rukopis (FAKTA I140). S opraveným skóre kontrola 21. 10. najde zasazenou šifru tohoto typu ve tvaru rukopisu, i když kolem napíše jen pětinu kusů a zbytek je výplň: je první ze 45 programů a vrátí 12 ze 16 písmen klíče. Přepočet rukopisu běží.

> ++ **Písmo jde s místem slova v řádku, a jde tak, jak je kolo rozložené (12. 10. 2026).** Kde v řádku slovo stojí, není náhoda. Slova s `e` a bez rodiny `a` stojí u začátku řádku, slova s rodinou `a` a bez `e` u konce (33 % na druhém slově, 52 % na předposledním), a uvnitř obou skupin je u začátku řádku `k` a u konce `t` (27 → 38 %, u všech tří rukou stejně). Nula, která slova v řádku přehází, to nedá nikdy; nula, která je nechá na místě, to dá vždycky. Je to místo v řádku, ne vliv slov před: na každém novém řádku to začne znovu ([čtvrtina po řádku](remotefox_analyza_kola_pokusy.md#jde-ctvrtina-kola-po-radku-dopredu), [`k` proti `t` po řádku](remotefox_analyza_kola_pokusy.md#jde-s-mistem-v-radku-i-pocet-e-a-smycka-vysokeho-znaku); FAKTA I95, I96).
>
> Na kole leží totéž: slova s `e` za čarou začátku, slova s `a` před ní, a v řadě i na prstenci 3 stojí `k` před `t`. Písař tedy jde při psaní řádku po pomůcce slovo za slovem od jejího začátku a s novým řádkem ji vrátí na začátek. Takovou pravidelnost z hlavy neudrží nikdo, drží ji otáčení kola. Tohle je důkaz, že se šifruje kolem: ne že by slova k sobě seděla, ale že se text po řádku chová tak, jak je kolo nakreslené.

## Kolo na skenu a v přepisu

![Kolo na f57v, sken](images/teorie/f57v_kolo_sken.jpg)

![Kolo na f57v, přepis do latinky](images/teorie/f57v_kolo_prepis.svg)

![Kolo na f57v, sken s latinkou nad každým slovem](images/teorie/f57v_kolo_sken_s_prepisem.jpg)

Tři obrázky téhož: sken, přepis do latinky, a sken s latinkou napsanou hned vně každého prstence, nad slovem, ke kterému patří, a u nápisů ve středu vedle nich (značky červeně, slova modře, čtyři znaky, které přepis vede jen pod číslem, fialově). Čtyři prstence kolem středu se čtyřmi postavami, čte se po směru hodinových ručiček. V tabulkách níž je číslo (169v, 170, 171, 172) vzácný znak, který v latinkovém přepisu nemá písmeno. Vlevo nahoře stojí vně kruhu jediné slovo, `dairal`.

## Kde čteme kolo jinak než přepis

[toggle] Podrobnosti: co jsme při čtení kontrolovali a kde se naše čtení liší od přepisu

> !! Kolo na téhle stránce je naše normalizovaná verze, ne běžný přepis. Prošli jsme ho s RemoteFox 7. 10. 2026 znak po znaku.

Co jsme při tom dělali:

- **Vizuální kontrola každého znaku proti skenu.** U každé položky všech čtyř prstenců a u nápisů ve středu jsme porovnali, co stojí v přepisu, s tím, co je na pergamenu, včetně polohy (kde přesně položka začíná a končí).
- **Dělení na slova a značky.** Kde přepis nechává mezeru nejistou, rozhodovala šířka mezery změřená na skenu a pravidla stavby slov, která jsme naměřili na textu rukopisu (co je platný začátek, jádro a koncovka, jestli slovo stojí i jinde).
- **Ojedinělé tvary bereme jako ujetou ruku.** Znak, který je v celém rukopisu jednou a stojí na místě, kde se jinak pravidelně opakuje jiný, čteme jako ten jiný.

Od běžného přepisu rukopisu (ZL) se proto obrázky a tabulky na téhle stránce liší na těchhle místech:

Čísla řádků jsou čísla bloků na obrázku pod tabulkou; každý blok je to místo vyříznuté ze skenu se sousedy, naše čtení pod ním, změněné místo červeně.

| č. | místo | přepis | naše čtení |
|---|---|---|---|
| 1 | vnější prstenec, začátek | `sal`, `y` | `saly`: stojí jako slovo ve sloupci listu f66r; psané rozestoupeně, mezery jsou na hraně ([mezery](remotefox_analyza_kola_pokusy.md#je-sloupec-slov-f66r-blizko-prave-kolu-f57v-a-zalezi-na-poradi-polozek-na-kole), I85) |
| 2 | vnější prstenec, začátek | `vs`, `ar` jako slova | značky: `vs` je stříška a háček, `ar` samo; za nimi `okees` |
| 3 | vnější prstenec | `dy`, `das` | `dydas`: mezi `dy` a `das` 0,75°, kolem 1,8° a 2,25° |
| 4 | vnější prstenec, konec | `s`, `aiin` | `saiin`: mezi `s` a `aiin` 0,15°, psané u sebe; totéž slovo stojí ve sloupci listu f66r |
| 5 | vnější prstenec, značka za `soefchees` a `l` (11,6° až 13,9°) | `g` | `m`: `g` a `m` jsou tentýž koncový tah, na obloučku a na čárce ([zápis](remotefox_abeceda.md#znak-b-je-nejspis-n-za-behem-e)); `m` je v řadě na osmém místě, `g` v ní není |
| 6 | třetí prstenec | `yf`, `vo` jako slova | značky: `yf` mezi `dkedar` a `aros`, `vo` mezi `deeodal` a `tchor`; `vo` je nejspíš `v` a smyčka znaku 169 v obráceném pořadí ([číslované znaky](#cislovane-znaky-na-listu-a-na-kole)) |
| 7 | třetí prstenec | `{ch'}` | `sh`: lavice a nad ní krátká čárka místo háčku ([srovnání](#znak-ktery-prepis-vede-jako-ch-je-sh)). `sh` je jeden znak, dva obloučky a smyčka nad nimi, tedy `ee` s háčkem (RemoteFox, 11. 10. 2026); se značkou `s y` nemá společného nic |
| 8 | střed | `ara?arar` | `aralarar` ([střed](#stred-ctyri-postavy-a-osm-napisu); na obrázku není) |
| 9 | řada, šestnácté místo první čtvrtiny | `I` | `e`, ujetá ruka: tentýž znak jako v ostatních třech čtvrtinách ([výřez](#sestnacty-znak-rady-ve-vsech-ctyrech-ctvrtinach)) |
| 10 | řada, šestnácté místo ve druhé až čtvrté čtvrtině; čtvrtý prstenec, první čtvrtina (7,7° až 12,35°, pod znakem 170); sloupec listu f66r, znak 22 | `c` | `e`: jeden oblouček, totéž co `e` v textu (RemoteFox, 11. 10. 2026 večer, po prohlídce deseti holých `c` v knize; [rámeček](remotefox_abeceda.md#vysoky-znak-v-lavici-jako-slozenina)). Na obrázku vedle nich z textu listu `oteedy` (dvě `e`), `opchedy` (lavice: dva obloučky spojené čárkou) a `cthdy` (vysoký znak mezi dvěma obloučky) |
| 11 | čtvrtý prstenec, druhá čtvrtina (111° až 115°) | `[a:?]` | `y`: oblouček otevřený dolů s ocáskem, bez smyčky, kterou má `a` v `ar` o dvě položky vedle ([výřez](remotefox_analyza_spojeni_dokumentu.md#geometrie-kola)) |
| 12 | řada, dvanácté místo ve všech čtvrtinách; čtvrtý prstenec, 104° až 108° | `r` | od 2. 11. 2026 na zkoušku `s` se zeleným otazníkem, `s?` (RemoteFox: „možná zkus že r? = s“, „asi bysme měli zkusit to nejjednodušší vysvětlení první“); do té doby `r?`: RemoteFox to za `r` ani `s` nemá, „něco jako orotovaná 2“ ([výřezy](remotefox_analyza_spojeni_dokumentu.md#geometrie-kola)). Dvanácté místo vedeme od dřívějška jako „dvojku“ proti „otazníku“ na čtvrtém, a týž tvar píše přepis ve sloupci na f49v jako `@192` ([sloupec f49v](#list-f49v-sloupec-pred-radky-a-v-nem-rada-peti), E22); ten znak (4× v rukopisu) podle RemoteFoxe nic nedokazuje, „někomu ujela ruka“ |
| 13 | třetí prstenec, 131° až 142° | `eeety` | `chety`: první dva obloučky spojuje čárka, je to lavice a za ní `e` (RemoteFox, 12. 10. 2026). Slovo `chety` kniha píše i jinde, mimo jiné na listu naproti (f66r, řádek 81) |
| 14 | čtvrtý prstenec, 160,6° až 172,4° | `dar` | `d` a `as` (RemoteFox, 2. 11. 2026: „počítejme že to dar -> d as“, „to d stojí dost před tím“): na skenu inkoust `d` končí na 163,8°, `a` začíná na 165,2° a je vybledlé |

![Každé místo, kde kolo čteme jinak než přepis, vyříznuté ze skenu se sousedy; pod pásem naše čtení, změněné místo červeně; u e vedle toho z textu listu f66r dvě e, lavice a vysoký znak v lavici](images/teorie/f57v_cteni_jinak.jpg)

Skript `scripts/figures/f57v_readings_figure.py`, výpis `data/results/2026-10-11_f57v_readings_figure/f57v_readings_figure_run.txt`.

Znak čtvrtého prstence čteme `y` a otazníky u pěti `r` kreslíme od 8. 10. 2026 pozdě večer; řada má tím sedmnáct různých znaků. Začátek vnějšího prstence čteme `saly` od 8. 10. 2026; do té doby `sa` a značky `l`, `y`. Měření citovaná na téhle stránce (spoj prstenců, dva příklady pravidla, směr čtení a další, I67 až I87) jsou spočítaná ještě se třemi položkami a přeměřená nejsou: odtud 1 643 začátků (53 × 31 položek) a 15 skupin značek, mezi nimi `l y`. Značku `g` vnějšího prstence čteme `m` od 9. 10. 2026 (RemoteFox: „není tam g, místo toho je m“); v citovaných měřeních a ve starších zápisech stojí táž dvojice značek ještě jako `l g`.

**Od 2. 11. 2026** čteme dvanácté místo řady a znak čtvrtého prstence za `ar` `o` zkusmo `s` (otazník zůstává; je to zkouška, ne jistota) a `dar` čtvrtého prstence jako `d` `as`. Čtvrtý prstenec má tím 36 položek místo 35 a pořád 17 různých značek (`s` tam už bylo); řada má 17 různých znaků i bez otazníku, s `r` na dvanáctém místě jich bylo 16. Běhy značek čtvrtého prstence jsou `ovlrm`, `efsylkxlr`, `osytlsdyd`, `xsl`. Na f66r se 2 řádky se znakem `s` dostaly z „mimo řadu“ na řadu. Obrázky a výpisy kola na téhle stránce jsou na novém čtení, kde není napsáno jinak; měření a závěry z dřívějška stojí na čtení své doby a přepočítané nejsou, kde se jich změna týká, je u nich poznámka „od 2. 11.“.

### Šestnáctý znak řady ve všech čtyřech čtvrtinách

Řada sedmnácti znaků stojí ve druhém prstenci čtyřikrát. Na šestnáctém místě má přepis v první čtvrtině `I`, v ostatních třech `c`. My čteme `e`: jeden oblouček, totéž co `e` v textu, ve všech čtyřech čtvrtinách. Důvod je v červeném rámečku v oddílu [Vysoký znak v lavici jako složenina](remotefox_abeceda.md#vysoky-znak-v-lavici-jako-slozenina) (RemoteFox, 11. 10. 2026 večer, po prohlídce deseti holých `c` v knize); stejně čteme `e` i znak čtvrtého prstence, který přepis čte `c`.

Zleva první až čtvrtá čtvrtina, každý znak otočený, aby stál rovně:

![Šestnáctý znak řady sedmnácti na f57v ve čtyřech čtvrtinách](images/teorie/f57v_sestnacty_znak.jpg)

| čtvrtina | přepis | co je na pergamenu |
|---|---|---|
| 1. | `I` | vodorovný praporek doprava nahoře a z jeho levého konce rovný šikmý tah dolů, bez zakončení |
| 2. | `c` | tentýž praporek, ale tah dolů se stáčí do obloučku a končí háčkem zpátky doprava |
| 3. | `c` | praporek nahoře, vlevo krátký svislý tah, dole krátká nožka doprava; hranaté, slabě psané |
| 4. | `c` | totéž co ve třetí |

Kostra je ve všech čtyřech stejná: tah doprava nahoře a z jeho levého konce tah dolů. První čtvrtina se liší jen tím, že znak nemá spodní zakončení. **Znak `I` stojí v celém rukopisu jen jednou, tady, a je to v řadě, která se jinak opakuje čtyřikrát stejně (až na deváté místo, kde se tvar postupně mění). Někomu ujela ruka: je to tentýž znak napsaný poprvé nedotaženě, ne jiný znak a ne zvláštní písmeno.** Ani tvar ve druhé čtvrtině není stejný jako ve třetí a čtvrté, takže ten znak písař neměl v ruce. Holé `c` přepisu, tedy `c` mimo lavici a složené znaky, píše kniha 179krát, skoro vždy slité s vysokým znakem, a RemoteFox ho na deseti náhodných místech čte šestkrát jako `e` psané odspodu a napojené na vysoký znak ([rámeček](remotefox_abeceda.md#vysoky-znak-v-lavici-jako-slozenina)): proto čteme `e`.

### Znak, který přepis vede jako `ch'`, je `sh`

Ve třetím prstenci stojí před slovem `kedar` osamocený znak, který přepis zapisuje `{ch'}`: „`ch` s čárkou navíc“, jeden neobvyklý znak. V celém rukopisu je takhle zapsaný jen tady. Čtu ho jako `sh` a tak je i v tabulce a na obrázcích.

![Zleva: znak z třetího prstence, samostatné sh z prvního prstence, slova shes, chedaiin a sher](images/teorie/f57v_sh_srovnani.jpg)

Zleva: ten znak, samostatné `sh` z prvního prstence, slovo `shes`, slovo `chedaiin` (začíná obyčejným `ch`), slovo `sher`. Stavba je stejná jako u `sh`: lavice a něco nad ní. Od obyčejného `ch` se liší jasně. Od `sh` jen provedením: místo plného háčku je nad lavicí krátká čárka, posunutá doprava, a lavice se nedotýká. Ta část prstence je celá psaná bledším inkoustem.

**Nikdo si nevymýšlí zvláštní znak, aby ho v celé knize napsal jednou. Ujela ruka, stejně jako u `I` v řadě.** Čtyři číslované znaky jsou jiný případ: každý stojí čtyřikrát a pokaždé na stejném místě řady, ty jsou schválně.

Vychází z toho jedna shoda: v obou textových prstencích pak stojí právě jedno osamocené `sh` jako značka. V prvním mezi slovy `rkedam` a `ofol`, ve třetím mezi `tchor` a `kedar`.

## Prstence 2 a 4: znaky

Druhý a čtvrtý prstenec (počítáno zvenku) jsou z jednotlivých znaků, ne ze slov. Druhý je jedna řada sedmnácti znaků napsaná čtyřikrát dokola. Čtvrtý, u středu, je jiný text: většinou jednotlivé znaky a ke konci pár slov.

### Druhý prstenec: řada sedmnácti

Řada stojí na kole čtyřikrát za sebou, tedy čtyři čtvrtiny po sedmnácti místech. Stačí ji napsat jednou:

| místo | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| znak | `o` | `l` | `d` | `r` | `v` | `x` | `k` | `m` | `f` / `p` | `169v` ![znak 169](images/teorie/znak_169.jpg) | `t` | `s?` | `170` ![znak 170](images/teorie/znak_170.jpg) | `171` ![znak 171](images/teorie/znak_171.jpg) | `y` | `e` | `172` ![znak 172](images/teorie/znak_172.jpg) |

Čísla 169, 170, 171 a 172 jsou znaky, pro které přepis nemá písmeno ([níž](#pet-znaku-ktere-jsou-v-celem-rukopisu-jen-tady)). Znak 169 stojí vždy těsně se znakem `v`.

> !! **Extrémně podezřelé: znak `v` se v textu knihy nepoužívá. Je to znak kola.**
>
> [toggle] Podrobnosti: kde všude v stojí a co mohlo být na f3r
>
> V celém přepisu stojí `v` patnáctkrát. Čtrnáctkrát na kole f57v, jednou jinde.
>
> | kde na kole | kolikrát |
> |---|---|
> | řada sedmnácti, páté místo | 4 |
> | těsně u znaku 169 (přepis `169v`) | 4 |
> | prstenec 1: `v` na začátku, `vs`, `v` před `r` | 3 |
> | prstenec 3: `vo`, `v` na konci | 2 |
> | prstenec 4 | 1 |
>
> Jediný výskyt mimo kolo je na listu [f3r](data/scans/f3r.jpg), řádek 9, ve slově `vor` (`sho vor sheoldam otchody ol`, herbář ruky 1):
>
> ![f3r, řádek 9; druhé slovo zleva čte přepis vor](images/teorie/f3r_vor.jpg)
>
> První znak toho slova je malá stříška s krátkým ramenem vlevo, tvarem `v` z kola podobná, jen užší. Je to jediný takový znak v běžném textu celé knihy: buď opravdu `v`, nebo nedotažený jiný znak. Z jednoho výskytu to rozhodnout nejde.
>
> **Co by tam mohlo stát místo `v`:** slova na `-or` s jedním znakem vpředu, vyříznutá ze stránek téže ruky ve stejném měřítku.
>
> ![Slovo vor z f3r vedle slov ror, lor a sor téže ruky](images/teorie/f3r_vor_kandidati.jpg)
>
> | slovo | kolikrát v podobě A | z toho hned po slově na `-o` | kolikrát by se po `-o` čekalo |
> |---|---|---|---|
> | `vor` | 1 | 1 | 0,1 |
> | `ror` | 1 | 1 | 0,1 |
> | `lor` | 4 | 0 | 0,2 |
> | `sor` | 20 | 0 | 1,2 |
>
> `vor` stojí po slově `sho`, tedy po slově na `-o`. Jediné `ror` v celé knize stojí ve stejném okolí: `shctheo ror sheol ol` (f90v1, řádek 6) proti `sho vor sheoldam otchody ol`.
>
> K číslovaným znakům 169 až 172, které jsou jen na kole a na listu naproti, tak patří pátý: obyčejně vypadající písmeno, které má v řadě vlastní místo, na kole slouží i jako značka před slovy, a kniha jím nepíše.

> ?? **RemoteFox, hypotéza:** Je znak `v` separátor? Takhle vypadá abeceda, když se rozdělí znaky, které jsou jen na kole a nikde jinde: dvakrát čtyři, dvakrát dva.
>
> | `o l d r` | `x k m f/p` | `t r` | `y e` |
> |---|---|---|---|
> | za nimi `v` | za nimi `169` | za nimi `170 171` | za nimi `172` |

Od 2. 11. 2026 se `r` ze skupiny `t r` v téhle hypotéze (dvanácté místo) čte zkusmo `s?`; hypotéza stojí, jak ji RemoteFox řekl.

> ?? **RemoteFox, hypotéza:** Je znak `v` vizuální zobáček, který ukazuje na slovo nad sebou? Možná když se s kruhy rotuje? K tomu: na začátku prstenců stojí `v` na konci třetího a na začátku prvního ([spoj prstenců 1 a 3](#spoj-prstencu-1-a-3)).

> ?? **RemoteFox, otázka: je to záměr?** Nevím, ale je to pozoruhodné. Od `o` stojí v řadě `l`, `r`, `k`, `t` o 1, 3, 6 a 10 míst dál, rozestupy mezi nimi rostou o jedničku (trojúhelníková čísla):
>
> | znak | `o` | `l` | `r` | `k` | `t` |
> |---|---|---|---|---|---|
> | místo v řadě | 1 | 2 | 4 | 7 | 11 |
> | od `o` | 0 | 1 | 3 | 6 | 10 |
> | rozestup | | 1 | 2 | 3 | 4 |
>
> Jsou to právě čtyři nejčastější znaky, které v textu stojí za `o` (`ol`, `or`, `ok`, `ot`). Všimli jsme si toho zpětně: solver pohybu kola mezi znaky se na rukopisu naučil posuny 1, 3, 6, 10 a ukázalo se, že je nese jen poloha těchto čtyř znaků od `o`. Rostoucí krok v rámci slova (poloha znaku od začátku slova 1, 3, 6, 10) text nemá, ačkoli stejný test zasazený rostoucí krok najde; dvojice znaků na pravé řadě nevyčnívají nad zamíchanými řadami. Je to tedy vlastnost kola, ne textu, a pravděpodobnost takové náhody se zpětně spočítat nedá. → `scripts/archive/analysis/row_shift_geometry.py`, `data/results/2026-10-22_row_shift_geometry/row_shift_geometry_run.txt`

**Čtyři opakování se liší na jediném místě:** na devátém je v první a druhé čtvrtině `f`, ve třetí a čtvrté `p`.

![Devátý znak řady sedmnácti na f57v ve čtyřech čtvrtinách](images/teorie/f57v_devaty_znak.jpg)

Zleva první až čtvrtá čtvrtina, znak otočený, aby stál rovně. V první a druhé má jednu smyčku vpravo, ve třetí a čtvrté přibude druhá vlevo.

> ++ **Potvrzeno:** Čtyři z pěti znaků, které se před řádek nepíšou nikdy, v řadě na kole nejsou: `q`, `ch`, `sh`, `n`. Pátý, `e`, v ní stojí na šestnáctém místě.
>
> Před první slovo řádku se v rukopisu navíc píše jen `y`, `d`, `t`, `s` a `p` (na začátku odstavce ještě `k` a `f`). Znaky `q`, `ch`, `sh`, `e` a `n` tam nestojí nikdy, a v řadě sedmnácti druhého prstence je z nich jen `e`. Přitom `ch`, `q` a `sh` patří k nejčastějším začátkům slov uvnitř řádku: abeceda na kole tedy není abeceda běžného textu, ale spíš zásoba znaků, kterými se začíná řádek.
>
> Meze: platí to pro řadu, tedy pro druhý prstenec. `sh` jako samostatný znak na kole stojí dvakrát, v prvním a ve třetím prstenci. A opačným směrem to neplatí: `o`, `l`, `r`, `m` a `e` v řadě jsou, a navíc před řádek se nepíšou.

**Co k tomu přidal pokus 27** (11. 10. 2026; celý účet je na [pracovní stránce](remotefox_analyza_spojeni_dokumentu.md#pokus-27-sedm-pravidelnosti-textu-hledanych-na-kole-a-ctyri-postupy-jak-pomucku-pouzit), hypotéza 3): **řada střídá znak, kterým se začíná, se znakem, kterým se končí.**

![Sedmnáct znaků jedné kopie řady vyříznutých ze skenu vedle sebe, pod každým číslo místa, čtení a čtyři čísla z textu knihy: kolik slov jím začíná, kolik jím končí, kolik prvních slov řádků a kolik prvních slov odstavců jím začíná](images/teorie/f57v_rada_zacina_konci.jpg)

- **Výjimka z rámečku výš má pravidlo.** `l`, `r` a `m`, které v řadě jsou a před řádek se nepíšou, stojí na sudých místech (2, 4 a 8) a jsou to znaky, kterými slova končí. Na lichých místech stojí znaky, kterými se začíná: `o`, `d`, `k`, `f` nebo `p`, `t`, `y`. Sedí 8 z 10 znaků řady, kterými kniha píše. Nesedí `y`, které stojí na lichém místě a slova většinou zavírá, a `e`, které stojí na sudém, šestnáctém místě a slovo jím kniha skoro nezačíná ani nekončí (0,4 % a 0,3 % slov).
- **Znaky pro začátek řádku a odstavce stojí souměrně kolem devátého místa:** `d` a `y` šest míst od něj (3. a 15. místo), `k` a `t` dvě (7. a 11.), `f` nebo `p` přímo na něm. Čím větší začátek, tím blíž středu: popisek a text v kruhu začíná nejčastěji `o` (1. místo), řádek `d` nebo `y`, odstavec `k`, `t`, `p` nebo `f`.
- **Čtvrtý prstenec střídá stejně, po skupinách:** mezi dvěma znaky, kterými se začíná, má vždy aspoň dva jiné.
- **Co nesedí:** `s`, čtvrtý nejčastější znak řádku, v řadě není. Sedm míst nese znaky, kterými kniha nepíše, a o těch nejde říct nic. Skupiny značek prstenců 1 a 3 střídání nedrží. Viděno až po prohlédnutí a stojí to na deseti znacích.
- **Přepočet druhými agenty:** čísla sedí. Oba sloupce znaků před řádky (f66r a f49v) berou z lichých míst 34 znaků z 37, kdežto čtvrtý prstenec bere z obou (10 z lichých, 8 ze sudých). Značky prstenců 1 a 3 jsou jako jednotlivé znaky taky hlavně z lichých míst (23 z 31). Proti: ruka 4 znakem z devátého místa odstavec nezačíná nikdy (0 z 29), a `q` se `s`, které v řadě nejsou, otvírají 27 % řádků.
- **K otázce, jestli je `v` oddělovač:** znaky, kterými kniha nepíše, stojí na místech 5, 6, 10, 12, 13, 14 a 17. Místa 5 a 13 (`v` a 170) leží právě mezi dvojicí pro řádek (`d`, `y`) a dvojicí pro odstavec (`k`, `t`).
- **Od 2. 11. 2026** je dvanácté místo zkusmo `s?`: `s` v řadě tedy je, na sudém místě, a kniha jím píše (slovo uvnitř řádku jím začíná 2,5 %, končí 3,2 %, první slovo řádku 12,2 %, první slovo odstavce 1,6 %; obrázek výš ta čísla už má). Body výš jsou spočítané na čtení do té doby (`s` mimo řadu, dvanácté místo bez písma), přepočítané nejsou.

Skript `scripts/figures/wheel_as_manual_figures.py`, výpis `data/results/2026-10-11_wheel_as_manual_figures/wheel_as_manual_figures_run.txt`.

### Čtvrtý prstenec: celý text

Po směru hodinových ručiček, od začátku prstence, rozdělený na stejné čtvrtiny jako řada nad ním. Jednotlivé znaky tučně, slova obyčejně. `s?` je znak, který přepis čte `r` a RemoteFox ne, od 2. 11. 2026 zkusmo `s` ([Kde čteme kolo jinak než přepis](#kde-cteme-kolo-jinak-nez-prepis)).

| čtvrtina | přepis po směru hodinových ručiček | položek | znaků i se slovy |
|---|---|---|---|
| 1. | **`v`** **`l`** **`r`** **`m`** `aiin` **`d`** **`170`** **`e`** **`f`** **`s`** **`y`** **`l`** | 12 | 14 |
| 2. | **`k`** **`x`** **`l`** **`r`** **`171`** `ar` **`o`** **`s?`** **`y`** **`t`** **`l`** | 11 | 12 |
| 3. | **`s`** **`d`** **`y`** **`d`** `as` `teodar` `otodal` | 7 | 18 |
| 4. | `sheky` `oteeody` **`x`** **`s`** **`l`** **`o`** | 6 | 15 |

Běh čárek `ii` se počítá jako jeden znak, číslovaný znak taky.

![Čtvrtý prstenec f57v narovnaný ze skenu, čtyři čtvrtiny pod sebou](images/teorie/f57v_prstenec4_ctvrtiny.jpg)

Tentýž prstenec narovnaný ze skenu, čtvrtina po čtvrtině pod sebou, se čtením pod každým pásem. Slovo `otodal` leží na hranici třetí a čtvrté čtvrtiny, takže je rozříznuté mezi dva pásy.

První polovina kruhu je skoro samý jednotlivý znak, ve třetí a čtvrté čtvrtině přechází do slov (`as`, `teodar`, `otodal`, `sheky`, `oteeody`). Sedmnáct znaků řady se v něm neopakuje ani v pořadí, ani po čtvrtinách.

### Jak leží proti sobě

Oba prstence narovnané ze skenu do pásů, čtvrtina po čtvrtině. Nahoře je druhý prstenec s čísly míst řady, pod ním čtvrtý. Co stojí na kole na stejném úhlu, stojí tady nad sebou; svislé čárky vedou z mezer mezi znaky řady. Pod každým pásem je jeho čtení (znaky červeně, slova modře, číslované znaky fialově). Čtvrtý prstenec je blíž středu, a proto na obrázku roztažený víc než druhý. Sousední pásy se na krajích kousek překrývají.

**První čtvrtina**

![Prstence 2 a 4 narovnané, první čtvrtina](images/teorie/f57v_pasy_1.jpg)

**Druhá čtvrtina**

![Prstence 2 a 4 narovnané, druhá čtvrtina](images/teorie/f57v_pasy_2.jpg)

**Třetí čtvrtina**

![Prstence 2 a 4 narovnané, třetí čtvrtina](images/teorie/f57v_pasy_3.jpg)

**Čtvrtá čtvrtina**

![Prstence 2 a 4 narovnané, čtvrtá čtvrtina](images/teorie/f57v_pasy_4.jpg)

Co je na pásech vidět: znaky čtvrtého prstence nestojí pod znaky řady pravidelně. Někde je znak přímo pod znakem, jinde pod mezerou, a slova zabírají šířku dvou až čtyř míst řady (`aiin` pod místy 7 a 8, `teodar` pod 10 až 12, `oteeody` pod 9 až 11). Jeden znak čtvrtého prstence tedy neodpovídá jednomu místu řady.

## Prstence 1 a 3: rewrite rules

> ?? **RemoteFox, hypotéza:** První a třetí prstenec jsou jedna a tatáž věc. Nejsou součást šifrování, je to sada rewrite rules, která se nevešla do jednoho prstence, tak přidali další. Možná mají i geometrické uplatnění, možná ne. A to jediné nenápadné slovo mimo kruh, `dairal`, je začátek.

Plný přepis obou prstenců, rozdělený na stejné čtvrtiny jako řada znaků. Jednotlivé znaky (značky) jsou tučně, slova obyčejně. Tučně jsou i `vs` a `ar` na začátku prvního prstence a `yf` a `vo` ve třetím: čtu je jako značky, ne jako slova. `saly`, `dydas` a `saiin` v prvním prstenci čtu každé jako jedno slovo; přepis je dělí nejistou mezerou (`sal,y`, `dy,das` a `s,aiin`). Na skenu je mezi `dy` a `das` 0,75°, kdežto kolem nich 1,8° a 2,25°; mezi `s` a `aiin` jen 0,15°, tedy jsou psané u sebe. `saly` na začátku prstence je psané rozepsaně: mezi `sa` a `l` je 0,85° a mezi `l` a `y` 1,05° (16,7 a 20,6 bodu skenu), kolem slova 1,55° a 2,5°; těsně u sebe jsou jen `s` a `a` (7 bodů). Do 8. 10. jsem to místo proto četla jako `sa` a dvě značky `l` a `y`. Jako jedno slovo ho čteme, protože `saly` stojí jako slovo ve sloupci slov na f66r, na druhé půlce téhož archu ([list naproti](#co-na-nem-stoji)); `saiin` tam stojí taky. Značku za `soefchees` a `l` píše přepis `g`; čteme ji `m` (RemoteFox, 9. 10. 2026: na kole žádné `g` není). `g` a `m` jsou tentýž koncový tah, jednou na obloučku a jednou na čárce ([zápis](remotefox_abeceda.md#znak-b-je-nejspis-n-za-behem-e)), a `m` stojí v řadě sedmnácti na osmém místě, kdežto `g` v ní není.

> ?? **RemoteFox, hypotéza:** První čtvrtina třetího prstence zní
>
> `daiin otey ofchey shes` **`o d`** `okeeod` **`l o`** `lkeeol`
>
> Čtu to jako zápis pravidla: nejdřív pár slov, která říkají, co se má dělat, a pak dva příklady, každý jako dvojice značek a slovo, které z nich vznikne. Něco jako „…rewrite rules pro `o d` `okeeod` ↔ `l o` `lkeeol`“.
>
> Obě slova mají stejný střed a liší se jen krajem, a ten kraj je právě z písmen značek před slovem:
>
> | značky | slovo | rozklad |
> |---|---|---|
> | `o d` | `okeeod` | `o` + `kee` + `od` |
> | `l o` | `lkeeol` | `l` + `kee` + `ol` |
>
> Proč mi na tom záleží: samotné kolo nedává statistiky, které by odpovídaly tomu, co dělá text rukopisu ([první](docs/pozorovani/lamac_kola_2.md) a [druhý lamač kola](docs/pozorovani/lamac_kola_3.md)). Co by to spravilo? Malá sada rewrite rules, která se na výstup kola použije potom. A tady stojí dvojice písmen s vysvětlujícím textem kolem, přesně tam, kde by návod k pomůcce taková pravidla měl. **Je extrémně podezřelé, že tohle je ono.**
>
> Změřeno 8. 10.: [dva příklady pravidla](#dva-priklady-pravidla). Příklady jsou na kole jediné a v knize mají dvojčata, když se `k` a `t` berou jako jeden znak; jinde na kole pravidlo neplatí.

### Začátek, vně kruhu

`dairal`

Jediné slovo vně kruhu. V celé knize stojí pětkrát: tady a čtyřikrát v textu jiných listů. Odstavec ani stránku nikde neotvírá; dvakrát stojí první v řádku a vypadá jako `airal` se znakem navíc ze začátku řádku. Všechna místa s odkazy na skeny: [Kde stojí `dairal`](#kde-stoji-dairal).

### Prstenec 1 (vnější)

| čtvrtina | přepis po směru hodinových ručiček |
|---|---|
| 1. | **`v`** `saly` `soeos` **`vs`** **`ar`** `okees` **`o`** **`d`** `soefchees` **`l`** **`m`** `sos` `okey` `defo` **`f`** **`o`** |
| 2. | `rkedam` **`sh`** `ofol` `sar` `ddal` `yty` **`s`** **`y`** `daiir` `otey` `dshdy` |
| 3. | `dkals` `oty` `pchchy` **`a`** **`r`** `opaiin` `dal` `karody` **`v`** **`r`** `okeey` `daram` |
| 4. | `qokar` `okal` `okal` **`d`** **`o`** **`l`** `shkeal` `dydas` **`o`** **`k`** `sher` `saiin` |

### Prstenec 3

| čtvrtina | přepis po směru hodinových ručiček |
|---|---|
| 1. | `daiin` `otey` `ofchey` `shes` **`o`** **`d`** `okeeod` **`l`** **`o`** `lkeeol` |
| 2. | `dkedar` **`yf`** `aros` **`s`** **`y`** `chedaiin` **`k`** `chety` |
| 3. | **`x`** `deeodal` **`vo`** `tchor` **`sh`** `kedar` |
| 4. | `dal` **`172`** `daiin` `aiin` `otal` `daro` **`v`** |

### Co k tomu říká měření

Bez výkladu: `dairal` stojí na 317°, přímo nad prvními položkami prvního prstence, a tři vnitřní prstence mají na témže místě (299° až 309°) největší mezeru, tedy svůj začátek. Skupiny značek stojí před slovem vždy po dvou nebo třech (`o d`, `l m`, `f o`, `s y`, `a r`, `v r`, `d o l`, `o k` v prvním prstenci; `o d`, `l o`, `s y` ve třetím; [zápis](remotefox_analyza_kola_pokusy.md#jsou-dvojice-znacek-zamena-a-jsou-to-znaky-ze-zacatku-slov)), a dvakrát je za nimi slovo, které jimi začíná a končí: `o d okeeod`, `l o lkeeol`. Dvojice `o d` a `s y` stojí v obou prstencích. Jestli jsou prstence 1 a 3 jeden text psaný za sebou, změřeno není.

### Hypotéza: prstence ukazují rámy kolem jednoho jádra, a dvojice značek je rám napsaný zvlášť

> ?? **Hypotéza (11. 10. 2026 večer, čtení vedle sebe s RemoteFox; neměřená).** Slova na prstencích 1 a 3 nejsou slova, která by se měla hledat v knize. Jsou to ukázky jednoho jádra (vysoký znak a za ním běh `e`) v různých rámech: `o…od`, `l…ol`, `d…dar`, `r…dam`, `s…s`. Dvojice značek před slovem je ten rám napsaný zvlášť: první značka je, čím slovo začne, obě značky dohromady jsou, čím skončí. A rámy nejsou libovolné: jsou to první místa řady sedmnácti, `o l d r` vpředu a `d l r m` vzadu. Řada by pak nebyla abeceda, ale zásoba rámů.

Tohle je napsané pro tebe od začátku, protože to vzniklo v chatu nad dvěma řádky a z chatu to nejde číst. Stojí to na třech čteních z dnešního dne, všechna jsou tvoje: lavice `ch` jsou dva obloučky spojené čárkou, tedy `ee` ([rámeček](remotefox_abeceda.md#vysoky-znak-v-lavici-jako-slozenina)); `sh` je jeden znak, dva obloučky a smyčka nad nimi, tedy `ee` s háčkem, a se značkou `s y` nemá společného nic; a znak, který přepis na kole čte `c`, je `e` ([řádek 10 tabulky čtení](#kde-cteme-kolo-jinak-nez-prepis)). Když se tak přepíšou slova obou prstenců, je vidět, co v nich je.

#### Dva úseky vedle sebe

Začátek třetího prstence hned za čárou (od `(sh)es` po `t(ch)or`) a vrch prvního prstence (od `okees` po `ofol`), položky za sebou tak, jak jdou po směru hodin. Lavice je v závorkách, aby bylo vidět, že je to jeden znak; dvojice značek jsou v zpětných apostrofech. Třetí řádek je třetí prstenec v `e`-zápisu: `(ch)` jako `ee`, `(sh)` jako `ee`, mezery dělí rám, jádro a rám.

| krok | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1. prstenec | okees | `o d` | soef(ch)ees | `l m` | sos okey | defo | `f o` | rkedam | `(sh)` | ofol | | | | | | |
| 3. prstenec | (sh)es | `o d` | okeeod | `l o` | lkeeol | dkedar | `yf` | aros | `s y` | (ch)edaiin | `k` | (ch)ety | `x` | deeodal | `vo` | t(ch)or |
| 3. prstenec jako `e` | eee s | `o d` | o kee od | `l o` | l kee ol | d ke dar | `yf` | aros | `s y` | eee d aiin | `k` | eee t y | `x` | d eeo dal | `vo` | t ee or |

![Třetí prstenec od (sh)es po t(ch)or ve dvou pásech ze skenu; pod každou položkou čtení a pod ním e-zápis, rám červeně, jádro modře, značky na šedém](images/teorie/f57v_ramy_prstenec3.jpg)

#### Co je na třetím prstenci: jedno jádro, čtyři rámy

Čtyři slova za sebou mají uprostřed totéž, `k` a běh `e`, a liší se jen tím, co je kolem:

| slovo | kde | rám vpředu | jádro | rám vzadu | dvojice značek před slovem | píše to kniha? |
|---|---|---|---|---|---|---|
| `okeeod` | 3. prstenec, krok 3 | `o` | `k ee` | `od` | `o d` | jen tady; `okeod` 3krát, `oteeod` 2krát |
| `lkeeol` | 3. prstenec, krok 5 | `l` | `k ee` | `ol` | `l o` | 2krát (f107r.35, f111r.8) |
| `dkedar` | 3. prstenec, krok 6 | `d` | `k e` | `dar` | žádná, stojí hned za `lkeeol` | jen tady |
| `rkedam` | 1. prstenec, krok 8, nad `dkedar` | `r` | `k e` | `dam` | `f o` | jen tady |

- **Rám vpředu jde po řadě:** `o`, `l`, `d`, `r` jsou první čtyři místa řady sedmnácti, v jejím pořadí, a začátek druhé kopie řady leží právě mezi těmi slovy ([pokus 27, hypotéza 5](remotefox_analyza_spojeni_dokumentu.md#pokus-27-sedm-pravidelnosti-textu-hledanych-na-kole-a-ctyri-postupy-jak-pomucku-pouzit)).
- **Rám vzadu končí na `d`, `l`, `r`, `m`:** to jsou místa 3, 2, 4 a 8 řady, tedy ty znaky řady, kterými kniha slova zavírá (sudá místa z hypotézy 3 pokusu 27, a `d`). Prvních osm míst řady je tím celé rozebrané na rámy: vpředu `o l d r`, vzadu `l d r m`. Místa 5 až 7 (`v`, `x`, `k`) jsou jádro a znaky, kterými kniha nepíše.
- **Dvojice značek je rám napsaný zvlášť.** U `o d` `okeeod`: první značka `o` je začátek, obě značky `od` jsou konec. U `l o` `lkeeol`: první značka `l` je začátek, obě značky `ol` jsou konec, jen obráceně. To je to, co stojí v [poznámce k hypotézám 3 a 4](#poznamka-k-hypotezam-3-a-4-jeden-priklad-sedi-popredu-druhy-pozpatku) jako nesrovnalost; v tomhle čtení je to totéž pravidlo, pořadí značek v konci je volné. U `dkedar` a `rkedam` dvojice nestojí a rám je jen slovo samo; před `rkedam` stojí `f o`, a `o` je v něm uvnitř, ne na kraji.
- **Co se mezi kroky mění, je počet `e`, ne jádro:** `k ee`, `k ee`, `k e`, `k e`; dál `eee t`, `d eeo`, `t ee`. Pokus 27 to počítal jako řadu 3 3 2 2 1 0 ([hypotéza 6](remotefox_analyza_spojeni_dokumentu.md#pokus-27-sedm-pravidelnosti-textu-hledanych-na-kole-a-ctyri-postupy-jak-pomucku-pouzit)); v `e`-zápisu je to vidět bez počítání.

#### Co je na prvním prstenci: totéž jádro v rámu `s`, souměrně kolem `o d`

![První prstenec od soeos po sos ze skenu; svorky nad pásem spojují, co stojí souměrně kolem dvojice o d](images/teorie/f57v_ramy_prstenec1.jpg)

Vrch prvního prstence je zrcadlo kolem `o d`: zvenku dovnitř `soeos` a `sos` (dvě slova psaná stejně z obou konců), `vs ar` a `l m` (dvě dvojice značek), `okees` a `soef(ch)ees` (dvě slova na `-ees`), uprostřed `o d`. Pokus 14 tu souměrnost viděl („šablona souměrná kolem 169“); nové je, co je uvnitř slov. V `e`-zápisu je `soef(ch)ees` `s o e f eeee s`: zase vysoký znak a běh `e`, jen s `f` místo `k`, a obalené `s` z obou stran. `okees` je `o kee s`: jádro `k ee` jako na třetím prstenci, rám `o…s`. Rám `s…s` mají i `soeos` a `sos`. První prstenec tedy ukazuje totéž jádro v rámu `s`, třetí v rámech `o…od`, `l…ol`.

| slovo | rám vpředu | jádro | rám vzadu | píše to kniha? |
|---|---|---|---|---|
| `soeos` | `s` | `o e o` | `s` | jen tady |
| `okees` | `o` | `k ee` | `s` | 18krát |
| `soef(ch)ees` | `s` | `o e f eeee` | `s` | jen tady |
| `sos` | `s` | `o` | `s` | 4krát |

#### Co z toho plyne, kdyby to platilo

- **Prstence 1 a 3 nejsou tabulka slov, jsou tabulka rámů.** Slovo z knihy se na nich hledat nemá; hledat se má rám, a slovo je jen ukázka, jak rám vypadá na jádru.
- **Dvojice značek je substituční pár, jak ho čteš ty:** dvě strany, a obě jsou na kole. Jedna strana je rám (dvojice), druhá je slovo s tím rámem. Co z toho je v knize a co ne, je pak otázka na rámy, ne na slova: `o…od` a `l…ol` kniha píše (tabulka dvojčat v [dvou příkladech pravidla](#dva-priklady-pravidla)), `s…s` a `r…dam` skoro ne.
- **Řada sedmnácti je zásoba rámů,** aspoň v první polovině. Tomu by odpovídalo, že se kolo točí „o kousek od začátku“: 83 % značek u slov je z prvních sedmi míst (I31).

#### Co nesedí

- `aros`, `defo`, `ofol`, `okey`, `sos` jsou krátká slova bez vysokého znaku; `aros`, `defo` a `ofol` kniha nepíše a rám v nich nevidím.
- `(ch)edaiin` a `deeodal` mají uprostřed `d`, ne vysoký znak; `(ch)ety` má vysoký znak až za lavicí a `e`, ne před nimi.
- Rámy prvního a třetího prstence jsou různé (`s…s` proti `o…od`), a proč, nevím.
- Viděno po prohlédnutí, na 16 a 10 položkách; proti náhodě nic z toho změřené není. Že po `o d` stojí v obou prstencích slovo, které kniha nemá, je spočítané ([kde na kole stojí to, co kniha nepíše](#substitucni-pravidla-jako-inverze-co-bylo-nahrazeno-v-textu-neni)), ale je to slabé (3,5 % po opravě na počet pohledů).

#### Co by rozhodlo, a jde to spočítat levně

1. **Jádro pod rámy v knize.** Vzít všechna slova knihy s jádrem „vysoký znak a běh `e`“ a spočítat, pod kterými rámy stojí: `o…od`, `l…ol`, `d…ar`, `r…am`, `s…s` proti běžným `qo…y`, `o…dy`. Když rámy z kola nesou totéž jádro, které kniha jinak píše pod `qo…y`, je to ukázka záměny rámu. Část je hotová: `o…od` a `l…ol` sdílejí v knize středy po sloučení `k` a `t` (I68).
2. **Rám jako pár.** Stojí v knize slova se stejným jádrem a různým rámem blízko sebe (`okeey lkeey` sedmkrát, pokus 27)? Spočítat pro všechny dvojice rámů z kola, proti rozdání.
3. **Řada jako zásoba rámů.** Kolik slov knihy má rám vpředu i vzadu z prvních osmi míst řady, proti slovům s rámem odjinud.

Skript obrázků `scripts/figures/f57v_frames_figure.py`, výpis `data/results/2026-10-11_f57v_frames_figure/f57v_frames_figure_run.txt`.

### Spoj prstenců 1 a 3

Ověření [hypotézy 1](#hypotezy-k-overeni), že prstence 1 a 3 jsou jeden text čtený od třetího, protože se do něj nevešel.

> ?? **RemoteFox, hypotéza:** To `v` je, že to skočilo seshora, nebo naopak, a spojuje to `saiin` a `daiin`.

![Začátek prstenců f57v narovnaný a zvětšený: v prvním prstenci saiin, čára, v; ve třetím v, čára, daiin](images/teorie/f57v_zacatek_cary.jpg)

V prvním prstenci stojí `saiin`, čára, `v`. Ve třetím `v`, čára, `daiin`. Třetí prstenec tedy končí znakem, kterým první začíná, a první končí slovem skoro stejným, jakým třetí začíná. Ze 1 643 způsobů, jak by oba prstence mohly začínat, to vyjde při jediném (cokoli podobného na obou spojích při třech). A `v` stojí u začátku i ve čtvrtém prstenci.

**Smyčka vypsaná za sebou** (značky tučně, jako v tabulkách výš):

| krok | co se čte |
|---|---|
| třetí prstenec, od čáry dokola | `daiin` `otey` `ofchey` `shes` **`o`** **`d`** `okeeod` **`l`** **`o`** `lkeeol` `dkedar` **`yf`** `aros` **`s`** **`y`** `chedaiin` **`k`** `chety` **`x`** `deeodal` **`vo`** `tchor` **`sh`** `kedar` `dal` **`172`** `daiin` `aiin` `otal` `daro` |
| skok ven | **`v`** na konci třetího prstence, **`v`** na začátku prvního |
| první prstenec, od čáry dokola | `saly` `soeos` **`vs`** **`ar`** `okees` **`o`** **`d`** `soefchees` **`l`** **`m`** `sos` `okey` `defo` **`f`** **`o`** `rkedam` **`sh`** `ofol` `sar` `ddal` `yty` **`s`** **`y`** `daiir` `otey` `dshdy` `dkals` `oty` `pchchy` **`a`** **`r`** `opaiin` `dal` `karody` **`v`** **`r`** `okeey` `daram` `qokar` `okal` `okal` **`d`** **`o`** **`l`** `shkeal` `dydas` **`o`** **`k`** `sher` `saiin` |
| návrat dovnitř | `saiin` na konci prvního prstence, `daiin` na začátku třetího |

Je to kruh, takže se do něj dá vstoupit i prvním prstencem: pak je `saiin`, `daiin` skok dovnitř a `v`, `v` návrat ven. `dairal` vně kruhu stojí u začátku prvního prstence, hned nad jeho `v`. Třetí prstenec má 31 položek, první 51; dohromady 82.

![Kolo na f57v: co mají prstence 1 a 3 společného, spojeno čarou; fialově saiin a daiin, oranžově v a v, žlutě volné místo na konci třetího prstence](images/teorie/f57v_kolo_prstence_1_3.jpg)

- **Prstence jsou svázané do smyčky:** z konce třetího přes `v` a `v` do prvního, z konce prvního přes `saiin` a `daiin` zpátky do třetího. Na obrázku je to kříž vlevo nahoře.
- **Směr skoku z toho neplyne.** Každé `v` ale stojí těsně u textu na své straně čáry, tedy na konci třetího prstence a na začátku prvního; to mluví spíš pro „ze třetího do prvního“.
- **Že se text do třetího prstence nevešel, nesedí.** Končí volným místem (žlutě), dvakrát větším než kterákoli jiná mezera v něm, a písmo se ke konci nezužuje. V prvním prstenci se písmo ke konci dokonce rozšiřuje o 30 %, kdežto řadu sedmnácti, která se vejít musela čtyřikrát, písař stahuje.
- **Rovnoběžné opisy téže věci to nejsou.** Na jednom paprsku stojí z toho, co prstence sdílejí, jen `s y` a skoro `o d` (krátké spojnice); to dá i náhoda.

Jeden list a dvojice, kterých jsem si všimla dřív, než jsem je počítala. Čísla a meze: [zápis](remotefox_analyza_kola_pokusy.md#jsou-prstence-1-a-3-jeden-text-ktery-se-cte-od-tretiho), I67.

### Dva příklady pravidla

Ověření [hypotézy 4](#hypotezy-k-overeni): jsou `o d` `okeeod` a `l o` `lkeeol` dva příklady pravidla, a platí to pravidlo i jinde?

![Dvojice značek prvního a třetího prstence f57v se slovem za nimi, výřezy ze skenu](images/znacky/f57v_dvojice_tvary.jpg)

- **Slovo oblečené do svých značek mají jen ty dvě skupiny.** Z 15 skupin o dvou a více značkách začíná slovo za nimi první značkou a končí oběma jen u `o d` a `l o`. Když se tatáž slova rozdají mezi skupiny znovu, vyjdou dva takové případy jednou ze dvou set.
- **U ostatních třinácti skupin nesedí nic,** ani začátek slova.
- **V knize mají obě slova dvojčata.** Tytéž středy tam nosí oba kraje, `o…od` i `l…ol` (počty v odstavcích, `k` a `t` brané jako jeden znak):

| střed | `o` + střed + `od` | `l` + střed + `ol` |
|---|---|---|
| `k` | `okod` 4 | `lkol` 3 |
| `ke` | `okeod` 3 | `lkeol` 5 |
| `kee` | `okeeod` 2 (psáno `oteeod`) | `lkeeol` 2 |
| `kche` | `okcheod` 1 | `lkcheol` 1 |
| `kal` | `okalod` 1 | `lkalol` 1 |
| `p` | `opod` 1 | `lpol` 1 |

- **Dvojice z kola je tedy kus rodiny slov, kterou kniha má.** Tolik společných středů má jen každá padesátá dvojice podobných krajů.
- **Obecné pravidlo písma to není.** Slov, která začínají znakem ze svého konce, je v knize o něco míň, než dá náhoda, a dva volné znaky před slovem v běžném textu to slovo neoblékají.

Meze: `k` a `t` jsem sloučila až poté, co jsem viděla `oteeod` vedle `lkeeol`, a v podobách textu, které slova řežou, dvojče není. Čísla: [zápis](remotefox_analyza_kola_pokusy.md#je-prvni-ctvrtina-tretiho-prstence-zapis-prepisovaciho-pravidla-se-dvema-priklady), I68.

**Co k tomu přidal pokus 27** (11. 10. 2026; [pracovní stránka](remotefox_analyza_spojeni_dokumentu.md#pokus-27-sedm-pravidelnosti-textu-hledanych-na-kole-a-ctyri-postupy-jak-pomucku-pouzit), hypotéza 5): **příklady nejsou dva, jsou čtyři, a jdou po řadě.**

![Výřez kola od 355° do 66°: první prstenec se slovem rkedam, pod ním řada s koncem první kopie a začátkem druhé (o l d r) a třetí prstenec se značkami o d, slovem okeeod, značkami l o a slovy lkeeol a dkedar](images/teorie/f57v_o_l_d_r.jpg)

- **Hned za `lkeeol` stojí ve třetím prstenci `dkedar` a nad ním v prvním `rkedam`.** Zase `ke` uprostřed, a před ním `d` a `r`. První znaky těch čtyř slov jsou `o`, `l`, `d`, `r`: první čtyři místa řady v jejím pořadí. Začátek druhé kopie řady stojí právě mezi nimi.
- **Proti náhodě:** slova obou prstenců rozdaná znovu dají tři sousední slova, která před vysokým znakem nesou sousední místa řady, 249krát z 20 000, a i se čtvrtým nad posledním 9krát z 20 000.
- **`l`, `d` a `r` jsou znaky, kterými text nejraději začíná slovo po `-o`** (`r` 5,6krát, `l` 3,9krát a `d` 3,4krát častěji než jinde). `rkedam` a `lkeeol` jsou jediná dvě slova kola, která začínají na `r` nebo `l`, a obě stojí hned za značkou `o`.
- **Přepočet druhým agentem: první krok žije i v textu.** Totéž slovo pod `o` a hned za ním pod `l` stojí v knize sedmkrát: `okeey lkeey` (f79v.37 a f108r.37), `oky lky` (f81v.11), `oteey lteey` (f107r.6), `okedy lkedy` (f108r.9), `okeedy lkeedy` (f111r.43 a f114r.30); se slovy řádku v novém pořadí by to bylo 2,9krát. Kroky na `d` a `r` text nedělá; kniha má jen po jednom tvaru o místo vedle (`lkedar` na f111r.43, `dkedam` na f108r.21).
- **Co nesedí:** text sám `d` ani `r` před vysoký znak nedává (ruka 1 `d` 9krát a `r` ani jednou z 3 677 slov). Konce slov (`od`, `ol`, `dar`, `dam`) nemají pravidlo, které by šlo říct; `o d` a `l o` říkají první dva, `f o` před `rkedam` neříká nic. Čtvrté slovo bylo vidět až po prohlédnutí.

### Poznámka k hypotézám 3 a 4: jeden příklad sedí popředu, druhý pozpátku

Obě dvojice značek ve třetím prstenci jsou z posledních dvou znaků slova, které za nimi stojí. Jenže každá v jiném směru:

| značky | slovo | poslední dva znaky slova | jak značky sedí |
|---|---|---|---|
| `o d` | `okeeod` | `od` | v pořadí, jak stojí |
| `l o` | `lkeeol` | `ol` | obráceně |

Kdyby se prstenec četl celý zprava doleva, otočily by se obě dvojice a nesrovnalost by zůstala, jen by se prohodila. Směr čtení ji tedy sám nevysvětlí.

Co s tím jde udělat, zatím bez měření:

- **Značky nejsou konec slova, ale jeho kraje.** První značka je první znak slova (`o` v `okeeod`, `l` v `lkeeol`), druhá je znak z konce. Pak sedí první značka u obou stejně a liší se jen to, který znak konce druhá značka bere: poslední (`d`), nebo předposlední (`o`).
- **Jsou to dvě různá pravidla,** ne dva příklady jednoho.
- **Je to náhoda dvou míst.** Dvě slova na rozhodnutí nestačí; proto je u čtvrté hypotézy test přes všechny skupiny značek v obou prstencích ([výš](#dva-priklady-pravidla)).

### Značky a slovo jako příklad pravidla

> ?? **RemoteFox, 10. 10. 2026:** „To kolo, jeho struktura a nastavení musí být přímo vidět v té statistice, ne? To, jak poslední znak ovlivňuje další slovo, by doslova mělo jít vidět jako tabulka.“ A ke skupinám značek: „Možná je něco z toho před? Možná naopak? Možná je pár výčet znaků, co ve skutečnosti říkají, že se s nima nic nedělá? Co když už to tam je, jen to neumíme přečíst.“

![Tabulka švu: řádek je poslední znak slova, sloupec začátek, první znak a koncovka slova za ním; červeně častěji, modře řidčeji než jinde](images/teorie/sev_jako_tabulka.png)

Tabulka z textu. Řádek je poslední znak slova, sloupec věc slova za ním, číslo říká, kolikrát častěji než jinde tam stojí. O začátku dalšího slova říká konec hodně, o jeho koncovce skoro nic.

**Skupina značek a slovo za ní je příklad téhle tabulky.** Poslední značka skupiny se čte jako konec toho, co už je napsané, a slovo za ní má ten začátek, jaký text po takovém konci dává nejčastěji:

| na kole | pravidlo z tabulky | v textu |
|---|---|---|
| `a r` `opaiin`, `v r` `okeey`, `vs ar` `okees` | po `-r` před `k` a `p` se dává `o` | 58 a 59 % |
| `s y` `daiir` | po `-y` před `a` se dává `d` | 72 %, u ruky 1 85 % |
| `s y` `chedaiin` | po `-y` před `ch` nic | 93 % |
| `l o` `lkeeol`, `f o` `rkedam` | po `-o` před `l` a `r` nic | 87 a 85 % |
| `d o l` `shkeal`, `o k` `sher` | po `-l` a `-k` před `ch` nic | 95 a 98 % |
| `vo` `tchor` | po `-o` před `k` nic | 58 % |

- **Sedí 12 skupin ze 14,** u ruky 1, která kolo psala, 11 ze 13 (skupiny, pro které má text aspoň pět dvojic). Nesedí `o d` `okeeod` (text dává po `-d` před `k` radši `qo`, 44 % proti 30 %) a `sh` `kedar`.
- **Pravidlo platí po značce, ne po slově.** V prvním prstenci má slovo po značce správný začátek 8krát z 8, slovo po slově 8krát z 19. První prstenec tedy není souvislý text; značka je místo, kde se říká „po tomhle konci“. Ve třetím prstenci je rozdíl menší (po značce 4 ze 6, po slově 6 z 9).
- **Ne o krok dřív a ne pozpátku.** Konec vzatý z položky o dvě zpátky sedí v prvním prstenci 5krát z 12, z položky za slovem (čtení proti směru hodin) jednou ze 6.
- **Znak před řádkem na f66r takhle nefunguje:** první slovo řádku má začátek podle znaku před sebou jen u 8 řádků z 21.

Ostatní čtení skupiny, která jsme zkusili:

| čtení | sedí |
|---|---|
| první značka je konec, místo poslední | 4 z 9 |
| značky patří ke slovu před sebou (jsou jeho rám, nebo to, co po něm následuje) | 0 z 12 a 1 z 5 |
| značky nejsou nic a rozhoduje konec slova před skupinou | 12 z 18; takhle sedí i `shes` `o d` `okeeod` (po `-s` před `k` je `o`) |
| značky jsou rám slova za sebou (začíná první, končí poslední) | jen `o d` `okeeod` |
| značky jsou výčet znaků, po kterých se nic nepřidává | ne: po znacích značek stojí slovo bez začátku asi tak často jako po jiných |

**Dvojice sama je dvojice ze švu, jen pořadí na kole není vždy pořadí ve švu.** Šest dvojic se v textu potkává přes mezeru dvakrát až třikrát častěji než náhodou; tři tak, jak stojí, tři obráceně. V každé je jeden znak z `o`, `y`, `a` a jeden z ostatních.

| dvojice na kole | v textu přes mezeru |
|---|---|
| `o d` | `-o` a za ním `d-`: 2,4krát |
| `s y` | `-s` a za ním `y-`: 1,9krát |
| `o k` | `-o` a za ním `k-`: 2,0krát |
| `l o` | obráceně, `-o` a za ním `l-`: 3,0krát |
| `a r` | obráceně, `-r` a za ním `a-`: 3,1krát |
| `f o` | obráceně, `-o` a za ním `p-`: 2,0krát |

**Od statistiky ke kolu.** 35 nejsilnějších pravidel textu (aspoň sto dvojic, jeden začátek aspoň v 55 % z nich) jsem hledala na prstencích 1, 3 a 4. 14 z nich tam místo má, dohromady 27 míst, a 22 z těch míst nese začátek pravidla:

- po `-y` před `a` je `d`: `y` `daiir`, `okeey` `daram`, `y` `dar`
- po `-n` před `k` je `o`: `daiin` `otey`, `aiin` `otal`
- po `-r` před `k` je `o`: `ar` `okees`, `daiir` `otey`, `r` `okeey`, `qokar` `okal`, `teodar` `otodal`
- po `-l` před `y` je `d`: `shkeal` `dydas`; po `-o` před `a` je `d`: `daro` `daiin`

Co na kole místo nemá (21 pravidel): že se před `ch` po `-n`, `-r`, `-s` a `-o` nedává nic, že se před `l` a `r` po `-n`, `-r` a `-l` dává `o`, a všechno s `qo`. Kolo má jediné slovo na `q`.

Jak to čtu (výklad, ne měření): prstence 1 a 3 jsou seznam zápisů „konec toho, co už stojí“ a „další slovo v podobě, jakou po tom konci dostane“. Začátek slova (`o`, `d`, `qo`, nic) je lepidlo mezi dvěma slovy, ne část zprávy.

**Co k tomu přidal pokus 26** (10. 10. 2026; tři čtenáři dostali tohle čtení jako dané, celý účet je na [pracovní stránce](remotefox_analyza_spojeni_dokumentu.md#pokus-26-pravidlo-svu-jako-dane-jak-ho-kolo-rika-a-co-po-nem-zbude)):

- **Srovnání s náhodou, které tu chybělo.** Slova za skupinami rozdaná znovu mezi skupiny sedí v průměru u 7,7 z 15, a u 13 a víc ve 0,3 % z 10 000 rozdání. Když se počítají jen slova, která nějaký začátek mají (kde nemůže sedět „nic“ samo od sebe), je to 6 ze 7 a rozdaná slova to dají v 7 %.
- **S `aiin` jako značkou sedí 13 skupin z 15.** `aiin` třetího prstence stojí pod 169 čtvrté kopie řady, kde první tři kopie mají značky `o d`, `s y` a `vo`. Čtené jako konec `n` má za sebou `otal`, a po `-n` před `k` píše text `o` v 62 %.
- **`o d` `okeeod`, které nesedí, píše stejně i list.** Řádek f66r.50 jde po třetím prstenci a na místě značek `o d` má `cholpchd okedals`: slovo, které končí na `d`, a za ním `o` před `k`. Ruka 1 sama po `-d` před `k` píše `o`, `y` a `qo` stejně často (po 30 % z 23 dvojic).
- **Tentýž spoj stojí v prvním prstenci čtyřikrát,** nad 170 a 171 každé kopie řady, dvakrát slovy a dvakrát značkami: obrázek a účet u [`v` jako proměnná](#v-jako-promenna).
- **Tabulka na kole není celá:** nemá `qo` ani konec `s`, a čtyři `qo` řádku f66r.51 se z ní vzít nedají.

**Co k tomu přidal pokus 27** (11. 10. 2026; sedm agentů hledalo na kole po jedné pravidelnosti textu, celý účet je na [pracovní stránce](remotefox_analyza_spojeni_dokumentu.md#pokus-27-sedm-pravidelnosti-textu-hledanych-na-kole-a-ctyri-postupy-jak-pomucku-pouzit), hypotézy 1 a 2):

![Kolo f57v na skenu s přepisem. Zeleně slova, před kterými nestojí psaná značka a která začínají na d, y, s, t nebo p; šedě slova bez značky, která začínají jinak; oranžově slova, která stojí hned za psanou značkou](images/teorie/f57v_slova_bez_znacky.jpg)

- **Druhá půlka tabulky: co když nestojí nic.** Slovo kola, před kterým psaná značka nestojí, je psané jako první slovo řádku: 22 z 37 začíná na `d`, `y`, `s`, `t` nebo `p` (v knize tak začíná 56 % prvních slov řádků a 17 % slov uvnitř řádků). Ze slov hned za psanou značkou tak začínají 4 z 18. Po čáře začátku a po znaku, kterým kniha nepíše (`v`, `x`, 172, `vo`), je to 6 slov ze 6.
- **Proč na kole chybí `qo`.** Kolo píše šev tak, jak ho kniha píše v kruzích a popiscích, a tam se `q` nepíše v žádné ruce: po `-y` před vysokým znakem mají kruhy `o` v 75 % a `qo` v 7 %, odstavce `qo` v 50 %. S tabulkou švu z kruhových textů sedí 9 skupin z 9, které jde posoudit, i `o d` `okeeod`.
- **První značka skupiny** nemění nic v žádné ze sedmi rolí, které agent zkusil (předposlední znak slova před skupinou, jeho začátek, kterýkoli jeho znak, konec slova o dvě zpět, konec slova za skupinou, znak v něm, první znak slova po něm). Rozhoduje jen poslední značka.
- **Co nesedí:** slovo za slovem, bez značky mezi nimi, tabulce nesedí líp než slova rozdaná znovu (15 z 30 proti 14,6). Dva tvary bez značky kniha na začátku řádku nepíše (`dkals`, `dkedar`; slov na `dk` má 17 a žádné není první v řádku). S dělením položek podle přepisu dají rozdaná slova stejný výsledek v 8,6 % případů, a když se `v`, `x`, 172 a `vo` počítají jako značky, je to 18 z 33 proti 8 z 22 (rozdání 19,7 %).
- **Přepočet druhým agentem:** čísla sedí a drží i při přísnějším rozdání (pořadí slov zůstane, znovu se rozdají jen skupiny značek: 95 z 20 000). Ruka 1 dělá totéž v běžném textu: slovo za samostatně psaným znakem začíná znakem řádku v 15 % případů, slovo za slovem ve 25 %.
- **Značka jako konec toho, co stojí, platí i mimo kolo.** Samostatný znak, který v kruzích knihy stojí jako slovo, se chová stejně: slovo za ním má nejčastější začátek podle jeho posledního znaku v 58 případech ze 73 (po `s` 18 z 18, po `r` 9 z 9). V odstavcích ruky 1 v 300 případech z 354. Tabulkou z kruhů jde na kole posoudit 9 skupin z 23 a sedí všech devět.

Meze: osmnáct skupin; je to pohled, které čtení sedí, ne test proti náhodě; kolo podle našeho čtení; `f` se bere jako `p`, `sh` jako `ch`, `t` jako `k`. Podrobně: [zápis](remotefox_analyza_kola_pokusy.md#je-skupina-znacek-se-slovem-priklad-pravidla-svu-a-jak-se-skupina-cte), I90.

**Soubory:** `scripts/archive/analysis/f57v_mark_readings.py`, `data/results/2026-10-10_f57v_mark_readings/f57v_mark_readings_run.txt`, obrázek `scripts/figures/seam_table_figure.py`, `data/seam_table_figure_run.txt`

#### Sousední položky kola jako šev

Starší pohled na totéž (8. 10. 2026), bez skupin značek: každá položka kola a položka hned za ní vzatá jako „konec“ a „začátek dalšího“. Do 10. 10. stál na [pracovní stránce](remotefox_analyza_spojeni_dokumentu.md#je-kolo-tabulka-svu).

> !! **RemoteFox, 8. 10. večer**, poté co jsem mu šev ukázala na třech slovech za sebou: „Dobře, a teď se podívej na ten kruh a viď tam ty pravidla. To, co popisuješ, je, že někde je nějaká ne úplně deterministická tabulka, a já říkám, že to kolo je ta tabulka.“

Šev je jediná vazba mezi sousedními slovy na řádku: poslední znak slova ovlivňuje, kterým znakem začne další. Tady beru kolo jako tabulku, která to říká: položka kola a položka vedle ní jsou „konec“ a „začátek dalšího“. Výpis je `data/results/2026-10-08_f57v_seam_on_wheel/f57v_seam_on_wheel_run.txt`, dělá ho `scripts/archive/analysis/f57v_seam_on_wheel.py`.

**Tři ze čtyř nejsilnějších švů textu stojí na kole jako sousedé.** V textu podoby B (20 606 dvojic slov vedle sebe) jsou nejsilnější `s` → `a` (6,1krát častěji než náhodou), `o` → `l` (5,0krát), `r` → `a` (3,4krát) a `l` → `k` (3,0krát). Na kole po směru hodin stojí `vs` `ar`, `o` `l` (šestkrát, i jako `o` `lkeeol`), `l` `k` a `dal` `karody`. `r` → `a` na kole nestojí: dvojice, kterou přepis čte ve čtvrtém prstenci `r` `a`, je znak s otazníkem a `y` ([Geometrie kola](remotefox_analyza_spojeni_dokumentu.md#geometrie-kola)). Do opravy čtení večer 8. 10. jsem ji počítala a psala tu „čtyři“.

![Kolo f57v s vyznačenými sousedními položkami, které jsou silný šev textu](images/teorie/f57v_svy_na_kole.jpg)

Podklad je sken kola s naším čtením u každé položky. Barevný pás jsou dvě položky vedle sebe, šipka uvnitř prstence ukazuje směr čtení, vpravo je k té barvě šev s příkladem dvou slov z textu. Tři slova, na kterých jsem šev ukazovala (`dol kchody qokeody`, řádek 57 listu f66r): první šev, `l` → `k`, je na kole dvakrát; druhý, `y` → `q`, na kole není.

**Čte se to po obvodu po směru hodin, ne jinak.** Z 97 dvojic sousedních položek po směru hodin je 13 silných švů (aspoň dvakrát častějších než náhodou) a 11 jde proti (nejvýš polovina). Proti směru hodin je to 6 silných a 25 proti, po paprsku ven 4 a 23, po paprsku dovnitř 3 a 20. Stejně to vyjde ve všech šesti podobách textu a i proti textu ruky 1, která kolo psala (8 silných a 11 proti po směru hodin, 2 a 20 proti směru). Kdyby kolo byla tabulka, jezdilo by se po ní prstem po směru hodin.

**Kolo čtené jako tabulka, po směru hodin, všechny prstence:**

| konec | na kole začíná další položka na | v textu začíná další slovo na (podíl, %) | švů textu s tím koncem, jejichž dvojice na kole stojí |
|---|---|---|---|
| `y` | `d` 6×, `e` 4×, `s` 2×, `o` 2×, `x` 2×, `p` 1×, `a` 1×, `v` 1×, `sh` 1×, `ch` 1×, `l` 1×, `t` 1× | `q` 32, `o` 20, `ch` 11, `l` 8, `d` 7, `sh` 5 | 59,1 % |
| `n` | `d` 2×, `o` 2×, `v` 1×, `k` 1×, `a` 1× | `o` 34, `ch` 27, `sh` 14, `q` 7, `a` 6, `y` 5 | 43,6 % |
| `r` | `o` 7×, `v` 4×, `d` 2×, `y` 2×, `s` 1×, `sh` 1×, `m` 1×, `t` 1× | `o` 30, `a` 24, `ch` 17, `sh` 13, `q` 5, `y` 4 | 48,9 % |
| `l` | `d` 8×, `o` 3×, `s` 2×, `k` 2×, `sh` 2×, `r` 2×, `m` 1×, `y` 1×, `v` 1× | `o` 21, `ch` 20, `sh` 14, `k` 10, `q` 9, `d` 7 | 56,7 % |
| `o` | `l` 6×, `d` 2×, `r` 2×, `v` 2×, `f` 1×, `k` 1×, `t` 1× | `l` 31, `r` 10, `d` 9, `q` 8, `o` 8, `k` 8 | 61,0 % |
| `s` | `o` 5×, `y` 3×, `l` 2×, `v` 1×, `a` 1×, `s` 1×, `d` 1× | `a` 43, `o` 24, `ch` 11, `sh` 8, `q` 4, `y` 3 | 75,4 % |
| `d` | `r` 4×, `o` 2×, `s` 1×, `l` 1×, `y` 1× | `q` 25, `o` 21, `ch` 11, `a` 10, `l` 9, `y` 9 | 41,8 % |

- Po `o` a `s` říká kolo totéž co text: po `o` přijde `l`, `d` nebo `r`, po `s` `o` a `a` (dvojici na kole má 61 % a 75 % švů s těmi konci). Po `r` má kolo hlavně `o`; `a`, které v textu po `r` přijde ve čtvrtině případů, na kole po `r` není.
- Tabulka není deterministická stejným způsobem jako šev: `l` stojí na čtvrtém prstenci pětkrát a pokaždé má za sebou něco jiného. Co přijde, by pak určovalo místo, kde zrovna prst je.

**Co na kole chybí.** Nejčastější šev vůbec, `y` → `q` (2 999 dvojic), na kole není, `n` → `ch` taky ne, a po opravě čtení ani `r` → `a` (738 dvojic). Kolo má jediné `q` (`qokar`, za `daram`) a jediné slovo na `ch` (`chedaiin`), kdežto v textu začíná na `q` 18,6 % slov a na `ch` 16,1 %. Ze všech švů textu má dvojici na kole 54,0 %. Kolo tedy může být nejvýš ta část tabulky, která nedává `q-` a `ch-`.

**Co proti tomu.**

- Text napsaný do kruhu písařem, který píše se švem, ukáže šev po směru hodin sám, bez jakékoli tabulky. Rozhodly by značky, které nejsou slova, a právě u nich (`o` `l`, `o` `r`, `r` `a`, `l` `k`, `d` `y`) jsou to zároveň dvojice běžné uvnitř slov (I74).
- Postup „najdi znak na prstenci a jdi o krok dál“ se na textu měřil v noci a u rukou 2, 3 a 5 vidět není (I75, I80); u ruky 1 je textu málo.
- Proti stejně velkému kolu s položkami rozdanými znovu jsem to neporovnávala; je to pohled, ne test.

**Po dešifrování.** Když se poslední znak předchozího slova vezme jako klíč a každé slovo se označí stavem, ve kterém bylo napsáno, slova na sobě nezávisejí o nic víc než předtím: [pokus 23](remotefox_analyza_spojeni_dokumentu.md#pokus-23-desifrovani-poslednim-znakem-predchoziho-slova-bez-znalosti-kola).

**Soubory:** `scripts/archive/analysis/f57v_seam_on_wheel.py`, `data/results/2026-10-08_f57v_seam_on_wheel/f57v_seam_on_wheel_run.txt`, obrázek `scripts/archive/f57v_seam_figure.py`, `data/results/2026-10-08_f57v_seam_figure/f57v_seam_figure_run.txt`

### Směr čtení

Ověření [hypotézy 3](#hypotezy-k-overeni), že se text prstenců 1 a 3 čte zprava doleva. Změřil agent.

- **Písmena ve slovech pozpátku nejdou.** Ze 48 slov obou prstenců má popředu platný tvar 31, pozpátku jedno. Zkouška na slovech z jiných kruhových textů knihy, čtených popředu a pozpátku, pozná směr pokaždé.
- **Položky proti směru hodinových ručiček taky ne.** Poslední znak slova a první znak dalšího k sobě po směru patří asi tak, jak je v textu obvyklé, proti směru míň. Jiný text čtený pozpátku dá takový rozdíl nejvýš v 1,6 % případů.
- **Že pořadí po směru opravdu je, je samo slabé:** u slov, která stojí hned vedle sebe, se kolo neliší od týchž slov rozdaných náhodně. Rozdíl dělají dvojice slov přes skupinu značek.

O značkách to neříká nic; ty jsou [výš](#dva-priklady-pravidla). Čísla a meze: [zápis](remotefox_analyza_kola_pokusy.md#ctou-se-prstence-1-a-3-zprava-doleva), I69.

## Pět znaků, které jsou v celém rukopisu jen tady

Pět míst řady sedmnácti nejsou písmena běžného textu. Pro čtyři z nich (desáté, třinácté, čtrnácté a sedmnácté) přepis nemá písmeno a vede je pod číslem; na obrázcích nahoře jsou fialově. Páté je znak `v` na pátém místě řady: písmeno v přepisu má, ale kniha jím nepíše ([rámeček u řady](#druhy-prstenec-rada-sedmnacti)).

| znak | číslo v přepisu | kolikrát v celém rukopisu | kde |
|---|---|---|---|
| ![znak 169](images/teorie/znak_169.jpg) | 169 | 5 | f57v 4×, f66r 1× |
| ![znak 170](images/teorie/znak_170.jpg) | 170 | 5 | f57v 5× |
| ![znak 171](images/teorie/znak_171.jpg) | 171 | 5 | f57v 5× |
| ![znak 172](images/teorie/znak_172.jpg) | 172 | 6 | f57v 5×, f66r 1× |
| ![znak v](images/teorie/znak_v.jpg) | písmeno `v` | 15 | f57v 14×, f3r 1× |

f57v je tenhle list s kolem, f66r je sloupec jednotlivých značek na druhém listu téhož archu. Znak 169 stojí v řadě vždy těsně se znakem `v` (v přepisu `169v`). **V běžném textu knihy čtyři číslované znaky nestojí ani jednou:** jsou jen v řadě na kole (každý čtyřikrát, v každé čtvrtině na stejném místě), jednou navíc ve vnitřních prstencích kola (170 a 171 ve čtvrtém, 172 ve třetím), a dva z nich ještě jednou ve sloupci na f66r. **Znak `v` stojí v běžném textu jednou,** ve slově `vor` na f3r, a na skenu není jisté, že je to tentýž znak; na kole stojí čtrnáctkrát, v řadě i jako značka před slovy ve všech třech ostatních prstencích. Ve sloupci na f66r není.

Od 8. 10. čteme `169v` jako dva znaky a jedno další 169 ve třetím prstenci (přepis tam má `vo`); počty v tabulce jsou podle přepisu. Obrázek a důvody jsou u [listu f66r](#cislovane-znaky-na-listu-a-na-kole).

> ?? **RemoteFox, hypotéza:** Možná to nejsou znaky abecedy, ale oddělovače, nebo zvláštní značky s pokyny, co s kolem dělat. Do textu se nepíšou, protože nejsou jeho součástí; jsou součástí pomůcky.

Co se k tomu dá říct z poloh, bez výkladu: v řadě nestojí pravidelně (místa 5, 10, 13, 14 a 17), takže ji na stejně dlouhé úseky nedělí. Sedmnácté místo, znak 172, je poslední znak řady před tím, než začne další opakování; jako oddělovač čtvrtin by se choval právě on. Čtvrtý prstenec je v první polovině kruhu skoro samý jednotlivý znak, ve třetí a čtvrté čtvrtině přechází do slov (`as`, `teodar`, `otodal`, `sheky`, `oteeody`).

### Znak 171 ve všech pěti místech

![Znak 171 v řadě ve čtyřech čtvrtinách a ve čtvrtém prstenci, vyříznutý ze skenu a otočený svisle](images/teorie/f57v_znak_171_kopie.jpg)

Pět míst, kde na kole stojí 171: čtyři kopie řady (čtvrtiny 1 až 4, 24°, 114°, 201°, 285°) a jedno ve čtvrtém prstenci (80°). Každé je vyříznuté ze skenu a otočené svisle. Všechny mají dlouhý dřík s háčkem doleva, jako šibenice `f` a `p`, a na něm smyčky.

- **Ve čtvrtém prstenci má 171 o smyčku víc** (RemoteFox, 4. 11. 2026: „171 na řadě 2 vypadá jinak než na řadě 4, huh. na řadě 2 má tři smyčky, na 4 čtyři“). V řadě je nahoře očko, pod ním miska a ocásek doprava končí malým očkem; ve čtvrtém prstenci je navíc očko vpravo nahoře a spodní tah se stáčí do velké smyčky. Přepis i naše čtení kola vedou obě jako tentýž znak `@171;`, takže všechno, co hledá „tentýž znak na řadě a na čtvrtém prstenci“, je u tohoto místa postavené na sloučení dvou tvarů.
- **Spodní miska je v řadě zalitá inkoustem ve čtvrtinách 1 a 2 a otevřená ve čtvrtinách 3 a 4** (všimla jsem si 4. 11. 2026); ve čtvrtém prstenci je otevřená. Kolo tím dělí stejně jako deváté místo řady, které je `f` ve čtvrtinách 1 a 2 a `p` ve 3 a 4. Kopie řady se tak neliší na jednom místě, ale na dvou, a obě dělí kolo na tytéž poloviny. Čteno okem ze skenu, nic změřeného: z šesti možností, jak rozdělit čtyři kopie na dvě zalité a dvě otevřené, se s `f` a `p` shoduje jedna, a zalití může být náhoda pera. Rozhodl by větší sken.

Skript obrázku `scripts/figures/f57v_sign171_figure.py` (úhly z `box.sources.wheel`).

### Znak 172 jako šipka

> ?? **RemoteFox, hypotéza (4. 11. 2026):** „172 není vidlička. moje teorie je že to je šipka. co mě k tomu vede? kvadrant 2. když se podíváš kam míří zobáček tak jak je nakreslený, tak na oty na 1. jenže někomu došlo že udělal chybu a ten zobáček dalším tahem upravil tak aby směřoval na dkals, tedy slovo v podstatě nad ním.“ A k točení: „i když to rotuješ tak chceš ať ukazuje roughly nad slovo nad tím, ne na slovo napravo od toho.“

Změřené z inkoustu skenu (vrchol znaku, hrot dlouhého ramene, čára protažená do prstence 1):

- **Ve čtvrtinách 2, 3 a 4 je dlouhé rameno skloněné po směru hodin o 10 až 15°** (9,7°, 14,7°, 14,1°), tedy o dvě až tři místa řady dopředu, k `d` další kopie řady. Ve čtvrtině 2 vychází sklon jako jinde; opravu tah nerozliší. Rameno je ve čtvrtinách 2 a 3 tmavé a silné, v 1 a 4 slabé; čtvrtina 1 je na měření moc bledá.
- Kam čára v prstenci 1 dopadne (`dkals`, `qokar`, `saly`), z toho nic neplyne: prstenec 1 kryje 71,5 % kruhu a nějakou položku čára trefí vždycky.

Bez nuly a bez plantu, pozorování. Výpis a meze: `data/results/2026-11-04_sign172_arm/README.md`, skript `scripts/analysis/kolo/sign172_arm.py`.

## Slova kola: která jsou jen tady a která i jinde

Na kole je v našem čtení 60 různých slov: položky prstenců 1, 3 a 4, které nejsou značky, slova nápisů středu a `dairal`. Z nich 23 stojí v celé knize jen tady, 11 jinde nejvýš pětkrát a 26 je běžných.

[toggle] Podrobnosti: tabulky slov, kde stojí dairal a na kterých stránkách se vzácná slova kola scházejí

### Slova, která jsou jen tady

| kde na kole | slova |
|---|---|
| prstenec 1 | `soeos`, `soefchees`, `defo`, `rkedam`, `ofol`, `ddal`, `dkals`, `pchchy`, `shkeal`, `dydas`, `sher` |
| prstenec 3 | `okeeod`, `dkedar`, `aros`, `deeodal`, `daro` |
| střed | `otodaram`, `oparairdly`, `otardaly`, `aralarar`, `okeely`, `ocfhor`, `arkaldy` |

Ve čtvrtém prstenci takové slovo není.

### Slova, která jinde stojí nejvýš pětkrát

| slovo | kde na kole | kolikrát jinde | kde |
|---|---|---|---|
| `saly` | prstenec 1 | 4 | f66r.6, f73v.22, f80v.7, f116r.3 |
| `sos` | prstenec 1 | 4 | f20v.2, f25v.1, f30v.7, f70v2.1 |
| `dshdy` | prstenec 1 | 3 | f39r.11, f76r.53, f79r.11 |
| `karody` | prstenec 1 | 1 | f105v.29 |
| `ofchey` | prstenec 3 | 3 | f8r.9, f44r.8, f107r.38 |
| `lkeeol` | prstenec 3 | 2 | f107r.35, f111r.8 |
| `kedar` | prstenec 3 | 3 | f43r.7, f105v.8, f108v.17 |
| `teodar` | prstenec 4 | 2 | f87r.12, f96v.6 |
| `otodal` | prstenec 4 | 2 | f70v1.12, f107r.13 |
| `olkeedal` | střed | 1 | f77v.3 |
| `dairal` | vně kruhu | 4 | f66r.68, f67v1.27, [f86v6](data/scans/c_85r_part_86v_part_part_of_85_86_foldout.jpg).36, f115v.39 |

### Běžná slova

| slovo | kde na kole | kolikrát jinde | z toho v běžném textu | první v řádku | poslední v řádku |
|---|---|---|---|---|---|
| `daiin` | prstenec 3 | 846 | 816 | 158 (19 %) | 128 (16 %) |
| `aiin` | prstenec 3, prstenec 4 | 501 | 459 | 0 (0 %) | 38 (8 %) |
| `ar` | prstenec 4 | 401 | 331 | 2 (1 %) | 25 (8 %) |
| `dar` | prstenec 4 | 322 | 286 | 37 (13 %) | 43 (15 %) |
| `dal` | prstenec 1, prstenec 3 | 240 | 214 | 5 (2 %) | 47 (22 %) |
| `okeey` | prstenec 1 | 183 | 159 | 12 (8 %) | 4 (3 %) |
| `qokar` | prstenec 1 | 158 | 157 | 7 (4 %) | 3 (2 %) |
| `okal` | prstenec 1 | 154 | 134 | 3 (2 %) | 13 (10 %) |
| `otal` | prstenec 3 | 136 | 125 | 1 (1 %) | 11 (9 %) |
| `saiin` | prstenec 1 | 127 | 122 | 56 (46 %) | 9 (7 %) |
| `oty` | prstenec 1 | 117 | 103 | 3 (3 %) | 25 (24 %) |
| `sar` | prstenec 1 | 80 | 69 | 30 (43 %) | 12 (17 %) |
| `okey` | prstenec 1 | 64 | 55 | 2 (4 %) | 4 (7 %) |
| `otey` | prstenec 1, prstenec 3 | 58 | 43 | 0 (0 %) | 1 (2 %) |
| `chedaiin` | prstenec 3 | 38 | 33 | 1 (3 %) | 2 (6 %) |
| `sheky` | prstenec 4 | 33 | 31 | 0 (0 %) | 1 (3 %) |
| `daiir` | prstenec 1 | 24 | 17 | 7 (41 %) | 1 (6 %) |
| `yty` | prstenec 1 | 22 | 20 | 2 (10 %) | 3 (15 %) |
| `chety` | prstenec 3 | 22 | 20 | 0 (0 %) | 0 (0 %) |
| `tchor` | prstenec 3 | 21 | 21 | 12 (57 %) | 0 (0 %) |
| `okees` | prstenec 1 | 18 | 9 | 1 (11 %) | 0 (0 %) |
| `opaiin` | prstenec 1 | 15 | 9 | 0 (0 %) | 1 (11 %) |
| `shes` | prstenec 3 | 13 | 5 | 0 (0 %) | 1 (20 %) |
| `oteeody` | prstenec 4 | 12 | 7 | 0 (0 %) | 0 (0 %) |
| `daram` | prstenec 1 | 8 | 7 | 0 (0 %) | 5 (71 %) |
| `okear` | střed | 8 | 6 | 0 (0 %) | 2 (33 %) |

Od 2. 11. 2026 `dar` na čtvrtém prstenci samo nestojí (čteme `d` `as`); řádek tabulky je z čtení do té doby a `as` v ní přepočítané není. Na obrázku slov podle výskytu v knize je `as` modře, stojí jinde víc než pětkrát.

První v řádku je v běžném textu 12 % slov a poslední stejně tolik. Proti tomu `tchor`, `saiin`, `sar` a `daiir` stojí první v řádku ve 41 až 57 % případů a `daram` poslední v 71 %: jsou to podoby slov z okraje řádku. `aiin`, `ar` a `otey` naopak řádek skoro nikdy nezačínají.

### Kde stojí `dairal`

Ověření [hypotézy 2](#hypotezy-k-overeni), že `dairal` vně kruhu znamená začátek.

| kde | druh textu | poloha v řádku | začíná tím řádkem odstavec? |
|---|---|---|---|
| f57v | slovo vně kola | samo | – |
| f66r.68 | běžný text | 10. slovo z 12 | ne |
| f67v1.27 | text po paprsku | 3. slovo z 3 | ne |
| [f86v6](data/scans/c_85r_part_86v_part_part_of_85_86_foldout.jpg).36 | běžný text | 1. slovo z 10 | ne |
| f115v.39 | běžný text | 1. slovo z 9 | ne |

- **Odstavec ani stránku neotvírá nikdy.**
- **Řádek otvírá dvakrát ze tří.** To samo nic nedokazuje, a má to obyčejnější vysvětlení:

| slovo | v běžném textu | první v řádku |
|---|---|---|
| `air` | 64 | 0 (0 %) |
| `dair` | 93 | 26 (28 %) |
| `sair` | 26 | 12 (46 %) |
| `airal` | 2 | 0 (0 %) |
| `dairal` | 3 | 2 (67 %) |

- **`air` řádek nezačíná nikdy, `dair` a `sair` často.** `dairal` na začátku řádku je tedy nejspíš `airal` se znakem `d`, který se na začátek řádku přidává ([znak navíc](../docs/archiv/EXPERIMENTY_do_2026-10-29.md#ma-prvni-slovo-radku-znak-navic)).
- **Slovo u kola je napsané v podobě, jakou má slovo na začátku řádku.** Popisky u kreseb jinak začínají skoro vždy na `o`. Jestli to znamená „tady se začíná“, z pěti výskytů poznat nejde.
- Na f66r, listu naproti kolu, stojí hned před ním skoro totéž slovo psané s mezerou: `cheody dair aly dairal dolarshy dor`.

### Na kterých stránkách se vzácná slova kola scházejí

Vzácné slovo kola je tu takové, které jinde stojí nejvýš dvacetkrát; je jich 17. Tabulka má stránky, kde jich je víc, než odpovídá délce stránky, a pod nimi stránky, kde stojí `dairal`.

| stránka | oddíl | vzácná slova kola na ní | kolikrát | čekalo by se | tolik nebo víc náhodou |
|---|---|---|---|---|---|
| f68v1 | astronomie | `shes` 5× | 5 | 0,3 | 0,0 % |
| [f85r2](data/scans/c_85r_part_86v_part_part_of_85_86_foldout.jpg) | kosmologie | `opaiin` 2×, `okees` 2× | 4 | 0,4 | 0,1 % |
| f70v1 | zodiak | `oteeody`, `shes`, `otodal` | 3 | 0,2 | 0,2 % |
| f73r | zodiak | `opaiin` 2×, `okees` | 3 | 0,3 | 0,2 % |
| f70v2 | zodiak | `oteeody`, `sos`, `okees` | 3 | 0,3 | 0,5 % |
| f68r1 | astronomie | `daram`, `okear` | 2 | 0,2 | 1,3 % |
| f66r | text | `saly`, `shes`, `dairal`, `okees` | 4 | 0,9 | 1,5 % |
| f67v1 | astronomie | `dairal` | 1 | 0,2 | 17,6 % |
| f115v | recepty | `dairal` | 1 | 1,1 | 66,3 % |
| [f86v6](data/scans/c_85r_part_86v_part_part_of_85_86_foldout.jpg) | text | `dairal` | 1 | 1,3 | 72,7 % |

- **Vzácná slova kola se scházejí na stránkách s kruhy:** astronomie, zodiak, kosmologie. Nejspíš to říká jen tolik, že kruhové texty knihy sdílejí slovník a kolo je jeden z nich. O vazbě kola právě na těchhle šest stránek to neříká nic, dokud se to nepřeměří proti jinému kruhovému textu.
- **Se stránkami, kde stojí `dairal`, nejdou.** Jen f66r, list naproti kolu, má vedle `dairal` ještě `saly`, `okees` a `shes`.
- **f85r2 je kolu rozvržením nejbližší stránka knihy:** kruh, čtyři postavy kolem středu, čtyři paprsky, text ve čtyřech výsečích.

![List f85r2: kruh se čtyřmi postavami kolem středu a čtyřmi paprsky](images/teorie/f85r2_kruh.jpg)

Opakování téhož slova na stránce se počítá pokaždé, takže f68v1 stojí na jediném slově. Pravděpodobnosti jsou hrubé a stránek je přes dvě stě; sedm stránek pod dvěma procenty je víc, než by vyšlo náhodou počítanou z celé knihy. Šest z nich jsou kruhy; sedmá je f66r, list naproti kolu, a pod dvě procenta ji dostalo až `saly` (bez něj tři slova a 6,5 %).

**Ta náhoda je ale špatná nula, a správná změřená není.** V knize převažují odstavce; text psaný do kruhu a popisky mají jiný slovník než odstavce a kolo je taky kruhový text. Stejný shluk by možná dal kterýkoli jiný kruhový text knihy, kdyby se vzal místo kola.

## Střed: čtyři postavy a osm nápisů

> ?? **RemoteFox, hypotéza:** Střed popisuje, kdy použít které pravidlo. Je rozdělený na čtvrtiny, stejně jako je abeceda čtyřikrát dokola. Postavy na sebe ukazují a doslova říkají něco o těch čtvrtinách: „když jsi tady, použij tuhle část“, nebo „v dalším kroku tuhle“, něco takového. Některé mají dvě ruce, jiné jen jednu. Možná ruce určují, který kruh použít (dvě ruce, druhý kruh?). Nevím.

### Ruce postav a hranice čtvrtin

![Střed kola na f57v: růžice, čtyři postavy a osm nápisů](images/teorie/f57v_stred_sken.jpg)

> !! **RemoteFox, čtení rukou (12. 10. 2026 odpoledne):** Postava ve čtvrtině 1 ukazuje do čtvrtin 2 a 4. Postava ve čtvrtině 2 ukazuje do středu, tedy nejspíš do čtvrtiny 4; v ruce drží něco kulatého, možná jablko, možná šifrovací kruh. Postava ve čtvrtině 3 ukazuje zcela určitě do čtvrtiny 4, možná i do 2 nebo na střed. Postava ve čtvrtině 4 ukazuje jednoznačně jen do čtvrtiny 3. Obrázek nemá jednoznačný výklad, tohle je čtení očima.
>
> Jako graf: 1 → 2, 4; 2 → 4; 3 → 4 (snad 2); 4 → 3. Do čtvrtiny 1 neukazuje nikdo a všechny cesty se sbíhají do 4, odkud vede jen zpět do 3. Čtvrtina 1 je tedy jen začátek a dvojice 3 ↔ 4 konec. To je tvar, který má text po řádku ([čtvrtina po řádku](remotefox_analyza_kola_pokusy.md#jde-ctvrtina-kola-po-radku-dopredu), I95): slova s `e` (čtvrtina za čarou začátku) u začátku řádku, slova s `a` u konce, a s novým řádkem znovu od začátku.

### Čtyři čtvrtiny a čára na začátku

![Kolo na f57v rozdělené na čtyři čtvrtiny řady sedmnácti](images/teorie/f57v_kolo_ctvrtiny.jpg)

Čtvrtina je jedno opakování řady sedmnácti ve druhém prstenci. Hranice je střed mezery mezi posledním znakem jednoho opakování a prvním znakem dalšího, protažený od středu ven (černě). První hranice je přes prstence vedená jinak: po čáře, která je tam opravdu nakreslená (růžově, popsaná níž); spočítaný paprsek u ní jde jen od středu ke čtvrtému prstenci.

#### Na začátku je čára opravdu nakreslená

[toggle] Obrázek: začátek prstenců narovnaný ze skenu a zvětšený

Začátek prstenců narovnaný ze skenu a zvětšený; červené šipky ukazují na tahy vedené přes pás:

![Začátek prstenců f57v narovnaný a zvětšený, šipky u tahů nakreslených přes pásy](images/teorie/f57v_zacatek_cary.jpg)

### Přechodový graf středu

> !! **RemoteFox, hypotéza:** Střed je přechodový graf. Čtyři postavy jsou čtyři stavy, jedna na každou čtvrtinu řady, a osm nápisů jsou přechody mezi nimi. Když se do středu protáhnou hranice čtvrtin ([obrázek výš](#ctyri-ctvrtiny-a-cara-na-zacatku)), je to vidět: nápis psaný obloukem leží na hranici dvou čtvrtin a vede z jedné do druhé, nápis psaný paprskem leží uvnitř čtvrtiny a vede přes střed do protější.

| ze čtvrtiny | do 1 | do 2 | do 3 | do 4 |
|---|---|---|---|---|
| **1** | – | `otodaram` | `arkaldy` | `otardaly` |
| **2** | `otodaram` | – | `oparairdly` | `aralarar` |
| **3** | `okeely` | `oparairdly` | – | `olkeedal` |
| **4** | `otardaly` | `ocfhor okear` | `olkeedal` | – |

![Přechodový graf středu f57v: čtyři čtvrtiny jako uzly, osm nápisů jako přechody](images/teorie/f57v_prechodovy_graf.svg)

Čtvrtina 1 je nahoře a čísluje se po směru hodinových ručiček, jako na kole. Z každé čtvrtiny vedou tři cesty, do každé jiné čtvrtiny jedna:

- **Obloukem k sousedovi, oběma směry stejným slovem.** `otodaram` spojuje 1 a 2, `oparairdly` 2 a 3, `olkeedal` 3 a 4, `otardaly` 4 a 1.
- **Paprskem naproti, každým směrem vlastním slovem.** `arkaldy` z 1 do 3, `aralarar` z 2 do 4, `okeely` z 3 do 1, `ocfhor okear` z 4 do 2.

Co z grafu plyne a co ne:

- **Graf je úplný:** z každého stavu se dá jedním krokem do každého jiného. Žádný sled stavů tedy nezakazuje a v textu není zakázaná dvojice, kterou by šlo hledat. Předpověď z něj vznikne, až bude jasné, co v psaném slově hraje roli popisku přechodu.
- **Těch osm slov samo to není:** každé stojí v celém rukopisu jednou, tady.
- **Ruce postav říkají něco jiného než nápisy.** Podle rukou ([výš](#ruce-postav-a-hranice-ctvrtin)) do první čtvrtiny nevede nic: horní postava sahá k oběma svým hranicím, pravá a levá jen ke spodní, spodní k oběma. Podle nápisů vedou do první čtvrtiny tři cesty. Obojí naráz platit nemusí; graf v tabulce stojí na nápisech.
- **Je to čtení, ne měření.** Že nápis znamená přechod, z listu neplyne; plyne z něj jen, kde nápisy leží.

### Ruce a pohledy postav

> !! **RemoteFox, čtení očima (12. 10. 2026 odpoledne), nejisté:** obrázek nemá jednoznačný výklad, perspektiva je divná. Ruce nejspíš neukazují na čtvrtiny, ale na to, co drží postava ve čtvrtině 2 v ruce: něco kulatého, možná jablko, možná šifrovací kruh.

Kam ukazují ruce:

| postava ve čtvrtině | ukazuje |
|---|---|
| 1 | do 2 a do 4 |
| 2 | do středu, tedy asi do 4; v ruce drží něco kulatého |
| 3 | zcela určitě do 4; možná do 2, možná na střed (= do 1) |
| 4 | jednoznačně jen do 3 |

Kam se postavy dívají:

| postava ve čtvrtině | dívá se |
|---|---|
| 1 | není vidět; do 2 nebo do 3 |
| 2 | rozhodně na 3 |
| 3 | rozhodně na 4 |
| 4 | na 3 |

Pohledy dávají řetěz 1 → 2 → 3 → 4 → 3: po čtvrtinách dopředu a na konci mezi 3 a 4. Ruce do středu sedí s paprsky nápisů (2 → 4 `aralarar`, 3 → 1 `okeely`). Obojí jde do prostoru teorií kroku jako další sady skoků vedle grafu z nápisů ([zápisy pokusů](remotefox_analyza_kola_pokusy.md)).

## Čtvrtiny narovnané do řádků

Každá čtvrtina vyříznutá ze skenu a narovnaná: úhel běží doprava, vnější prstenec je nahoře, vnitřní dole. Co na kole stojí na jednom paprsku, stojí tady nad sebou. Nad každou položkou je její čtení (značky červeně, slova modře, číslované znaky fialově), nahoře stupnice úhlů, svislé černé čáry jsou hranice čtvrtiny. Výřez začíná 7° před hranicí a končí 3° za další, takže se sousední obrázky na krajích překrývají.

**První čtvrtina**

![První čtvrtina kola f57v narovnaná do řádků](images/teorie/f57v_ctvrtina_1.jpg)

**Druhá čtvrtina**

![Druhá čtvrtina kola f57v narovnaná do řádků](images/teorie/f57v_ctvrtina_2.jpg)

**Třetí čtvrtina**

![Třetí čtvrtina kola f57v narovnaná do řádků](images/teorie/f57v_ctvrtina_3.jpg)

**Čtvrtá čtvrtina**

![Čtvrtá čtvrtina kola f57v narovnaná do řádků](images/teorie/f57v_ctvrtina_4.jpg)

Měřítko úhlu je pro všechny prstence jedno, to přirozené pro druhý prstenec. Písmo prvního prstence proto vychází asi o pětinu užší než na skenu, třetího o čtvrtinu širší a čtvrtého o šest desetin širší; výška znaků se nemění. Ve druhé čtvrtině je nahoře vidět okraj listu: kolo sahá skoro ke hřbetu a kus pásu vně prvního prstence už na skenu není (bílá).

## Grafické vztahy v kole

[toggle] Obrázky: stejná slova, čáry ze středu, loukotě

Co je na kole vidět, když se místa, která k sobě patří, spojí čarou. Jen kresba a polohy, bez výkladu.

### Stejná slova

![Kolo na f57v, sken s latinkou; slova, která v prstencích stojí dvakrát, jsou podbarvená a spojená čarou](images/teorie/f57v_kolo_stejna_slova.jpg)

Tentýž sken s latinkou jako nahoře. Každé slovo, které v prstencích stojí víckrát, je na skenu podbarvené a jeho výskyty spojuje čára, každé slovo svou barvou.

| slovo | barva | první místo | druhé místo | o kolik stupňů od sebe |
|---|---|---|---|---|
| `ar` | růžová | prstenec 1, 1. čtvrtina, 340° | prstenec 4, 2. čtvrtina, 90° | 110° |
| `otey` | zelená | prstenec 1, 2. čtvrtina, 117° | prstenec 3, 1. čtvrtina, 321° | 156° |
| `dal` | oranžová | prstenec 1, 3. čtvrtina, 179° | prstenec 3, 4. čtvrtina, 227° | 48° |
| `okal` | tyrkysová | prstenec 1, 4. čtvrtina, 236° | prstenec 1, 4. čtvrtina, 244° | 8° |
| `daiin` | žlutá | prstenec 3, 1. čtvrtina, 310° | prstenec 3, 4. čtvrtina, 248° | 62° |
| `aiin` | černá | prstenec 3, 4. čtvrtina, 260° | prstenec 4, 1. čtvrtina, 343° | 82° |

Úhly jsou středy inkoustu položky (0° nahoře, po směru hodinových ručiček), čtvrtiny jsou čtvrtiny řady sedmnácti.

Co je na obrázku vidět:

- **Opakuje se šest slov a každé právě dvakrát.** Slova středu ani `dairal` vně kruhu v prstencích nestojí.
- **Čtyři páry spojují dva různé prstence** (`ar` první se čtvrtým, `otey` a `dal` první se třetím, `aiin` třetí se čtvrtým), **dva leží v jednom prstenci:** `okal okal` hned za sebou v prvním a `daiin` dvakrát ve třetím.
- **Žádný pár neleží na jednom paprsku.** Mezi různými prstenci jsou si nejblíž oba výskyty `dal`, 48° od sebe. Dvojice značek `o d` a `s y` se chovají obráceně: stojí v prvním a třetím prstenci na stejném paprsku (351° a 356°, 96° a 91°; [skupiny značek](#prstence-1-a-3-rewrite-rules)).
- **Ve třetím prstenci leží všech pět výskytů opakovaných slov u jeho začátku,** na 103° z kruhu: konec prstence je `dal` `172` `daiin` `aiin` a začátek `daiin` `otey`. V prvním prstenci jsou rozložené po celém kruhu. Všimla jsem si toho až na obrázku, proti náhodě to změřené není.

Co obrázek nespojuje:

- **Jednotlivé značky a řadu sedmnácti.** Slovem se tu rozumí položka o dvou a více znacích.
- **Slovo schované v delším slově.** `aiin` stojí i v `daiin`, `saiin`, `opaiin` a `chedaiin`, `dal` v `ddal`, `deeodal`, `otodal` a v nápisu `olkeedal` ve středu; spojené jsou jen položky, které se shodují celé.
- **Značku se slovem rozlišuje jen čtení.** `ar` v prvním prstenci čtu jako značku ([proč](#prstence-1-a-3-rewrite-rules)), ve čtvrtém stojí mezi jednotlivými znaky jako slovo; zápis je stejný, proto je spojené.

### Slova uvnitř delších slov

![Kolo na f57v; slova, která stojí samostatně a zároveň uvnitř delšího slova, podbarvená a spojená čarou](images/teorie/f57v_kolo_slova_v_slovech.jpg)

Krátké slovo je tu položka o dvou a více znacích, která na kole stojí i sama; delší slovo je jiná položka prstenců 1, 3 a 4, nápis středu nebo `dairal`, která ji obsahuje jako souvislý úsek znaků. U delšího slova je podbarvená jen část, kde krátké slovo leží, a čára vede k nejbližšímu místu, kde krátké slovo stojí samo. Jedno krátké slovo má jednu barvu: `as` růžová, `aiin` zelená, `dal` oranžová, `daiin` tyrkysová, `daram` žlutá, `kedar` černá.

`ar` leží uvnitř šestnácti slov a `dar` uvnitř šesti; každé má vlastní obrázek, jinak by se čáry slily.

Od 2. 11. 2026 `dar` samo nestojí, takže jeho obrázek níž je ještě na čtení do té doby a nový se nekreslí. Tabulka a body pod ní jsou taky z té doby; na novém čtení z tabulky vypadá řádek `dar`, `ar` má 2 / 15 (bez `dar` na čtvrtém prstenci) a přibývá `as` (prstenec 4, 169°) uvnitř `dydas` (prstenec 1, 277°), 1 / 1. Krátkých slov je pořád sedm, dvojic 29, z toho 15 na `ar`. První dva obrázky už jsou na novém čtení.

![Kolo na f57v; kde všude stojí ar uvnitř delšího slova](images/teorie/f57v_kolo_slova_v_slovech_ar.jpg)

![Kolo na f57v; kde všude stojí dar uvnitř delšího slova](images/teorie/f57v_kolo_slova_v_slovech_dar.jpg)

| krátké slovo | kde stojí samostatně (prstenec, úhel) | ve kterých delších slovech (slovo, prstenec nebo střed, úhel) | počet: samostatně / v delších slovech |
|---|---|---|---|
| `ar` | prstenec 1, 340°; prstenec 4, 90° | `sar` (prstenec 1, 73°); `karody` (prstenec 1, 186°); `daram` (prstenec 1, 215°); `qokar` (prstenec 1, 230°); `dkedar` (prstenec 3, 61°); `aros` (prstenec 3, 80°); `kedar` (prstenec 3, 218°); `daro` (prstenec 3, 285°); `dar` (prstenec 4, 168°); `teodar` (prstenec 4, 194°); `otodaram` (střed, 60°); `oparairdly` (střed, 135°); `otardaly` (střed, 271°); `aralarar` (střed, 57°, 3×); `okear` (střed, 227°); `arkaldy` (střed, 331°) | 2 / 16 |
| `aiin` | prstenec 3, 260°; prstenec 4, 343° | `opaiin` (prstenec 1, 172°); `saiin` (prstenec 1, 303°); `daiin` (prstenec 3, 311°); `chedaiin` (prstenec 3, 116°); `daiin` (prstenec 3, 249°) | 2 / 5 |
| `dal` | prstenec 1, 179°; prstenec 3, 227° | `ddal` (prstenec 1, 83°); `deeodal` (prstenec 3, 166°); `otodal` (prstenec 4, 219°); `olkeedal` (střed, 220°); `otardaly` (střed, 288°) | 2 / 5 |
| `dar` | prstenec 4, 166° | `daram` (prstenec 1, 214°); `dkedar` (prstenec 3, 60°); `kedar` (prstenec 3, 216°); `daro` (prstenec 3, 284°); `teodar` (prstenec 4, 192°); `otodaram` (střed, 59°) | 1 / 6 |
| `daiin` | prstenec 3, 310°; prstenec 3, 248° | `chedaiin` (prstenec 3, 114°) | 2 / 1 |
| `daram` | prstenec 1, 216° | `otodaram` (střed, 62°) | 1 / 1 |
| `kedar` | prstenec 3, 214° | `dkedar` (prstenec 3, 58°) | 1 / 1 |

- **Krátkých slov je sedm a dvojic „krátké slovo, delší slovo“ 35,** z toho 16 připadá na `ar`. `dairal` není v žádné, ani jako krátké, ani jako delší slovo.
- **Slova do sebe zapadají v řetězech:** `ar` leží v `dar`, `dar` v `kedar` a v `daram`, `kedar` v `dkedar` a `daram` v `otodaram`. Stejně `aiin` v `daiin` a `daiin` v `chedaiin`.
- **Šest z osmi nápisů středu obsahuje `ar`** (`otodaram`, `oparairdly`, `otardaly`, `arkaldy`, `okear` z nápisu `ocfhor okear` a `aralarar`, ten třikrát); nemají ho `olkeedal` a `okeely`.
- **Meze.** Poloha podbarvené části uvnitř slova je odhad úměrný pořadí znaků, ne měření inkoustu. Čára vede jen k nejbližšímu samostatnému výskytu; kde jdou dvě čáry téže barvy skoro stejným směrem, překrývají se. `ar` v prvním prstenci čtu jako značku. Proti náhodě nic z toho změřené není: `ar` je v celém rukopisu běžná koncovka a běžné slovo.

Rozdělení kola na čtyři čtvrtiny a čára nakreslená na začátku jsou [u středu](#ctyri-ctvrtiny-a-cara-na-zacatku); hranice čtvrtin se v oddílech níž berou odtamtud.

### Čáry ze středu skrz nápisy

Námět Indyho: protáhnout čáru ze středu kola skrz každý ze čtyř nápisů psaných paprskem až na okraj.

![Kolo na f57v s čarami vedenými ze středu skrz čtyři nápisy psané paprskem](images/teorie/f57v_kolo_cary_z_napisu.jpg)

Plná čára vede přesně ze středu kola středem inkoustu nápisu a dál na okraj. Čárkovaná je osa slova samého, tedy směr, kterým je slovo napsané; ta středem kola projít nemusí. Barva je barva čtvrtiny, ve které nápis leží. „Míjí střed o“ je v bodech skenu.

| nápis | čára | úhel u nápisu | úhel na okraji | míjí střed o | řada | prstenec 1 | prstenec 3 | prstenec 4 |
|---|---|---|---|---|---|---|---|---|
| `aralarar` | ze středu skrz střed slova | 57.2° | 57.2° | 0 | 3. místo 2. čtvrtiny, `d` | `sh` | `dkedar` | `x` |
| `aralarar` | osa slova | 58.5° | 59.6° | 5 | mezera | mezera | `dkedar` | mezera |
| `okeely` | ze středu skrz střed slova | 134.6° | 134.6° | 0 | mezera | `dkals` | `chety` | mezera |
| `okeely` | osa slova | 135.8° | 142.7° | 23 | mezera | mezera | mezera | mezera |
| `ocfhor okear` | ze středu skrz střed slova | 225.5° | 225.5° | 0 | 3. místo 4. čtvrtiny, `d` | `qokar` | `dal` | mezera |
| `ocfhor okear` | osa slova | 226.3° | 236.2° | 45 | 5. místo 4. čtvrtiny, `v` | `okal` | `172` | `sheky` |
| `arkaldy` | ze středu skrz střed slova | 327.2° | 327.2° | 0 | mezera | `soeos` | mezera | `m` |
| `arkaldy` | osa slova | 326.8° | 316.6° | 45 | mezera | `saly` | `otey` | mezera |

- **Plné čáry končí na 57°, 135°, 226° a 327°.** `aralarar` i `ocfhor okear` protnou v řadě třetí místo, znak `d`, jedna ve druhé a druhá ve čtvrté čtvrtině. `okeely` padne do mezery mezi druhou a třetí čtvrtinou, tedy na hranici. `arkaldy` padne do mezery mezi čtvrtým a pátým místem první čtvrtiny.
- **Protější čáry neleží v jedné přímce:** `aralarar` s `ocfhor okear` svírají 168° a `okeely` s `arkaldy` 167°.
- **Přesně od středu je napsaný jen `aralarar`** (osa míjí střed o 5 bodů). Osy ostatních tří ho míjejí o 23 až 45 bodů a na okraji končí o 8° až 11° jinde než plná čára: `okeely` na 143° a `ocfhor okear` na 236°, obě stočené po směru hodin, `arkaldy` na 317°, stočená proti směru.
- **Meze.** Střed inkoustu je jistý asi na stupeň. Osa krátkého slova jen na několik stupňů: do inkoustu se u `okeely` plete obrys růžice a u všech smyčky vysokých znaků, a bez ořezu vyšly osy o 3° až 5° jinak. Na okraji kola je to chyba jednoho místa řady. Kolik shod by daly čtyři čáry vedené náhodně, změřené není.

#### Čáry, které projdou stejným znakem a nápisy zároveň

Otázka RemoteFox: dá se to udělat tak, aby čáry byly zhruba v pravých úhlech a zároveň prošly stejnými písmeny? Dá, když čáry nevycházejí přesně ze středu kružnic a když nemusejí svírat přesně 90°.

![Kolo na f57v; čtyři čáry z jednoho bodu, každá skrz nápis své čtvrtiny a skrz znak d na třetím místě řady](images/teorie/f57v_kolo_cary_jednim_znakem.jpg)

Pro každé místo řady jsem vedla čtyři čáry, v každé čtvrtině jednu: od znaku na tom místě středem inkoustu nápisu, který v té čtvrtině leží. Tabulka říká, jestli se ty čtyři čáry sejdou v jednom bodě.

| místo | znak | společný bod: bodů od středu, směr | čáry ho míjejí o (bodů skenu, 1. až 4. čtvrtina) | úhly mezi sousedními čarami |
|---|---|---|---|---|
| 1 | `o` | 44, 54° | 41, 42, 37, 34 | 100°, 93°, 83°, 85° |
| 2 | `l` | 41, 55° | 23, 24, 20, 20 | 100°, 92°, 81°, 87° |
| 3 | `d` | 40, 57° | 1, 1, 1, 2 | 100°, 92°, 78°, 90° |
| 4 | `r` | 36, 67° | 24, 23, 21, 19 | 98°, 92°, 79°, 91° |
| 5 | `v` | 33, 76° | 44, 44, 38, 38 | 97°, 92°, 79°, 92° |
| 6 | `x` | 30, 76° | 69, 68, 57, 60 | 97°, 91°, 78°, 94° |
| 7 | `k` | 29, 84° | 91, 92, 74, 81 | 97°, 91°, 78°, 95° |
| 8 | `m` | 25, 92° | 107, 108, 88, 98 | 96°, 91°, 78°, 95° |
| 9 | `f` | 23, 107° | 125, 134, 103, 121 | 96°, 90°, 80°, 93° |
| 10 | `169v` | 17, 116° | 145, 152, 121, 143 | 95°, 90°, 81°, 95° |
| 11 | `t` | 10, 131° | 161, 168, 138, 163 | 92°, 90°, 82°, 96° |
| 12 | `s?` | 3, 166° | 171, 179, 152, 182 | 90°, 89°, 85°, 96° |
| 13 | `170` | 4, 24° | 184, 188, 159, 198 | 90°, 87°, 85°, 98° |
| 14 | `171` | 9, 41° | 197, 197, 162, 212 | 91°, 84°, 86°, 99° |
| 15 | `y` | 10, 43° | 204, 204, 166, 220 | 92°, 83°, 87°, 98° |
| 16 | `e` | 15, 56° | 210, 203, 164, 226 | 92°, 81°, 86°, 101° |
| 17 | `172` | 17, 65° | 213, 202, 163, 229 | 90°, 82°, 85°, 103° |

- **U třetího místa řady, znaku `d`, se čtyři čáry sejdou v jednom bodě na 1 až 2 body skenu.** U sousedních míst se míjejí o 20 a víc, dál po řadě o desítky až stovky.
- **Ten bod leží 40 bodů od středu kružnic, směrem k nápisu `aralarar`** (57°); poloměr řady je 925 bodů.
- **Úhly mezi sousedními čarami jsou 100°, 92°, 78° a 90°,** tedy kříž, ale ne pravoúhlý.
- **Meze.** Střed znaku a střed nápisu znám na několik bodů, takže shoda na 1 až 2 body je lepší než měření samo; poctivě je to „v mezích měření“. Že se čáry u nějakého místa na začátku řady skoro sejdou, plyne už z toho, kde nápisy leží; že to vyjde přesně na znak, a ne mezi dva, je náhoda asi jedna ku pěti. Je to konstrukce, která jde udělat, ne důkaz, že ji písař udělal.

Dvě další věci z téhož počítání. Přímky vedené rovnou dvojicí protějších nápisů jsou na sebe kolmé a obě končí u druhého a čtvrtého místa řady, tedy těsně z obou stran vedle `d`:

| přímka | konec v 1. nebo 2. čtvrtině | konec ve 3. nebo 4. čtvrtině |
|---|---|---|
| nápisy 1. a 3. čtvrtiny | 322.8°, nejblíž 4. místo 1. čtvrtiny `r` (-1.9°) | 140.3°, nejblíž 2. místo 3. čtvrtiny `l` (-0.2°) |
| nápisy 2. a 4. čtvrtiny | 52.8°, nejblíž 2. místo 2. čtvrtiny `l` (+1.3°) | 230.0°, nejblíž 4. místo 4. čtvrtiny `r` (-1.2°) |

Svírají 89,8° a kříží se 30 bodů od středu kola.

A řada sama je do kříže rozvržená, jen ne kolem středu kružnic. Přímka tímtéž místem řady v první a třetí čtvrtině a přímka tímtéž místem ve druhé a čtvrté svírají u všech sedmnácti míst 86° až 90° a kříží se 55 až 108 bodů pod středem kružnic. Kříž s rameny po 90° vedený přímo ze středu kružnic naopak stejným místem ve všech čtyřech čtvrtinách neprojde, protože čtvrtiny nejsou stejně široké.

| místo | znak | úhel mezi přímkami | kříží se: bodů od středu, směr |
|---|---|---|---|
| 1 | `o` | 88.8° | 76, 181° |
| 2 | `l` | 89.8° | 86, 176° |
| 3 | `d` | 89.1° | 100, 177° |
| 4 | `r` | 88.4° | 94, 179° |
| 5 | `v` | 87.9° | 90, 180° |
| 6 | `x` | 87.3° | 103, 180° |
| 7 | `k` | 87.0° | 106, 187° |
| 8 | `m` | 86.6° | 99, 190° |
| 9 | `f` | 87.3° | 93, 199° |
| 10 | `169v` | 86.8° | 86, 201° |
| 11 | `t` | 86.0° | 73, 202° |
| 12 | `s?` | 86.3° | 55, 194° |
| 13 | `170` | 86.3° | 63, 185° |
| 14 | `171` | 87.1° | 80, 186° |
| 15 | `y` | 87.6° | 82, 194° |
| 16 | `e` | 87.3° | 101, 193° |
| 17 | `172` | 85.8° | 108, 198° |

### Čáry ze středu do každého `v`

Znak `v` kniha v textu nepoužívá ([rámeček u řady](#druhy-prstenec-rada-sedmnacti)). Tady je čára ze středu kola do každého ze čtrnácti `v`, znak sám je v kroužku. Růžově `v` na pátém místě řady, fialově `v` u znaku 169, zeleně `v` jako značka mezi slovy.

![Kolo na f57v s čarou ze středu do každého znaku v](images/teorie/f57v_kolo_cary_do_v.jpg)

| č. | prstenec | položka | co to je | úhel |
|---|---|---|---|---|
| 1 | 1 | `v` | značka | 309.1° |
| 2 | 1 | `vs` | značka | 333.4° |
| 3 | 1 | `v` | značka | 196.3° |
| 4 | 2 | `v` | řada sedmnácti | 329.8° |
| 5 | 2 | `169v` | u znaku 169 | 358.0° |
| 6 | 2 | `v` | řada sedmnácti | 65.2° |
| 7 | 2 | `169v` | u znaku 169 | 91.4° |
| 8 | 2 | `v` | řada sedmnácti | 155.0° |
| 9 | 2 | `169v` | u znaku 169 | 181.9° |
| 10 | 2 | `v` | řada sedmnácti | 235.5° |
| 11 | 2 | `169v` | u znaku 169 | 261.8° |
| 12 | 3 | `vo` | značka | 174.8° |
| 13 | 3 | `v` | značka | 294.0° |
| 14 | 4 | `v` | značka | 307.1° |

Na jednom paprsku: 1 a 14 (2.0°).

Na jedné přímce přes střed: 2 a 8 (1.6° od přímky).

- **`v` u znaku 169 stojí na osách listu:** nahoře (358°), vpravo (91°) a dole (182°), do dvou stupňů přesně; čtvrté, vlevo, je o osm stupňů vedle (262°). Skoro tam, kde hlavy postav středu (12°, 93°, 182°, 270°).
- **Čtyři ze šesti značek `v` stojí u začátku prstenců,** mezi 294° a 333°: první položka prvního prstence, druhá položka čtvrtého, poslední položka třetího (těsně před nakreslenou čarou) a `vs` v prvním. Zbylé dvě jsou dole (175° a 196°).
- **`v` na začátku prvního a čtvrtého prstence leží na jednom paprsku** (309° a 307°).
- **Dvojic na jednom paprsku a na jedné přímce přes střed je tolik, kolik dá náhoda:** z 91 dvojic se do tří stupňů čeká asi jedna a půl od každého druhu, vyšla jedna a jedna.
- **Meze.** U `169v`, `vs` a `vo` je úhel `v` odhad podle pořadí znaků v položce, ne měření inkoustu. „Osy listu“ jsou osy skenu; o kolik je list na skenu pootočený, jsem neměřila.

### Loukotě: co leží pod kterým znakem řady

![Kolo na f57v s loukotí vedenou každým znakem řady sedmnácti](images/teorie/f57v_kolo_loukote.jpg)

Každým ze 68 znaků řady vede paprsek od čtvrtého prstence ven k prvnímu, v barvě své čtvrtiny (první růžová, druhá zelená, třetí oranžová, čtvrtá tyrkysová). Přes inkoust řady samé je vynechaný. Loukoť položku protíná, když střed znaku řady leží mezi začátkem a koncem jejího inkoustu.

| prstenec | na značku | z toho na tentýž znak, jaký má řada | na slovo | do mezery |
|---|---|---|---|---|
| 1 | 9 | 0 (žádný) | 41 | 18 |
| 3 | 9 | 0 (žádný) | 37 | 22 |
| 4 | 24 | 3 (`l`, `r`, `d`) | 21 | 23 |

- **Jednomu znaku řady neodpovídá jedna věc pod ním.** V prvním a třetím prstenci padne loukoť nejčastěji na slovo (41 a 37 z 68) a totéž slovo protnou dvě až pět loukotí za sebou (`teodar` pět, `otodal` pět přes hranici čtvrtin); asi třetina loukotí padne do mezery (18 až 23 z 68).
- **Ve čtvrtém prstenci padne na jednotlivý znak 24 loukotí z 68 a jen třikrát je to tentýž znak, jaký má řada:** `l` a `r` v první čtvrtině, `d` ve třetí.
- **Stejné místo řady nedá ve dvou čtvrtinách stejnou položku ani jednou,** v žádném ze tří prstenců.
- Že prstence proti sobě zarovnané nejsou, vyšlo už z měření ([zápis](remotefox_analyza_kola_pokusy.md#je-f57v-nakres-kotouce-na-kterem-se-proti-znacce-cte-slovo), I24); tady je to znak po znaku.

**1. čtvrtina**

| místo | znak řady | úhel | prstenec 1 | prstenec 3 | prstenec 4 |
|---|---|---|---|---|---|
| 1 | `o` | 309° | `v` | `daiin` | · |
| 2 | `l` | 314° | `saly` | `daiin` | `l` |
| 3 | `d` | 319° | `saly` | `otey` | · |
| 4 | `r` | 325° | `soeos` | `otey` | `r` |
| 5 | `v` | 330° | `soeos` | `ofchey` | `m` |
| 6 | `x` | 336° | `vs` | `ofchey` | · |
| 7 | `k` | 341° | `ar` | `ofchey` | `aiin` |
| 8 | `m` | 345° | `okees` | `shes` | `aiin` |
| 9 | `f` | 350° | `okees` | `shes` | · |
| 10 | `169v` | 357° | · | `o` | `d` |
| 11 | `t` | 4° | `soefchees` | `d` | `170` |
| 12 | `s?` | 10° | `l` | `okeeod` | `e` |
| 13 | `170` | 17° | `sos` | `okeeod` | `f` |
| 14 | `171` | 24° | `okey` | `l` | `s` |
| 15 | `y` | 30° | · | · | · |
| 16 | `e` | 35° | · | `lkeeol` | `l` |
| 17 | `172` | 42° | `o` | `lkeeol` | · |

**2. čtvrtina**

| místo | znak řady | úhel | prstenec 1 | prstenec 3 | prstenec 4 |
|---|---|---|---|---|---|
| 1 | `o` | 47° | `rkedam` | · | `k` |
| 2 | `l` | 52° | `rkedam` | `dkedar` | · |
| 3 | `d` | 57° | `sh` | `dkedar` | `x` |
| 4 | `r` | 61° | · | `dkedar` | `l` |
| 5 | `v` | 65° | `ofol` | · | · |
| 6 | `x` | 71° | `sar` | `yf` | `r` |
| 7 | `k` | 76° | · | · | `171` |
| 8 | `m` | 79° | `ddal` | `aros` | `171` |
| 9 | `f` | 85° | `ddal` | `aros` | `171` |
| 10 | `169v` | 90° | `yty` | · | `ar` |
| 11 | `t` | 95° | · | · | · |
| 12 | `s?` | 100° | · | · | `o` |
| 13 | `170` | 106° | `daiir` | `chedaiin` | `s?` |
| 14 | `171` | 114° | `otey` | `chedaiin` | `y` |
| 15 | `y` | 121° | · | · | `t` |
| 16 | `e` | 126° | `dshdy` | `k` | · |
| 17 | `172` | 131° | · | `chety` | · |

**3. čtvrtina**

| místo | znak řady | úhel | prstenec 1 | prstenec 3 | prstenec 4 |
|---|---|---|---|---|---|
| 1 | `o` | 136° | `dkals` | `chety` | `s` |
| 2 | `l` | 141° | `dkals` | `chety` | · |
| 3 | `d` | 146° | `oty` | · | `d` |
| 4 | `r` | 151° | `pchchy` | · | · |
| 5 | `v` | 155° | `pchchy` | `deeodal` | · |
| 6 | `x` | 160° | `a` | `deeodal` | · |
| 7 | `k` | 166° | · | `deeodal` | `as` |
| 8 | `m` | 170° | `opaiin` | · | `as` |
| 9 | `p` | 175° | · | `vo` | `teodar` |
| 10 | `169v` | 181° | · | · | `teodar` |
| 11 | `t` | 186° | `karody` | `tchor` | `teodar` |
| 12 | `s?` | 191° | `karody` | `tchor` | `teodar` |
| 13 | `170` | 195° | · | `tchor` | `teodar` |
| 14 | `171` | 201° | · | `sh` | · |
| 15 | `y` | 207° | `okeey` | · | `otodal` |
| 16 | `e` | 211° | · | `kedar` | `otodal` |
| 17 | `172` | 217° | `daram` | `kedar` | `otodal` |

**4. čtvrtina**

| místo | znak řady | úhel | prstenec 1 | prstenec 3 | prstenec 4 |
|---|---|---|---|---|---|
| 1 | `o` | 221° | · | · | `otodal` |
| 2 | `l` | 223° | `qokar` | · | `otodal` |
| 3 | `d` | 227° | `qokar` | `dal` | · |
| 4 | `r` | 231° | `qokar` | · | `sheky` |
| 5 | `v` | 236° | `okal` | `172` | `sheky` |
| 6 | `x` | 239° | · | · | `sheky` |
| 7 | `k` | 244° | `okal` | `daiin` | · |
| 8 | `m` | 248° | `d` | `daiin` | · |
| 9 | `p` | 255° | `l` | · | `oteeody` |
| 10 | `169v` | 261° | `shkeal` | `aiin` | `oteeody` |
| 11 | `t` | 267° | `shkeal` | · | `oteeody` |
| 12 | `s?` | 273° | `dydas` | `otal` | `x` |
| 13 | `170` | 279° | `dydas` | · | · |
| 14 | `171` | 285° | · | `daro` | `l` |
| 15 | `y` | 291° | `sher` | · | · |
| 16 | `e` | 294° | `sher` | `v` | · |
| 17 | `172` | 299° | `saiin` | · | · |

### Čáry ze středu do znaků, které jsou jen na kole

Totéž co u [`v`](#cary-ze-stredu-do-kazdeho-v) pro čtyři znaky psané číslem. Růžově výskyty v řadě sedmnácti, zeleně výskyt mimo řadu.

**Znak 171**

![Kolo na f57v s čarou ze středu do každého znaku 171](images/teorie/f57v_kolo_cary_do_171.jpg)

Čtyřikrát v řadě a popáté ve čtvrtém prstenci, kde leží pod znakem `m` řady.

**Znak 169**

![Kolo na f57v s čarou ze středu do každého znaku 169](images/teorie/f57v_kolo_cary_do_169.jpg)

Jen v řadě, čtyřikrát, pokaždé těsně u `v`.

**Znak 170**

![Kolo na f57v s čarou ze středu do každého znaku 170](images/teorie/f57v_kolo_cary_do_170.jpg)

Čtyřikrát v řadě a popáté ve čtvrtém prstenci nahoře, kde leží pod znakem `t` řady, hned vedle `169v`.

**Znak 172**

![Kolo na f57v s čarou ze středu do každého znaku 172](images/teorie/f57v_kolo_cary_do_172.jpg)

Čtyřikrát v řadě a popáté ve třetím prstenci, kde leží přesně pod znakem `v` řady: jeden znak, který je jen na kole, pod druhým.

## Sémantické teorie

Oddíly výš říkají, kde co na kole stojí. Tady jsou teorie o tom, co znaky a slova kola znamenají: dvě o znaku `v`, jedna o tom, čím je psané kolo samo, a jedna o tom, že kolo jsou dvě kola. Jsou to hypotézy, obrázky a výčty k nim; u `v` není proti náhodě změřeno nic, třetí je změřená s kontrolami a prošla oponenty, čtvrtá stojí na kresbě z listu naproti a na rozměrech kola.

### `v` jako šipka

> ?? **RemoteFox, hypotéza:** `v` není písmeno. Je to šipka: stříška, která ukazuje z kola ven.
>
> **Proč:** `v` je v celém rukopisu použité jen tady, na tomhle kole.

V běžném textu knihy je jediné podobné místo, `vor` na f3r; z jednoho výskytu nejde říct, jestli je to `v`, nebo nedotažený jiný znak ([zápis](remotefox_analyza_kola_pokusy.md#stoji-znak-v-jinde-nez-na-kole)).

Každé `v`, které na kole stojí samo, je v kroužku. Ze středu jím vede čára až k okraji a za jeho popiskem je šipka směrem ven. Zeleně tři `v`, která stojí jako značka mezi slovy, růžově `v` na pátém místě řady v každé čtvrtině. Oranžově s otazníkem tři `v`, která stojí v páru se znakem (`vs` nahoře, `v` před `r` dole, `vo` ve třetím prstenci): ta se jako šipka neuvažují a čáru ani šipku nemají.

![Kolo na f57v: každé samostatně stojící v v kroužku, ze středu jím vede čára k okraji a za ním je šipka směrem z kola ven; tři v v páru se znakem jsou v oranžovém kroužku s otazníkem](images/teorie/f57v_v_sipky.jpg)

Čtyřikrát `169v` v řadě označené není: tam `v` stojí u znaku 169 ([všech čtrnáct `v` kola](#cary-ze-stredu-do-kazdeho-v)).

- **Samostatných `v` je sedm ze čtrnácti:** tři značky a čtyři místa řady.
- **Špičkou ven míří každé `v`,** protože všechny prstence jsou psané hlavami písmen od středu. Směr sám tedy jedno `v` od druhého neodliší; liší se tím, co na jeho čáře leží dál.
- **Všechny tři značky `v`, které stojí samy, jsou u začátku prstenců, do patnácti stupňů od sebe,** a jejich čáry jdou ven jedním svazkem:
  - `v` na začátku prvního prstence stojí přímo pod prvním znakem slova `dairal`, které je vně kola; šipka na obrázku končí v jeho inkoustu ([rámeček níž](#dairal-jako-vsuvka)).
  - `v` ve čtvrtém prstenci (mezi `o` a `l`) jde přes `daiin`, první slovo třetího prstence, a dál mezerou, kterou řada i první prstenec začínají.
  - `v` na konci třetího prstence jde přes `e` řady a slovo `sher` prvního prstence.
- **Čáry z `v` řady** jdou přes slova `soeos`, `ofol`, `pchchy` a `okal` prvního prstence. Nic společného na nich nevidím.
- **U `v` čtvrtého prstence přepis váhá:** zapisuje ho `[v:a]`, tedy „`v`, možná `a`“. Je to jediné `v` kola, u kterého přepis jiné čtení nabízí. Jedna ze tří značek ve svazku u začátku prstenců tedy může být `a`.

![Začátek čtvrtého prstence f57v s naším čtením nad znaky: o, v, l, r, m, aiin](images/teorie/f57v_v_ctvrty_prstenec.jpg)

Na výřezu je to druhý znak zleva: oblouček otevřený dolů, bez smyčky, kulatější než stříška pod `dairal`. `a` ve slově `aiin` vpravo smyčku má. Od oka (moje čtení) je to tedy `v`, ne `a`; měřené to není.

Teorie, které se k šipce vážou:

- **Skok mezi prstenci** (RemoteFox; [spoj prstenců 1 a 3](#spoj-prstencu-1-a-3)). Třetí prstenec končí `v` a první jím začíná: `v` říká, že se čte dál v jiném prstenci.
- **Zobáček, který ukazuje na slovo nad sebou,** a `v` jako oddělovač skupin znaků řady (RemoteFox; oba rámečky jsou u [řady sedmnácti](#druhy-prstenec-rada-sedmnacti)).
- **Index jako ukazatel** ([pracovní stránka](remotefox_analyza_spojeni_dokumentu.md#kolo-je-desifrovaci-pomucka-jak-ji-pouzit)). U Albertiho je index znak jednoho kotouče, který se staví pod znak druhého. Na kole stojí `v` na začátku prvního a čtvrtého prstence a na konci třetího, tedy u nakreslené čáry začátku. Zkoušeno zčásti (pokusy 5 a 6 tamtéž).

Skript `scripts/figures/f57v_v_arrows_figure.py`, výpis `data/results/2026-10-09_f57v_v_arrows_figure/f57v_v_arrows_figure_run.txt`.

### `dairal` jako vsuvka

> ?? **RemoteFox, hypotéza:** `dairal` je vsuvka. Slovo vně kruhu není začátek ani slovo „venku“: písaři se do prstence nevešlo, napsal ho nad prstenec a ukázal na něj stříškou „^“, kterou přepisujeme `v`. Prstenec by se pak četl `saiin`, `dairal`, `saly`.
>
> ![Začátek prvního prstence f57v: slovo dairal vně kola v rámečku, pod ním v v kroužku a šipka od slova k v](images/teorie/f57v_dairal_vsuvka.jpg)

Sedí k tomu, že `v` stojí přímo pod prvním znakem `dairal`. Neověřeno: jestli v prstenci místo opravdu chybí.

**Co k tomu říká kniha** ([pokus 26](remotefox_analyza_spojeni_dokumentu.md#pokus-26-pravidlo-svu-jako-dane-jak-ho-kolo-rika-a-co-po-nem-zbude), 10. 10. 2026). `dairal` stojí mimo kolo čtyřikrát ([výš](#kde-stoji-dairal)); dívala jsem se, co má vedle sebe.

![Nahoře výřez kola kolem čáry začátku s přepisem: venku dairal, první prstenec končí sher saiin a začíná v saly, třetí prstenec končí daro v a začíná daiin otey. Dole levá část řádků f86v6.36 až 42 ze skenu s čísly řádků 36, 40 a 42 na okraji](images/teorie/sev_kola_na_f86v6.jpg)

- **Před `dairal` stojí jednou `saii`:** text v kruhu f67v1.27 je celý `okeeodaiin saii dairal`. Na kole stojí před `dairal` `saiin`. To sedí s první půlkou čtení (`saiin`, `dairal`).
- **Za `dairal` stojí jednou `daiin`,** první slovo třetího prstence: řádek f86v6.36 začíná `dairal daiin qokar`. `saly` za ním v knize nestojí nikde; na f66r.68 stojí `aly` před ním (`dair aly dairal`).
- Podle knihy by tedy vsuvka vedla spíš do třetího prstence (`saiin`, `dairal`, `daiin`) než zpátky na začátek prvního (`saiin`, `dairal`, `saly`). Oba spoje jsou podle tabulky švu: po `-n` i po `-l` píše text před `a` nejčastěji `d` (49 a 61 %).
- **Na téže stránce stojí o pár řádků níž další dva kusy kola:** řádek 40 začíná `daiin ar qotal` (třetí prstenec končí `daiin aiin otal`) a řádek 42 má `qokain otal otal` (první prstenec `qokar okal okal`). Slova stránky rozdaná znovu mezi její řádky dají začátky řádků 36 a 40 naráz v žádném z 5000 rozdání.
- **Co proti:** jsou to čtyři výskyty a dva z nich mají sousedy jiné (f66r.68 `dairal dolarshy`, f115v.39 `dairal chain`). `daiin` je 2,3 % slov knihy a za jedním ze čtyř `dairal` vyjde náhodou v 6 až 8 % případů. Řádky 34 až 44 stránky f86v6 jsou ze slov jako `qokain` a `otal` udělané, takže řada z řádku 42 tam vzniká i bez kola.

**K čáře začátku** ([pokus 27](remotefox_analyza_spojeni_dokumentu.md#pokus-27-sedm-pravidelnosti-textu-hledanych-na-kole-a-ctyri-postupy-jak-pomucku-pouzit), hypotéza 1, 11. 10. 2026). Všech pět slov, která se čáry začátku dotýkají (`saiin`, `saly`, `daiin`, `daro` a `dairal`), je `d` nebo `s` a potom `a`. To jsou znaky, které kniha dává slovu na `a`, když jím začíná řádek: `aiin` řádek nezačíná nikdy (0 ze 459), `daiin` 157krát z 816 a `saiin` 56krát ze 120; `air` nikdy (0 ze 64), `dair` 26krát z 93. `dairal` je pak `airal` psané jako první slovo řádku, a stejně jsou psaná slova po obou stranách vsuvky. Rozdaná slova dají takové oba konce obou prstenců asi jednou ze 740; že se dívám právě na slova u čáry, jsem ale vybrala až po prohlédnutí. Přepočet: z devíti kruhových textů knihy, které začínají slovem na `a`, má `d` nebo `s` vpředu osm; pro dva konce u čáry (`saiin`, `daro`) kniha obdobu nemá.

### `v` jako proměnná

> ?? **RemoteFox, hypotéza:** `v` je proměnná, něco jako `?` nebo `*` v regexu. `v` `r` by pak znamenalo „cokoliv a potom `r`“.

Tři `v`, která stojí v páru se znakem, vyříznutá ze skenu se sousedy, postavená svisle a ve stejném měřítku. Nad výřezem je prstenec, úhel a co stojí před párem, v něm a za ním.

![Tři výřezy skenu f57v: páry vs, v r a vo se svými sousedy, s naším čtením nad znaky](images/teorie/f57v_v_sousede.jpg)

| kde | před | pár | za |
|---|---|---|---|
| první prstenec | `soeos` | `vs` | `ar`, `okees` |
| první prstenec, dole | `karody` | `v` `r` | `okeey` |
| třetí prstenec | `deeodal` | `vo` | `tchor` |

- **Znak za `v` je pokaždé jiný:** `s`, `r` a `o`. Čtené jako vzorec jsou to tři různé vzorce, ne jeden opakovaný.
- **Jako „cokoliv končící tím znakem“ mají dva z nich na kole z čeho vybírat.** Z 55 slov prstenců 1, 3 a 4 končí na `s` 8 slov a na `r` 10; začíná na `s` 6 a na `r` jedno.
- **`vo` jde opačně:** na `o` končí 2 slova, začíná jím 15. To místo navíc nemusí být `v` a `o`: stříška a malá smyčka tam vypadají jako díly znaku 169 v obráceném pořadí ([číslované znaky](#cislovane-znaky-na-listu-a-na-kole)).
- **Slova s tím koncem má vedle sebe jen `vs`:** před ním stojí `soeos`, dvě položky za ním `okees`. U `v` `r` je nejbližší slovo na `r` až `qokar`, o tři položky dál.

> ?? **RemoteFox, hypotéza:** Nebo je `v` v páru nějak zkažené `a`. U `vs` `ar` by se nabízelo spíš `as` `ar`.

| pár | čtený s `a` | v knize slovo samo | v knize končí slovo | na kole jako položka |
|---|---|---|---|---|
| `vs` | `as` | 11krát | 65krát | ne |
| `v` `r` | `ar` | 403krát | 2 790krát | první a čtvrtý prstenec |
| `vo` | `ao` | nikdy | jednou | ne |

- **U `v` `r` to dá běžné slovo,** které kolo jako položku už má. První prstenec by pak měl `ar` třikrát: `ar` za `vs`, `a` `r` před `opaiin` a tohle před `okeey`.
- **`as` `ar` by byl týž konec ve dvou podobách vedle sebe.** `s` a `r` jsou jeden koncový tah, na obloučku a na čárce ([zápis](remotefox_abeceda.md#znak-b-je-nejspis-n-za-behem-e)), a za `a` stojí skoro vždy `r`: `as` je v knize samo 11krát, `ar` 403krát.
- **U `vo` to nesedí:** `ao` kniha nepíše.
- **Stejnou záměnu připouští autor přepisu:** `v` čtvrtého prstence zapisuje `[v:a]` ([výřez výš](#v-jako-sipka)). To `v` ale v páru nestojí, je mezi `o` a `l`.
- **Tvar od oka, z výřezu výš:** `v` ve `vs` je otevřená stříška s háčkem u levé nožky, `a` v `ar` hned vedle má smyčku zavřenou. Neměřeno, z jednoho výřezu to rozhodnout nejde.

Počty jsou jen z kola a bez srovnání s náhodou; na `r` a `s` končí v celé knize slov hodně. `?` a `*` od sebe na kole odlišit nejde. Vzorec potřebuje text, na který se pouští, a ten neznáme: co by `vs` a `v` `r` vybíraly na listu f66r, zkoušeno není.

**Kolo samo ukazuje, co `v` `r` zastupuje** ([pokus 26](remotefox_analyza_spojeni_dokumentu.md#pokus-26-pravidlo-svu-jako-dane-jak-ho-kolo-rika-a-co-po-nem-zbude), 10. 10. 2026).

![Čtyři výřezy kola pod sebou, jeden na každou kopii řady: první prstenec a pod ním značky řady 170 a 171. Nad nimi stojí sos a okey, daiir a otey, značky v r a slovo okeey, dydas a značky o k](images/teorie/f57v_spoj_ctyrikrat.jpg)

První prstenec má nad značkami 170 a 171 ve všech čtyřech kopiích řady totéž: něco, co končí háčkem, a za tím `o` s vysokým znakem.

| kopie řady | co končí | co začíná |
|---|---|---|
| 1 | `sos` | `okey` |
| 2 | `daiir` | `otey` |
| 3 | `v` `r` | `okeey` |
| 4 | `dydas` | `o` `k` |

- **`v` `r` stojí tam, kde ostatní tři kopie mají slovo končící na `s` nebo `r`.** To je čtení „cokoliv a potom `r`“: kopie 1, 2 a 4 dávají příklad, kopie 3 vzorec.
- **Celé je to jedno pravidlo švu.** Po `-s` a po `-r` píše text před vysokým znakem nejčastěji `o` (51 % ze 121 dvojic a 58 % z 941). Sedí všechny čtyři spoje.
- **Ve čtvrté kopii je značkami napsaný naopak začátek** (`o` `k`), bez `v`.
- **Proti náhodě:** položky prvního prstence rozdané znovu mezi jeho místa dají `o` s vysokým znakem na tom místě ve všech čtyřech kopiích ve 45 rozdáních z 5000, a hned za položkou na `s` nebo `r` v žádném.
- **Co nesedí:** ve třetí kopii stojí `okeey` o místo dál, protože `v` `r` zabírá místo pod 170 i pod 171. A u `vs` to stejně nevyjde: na jeho místě (nad `x` a `k`) mají další kopie `sar` a `a` `r`, ne slovo končící na `s`. `vo` takové místo nemá.

Skript `scripts/archive/f57v_join_four_times_figure.py`, výpis `data/results/2026-10-10_f57v_join_four_times_figure/f57v_join_four_times_figure_run.txt`.

**Co stojí za `v` a za ostatními znaky, kterými kniha nepíše** ([pokus 27](remotefox_analyza_spojeni_dokumentu.md#pokus-27-sedm-pravidelnosti-textu-hledanych-na-kole-a-ctyri-postupy-jak-pomucku-pouzit), hypotéza 1, 11. 10. 2026; obrázek je u [značek jako příkladu pravidla](#znacky-a-slovo-jako-priklad-pravidla)). Slovo hned za takovým znakem je pokaždé psané jako první slovo řádku: `v` `saly`, `x` `deeodal`, `vo` `tchor`, 172 `daiin`, a za čárou začátku `daiin` a `dairal`. Šest slov ze šesti začíná na `d`, `s` nebo `t`; ze slov hned za značkou, kterou kniha píše, tak začínají 4 z 18. Čtené stejně jako skupiny značek (značka říká, čím končí to, co už stojí) by takový znak říkal „před slovem nestojí nic“. S „cokoliv“ se to nevylučuje: obojí říká, že na tom místě není určitý konec. Proti: je to šest slov, a u `v` `r` a `vs` stojí za `v` ještě značka, takže tam platí čtení výš. Přepočet: stojí to na dvou volbách. `x` kniha píše (34 slov mimo list s kolem), a `ar` čtvrtého prstence, které stojí těsně za znakem 171, znakem řádku nezačíná; s ním jako slovem je to 6 ze 7.

### Čím je psané kolo samo

> ?? **RemoteFox, otázka:** Pokud je celý text šifrovaný, čím je šifrovaná šifrovací pomůcka? Možná slova na ní šifrovaná nejsou. Nebo jsou šifrovaná stejně jako popisky?
>
> **Teorie:** Otevřeně psaná slova kola nejsou a jako běžný text knihy taky ne. Slova tří prstenců jsou psaná tak, jak kniha píše na stránky s kruhy; nápisy středu jako dlouhé popisky. „Stejně jako popisky“ tedy platí jen pro střed.

![Kolo na f57v se slovy podbarvenými podle toho, kolikrát stojí jinde v knize: modře víc než pětkrát, oranžově nejvýš pětkrát, červeně nikde](images/teorie/f57v_slova_jinde.jpg)

Modře slova, která kniha píše i jinde víc než pětkrát, oranžově nejvýš pětkrát, červeně slova, která stojí jen na kole. Jednotlivé znaky a značky jsou bez barvy. Z 65 slov kola stojí 42 i jinde v knize, mezi nimi nejčastější slova textu (`daiin`, `aiin`, `ar`, `dar`, `dal`; [tabulka](#bezna-slova)); na `q` začíná jediné, `qokar`. Od 2. 11. 2026 stojí místo `dar` čtvrtého prstence `as`; souhrn se tím nemění (65 slov, 31 / 11 / 23), `as` je taky modře.

Změřeno v noci na 10. 10. 2026 třemi měřeními; každé potom přepočítal oponent vlastním kódem a zkoušel ho shodit. Níž stojí znění, které po oponentech zbylo.

Co platí:

- **Otevřeně psané kolo není: jeho slova jsou stavěná jako slova knihy.** 41 slov z 65 jsou přímo slova knihy. Zbylých 24, která jinde nestojí, je stavěných jako slova, která kniha píše jednou: znak po znaku jsou stejně čekaná (3,39 bitu na krok; stejně nebo výš leží 12 % stejně velkých losů z odstavců, 67 % z popisků a 32 % z kruhů).
- **Kontrola to vidí.** Slova se zamíchanými znaky pozná test od čtvrtiny výš v 91 až 95 % případů. Latinu psanou znak za znak znaky rukopisu už při dvou třech slovech z 24 v 62 až 66 % případů a při šesti v 96 až 98 %. Mezi 24 slovy kola tedy nevyloučí dvě až pět slov bez stavby, šest skoro ano.

![Pět grafů, celé kolo a jeho čtyři části: kusy knihy jako tečky, slova cizích jazyků a slova se zamíchanými znaky jako křížky, kolo jako hvězda](images/teorie/f57v_slova_kola_a_neslova.png)

Každá tečka je kus knihy o stejném počtu slov, jako má kolo nebo jeho část; křížky jsou slova cizích jazyků psaná znaky rukopisu a slova se zamíchanými znaky; hvězda je kolo. Vodorovně je, jak čekaný je znak po znaku před ním, svisle podíl slov, která stojí i jinde v knize. Kolo leží mezi kusy knihy, daleko od křížků.

- **Jako odstavce rukou 1, 2, 3 a 5 psané není.** Tak daleko od odstavců jako kolo neleží žádný jejich kus o stejném počtu slov, v žádné z pěti podob korpusu, ani když se vezmou kusy se stejně vzácnými slovy. Pro tři prstence bez středu to platí skoro stejně: tak daleko leží nejvýš jeden kus ze sta. Ruka 1 je ta, které přepis kolo připisuje; ruka 5 psala zbytek archu.
- **Od souvislého textu stránek s kruhy ho odlišit nejde.** Jsou to odstavce ruky 4, 544 slov na deseti stránkách. Tři prstence (55 slov z 65) se čtou nejčastěji právě jako on.
- **Mezi popiskem, kruhem, paprskem a odstavcem ruky 4 se u prstenců rozhodnout nedá.** Co mají texty ruky 4 společné a co je dělí od ostatních rukou, kolo má. Co je dělí mezi sebou, na 55 slovech vidět není. První prstenec leží mezi odstavci a paprsky ruky 4, třetí je nejblíž jejím kruhům, u čtvrtého (sedm slov) není vyloučeno skoro nic.
- **Střed vychází jako dlouhé popisky.** Sedm slov z devíti začíná na `o`, žádné nemá lavici, a od odstavců se liší i při stejné vzácnosti slov. Kruh a paprsek u něj vyloučené nejsou.
- **Slova kola jsou psaná písmem textu.** Z řady sedmnácti je 58,9 % jejich znaků, stejně jako u kruhů (57,6 %) a u odstavců ruky 1 (58,0 %) a míň než u popisků (66,4 %).

Oprava prvního pohledu, který tu stál do 10. 10.:

- **Napsala jsem, že se kolo jako celek chová jako popisky. Pro prstence to neplatí.** Na stranu popisků táhne celek devět nápisů středu; tři prstence samy padají v textu, jak je psán, na stranu odstavce.
- **Podíl slov, která nestojí nikde jinde, prstence nerozhodne.** Mají jich 34 %: víc než odstavce (medián 14,6 %), a mezi kruhy jiných stránek (medián 24,0 až 25,5 %) a popisky (38,5 %).
- **Tvarem slov jsou prstence text kruhů, ne popisky.** Na `o` a vysoký znak začíná 27 % jejich slov proti 44 % u popisků, na `-y` končí 25 % proti 44 %.

Co je slabé:

- **Slova, která kniha nemá, stojí na prstencích 1 a 3 u skupin značek.** Hned před skupinou značek stojí 12krát z 21; tatáž slova rozdaná po prstenci znovu dají průměrně 7,35 a dvanáct nebo víc v 0,5 % případů, po opravě na šestnáct zkoušených pohledů ve 3,5 %. Hned za skupinou stojí 9krát z 21, značky aspoň z jedné strany má 15 takových slov ze 17 (2,7 %). Jestli stojí před značkami, nebo za nimi, test nerozliší.
- **Ten nález stojí na našem čtení.** Když se `vs`, `yf` a `vo` čtou jako slova, jak je vede přepis, je před značkami 9 slov z 18 a to dá rozdání v 17,4 % případů.

![Kolo na f57v: slova, která kniha jinde nemá, růžově, jinde nejvýš pětkrát oranžově; černý oblouk u slova, které stojí hned před skupinou značek](images/teorie/f57v_vlastni_slova_u_znacek.jpg)

- **Čtyři z devíti nápisů středu jdou rozřezat na tři a víc slov, která kniha píše i samostatně** (`ot odar am`, `opar air dl y`, `aral ar ar`, `ar kal dy`). Stejně dlouhé popisky to mají běžně (17 až 31 % devític), slova odstavců a kruhů zřídka. Že jsou nápisy opravdu složené z krátkých slov, z toho neplyne: stejně často jde rozřezat i slovo losované znak po znaku.
- **Sousední slova prstenců 1 a 3 jsou si podobnější než táž slova rozdaná** (2,0 %, po opravě na počet pohledů 4,3 %), ať mezi nimi značky stojí, nebo ne. Stejně malého podílu dosáhnou 4 z 57 kruhových textů knihy.
- **Sám znak, kterým kniha nepíše, stojí třikrát ze čtyř mezi dvěma slovy se stejným začátkem:** `saiin` `v` `saly`, `daro` `v` `daiin` a `dal` 172 `daiin`; u `x` ne. Dvě z těch míst jsou spoj prstenců přes čáru začátku a dvě leží v jednom hloučku slov na `da-`. Pravidlo to není.

Co padlo:

- **Dvojice „otevřený tvar a zašifrovaný tvar“ kolo vedle sebe nenese.** Mezi 31 dvojicemi slov vedle sebe, 21 přes značky a 9 nad sebou nemá žádná stejné pořadí tříd znaků (kromě `okal` `okal`) ani stálý posun po řadě sedmnácti, a značky jako záměna nebo posun slovo před nimi slovu za nimi nepřiblíží. Příklady zasazené do čtvrtiny dvojic by test viděl v 79 až 100 % případů. Dvě tři dvojice, jako `okeeod` a `lkeeol`, nevidí.
- **Úsek mezi dvěma skupinami značek jako řádek knihy:** oporu to nemá, vyvrácené to není.
- **Slova kola jako slova z kraje řádku:** neplatí. Stejně čte test polovinu běžného textu ruky 4.
- **Kolo jako sbírka začátků řádků:** pravidlo znaku navíc zabere u 4 slov z 65, jako u slov zevnitř řádků. Vyloučit to test nedokáže.

Co testy nevidí:

- **Vidí stavbu slova, ne jeho úlohu.** Zašifrovaná zpráva a zásoba toho, co z pomůcky vychází, vypadají stejně. Otevřený text psaný soustavou, která drží pravidla sousedních znaků knihy, by od šifrovaného nerozeznaly.
- **Ruku a druh textu tu nejde oddělit.** Kruhy, paprsky i jejich popisky psala skoro jen ruka 4. Že kolo psala ruka 1, je z hlavičky přepisu; měření říká jen, že se slova kola nepodobají tomu, co ruka 1 píše jinde.
- **Slova kola jsou naše čtení:** `saly` a `saiin` čteme spojeně, `aralarar` místo nečitelného znaku, `vs`, `yf` a `vo` jako značky. S dělením přepisu hlavní výsledky drží, nález o značkách ne.
- **Je to 65 slov,** z toho devět ve středu a sedm ve čtvrtém prstenci.

Co k otázce říkají dochované pomůcky (čtení pramenů, ne měření; četli je agenti, většinou z reprodukcí a z OCR tisku):

- **Klíče kanceláří 14. a 15. století se nešifrovaly.** Otevřená strana (nadpis, abeceda, slabiky, jména) je psaná otevřeně a klíč chránila úschova, osobní předání a výměna.
- **V knihách psaných vlastní šifrou to tak není.** Fontanův mnichovský rukopis (kolem 1420 až 1430) má abecedu své šifry na prvním listu jako holou řadu 21 znaků po pořádku, bez jediného latinského písmene (kdo a kdy ji tam napsal, se zjistit nepodařilo). Trithemiova Steganographia (kolem 1500) má klíčovou tabulku i ukázky zapsané šifrou. Otevřenou stranu u obou dává jen pořadí abecedy, které má čtenář v hlavě.
- **Obě strany převodu v témž písmu jsou doložené** (abeceda psaná pozpátku pod sebou samou, Mantova 1401) **a obyčejná slova jako strana šifry taky** (milánský klíč píše místo Papa „aut“ a místo Imperator „vel“). Slovo psané písmem textu tedy na pomůcce nemusí být otevřený text.
- **Z toho, že na kole není jiné písmo než písmo textu a pět znaků kola, plyne jediné vyloučení:** klíč, jehož otevřená strana je psaná jiným písmem.
- **Dvě doložené stavby mají s kolem společného víc:** klíč ze sedmnácti písmen psaných pozpátku pod sebe a kotouč se stupnicí nastavení. Jsou na pracovní stránce jako [pokus 19](remotefox_analyza_spojeni_dokumentu.md#pokus-19-dve-dolozene-pomucky-ktere-druhe-kolo-nepotrebuji).

Vedlejší nález o korpusu: opatrný řez se učí ze všech lokusů přepisu včetně f57v. Koncové `d` je jeho kusem jen díky pěti místům kola (čtyřikrát `l` `d` v řadě sedmnácti, jednou `okal` `d` v prvním prstenci), a kvůli němu je jinak řezáno 118 řádků knihy z 38 540 ([co s tím](TODO.md)).

**Co k tomu přidal pokus 27** (11. 10. 2026; [pracovní stránka](remotefox_analyza_spojeni_dokumentu.md#pokus-27-sedm-pravidelnosti-textu-hledanych-na-kole-a-ctyri-postupy-jak-pomucku-pouzit), hypotézy 1, 2, 4, 7 a 8):

- **Šev kola je šev kruhů.** Kruhy a popisky knihy nepíšou `q` v žádné ruce, a kolo ho má jednou. Tatáž ruka píše v odstavci `qo` a v kruhu ne (ruka 2 po `-y` před vysokým znakem 58 % a 25 %).
- **Prstence jsou psané jako první řádek odstavce.** Před lavicí mají `p` nebo `f` 3 slova ze 4 a slovo, které začíná lavicí, má `sh` u 4 z 5. Kniha to tak píše v prvních řádcích odstavců (62 % a 51 %) a jinde ne (10 % a 30 %). Jeden kruhový text knihy ze šesti je psaný stejně, mezi nimi dva další kruhy se čtyřmi postavami (f85r2.1 a f86v4.1).
- **„Kolo jako sbírka začátků řádků“ a „slova kola jako slova z kraje řádku“ stojí výš mezi tím, co padlo. Tam se brala všechna slova kola naráz; když se rozdělí, něco z obojího zůstane.** Podle toho, co stojí před slovem: slova bez psané značky před sebou začínají znakem řádku 22krát z 37, slova hned za značkou 4krát z 18. Podle místa proti řadě: čtyři slova prvního prstence, která stojí tam, kde končí jedna kopie řady a začíná další (`rkedam`, `dkals`, `daram` a `saly` hned za čárou), jsou čtyři slova prstence s nejvyšším podílem „poslední v řádku“ (73, 36, 71 a 41 %; slovo knihy 11,7 %). Přísné pravidlo znaku navíc (znak a za ním slovo, které kniha zná) zabírá dál jen u 4 slov z 65.
- **Slova prstenců 1 a 3 jsou seřazená.** Za čárou začátku stojí slova s `e` (10 ze 13 v první čtvrtině), před ní slova s `a` (11 z 12 v poslední). Běžný text ani jiné kruhy knihy takový spád nemají (žádný z 53 kruhových textů ruky 4 a žádný úsek ruky 1; přepočet). Čára začátku je nakreslená tam, kde je rozdíl největší (4 polohy z 540).
- **Kruhy knihy zavírají slovo tam, kde kruh končí:** poslední slovo kruhu má tvar z konce řádku (`-m`, `-g`, `-ly`, `-ry`) v 19 případech ze 79, slova před ním ve 4,6 %. Kruh se čtyřmi postavami f85r2 končí slovem `aram`. Kolo má taková slova čtyřikrát dokola, na hranicích kopií řady, a před čárou začátku ne.

![Kolo f57v na skenu s přepisem; slova s e jsou modře, slova s a červeně, slova s obojím fialově. Čtyři paprsky ukazují hranice kopií řady](images/teorie/f57v_slova_s_e_a_s_a.jpg)

Podrobně: [druh textu](remotefox_analyza_kola_pokusy.md#jsou-slova-kola-psana-jako-odstavce-jako-popisky-nebo-jako-texty-stranek-s-kruhy) (I88) a [stavba slov](remotefox_analyza_kola_pokusy.md#z-ceho-jsou-slova-ktera-stoji-jen-na-kole-a-kde-na-kole-stoji) (I89).

**Soubory:** měření, poznámky a oponentury agentů `data/kolo_pomucka_2026-10-09/kolo-cim-je-psane/` (`vysledek.json`, `druh/`, `stavba/`, `historie/`, v každé složce `poznamky.txt` a `oponent/`); první pohled `scripts/archive/analysis/f57v_words_among_kinds.py`, `data/results/2026-10-09_f57v_words_among_kinds/f57v_words_among_kinds_run.txt`; první obrázek `scripts/archive/f57v_words_elsewhere_figure.py`

### Kolo jako dvě kola po dvou pásech

> ?? **RemoteFox, hypotéza (10. 10. 2026):** „To jsou dvě kola. Říkají, že kolo, které analyzujeme, se má rozložit na dvě kola, dva pásy po dvou. Ne na pět nebo čtyři, jak jsem to dělal já do teď. Dává to i smysl, abeceda je tam dvakrát: čtyřikrát v kruhu 2 a jednou v kruhu 4. Nemá smysl posouvat cokoliv dalšího. A jeden ten kruh je menší než druhý.“

![Kolo f57v rozdělené na dvě kola: vnější s prvním prstencem a řadou, vnitřní se třetím a čtvrtým prstencem a středem; vedle kresba z listu f66r](images/teorie/f57v_dve_kola.jpg)

Vnější kolo (modře) je první prstenec a řada sedmnácti. Vnitřní kolo (oranžově) je třetí a čtvrtý prstenec se středem. Čárkovaná čára je řez mezi nimi.

Odkud hypotéza je: kresba dole na listu naproti.

![Levý dolní roh listu f66r: ležící postava, vlevo od ní menší a větší kruh a válcová nádoba, nad ní čtyři slova písmem knihy a vlevo slova jiným písmem](images/teorie/f66r_kresba_dole.jpg)

- **Je to jediná kresba na straně, která znaky kola používá** ([list f66r](#list-naproti-kolu-f66r)): ležící postava, vlevo od ní dva kruhy a pod nimi válcová nádoba. Poznámka v přepisu ji popisuje stejně: „two circles and a cylinder“.
- **Kruhy jsou dva a nejsou stejné.** Menší má tenký obrys a uvnitř tečky, větší silný obrys a uvnitř čárky. Nádoba je široká jako větší kruh.
- **Jiný výklad kresby neznám z první ruky.** Poznámka v přepisu má u postavy „dead?“ a slova vlevo vede jako jinou ruku a jinou abecedu; fórum je čte německy (`den mus del`), RemoteFox starofrancouzsky jako `u en mue clef` ([kapitola](#napis-latinkou-u-kresby-dvou-kol-na-f66r-u-en-mue-clef)).

Co na kole sedí:

![Kolo f57v se třemi prázdnými pásy podbarvenými žlutě; vedle něj šířky sedmi pásů od okraje ke středu](images/teorie/f57v_prazdne_pasy.jpg)

- **Kolo je sedm pásů a psaný je každý druhý.** Mezi psanými leží tři prázdné, každý široký skoro jako pás písma (78 až 97 bodů skenu proti 86 až 112). V jiných kruzích knihy takové pásy nejsou. Všiml si jich RemoteFox: „Proč jsou mezi těma kruhama se znaky na kole mezery?“
- **Řez prostředním prázdným pásem sedí s kresbou velikostí.** Menší kruh kresby má 0,71 průměru většího; vnitřní kolo má při tom řezu 0,66 až 0,74 vnějšího. Řez v jiném pásu by dal 0,51 až 0,57 nebo 0,82 až 0,90. Kresba je malá (kruhy měří 51 a 72 bodů skenu), takže jeden bod dělá skoro dvě setiny.
- **Každé kolo má jeden pás znaků a jeden pás slov.** Vnější řadu sedmnácti čtyřikrát (68 znaků) a první prstenec (51 položek). Vnitřní čtvrtý prstenec, kde stojí znaky řady jednou (36 položek, do 2. 11. 2026 s `dar` jako jednou položkou 35; z 17 míst řady má znak patnácti, chybí 169 a 172), a třetí prstenec (31 položek).
- **Stejně jsou stavěné dobové šifrovací kotouče:** velké kolo pevné, malé otočné ([pracovní stránka](remotefox_analyza_spojeni_dokumentu.md#kolo-je-desifrovaci-pomucka-jak-ji-pouzit), [pokus 19](remotefox_analyza_spojeni_dokumentu.md#pokus-19-dve-dolozene-pomucky-ktere-druhe-kolo-nepotrebuji)).

Co z toho plyne:

- **Točí se jedním kusem.** Třetí a čtvrtý prstenec drží pohromadě. Polohy nalezené dřív točením každého prstence zvlášť se pro jedno kolo navzájem vylučují: zobáček čtvrtého prstence a zobáčky třetího chtějí natočení, která leží nejmíň 34,5° od sebe.
- **Rozhraní kol je řada a třetí prstenec.** Leží hned vedle sebe přes řez. Točením se mění jen to, které slovo nebo která dvojice značek třetího prstence stojí pod kterým znakem řady.
- **Co stojí nad čím uvnitř jednoho kola, se točením nemění.** Vnitřní kolo je pevná tabulka: položka čtvrtého prstence a to, co nad ní má třetí. Celá je na pracovní stránce u [pokusu 20](remotefox_analyza_spojeni_dokumentu.md#pokus-20-dve-kola-po-dvou-pasech).

#### Začíná se zespodu: vnitřním kolem se točí, na vnějším se čte, a proto je řada čtyřikrát

> !! **RemoteFox (11. 10. 2026), jak to myslí.** Že je kolo dvě kola po dvou pásech, bere jako dané. Co k tomu došlo: **začíná se zespodu.** Vnitřní kolo (prstence 3 a 4, spojené) je to, čím se točí a kde se začíná: nastaví se, otočí se jím, a podle toho, kam dojede, se čte na vnějším kole (prstenec 1 a řada), tedy pokaždé v jiné čtvrtině. **Řada je na kole 2 čtyřikrát proto, aby řada vnitřního kola měla s čím lícovat, ať se skončí kdekoli.** Co se mezi čtvrtinami liší, je text prvního prstence; to je to, co se po otočení čte.
>
> Jeho slovy: „Spodek, kruh 4, je to, co se otáčí a kde se začíná (nevím, jestli u šifrování, nebo dešifrování). Proto je tam jednou a kruh 2 je tam 4×.“ „Je to kruh, proto se s tím točí nebo hraje hra. Jinak by to byla tabulka jak na protější straně. Tabulky očividně znají.“ „Otáčí se imho třetí a čtvrtej.“ A k tomu, že jsem to napsala jako hypotézu, co se otáčí: „Chtěl jsem říct, že je to prokázáno, a že co mi došlo je, že se asi začíná zezdola: kolo 3/4 jsou spojené a točí se jimi, začíná se dole a rotuje se tím spodním kolem, proto končíš v různých kvadrantech kola 1/2, a proto je na kole 2 čtyřikrát opakovaná abeceda, aby to mělo na co matchnout.“

Co to říká o postupu, krok za krokem, jak tomu rozumím:

1. Vnitřní kolo stojí v nějaké poloze (nastavení; odkud se bere, je otevřené: znak před řádkem, poslední znak slova, něco z řady čtvrtého prstence).
2. Otočí se jím o kus. Čtvrtý prstenec má řadu jednou, takže každý jeho znak po otočení stojí pod některou kopií téhož znaku v řadě vnějšího kola: tím se ví, kde se je.
3. Na tom místě se čte vnější kolo: řada tam je v každé čtvrtině stejná, první prstenec ne. Čtvrtina, do které se dojelo, vybírá, co se čte. Čtyři kopie řady tedy nejsou čtyři abecedy, je to jedna stupnice dokola, aby vnitřní kolo mělo v každé čtvrtině s čím lícovat.

Co k tomu na stránkách už stojí (nic z toho není nové měření):

- **Čtvrtý prstenec má znaky řady jednou, řada je na kole čtyřikrát.** Z 17 míst řady má čtvrtý prstenec znak patnácti (chybí 169 a 172); čtyři kopie řady se liší jen devátým místem (`f`, `f`, `p`, `p`). Ať se čtvrtý prstenec otočí kamkoli, má nad sebou celou řadu.
- **Žádný ze čtyř postupů [pokusu 27](remotefox_analyza_spojeni_dokumentu.md#pokus-27-sedm-pravidelnosti-textu-hledanych-na-kole-a-ctyri-postupy-jak-pomucku-pouzit) neuměl říct, proč je řada čtyřikrát.** Tohle čtení to říká.
- **Čára začátku čtvrtým prstencem nakreslená nejde.** Je vedená přes první prstenec, řadu a třetí prstenec ([Čtyři čtvrtiny a čára na začátku](#ctyri-ctvrtiny-a-cara-na-zacatku)). Čtvrtý prstenec má u toho místa `o` (před čárou) a hned za ním zobáček `v`.
- **Znaky bloku na listu f66r možná říkají polohu čtvrtého prstence proti řadě.** Při otočení o 107,8° stojí `y` čtvrtého prstence pod `o` řady a zároveň `o` pod `y`; stejně to vyjde u všech šesti bloků, kde to jde zkusit ([pokus 24](remotefox_analyza_spojeni_dokumentu.md#pokus-24-dva-radky-bloku-jako-tentyz-text-pres-dve-nastaveni-dvou-kol)).
- **Vnitřním kolem vcelku už otáčely pokusy 15, 20, 24 a 27,** a polohy, které z nich vyšly (64°, 107,8° a 157°), jsou polohy právě téhle dvojice. Nové je, že se začíná u čtvrtého prstence a že řada je čtyřikrát kvůli němu. Jestli se s nimi točí i střed, hypotéza neříká.

Co je zkoušené:

- **Vnitřní kolo otáčené vcelku dokola,** a u každé polohy počet položek, které stojí na jednom paprsku proti stejné položce vnějšího kola. Nakreslená poloha jich má pět, obvyklá tři, nejlepší osm. Žádná poloha nevyskočí.
- **Meze.** Je to pohled bez zasazené kontroly a počítá jen stejné proti stejnému; u dvou abeced, z nichž jedna je přeházená, to nemusí být to pravé. Že kruhy v kresbě jsou kola pomůcky, je čtení kresby.

**Co k tomu přidal pokus 27** (11. 10. 2026; [pracovní stránka](remotefox_analyza_spojeni_dokumentu.md#pokus-27-sedm-pravidelnosti-textu-hledanych-na-kole-a-ctyri-postupy-jak-pomucku-pouzit), hypotéza 12 a postup 4):

- **Dvě polohy vnitřního kola o čtvrt řady od sebe.** Zobáček, kterým třetí prstenec končí, pod znakem 169 nahoře (64°, z [pokusu 15](remotefox_analyza_spojeni_dokumentu.md#pokus-15-druha-poloha-tretiho-prstence)) a pod znakem 169 vpravo (157°). Při první stojí na paprscích znaku 171 pod sebou slova s opačným vysokým znakem (`okey` nad `otey`, `otey` nad `dkedar`, `okeey` nad `chety`), při druhé se stejným (`otey` nad `otey`, `okeey` nad `lkeeol`).
- **Při 157° leží začátek třetího prstence pod svým dvojčetem v prvním** (`daiin otey` pod `daiir otey`) a značky pod značkami. Čára začátku vnitřního kola pak stojí u skupiny `s y` prvního prstence (šikmý tah třetího prstence pod jejím `s`, `y` je o dva stupně dál), a řádek f66r.50 má na okraji `y`. Po paprscích té polohy nese řádek na svém místě tři celá slova z devíti, první tři; šesté a sedmé slovo (`shddy`, `ypches`) se drží třetího místa od čáry, kde nad `ofchey` stojí `dshdy`.
- **Počtem žádná poloha nevyskočí ani tentokrát.** Čtyři agenti otáčeli vnitřním kolem každý se svou tabulkou (znak řádku, šev, slova s `e` nad slovy s `a`, konce slov) a nejlepší poloha nebyla nikdy lepší než u kola s položkami rozdanými znovu. Navržené polohy (nakreslená, 64°, 107,8° a 157°) se navzájem vylučují. Přepočet: s položkami třetího prstence rozdanými znovu vyjde „opačný znak a o čtvrt řady dál stejný“ na některém znaku řady ve 31 rozdáních z 300.
- **Znak na okraji listu jako místo jde bez otáčení:** u 7 řádků f66r (57, 58, 67, 69, 75, 76, 79) stojí slovo řádku na kole, jak je nakreslené, pod některou kopií svého znaku. Bloky tedy nečtou kolo v jednom nastavení: `rary` chce vnitřní kolo o 157°, `dary`, `qotesy` a `ykaly` ho čtou nakreslené.

Podrobně: pokusy 18 až 20 na [pracovní stránce](remotefox_analyza_spojeni_dokumentu.md#kolo-je-desifrovaci-pomucka-jak-ji-pouzit).

**Soubory:** `scripts/archive/analysis/f57v_two_wheels.py`, `data/results/2026-10-10_f57v_two_wheels/f57v_two_wheels_run.txt`, `scripts/figures/f66r_corner_drawing_figure.py`, `data/results/2026-10-10_f66r_corner_drawing_figure/f66r_corner_drawing_figure_run.txt`, `scripts/archive/analysis/f57v_empty_bands.py`, `data/results/2026-10-10_f57v_empty_bands/f57v_empty_bands_run.txt`, `scripts/archive/f57v_empty_bands_figure.py`

### Substituční pravidla jako inverze: co bylo nahrazeno, v textu není

> ?? **RemoteFox (11. 10. 2026):** „Ty substituční pravidla máme blbě, ten druhý thread hledal zas generátor. On hledal, co je v textu, my hledáme inverzi. Co bylo substituováno, proto v textu už není. A jsou to páry, ne jeden znak nikdy.“

Co z toho plyne pro čtení kola (důsledky, ne měření):

- **Čtení z oddílu [Značky a slovo jako příklad pravidla](#znacky-a-slovo-jako-priklad-pravidla) jde směrem generátoru.** Říká, který začátek text píše po kterém konci, tedy co v textu je. Pokusy 26 a 27 ho vzaly jako dané. Z každé skupiny značek navíc bere jen poslední značku; pro první se role nenašla v žádném ze sedmi zkoušených čtení.
- **V opačném směru má pravidlo dvě strany a jedna z nich v textu není.** Hledat se má to, co na kole stojí a kniha to nepíše.
- **Co takového na kole je** (z oddílů výš): znaky, kterými kniha nepíše (`v`, 169, 170, 171, 172); 24 slov kola, která kniha jinde nemá, a ta stojí u skupin značek (hned před skupinou 12krát z 21, hned za ní 9krát z 21; [Čím je psané kolo samo](#cim-je-psane-kolo-samo), tam vedené jako slabý nález); tvary s `d` a `r` před vysokým znakem (`dkals`, `dkedar`, `rkedam`).
- **Skupiny značek, jak je čteme:** dvojice `o d` (dvakrát), `s y` (dvakrát), `l m`, `f o`, `a r`, `v r`, `o k`, `l o`; dvojznaky psané dohromady `vs`, `ar`, `yf`, `vo`; trojice `d o l`; a samostatně `sh` (dvakrát), `k`, `x`, 172 a `v` u čáry začátku.

#### Kde na kole stojí to, co kniha nepíše

[toggle] Vysvětlení k důsledkům výš (11. 10. 2026): obrázek, výčet a rozdíl obou směrů čtení na jednom místě

![Kolo na f57v: slova, která kniha jinde nemá, růžově, jinde nejvýš pětkrát oranžově; černý oblouk u slova, které stojí hned před skupinou značek](images/teorie/f57v_vlastni_slova_u_znacek.jpg)

Když šifrování nahradilo jedno druhým, má kniha jen to druhé; to první v ní není. Pravidlo zapsané na pomůcce má obě strany. Stranu, která byla nahrazena, tedy poznáme podle toho, že na kole stojí a v knize ne.

- **Prstence 1 a 3 mají 16 slov, která kniha jinde nepíše, a 14 z nich stojí hned vedle skupiny značek.** Mezi dvěma slovy stojí jen `ddal` a `dkals`.
- **Obráceně: z 21 skupin značek má takové slovo hned vedle sebe 15.** Bez něj jsou `v` u čáry prvního prstence, `s y` prvního prstence, `v r`, `k` a `sh` třetího prstence a 172.

```
1. prstenec   okees   o d   soefchees   l m   sos okey   defo   f o   rkedam   sh   ofol
3. prstenec   shes    o d   okeeod      l o   lkeeol     dkedar   yf   aros   s y   chedaiin   k   chety   x   deeodal   vo   tchor
```

V těch dvou úsecích kniha nepíše `soefchees`, `defo`, `rkedam`, `ofol`, `okeeod`, `dkedar`, `aros` ani `deeodal`.

Rozdíl obou směrů na jednom místě, `f o` `rkedam`. Čtení směrem generátoru vezme z dvojice jen `o`, řekne „po `-o` před `r` text nic nepíše“ a sedí mu to; `f` nepoužije a nevadí mu, že `rkedam` kniha nepíše. Čtení jako inverze začíná právě tím, že `rkedam` (a `defo` před značkami) v knize není: je to kandidát na tvar před nahrazením, dvojice `f o` patří k němu celá, a otázka zní, co kniha píše místo něj.

Co to neříká: která strana pravidla je slovo a která značky, ani co která značka dělá. A nález sám je slabý: slova rozdaná po prstenci znovu dají stejně nebo víc v 0,5 % případů, po opravě na šestnáct zkoušených pohledů ve 3,5 %, a s dělením položek podle přepisu v 17,4 % ([Čím je psané kolo samo](#cim-je-psane-kolo-samo)).

Skript `data/results/2026-10-10_kolo_jako_navod/hlavni/words_only_on_the_wheel_at_marks.py`, výpis `words_only_on_the_wheel_at_marks_run.txt` tamtéž.

Jak by se to dalo potvrdit a co je spočítané o znaku `x` v knize: [zápis mezi pokusy](remotefox_analyza_kola_pokusy.md#pravidla-jako-inverze-jak-to-potvrdit-a-znak-x-v-knize).

## Šifrovací teorie

### Využití `x`

> ?? **RemoteFox, otázka:** Proč je `x` v ciphertextu tak málo?
>
> Jinak: Pokud je tohle šifra, co nám říká o šifře, že `x` je v textu tak málo?

## List naproti kolu: f66r

![List f66r, druhá půlka archu s kolem](images/teorie/f66r_sken.jpg)

Úplně vlevo sloupec slov, vedle něj sloupec jednotlivých znaků (jeden před každým řádkem), vpravo běžný text.

![List f66r se čtením v latince nad každým slovem](images/teorie/f66r_sken_s_prepisem.jpg)

Tentýž list se čtením v latince: slova modře, jednotlivé znaky červeně, znaky psané číslem fialově, stejně jako na obrázcích kola. Nad slovem sloupce stojí jeho čtení, u znaku sloupce vlevo od něj, v textu nad každým slovem. Text je čtený tak, jak ho RemoteFox přečetl sám z papíru ([přepis a čím se liší od přepisu ZL](remotefox_f66r_alt_prepis.md)), a v jeho zápisu: lavice a vysoký znak v lavici v kulaté závorce, nejisté čtení ve složené, čárka je nejistá mezera, `|p|` je vysoké písmeno na začátku odstavce. Popisek u kresby dole v jeho přepisu není a je z přepisu ZL: `otcheo,daiin chty ykees,chem`. Kde které slovo na řádku stojí, hledal skript z inkoustu a já to prošla okem; část řádků je vybledlá, takže popisek může místy stát o kus vedle středu slova.

**List, který je s kolem z jednoho kusu pergamenu, má po okraji sloupec jednotlivých znaků, a ten sloupec používá znaky z kola, včetně dvou, které jinak v celé knize nejsou.**

### Přepis listu a co na něm stojí

[toggle] Podrobnosti: přepis listu, jak ho RemoteFox přečetl z papíru, a co na listu stojí

Přepis listu, jak ho RemoteFox přečetl sám z papíru (11. 10. 2026). Řádek tabulky je řádek listu: jeho číslo, slovo sloupce slov, znak sloupce znaků a slova textu, každé ve své buňce. Řádek bez čísla je znak sloupce, u kterého žádný text nestojí. Celý přepis i s poznámkami RemoteFox je dokument [papir_prepis.txt](papir_prepis.txt); jak je zapsaný a čím se liší od přepisu ZL, je na stránce [f66r: přepis z papíru](remotefox_f66r_alt_prepis.md). Popisek u kresby dole v něm není.

| ř. | slovo | znak | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | `rary` | `y` | `\|p\|daiin` | `oteedy` | `op(ch)edy` | `(ch)ap` | `(ch)ef(ch)y` | `(sh)ddy` | `yp(ch)es` | `(ch)olp(ch)d` | `okedals` |  |  |
| 2 |  | `o` | `sair` | `(sh)ekey` | `qokeedar` | `okal` | `okedy` | `qokeedy` | `qokal` | `okedy` | `qok(sh)d` |  |  |
| 3 | `sals` | `s` | `yk(sh)edy` | `(ch)ady` | `(cth)dy` | `qokees` | `(ch)eeo` | `ok(ch)ody` | `(ch)ekeey` | `(ch)edy` | `(ch)(ckh)y` |  |  |
| 4 |  | `(sh)` | `(sh)dy` | `qotedy` | `(ch)dy` | `(ch)edy` | `qotedal` | `(ch)(cph)eor` | `ykady` | `dar` | `qotey` | `k{o/a}lar` |  |
| 5 | `qor` | `y` | `qokeeody` | `qokeody` | `qokeody` | `qokar` | `(sh)eky` | `qokeeody` | `okedy` | `kodary` |  |  |  |
| 6 |  | `d` | `ykeeody` | `(ch)oekeey` | `okeody` | `(ch)ekeody` | `qokeey` | `dyky` | `(ch)(cth)o` | `rotaiin` |  |  |  |
| 7 |  | `o` | `d(sh)eol` | `okaiin` | `(sh)eodaiin` |  |  |  |  |  |  |  |  |
| 8 | `dary` | `f` | `to(cph)eey` | `dol` | `k{a/(ch)}ody` | `qokeody` | `qok(sh)y` | `qopaiin` | `dair` | `yko` | `das` | `okyd` |  |
| 9 |  | 169 | `d(sh)oldaii{r/n}` | `dalky` | `(sh)ky` | `qoky` | `(sh)ekair` | `(ch)oty` | `dar` | `ok{ee/(ch)}y` | `(sh)dy` | `ykol` |  |
| 10 | `ykeol` | `x` | `qo(ch)eky` | `(sh)(cth)y` | `dalal` | `(sh)edy` | `(ch)eta{r/s}` | `(sh)eod` | `(sh)okaiir` | `(ch)(ckh)ey` | `dard` |  |  |
| 11 |  | `air` | `(sh)or` | `(sh)eodal` | `(sh)oldy` | `qok(ch)edy` | `qo{p/f}(ch)y` | `qoty` | `(ch)edaiir` | `(ch)ees` | `kardy` |  |  |
| 12 | `saly` | `d` | `qok(ch)ey` | `qokaiir` | `(ch)eky` | `daly` | `daiin` | `dal(sh)edy` | `(ch)edy` | `lkarol` | `okedy` |  |  |
| 13 |  | `(sh)` | `ol` | `(ch)eeky` | `daiir` | `(ch)ky` | `axor` | `akar,(sh),y` | `daiin` |  |  |  |  |
| 14 | `salf` | `y` | `\|p\|(ch)of` | `(sh)olfosdaiin` | `qotar` | `otalor` | `f(ch)edys` | `(ch)edy` | `dar` | `odair` | `ofaram` |  |  |
| 15 |  | `f` | `dal(ch)eeeky` | `(sh)eol` | `dairody` | `(ch)ek(ch)y` | `(sh)ed` | `yke(sh)o` | `l` | `lor` | `(sh)eor` | `(ch)e{a/y}l` |  |
| 16 | `fary` | `f` | `dor(sh)edy` | `okar` | `(sh)edy` | `k(ch)eody` | `(ch)xar` | `daly` | `f(ch)dar` | `(ch)eor,aly` | `ry` |  |  |
| 17 |  | `y` | `(sh)or` | `(sh)(ckh)eody` | `dal,(sh)edy` | `qokor` | `al` | `(sh)es` |  |  |  |  |  |
|  |  | `o` |  |  |  |  |  |  |  |  |  |  |  |
| 18 | `qotesy` | `d` | `\|p\|(sh)eody` | `(cfh)ol` | `(sh)ofol` | `okeody` | `qokaldy` | `ytarody` | `(sh)edy` | `(sh)edy` | `dai{r/s}` |  |  |
| 19 |  | `s` | `sair,ol` | `daiin` | `daiin` | `dal` | `dol` | `(ch)eody` | `dairaly` | `dairal` | `dolar(sh)ydor` |  |  |
| 20 | `ykaly` | `f` | `to(sh)eo` | `qokaldy` | `oky` | `ol` | `k(ch)eeky` | `qoky` | `dary` | `okees` | `oly` |  |  |
| 21 |  | `e` | `todeeey` | `keody` | `(ch)dy` | `keody` | `(sh)edy` | `(sh)ekeefy` | `(ch)dy` | `(sh)eol` | `(sh)ol` | `kedy` | `daly` |
| 22 |  | 172 | `{r/s}aiir` | `(ch)eol` | `kal` | `(sh)eody` | `(ch)(cth)edy` | `dal` | `(sh)ol` | `qokeody` | `(ch)ody` | `ke(ch)ody` |  |
| 23 | `doly` | `x` | `s(sh)edy` | `oteedy` | `ykeeody` | `(sh)eo(cth)y` | `ol,ld` | `l(sh)edy` | `(ch)okeey` | `(ch)ekey` | `(ch)ey` |  |  |
| 24 |  | `t` | `y(sh)eeod` | `qoteeod` | `qotol,qoky` | `(ch)(ckh)edy` | `(sh)ey` | `d(ch)eol` | `(ch)eky` | `(ch)eo` | `dor` |  |  |
|  |  | `o` |  |  |  |  |  |  |  |  |  |  |  |
| 25 | `saiin` | 195 | `ydaiin` | `(sh)edy` | `ot(ch)edy` | `oteo(ch)ey` | `tol(ch)edy` | `l(sh)eody` | `qoky,daiin` | `otam` |  |  |  |
| 26 |  | `l` | `t(ch)eo` | `(sh)eor` | `oteody` | `lp(ch)ees,ol,ar` | `alkey` | `otey` | `lt(sh)oly` | `(sh)e(cth)y` | `rol` |  |  |
| 27 | `qokal` | `r` | `daiin` | `(sh)eol` | `qo(cth)edy` | `qokedy` | `l(ch)ey` | `qokaly` | `(sh)(cth)y` | `qotal` | `ot(ch)dy` |  |  |
| 28 |  | `t` | `qokey` | `ar` | `olkeol` | `qokal` | `(ch)eoky` | `yk(ch)dy` | `(ch)ody` | `(sh)eody` | `qoky` | `ldy` |  |
| 29 | `qolsa` | `o` | `dor` | `aiin` | `(sh)eeol` | `l(sh)edy` | `l(ch)edy` | `(ch)eedy` | `(sh)ekol` | `dalol` | `lodaiin` |  |  |
| 30 |  | `x` | `(sh)eol` | `oteey` | `ldaiin` | `okal(ch)edy` | `p(ch)edy` | `kody` | `qot(ch)edy` | `(cph)edy` |  |  |  |
| 31 | `raral` | `p` | `daiin` | `(sh)ey` | `qoteoly` | `raiin` | `(sh)eedy` | `(sh)(cth)y` | `lkeol` | `qokol` | `dkar` |  |  |
| 32 |  | `d` | `l(ch)ey` | `lkeedy` | `(ch)ety` | `(sh)ekaly` | `(sh)(ckh)ar` |  |  |  |  |  |  |

#### Co na něm stojí

1. Kolo je na listu f57. Ten list je jedna půlka přeloženého archu. Druhá půlka téhož archu je list f66.
2. Na f66 je po levém okraji napsaný sloupec 34 samostatných znaků, jeden pod druhým. Žádná slova, jen znaky: `y o s sh y d o f 169 x air d sh y f f y o d s f e 172 x t o 195 l r t o x p d`. 27 z nich jsou znaky řady sedmnácti z kola (od 2. 11. 2026 se zkusmým `s?` na dvanáctém místě o dva víc).
3. Dva z těch znaků jsou znaky 169 a 172, tedy dva z těch čtyř, které jinak v celém rukopisu nikde nejsou. Mimo kolo existují jen tady.
4. A nestojí tam náhodně. Nad 169 stojí `f` a nad 172 stojí `e`, přesně jako v řadě na kole, kde je pořadí `… f 169 …` (deváté a desáté místo) a `… e 172` (šestnácté a sedmnácté); znak u řádku f66r.70 čte přepis `c`, my od 11. 10. 2026 `e`, stejně jako šestnácté místo řady ([rámeček](remotefox_abeceda.md#vysoky-znak-v-lavici-jako-slozenina)). Kdo psal ten sloupec, měl řadu z kola před sebou nebo v hlavě. K oběma místům mají poznámku „srovnej f57v“ už autoři přepisu.
5. Vedle sloupce znaků je na f66 ještě sloupec patnácti slov: `rary`, `sals` (přepis váhá mezi `rals` a `sals`; na skenu čteme `sals`), `qor`, `dary`, `ykeol`, `saly`, `salf`, `fary`, `qotesy`, `ykaly`, `doly`, `saiin`, `qokal`, `qolsa`, `raral`. Šesté z nich je `saly`. Tímtéž slovem začíná za značkou `v` vnější prstenec kola; přepis ho tam dělí nejistou mezerou (`sal,y`) a písař ho psal rozepsaně ([mezery](#prstence-1-a-3-rewrite-rules)). V celém rukopisu stojí `saly` pětkrát: na kole, tady a třikrát v textu jiných listů (f73v.22, f80v.7, f116r.3). `salf` hned pod ním je v knize jen tady.
6. V textu na f66 stojí i `dairal`, to osamělé slovo vně kola. V celé knize je jen pětkrát.

Ty dva listy k sobě tedy patří nejen pergamenem, ale i obsahem: f66 vypadá jako místo, kde se znaky z kola používají.

### Nápis latinkou u kresby dvou kol na f66r: `u en mue clef`

> ?? **RemoteFox, hypotéza (12. 10. 2026):** V levém dolním rohu listu f66r leží postava a vedle ní je nákres dvou částí šifrovacího kola. Nad nákresem stojí nápis voynichovým písmem, od něj vede šipka dolů a pod šipkou je nápis latinkou, jen se dá špatně přečíst. O vdovách tam není nic. **Čtení: `u en mue clef`,** starofrancouzsky zhruba „kde se v tom mění klíč“. Jisté je `mue clef`, „změň klíč“ nebo „mění klíč“; první slovo je otevřené. **To pod kruhy nemusí být nádoba:** může to být prostě pařez nebo špalek, na který se ty dva šifrovací kotouče připíchnou. A zaráží, jak dobře je na něm perspektiva.

![Nahoře levý dolní roh listu f66r: nápis voynichovým písmem, pod jeho začátkem šipka dolů, pod ní tři slova latinkou, vedle dva kruhy, nádoba a ležící postava. Dole ta tři slova zvlášť, šestkrát zvětšená se zvednutým kontrastem](images/teorie/f66r_roh_napis.jpg)

Co je na skenu:

- **Nápis voynichovým písmem** čte přepis `otcheo,daiin chty ykees,chem` (poslední slovo píše `cheg`; `g` je `m`). Má dvě části: vlevo nad kruhy `otcheo`, `daiin`, `chty`, vpravo nad postavou `ykees`, `chem`.
- **Pod začátkem levé části stojí znak:** stříška a z její špičky tah dolů. RemoteFox ho čte jako šipku dolů, ne jako písmeno. Tvarem je to stříška `v` z kola, obrácená a s nožkou.
- **Pod šipkou jsou tři slova latinkou,** tedy tolik, kolik má levá část nápisu nad nimi. Vedle nich dva nestejné kruhy a pod nimi válec ([Kolo jako dvě kola po dvou pásech](#kolo-jako-dve-kola-po-dvou-pasech)).
- **Válec je stejně široký jako větší kruh** a je jediná věc v rohu kreslená zešikma: elipsa nahoře, rovné boky, zaoblené dno. Kruhy jsou kreslené zpříma a postava je plochá. Čtené jako rozložený nákres jsou to malý kotouč, velký kotouč a podstavec, na který velký přesně sedne. Čep uprostřed horní plochy nakreslený není, a elipsou nahoře kreslí kniha i nádoby ve farmaceutické části, takže perspektiva sama mezi špalkem a nádobou nerozhodne.

Slova po písmenech (čtení RemoteFox z barevného tisku a moje z výřezů skenu):

| slovo | co je vidět | čtení, o kterých byla řeč | bereme |
|---|---|---|---|
| 1. | velký tvar s bříškem dole vlevo a vysokým tahem, pak `a` nebo `e`, pak dva tahy (`n`, nebo `u`) | `jen`, `aen`, `alen`, `uen`, `clen`, `aien`, a totéž s `u` na konci; z výřezu i `dan` a `len` | otevřené; pracovně `u en` |
| 2. | `m` jisté, pak nejspíš `u` nebo `v`, poslední znak je uzavřený tvar s příčkou | `mvo`, `muo`, `mus`, `mua`, `mue` | `mue` |
| 3. | přetažený začátek (bříško a dlouhý šikmý tah), pak `e`, pak svislý tah s praporkem nahoře vpravo | `glep`, `glef`, `clef`, `clep`; z výřezu i `del` | `clef` |

Co ta slova znamenají ve staré francouzštině (z hlavy, bez slovníku):

- **`clef`** je klíč.
- **`mue`** je tvar slovesa `muer`, měnit (z latinského `mutare`): „mění“ nebo „změň“.
- **`u`** je v anglonormanštině „kde“ nebo „nebo“, **`en`** „v“ nebo „toho“. `u en mue clef` by bylo „kde se v tom mění klíč“. Gramaticky čistší by na místě prvního slova bylo `l'en` („člověk mění klíč“, starší podoba `l'on`) nebo `j'en` („měním u toho klíč“); mezi čteními z tisku nejsou.

Co nesedí:

- **Věta stojí na třech sporných písmenech naráz:** poslední znak druhého slova (`e` proti `o` a `s`), první a poslední znak třetího (`c` proti `g` a `d`, `f` proti `p` a `l`). Každé jsme četli nejmíň dvěma způsoby, a čtení jsme ladili, dokud nevyšla věta, která sedí ke kresbě.
- **První slovo nemáme.** Žádné z čtení z tisku samo starofrancouzské slovo není; `u en` jsou dvě slova a drží jen volně.
- **Jinde se nápis čte německy:** na fóru voynich.ninja nejčastěji `den mus del` nebo `y den mus del`, s výklady od kaše po vdovský díl zásob ([vlákno](https://www.voynich.ninja/printthread.php?tid=83)). Druhé slovo jako `mus` sedí na tvar stejně dobře jako `mue`.
- **Sken je malý:** písmeno má na něm asi dvacet bodů.

Co by rozhodlo:

1. Větší sken rohu (knihovna Beinecke má list ve vyšším rozlišení) a na něm první a poslední znak každého slova.
2. Čtení naslepo od někoho, kdo neví, co má vyjít.
3. Slovník staré francouzštiny: `muer` s předmětem bez členu, `u` a `en` před slovesem.
4. Jestli tři slova latinkou odpovídají třem voynichovým slovům nad nimi (`otcheo`, `daiin`, `chty`): bylo by to jediné místo knihy, kde stojí šifra a její čtení u sebe.

Skript obrázku `scripts/figures/f66r_corner_words_figure.py`, výpis `data/results/2026-10-12_f66r_corner_words_figure/f66r_corner_words_figure_run.txt`.

### Slova sloupce otočená

[toggle] Obrázek: patnáct slov sloupce, každé jak stojí, zrcadlově, vzhůru nohama a vzhůru nohama zrcadlově

![Patnáct slov levého sloupce listu f66r vyříznutých ze skenu, každé čtyřikrát: jak stojí, zrcadlově, vzhůru nohama a vzhůru nohama zrcadlově](images/teorie/f66r_slova_otocena.jpg)

Patnáct slov levého sloupce odshora dolů, každé vyříznuté ze skenu a čtyřikrát vedle sebe: jak stojí, zrcadlově, vzhůru nohama a vzhůru nohama zrcadlově (tedy otočené o půl kruhu). Slovo se otáčí samo a zůstává ve svém řádku. U prvních řádků je na pravém kraji výřezu vidět začátek znaku z druhého sloupce.

Skript `scripts/figures/f66r_column_words_turned_figure.py`, výpis `data/results/2026-10-12_f66r_column_words_turned_figure/f66r_column_words_turned_figure_run.txt`.

### Sloupec slov jde po čtvrtém prstenci

> ?? **RemoteFox, hypotéza:** Nalevo je nějaké slovo, napravo od něj dvě nebo tři varianty. Nějak se to na kolo musí matchovat. Možná je to „nastav jedno kolo tak, že je na něm `y` a `o` srovnaný“; co je pak `rary`, nevím, možná střídání kvadrantů. Možná jsou to části těch slov.

[toggle] Podrobnosti: sloupec slov položený na čtvrtý prstenec, co sedí a co ne

Všechno, co stojí v řadě na kole, jsem posouvala proti všemu, co stojí v řadě na listu. Nejlíp sedí tohle: patnáct slov sloupce proti patnácti položkám čtvrtého prstence za sebou, čteným proti směru hodin.

![Slova sloupce f66r vyříznutá ze skenu vedle položek čtvrtého prstence kola, na které vycházejí](images/teorie/f66r_slova_proti_prstenci4.jpg)

![Kolo na f57v s patnácti položkami čtvrtého prstence, na které vychází sloupec slov f66r](images/teorie/f57v_kolo_sloupec_slov.jpg)

- **Osm slov z patnácti začíná nebo končí položkou, na kterou vyšlo** (zeleně), a `saiin` leží na jediném slově toho úseku, `aiin`. `qotesy` má svou položku `e` uvnitř, což se nepočítá. Popředu sedí pět slov, tolik dá náhoda.
- **Je to úsek hned za začátkem čtvrtého prstence,** čtený pozpátku: první slovo sloupce leží nejdál od začátku.
- **Po kontrole to není nález.** Totéž hledání najde stejně vzácnou shodu na 6 náhodných listech ze sta (19 ze 300). A dvě z osmi shod (`rary` na `r`, `salf` na `s`) stojí na tom, že se týž háček čte jednou `r` a jednou `s`; na kole je to jeden tvar (obrázek níž). Čtyři čtenáři, kteří dostali háčky zamíchané mezi jiné znaky a nevěděli, odkud který je, je všechny přečetli jako jeden tvar ([arch](images/teorie/f57v_hacky_naslepo.jpg), I79). Při jednom čtení, ať `r`, nebo `s`, sedí sedm slov, a tolik hledání najde na náhodném listu běžně.
- **Tři slova vypadají složená jako příklady ve třetím prstenci** (znak čtvrtého prstence vpředu, střed, vzadu znak vedle slova na listu), ale je to vybráno po prohlédnutí, náhodou to vyjde ve 4 % a `rary` a `salf` sdílejí ten sporný háček. Vyjde to stejně, ať se znaky ke slovům přiřadí podle výšky na skenu, nebo podle [přepisu RemoteFox z papíru](remotefox_f66r_alt_prepis.md) (dvě přiřazení se liší u deseti slov z patnácti).

| slovo | znak 4. prstence | střed | znak vedle slova |
|---|---|---|---|
| `rary` | `r` | `ar` | `y` |
| `fary` | `f` | `ar` | `y` |
| `salf` | `s` | `al` | `f` |

![Znaky kola, které přepis čte r nebo s: čtvrtý prstenec, řada a značky prstenců 1 a 3](images/teorie/f57v_hacky_r_s.jpg)

Pět háčků čtvrtého prstence (323°, 24°, 70°, 137°, 282°) je jeden tvar, ať je přepis čte `r` nebo `s`, a stejný mají `r` v řadě. Řada sama má ale tvary dva: „otazník“ na čtvrtém místě a „dvojku“ na dvanáctém (E22), a dvanácté RemoteFox za `r` nemá ([Kde čteme kolo jinak než přepis](#kde-cteme-kolo-jinak-nez-prepis)); od 2. 11. 2026 ho zkusmo čteme `s?`.

- **Co nevyšlo:** znaky vedle slova nejsou to, co na kole stojí u jeho položky na stejném paprsku (při obou přiřazeních znaků ke slovům), pořadí znaků ve sloupci není pořadí žádného prstence a pootočení řady, při kterém by znak stál nad položkou, je pro každý znak jiné.

Přepočítáno 12. 10. 2026 s dnešním čtením kola (`e` na šestnáctém místě a ve čtvrtém prstenci, `m` místo `g`, `y` ve čtvrtém prstenci). Čísla a meze: [zápis](remotefox_analyza_kola_pokusy.md#jdou-sloupce-listu-f66r-po-nekterem-prstenci-kola), I70.

### Číslované znaky na listu a na kole

![Znak 169 se svým v ve čtyřech čtvrtinách řady, dva drobné znaky třetího prstence, znak ze sloupce f66r a znak 170](images/teorie/f57v_f66r_znak_169.jpg)

- **`169v` jsou dva znaky vedle sebe** (RemoteFox). V řadě je to pokaždé čárka s patkou, smyčka a zprava stříška `v`. Na listu stojí 169 bez `v`, ve třetím prstenci stojí oba díly v obráceném pořadí.
- **Ve třetím prstenci je 169 taky:** místo, které přepis čte `vo`, je `v` a smyčka ze 169, zrcadlově proti řadě a přímo pod jejím `169v`.
- **Sloupec znaků na listu má zvláštní znaky kola:** 169 a 172 stojí v řadě a mimo ni jen ve třetím prstenci a tady; `sh` jako samostatný znak je na kole jen v prvním a třetím prstenci a tady stojí dvakrát, u `sals` a `saly`. 170 a 171 jsou ve čtvrtém prstenci a tady nejsou. Jestli sloupec bere z řady, nebo z prstenců, z toho rozhodnout nejde.
- **Znak 195 ve sloupci je podle RemoteFox 172** (tatáž vidlička, bledší). Znak vedený jako 169 má tečku jako 170; otevřené.
- **Oba číslované znaky mají ve sloupci za sebou `x`:** `f 169 x` a `f e 172 x`. `v` sloupec nemá ani jednou.

Podrobně: [zápis](remotefox_analyza_kola_pokusy.md#co-stoji-ve-sloupci-znaku-f66r-a-odkud-z-kola-to-je), I71.

### Slova sloupce spojená s kolem

[toggle] Obrázek a co na něm je: slova sloupce spojená čarami s místy kola

![Kolo f57v vlevo a list f66r vpravo; každé slovo levého sloupce listu je spojené čarou s místem kola, které je mu nejblíž](images/teorie/f66r_slova_cary_na_kolo.jpg)

Kolo vlevo, list vpravo, tak jak leží obě půlky archu. Od každého slova levého sloupce listu vede čára k místu kola, které je mu nejblíž ([teorie 22](remotefox_analyza_spojeni_dokumentu.md#teorie-22-slova-sloupce-a-kolo)); slova se stejným místem mají stejnou barvu. Silná čára: slovo je na kole celé. Tenká: liší se o písmeno. Čárkovaná: sedí ze dvou třetin. Tečkovaná: místo bylo blízko jen na čtení do 2. 11. 2026. Šedě podložená slova nemají na kole nic blízkého.

- **Dvě trojice slov o písmeno vedle vedou každá do jednoho místa:** `sals`, `saly` a `salf` k `saly` na začátku prvního prstence, `rary`, `dary` a `fary` k `y` `dar` ve čtvrtém.
- **Celá jsou na kole tři slova:** `saly` a `saiin` stojí v prvním prstenci hned vedle sebe, z obou stran čáry začátku; `dary` jen jako dvě položky v opačném pořadí.
- **`qotesy` má dvě čáry,** protože `otey` stojí v prvním i ve třetím prstenci.
- **Od 2. 11. 2026** je `y` `dar` `y` `d` `as` a `o` `r?` je `o` `s?`. Čáry `rary`, `dary`, `fary` a `qor` tím ztrácejí, na čem stály, a obrázek je kreslí tečkovaně; jiné místo jsem jim nehledala. `dary` už na kole celé není: přesně stojí jen `saly` a `saiin`. Body výš a [teorie 22](remotefox_analyza_spojeni_dokumentu.md#teorie-22-slova-sloupce-a-kolo) jsou z čtení do té doby.
- **Bez čáry zůstala `ykaly`, `qolsa` a `raral`.**
- **Čáry jsou tabulka ve skriptu, ne měření.** Dá se ručně přepsat (`LINKS` v `scripts/figures/f66r_wheel_lines.py`) a obrázek se překreslí. Co je kterému slovu nejblíž a kolik to váží proti náhodě, je změřené zvlášť ([zápis](remotefox_analyza_kola_pokusy.md#jsou-slova-sloupce-f66r-bliz-tomu-co-je-psano-na-kole-nez-stejne-vzacna-slova-knihy), I84): mimo ty dvě trojice a `saiin` sloupec kolu blíž není. Přepočítáno 12. 10. 2026 s dnešním čtením kola; čáry i závěr vyšly stejně.

### Slova sloupce po částech

[toggle] Obrázek a co na něm je: části slov a kde na kole stojí

![Kolo f57v vlevo a list f66r vpravo; slova levého sloupce rozdělená na části a každá část spojená čarou s místem kola, kde stojí](images/teorie/f66r_casti_slov_cary_na_kolo.jpg)

Totéž bez ruční tabulky: slovo se rozdělí podle pravidel projektu a čára vede od části k místu, kde ta část na kole doslova stojí. Nejdřív řez slitých slov z korpusu (`rary` = `r` + `ary`, `sals` = `sal` + `s`, `salf` = `sal` + `f`, `qolsa` = `qol` + `sa`, `raral` = `rar` + `al`; ostatních deset slov korpus nedělí), potom každý kus na začátek, jádro a koncovku. Části jsou napsané pod slovem.

- **Celá stojí na kole dvě slova:** `saly` a `saiin` (černě).
- **Z částí o dvou a více znacích stojí na kole samy tři:** `ar` (z `rary`, `dary` a `raral`) na třech místech, `ol` (z `ykeol` a `doly`) jako `o` `l` v prvním prstenci, `aiin` (ze `saiin`) ve třetím a čtvrtém.
- **`qo` je na kole jen uvnitř `qokar`,** jediného slova kola s `q`; vedou k němu všechna čtyři slova na `qo-` (čárkovaně).
- **`al`, `ke`, `kal`, `far` a `tes` na kole samy nestojí** (šedě). `al` a `ke` jsou uvnitř patnácti a dvanácti slov kola, `kal` ve čtyřech, `far` a `tes` nikde.
- **Jednotlivé znaky jsou bez čar** (modře): každý je na kole značkou na jednom až osmi místech, čar by bylo 119 (do 2. 11. 2026 114: `s` a `d` přibyly po jednom a `r` ubylo) a nic by neříkaly.
- **Proti obrázku výš zmizely čáry „o písmeno vedle“ a `dary` jako `y` `dar`:** tady se bere jen slovo nebo část, která na kole stojí doslova.

Řada sedmnácti se nepočítá, je to abeceda. Hranice částí na listu jsou odhad podle počtu znaků. Skript `scripts/figures/f66r_wheel_parts.py`, místa všech částí i jednotlivých znaků ve výpisu `data/results/2026-10-08_f66r_wheel_parts/f66r_wheel_parts_run.txt`. Přepočítáno 12. 10. 2026 s dnešním čtením kola; vyšlo stejně.

### Co není ověřené

Je to první čtení přepisu, nic z toho není změřené proti náhodě a sken jsem znak po znaku neprocházela. Podle hlavičky přepisu psala stranu s kolem ruka 1 a celý list f66 ruka 5; i to je jen z přepisu. Rozbor dopodrobna je v plánu ([Co dál](TODO.md), bod 11).

## List f49v: sloupec před řádky a v něm řada pěti

Třetí místo v knize, kde stojí něco jako klíč: [sken f49v](data/scans/f49v.jpg). List herbáře, ruka 1, tedy táž ruka, která psala kolo. Před každým z 26 řádků stojí na levém okraji jeden znak, a vedle pěti z nich bledé arabské číslice 1 až 5.

![List f49v](images/teorie/f49v_sken.jpg)

Tentýž list se čtením v latince: znak sloupce vlevo od něj červeně, znaky psané číslem fialově, v textu nad každým slovem modře, jako na obrázcích kola a listu f66r. Číslice 1 až 5 na okraji popsané nejsou, jsou vidět vedle druhého až šestého znaku (`o` `r` `y` `e` `140`). Tři znaky, které přepis píše číslem, čteme `r` (RemoteFox, 12. 10. 2026): 192 a 164 ve sloupci a 243 v řádku `oaiin cheky r cho …`. Kde které slovo na řádku stojí, hledal skript z inkoustu stejně jako na f66r (`scripts/figures/f49v_figure.py`, výpis `data/results/2026-10-11_f49v_figure/f49v_figure_run.txt`).

![List f49v se čtením v latince u každého znaku sloupce a nad každým slovem](images/teorie/f49v_sken_s_prepisem.jpg)

Přepis jako čistý text, ve dvou sloupcích: znak sloupce, řádek textu. Číslo 140 je malý oblouček `ɔ`, pro který přepis nemá písmeno. Kde přepis píše 192, 164 a 243, stojí `r`: ve sloupci u řádků 11, 15 a 18 a jako třetí slovo řádku 23. Čárka je nejistá mezera, mezera za `dcheol` a podobně je místo, kde řádek přerušuje kresba.

```
f    kshor shol cphokchol chcfhhy
o    qokchy qokchod sho ckhy
r    chotchy chcthy cthey koddy
y    okeodsho chotshol dam
e    shol shodaiin qotchar
140  qotchy chokchy choky
k    chotchy chodaiin dan
s    qoteees cheo daiin,dol
p    ochor sheeod ksheo,dl
o    q'oksho,daiin shckhy,dar
r    dchol cthol daiin choky
y    ochokeey ckhey daiin dain chokag
e    qokeol,chokeeody otol kcho,s chol daiin
140  fchochor shol tchol opcheodal dchsy chotchy
r    dcho d chol chokchodaiin chokchy tchol okchokol
p    tchotchey chokeeodol rcheey otchodar dcho dchog
o    shocho oaiin sheo choty
r    qotcho cheol chol,s cho,chcthey dcheol chotchody
y    chokeo sho cheor cheokchet chor daiin,dy daiin qokg
e    oaiin chy daiin chol chaiin kshardy chokchy
140  qokeaiin cheo chor choteey kcheol dain cho daisin
d    chokaiin cho dls chariin daiin chain dy chetcho dy
y    oaiin cheky r cho rchseesy kchor sol chctho s
e    qotcheol chey chor chokaly chor,dal chaiin,d
k    chol chor ches chkalchy chokeeoky chokoran
y    ykchokeo r cheey daiin
```

### Co na něm stojí

1. **Jediný sloupec v knize, kde se nějaká řada opakuje celá.** Znaky jdou `f o r y e ɔ`, pak `k s`, pak `p o r y e ɔ`, `r`, `p o r y e ɔ`, `d y e k y`: šestice třikrát, poprvé s `f`, podruhé a potřetí s `p`. Přepis píše `r` druhé a třetí šestice číslem 192 (tvar „2“) a `r` mezi nimi číslem 164; RemoteFox čte všechna tři jako `r` (12. 10. 2026). Proti zamíchání p 0,001; sloupec f66r ani značky na f76r, f75v a f69r nic neopakují ([značky nastavení](docs/pozorovani/znacky_nastaveni.md#verdikt)).
2. **Číslice 1 až 5** stojí u druhého až šestého znaku první šestice (`o r y e ɔ`). Tvary jako foliace (otevřená čtyřka, pětka s praporkem), tah o čtvrtinu tenčí než sloupec; kdo a kdy je psal, nerozhodnuto ([číslice](docs/pozorovani/cisla.md#2-cislice-1-az-5), [výřez](docs/pozorovani/rada_znacek.md#f49v-proti-kruhu-spolecne-tvary-ano-poradi-ne)).
3. **S kolem má sloupec společné tvary, ne pořadí.** `p`/`f` (9. místo řady), `o` (1.), `r` (4.), druhý tvar `r` (12.), `y` (15.), `k` (7.), `d` (3.). Nejpevnější spojení: kolo má na 4. a 12. místě dva různé tvary `r` a sloupec používá oba a rozlišuje je stejně. Pořadí nic nedokládá: s tím, co je jisté, dá tak dobrou shodu 46 % všech pořadí šestice.
4. **`e` sloupce je obyčejné `e` textu,** ne znak šestnáctého místa; oblouček `ɔ` (140) na kole protějšek nemá, není to 172 (tři výskyty jsou tři různé tvary). Dřívější „7 z 20 000“ platilo jen pro ztotožnění, která na skenu neobstála ([zápis](docs/pozorovani/rada_znacek.md#f49v-proti-kruhu-spolecne-tvary-ano-poradi-ne)).
5. **Ani jeden ze čtyř číslovaných znaků kola tu není** (169 až 172); sloupec má vlastní oblouček 140; 192 a 164, které přepis vede číslem, čteme `r`. Na f66r jsou 169 a 172. f49v se tedy ke kolu váže jen přes obyčejná písmena.
6. **Proti sloupci f66r** ([tabulka po znacích](remotefox_abeceda.md#tabulka)): oba sloupce mají `o`, `y`, `d`, `s`, `f`/`p`, `r`, `e`; f49v má navíc `k`, f66r navíc `l`, `t`, `x`, `sh`, `air`. Z řady sedmnácti chybí oběma zároveň `v`, `m`, 170 a 171.

Podrobně: [řada značek](docs/pozorovani/rada_znacek.md#tri-mista), [značky nastavení](docs/pozorovani/znacky_nastaveni.md), literatura o řadách jako klíčích ([f57v v literatuře](docs/reserse/f57v_literatura.md)).

## List f76r: devět znaků vedle dlouhého odstavce

Čtvrté místo, kde před řádky stojí samostatné znaky: [sken f76r](data/scans/f76r.jpg), lázeňská část, ruka 2, hlavička „text“. První odstavec má 29 řádků a u devíti z nich stojí v levém okraji jeden znak: u řádků 4, 6, 8, 11, 14, 17, 21, 24 a 29, tedy po 2, 2, 3, 3, 3, 4, 3 a 5 řádcích. Čtou se `s d q s o l k r s`. Řádky, u kterých stojí, začínají `qokedy`, `qoaiin`, `qotedshedy`, `chorshedy`, `dcheedy`, `sheedy`, `soin`, `cheo`, `oteey`.

![List f76r](images/teorie/f76r_sken.jpg)

Celý list s přepisem: nad každým slovem jeho čtení (notace jako u f66r), vlevo červeně čtení znaků okraje:

![List f76r s přepisem nad každým slovem a se čtením devíti znaků okraje](images/teorie/f76r_sken_s_prepisem.jpg)

Co o tom víme: `s` je tam třikrát, takže to nejsou pořadová čísla, a rozestupy jsou nepravidelné. Šest z devíti znaků je v řadě sedmnácti na kole (`s d o l k r`), `q` na kole není vůbec. Pořadí `o l k r` se s řadou (`o l d r … k`) neshoduje ([měření sloupců jednotlivých znaků](docs/pozorovani/cisla.md#f76r-f75v-f69r)). Jestli jsou to značky úseků odstavce, nebo nastavení jako sloupec na f49v, změřené není; proti f49v je rozdíl v ruce (2 proti 1) a v tom, že tu znak není u každého řádku.

## Co o kole a sloupcích říká literatura

Otázka RemoteFox (6. 10. 2026): „To si toho nikdo nevšiml? Vždyť je to podezřelý.“ Všimli si toho od začátku, a nikdo to nedotáhl. Celá rešerše se zdroji je v [dokumentu](docs/reserse/f57v_literatura.md); citáty z webu prošly nástrojem, který stránky převádí na text, takže nejsou ověřený opis, D'Imperio je čtená přímo.

- **Tiltman (přednáška 1967, tisk 1968)** jmenuje f49v, f57v a f66r jako jednu skupinu stránek, kde znaky stojí jednotlivě a v řadách. O f57v: posloupnost „must surely have some significance“; jeden kruh má 17 znaků čtyřikrát.
- **D'Imperio (1978)** je vede v oddílu „Linear Sequences that Look Like Keys“ (f1r, f49v, f57v, f66r, f69r, f76r). f57v podle ní „has been subjected to much attention by students as a possible key“, a zároveň: „No consistent alphabetic or numeric order can be traced from one to the next.“ Název „řady podobné klíči“ je tedy starý a od začátku bez dokladu.
- **Brumbaugh (sedmdesátá léta)** je jediný, kdo s nimi soustavně pracoval jako s klíči (f1r, f17r, f49v, f66r, f76r a druhý prstenec f57v) a postavil z nich tabulku písmen na číslice. Tiltmana nepřesvědčil a nikdo to nepotvrdil. Známe to jen z D'Imperio.
- **Stolfi (1999), podle Mardleho:** rozdíly mezi čtyřmi průchody řady ukazují, že `f` a `p`, `j` a `d` a znaky šestnáctého místa jsou varianty téhož. Jsou to tatáž tři místa, která jsme z přepisu vyčetly samy ([tabulka](#druhy-prstenec-rada-sedmnacti)). U f66r si všiml, že **34 = 2 × 17**, a navrhl číst sloupec jako 17 dvojic; a že f66r je na stejné straně stejného archu jako f57v (z hlaviček přepisu potvrzeno, oddíl výš).
- **Po roce 2000** se o nich píše neutrálně jako o „key-like sequences“ s dodatkem, že souvislost s šifrou nikdo neprokázal (Zandbergen). Výklad obsahu f57v hlavní proud nemá: noční hodiny nebo sluneční hodiny a světové strany (Pelling), počítání dnů (J. K. Petersen), číslice nebo tabulka (Emma May Smith), šifrovací kotouč (jen na fóru, bez testu).
- **Číslice 1 až 5 na f49v:** podle Reedse (1998) připomínají ruku foliace, podle Zandbergena (1999) mají stejný inkoust jako sloupec, podle Pellinga (2009) jsou ze 16. století. Shoda není, stejně jako u nás ze skenu.
- **Test „řada nebo sloupec je klíč nebo nastavení pomůcky“ v recenzované práci rešerše nenašla žádný.** Jen neformální pokusy na fóru bez výsledku. Měření se zasazenou kontrolou, jaká jsou v tomhle spisu, k těm listům nikdo nezveřejnil; a čtení „značka je stav pomůcky, ne abeceda klíče“ rešerše u nikoho nenašla.

Neotevřené zůstaly Tiltmanův originál, Brumbaughovy vlastní práce a Pellingova kniha.

## Hypotézy k ověření

Seznam věcí, které si RemoteFox o kole myslí a které zatím nikdo nezměřil. Každá má u sebe, čím by se dala ověřit. Co se ověří, odsud zmizí a zapíše se k příslušnému oddílu výš.

| č. | hypotéza | čím by se dala ověřit | stav |
|---|---|---|---|
| 1 | **Prstence 1 a 3 jsou jeden text a čte se nejdřív třetí, potom první.** Do třetího se nevešel, tak pokračuje ve vnějším. | Šev mezi koncem třetího a začátkem prvního je jediné místo, z toho se rozhodnout nedá. Zbývá obsah: jestli se skupiny značek v prvním prstenci vztahují ke slovům třetího a naopak, a jestli se dvojice, které stojí v obou (`o d`, `s y`), v prvním chovají jako pokračování. | ověřeno: spoj drží, pořadí nerozhodnuto, „nevešel se“ nesedí: [spoj prstenců 1 a 3](#spoj-prstencu-1-a-3) |
| 2 | **`dairal` vně kruhu znamená něco jako „start“.** | Kde stojí zbylé čtyři výskyty slova `dairal` v rukopisu: jestli na začátku řádku, odstavce nebo stránky častěji, než by vyšlo náhodou. Na f66r stojí v textu, ne ve sloupcích. | ověřeno, nerozhodnuto: [kde stojí `dairal`](#kde-stoji-dairal) |
| 3 | **Text prstenců 1 a 3 se možná čte zprava doleva.** | Slova obou prstenců rozložit na začátek, jádro a koncovku jednou popředu a jednou pozpátku a porovnat, kolik jich dá platný tvar. A totéž u skupin značek: jestli pozpátku sedí na sousední slova líp než popředu. | ověřeno: zprava doleva se nečtou, ani písmena, ani položky: [směr čtení](#smer-cteni) |
| 4 | **První čtvrtina třetího prstence je zápis rewrite rule se dvěma příklady:** `o d` `okeeod` a `l o` `lkeeol`, tedy `o` + `kee` + `od` a `l` + `kee` + `ol`. | Projít všechny skupiny značek v obou prstencích a spočítat, kolikrát značky sedí na kraje slova za nimi; proti tomu tytéž značky rozházené mezi slova náhodně. Zatím známo: sedí to právě u těchhle dvou. Otevřené: `o d` jsou poslední dva znaky slova `okeeod` v tom pořadí, jak stojí, kdežto `l o` jsou poslední dva znaky slova `lkeeol` obráceně ([poznámka](#poznamka-k-hypotezam-3-a-4-jeden-priklad-sedi-popredu-druhy-pozpatku)). | ověřeno: dva příklady jsou na kole jediné, dvojčata v knize mají jen po sloučení `k` a `t`, jinde na kole pravidlo neplatí: [dva příklady pravidla](#dva-priklady-pravidla) |
| 5 | **Prstence 1 a 3 jsou návod, jak se staví šev,** tedy jak poslední znak slova určí začátek dalšího. | Dvojice značek vzít jako dvojici „poslední znak, první znak“ a podívat se do tabulky švu z textu rukopisu, jestli jsou to dvojice, které text u sebe má nápadně často nebo nápadně zřídka. Částečně zkoušeno jinou cestou ([zápis](remotefox_analyza_kola_pokusy.md#jsou-dvojice-znacek-zamena-a-jsou-to-znaky-ze-zacatku-slov)). | změřeno 10. 10.: poslední značka skupiny jako konec a slovo za ní sedí na tabulku švu u 12 skupin ze 14; šest dvojic je samo dvojicí ze švu, tři v pořadí a tři obráceně: [značky a slovo jako příklad pravidla](#znacky-a-slovo-jako-priklad-pravidla), I90 |
| 6 | **Střed říká, kdy použít které pravidlo.** Je rozdělený na čtvrtiny stejně jako řada, která je čtyřikrát dokola. Postavy na sebe ukazují a říkají něco o čtvrtinách, něco jako „když jsi tady, použij tuhle část“ nebo „v dalším kroku tuhle“. Některé mají dvě ruce, jiné jednu. | Poloha se změřit dá a sedí zhruba: čtyři nápisy psané paprskem od středu leží na 57°, 135°, 224° a 334°, čtyři opakování řady začínají na 46°, 135°, 220° a 309° (rozdíl 11°, 0°, 4° a 25°). V každé výseči mezi paprsky je jedna postava. Ruce jsou popsané [u středu](#ruce-postav-a-hranice-ctvrtin): horní a dolní postava mají dvě, levá a pravá jednu, a všech šest rukou končí u hranic čtvrtin. Zbývá: jestli počet rukou určuje, který prstenec se použije (dvě ruce, druhý prstenec?), a podívat se, jestli se text prstenců 1 a 3 liší čtvrtinu od čtvrtiny tak, aby to dávalo čtyři sady pravidel. Řada sama se mezi čtvrtinami liší jen devátým místem (`f`, `f`, `p`, `p`). | poloha a ruce popsány; střed čtený jako přechodový graf je [u středu](#prechodovy-graf-stredu); zbytek ne |
| 7 | **Přechody v textu téhož písaře jdou najít na kolech.** Až budou vedle sebe všechny začátky slov, všechny kořeny a všechny koncovky, možná v nich budou vidět rewrite rules a to, které pravidlo co kam na kole přehodí. | Projet výstup téhož písaře (podle hlavičky přepisu psala kolo ruka 1, list f66r ruka 5) a udělat statistiku přechodů: co za čím následuje, začátek, kořen a koncovka uvnitř slova a konec slova proti začátku dalšího. Pak vypsat všechny začátky, všechny kořeny a všechny koncovky a položit je vedle prstenců kola, aby se na to dalo dívat. Nakonec hledat, která pravidla by ty přechody dala a kam by které pravidlo na kole vedlo. | podklad k dívání je hotový: [přechody vedle kola](docs/pozorovani/spojeni_prechody.md); úhlopříčka v pořadí řady v nich není, u čtvrtého prstence test nevidí ([zápis](remotefox_analyza_kola_pokusy.md#jdou-prechody-v-textu-tehoz-pisare-najit-na-kole), I74) |
| 8 | **Slova přechodového grafu středu, a ideálně celé čtvrtiny kola, jdou podrtit statistikou.** | Vzít osm nápisů středu (přechody [grafu](#prechodovy-graf-stredu)) a všechny položky každé čtvrtiny a hledat, čím se čtvrtiny a přechody od sebe liší: začátky, kořeny a koncovky slov, zásoba znaků, které značky kde stojí; proti týmž položkám rozdaným mezi čtvrtiny náhodně. Co už je známo: ze slov středu stojí 7 z 9 v celé knize jen tady ([slova kola](#slova-ktera-jsou-jen-tady)); čtení „v téhle čtvrtině přidej koncovku“ jako celek od náhody rozeznat nešlo (62 slov na čtyři čtvrtiny, náhodné rozdání dá stejně silný vzor ve 22 až 32 % případů), jen první čtvrtina vyčnívá slovy na `-s` ([zápis](#dva-priklady-pravidla), rychlý počet bez skriptu). | změřeno, nic: čtvrtiny se neliší víc, než unese sedm zkoušených rysů, a nápisy středu se slovům svých čtvrtin nepodobají víc než cizím ([zápis](remotefox_analyza_kola_pokusy.md#lisi-se-ctvrtiny-kola-a-jdou-napisy-stredu-se-ctvrtinami-ktere-spojuji), I73) |
| 9 | **S páry písmen z možných rewrite rules se v textu téhož písaře něco děje.** | Vzít dvojice značek z prstenců 1 a 3 (`o d`, `l o`, `s y`, `l m`, `f o`, `a r`, `v r`, `o k`, `l y` a trojici `d o l`; `l m` se při měření četlo ještě `l g`) a v textu téhož písaře spočítat, jak se chovají: jak často stojí oba znaky vedle sebe, na švu mezi dvěma slovy a na dvou krajích téhož slova, jestli se jeden druhým střídá ve slovech se stejným zbytkem, a jestli se to mění podél řádku nebo stránky. Proti jiným dvojicím stejně častých znaků. Co už je známo, ale jen nad celým textem, ne po písařích: jako záměna jednoho znaku na kraji slova dvojice nevycházejí ([zápis](remotefox_analyza_kola_pokusy.md#jsou-dvojice-znacek-zamena-a-jsou-to-znaky-ze-zacatku-slov), I37); poslední značka a první znak slova za ní se chovají jako šev ([zápis](remotefox_analyza_kola_pokusy.md#posledni-znacka-a-prvni-znak-slova-za-ni-k-sobe-patri), I38); kraje `o…od` a `l…ol` nosí v knize tytéž středy ([dva příklady pravidla](#dva-priklady-pravidla), I68). | **slabé:** dvojice z kola stojí ve slovech vedle sebe (`ol`, `ok`, `od`, `ar`) častěji než jiné dvojice podobných znaků, v obou pořadích; jestli víc u písaře kola, test nerozliší; nic víc. Záměnu a oblékání test u kola nevidí, takže o nich neříká nic. [zápis](remotefox_analyza_kola_pokusy.md#deje-se-s-dvojicemi-znacek-z-kola-neco-v-textu-tehoz-pisare), I76 |
| 10 | **Nápis latinkou u kresby dvou kol na f66r se čte `u en mue clef`,** starofrancouzsky „kde se v tom mění klíč“; voynichový nápis nad ním, šipka dolů a pod ní jeho čtení. | Větší sken rohu, čtení naslepo, slovník staré francouzštiny. | neověřeno; jisté je jen `m` a `u` druhého slova: [kapitola](#napis-latinkou-u-kresby-dvou-kol-na-f66r-u-en-mue-clef) |

### Popisky jako hlavní opora

> „Ty popisky jsou, co mě přesvědčuje o tomhle. Popisky maj z velký části písmena navíc na začátku, to samý co písmena na začátku řádku; moje hypotéza je, že je to nastavení šifrování. Popisky jsou stejný pro různý věci na stránkách: tohle značí, že ta šifra vrací pro různý slova stejný výsledky, a naopak, pro stejný slova na různých stránkách je ten tvar různý. `otedy` bude jednou trubka a jindy žena, ale to je protože ta šifra má různý nastavení a dává stejný output symbol pro různý věci na různých stránkách nebo částech.“

Tvrzení má čtyři části a měření k nim říkají různé věci.

| co RemoteFox říká | co je změřeno | jak to vychází |
|---|---|---|
| popisky mají na začátku písmeno | popisek s jádrem na `k` má `ok` v 92 %, `qok` ve 2 %, holé `k` v 6 % (D9); 53 % popisků zodiaku začíná `ok-` nebo `ot-` (I3); v lázních začíná popisek na `o-` v 63 %, slovo uvnitř řádku ve 22 %, a holým `ch` nebo `sh` v 1 % proti 21,5 % (P10) | sedí: popisek začátek skoro vždy má |
| je to totéž co písmena na začátku řádku | společné: slovo, před kterým nic nestojí, dostane začátek a holým `ch`, `sh` skoro nezačíná (první slovo řádku 10 % proti 27 % uvnitř, popisek v lázních 1 % proti 21,5 %; A25, P10). Rozdílné: řádek dostává `y`, `d`, `s`, popisek `o`; z řádků tabulky švu je popisku nejblíž „po `-s`, `-r`, `-n`“ a nejdál „začátek řádku“ ([Kterému místu v textu se popisek podobá](docs/hypotezy_agenti/mechanismus.md#kteremu-mistu-v-textu-se-popisek-podoba-zmereno)). Pravidlo korpusu pro znak navíc (znak, po kterém zbyde běžné slovo) u popisků nezasáhne častěji než uvnitř řádku: 7,9 % proti 7,3 %, první slovo řádku 33,1 % ([zápis](../docs/archiv/EXPERIMENTY_do_2026-10-29.md#jsou-popisky-bezna-slova-s-jednim-nebo-dvema-znaky-navic-vpredu), I34) | napůl. Oba začátky patří slovu bez předchůdce, ale znak je jiný. Pravidlo I34 vidí jen znak před slovem, které je v textu běžné, a 47 % popisků se v textu nevyskytuje vůbec (I2): u nich nemá co najít |
| první znak je nastavení šifrování | první písmeno popisku o druhu věci neříká nic: +0,005 bitu, p 0,13 ([Nastavuje první písmeno popisku něco?](docs/hypotezy_agenti/mechanismus.md#nastavuje-prvni-pismeno-popisku-neco-zmereno)) | netestuje to: je to test četností. Nastavení, které mění význam zbytku slova, nevidí. Jestli je první znak klíčem ke zbytku, zkoušeno není (I34). Zkoušeno 7. 10. (I48): první znak konec slova neurčuje (zasazené pravidlo +6,0 odchylky, rukopis +0,1) a podobnost zbytků je stavba slov |
| stejný popisek u různých věcí, protože šifra má na různých stránkách různé nastavení | stejné slovo stojí u úplně jiných věcí u 75 slov ze 121, u slov s třemi a více výskyty u 39 ze 45; `otedy` u postavy v zodiaku, u postavy v lázni i u trubky s vodou ([prohlédnuto očima](docs/pozorovani/popisky_opakovane.md), I28). Popisek se opakuje hlavně uvnitř své stránky: 35krát proti 17,6 při rozdání; a nosí oblibu koncovek své stránky (I29). Táž rostlina v herbáři a ve farmacii (40 párů): popisek se slovům druhé stránky nepodobá, pořadí 0,50 (I29) | sedí, a je to nejsilnější opora. Stejně by to ale vypadalo, kdyby popisek nenesl nic. Převodní pravidlo mezi stránkami nad koncovkou, začátkem nebo vysokým znakem se nenašlo; klíč nad celým slovem test nevidí ([zápis](../docs/archiv/EXPERIMENTY_do_2026-10-29.md#jsou-popisky-jmena-veci-zapsana-klicem-podle-stranky), I29) |

Jedno místo, které teorie musí unést: totéž slovo stojí i **na jedné stránce** u dvou různých věcí (`oky` u dvou kořenů na f99r, `okeody` na f102v1, `daldy` a `dal` u dvou žen na f75v; I28). Tam je nastavení stránky stejné. Sedí to jen s tím, co RemoteFox říká výslovně, že šifra vrací pro různá slova stejné výsledky, tedy i při jednom nastavení. Pak ale neplatí podmínka čtení zpět z formalizace výš („na jednom nastavení neznamená jedno slovo dvě různé jednotky“) a čtenář by potřeboval kontext nebo kresbu.

Všechna měření popisků stojí na popiscích, jak jsou psané; řez slitých slov se jich netýká, protože stojí samy.

### Proč víc kol nestačí a co říkají časté tvary

Rozhovor z 6. 10. 2026. RemoteFox se ptal, kde je díra v selské úvaze, a pak úvahu obrátil. Jeho slova:

> „Proč ten stroj s různými koly, co generuje pro stejný cleartext jiný ciphertext v závislosti na nastavení znaku nebo archu, nebude mixovat významy tak, že to bude vypadat, jako že slova vedle sebe spolu nesouvisí? Něco s kolečkama je hrozně praktické, nemusíš nic psát na papír mezi, jen si něco šušníš s kolečkama a přepisuješ vždycky slabiku nebo tak něco, odečteš z koleček výstup, převedeš podle pravidel, co máš.“

> „Nepředpokládej, že ti lidi věděli, co dělaj co do šifrování; nikdo v té době nevěděl, co dělá, neexistovala žádná teorie a matematika náhody. Prostě to posrali a některé věci tam mají moc často, což typicky u šifry nechceš. OK, naše výhoda, pokud jsme schopni z toho odvodit, co posrali a proč. Možná to nepoužívali moc chytře, možná ty kola byla blbě nastavená, možná je resetovali všude na default a jen otáčeli stránkovým kolem o moc malý počet, jakože sudá, lichá, o jednu, o dvě doprava, místo poctivé rotace podle něčeho jiného.“

> „Já ti garantuju, že nikdo nedělal nějakou pokročilou matematiku, nikdo nedělal nějaké velké lookupy do tabulek. Pokud tam byla tabulka, tak jednoduchá transpozice stylem ‚když takhle zatočím kolem a tahle postava rukama ukazuje sem, zapíšu tohle místo tohohle, jinak tohle‘. Pět random písařů, různých lidí, různé stáří, vzdělání, kognitivní schopnosti, byli schopni někde u svíček ve vlhku, zatímco píšou u stolečku, followovat tak možná pět kroků.“

#### V čem úvaha sedí

Stroj se stavem pořadí řeči schová, a je to změřené: dva kotouče, které se pootočí po každém slově, mají návaznost slov 0,003 (rukopis 0,005; stroj M7 B), a tabulka otáčená posledním znakem slova stáhne vazbu sousedních tvarů na třetinu (I36). Tři malé disky na to stačí i bez čehokoli složitého: poslední znak slova (asi 5 hodnot) × znak řádku (asi 6) × arch (asi 50) je 1 500 kombinací na 35 tisíc slov, a žádný test pořadí pak nemá v jedné kombinaci dost slov.

#### Co žádná složitost stavu neschová

Jak často se který tvar píše. Četnost tvaru je průměr přes všechna nastavení; čím důkladněji disky míchají, tím je plošší. Důkladné míchání a pár hodně častých tvarů nejdou dohromady. Rukopis má pár hodně častých tvarů, takže pomůcka, ať měla disků kolik chtěla, ve skutečnosti míchala málo. V obráceném čtení RemoteFox je to místo, kde to pokazili, a tedy místo, kudy se dá dovnitř.

#### Pozorování, která k tomu patří

Všechna už v projektu stála; nové je číst je jako stopy po tom, jak se s pomůckou zacházelo.

| pozorování | čísla | co by to říkalo o pomůcce |
|---|---|---|
| použito je asi procento nastavení | slovo o deseti místech by mělo 77 760 až 116 640 nastavení, v textu je jich 935 až 1 317 (A13) | pomůcka sedí skoro pořád v několika polohách |
| počet `e` vypadá jako počítadlo, které většinou stojí na nule | žádné 65,8 %, jedno 22,1 %, dvě 11,2 %, tři 0,9 % (A14) | výchozí poloha a malé kroky od ní |
| tři jádra dělají skoro polovinu slov | `k` 22,4 %, prázdné 10,9 %, `ch` 10,7 % (podoba B; C6) | hodně vstupů padá na totéž políčko |
| řada na kole je čtyřikrát stejná | 17 značek × 4 (I7) | otočení o čtvrt kruhu v tom prstenci nic nezmění |
| pod sedmnácti značkami stojí málo různých věcí | v ostatních prstencích 10 až 13, 7 až 9 a 6 až 11 různých věcí (I32) | víc poloh dává stejný výstup. Dosud jsme to četly jako „kolo nemá dost místa, aby bylo klíč“; v tomhle čtení je to ta chyba, ze které padají časté tvary i stejný tvar pro různé věci. **Pozor, z obrázku to neplyne:** věci se v prstencích skoro neopakují (44 různých z 54, 29 z 31), jen je slovo širší než značka ([co se na kole opakuje](#prstence-2-a-4-znaky)) |
| značky u slov jsou ze začátku řady | 75 % značek u slov je z řady sedmnácti a z nich 83 % z jejích prvních sedmi míst (I31); sedm míst ze sedmnácti je 41 % | kolem se točilo jen kousek od začátku. Stojí to na dvaceti až třiceti položkách |
| arch hýbe jen drobnostmi | s archem se nejvíc mění počet `e` před `y` (9,2 % vlastní nejistoty), `a` nebo `o` před `l`/`r` (6,4 %), `q` před `o` (5,1 %); délka slova 1,3 % (H9). Pořadí oblíbenosti zadních kusů mezi archy drží na 0,68 až 0,75, pootočený kotouč dá 0,07; slova, která se na arších shlukují, mají v 91 % stejný konec (H4) | stránkové kolo jádrem nehýbe, nebo se točí tak málo, že vyjde sourozenec téhož tvaru: „o jednu, o dvě doprava“ |
| stav má jeden článek a na konci řádku se vrací do klidu | slovo o dvě dál kolem nuly (F16, F17), přes konec řádku nic (E1) | „resetovali na default“; pět kroků u svíčky, žádný stav, který by se vlekl |

#### Co z toho skládáme: slévání a stav

Výklad, ne měření. Pomůcka je slabá: krátký stav, málo poloh, arch otáčí drobnostmi. Takhle slabý stroj by ale měl pořadí řeči pouštět, a rukopis ho nepouští. Nejjednodušší východisko je věta RemoteFox o popiscích: šifra vrací pro různá slova stejný výsledek. Když pomůcka sype velkou část vstupů do několika políček, vysvětlí jedna chyba tři věci: časté tvary, slabou vazbu sousedů a stejný popisek u různých věcí. Cena: takový text nejde jednoznačně přečíst zpět ani tomu, kdo pomůcku má; čte se s kontextem nebo s kresbou. Výhrada z měření: samotné slévání pořadí neschová. U zkratek hesel, které slévají taky, zůstalo v jádrech 0,047 bitu proti nejvýš 0,003 v rukopisu. Muselo by to být slévání a stav dohromady. Stroj se sléváním a stavem by se dal postavit; měřit ho statistikami tvaru textu se od 19. 10. 2026 nedělá.

### Šifra není neefektivní

> „Ta šifra není neefektivní. Není to tak, že pro znak cleartextu generuje slovo. Spíš pro slabiku generuje jinou slabiku, nebo maximálně jedno slovo. Vedou mě k tomu ty popisky; nejsou moc dlouhé. Aby pořád něco sdělovaly, musí to být šifra, co nepřidává moc obalu. U běžných vět by se to mohlo ztratit, protože třeba rozděluješ výstupní slova na víc menších a je to OK, ale tady ne. Alternativně by popisky mohly být čísla, na která se pak odkazuje někde vevnitř? Pak by asi pořád mohly být krátké; jen nápad, malá priorita.“ (RemoteFox, 6. 10. 2026)

- **Popisky jsou krátké:** 87 % z nich je jedno slovo (I1); popisek v lázních má 5,30 znaku, slovo textu 4,44 (P10).
- **Psané slovo nese tolik co slovo textu:** 8,9 bitu, slova jazyků 8,3 až 11,3 (C1), a slovník rukopisu, jak je psán, odpovídá slovu za slovo textu, ne slabice na slovo ([zápis](../docs/archiv/EXPERIMENTY_do_2026-10-29.md#jak-by-dva-male-kotouce-daly-slovnik-rukopisu)). Jednotka „slovo nebo krátká skupina slabik na psané slovo“ s tím sedí.
- **Co to z hypotézy vyřazuje:** šifry, kde psané slovo nese jedno písmeno (tabulka písmeno na slovo, rozvláčná šifra typu Naibbe, řídká zpráva ve výplni). Jednoslovný popisek by v nich nesl jedno písmeno a nic by nesděloval. Tyhle podoby jsou tedy mimo teorii kola, ať dopadnou jakkoli; lamač tabulky „písmeno na slovo“ (F27) o ní nerozhoduje.
- **Co to dělá se sléváním:** krátký popisek a slévání jdou dohromady. Popisek pak říká třídu věcí, ne věc, a co přesně, ukáže kresba vedle něj.
- **Popisky jako čísla, na která se odkazuje uvnitř** (malá priorita). Co k tomu je: popisky zodiaku nejsou jednotně psaná číselná řada (I18), sousední slova nepočítají (F19), v jednom prstenci se popisky opakují (`okaly` třikrát na f72r2; I15), a ze slov popisků stojí v textu právě jednou 8 % (I11). Odkaz jedna ku jedné by čekal ta poslední dvě čísla jinak. Zkoušeno to přímo není.

### Co je v hypotéze ještě otevřené

Seznam děr z rozhovoru 6. 10. 2026, od té, která rozhoduje nejvíc. RemoteFox: „Mám pocit, že jsme blízko dobré hypotézy, jen ji to chce dořešit a konkretizovat.“

1. **Jednotka vstupu: slabika, nebo slovo.** Bity sedí na obojí podle podoby textu: psané slovo nese tolik co slovo jazyka, jednotka po posledním rozdělení tolik co slabika ([tabulka](docs/pozorovani/bucket_korpus.md#kolik-nese-jedna-jednotka-podle-podoby-textu)). Rozhoduje to, jaký stroj se staví; pomůže [bucket korpus](docs/pozorovani/bucket_korpus.md#bucket-korpus-zadani-a-co-vyslo).
2. **Kam do slova stav sahá.** Vidět je na okrajích: začátek jde za koncem předchozího slova, koncovka za archem. Jestli pomůcka míchá význam, musí sahat i do jádra. Jedno číslo říká, že slabě sahá: konec předchozího slova ví o jádru dalšího slova 0,067 bitu v podobě A a 0,117 v podobě B, v B stejně jako o jeho začátku (0,116); po opatrném řezu 0,138 a 0,154 (D19). Jádro nese 3,7 až 4,6 bitu, takže je to pár procent: míchalo se málo.
3. **Odkud je slévání.** Tři kandidáti, kteří se nevylučují: vstup se před zápisem ořízne (začátek slova nebo první slabika, takže různá slova se stejným začátkem vyjdou stejně); kolo má pod víc polohami totéž; a polohy, které se skoro nepoužívají. Nezodpovězená otázka na RemoteFox, který tajné abecedy rukou psal: když se zkracuje z hlavy a rychle, bere se začátek slova, nebo jeho kostra?
4. **Kdo to četl.** Se sléváním text nejde přečíst bez kontextu. Buď to byla pomůcka pro toho, kdo obsah znal, nebo čtení nahrazovaly kresby.
5. **Co je sloupec `p o r y e ɔ`:** rozvrh nastavení po řádcích, nebo jiný zápis téhož, co jinde nese znak u prvního slova ([oddíl](#list-f49v-sloupec-pred-radky-a-v-nem-rada-peti)).
6. **Co do hypotézy nepatří.** Přeskládání slov: podle RemoteFox chce mezikrok na papíře, nadělá chyby a na celou knihu je nepraktické ([Provedení](../docs/archiv/SIFRA_2026-10-13.md#provedeni)). A šifry, kde psané slovo nese jedno písmeno ([Šifra není neefektivní](#sifra-neni-neefektivni)).

### Jiná vysvětlení týchž věcí

Než se stroj se sléváním a stavem postaví, co jiného vysvětlí totéž: pár hodně častých tvarů, žádné pořadí sousedních slov a stejný popisek u různých věcí.

| vysvětlení | časté tvary | žádné pořadí | stejný popisek u různých věcí | co ho od slévání se stavem odliší | stav |
|---|---|---|---|---|---|
| **slévání a stav** (tenhle oddíl) | vstupy padají na několik políček | krátký stav a slévání dohromady | různé věci padnou na totéž políčko | | neměřeno |
| **postup bez čitelného obsahu** | obliba písaře | slova se losují | popisek je slovo v oblibě stránky | při daném stavu (týž arch, týž znak řádku, týž konec předchozího slova) nezbude žádné pořadí; u slévání se stavem by tam zbýt mělo | popisuje text nejlíp ([Hypotézy](HYPOTEZY.md#postup-bez-citelneho-obsahu)) |
| **časté tvary jsou výplň, zpráva je v menšině slov** | výplň je častá z konstrukce | výplň pořadí rozředí | popisek je slovo zprávy, ne výplň | popisky by měly být ze vzácných slov (jsou: 47 % se v textu nevyskytuje), ale proud vzácných slov by měl mít pořadí, a nemá (F13). Odporuje „šifra není neefektivní“ | oslabeno |
| **zprávu nese malý kus slova, zbytek volí písař** | písař má oblíbené tvary | nosný kus je malý | | jednoslovný popisek by nesl jedno písmeno; u rukou 2 a 3 žádný kus slova nosič není (F24) | oslabeno |
| **zdroj bez pořadí řeči** (výčet, hesla) ve zkratce | zkratka slévá | pořadí ve zdroji není | zkratka dvou hesel vyjde stejně | skutečné seznamy pořadí mají (F11); zkratka píše slova, která v rukopisu nejsou | slabě vyloučeno |
| **popisky jsou čísla, text položky** | | | číslo se může opakovat | výše; neměřeno přímo | malá priorita |

Od postupu bez obsahu se slévání se stavem liší v jediné měřitelné věci: **uvnitř jednoho stavu má pořadí zbýt.** To je test se stavem „poslední znak předchozího slova“ a se stavem „první znak řádku“, počítaný uvnitř archu. Druhá věc, která by je odlišila, je stavba slévání: jestli jsou rozdělení začátků slova po různých koncích předchozího slova **totéž rozdělení pootočené o pár míst** (bod 11). Losování z obliby žádný důvod k pootočení nemá, kolo ano.

### Co by teorie kola v rukopisu vysvětlila

| část | co by nechala | co víme |
|---|---|---|
| vnitřní kolo se po každém slově nastaví na jeho poslední znak | konec slova řídí začátek dalšího, a jen uvnitř řádku | šev: totéž slovo má `qo-` po slově na `-y` v 52 %, jinak v 17 % (D6); sahá i za první znak (D18); přes konec řádku se trhá |
| znak, který si písař vymyslí na začátku řádku | první znak řádku je volený, liší se od znaku nad sebou, a slovo za ním se řídí jím | stejný první znak pod sebou 267krát místo čekaných 492 (E20); znak navíc před prvním slovem u 24 % řádků (A21); znak a začátek slova za ním spolu souvisí (A23); sloupec `p o r y e ɔ` na f49v jako ten znak zapsaný stranou (E18, E22) |
| vnější kolo nastavené po stránkách | táž jednotka se na jiné stránce píše jinak, totéž slovo tam znamená něco jiného | obliba koncovek a slov po arších (H17); popisky, kde totéž slovo stojí u různých věcí (I28). Popisky jsou podle RemoteFox hlavní důvod, proč té teorii věří (jeho slova a měření k nim níž) |
| stav jako celek | sousední slova na sebe nenavazují, protože totéž slovo znamená podle stavu různé věci | návaznost slov 0,005 bitu; zasazená tabulka se stavem ji stáhne na třetinu (I36) |
| příklady na listu | položky „značka, stav, slovo“ | skupina značek na f57v končí znakem slova před sebou 7krát z 29 (I31) |

### Znak na začátku slova a zdvojení

> „Na začátcích slov jsou random znaky, někdy, ale když tam nejsou, tak protože by zdvojovaly začátek.“

Tvrzení: znak je všude, a kde chybí, zdvojil by začátek. V téhle podobě to změřené není. Co k tomu v projektu je:

- **Řádek skoro vždy začíná slovem, které začátek má** ([zápis](../docs/archiv/EXPERIMENTY_do_2026-10-29.md#cim-radek-zacina-slovem-se-zacatkem-nebo-holym), A25, vrstvený korpus). První slovo řádku má na místě začátku `q`, `o`, `d`, `y` nebo `s` v 75 % případů a v dalších 9 % začíná vysokým znakem; slovo uvnitř řádku v 51 a 9 %. Holým `ch` nebo `sh` začíná 10 % řádků proti 27 % slov uvnitř. Zápis z toho vyvodil: „čtvrtina se znakem navíc je jen viditelná část; u většiny řádků už první slovo začátek má samo, přídavek je vidět jen tam, kde by ho jinak nemělo“. [Druhá recenze](docs/pozorovani/recenze_2026-10-05_b.md) to zeslabila: celý přebytek dělají `d`, `y`, `s` (45 % proti 12 %), kdežto `q` a `o` je na začátku řádku míň než uvnitř (30 % proti 39 %); podle ní je to tatáž čtvrtina řádků jako znak navíc (A21), spočítaná jinak.
- **Znak stojí místo začátku, nepřidává se před něj** ([Proč písmeno na začátku řádku](docs/hypotezy_agenti/mechanismus.md#proc-pismeno-na-zacatku-radku-zmereno)). Po slově na `-y` začíná další slovo na `qok` nebo `qot`; po `y` na začátku řádku rovnou na `k` nebo `t`: píše se `ykal`, ne `yqokal`. Slova na `yk-` a `yt-` mají v 79 až 87 % dvojče na `ok-` a `ot-`.
- **Jediné přímé počítání zdvojení** je průzkumné, z noci na 6. 10., a do projektu se nedostalo (skript mimo repozitář, bez nuly, která drží šev, a bez zasazené kontroly). Podoba B, ruce 2 a 3, text, jak je psán, dvojice sousedních slov uvnitř řádku: jak často první znak slova opakuje poslední znak slova před ním, proti počtu, který by dala nezávislost konce a začátku.

| znak | viděno | čekáno | poměr |
|---|---|---|---|
| `o` | 38 | 105,1 | 0,36 |
| `y` | 169 | 237,1 | 0,71 |
| `d` | 6 | 14,8 | 0,41 |
| `s` | 4 | 6,8 | 0,59 |
| `r` | 14 | 51,9 | 0,27 |
| `l` | 172 | 174,5 | 0,99 |

Směr sedí s tím, co RemoteFox říká: znaky, které dělají začátek slova, stojí po slově končícím týmž znakem míň často, `l` ne. Důkaz to není. „Čekáno“ je prostá nezávislost, a šev sám dělá, že po `-y` chodí `qo-` a po `-o` něco jiného, takže část poměru je šev; je to o hranici slov uvnitř řádku, ne o znaku na začátku řádku; a je to jen text, jak je psán. Pořádné měření (7. 10. 2026, I47): platí pro `o` a `s`, pro `y` jen u ruky 1, pro `d` nestále ([zápis](remotefox_analyza_kola_pokusy.md#chybi-zacatek-slova-tam-kde-by-zdvojil-znak-pred-sebou)).

### Sloupec `p o r y e ɔ` na f49v: je to zapsané nastavení?

Otázka RemoteFox (6. 10. 2026): „Jestli to není reusovaný první znak, nastavení kolečka nebo tak; jestli nám to něco říká o tomhle.“ A pokyn: ještě jednou to prověřit. Co na listu je, popisuje oddíl [f49v: sloupec před řádky](#list-f49v-sloupec-pred-radky-a-v-nem-rada-peti); tady je prověření řádek po řádku. Je to čtení jedné stránky a rychlý počet nad korpusem mimo skripty projektu, ne měření s kontrolou.

Značka před řádkem a první slovo řádku, po cyklech:

| místo cyklu | 1. cyklus | 2. cyklus | 3. cyklus |
|---|---|---|---|
| `p` | `kshor` | `ochor` | `tchotchey` |
| `o` | `qokchy` | `qoksho` | `shocho` |
| `r` | `chotchy` | `dchol` | `qotcho` |
| `y` | `okeodsho` | `ochokeey` | `chokeo` |
| `e` | `shol` | `qokeol` | `oaiin` |
| `ɔ` | `qotchy` | `fchochor` | `qokeaiin` |

Mimo cykly: za prvním cyklem `k` `chotchy` a `s` `qoteees`; za druhým `@164` `dcho`; na konci `d` `chokaiin`, `y` `oaiin`, `e` `qotcheol`, `k` `chol`, `y` `ykchokeo`. První `p` je psané jako `f`; `qotchy` v šestém řádku má v přepisu nejisté čtení.

- **Jsou to znaky na začátku řádků, ne poznámky po straně.** Na skenu ([výřez](images/znacky/f49v_sloupec_a_cislice.jpg), horní polovina sloupce, čteno očima) stojí znaky sloupce těsně před řádky, na jejich lince, stejným inkoustem a ve stejné velikosti jako text, oddělené mezerou o něco širší než mezi slovy. Poznámka po straně jsou až číslice 1 až 5: stojí dál vlevo v okraji, jsou bledší a mají tenčí tah (E22). Za „sloupec na okraji“ může přepis, který znaky vede jako zvláštní lokusy.
- **Značka stojí u každého řádku, ať začíná čímkoli.** Osm z 26 řádků začíná slovem na `q` a značku má. Jinde v rukopisu znak navíc před slovem na `q` nestojí nikdy (u ruky 1 0 z 205 řádků; P21) a vybírá se podle slova, před kterým stojí (A23, E14). Sloupec jde po svém cyklu, i přes hranice odstavců. Obyčejný znak navíc, jen napsaný zvlášť, to tedy není.
- **Řádky f49v začínají jako slova uvnitř řádku.** Mezi 66 stránkami ruky 1 s aspoň dvanácti řádky: na `y`, `d` nebo `s` začíná na f49v 12 % řádků (medián stránek 38 %; stejně málo nebo míň mají 3 stránky), na `q` 31 % (medián 12 %; stejně nebo víc 4 stránky), holým `ch` nebo `sh` 27 % (medián 7 %; stejně nebo víc 10 stránek). Jsou to tři pohledy na tutéž věc, ne tři nálezy, a je to 26 řádků. Sedí to na čtení „nastavení řádku je tu napsané zvlášť před řádkem, takže ho první slovo nenese“.
- **Značka se s prvním znakem svého řádku shodne jednou z 26** (`y` u `ykchokeo`, poslední řádek).
- **Zásoba sloupce není zásoba znaků navíc.** Znak navíc bývá `y`, `d`, `t`, `s`, `p` (A21). Cyklus sloupce je `p o r y e ɔ`, a `r`, `e`, `ɔ` jako znak navíc nestojí nikdy; `d`, `s`, `k` jsou naopak jen ve vložkách a ve zbytku. Čtyři značky cyklu jsou místa řady na f57v (`p` deváté, `o` první, `r` čtvrté nebo dvanácté, `y` patnácté), `e` a `ɔ` na kole místo nemají (E22).
- **O obsahu řádku značka neříká nic měřitelného** (T5, [zápis](remotefox_analyza_kola_pokusy.md#rika-sloupec-znaku-na-f49v-neco-o-svych-radcich-t5)). Je to test četností na 26 řádcích: viděl by jen vliv na polovinu slov řádku, a nastavení, které mění význam, nevidí vůbec.

Co z toho plyne pro teorii, kdyby sloupec opravdu byl zapsané nastavení řádku:

1. **Nastavení se tu nevymýšlí, jde po pevném cyklu šesti poloh, použitém třikrát.** To je „reusované“ nastavení, ne „znak, co si vymyslíš“. Podmínku „jiné než o řádek výš“ cyklus plní sám.
2. **Je zapsané v zásobě kola, ne v zásobě začátků slov.** Znak na začátku řádku jinde (`y`, `d`, `s`) a značka sloupce by pak byly buď dva zápisy téže věci, nebo dvě různé části stavu: sloupec rozvrh po řádcích (kolo stránky, nebo kolo, které se pootáčí po každém slově), znak u slova začátek nastavení vnitřního kola. Číslice 1 až 5 u druhého až šestého znaku čtou sloupec jako výchozí polohu a pět kroků.
3. **Jinde ten cyklus zapsaný není.** `o r y e` se svisle nevrací ani jednou (E19) a první znaky řádků po žádném kruhu nejdou (E21). Buď je f49v jediná stránka, kde si písař rozvrh napsal, nebo je to věc jen té stránky. Rozhodnout to může jen test, který vidí význam (stav „kolikátý řádek od začátku odstavce, modulo 6“; změřeno jako I51, u rukou 2 a 3 cyklus není), a sken: jestli se na f49v psalo přes kresbu řádek po řádku.

### Hypotézy z prohlídky skenu

> ○ **Hypotézy hlavní relace (Claude), neměřené.** Vznikly 6. 10. 2026 večer nad skenem v plném rozlišení; co na něm je, popisuje oddíl [Co ukázal sken f57v v plném rozlišení](#kolo-na-skenu-a-v-prepisu). Nic z toho není výsledek; u každé je napsané, co by ji ověřilo.

#### Pět hypotéz

List čtený jako popis principu (index o sedmnácti polohách, čtyři tabulky, nula, hranice), kterým se otáčí.

1. **Stavů je málo:** nejvýš 17 poloh × 4 čtvrtiny. Otočení o čtvrt kruhu index nezmění, změní jen tabulku. *Ověření:* žádné přímé; je to rámec pro další čtyři.
2. **Otočení je posun.** Tabulka pro jinou polohu je táž řada o pár míst dál. Rozdělení toho, co následuje po různých stavech, pak mají být jedno rozdělení posunuté po kruhu. *Ověření:* je šev pootočení kola (změřeno 6. 10., I43: čistý posun jednoho rozdělení to není), a kolo k němu dává pořadí stavů `o l d r v x k m p … t r … y e`: místo hledání libovolného kruhu stačí zkusit tenhle.
3. **Posun rozhází četnosti, takže viditelný stav neotáčí jádrem.** Po každém stavu by byl nejčastější jiný tvar; v rukopisu jsou jádra po každém konci slova skoro stejně častá (D19). Otáčet se může jen tím, co dělá začátek slova, tam vazba je. *Ověření:* totéž číslo jako D19 spočítané pro začátek, jádro a koncovku zvlášť proti každému kandidátu na stav (konec předchozího slova, první znak řádku, arch).
4. **Čtvrtina je kandidát na kolo stránky.** Čtyři tabulky, dvě půlky. Stránky by pak měly padat do čtyř druhů a uvnitř druhu by pořadí slov mělo zbýt. *Ověření:* bod 1 tamtéž, s konkrétním číslem čtyři; a rychlý počet předem, kolik ví arch o jádru slova.
5. **Políčko je někdy znak, někdy slovo.** V prvním prstenci se střídají dva tři jednotlivé znaky a slovo. To by byl znak navíc před slovem. *Ověření:* první zkouška nerozhodla: poslední značka a první znak slova za ní k sobě patří, ale stejně dobře jako dva sousední znaky jednoho slova ([zápis](remotefox_analyza_kola_pokusy.md#posledni-znacka-a-prvni-znak-slova-za-ni-k-sobe-patri), I38).

#### Střed čte RemoteFox jako transpozici

Věta „střed říká, jak se kolo používá“ je čtení hlavní relace. RemoteFox (6. 10. 2026): „Nemyslím si, že ve středu je to, co říká, jak se kolo používá, myslím si, že tam je transpozice. […] vizuální řečení slova ‚transpozice‘, ale možná se pletu a je to jen intuice.“ Přirovnal to k obrázku dvou postav, které ukazují jedna na druhou a každá má u sebe nápis: tohle odkazuje na tamto. Transpozicí myslí úpravu slova (krok 2 teorie), ne pořadí slov. Úhly výš jsou pozorování a s jeho čtením se nevylučují: osm nápisů středu (čtyři u postav, čtyři z růžice) by pak byly řetězce, které se za sebe dosazují. Každý stojí v rukopisu jednou, takže na listu samém se to změřit nedá.

#### Dvojice jako dvě samostatná nastavení: jeden znak na každý prstenec znaků

Upřesnění RemoteFox (6. 10. 2026): „Ty znaky tam doslova stojí zvlášť, to není random. To není `od`, je to `o d`.“ Čtení hlavní relace, které z toho plyne: dvě značky jsou dvě nastavení, a list má právě dva prstence znaků. První značka je poloha vnitřního prstence (4.), druhá poloha řady sedmnácti (2.).

- **Pro:** oba prstence znaků mají skoro stejnou zásobu a liší se v pár kusech; `s` a `a` jsou jen ve čtvrtém prstenci. Ve dvojicích stojí `s` a `a` jen na prvním místě (`s y` dvakrát, `a r`), na druhém nikdy. Druhé značky jsou všechny z řady sedmnácti. Oba znaky na „svém“ prstenci má při tomhle čtení 10 položek z 11, při obráceném 7 z 11.
- **Od 2. 11. 2026** stojí `s` zkusmo i v řadě (dvanácté místo), takže „`s` jen ve čtvrtém prstenci“ platí jen pro čtení do té doby; přepočítané to není.
- **Nepotvrzeno:** jedno společné pootočení prstenců, při kterém by značky každé dvojice padly na paprsek, kde dvojice stojí, není. Sedí nejvýš u 4 položek z 10 a náhodně přeházené úhly dají stejně dobrý výsledek v 16 až 100 % případů. Test je slabý, protože se znaky na prstencích opakují (rychlý počet mimo skripty).
- **Nevysvětluje:** trojici `d o l`.
- **Fyzická poznámka RemoteFox (6. 10. 2026):** kdyby to byly disky pergamenu naskládané na sobě, pootočení spodního disku otočí i všechny disky nad ním. Největší disk leží dole a je z něj vidět jen vnější prstenec; samostatně se dá pootočit jen ten nejhořejší. Nastavení pomůcky by pak nebyla čtyři nezávislá čísla, ale pootočení každého disku proti disku pod ním.
- **Kde to zkoušet dál:** v textu. Znak navíc na začátku řádku je `y`, `d`, `s`, `t`, `p`; konce slov jsou `y`, `n`, `l`, `r`, `o`, `s`, `d`. Jsou to dvě různé zásoby a obě na listu jsou; jestli jsou to dvě kola, měla by každá z těch dvou věcí v textu řídit něco jiného.

#### Kolo jako abeceda nastavení

Čtení RemoteFox (6. 10. 2026 v noci), jeho slovy: „Na kole je jen omezený set znaků. […] To je signál jako prase.“ „Ty `o` a další znaky se dávají do popisků, nebo tak něčeho. Ten zbytek je určitě popsaný v tom kole, jakože dělej tuhle transpozici takhle a vyjdou ti tyhle ostatní.“ Tedy: kolo je seznam znaků, které slouží jako nastavení, každý na jiném místě; zbytek písma na kole není, protože se nenastavuje, ale vyrábí.

| kde se nastavuje | které znaky tam stojí | jsou na kole? |
|---|---|---|
| před řádkem | `y`, `d`, `t`, `s`, `p` | všechny |
| před odstavcem | `p`, `t`, `k`, `f` | všechny |
| na začátku popisku | `o` (63 % popisků v lázních) | ano, je to první místo řady |
| na konci slova, odkud se řídí další slovo | `y`, `l`, `r`, `o`, `s`, `d`, `m` | všechny |
| zvlášť stojící v textu | `s`, `y`, `l`, `o`, `r`, `d` | všechny |

Sjednocení těch pěti sad je `o l d r k m p f t y s`; běžné znaky na kole jsou `o l d r k m p f t y s a` a `e`. `q`, `ch`, `sh`, `i` a `n` nastavením nejsou nikde a v prstencích znaků nestojí; `n` má kolo jen uvnitř `aiin`, které stojí ve čtvrtém prstenci mezi jednotlivými znaky jako jeden kus.

Čísla v citaci jsou z dnešních počtů ve spisu (znaky před řádkem a odstavcem ze sloupce `letter` korpusu, zásoba prstenců z `data/f57v_prstence.tsv`, popisky P10, konce slov a zvlášť stojící znaky z rychlých počtů výš). **Změřeno týž večer jedním testem s kontrolou** ([zápis](remotefox_analyza_kola_pokusy.md#je-sada-znaku-na-kole-taz-jako-sada-znaku-ktere-v-knize-stoji-na-okraji), I44). Co z citace drží: sada znaků na obou prstencích znaků a sada znaků z okrajů se shodují u 21 druhů z 23 a náhodou to nejde (0,01 %), ať se prahy nastaví jakkoli. Co je potřeba opravit: nezávislé opory jsou dvě (konec slova a začátek odstavce), ne pět; `ch` a `sh` na kole stojí, samostatně v prvním a třetím prstenci, jen ne v prstencích znaků; a výklad „nastavení“ test neodliší od prostšího „kolo vypisuje plná písmena a zbytek jsou tahy a slitky“. Sloupce na f49v a f66r ji mají jen při jednom ze dvou prahů a nad jiné seznamy nevyčnívají (I44, oprava po recenzi).

#### Jsou znaky přidané před řádky znaky z kotoučů?

Otázka RemoteFox (6. 10. 2026 v noci): „Co nám první písmena, co jsou přidaná před ty řádky, říkají o těch kolech? Má to nějakou korelaci s nějakým tím kotoučem?“ Rychlý počet mimo skripty, ze sloupce `letter` korpusu a z tabulky prstenců.

| znak | před řádkem | před odstavcem | místo v řadě sedmnácti | ve 4. prstenci | jako značka v 1. a 3. prstenci |
|---|---|---|---|---|---|
| `y` | 237 | | 15. | 2× | 3× |
| `d` | 214 | | 3. | 2× | 3× |
| `t` | 157 | 94 | 11. | 1× | |
| `s` | 156 | | není | 3× | 3× |
| `p` | 37 | 182 | 9. | 1× (jako `f`) | 1× (jako `f`) |
| `k` | | 34 | 7. | 1× | 2× |
| `f` | | 14 | 9. | 1× | 1× |

Od 2. 11. 2026 má `s` v tabulce zkusmo 12. místo řady a ve 4. prstenci 4× (s `s?`), `d` ve 4. prstenci 3× (`d` z `dar`). Tabulka a body pod ní, včetně stopy „`s` v řadě nikdy“, jsou z čtení do té doby.

Znak navíc má 801 řádků z 3 390 a 324 odstavců ze 740.

- **Všech sedm znaků je na prstencích znaků,** šest v řadě sedmnácti, `s` jen ve vnitřním prstenci. Ze znaků, které se před řádek nepíšou nikdy (`q`, `ch`, `sh`, `e`, `n`), stojí v prstencích znaků jen `e`.
- **Jako nález to nestačí.** Kolo nese skoro všechny jednoduché znaky písma a chybějí mu hlavně ty, které se píšou v řetízcích; že sedm znaků padne mezi třináct běžných znaků kola, vyjde náhodou zhruba jednou z dvaceti. Znaky navíc pod sebou nejdou v pořadí řady (A23) a jako stav tabulky se znak na začátku řádku u rukou 2 a 3 nechová (I42).
- **Dvě stopy:** vysoké znaky, kterými začínají odstavce, stojí v řadě ob jedno místo (`k` 7., `p`/`f` 9., `t` 11.); a `s` stojí před řádkem 156krát, ve dvojicích značek jen na prvním místě, ve vnitřním prstenci třikrát a v řadě nikdy. Jestli jsou kola dvě, `s` patří tomu druhému.

#### Co znamená střídání značek a slova: tři čtení

Otázka RemoteFox: „Tohle mi nedává spát: co to znamená?“ Odpověď: jistě to nevíme. Co je vidět, je v oddílu [Skupiny značek mezi slovy](#prstence-1-a-3-rewrite-rules): jedenáct položek „skupina značek, pak jedno až šest slov“, dvojice `o d` a `s y` na stejném paprsku ve dvou prstencích, a slova za skupinou častěji na `s`.

- **Tři čtení.** (a) Heslo a pod ním slova: dvojice je nadpis výseče a rejstřík je sdílený mezi prstenci. (b) Nastavení zapsané uvnitř textu: kruh nemá začátek řádku, takže to, co se jinde píše jako znak před prvním slovem řádku, stojí tady mezi slovy, a dva znaky jsou dvě části stavu. (c) Znak odlomený od slova za sebou. Čtení (c) položky nepodporují (I31). Pro (a) mluví dvojice na stejném paprsku ve dvou prstencích; pro (b) to, že skupina končí stejným znakem jako slovo před ní u 3 z 11 skupin prstence (`defo` `f o`, `yty` `s y`, `okal` `d o l`; s f66r 7 z 29, I31), a slova na `s`.
- **Co by rozhodlo:** na listu samém je to dvacet položek a víc z nich nevytáhneme. Čtení (b) má důsledek mimo list: v kruhových textech jiných stránek by jednotlivé znaky mezi slovy měly stát taky a slovo za nimi by se mělo chovat jako první slovo řádku. Podíl jednotlivých znaků je ale na f57v výjimečný (32 % kusů proti mediánu 3 % jinde, I24), takže je na to málo materiálu.
- **Co k tomu přibylo měřením:** poslední značka skupiny a první znak slova za ní k sobě patří ([zápis](remotefox_analyza_kola_pokusy.md#posledni-znacka-a-prvni-znak-slova-za-ni-k-sobe-patri), I38). Mezi čtením (b) a (c) to ale nerozhoduje: stejně dobře to vychází, když se značka vezme jako první znak téhož slova ([osmá recenze](docs/pozorovani/recenze_2026-10-06_e.md)). První značka dvojice tu roli nehraje a co dělá, nevíme.

### Otevřené otázky o kole a sloupcích

1. **Je list f57v celá pomůcka, nebo jen její schéma?** Domněnka RemoteFox: kolo je klíč, střed listu říká „udělej kolo a k tomu ještě jednu permutaci“, kříž uprostřed říká, co dělat, když vyjde která čtvrtina, a proto jsou postavy v tak zvláštních pózách. Přesná kopie kola ve zkušebním běhu nevyšla. Zbývá čtení, kde značky řady jsou polohy a obsah prstenců je ukázka; pomůcka by pak brala obsah odjinud a f57v by dávala jen stavbu (17 poloh, 4 čtvrtiny, 2 půlky).
2. **Co je sloupec na f49v:** vlastní řada té stránky, nebo značka řádku napsaná stranou.
3. **Je sloupec na f49v rozvrh po řádcích?** Otázka RemoteFox zněla, jestli `p o r y e ɔ` nemůže být výchozí nastavení kola. Sloupec běží přes hranice odstavců, takže se čte spíš jako rozvrh (jedno nastavení na řádek; `p` bez číslice je výchozí poloha, pak kroky 1 až 5) než jako jedno výchozí nastavení. Slabá shoda k tomu: první cyklus má `f` a první tvar `r`, druhý a třetí `p` a druhý tvar, a kolo má první dvě čtvrtiny `f` a druhé dvě `p`. Jsou to tři cykly, může to být náhoda. Proti: řádky pod stejným znakem si měřitelně podobnější nejsou (T5), ale test na 26 řádcích by viděl jen vliv na polovinu slov. Ve zkušebním běhu kol rozvrh podporu nedostal, zbyla jedna stopa.
4. **Co je `e` a oblouček ve sloupci,** když na kruhu místo nemají. Domněnka: `e` není poloha na kruhu, ale nastavení počtu `e` uprostřed slova. Stopa ze zkušebního běhu: „`e` a oblouček znamenají další čtvrtinu“.
5. **Proč sloupec bere z kruhu právě místa 1, 4, 9, 12 a 15.**
6. **Kde řada na f57v začíná** vůči čtyřem postavám a kde vůči nim začínají půlky s `f` a s `p`.
7. **Kdo a kdy psal číslice 1 až 5 na f49v.**
8. **Jsou značky před slovem záznam stavu po slově před nimi?** Slabá stopa z položek (7 z 29), ve zkušebním běhu nepodpořená.
9. **Je střed návod k přeskládání slov?** Čtení RemoteFox z 6. 10. Pevné trasy přes 17 poloh a 4 čtvrtiny padly (F26); volné přeházení uvnitř řádku je otevřené (F25). Rozhodlo by čtení, při kterém přeházení řídí něco, co je na řádku vidět (znak na jeho začátku), nebo záchytný bod zvenku.
10. **Co je „dvojka“ na dvanáctém místě řady.** Přepis ji na kole čte `r`, ve sloupci na f49v ji píše `@192`; RemoteFox ji na skenu za `r` ani `s` nemá (8. 10. 2026). Možná týž znak stojí ve čtvrtém prstenci (104° až 108°). Do 2. 11. 2026 se četl `r` s otazníkem; od té doby zkoušíme `s` s otazníkem (RemoteFox: „možná zkus že r? = s“, „asi bysme měli zkusit to nejjednodušší vysvětlení první“). `@192` podle něj nic nedokazuje, „někomu ujela ruka“. Otázka zůstává otevřená.
11. **Točí se kolem, nebo se čte, jak stojí?** Čtyřikrát opakovaná řada mluví proti otáčení; třetí prstenec má ale proti řadě dvě polohy, ve kterých jeho značky nebo slova visí pod znaky, kterými kniha nepíše (9. 10., s oponentem).
12. **Proč se znaky obou sloupců scházejí pod `171`** a co se tam dělá.

## Co je změřeno

Podle témat. U každého výsledku stojí kontrola nebo mez testu, kód řádku v `docs/FAKTA.md` a odkaz na zápis pokusu. Skoro všechno dopadlo „ne“ nebo „slabé“. Co má na téhle stránce vlastní oddíl výš (znak `v`, čára začátku, spoj prstenců 1 a 3, dva příklady pravidla, směr čtení, slova kola, sloupce listu f66r), v tabulce není.

### Listy, značky a text vedle nich

| otázka | co vyšlo | kontrola a meze | FAKTA | zápis |
|---|---|---|---|---|
| Jsou sloupce písmen na okrajích abeceda? | Ne. Písmena se opakují, na f49v periodicky. Číslování v cyklu vyloučené není. | výpis z přepisu | E17 | [zápis](remotefox_analyza_kola_pokusy.md#sloupce-pismen-na-okraji-stranek) |
| Co je řada na f57v? | Sedmnáct znaků čtyřikrát za sebou, několik z nich jinde skoro není. Co znamená, nevíme. | výskyt znaků v celém přepisu | I7 | [zápis](remotefox_analyza_kola_pokusy.md#kruh-na-f57v) |
| Jsou v rukopisu číslice jako zvláštní znaky? | Nejsou. Tři místa jsou řady znaků (f57v, f49v, f66r), žádné prokazatelně nepočítá. Řady čárek `i`, `ii`, `iii` čísla nejsou. | šestice ve sloupci na f49v třikrát: při zamíchání nikdy z 2 000; číslovky psané slovy hledání nevidí | E18 | [zápis](remotefox_analyza_kola_pokusy.md#jsou-v-rukopisu-cislice-jako-zvlastni-znaky) |
| Je sloupec na f49v táž řada jako kruh? | Společné tvary ano (`p o r y k d` a „dvojka“, dva tvary `r`), pořadí ne. | s tvary jistými ze skenu dá stejně dobrou shodu 46 % všech pořadí šestice (330 ze 720) | E22 | [zápis](remotefox_analyza_kola_pokusy.md#je-sloupec-na-f49v-taz-rada-jako-kruh-na-f57v-a-sloupec-na-f66r) |
| Jde sloupec na f66r v pořadí kruhu? | Neprůkazné: 12 kroků zpět proti čekaným 14,5. | při zamíchání stejně nebo líp 9 % | E22 | tamtéž |
| Co ukáže sken f49v v plném rozlišení? | `e` a oblouček ze sloupce v kruhu protějšek nemají. Číslice mají tvary jako foliace, odstín bledší. | sken 2935 × 3769 bodů, znak 20 až 45 bodů; stáří číslic v literatuře neověřeno | E22, E18 | [zápis](remotefox_analyza_kola_pokusy.md#co-ukaze-sken-f49v-v-plnem-rozliseni) |
| Jsou jinde další zapsané značky? | Ne. `o r y e` se svisle nevrací ani jednou, kus řady z f57v o čtyřech a více znacích taky ne, hlavička stránky ani archu není. | totéž hledání samo najde f49v a f57v (oba 0 z 1 000 zamíchání) | E19 | [zápis](remotefox_analyza_kola_pokusy.md#jsou-v-prepisu-nebo-na-okrajich-skenu-dalsi-zapsane-znacky) |
| Z které strany jsou postavy ve středu f57v a kdo na koho ukazuje? | Shoda na třech postavách (nahoře zezadu, vlevo zepředu, dole zezadu), pravá sporná. Ruce nejdou dokola, spíš dvě dvojice. | pět čtenářů naslepo, každý s jinak otočeným výřezem; pět běhů téhož modelu | I33 | [zápis](remotefox_analyza_kola_pokusy.md#stred-f57v-ocima-peti-ctenaru-naslepo-z-ktere-strany-je-ktera-postava-a-kdo-na-koho-ukazuje) |
| Je sada znaků na prstencích znaků f57v táž jako sada znaků z okrajů (před řádkem, odstavcem, v popisku, na konci slova)? | Ano: 21 druhů z 23 zařazeno shodně, společných 11 z 12; neshodují se `a` a `n`. Sloupce na f49v a f66r ji mají jen při jednom ze dvou prahů a popisky vycházejí podobně; nad jiné seznamy nevyčnívají (oprava po recenzi). Výklad „nastavení“ otevřený. | náhodná podmnožina 0,0098 %; pod 1 % ve všech 432 kombinacích prahů; jen jednotlivé znaky přepisu 2,7 %; nesou to dvě sady ze čtyř; „plná písmena proti tahům“ vysvětluje totéž | I44 | [zápis](remotefox_analyza_kola_pokusy.md#je-sada-znaku-na-kole-taz-jako-sada-znaku-ktere-v-knize-stoji-na-okraji) |
| Liší se čtvrtiny kola a jdou nápisy středu se čtvrtinami? | Ne víc, než unese počet rysů: nejvzácnější koncovka slova (3,7 % ze sedmi rysů; první čtvrtina, slova na `s`). Nápisy svým čtvrtinám podobnější 3 z 8. | 55 slov, 8 nápisů; bez kontroly | I73 | [zápis](remotefox_analyza_kola_pokusy.md#lisi-se-ctvrtiny-kola-a-jdou-napisy-stredu-se-ctvrtinami-ktere-spojuji) |
| Říká značka na f49v něco o svém řádku? (T5) | Nic měřitelného. Profil koncovek pod stejným znakem 0,537 proti 0,463 (p 0,07), jádra p 0,25, první slovo p 0,62. | značky zamíchané mezi řádky; test by s jistotou viděl jen vliv na polovinu slov řádku, tedy **slabé**, ne vyloučeno | E18 | [zápis](remotefox_analyza_kola_pokusy.md#rika-sloupec-znaku-na-f49v-neco-o-svych-radcich-t5) |
| Sdílejí řádky pod stejným znakem skupinu znaků? | Ne. Nejlepší skupina je `oke` ve 4 z 5 řádků pod `y`. | při zamíchaných značkách vyjde stejně silná v 600 z 5 000 případů | E18 | tamtéž |
| Čte se na f57v proti značce slovo ze sousedního prstence? | Ne. Prstence nejsou zarovnané (stejně dobrých pootočení je 43, 57 a 99 %) a stejné slovo proti téže značce ve dvou čtvrtinách stojí 0krát ze 102 dvojic. | libovolné pootočení prstence | I23, I24 | [zápis](remotefox_analyza_kola_pokusy.md#je-f57v-nakres-kotouce-na-kterem-se-proti-znacce-cte-slovo) |
| Začíná a končí slovo za značkami těmi značkami? | Ne: u 1 položky z 15. | při zamíchání stejně nebo víc 30 % | I24 | tamtéž |
| Je f66r slovník znak ↔ slovo? | Slabé. Slovo končí znakem u sebe 4krát z 15, tím nebo znakem pod ním 5krát, začíná jím 1krát. Glosa k textu to není a slovník „jeden znak = jedno slovo“ taky ne. Nejbližší čtení je tabulka příkladů ke značkám. | táž slova rozdaná znovu mezi svá místa: 1,66 (stejně nebo víc 3,3 %), 2,19 (2,0 %), 1,74; je to osm měr na patnácti slovech, takže 2 až 3 % u jedné míry není nález | I25 | [zápis](remotefox_analyza_kola_pokusy.md#je-f66r-slovnik-znak-slovo) |
| Co říkají položky „značky a slovo“ na f57v? | Slovo ze značek složené není a značky ho viditelně neurčují. Vyšly dvě věci, viz pod tabulkou. | značky rozdané znovu mezi položky; slova nahrazená náhodnými stejné délky; 32 pravidel, přes sto porovnání; bez recenze | I31 | [zápis](remotefox_analyza_kola_pokusy.md#co-rikaji-polozky-znacky-a-slovo-na-f57v) |
| Jsou dvojice značek záměna „piš druhý znak místo prvního“? | Na okraji slova ne. Druhý znak dvojice je u pěti z osmi znak konce slova (`m`, `y`, `r`, `r`, `l`), první je častěji znak začátku; `ar` a `ol` jsou samy běžná slova. | podíl druhů slov s dvojčetem proti všem dvojicím běžných znaků, pět podob textu: na začátku nejvýš `l` → `o` (19. až 32. z 323 až 513), na konci `s` → `y` (8. až 15. z 190 až 324), obojí záměna za nejběžnější začátek a konec; jen záměna jednoho znaku na okraji, bez zasazené kontroly | I37 | [zápis](remotefox_analyza_kola_pokusy.md#jsou-dvojice-znacek-zamena-a-jsou-to-znaky-ze-zacatku-slov) |
| Patří poslední značka skupiny k prvnímu znaku slova za ní? | Ano: proti švu textu +0,49 až +0,87 bitu u 13 položek, proti sousedství znaků uvnitř slova +0,41 až +0,84. Jestli je značka konec předchozího slova (nastavení), nebo první znak téhož slova psaný zvlášť, míra nerozliší. | přeházení slov mezi skupinami pod 1 % v obou případech; nesou to čtyři položky (`k chety`, `s aiin`, `f o rkedam`, `l o lkeeol`), bez nich +0,18 až −0,12 (2,6 až 9 %); první značka nic; osmá recenze výklad zúžila | I38 ⚠ | [zápis](remotefox_analyza_kola_pokusy.md#posledni-znacka-a-prvni-znak-slova-za-ni-k-sobe-patri) |
| Stojí osamělé znaky v běžném textu zvlášť jako značky na kole? | Zčásti. Dvě třetiny osamělých znaků visí na sousedovi nejistou mezerou; třetina stojí mezi jistými mezerami širokými 0,34 rozteče (mezi slovy 0,41). Jen s oběma mezerami jistými stojí zvlášť 21 % znaků proti 29 % slov: o něco těsněji než slova, asi třikrát dál než znaky uvnitř slova. Rozdíl 9 % proti 25 % přes všechny je hlavně značení přepisu; nejistá mezera je na skenu stejně úzká jako mezera uvnitř slova (0,13 proti 0,11 rozteče, jistá 0,41). | nejisté mezery třikrát užší než jisté (zčásti dané stavbou měření); 68 stránek s obrysy řádků, 1 256 řádků; po recenzi 7. 10. | I45 | [zápis](remotefox_analyza_kola_pokusy.md#stoji-osamele-znaky-v-beznem-textu-zvlast-jako-znacky-na-kole) |
| Stojí značky na kole f57v dál od sousedů než slova na kole? | Ne. Mezera značka a slovo 2,07° proti 2,00° mezi slovy (prstenec 1) a 3,37° proti 2,83° (prstenec 3); značka a značka těsněji (1,40° a 2,25°). Užší mezera značky 0,68 a 0,90 střední mezery mezi slovy, krátká slova 0,70 a 0,88, dlouhá 0,95 a 0,88; v textu 0,75 | úhly z jednoho měření skenu; 21 a 11 značek; v prstenci 1 stojí značky těsněji než dlouhá slova; na kole stojí zvlášť skoro všechny značky, v textu třetina osamělých znaků; po recenzi 7. 10. | I60 | [zápis](remotefox_analyza_kola_pokusy.md#stoji-znacky-na-kole-f57v-dal-od-sousedu-nez-slova-na-kole) |
| Co dělá znak před řádkem s textem řádku (f66r, f49v)? | Nic čitelného: ze 147 měr pod 5 % dvanáct (náhodou asi 7,4). Řádky téhož znaku na f66r méně podobné než náhodné (50 proti 79,4 dvojic se stejným jádrem). | 32 a 26 řádků; pravidlo u znaku s jedním řádkem vidět nejde | I72 | [zápis](remotefox_analyza_kola_pokusy.md#co-dela-znak-pred-radkem-s-textem-radku-na-f66r-a-f49v) |

Obrázek, který staví znaky sloupce vedle téhož místa kruhu, je u zápisu [Je sloupec na f49v táž řada jako kruh](remotefox_analyza_kola_pokusy.md#je-sloupec-na-f49v-taz-rada-jako-kruh-na-f57v-a-sloupec-na-f66r).

**Co o položkách „značky a slovo“ vyšlo** (I31; vylučuje jen vztahy viditelné na znacích; celý seznam je v zápisu):

- **Značky stojí před dlouhými slovy:** 4,85 znaku proti 3,73 u ostatních slov prvního a třetího prstence (náhodou 0,10 %). V běžném textu i v kruzích jiných stránek je to obráceně. Je to jediné číslo, které unese vydělení počtem zkoušených pravidel.
- **Skupina značek končí stejným znakem jako slovo před ní** (`defo [f][o]`, `yty [s][y]`, `okal [d][o][l]`): na f57v 3 ze 14, s f66r dohromady 7 z 29 (náhodou 0,32 %; se sadou podle skenu 7 z 34, 1,8 %). Je to **slabé**: stojí na sedmi položkách a pravidlo vzniklo až po prohlédnutí položek. Připomíná to šifru se samosrovnáním, kde stav pro další slovo je poslední znak slova právě napsaného. Značky by pak byly záznam stavu po slově před nimi, ne souřadnice slova za nimi. Ve zkušebním běhu kol tohle čtení podporu nedostalo (2,02 z 20, kontroly 0,57 až 2,44).
- **Zásoba značek u slov:** 75 % je z řady sedmnácti a z nich 83 % z jejích prvních sedmi míst (`o l d r v x k`). Vzácné znaky řady u slov nestojí nikdy. Obyčejné volné znaky rukopisu to nejsou.

Co ze stránky f57v zbývá: je výjimečná tím, **co** na ní stojí (řada čtyřikrát, třetina kusů jednotlivé znaky, značky po dvou před slovem), ne tím, **jak** je to rozmístěné. Jako výčet značek s textem obstojí dál; měření o tom nerozhoduje (I24).

### Stroje a kola

| co se postavilo | co vyšlo | kontrola a meze | FAKTA | zápis |
|---|---|---|---|---|
| Čtyři šifry nad řadou sedmnácti (M8 až M11): kolo se čtyřmi zastávkami, posuvný pásek, kolo s ukazatelem, tabulka 17 × 17 se sloupcem hesel | Padají. Všechny píšou v pořadí řeči (návaznost slov 0,42 až 0,92; rukopis 0,005), slovo ze dvou písmen dá nejvýš 1 156 různých slov a zápis vyjde přes dvojnásobek vstupu. Napůl sedí jen pásek u prvního znaku řádku. | měřeno na textu, který šifra sama napíše; podrobnosti u strojů | bez řádku; `docs/hypotezy_agenti/mechanismus.md` | [zápis](remotefox_analyza_kola_pokusy.md#sifry-nad-radou-sedmnacti-znacek-m8-az-m11) |
| Tři pomůcky doslova podle f57v (F1 až F3) | Neplatí jako pomůcka na text: F1 přečte jen 55 % znaků, F2 není jednoznačná, F3 pokryje šest dvojic. Jako nákres kotouče stránka vypadá (kružnice, řada nad každou postavou), jako pomůcka nefunguje. | šest otázek, každá s kontrolou; abeceda vstupu je doplněná, stránka ji neříká | bez řádku; `docs/hypotezy_agenti/mechanismus.md` | [zápis](remotefox_analyza_kola_pokusy.md#je-f57v-doslovny-nakres-kotoucu-f1-az-f3) |
| Přesná kopie kola a rodina 66 milionů výkladů (zkušební běh na 240 z nich) | Skoro žádný výklad nejde přečíst zpět (medián 5 %) a skutečné kolo nedopadá líp než kontrolní: vzdálenost od jazyka B 2,64, kontrolní kola 2,44 až 4,02. | dvanáct kontrolních kol s přeházeným nebo nahrazeným obsahem; zkoušeno 240 výkladů z 66 milionů; jedenáct míst ve výkladu listu je odhad čtenářky; bez recenze | I32 | [zápis](remotefox_analyza_kola_pokusy.md#kolo-postavene-presne-podle-f57v-a-rodina-stroju-nad-nim-zkusebni-beh) |
| Pořadí čtvrtin podle rukou postav (1 → 4 → 3 → 2) | Mezi všemi 24 pořadími vychází na místech 1, 13, 22, 5, 23, 12, 7, 6. Náhoda. | všech 24 pořadí | I32 | tamtéž |
| Položky jako vypracované příklady kola | Značky jako souřadnice najdou nejvýš 3 slova z 20. | tři kontrolní kola z dvanácti stejně nebo víc; zkouška nemá zasazenou kontrolu | I32 | tamtéž |
| Sloupec z f49v jako rozvrh po řádcích | 113 výkladů z 1 970 pod pěti procenty, čekalo by se 98,5. Nepodpořeno. Jedna stopa: čtení „`e` a oblouček znamenají další čtvrtinu“ má dvakrát víc zásahů, než by mělo (23 a 23 proti 10 až 12). | zasazený vliv na polovinu slov řádku test najde vždy; výklady na sobě závisejí, takže stopa je místo, kam se podívat, ne nález | I32 | tamtéž |
| Je v textu vidět kolo s periodou? | Žádná perioda 2 až 40 nepřešla práh (nejvýš 4,1 při prahu 5). | kolo krokované po řádku by test našel, jen kdyby řídilo každý řádek; při polovině řádků ho najde v 0 až 17 % případů, a dívá se jen na první slovo řádku, které má často znak navíc. Značku, která se posouvá jen u části řádků, nevylučuje ([třetí recenze](docs/pozorovani/recenze_2026-10-06.md), nález 6) | | [zápis v Experimentech](../docs/archiv/EXPERIMENTY_do_2026-10-29.md#je-v-textu-videt-kolo-s-periodou) |
| Kolo se skrytou polohou: zapisuje se krok od naposledy napsaného písmene k dalšímu, poloha na stránce není | Nad jedním rysem slova v textu není. Informace druhého řádu, kterou takový proud musí mít (+0,03 až +0,40 bitu podle počtu tříd), chybí; co tam je (+0,003 až +0,052), dají i řádky se slovy v náhodném pořadí. | zasazené kolo: čtyři proudy s 12 až 16 třídami +0,19 až +0,40 bitu (22 až 48 odchylek), dva proudy se 7 a 9 třídami +0,03 až +0,09 (8 až 24), a s přeházenými řádky mu zbude nejvýš +0,028; se 30 % náhodných míst 1,7 až 8,7 odchylky; nevidí kolo s víc než asi polovinou náhodných míst ani krok daný libovolnou třídou celých slov; prošlo šestou recenzí | F22 | [zápis v Experimentech](../docs/archiv/EXPERIMENTY_do_2026-10-29.md#je-trida-slova-krok-na-kole-jehoz-poloha-na-strance-neni) |
| Střed jako návod k přeskládání: slova psaná trasou přes mřížku 4 × 17 nebo 17 × 4 | Padá. Vazba podél odstavce nemá v rukopisu do vzdálenosti 24 žádný vrchol (nejvýš 16,4 tisíciny bitu); zasazená trasa dá 46 až 73 na vzdálenosti 4 nebo 17. | zasazená tabulka psaná trasou, i se 30 % nulových slov (24 až 43); prohazování po dvou a po čtyřech vidí jen slabě; prošlo šestou recenzí | F26 | [zápis](remotefox_analyza_kola_pokusy.md#je-stred-kola-navod-k-preskladani-slov) |
| Střed jako návod k přeskládání: slova řádku prohozená po dvou, po čtyřech nebo psaná pozpátku | Padá pro tabulku „písmeno na slovo“ do 45 % nulových slov. Lamač po vrácení prohození nezíská na rukopisu nic nad zamíchaný text (rozdíl −135 až +60 natů). | zasazenou tabulku s nevráceným prohozením lamač nepřečte (1 až 12 % klíče), po vrácení ji najde z 88,7 až 96,4 %; jedna zamíchaná verze na případ, latina a italština; bez recenze | F30 | [zápis](../docs/archiv/EXPERIMENTY_do_2026-10-29.md#najde-lamac-v-rukopisu-tabulku-pismeno-na-slovo) |
| Střed jako návod k přeskládání: slova řádku přeházená bez pevného vzoru | Otevřené. U ruky 3 se pořadí vnitřních slov řádku od přeházeného neliší víc, než test rozliší (0,9 odchylky z padesáti přeházení), u ruky 2 je opakování, u ruky 1 slabá vazba jen u souseda. | latina slovo za slovo 10,9 odchylky, tabulka bez nul 11,7, v řádcích ruky 3 jen 5,1 a se 30 % nul 2,1; od losování slov bez paměti to neodliší; síla po rukou malá; prošlo šestou recenzí | F25 | tamtéž |
| Kostry slov: znaky řady jako písmena a zbytek slova výplň, a obráceně | Padá. Redukce na kostru vazbu na další slovo snižuje (37 tisícin bitu u celých slov, 24 / 16 / 6 u koster z kola, 11 / 6 u koster ze zbytku); kde kostra písmeno nese, zvedá ji na 125 až 168. | zasazená šifra pro každou kostru, 63 až 199 odchylek; zkouší jen čtení jedno slovo = jedna jednotka; prošlo šestou recenzí | I35 | [zápis](remotefox_analyza_kola_pokusy.md#rika-kolo-ktere-znaky-jsou-pismena-kostry-slov-ze-znaku-kola-a-ze-zbytku) |
| Tabulka otáčená švem: slovo se čte tabulkou, kterou určí poslední znak slova před ním | U rukou 2 a 3 není. Co říká konec slova a o slově c při známém slově b mezi nimi, je 8,7 tisíciny bitu na trojici (1,4 odchylky); tabulka by dala 66,1 (10,1), se čtvrtinou nul 41,8 (7,5). U ruky 1 nerozhodnuto (16,3 proti 13,4 až 40,4). | zasazená tabulka se stavem v řádcích každé ruky, i s osmi stavy místo pěti; s polovinou nul dá jen 21,8 (3,5); lamač nad slovy se stavem najde jen tabulku bez nul u rukou 2 a 3; stav jen jako třída posledního znaku; prošlo sedmou recenzí | I36 | [zápis](remotefox_analyza_kola_pokusy.md#otaci-tabulku-posledni-znak-predchoziho-slova-stav-ze-svu) |
| Pomůcka podle teorie kola na latině a italštině (rychlý pokus): kolo slov, jedno kolo nastavené po stránce a druhé podle posledního znaku slova, sedm variant | Otáčení pořadí řeči schová (návaznost 0,004 až 0,038 proti 0,05 až 0,50 se stojícími koly; rukopis 0,005) a text jde přečíst zpět celý. Šev nedělá (0,00 proti 0,24), vazbu konce slova na jádro dalšího taky ne. Kolo o 68 políčkách je malé (68 slov, čtení zpět 34 až 59 %). | kontrola se stojícími koly; stejně velký kus rukopisu drží 34 až 35 měr z 36, pomůcka 10 až 21; jedna stavba kola z mnoha, bez recenze | I39 | [zápis](remotefox_analyza_kola_pokusy.md#pomucka-podle-teorie-kola-na-kratkem-textu-rychly-pokus) |
| Táž pomůcka s krokem 2: kolo nese slova bez začátku, začátek se doplní podle konce předchozího slova (tabulka opsaná z podoby B) | Šev je (pevné pravidlo 0,43, volně 0,14; rukopis 0,24), pořadí řeči zůstává schované (0,000 až 0,018) a čtení zpět drží (98 až 99 %). Vazba konce slova na jádro dalšího se neobjeví; slovník je moc plochý (deset nejčastějších slov 11 až 16 % proti 23 %). | šev je vložený, ne nález; nejblíž slabika, kola málo, krok 2 volně: 16 až 25 měr z 36, kus rukopisu 34 až 36; bez recenze | I40 | [zápis](remotefox_analyza_kola_pokusy.md#pomucka-s-krokem-2-zacatek-slova-podle-nastaveni) |
| Lamač na vlastní pomůcce: najde kolo jen z výstupu? | Ne. Návaznost po lamači je stejná jako před ním (190 proti 208, otevřený text 1 067) a správně přečte 2 až 13 %. Nepravé kolo má v jeho míře lepší hodnotu než pravé. | zamíchaný text 2 až 10; špatné pravidlo otáčení dopadne stejně; četnosti kolo neurčí, hledat je třeba podle návaznosti; bez recenze | I41 | [zápis](remotefox_analyza_kola_pokusy.md#jde-pomucka-rozlousknout-z-vlastniho-vystupu-prvni-lamac) |
| Druhý lamač (míra z návaznosti sousedních jednotek, hledání na sudých řádcích, měření na lichých) | Zčásti: se známou čtvrtinou stránky a 48 tisíci slov správně 35 až 90 % slov a návaznost 75 až 92 % otevřeného textu; na 12 tisících 0 až 17 %; bez znalosti čtvrtiny 0 až 5,5 % | zbytky rozdané znovu: nic (−11 až +12); řada pozpátku 2,3 až 3,4 %; křehké (jedno rozdání, parametry volené s pohledem na pravdu); bez recenze | I54 | [zápis](remotefox_analyza_kola_pokusy.md#druhy-lamac-jde-pomucka-rozlousknout-z-navaznosti) |
| Třetí lamač: nastavení každé stránky jako další neznámá; míra vážená četností; rozptyl přes tři rozdělení řádků | Zčásti a nespolehlivě: nastavení stránek najde ve 4 případech z 12 a čte pak jako se známou čtvrtinou (27 až 80 %); tentýž případ dá při jiném rozdělení řádků 64,8 / 8,1 / 2,4 %. Vážená míra horší | zamíchané zbytky nic (−6,5 až +12,1); rozptyl jen přes rozdělení řádků; lamač zná pravidlo stránky; na rukopis nepuštěn; bez recenze | I58 | [zápis](remotefox_analyza_kola_pokusy.md#treti-lamac-posun-stranky-jako-dalsi-neznama) |
| Táž míra jako u I36 pro každý druh stavu teorie (šev, znak na začátku řádku, místo v řádku, arch) a uvnitř archu | U rukou 2 a 3 jednotlivé vrstvy nejsou: znak na začátku řádku −1,4 až +0,8 odchylky (zasazená tabulka 7,6 až 9,9), místo +1,4 až +4,7 (7,9 až 13,9), arch +1,3 až +2,1 v textu, jak je psán (4,7 až 5,8). Obě kola naráz: otevřené. | tabulku podle archu a švu naráz test přes celou ruku nevidí (−1,2) a uvnitř archu jen slabě (+2,2 až +3,7; rukopis +0,1 až +2,1); u místa v řádku dělá smíchání rukou jen část (s rukou drženou pevně +3,4 / +2,9); u ruky 1 test nerozhodne; po recenzi 7. 10. | I42 | [zápis](remotefox_analyza_kola_pokusy.md#meni-stav-to-co-nasleduje-po-slove-vrstvy-teorie-jednotlive-a-uvnitr-archu) |
| Kolik textu by zkouška obou kol naráz potřebovala: zasazená tabulka podle archu a švu v řádcích rukou 2 a 3 vzatých 1× až 8× | Každý arch by musel nést dvakrát víc slov bez nulových slov (+6,7 a +7,1) a čtyřikrát víc se čtvrtinou nul (+4,3 a +5,4); v dnešní délce +0,1 až +2,6. Víc archů nepomůže. Kolo o čtyřech polohách dnes: +2,8 a +5,1 bez nul | delší text je tentýž rozvrh řádků několikrát; dvě rozdání; tabulka mění všechna slova; bez recenze | I53 | [zápis](remotefox_analyza_kola_pokusy.md#kolik-textu-by-test-obou-kol-naraz-potreboval) |
| Kolo stránky jako jednoduché dělení stránek do skupin (stránka po dvou a po čtyřech, líc a rub, arch po dvou a po čtyřech, složka, druh stránky, ruka), šev uvnitř skupiny | U rukou 2 a 3 v textu, jak je psán, a v očištěném −0,3 až +1,7 odchylky; šestnáct náhodných dělení archů do čtyř −1,6 až +1,9. Po řezech čísla rostou u všech dělení stejně (hladina řezu). U ruky 1 test sílu nemá | zasazené kolo o čtyřech polohách +2,8 až +8,1 bez nulových slov (deset rozdání, jedno pod +4) a +1,3 až +5,5 se čtvrtinou (pravé dělení nad náhodnými ve 4 rozdáních ze 6); kolo o 5 a 9 polohách bez nul pozná, u 2 poloh jen to, že nějaké kolo je, se čtvrtinou nul jen někdy; proti náhodným dělením stránek rukopis taky nevyčnívá | I50 | [zápis](remotefox_analyza_kola_pokusy.md#je-kolo-stranky-nejake-jednoduche-deleni-stranek) |
| Rozvrh po řádcích: číslo řádku na stránce modulo 2 až 7 jako stav | U rukou 2 a 3 nejvýš +2,3 odchylky, zasazený cyklus šesti +13,4 (se čtvrtinou nul +4,1). U ruky 1 test sílu nemá (+1,8 / +2,1) a cyklus tří tam dává +2,5 až +3,8 ve všech podobách; došetření ho nepotvrdilo ani nevyvrátilo | kontrola síly, tři rozdání proti 16 náhodným číslováním: cyklus sám +11,3 až +13,4 a +3,0 až +7,7 se čtvrtinou nul, vždy nad náhodnými; cyklus se švem +2,8 až +4,5 bez nul, se čtvrtinou nul nerozliší | I51 | [zápis](remotefox_analyza_kola_pokusy.md#je-v-textu-rozvrh-nastaveni-po-radcich) |
| Hledání dělení archů do dvou a čtyř skupin, které šev uvnitř skupiny maximalizuje; platí nalezené dělení v půlce řádků, kde se nehledalo? | Nerozhodnuto. Rukopis −1,9 až +0,7 odchylky (ruka 1 −1,2 až +0,7), stejně jako kontrola bez kola i s kolem | zkouška na půlce textu nepotvrdí ani pravé dělení zasazeného kola (+1,0 až +1,8); hledání ho najde nanejvýš zčásti (shoda +0,22) a přeučuje (41,1 proti 33,5); jedno rozdání | I52 | [zápis](remotefox_analyza_kola_pokusy.md#da-se-deleni-archu-najit-hledanim-bez-hadani) |
| Je šev jedno rozdělení začátků posunuté po kruhu? | Ne. Po různých koncích slova jsou začátky různě nerovné: 2,21 až 3,19 bitu při nejistotě ±0,05 u častých konců (u řídkých až 0,2), ve všech podobách a u všech rukou. `-y` a `-l` jsou si u rukou 2 a 3 nápadně blízko. | zasazený posun test nechá projít (2,83 až 2,97; žádná z 21 dvojic konců se neliší); jen čistý posun přes všechny začátky; po recenzi 7. 10. | I43 | [zápis](remotefox_analyza_kola_pokusy.md#je-sev-pootoceni-kola-jedno-rozdeleni-zacatku-posunute-po-kruhu) |

**Proč přesná kopie kola nevychází: na listu je málo místa.** Pod sedmnácti značkami jedné čtvrtiny stojí v prvním prstenci jen 10 až 13 různých věcí, ve třetím 7 až 9, ve čtvrtém 6 až 11. Sedmnáct poloh tedy nevede k sedmnácti různým výsledkům a čtenář je od sebe nerozezná. Z 240 výkladů přečte aspoň 80 % vstupu jediný, a ten čte jen řadu značek samu.

**Co z toho plyne pro domněnku, že kolo je klíč.** V podobě „prstence se čtou proti sobě tak, jak jsou nakreslené“ na to list nemá dost různého obsahu. Zbývá čtení, kde list není celá pomůcka, ale jen její schéma nebo ukázka. Je to výsledek zkušebního běhu, ne plného hledání. V rodině výkladů je i program „prohoď dvojice“, který odpovídá tomu, co čtenáři viděli na rukou postav (dvě dvojice místo kruhu čtyř).

Nákres postaveného kola (co je na kterém úhlu a co se otáčí) je u [zápisu](remotefox_analyza_kola_pokusy.md#kolo-postavene-presne-podle-f57v-a-rodina-stroju-nad-nim-zkusebni-beh).

### Znak navíc na začátku řádku a sloupec na f49v

Znak přidaný navíc před první slovo řádku je vlastní téma. Popsaný je ve [Vlastnostech, oddíl Řádek a odstavec](VLASTNOSTI.md#radek-a-odstavec), a jeho pokusy jsou v `EXPERIMENTY.md`. Sem patří kvůli jedné domněnce: **sloupec na f49v je tentýž znak, jen napsaný stranou na okraji místo přilepený k prvnímu slovu.** Níž je jen to, co se té domněnky a starých testů řady týká.

| co se měřilo | co vyšlo a proti čemu | FAKTA | zápis |
|---|---|---|---|
| Dá se znak navíc oddělit od obyčejného začátku slova? | Ano, u 24,1 % prvních slov řádku (801 z 3 319): `y`, `d`, `t`, `s`, `p`, například `yshey` = `y` + `shey`. Stejné pravidlo na druhém slově řádku zasáhne u 2,1 %. Spolehlivé je jen u `y`, `d`, `s`, ne u `t` a `p` ([druhá recenze](docs/pozorovani/recenze_2026-10-05_b.md)). | A21 | [normalizovaný korpus](docs/pozorovani/normalizovany_korpus.md) |
| Jdou začátky řádků pod sebou po kruhu? (T6) | Kruh se nepotvrdil; stejný krok dají oblíbené dvojice bez kruhu. Test ale bral první znak každého řádku, a znak navíc je to jen u čtvrtiny z nich. Hledal tedy řadu v proudu, kde tři položky ze čtyř byly šum, a jeho „nepotvrdilo se“ má malou váhu. Totéž platí pro T5 a pro hledání dalších řad. | E21 | [zápis](../docs/archiv/EXPERIMENTY_do_2026-10-29.md#jdou-zacatky-radku-pod-sebou-po-kruhu-t6) |
| Jdou oddělené znaky navíc pod sebou v pevném pořadí? | Ne: −1,8 odchylky od zamíchaného, zasazenou řadu test najde s +11 až +15. Pořadí kruhu z f57v vyšlo jako náhodné (druhé ze šesti, +0,2). Znaku o řádek výš se nevyhýbají (stejný pod sebou 29 %, tolik co náhodou). Měřeno na 508 oddělených znacích ve 174 odstavcích. | A23 | [zápis](../docs/archiv/EXPERIMENTY_do_2026-10-29.md#jdou-znaky-navic-pred-radky-pod-sebou-v-pevnem-poradi) |
| Čím se znak navíc řídí? | Zčásti prvním znakem slova, před kterým stojí: 0,447 bitu z 2,16, zamíchané 0,039 (před `ch` je to `y` nebo `d`, před `o` `s`, před `a` `t`). Začátek slova a ruka vysvětlí asi 0,6 bitu, zbylých asi 1,6 neurčuje nic, co jsme měřily. Chová se jako kus slova, ne jako značka řádku. | A23 | tamtéž |
| Je znak navíc „konec slova, které tam není“, tedy šev? | Ne. Uvnitř řádku končí slovo před `ch` na `y`, `n`, `l` nebo `r`; `n`, `l`, `r` jako znak navíc nestojí nikdy. Po `-y` začíná další slovo na `q` ve 28 %, po znaku navíc `y` nikdy. | A23 | tamtéž |
| Jsou klíče dva, znak řádku a stránka? | Ne. Uvnitř stránky si řádky se stejným znakem nejsou podobnější (−0,6 až +2,4 odchylky); zasazený klíč nad pětinou slov test vidí s +11 až +55. Malý signál u prvního znaku všech řádků dělají první řádky odstavců. | A24 | [zápis](../docs/archiv/EXPERIMENTY_do_2026-10-29.md#dva-klice-naraz-znamena-znak-radku-neco-uvnitr-sve-stranky) |
| Vyhýbá se začátek řádku řádku nad sebou i na korpusu, a která jeho část? | Ano, silně a u všech rukou: stejný první znak pod sebou 230krát místo 434 (−11,4 odchylky). Patří to prvnímu znaku řádku jako takovému: řádky bez znaku navíc −10,5, znak navíc sám jen −2,1, a to, jestli řádek znak navíc má, se nestřídá. | I46 | [zápis](remotefox_analyza_kola_pokusy.md#vyhyba-se-zacatek-radku-zacatku-radku-nad-sebou-a-ktera-jeho-cast) |
| Je začátek slova plně daný koncem předchozího slova a zbytkem slova (krok 2 teorie)? | Ne. Ruce 2 a 3: podle zbytku 62,7 %, se koncem předchozího slova 68,7 % správně uhodnutých začátků (po řezech až 72,2 %); ruka 1: 68,5 → 68,8 %, proti textu s částmi rozdanými znovu +1,5 bodu (v I57 +2 až +6). Kontrola: zasazené pravidlo ve všech slovech 94,0 %, v polovině slov 72,7 %, začátky rozdané znovu 61,2 %; hádá se nejčastější začátek; stav jen poslední znak; bez recenze | I55 | [zápis](remotefox_analyza_kola_pokusy.md#je-zacatek-slova-plne-dany-koncem-predchoziho-slova-a-zbytkem-slova) |
| Je koncovka daná slovem bez koncovky a koncem předchozího slova? | Ne. Ruce 2 a 3: podle slova bez koncovky 35,3 % správně, s koncem předchozího slova 33,7 %; ruka 1: 40,3 → 38,3 %. Předchozí slovo nepřidá nic. Kontrola: koncovky rozdané znovu 34,9 → 33,5 %; zasazené pravidlo 90,4 %, v polovině slov 55,5 %; hádá se nejčastější koncovka; bez recenze | I56 | [zápis](remotefox_analyza_kola_pokusy.md#je-koncovka-slova-dana-zbytkem-slova-a-stavem) |
| Který z devíti stavů (z předchozího slova, z řádku, ze stránky) říká něco o začátku a koncovce téhož zbytku slova? | Rozdíl proti textu s částmi rozdanými znovu. Začátek: poslední znak předchozího slova +7,2 bodu (při držené stránce +5,3), stránka +3,5 (z větší části rozdíl rukou, ruka sama +2,2); koncovka: jen stránka +3,9. První znak řádku u rukou 2 a 3 −0,3 až +0,6 (při držené stránce −0,5 až +0,1), u ruky 1 u začátků +0,5 až +1,1; místo v řádku a líc nebo rub do +0,8. Kontrola: zasazené pravidlo podle znaku řádku: ve čtvrtině slov +2,2 / +4,2, v polovině +9,1 / +18,7, v desetině nevidět; stav měnící význam, ne tvar, míra nevidí; bez recenze | I57 | [zápis](remotefox_analyza_kola_pokusy.md#ktery-stav-rika-neco-o-zacatku-a-o-koncovce-slova) |
| Sahá první znak řádku přes celý řádek, nebo jen k druhému slovu? | U ruky 1 otevřené: stopa přes všechna slova +0,5 až +0,9 bodu (2,4 až 3,2 odchylky, žádné ze 40 rozdání tak vysoko); při drženém švu zbude +0,15 až +0,54; po místech s férovou nulou nic. U rukou 2 a 3 nic (−0,5 až +0,1). Kontrola: zasazené pravidlo řádku ve čtvrtině slov dává u ruky 1 +0,27 a +0,89, u rukou 2 a 3 +2,1 a +3,2; první běh měl nefér nulu, závěr „druhé slovo“ stažen; po recenzi 7. 10. | I59 | [zápis](remotefox_analyza_kola_pokusy.md#saha-prvni-znak-radku-pres-cely-radek-nebo-jen-k-sousednimu-slovu) |
| Střídá se první znak řádku pod sebou? | Ano, a se směrem: stejný znak pod sebou 267krát místo čekaných 492, `q` nad `ch` 37krát a obráceně 12krát, `y` nad `d` 58krát a obráceně 33krát; nesouměrnost 130 proti 77 ± 10 (0 z 1 000 zamíchání). Pevný cyklus to není. U oddělených znaků navíc tohle střídání není, patří tedy začátkům slov, ne značce. | E20 | [zápis](remotefox_analyza_kola_pokusy.md#jsou-v-prepisu-nebo-na-okrajich-skenu-dalsi-zapsane-znacky) |
| Čím řádek začíná? | První slovo řádku má začátek nebo vysoký znak v 84 % případů, uvnitř řádku v 60 %, u všech rukou stejně. Nový jev to není: celý přebytek dělají `d`, `y`, `s`, tedy tatáž čtvrtina řádků se znakem navíc spočítaná jinak (`q` a `o` je na začátku řádku míň než uvnitř). Řádek skoro nezačíná holým `ch`, `sh` nebo `a`; taková slova dostanou znak před sebe. | A25 | [zápis](../docs/archiv/EXPERIMENTY_do_2026-10-29.md#cim-radek-zacina-slovem-se-zacatkem-nebo-holym) |
| Začíná se za kresbou znovu jako na začátku řádku? | Skoro. Na `d`, `y`, `s` začíná 47,9 % prvních slov řádku, 41,7 % prvních slov za kresbou uprostřed řádku (750 slov), 15,9 % slov uvnitř týchž přerušených řádků a 12,1 % slov uvnitř všech řádků. Kresba přeruší na stránkách bylin třetinu řádků. Čísla po rukou jsou v zápisu. | A35 | [zápis](../docs/archiv/EXPERIMENTY_do_2026-10-29.md#zacina-pisar-za-kresbou-znovu-jako-na-zacatku-radku) |

**Co z toho plyne pro sloupec na f49v:**

- **Znak na začátku řádku není věc levého okraje stránky.** Podobně začínají i kusy řádku za kresbou, které u okraje stránky nestojí. Je to jen první slovo za kresbou; druhé je už jako slovo uvnitř řádku.
- **Že znak není značka psaná do sloupce, z měření neplyne.** 718 ze 751 slov za kresbou stojí v řádku, jehož soused nad ním nebo pod ním je přerušený také. Text vpravo od kresby má tedy skoro vždy vlastní levý okraj přes několik řádků. Měření neříká, jestli písař psal přes kresbu řádek po řádku, nebo nejdřív levý sloupec a pak pravý. Jestli psal po sloupcích, je slovo za kresbou první slovo řádku pravého sloupce a sloupec značek podél kresby vyloučený není.
- **Domněnku o sloupci na f49v měření za kresbou neoslabuje ani neposiluje.** Značka řádku by na levém okraji pravého sloupce stála právě tak.
- **Sloupec od znaků navíc odděluje jen test řady** (A23): sloupec na f49v pevné pořadí má, znaky navíc jinde ho nemají. To domněnce ubírá.
- **Pro domněnku mluví jediné pozorování:** řádky na f49v začínají na `y`, `d`, `s` jen ve 12 %, jako by značka stála na okraji místo u prvního slova. Je počítané po znacích, takže chyba se `sh` se ho netýká. Přísnější míra rozdíl neukazuje (46 % proti 47 %).

Zůstávají dvě čtení sloupce a měření mezi nimi nerozhodlo. Buď je to vlastní věc té stránky: řada šesti značek zapsaná třikrát pod sebou, kterou někdo očísloval, bez vztahu k tomu, jak řádky jinde začínají. Nebo značka opravdu stojí místo znaku na začátku řádku, ale jen na téhle stránce.

## Co se nepotvrdilo a co jsme stáhly

Čtení, která na stránkách o kole nebo v jiných dokumentech stála a neobstála. Nevracet se k nim bez nového důvodu.

**O tvarech a pořadí**

- **Sloupec na f49v jde v pořadí kruhu („7 z 20 000“).** Z přepisu vyšlo pořadí kruhu jen na 7 z 20 000 zamíchání. Stálo to ale na ztotožněních znaků, která na skenech neobstála (`e` ze sloupce není znak 16. místa kruhu, oblouček v kruhu protějšek nemá). S jistými tvary dá stejně dobrou shodu 46 % všech pořadí šestice. Staženo (E22).
- **Sloupce na okrajích jsou abeceda.** Nejsou, písmena se opakují (E17).
- **Číslice 1 až 5 na f49v psala jiná ruka.** Tak to stálo v prvním zápisu. Sken v plném rozlišení to nepotvrdil ani nevyvrátil: tvary mají číslice jako foliace, ale jsou bledší než foliace a tah mají tenčí než sloupec. Kdo je psal, je otevřené (E22).
- **„`p` se v jedné čtvrtině kola píše jako `f`.“** Podle přepisu jsou to dvě čtvrtiny po sobě, ne jedna: první dvě mají `f`, druhé dvě `p`. Ani opravené čtení zatím není ověřené na skenu.

**O středu f57v** (obojí čtení jedné čtenářky z odpoledne 5. 10., jeden pohled na jeden výřez, bez měření; staženo týž večer po čtení pěti čtenářů naslepo, I33)

- **Střed je jedna postava otočená čtyřikrát o čtvrt kruhu** (horní zezadu, levá z profilu tváří doprava, pravá zepředu, spodní z profilu tváří doleva). Nepotvrdilo se: dvě postavy proti sobě jsou zezadu, čtyři různé pohledy to nejsou. Spodní postavu vidí z profilu jen čtenář s neotočeným obrázkem, tedy ve stejné poloze, v jaké ji viděla první čtenářka; výklad se mění s tím, jak je obrázek natočený.
- **Ruce ukazují z postavy na postavu dokola, a to je zápis pořadí čtvrtin** (horní má jednu ruku u nápisu a druhou nataženou k prstenci se značkami, levá natahuje ruku ke spodní, spodní zvedá ruku k pravé, pravá má ruku směrem ke středu). Nepotvrdilo se: místo kruhu čtyř vycházejí dvě dvojice (spodní s pravou, horní s levou) a ruce většinou končí u konců nápisů. Pořadí čtvrtin 1 → 4 → 3 → 2, které z toho dostala rodina kol jako kandidáta, oporu nemá, a ve zkušebním běhu mezi 24 pořadími nijak nevynikalo (I32).

**O tom, jak se list čte**

- **Dvě značky před slovem jsou souřadnice slova, tedy políčko tabulky 17 × 17.** Stejná značka na stejném místě nedá stejný okraj slova (0 z 18 dvojic, kontrola 2,16), slovo ze značek složené není a s nimi dohromady známé slovo nedá (2 z 20, kontrola 1,55 až 1,83). Na přesné kopii kola najdou značky jako souřadnice nejvýš 3 slova z 20, kontrolní kola stejně. Nepodpořeno (I31, I32). Vyloučené jsou jen vztahy viditelné na znacích; nastavení, které slovo změní k nepoznání, z dvaceti položek poznat nejde.
- **f57v je tabulka čtená po paprsku.** Prstence vůči sobě zarovnané nejsou a čtyři čtvrtiny nenesou proti téže značce stejná slova (I24).
- **f57v je doslovný nákres pomůcky, kterou se psal text.** Tři pomůcky postavené doslova podle stránky text nepřečtou a položky „značky + slovo“ nemají žádné pravidlo „vstup → výstup“ (F1 až F3). Čtyři šifry nad řadou sedmnácti padají na pořadí řeči (M8 až M11).
- **Kolo jako klíč v podobě „prstence se čtou proti sobě tak, jak jsou nakreslené“.** Ve zkušebním běhu nevyšlo, protože pod sedmnácti značkami je v ostatních prstencích jen 6 až 13 různých věcí. Je to **slabé**, ne vyloučené: 240 výkladů z 66 milionů (I32).

**O znaku navíc a sloupci na f49v**

- **Znak navíc je značka řádku, která se s každým řádkem posouvá.** Střídání prvního znaku pod sebou tak vypadalo. U oddělených znaků navíc ale žádné pořadí ani střídání není (A23).
- **Písař si na začátku řádku vymyslí náhodný znak a od něj šifruje dál** (tip RemoteFox). První půlka drží: znak z větší části nic nepředpoví (z 2,16 bitu zůstává volných asi 1,6; první zápis uváděl 1,5). Druhá ne: slovo za znakem na něj nenavazuje jako na konec slova.
- **Klíče jsou dva, znak řádku a stránka** (tip RemoteFox). Uvnitř stránky si řádky se stejným znakem podobnější nejsou (A24).
- **„Řádek začíná slovem se začátkem“ je nové pravidlo u většiny řádků a znak navíc je jen jeho viditelná část.** Druhá recenze ukázala, že je to tatáž čtvrtina řádků spočítaná jinak (A25).
- **Za kresbou se začíná stejně často jako na začátku řádku (47,4 / 50,3 / 26,8 / 22,4 %).** Ta čísla byla špatně: skript počítal slova na `sh-` jako slova na `s`. Správně je 47,9 / 41,7 / 15,9 / 12,1 %; jev stojí, ale je to „skoro tak často“ (A35).
- **Z měření za kresbou plyne, že znak není značka psaná do sloupce, a sloupec na f49v tím ztrácí obecný protějšek.** Obojí jsme napsaly 5. 10. a po čtvrté recenzi stáhly. Důvod zněl: značka řádku by stála jednou na řádek, ne znovu za každou kresbou. Neplatí: jestli je text vpravo od kresby vlastní sloupec řádků, stojí značka na jeho levém okraji právě tak.
