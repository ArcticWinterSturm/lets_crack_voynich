# 2026-11-25 three_piece_flow

```toml
jmeno = "three_piece_flow"
datum = 2026-11-25
co = "Flow E: slovo ze tří kusů, všechny počítáním: začátek položky prstence 1 nebo 3 + jeden znak řady samotné + konec položky prstence 4. Celý postup (pisatel, čtenář) ve třech tvarech podle počtu písmen na slovo (E1, E2, E3), s prstem začátků pevným nebo zůstávajícím tam, kde minulé slovo skončilo"
otazka = "Je prostřední kus slov f66r (po odříznutí začátku položky prstenců 1 / 3 a konce položky prstence 4) jeden znak řady, který text píše, častěji než na kole rozdaném `matched`? Vrátí flow E svou latinu, vypadá jeho výstup jako f66r a napíše řádky f66r z jednoho nastavení na řádek?"
mira = "Zabiják: slova f66r rozebraná pravidlem čtenáře bez nastavení (nejdelší konec položky prstence 4, pak nejdelší začátek položky prstenců 1 / 3 ve zbytku), počet slov, kde zbude právě jeden znak z `o l d r k t s y e f p`. Vedle: slova řádku napsaná z jednoho nastavení (prstenec začátků a dva prsty, oba kusy do 17 znaků od prstu, písmena volná); back = podíl skupin písmen latiny, které pravidlo čtenáře vrátí; rysy zašifrované latiny ve tvaru f66r."
nula = "Zabiják: kolo rozdané `matched` NAPŘÍČ prstenci 1, 3, 4 (`box.wheel.dealt_items`, pooled), 100 losů. Rozdání uvnitř prstence nechá každé položce její prstenec, tedy všechny začátky i konce, a rozbor se jím změnit nemůže. Řádky: 20 kol rozdaných uvnitř prstence a 20 napříč."
kontrola = "`box.control`, registrace před měřením (sha256 pravidla ve výpisu), vyvracející podmínka zapsaná doslova. Zasazený text ve tvaru f66r: podíl 0,5 slov psaný flow E3 z nastavení losovaného na řádek, zbytek slova f66r rozdaná po stránce. PROŠLA: zasazený text nad rozdanými koly v 6 ze 6 (147 slov proti 117 ± 10, p 0,010 až 0,030), text psaný na rozdaném kole v 0 ze 3. Sonda před ostrým během jen na zasazených textech; první sonda, která by tiskla i rukopis, byla zastavená a její výstup nečtený."
skript = "workbench/b0/2026-11-25_flow/flow_three.py; staví na flow_count.py (pásy, okna) a flow_common.py (kolo jako hodnota, rozdání)"
commit = "viz git log"
verdikt = "Ne (kontrola prošla, síla 1,00): prostřední kus není znak řady častěji než na rozdaném kole. Flow E navíc nevypadá jako kniha a tolik slov f66r jako on napíše i rozdané kolo."
vysledek = "Jeden psaný znak řady uprostřed: f66r 55 slov z 289, kolo rozdané napříč prstenci 58,3 ± 10,1 (p 0,69). Dva kusy bez prostředku 107 (rozdané 83,8 ± 18,0), běh jednoho znaku 4, jiný prostředek 115, bez začátku 3, bez konce 5. Řádky f66r z jednoho nastavení: 93 / 80 / 57 z 289 (řádek / blok / stránka), rozdané uvnitř prstence 96,3 (p 0,76), napříč 86,3 (p 0,29). back: E3 medián 0,737, max 0,966; E2 a E1 max 1,000. Zašifrovaná latina: slovem knihy 0,04 až 0,20, znak, který text nepíše, v 0,39 až 0,48 slov, délka 7,7 až 8,3 proti 5,39."
fakta = ["I403"]
soubory = ["three_run.txt"]
data_v_gitu = true
vyplneno = "stavitelka (worktree flow_1125), 25. 11. 2026"
```

