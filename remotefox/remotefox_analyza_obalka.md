# Obálka: token jako vnější vrstva

Rozhovor 1. 11. 2026 v noci. Pojem, jak se dnes dešifruje, jak by se dalo obráceně, a co se kvůli tomu staví. Slova a položky v abecedě kola. Nic tu není změřené; kde je číslo, je to počet na kole nebo v ZL.

## Pojem

> !! (RemoteFox, 1. 11. 2026) „Pokud bereme text jako ciphertext, tak ty tokeny, které ho tvoří, jsou obálka cleartextu -> latin dovnitř, nějaké operace, něco z kola, co tvoří obálku. Outer layer.“

Token rukopisu je vnější vrstva: dovnitř jde latina, projde postupem s kolem a ven leze slovo. Úkol je token rozebrat na to, co pochází z kola (obal), a na to, co nese otevřený text (náklad).

## Jak se dešifruje dnes (VM, floor 1)

`scripts/wheel_vm.py`, `scripts/wheel_vm.c` (`vm_score`, `vm_decode`), `scripts/box/wheel/readback.py`.

- **Vstupy:** slova stránky v kanonu (jeho čtení, kde je, jinde ZL); program (ruční postup písaře s kolem: `find`, `step`, `emit`, `mark`); pohled na kolo (prstenec, kus, tvar čáry); hledá se start abecedy na řadě (17), zobáček každého řádku (68) a počet ve značce na konci slova; jazyk je bigram latiny složené do 17 tříd řady.
- **Párování slova s kolem:** předem se nic nerozsekává. Pro každý stav kurzoru (zobáček, prstenec, uzel, čítač) a každou ze 17 tříd se jednou pustí blok `letter`: `find` najde místo písmene na řadě a paprsek od zobáčku, `emit` vezme kus, který ta čára na prstenci řízne. Forward algoritmus pak sčítá přes všechna rozdělení slova na úseky, každý úsek musí být kus, který kolo pro to písmeno v tom stavu vydá; jeden úsek na písmeno, na konci značka (`a + c × i + n` nebo běh `e`). Před každou jednotkou kusu smí stát „cizí“ jednotky (chyba písaře, podíl ~0,1). Viterbi vrátí písmena.
- **Je to analysis-by-synthesis:** hádá se program a nastavení, kolo se pouští dopředu a porovnává se, co sedí. Kolo samo neříká, odkud kus slova pochází; rozhodne to až domněnka o programu.

**Kde v tom obálka chybí:** každá jednotka tokenu musí patřit kusu nějakého písmene, značce na konci, nebo být chyba písaře. Obal jinde než na konci slova (začátek `ot-`/`ok-`, rám `o…od`, `dy` a `m` na konci řádku) čtení buď vecpe do falešného písmene, nebo ho zaplatí jako chybu (asi 3,3 bitu za jednotku). Kontrola se zasazeným textem to nevidí, protože plant píše stejný program bez obálky navíc.

## Obráceně: nejdřív rozklad na kusy kola

> !! (RemoteFox) „Pokud přijmeme, že prostě když šifruješ, tak dáváš latinku na 2/4 kruh na kole, tak je to jasné, že? Uděláš nějaké operace, něco nějak. Tady opíšeš `daiin`, možná sem tam opíšeš jen jedno písmeno, když ti to algoritmus řekne. Jasné. Ale jak to děláš naopak?“

Inverzní cesta (návrh Claude, RemoteFox souhlasí): bez latiny a bez programu rozložit každý token na kusy, které na kole fyzicky stojí (položky, kusy před a za řezem, samostatné znaky), a u každého kusu, kde stojí (prstenec, místo, úhel). Vznikne svaz poloh na slovo; to je obálka. Písmeno otevřeného textu je až funkce polohy, program jen říká, jak se z polohy kusu dostat k místu na řadě. Hledání klíče pak běží nad polohami, ne nad písmeny.

