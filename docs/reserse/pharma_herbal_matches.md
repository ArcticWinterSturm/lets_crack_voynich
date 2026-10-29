# Pharma ↔ herbal: stejná rostlina nakreslená dvakrát

Rešerše 2026-09-30. Pharma = f88r–f89v2 (Q15) a f99r–f102v2 (Q19). Pozor: f87, f90, f93–f96 jsou **[herbal B](../../RUKOPIS.md#dve-podoby-textu-a-a-b)** stránky, i když leží v pharma kvírech (f90v1, f95r2 a f96v jsou tedy „herbal“).

## Hlavní zdroje

1. **ZL3b-n.txt, komentáře `# Same plant as …`** (máme lokálně v `data/ZL3b-n.txt`). 14 záznamů na herbal stránkách. Autoři jsou zkratkami: Petersen, Stolfi, FSG, GL. `?` = pochybné.
2. **voynich.ninja thread 4067 „Matching Plant Images Internally“** (Mark Knowles, od 09/2023, 21 stran) – https://www.voynich.ninja/thread-4067.html
   - Mark Knowles: ~108 párů obrázků. Ty ohodnotilo 4–6 lidí (Koen G, merrimacga, ReneZ, bi3mw, …) na škále 0–3 ve sdílené Google Sheet („Plant Match Ratings“, na Koenově Drive). Sheet ani obrázky nejsou pro hosty dostupné (odkazy se skrývají), takže **Markův seznam 1–108 s lokusy nemám**.
   - ReneZ (5. 10. 2023) přidal 31 párů od Th. Petersena (kód ThP) a svých 30 párů.
   - Jorge Stolfi (18. 11. 2025) zveřejnil **striktní seznam** „stejná kresba, ne jen stejná rostlina“ (stejná póza i perspektiva, pharma kresba je podmnožinou herbal kresby). Kind 1 = dobrá shoda, 3 = „proposed but unconvincing“.
   - Bernd (14. 11. 2025): 8 „téměř jednoznačných“ shod (skóre > 2,5) leží všechny na f102 nebo f89v2. V top 32 shodách (skóre ≥ 2) je 75 % [Hand 1](../../PISARI.md).
3. **voynich.nu, popisy kvírů Q15/Q17/Q19** (Zandbergen) – https://www.voynich.nu/q19/index.html , https://www.voynich.nu/q15/index.html . Fragmenty mají **Petersenova čísla** (1–241) s mřížkou řádek/pozice. Rene rozlišuje „appears to be the same plant“ (konsenzus z fóra) od „shows some similarity“. Petersenova čísla jsou v ZL jako `<!NN>` tagy, takže podle nich jde fragment spárovat s label lokusem.
   - Pozor, voynich.nu vrací 406 (mod_security), když nemá browserový User-Agent.
4. Stolfiho staré poznámky (~1999–2002): https://www.ic.unicamp.br/~stolfi/voynich/Notes/040/data/f102r1 (a další stránky). „Fair copies“: f102r1[3,1]=f37v, [3,2]=f1v.

## Konvence souřadnic (zdroj chyb)

- **voynich.nu (Petersen #)**: řádky podle rostlin, pozice zleva. Za primární klíč beru tohle.
- **ZL `[r,c]`**: u f99r to jsou řádky *label bloků*, ne rostlin. ZL f99r[4,1] = Petersen #94 = voynich.nu řádek 5.
- **Stolfi 2025 `(row,plant)`**: f89v2 volá „f89v3“. U f89v2 horní řádek dává (1,5), zatímco ZL (1,4). U f102v1 píše (2,3), ačkoli slovně „bottom middle“ = #240 = (2,2).
- nablator (thread 4067 s. 5) našel v ZL komentářích 3 chyby lokusů (viz poznámky v tabulce).

## A. Silné shody (konsenzus: ≥ 2 nezávislí navrhovatelé a zároveň Stolfi kind 1 a Rene „same plant“)

| # | Pharma (Petersen #, voynich.nu r/pos) | Pharma label (ZL lokus) | Herbal | Navrhli | Poznámka | URL |
|---|---|---|---|---|---|---|
| 1 | f102r1 #203 (3,1) | — (bez labelu; `f102r1.12 ddardsh` = kontejner 203a) | f37v | ZL (Stolfi ?), Stolfi 1999+2025 k1, Rene | kořen+listy, bez květu | [4067 s.21](https://www.voynich.ninja/archive/index.php/thread-4067-21.html) |
| 2 | f102r1 #204 (3,2) | — | f1v | ZL (Petersen, Stolfi), Stolfi k1, Rene, JKP (jako „Petersen“) | nejlépe rozebraná shoda (Stolfi s.17–18) | [4067 s.17](https://www.voynich.ninja/archive/index.php/thread-4067-17.html) |
| 3 | f102r2 #205 (1,1) | — | f47v | ZL (Petersen), Stolfi k1, Rene | | voynich.nu Q19 |
| 4 | f102r2 #206 (1,2) | — | f32v | ZL (FSG, Stolfi ?), Stolfi k1, Rene | jediný pár i s květem | voynich.nu Q19 |
| 5 | f102r2 #212 (3,1) | **koldarod** `f102r2.21` | f18v | ZL (FSG, Stolfi ?), Stolfi k1, Rene | jen kořen | voynich.nu Q19 |
| 6 | f102r2 #213 (3,2) | **odalydary** `f102r2.22` | f23r | ZL (FSG, GL), Stolfi k1, Rene | ZL chybně píše [3,1] (nablator). Rene: #212/#213 stojí vedle sebe a f18v/f23r jsou na stejné straně bifolia v Q3 | [4067 s.10](https://www.voynich.ninja/archive/index.php/thread-4067-10.html) |
| 7 | f102v1 #240 (2,2) | **loralody** `f102v1.17` | f19r | ZL (Stolfi ?), Stolfi k1, Rene | Stolfi píše (2,3), ale je to „bottom middle“ = (2,2) | [4067 s.19](https://www.voynich.ninja/archive/index.php/thread-4067-19.html) |
| 8 | f89v2 #54 (1,5) | chokam `f89v2.6` *(odvozeno z pořadí, neověřeno)* | f48v | ZL (Stolfi ?), Stolfi k1 (od 17. 11. 2025, „f89v3 (1,5)“), Rene; Mark #9 | ZL píše „f89v[1,4]“ (chyba). Podle Rene/Bernda je f48 jediný pár mimo Herbal-A / Hand 1 (asi Hand 5, **neověřeno**) | [4067 s.20](https://www.voynich.ninja/archive/index.php/thread-4067-20.html) |
| 9 | f89v2 #61 (3,4) | **daseky** `f89v2.28` | f48r | ZL (Stolfi ?), Stolfi k1, Rene | | voynich.nu Q15 |

Pozorování: 7 z 9 párů leží na foldoutu **f102** (bifolio f99+f102). Podle Stolfiho jsou „all the real Herbal-Pharma matches“ na f102, s výjimkou f89v2.

## B. Slabší shody (jeden navrhovatel, nebo označené „?“ či „some similarity“)

| # | Pharma (Petersen #, r/pos) | Pharma label (ZL) | Herbal | Navrhl | Důvěra |
|---|---|---|---|---|---|
| 10 | f99r #94 (5,1) = ZL f99r[4,1] | tolsasy `f99r.46` | f96v | ZL (GL ?), Rene „similarity“ | střední |
| 11 | f100r #116 (1,2) | sochorcfhy `f100r.2` | f96v | Rene „similarity“ | slabá (druhý kandidát pro f96v) |
| 12 | f100v #136 (2,2) | ykchochdy `f100v.6` | f90v2 | ZL (Stolfi ?; ZL chybně „f100r[1,3]“), Rene „similarity“ (u obou stran) | střední |
| 13 | f100r #117 (1,3) | otear `f100r.3` | f90v1 | ZL (Stolfi ?) | slabá |
| 14 | f99v #110 (3,2) | otal `f99v.27` / chor.olekor `f99v.28` | f90v1 | Stolfi 2025 kind 3 („unconvincing“) | slabá |
| 15 | f99v #110 (3,2) | tamtéž | f34v | Rene „similarity“ | slabá, konflikt s #14 |
| 16 | f99r #80 (3,1) | oaro `f99r.20` (80b) | f51r | Stolfi 2025 kind 3, Rene „similarity“ | slabá |
| 17 | f100v #131 (1,1) | tolchd `f100v.1` | f3v | ZL „Same **root** as“ (Petersen) | slabá, jen kořen |
| 18 | f88r #11 (3,2) | ? (počty řádků ZL a voynich.nu nesedí) | f90r2 | Rene „similarity“ | slabá |
| 19 | f88r #8 (2,3) | ? | f15v | Petersen (via Rene) | slabá |
| 20 | f88v #22 (3,3) | dararda `f88v.30` *(odvozeno)* | f94v | Rene „similarity“ | slabá |
| 21 | f89r1 #25 (1,3) | otoldy `f89r1.4` *(odvozeno)* | f57r | Rene | slabá |
| 22 | f89r1 #26 (1,4) | ararchodaiin `f89r1.5` *(odvozeno)* | f43v | Petersen („To Be Checked“) | slabá |
| 23 | f89r1 #28 (2,2) | otorain `f89r1.13` *(odvozeno)* | f30r | Rene | slabá |
| 24 | f89r1 #31 (3,2) | [s:r]ydarary `f89r1.26` *(odvozeno)* | f33r | Rene + Petersen | slabá–střední |
| 25 | f89r2 #35 (1,3) | saloiinsheol `f89r2.4` *(odvozeno)* | f35v | Rene | slabá |
| 26 | f89r2 #40 (3,1) | ? | f87v | Petersen | slabá |
| 27 | f89v2 #50 (1,1) | okam `f89v2.2` *(odvozeno)* | f10v | Rene | slabá |
| 28 | f89v2 #52 (1,3) | darcheor `f89v2.3` *(odvozeno)* | f40v | Petersen | slabá |
| 29 | f89v2 #56 (2,2) | dykaran `f89v2.13` *(odvozeno)* | f24r | Rene | slabá |
| 30 | f89v1 #64 (1,3) | darshody `f89v1.4` *(odvozeno)* | f90v1 | nablator – jen znak „clawed roots“, ne celá rostlina | velmi slabá |
| 31 | f99v #95 (1,1) | otoldy `f99v.2` (95b) | f44r | Rene | slabá |
| 32 | f100v #133 (1,3) | **opchor** `f100v.3` | f13v | Rene | slabá (viz label C2) |
| 33 | f101r #150 (2,2) | — (f101r nemá labely) | f30v | Rene | slabá |
| 34 | f101r #155 (3,2) | — | f49r | Rene | slabá |
| 35 | f101r #168 (3,5) | — | f4v | Rene | slabá |
| 36 | f101v #188 (1,7) | ? (18 labelů f101v nejde namapovat na 28 fragmentů) | f37r | Rene | slabá |
| 37 | f102r2 #209 (2,3) | — | f53r | Rene | slabá |
| 38 | f102v2 #225 (2,5) | sarol `f102v2.14` | f36r | Rene | slabá |

„*(odvozeno)*“ znamená, že label jsem přiřadil já podle pořadí `@Lf` řádků v ZL. Tam, kde ZL nemá Petersenův tag, předpokládám pořadí zleva doprava. Počty labelů a fragmentů v řádku sedí, ale pořadí není ověřené na skenu.

Nezahrnuto, protože chybí explicitní folio: Markových ~108 párů (sheet), Petersenových 31 a Reneho 30 párů v sheetu (na voynich.nu je jen jejich výběr), nablatorův pár „faces in roots – f89r1[3,2]“ (herbal strana schovaná za odkazem), Berndova zmínka o „decent match for f94r“ (Hand 3) a ohlášené „callbacks“ Lisy Fagin Davis na Herbal-B (vlákno 4081, 04/2024; publikaci jsem nenašel). Herbal-herbal páry (f39r–f95r2, f3v–f90r1, f17v–?, f87r–?) a pharma-pharma páry (Markův seznam z 2. 10. 2023) vynechávám.

## C. Tvrzení o shodě label ↔ text herbal stránky

| # | Label (ZL) | Herbal strana | Tvrzení | Kdo | Můj check proti ZL |
|---|---|---|---|---|---|
| C1 | [koldarod](../popisky/f102r2.md) `f102r2.21` (pár #5 → f18v) | f18v | Prvky labelu se na f18v nápadně koncentrují: „told“ (f18v.1), „qokol dardy“, poslední slovo „ykol.dom“ (Ruby čte m ≈ r…) | justaqueerdragon ([thread 4223](https://www.voynich.ninja/thread-4223.html), 3/2024), Hermes777 (tamtéž: „demonstrable prefiguring“), Ruby Novacna ([4067 s.10](https://www.voynich.ninja/archive/index.php/thread-4067-10.html)) | Přesná shoda **ne**. f18v.7 = `qokol.daiin.qokol.dar.dy`, f18v.10 končí `ykol.dom`. „koldarod“ je v ZL hapax. Je to shoda po kouscích nad velmi častými prvky (qokol/dar/ol), takže hodnotím jako slabou. |
| C2 | opchor `f100v.3` (#133) | f13r | Vzácný label se vyskytuje v textu f13r, ale podobnost rostlin je „rather vague“. Slovo je i na 2 dalších herbal stránkách. | Oocephalus ([thread 196](https://www.voynich.ninja/thread-196.html), 2/2016) | Ano, `f13r.1` obsahuje `opchor`. V ZL je 5 samostatných tokenů. Zajímavé: Rene nezávisle páruje **obrázek** #133 s **f13v**, tedy druhou stranou téhož folia. |
| C3 | opaldaiin `f89v1.24` (Stolfi čte „opoldaiin“) | f1r | Podobá se titulu `f1r.21 otol.daiiin`. Bez obrazové shody. | Stolfi, poznámky Notes/040 | Pouze podobnost, ne shoda. |
| — | otory `f102v2.8` ↔ `f89v2.11` | (pharma-pharma) | Stejný vzácný label, podobné listy | Oocephalus | `f89v2.11` je v ZL `@Lc` = **kontejner**, takže tvrzení je sporné |
| — | f89v1 [1,1] ↔ f102v2 [3,4] | (pharma-pharma) | „same“ label, podobný kořen | Stolfi Notes/040 | neověřeno |

**[Vlastní rychlý test](../archiv/EXPERIMENTY_do_2026-10-29.md#taz-rostlina-dvakrat-podoba-se-popisek-slovu-na-herbarove-strance):** pro všechny páry s labelem (5, 6, 7, 9, 10–17, 20–25, 27–29, 31, 32, 38) jsem hledal label jako celé slovo v textu spárované herbal stránky (ZL). **0 zásahů.** Jediný přesný zásah (opchor na f13r) patří k obrázku, který Rene páruje s f13v. Shodu label = jméno rostliny v herbal textu tedy data nepodporují. Bernd (s.19) a Koen došli ke stejnému závěru: „no convincing parallels“.

## Nejlepší zdroje

1. `data/ZL3b-n.txt` (komentáře „Same plant as“) spolu s nablatorovými opravami: https://www.voynich.ninja/archive/index.php/thread-4067-5.html
2. Stolfi, finální seznam s crop souřadnicemi BL 2014 skenů: https://www.voynich.ninja/archive/index.php/thread-4067-21.html
3. voynich.nu Q15/Q19 (Petersenova čísla a mřížky, „same plant“ vs „similarity“): https://www.voynich.nu/q19/index.html

## Ověření popisků na skenech (1. 10. 2026 v noci)

Skeny farmaceutických listů ve velikosti až 15 Mpx (`data/scans/hires/`, stahuje `scripts/plants/hires.py`; výřezy `scripts/plants/view.py`). U každého páru s popiskem „odvozeno“ jsem našla fragment podle polohy v mřížce a přečetla popisek, který u něj stojí.

![f89v2, popisky očíslované na skenu](../../images/popisky/f89v2.jpg)

| pár | stránka | výsledek |
|---|---|---|
| 8 | f89v2 #54 (1,5) | **potvrzeno**: horní řádek má 5 rostlin a 5 popisků zleva `okam`, `darcheor`, `chokaro`, `sheol`, `chokam`; pátá rostlina = `chokam` |
| 27 | f89v2 #50 (1,1) | potvrzeno: `okam` |
| 28 | f89v2 #52 (1,3) | **opraveno**: třetí rostlina (červené kořínky) má `chokaro`, ne `darcheor` (to je druhá) |
| 29 | f89v2 #56 (2,2) | potvrzeno: `dykaran` u růžového kořene |
| 21, 22 | f89r1 #25, #26 | potvrzeno: řádek `qkol`, `oldam`, `otoldy`, `ararchodaiin` u čtyř rostlin |
| 23 | f89r1 #28 (2,2) | potvrzeno: `otorain` |
| 24 | f89r1 #31 (3,2) | potvrzeno: `[s:r]ydarary` u kořene s obličeji |
| 25 | f89r2 #35 (1,3) | potvrzeno: `saloiinsheol` u velké hlízy |
| 26 | f89r2 #40 (3,1) | **doplněno**: třetí řádek má popisky `sodar`, `cheys`, `cheody`, `oporain`, `okshdchos` u pěti rostlin; první = `sodar` |
| 20 | f88v #22 (3,3) | potvrzeno: `dararda` |
| 18 | f88r #11 (3,2) | **doplněno**: třetí řádek má dvě rostliny, `otor am` a `ofaldo`; druhá = `ofaldo` |
| 19 | f88r #8 (2,3) | **doplněno s výhradou**: druhý řádek má 5 popisků a 4 rostliny; třetí rostlina má vpravo `sorory` a nad sebou `okol` |
| 30 | f89v1 #64 (1,3) | potvrzeno: `darshody` |
| 36 | f101v #188 | neurčeno (popisky nejdou jednoznačně přiřadit) |
| 1–4 | f102r1 #203, #204; f102r2 #205, #206 | potvrzeno, že u těchto rostlin žádný popisek není |

Obrazoví kandidáti z `plant_matches.md` (26): prošla jsem montáže; kromě známého páru f102r1 → f37v žádná shoda, kterou bych považovala za jistou. Nové páry z obrázků nepřidávám.

[Test s ověřenými popisky](../archiv/EXPERIMENTY_do_2026-10-29.md#taz-rostlina-dvakrat-podoba-se-popisek-slovu-na-herbarove-strance): `scripts/plants/label_test.py`, výsledky v `docs/FAKTA.md` (I4) a v `docs/archiv/log_08.md`.