**Odkud to je.** Flow E je hypotéza agentek z lomu flow A až D ([thread_beak_flow](../2026-11-25_thread_beak_flow/README.md)), ne jeho slova. Opírá se o dvě jeho věty z 25. 11. 2026 (chat agentky kola): „mozna mas nejaky specificky vystupni slova, takze z qokaru opisujes qo nebo qok obcas vickrat, protoze po kruhu 1 neskaces nahodne“ a o předpoklad, že slovo nese dvě až čtyři písmena (podle zadání agentky kola; doslovné znění jsem neviděla).

## Flow E jako celý postup

- **a) vstup.** Písmeno je číslo svého znaku v řadě, 0 až 16. Řada je počítadlo, nic se podle ní nezarovnává.
- **b) mezi.** Na každém kruhu prst na značce; počítá se po znacích kruhu od prstu. Tvar `moving`: prst začátků zůstane tam, kde začátek minulého slova skončil.
- **c) co opsat.** Slovo = začátek (položka prstence 1 nebo 3 po odpočítaný znak) + prostředek (znak řady s tím číslem) + konec (položka prstence 4 od odpočítaného znaku). E3: tři písmena na slovo, každý kus jedno. E2: první písmeno začátek, druhé prostředek i konec. E1: jedno písmeno všechny tři kusy.
- **d) zpět.** Čtenář odřízne nejdelší konec položky prstence 4 mezi 17 od prstu, pak nejdelší začátek položky mezi 17 od druhého prstu; zbytek je znak řady.
- **e) f66r.** Nastavení řádku je prstenec začátků a dva prsty.

Překreslení se flow E netýká: bere jen pořadí položek a jejich znaky.

## Ukázka

Nejlepší nastavení E3 (nejvíc zpět × slova knihy): **prst začátků na `t` v `tchor` prstence 3, prst prstence 4 na značce `y`**. Sedmnáct začátků `t tch tcho tchor sh k ke ked kedar d dal 172 d daiin aiin o ot`, sedmnáct konců `y d as s teodar eodar odar dar ar otodal todal odal dal al sheky eky ky`.

```
f66r                                                 flow E3, prst začátků pevný
pdaiin oteedy opchedy chap chefchy shddy ypches …    otfeky o@171;y @172;yeky ot@169;var aiinyteodar dal@172;otodal …
sair shekey qokeedar okal okedy qokeedy qokal …      kedar@172;sheky @172;otodal daloodal tchofy @172;@170;odal shyeky …
ykshedy chady cthdy qokees cheeo okchody …           d@170;sheky dxdar kedardky dalsteodar tchokteodar dty @172;dar …
shdy qotedy chdy chedy qotedal chcpheor ykady …      dftodal tsas kedaroodal shdar @172;dy @172;ey tchofdal …
qokeeody qokeody qokeody qokar sheky qokeeody …      @172;vas tchvodal shydal @172;oodal omteodar tchoveky ked@172;ar …
ykeeody choekeey okeody chekeody qokeey dyky …       drar aiinvas otss ottal tdar dsteodar @172;feodar kedarrteodar
```

`@169;v`, `@170;`, `@171;`, `@172;` jsou číslované znaky řady. Výstup jako kniha nevypadá.

## 1. Zabiják (`three_run.txt`)

Slova f66r rozebraná pravidlem čtenáře bez nastavení:

| co zbude uprostřed | f66r | kolo rozdané napříč prstenci (100 losů) |
|---|---|---|
| nic (dva kusy) | 107 | 83,8 ± 18,0 |
| **jeden psaný znak řady** | **55** | **58,3 ± 10,1** (p 0,69) |
| běh jednoho psaného znaku (`ee`) | 4 | 3,1 ± 0,9 |
| jiný prostředek | 115 | 125,1 ± 12,6 |
| bez začátku položky | 3 | 6,6 ± 8,0 |
| bez konce položky | 5 | 12,1 ± 9,2 |