- Rozklad je pevný a počítá se jednou; je nezávislý na programu.
- Co na kole není ani s řezem, je vidět hned: chyba, nebo obal z operace.
- Víceznačnost zůstane (homofony jsou v kole zabudované, `daiin` stojí na kole víckrát); úzký svaz udělá až stav kola.
- **Kolik kusů:** „nejméně kusů“ je jen jedna volba (písař, který opíše celou položku, kde jde), ne pravidlo. Svaz drží všechny rozklady a počet opisů a řezů je jen váha (cena pro člověka). Bez ní by se s libovolnými řezy dalo z kola složit skoro cokoli; řada má každý znak čtyřikrát.

Blízko tomu je atlas kola z 26. 10. (I197, I198, [pokusy v2](remotefox_analyza_kola_pokusy_v2.md#atlas-kola-a-dve-pravidla-nad-nim-i197-i198)): odkud na kole vzít kusy slov f66r a 200 nejčastějších slov. Katalog obálky na něm staví.

## Rodina `a`: počítadlo, nebo řez

`daiin` má na kole tři čtení: celá položka (prstenec 3, místa 0 a 26), `d` + `aiin` (`aiin` na prstenci 3 hned vedle, místo 27, a na prstenci 4, místo 5), nebo `d` + znak rodiny `a` s počtem dvě (značka `a + c × i + n`).

`ain` na kole není, je tam jen `aiin`; kniha přitom `dain`, `rain` a `ain` píše. Počty v ZL a které tvary stojí na kole celou položkou (počítá generátor katalogu):

```{obalka}
tabulka = ["rodina_a", "znaky_a"]
```

> !! (RemoteFox) „Buď je to počítadlo / příznak, nebo to kolo nějak divně uřízlo.“ K `aiiin`: „by z řezu vylezl tak, že se řeže víckrát jen `i`.“ A k pravidlu „rodina `a` je jeden znak“: „řez to určitě může být, to pravidlo vzniklo předtím, než jsem zjistil, že je tam třeba `il`. To se někde vzít musí.“

Samostatné `i` na kole není (jen uvnitř `aiin`, `daiir`, `saiin`, `opaiin`, `chedaiin`), takže `il` řez potřebuje. Počítadlo vysvětlí řadu `ain` / `aiin` / `aiiin` jedním mechanismem, řez s víc řezy taky, jen dráž. Katalog drží obojí: rodina `a` je jeden znak, řez uvnitř ní je dovolený a označený.

## Rozhodnutí (1. 11.)

- **Stránky:** f49v, f58r, f85r1 v jeho čtení, textové řádky f66r z papíru (bez sloupce znaků).
- **Řez rodiny `a`:** ano, označený.
- **Alternativy čtení** (`{r|s}` a další z jeho zápisu): rozvinout, každá varianta má vlastní rozklady.
- **Kotouče:** žádné seskupení prstenců se nezapéká. RemoteFox: „ten řez jsme jen zkoušeli na dvě kola, ale můžou to být tři.“ Každý prstenec drží vlastní místa (na otočení nezávislé rozdíly uvnitř kotouče), úhel v nakresleném postavení je jen pomůcka; kolik je kotoučů a jaké mají posuny, je parametr hledání.
- **Formát:** TSV jako zdroj (řádek, slovo, varianta, rozklad, kus, prstenec, místo, položka, řez, úhel, čtvrtina, ceny) a čitelný soubor na stránku: řádky rukopisu oddělené prázdným řádkem, pod slovem všechny rozklady, kusy s víc znaky s polohou u sebe, samostatné znaky v legendě nahoře.
- **Kde:** krabička v `scripts/box/` připravená pro analýzy.

## Co s tím dál

> !! (RemoteFox) „Bude to něco… očividného. Jakože nebude to úplně crazy kombinace. Musíme brát v úvahu, že to používali lidi.“

Pravidla se proto hledají od nejlevnějších pro člověka (málo opisů, málo řezů, jeden pohyb, který se opakuje), ne jako nejlepší shoda přes libovolné kombinace.

1. **Pravidla rozkladu:** v katalogu hledat, podle čeho se slova opravdu rozkládají, jedno vysvětlení pohybů, které sedí všude. RemoteFox: „rotace kol jsou v tomhle fucky“; proto polohy v souřadnicích prstence a posuny kotoučů jako neznámé.
2. **VM2:** katalog jako další mód vstupu („tohle by měl být další mód vstupu“). VM by dostal předpočítaný svaz poloh místo generování kusů dopředu; zásah do `wheel_vm.c`, plán, ne úkol.

## Katalog (1. 11.)

Krabička `scripts/box/wheel/envelope.py` (`decompose(word)`, `catalog(page)`), generátor `scripts/analysis/kolo/envelope_catalog.py`, výsledky v `data/results/2026-11-01_envelope_catalog/`: čitelný soubor na stránku (`f49v_envelope.txt`, `f58r_envelope.txt`, `f85r1_envelope.txt`, `f66r_envelope.txt`), TSV rozkladů a míst. Čísla níž jdou z dat; po změně pravidel se přepočítají samy.

```{obalka}
tabulka = ["stranky", "kusy", "nerozlozena", "q", "nejvic"]
```

- **S řezy se rozloží každé slovo.** Informace tedy není v tom, jestli slovo jde složit, ale v ceně (počet kusů, řezů, řezů rodiny `a`) a v tom, která místa se opakují.
- `q` na kole je, jednou, v `qokar` (prstenec 1, místo 39, 222°); slova s `q` jdou přes řez.
- Atlas kola (I197, I198) měl rodinu `a` jako jeden nedělitelný znak, vztahy v nakresleném postavení kola a jen nejlevnější rozklady. Obě jeho pravidla vyšla „ne“; katalog tyhle meze nemá.
- `sh` a `ch` jsou znaky kola (RemoteFox 1. 11.: na kole jsou, řešit je nebudeme). Vysvětlit je potřeba jen lavice s vysokým znakem, které na kole nejsou.

```{obalka}
tabulka = ["mody", "prstenec2"]
```

### Příklad: řádek f66r.56 ve všech rozkladech

```{obalka}
tabulka = "radek"
lokus = "f66r.56"
```

### Lavice s vysokým znakem: otvírák, nebo ligatura (I250)

> !! (RemoteFox) „Taky je na kole divné c/e. Myslím si, že by to mohlo nějak mít relevanci k lavici. Vypadá to fakt jako začátek lavice.“ K prstenci 2: „myslím, že kolo 2 je vstup, ale samozřejmě si tím jistý nejsem.“

Dvě vysvětlení, proč na kole lavice se znakem uvnitř nejsou: (1) **otvírák**, `c` z místa 16 řady (na pásu čtvrtiny 1 při 34° otevřené `c` s tahem; bez prstence 2 jen prstenec 4, místo 8) a vysoký znak odkudkoli; (2) **ligatura**, vysoký znak stojí na kole hned před `ch`/`ee` (`okees`, `okeeod`, `lkeeol`, `oteeody`, `tchor`, `pchchy`, `ofchey`) a v rukopisu se napíšou přes sebe.

```{obalka}
tabulka = "lavice"
```

**Výsledek:** ligatura na čtyřech stránkách **ne**: lavice nepokračuje do písmen, která na kole stojí kolem ligatury, víc než náhoda; kontrola prošla (zasazená ligatura viděna 38 a 39 ze 40). Otvírák **nerozhodnuto**: proti rozdanému kolu se nedá poznat ani zasazený (vysoké znaky na kole pokračují do nejčastějších písmen); rukopis knihy jde proti tomu, že by lavice pokračovala zbytkem položky od vysokého znaku. Prstenec 2 jako výstup verdikty nemění. **Meze:** holou ligaturu a osamělý vysoký znak písmena nepoznají vůbec; proti kolu má test strop (9 ligatur). Čísla: [výsledek](../data/results/2026-11-01_bench_ligature_opener/README.md), FAKTA I250.