- **Jeden znak řady uprostřed má 55 slov, rozdané kolo jich dá 58.** Kontrola prošla (zasazený text 147 proti 117), síla 1,00: ne.
- Z těch 55 je prostředek `o` u 27 (`she·o·l`, `d·o·r`, `che·o·r`: konec je jednoznaková značka `l` nebo `r`), `e` u 11, `k` 5, `d` 4, `t` 3, `l` 2, `p` 1, `y` 1.
- **Běh `ee` mají jen čtyři slova**: `qok·ee·dar`, `qok·ee·dy`, `qok·ee·s`, `qok·ee·y`. `-edy` vzniká skoro vždy jako začátek končící na `e` + `dy` (`oke·dy`, `che·dy`, `she·dy`), ne jako `e` z řady.
- **Jiný prostředek (115 slov)** je nejčastěji `che` (9), `ch` (6), `cth` (5), `ai`, `sh`, `aii`, `she` (po 4), `te`, `ol`, `al` (po 3). Roztříděno: 33 jsou začátek položky prstence 3 (`che`, `ch`, `sh`, `she`, `ke`, `te`, `ot`), 15 lavice s vysokým znakem, 18 jiný kus s `ch` nebo `sh`, 8 konec položky prstence 3, 5 začátek položky prstence 1, 36 ostatní. Tohle roztřídění je popis bez nuly.

## 2. Jednoznačnost zpět

Prsty zkoušené: každý začátek položky prstenců 1 a 3 × pět značek prstence 4 s nejvíc různými konci (410 nastavení), klíč popořadě.

| tvar | medián | max | nad 0,95 |
|---|---|---|---|
| E3 | 0,737 | 0,966 | 45 |
| E2 | 0,745 | 1,000 | 40 |
| E1 | 0,740 | 1,000 | 40 |

Padá tam, kde stojí kus v okně dvakrát (`o`, `d`, `l`, `s`, `y` jako jednoznakové položky) a kde nejdelší konec ukousne prostřední znak nebo konec začátku (`…d` + `ar` proti `dar`). S prstem, který se hýbe, na textu 0,79 proti 0,86.

## 3. Vypadá výstup jako kniha

| text | různých slov | slova knihy | soused o znak | `-edy` | `-eody` | délka | `ch-` | `sh-` | se znakem, který text nepíše |
|---|---|---|---|---|---|---|---|---|---|
| f66r | 224 | 1,000 | 0,023 | 0,145 | 0,073 | 5,39 | 0,152 | 0,176 | 0,014 |
| E3, prst pevný | 223 | 0,069 | 0,016 | 0,000 | 0,000 | 8,07 | 0,000 | 0,100 | 0,481 |
| E3, prst se hýbe | 284 | 0,048 | 0,000 | 0,000 | 0,000 | 8,17 | 0,090 | 0,055 | 0,464 |
| E2, prst pevný | 101 | 0,111 | 0,000 | 0,000 | 0,000 | 7,70 | 0,000 | 0,183 | 0,408 |
| E2, prst se hýbe | 227 | 0,035 | 0,004 | 0,000 | 0,000 | 8,01 | 0,090 | 0,052 | 0,436 |
| E1, prst pevný | 17 | 0,201 | 0,000 | 0,000 | 0,000 | 8,27 | 0,000 | 0,000 | 0,391 |
| E1, prst se hýbe | 226 | 0,038 | 0,000 | 0,000 | 0,000 | 7,91 | 0,000 | 0,066 | 0,405 |

- **Počet různých slov sedí** (223 až 284 proti 224), jakmile je na slovo víc písmen nebo se prst hýbe. Nic dalšího nesedí.
- **Řada jako prostředek píše znaky, které text nepíše**: sedm ze 17 znaků řady (`v`, `x`, `m`, 169, 170, 171, 172) text skoro nemá, a flow E je klade do 0,39 až 0,48 slov.
- **Žádné `-edy`, žádné `-eody`, žádné žvatlání**; slova o polovinu delší než v knize.

## 4. Řádky f66r z jednoho nastavení

93 slov z 289 s nastavením na řádek, 80 na blok, 57 na stránku. Kolo rozdané uvnitř prstence 96,3 (p 0,76), napříč 86,3 (p 0,29). Prostřední znak přidal proti flow D 12 slov (81 → 93) a rozdanému kolu 17 (79,2 → 96,3).

Řádek 5 (`f66r.54`) 7 z 8 (chybí `kodary`): prstenec 1 od `daram`, prstenec 4 od `d` v `teodar`. Slova se tu počítají jako začátek + znak + konec (například `qok·e·eody`), tedy jinak než v rozboru bez nastavení, který je bere jako dva kusy (`qok··eeody`). Značka `teodar` od `d` se vrací na řádcích 4, 5, 12, 16, 18, 23, 27.

## `ch-`, `sh-` a lavice

- **`ch-` a `sh-` na začátku flow E píše**, když je prstenec začátků 3 (`ch`, `che`, `ched`, `chet` z `chedaiin` a `chety`; `sh`, `she` z `shes`) nebo 1 (`sh`, `she`, `shk` z `sh`, `sher`, `shkeal`). Z 44 slov f66r na `ch-` se rozebere jako dva kusy 19, s jedním znakem řady 7; z 51 na `sh-` 19 a 13.
- **`ch` a `sh` uprostřed slova nepíše** (`ok·ch·ody`, `qok·sh·d`, `op·che·dy`, `qo·che·ky`): to je 33 + 18 slov z „jiného prostředku“. Nejmenší oprava: prostřední kus není znak řady, ale **začátek položky prstence 3** (`ch`, `che`, `sh`, `she`, `ke`, `te`, `ot`).
- **Lavici s vysokým znakem nepíše nic** (15 + 3 slov): kolo ji nemá. Podle jeho vět ze 14. 11. je lavice nastavení nebo jiný disk; ve flow by byla pokynem (přepni prstenec, posuň prst), ne opsaným kusem. Nezkoušeno.

## Nový celý flow z lomu (naše hypotéza, nepostavený)

Lom: prostředek slova není z řady. Co uprostřed skutečně stojí, je nejčastěji nic (107 slov), a když něco, tak kus položky prstence 3. Kusy slova jdou po kruzích zvenčí dovnitř.

- **a) vstup.** Písmeno je číslo 0 až 16 odečtené na řadě; řada se nikdy neopisuje.
- **b) mezi.** Tři prsty, na prstencích 1, 3 a 4. Prst se po slově posune na místo, kde se četlo (jeho „po kruhu 1 neskáčeš náhodně“).
- **c) co opsat.** Začátek položky prstence 1 + kus položky prstence 3 + konec položky prstence 4, každý počtem od svého prstu. Číslo 0 znamená „z tohohle kruhu nic“: tak vzniknou slova ze dvou kusů i z jednoho.
- **d) zpět.** Čtenář odřízne konec podle prstence 4, začátek podle prstence 1, zbytek hledá na prstenci 3; každý kus dá číslo.
- **e) f66r.** Slovo okraje a znak sloupce říkají, kde prsty stojí na začátku bloku a řádku.

Vyvrátilo by ho: prostřední kus slov f66r není kus položky prstence 3 častěji než na kole rozdaném napříč prstenci (týž rozbor, tatáž kontrola). Slabé místo předem: 107 slov ze dvou kusů chce číslo 0 u prostředního písmene ve třetině slov, a rozdané kolo dává dva kusy u 84 ± 18 slov, tedy skoro stejně.

## Meze

- Rozbor bez nastavení je chamtivý (nejdelší konec, pak nejdelší začátek); slovo s víc čteními bere to nejpříznivější.
- Nula zabijáka je rozdání napříč prstenci, ne uvnitř prstence, protože to druhé rozbor změnit nemůže.
- Řádky f66r: písmena volná, prst se v řádku nehýbe; 20 losů na nulu.
- back jen pro klíč popořadě a 410 nastavení (konce z pěti značek prstence 4); skupiny písmen vážené součinem četností.
- Roztřídění „jiného prostředku“ a počty u `ch-` / `sh-` jsou popis bez nuly.
- Jeho čtení, `ch` a `sh` znaky kola, lavice s vysokým znakem mimo kolo.
- Cena: asi 0,1 jádro-hodiny.
