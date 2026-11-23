# Loupání obálky

Stránka je vygenerovaná z [`loupani_obalky_teorie.toml`](loupani_obalky_teorie.toml) a [`loupani_obalky_todo.toml`](loupani_obalky_todo.toml) skriptem `scripts/tools/loupani_obalky.py` (pouští ho i build webu); obrázky kreslí `scripts/figures/thread_word_figure.py` z bloků `kolo` v těch souborech. Ručně se mění jen toml.

Přehled o loupání vnější vrstvy šifry: co tvrdíme, na konkrétním slově a kole, a co budeme ověřovat. Stav k 8. 11. 2026 dopoledne. Oddíl Co děláme shrnuje jeho zadání vlastními slovy; u teorií jsou jeho slova v rámečcích doslova s časem a místem; všechno ostatní je shrnutí a výklad agentek (Opus, Fable) a je tak označené. Slova a položky v abecedě kola, prstence r1 až r4 zvenku dovnitř, r2 = řada sedmnácti, střed = osm nápisů uprostřed.

## Co děláme

*Shrnutí jeho zadání ze 7. a 8. 11., ne citát.*

Luštíme text a děláme reverse engineering postupu po krocích zpátky. Šifrový text matchujeme na místa kola a hledáme v tom vzor posledního kroku nebo dvou. K dřívějším krokům a nakonec k otevřenému textu se dostaneme až potom: dokud neodloupneme obálku, o level níž jít nejde. Písmeno, klíč a kopie řady jsou spodní vrstva a nepředpokládají se. Hledáme algoritmus posledního layeru, tedy krok nebo dva, které písař udělá s kolem před opisem a během něj. Jde o to, jak je natočený disk, kde stojí nit, z kterého prstence opisuje a jaký kus (levá část položky po nit, pravá od niti, jeden znak, celá položka). Ideálně odpovědět na co nejvíc z otázek, proč tady uřízne levou část, proč pravou a proč jen jeden znak; na všechno odpovědět nemusíme. Navržený krok (nějak otočit, někam dát nit) musí beze změny platit i o řádek níž. Není to celý algoritmus, jen poslední layer. Anomálie chceme: místo, kde šifra dělá něco divného jen tam a jinde ne, prozrazuje informaci. Ptáme se proto, proč se to stalo, tvoříme hypotézu, jak se to stane, a měříme, jestli platí i na jiných kusech textu. Vyvracet hypotézy je v pořádku, ale samo to nestačí, pokaždé musí přijít nová. Že něco nesedí, znamená hlavně, že model ještě není dost podrobný. Kolo je komplikovaná věc a kroků opisu bude určitě víc. Stránka je souhrn od Fable a Opusu: co děláme, jaké máme teorie, kde stojíme a co bude dál. U teorií a ověřování jsou malá kola, na kterých je červeně vidět operace na konkrétním slově: natočení, zobáčky, nit a co se odkud opisuje.

## Kde stojíme

*Shrnutí agentek (Opus a Fable, 8. 11. dopoledne), ne jeho slova.*

- Obálka s nití je spočítaná pro celý rukopis: každé slovo rozložené na kusy pod nití se všemi natočeními disku (I296 až I298, `data/results/2026-11-08_thread_envelope/`). S jedním otočným diskem a jednou nití na slovo drží tvar I290 jen na jednom místě (f66r ř. 5), o řádek níž ne.
- Proč levou a proč pravou: první kus slova bývá začátek položky, poslední její konec. Je to vlastnost položek kola, ne niti. Jednoznakové kusy jsou víc než polovina kusů nejjednodušších řešení, ale je to popis, ne pravidlo.
- Slepé místo bylo slovo ze dvou poloh niti, protože druhou polohu nic neváže. Rozhodl to on (10:09 a 10:10): dvě niti jsou totéž co pootočení prstence, točí se všechny čtyři disky, nebo tři.
- Se čtyřmi disky jde z jedné polohy skoro každé slovo, i jeho anomálie `ltsholy`. Slovo přitom skoro určí, kde stála nit na každém disku. Algoritmus posledního layeru je tedy v tom, jak se disky mezi slovy točí a podle čeho písař bere řez. To se teď hledá (zadání čtyři disky).
- Metoda od 10:32 (jeho slova): anomálie je vodítko, výstup testu jsou slova, která krok napíše a která ne, kde se láme a nová hypotéza. Mezery jsou nejisté a dlouhá slova bývají dvě slitá (10:38, 10:44); měří se jen na jeho stránkách (10:58).
- 9. 11. (Opus): lavice (`cth`, `ckh`, `cph`, `ct`, `ck`) je od teď jeden znak, který kolo nemá, a slova s ní jsou praskliny (na jeho osmi stránkách 157, L26). `cfh` stojí ve středu `ocfhor`. Čísla z obálky a niti do 9. 11. (L01, L05 až L09, I296 až I298, čtyři disky) počítala slova s lavicí jako napsatelná. L26 a L27 jsou přepočítané.
- 9. 11. (Opus): sloupec f66r nenastavuje zobáček na začátku řádku (L28). Natočení prstence 1 proti r3 a r4 se na f66r mění každé slovo (L29). Obojí platí pro řezy `wlr`.
- 9. 11. (Opus): ani se třemi díly stav z textu nepřečteš a sloupec nenastavuje zobáček ani tam (L30, L28). Nesený stav by se ukázal jako opakování a sdílený kus sousedních slov. Rukopis nemá nad zamíchanými slovy ani jedno. Žvatlání ř. 5 je ukázka, ne pravidlo stránky. Domov řádku, ze kterého se píše a kam se disk po výletu vrací, na f66r ani f58r není (L30).
- 13. 11. (Fable): běh dopředu na dnešních nástrojích přes pool. Rodina „písmeno staví značku svého disku na znak řady, značka řeže kus“ (dva otočné disky, 4,2 milionu postupů a jejich růst): žádný postup nepíše slova a zároveň nejde číst jedním způsobem, značky na vylosovaných úhlech dají totéž; poloha přenesená do dalšího slova ani šev z jednoho nastavení text nedrží (`data/results/2026-11-13_dial_sieve/`, `data/results/2026-11-13_dial_seam/`).
- 14. 11. (Fable): první řádek odstavce je vůči kolu nejdrobnější, ne nejcelistvější (L31); první řádky nejsou opis úseku prstence (L32); lavice jako místo, kde se mění čtvrtina nebo disk, v rodině dvou disků nevychází (L33). Zbývají dvě praskliny: první řádek odstavce bere vysoký znak z místa 9 řady (`p`/`f`) i uvnitř lavice, a úseky mezi lavicemi drží jednu čtvrtinu hůř než úseky mezi vylosovanými místy.

## Jak číst obrázky

Vlevo kolo shora. Prstence jsou oblouky jejich glyfů v natočení svého disku, disky barevně podložené (béžový stojí, ostatní se točí). Zobáček otočného disku je trojúhelník na jeho čáře začátku, čárkovaně jeho nakreslená poloha, šipka po obvodu ukazuje otočení. Nit je červená čára ze středu, světle červený klín je rozsah niti, ve kterém kusy pod ní leží. Opsané glyfy jsou barevně (u dvou slov každé svou barvou).

Vpravo pro každou polohu niti pás: prstence rozvinuté kolem niti (±13°) tak, jak stojí po otočení, položky jako obdélníky, nit svisle. Opsané glyfy barevně, glyf, přes který nit vede, v čárkovaném rámečku (i když se neopisuje). Pod pásy slovo rozložené na kusy, šipka z každého kusu na kole do slova, pod kusem prstenec, položka a řez (celá, levá část po nit, pravá část od niti, jeden znak, vnitřek).

Nastavení se čte jako s kolem v ruce: zobáček na znak, nit přes znak. Titulek a legenda říkají, na které místo řady míří zobáček každého otočného disku („zobáček na 170 q4“ = na znak 170 ve čtvrtině 4) a který glyf r1 stojí nad ním; disk, který nese řadu, se nastavuje začátkem řady (o q1) na glyf r1. U pásů má otočený prstenec ▲ a znak, na který míří zobáček jeho disku (≈ = ne na středu znaku). Nad pásem je, přes co nit vede: místo řady a glyf každého prstence pod ní. Kde zobáček nebo nit nestojí na středu znaku, je to řečeno ve zlomcích místa: „čtvrt místa k 171 q4“ (o čtvrtinu kroku od středu znaku k sousednímu), „u kraje k …“ (ještě na znaku, u jeho okraje), „mezi … a …“ (v mezeře mezi dvěma znaky). Úhel ve stupních (pootočení disku proti r1 po směru hodin) je jen drobně v závorce v legendě. Kde je natočení „auto“, zvolil ho nástroj: natočil každý disk tak, aby střed intervalu jeho kusu ležel pod nití, proto zobáček nemusí stát na středu znaku. Je to jedna z mnoha poloh, které slovo připustí, ne nalezené nastavení.

## Teorie a pozorování

| | teorie | čí | stav |
|---|---|---|---|
| L01 | Obálka s nití: databáze, ne cesta | Opus + Fable | drží |
| L02 | Cesta niti I290: `qok` z r1 `qokar` + konec r4 `oteeody` | Fable | Opus: drží místně (f66r ř. 5, první čtyři slova z jedné polohy), jako pravidlo stránky padla (I296) · Fable: padla jako pravidlo stránky (I296) |
| L03 | První hypotéza (tvar A): z vnějšího prstence levá část, z vnitřního pravá | Fable | padla |
| L04 | Žvatlání (`qokeeody qokeody`) jako malý pohyb niti | Fable | padla |
| L05 | Natočení na řádek přenesené o řádek níž (H1) | jeho metoda, zkouška Opus + Fable | padla |
| L06 | Jedno natočení na řádek, každé slovo z jedné niti (H2), `qo-` z jednoho natočení (H3) | Opus + Fable | padla |
| L07 | Módy natočení stránek (zobáček na 170 q3, v q4, u t q4, x q1; −113°, −73°, −43°, +27°) | Opus + Fable | padla |
| L08 | Proč levou, proč pravou | Opus + Fable | drží |
| L09 | Proč jen jeden znak | Opus + Fable | Opus: popis, ne pravidlo (I297) · Fable: otevřená |
| L10 | Kus zevnitř položky (vnitřek) | Opus + Fable | Opus: žolík, nit v něm padne kamkoli (I297) · Fable: otevřená, kus zevnitř je žolík (I297 ⚠) |
| L11 | Dva kusy jedné položky: vynechaný glyf pod nití (skip, krok B) a sendvič | Fable | Opus: přeskok jako statistika padl (I297), jako krok ve smyčce otevřený; sendvič nezkoušený · Fable: otevřené osy, mimo hlavní tabulky |
| L12 | Co váže druhou polohu niti k první (T153) | Fable + Opus, rozhodl on | Fable: otevřená otázka (pro něj) · Opus: přešlo do L14 (jeho 10:09:05) |
| L13 | Dva otočné disky (`1\|2\|34`, `1\|23\|4`, `12\|3\|4`) proti `12\|34` | Opus | otevřená |
| L14 | Čtyři otočné disky `1\|2\|3\|4` | jeho | navržená |
| L15 | Kusy po niti zvenku dovnitř, z každého disku nejvýš jeden (kandidát na krok A) | Opus | navržená |
| L16 | Krok jako pravidlo volby podle stavu kola | jeho | navržená |
| L17 | Mezera jako otisk pootočení disku | Fable | padla |
| L18 | Praskliny: přilepený glyf + obyčejný tvar slova (`ltsholy`) | jeho (výklady) + Fable (kostra) | navržená |
| L19 | Slova, která nejdou ani se čtyřmi disky | Opus | otevřená |
| L20 | Dělení slov a přepis | jeho | drží |
| L21 | „Nenapsatelná“ slova f66r | Fable | padla |
| L22 | `p`/`f` na začátku odstavce jako polovina kola | Fable (z jeho první teorie) | navržená |
| L23 | Sloupec f66r proti přilepenému glyfu | Fable | padla |
| L24 | Starší pokusy o vnější vrstvu (7. 11.) a kolo v registru | Opus + Fable | Opus: pokusy padly (I291, I292, I294; I295 ⚠); kresba v registru drží jako fakt (I293 ⚠) |
| L25 | O řádek níž se opisují doplňky položek řádku nad ním | Opus | padla |
| L26 | Vynucené řezy: dvojice písmen, které kolo nemá | Fable (nápad výpisu) + Opus (výpočet) | drží |
| L27 | Vynucené první písmeno na začátku řádku a odstavce | jeho (výklad) + Fable (míra) + Opus (výpočet) | drží |
| L28 | Sloupec f66r jako nastavení zobáčku na začátku řádku | Opus + Fable | padla |
| L29 | Natočení prstence 1 proti r3 a r4 se mění každé slovo | Opus + Fable | drží |
| L30 | Se třemi díly jde stav číst z textu | Opus + Fable | padla |
| L31 | Zobáčky ze začátku ukazují na celá slova, drobení přijde až po pár krocích | jeho (nápad) + Fable (míra) | padla |
| L32 | První řádek odstavce jde po úseku prstence a říká, kde na kole jsme | Fable | padla |
| L33 | Lavice je příznak: další kvadrant, nastavení, nebo jiný disk než normálně | jeho (výklad) + Fable (míra) | Fable: v rodině dvou otočných disků slabě padla ve všech třech významech (bez zasazeného textu); úseky mezi lavicemi otevřená anomálie |
| L34 | Spoje leží na kole na jednom paprsku | agentka kola | padla |
| L35 | Kusy slova na úhlech: nit, řez nad znakem řady, znak řady + kus | agentka kola | padla |
| L36 | Kusy po položkách: chůze po prstenci a položka pod položkou | agentka kola | padla |
| L37 | Počet místo úhlu: něco písaři říká, kolik znaků z položky vezme | jeho (nápad) + agentka kola (míra) | otevřená |
| L38 | Úvodní `q`, `ch`/`sh` a koncové `dy` jsou značky mimo kus kola | agentka kola | drží |
| L39 | Začátek a konec slova z položek vedle sebe nebo pod sebou | agentka kola | padla |
| L40 | `l` uprostřed slova je šev bez mezery, `y` vpředu stojí na místě předpony | agentka kola | navržená |

### L01 · Obálka s nití: databáze, ne cesta

**Čí:** Opus + Fable · **stav:** drží

**Tvrdí:** Každé slovo rukopisu jde rozložit na kusy pod nití (celá položka, levá část po nit, pravá od niti; ve variantě `wlri` i kus zevnitř položky) se všemi natočeními disku a z toho se berou odpovědi, ne z jedné vybrané cesty.

**Stojí na:** `I296`, `I297`, `I298`, `data/results/2026-11-08_thread_envelope/README.md`, `scripts/box/wheel/thread.py`

> !! (RemoteFox, 8. 11. 02:22:06, chat controllera, přepis fdd0c927 (podle smer.md)) „reverzni constrain solver nad vsema slovama … kdyz pocitas s tim ze je tam nejaky kolo a lita v tom nit“

**Výklad (Fable):** Rukopis 207 stránek odstavců, 35 048 slov, 8 342 typů; z jedné niti při nejlepším natočení řádku 23 420 slov (0,668, `wlr`), 25 957 (`wlri`). Stav: drží jako databáze.

### L02 · Cesta niti I290: `qok` z r1 `qokar` + konec r4 `oteeody`

**Čí:** Fable · **stav:** Opus: drží místně (f66r ř. 5, první čtyři slova z jedné polohy), jako pravidlo stránky padla (I296) · Fable: padla jako pravidlo stránky (I296)

**Tvrdí:** Na f66r ř. 5 při natočení −30° (zobáček na 170 q4) jdou první čtyři slova z jedné polohy niti na `d` q4: `qok` je levá část r1 `qokar`, zbytek pravá část r4 `oteeody`, `qokar` celá položka.

**Stojí na:** `I290`, `I296`, `data/results/2026-11-07_thread_path/`, `data/results/2026-11-08_thread_envelope/README.md`, `I335`, `data/results/2026-11-15_settings/README.md`

**Výklad (Opus):** Společná nit prvních čtyř slov je 226,1–227,2°. Další slovo `sheky` (celá r4) chce jinou polohu.

**Výklad (Fable):** Měření 15. 11. (I335, solver bez programu, kolo `12|3|4`): tvar ř. 5, začátek jedné položky před značkou a konec jiné za značkou, mají na jeho čtyřech stránkách i další slova s málo způsoby (`shckheody`, `qoteeod`, `qokeol`, `qokchey`, `qotcho`, `chokeey`, `cheeky`, `pchof`, `sharam`, `ofaram`, `odalaly`, `shekaly`); polohu kola čtou právě taková slova. Ostatní slova s málo způsoby drží většinou jen volný kus o jednom znaku.

![I290: qokeeody = qok (r1 qokar, levá část) + eeody (r4 oteeody, pravá část), nit na d q4, zobáček r3 a r4 na 170 q4 (−30°).](../images/loupani/qokeeody_7b6c950dc8.png)

*I290: qokeeody = qok (r1 qokar, levá část) + eeody (r4 oteeody, pravá část), nit na d q4, zobáček r3 a r4 na 170 q4 (−30°).*

### L03 · První hypotéza (tvar A): z vnějšího prstence levá část, z vnitřního pravá

**Čí:** Fable · **stav:** padla

**Tvrdí:** Nit protne naráz r1 a r3/r4, z vnějšího se opíše levá část, z vnitřního pravá; jako pravidlo stránky padla, zůstává jako zrcadlo rodin, které je vlastností položek: `qo-` = levá r1 + pravá r3/r4, `ch-` = levá r3 + pravá r1.

**Stojí na:** `I296`, `I297`, `docs/teorie/teorie.toml (nit_prvni_hypoteza)`

**Výklad (Fable):** f66r: r1 levý 58 / pravý 51, r3 levý 52 / pravý 29; plant 219 z 240. Jen jako r1 levý + r3/r4 pravý jde 53 typů (rodina `qo-`, `q` je jen na r1), jen obráceně (r3 levý + r1 pravý) 54 typů (rodina `ch-`).

**Výklad (Opus):** Zrcadlo rodin drží jako vlastnost položek (I297). Při módu −43° (zobáček u t q4) dělá zrcadlo `chol` = `ch` (r3 `chedaiin`, levá) + `ol` (r1 `ofol`, pravá).

![Zrcadlo k I290: chedy = che (r3 chedaiin, levá část) + dy (r1 dshdy, pravá část); začátek z vnitřního prstence, konec z vnějšího. Natočení auto.](../images/loupani/chedy_70606d809c.png)

*Zrcadlo k I290: chedy = che (r3 chedaiin, levá část) + dy (r1 dshdy, pravá část); začátek z vnitřního prstence, konec z vnějšího. Natočení auto.*

![chol se zobáčkem na t q4 (−41,6°, Opus K5): ch (r3 chedaiin, levá) + ol (r1 ofol, pravá).](../images/loupani/chol_85bcf7dbbf.png)

*chol se zobáčkem na t q4 (−41,6°, Opus K5): ch (r3 chedaiin, levá) + ol (r1 ofol, pravá).*

### L04 · Žvatlání (`qokeeody qokeody`) jako malý pohyb niti

**Čí:** Fable · **stav:** padla

**Tvrdí:** Sousední skoro stejná slova nevznikají pohybem niti: `qokeeody` a `qokeody` jdou z téže niti `d` q4 a liší se jen délkou pravé části `oteeody`.

**Stojí na:** `I296`, `data/results/2026-11-08_thread_envelope/thread_tables_nulls_run.txt`

> !! (RemoteFox, 7. 11. 21:47:18, podle dumpu Fable) „jak to že ti jednou vyjde qokeeody a pak qokeody. co uřízne to e.“

**Výklad (Fable):** f66r 10 dvojic nic; zdvojená sousední slova sdílejí nit 0,777 proti 0,805 u týchž dvojic z jiných řádků. Rozdíl je v délce pravého řezu, ne v pohybu niti.

**Výklad (Opus):** Ke kresbě K8: u `qokeeody` se glyf `e` pod nití na r4 opíše, u `qokeody` zůstane nahoře. Otázka pro pravidlo volby (L16): co na kole to rozhodlo?

![Žvatlání na jedné niti: qokeeody (červeně) a qokeody (modře) berou tytéž položky, liší se jen tím, jestli se opíše e pod nití na r4 (čárkovaný rámeček).](../images/loupani/qokeeody_qokeody_588439b7f8.png)

*Žvatlání na jedné niti: qokeeody (červeně) a qokeody (modře) berou tytéž položky, liší se jen tím, jestli se opíše e pod nití na r4 (čárkovaný rámeček).*

### L05 · Natočení na řádek přenesené o řádek níž (H1)

**Čí:** jeho metoda, zkouška Opus + Fable · **stav:** padla

**Tvrdí:** Natočení nejlepší pro jeden řádek není nejlepší ani o řádek níž: −30° z ř. 5 je na ř. 6 až 84. z 360.

**Stojí na:** `I296`, `data/results/2026-11-08_thread_envelope/thread_tables_window_run.txt`

**Výklad (Opus):** Přenos f66r 4 z 31 proti 6,58, f58r 13 ze 40 proti 13,25, rukopis 1 390 z 3 923 proti 1 360,7. −30° s nulou slov rozdaných mezi řádky nic.

**Výklad (Fable):** Okno −30° a +84° jako stopa po stránce padlo: f66r −30° 2 z 32 řádků proti 2,87, +84° 4 proti 4,23; f58r −30° 2 ze 41 proti 2,69, +84° 5 proti 3,64. Míra poloh je ostrá (šířky remíz 1–20° f66r, medián 3°), slepota na dvě polohy je volnost plantu, ne rozlišení (`~/.cache/fable_kola/i290_turn_expectation.py`).

### L06 · Jedno natočení na řádek, každé slovo z jedné niti (H2), `qo-` z jednoho natočení (H3)

**Čí:** Opus + Fable · **stav:** padla

**Tvrdí:** Řádek se jako celek z jedné niti nepíše; malý převis slov z jedné niti dělají podobná slova v řádku, která sdílejí kusy.

**Stojí na:** `I296`, `data/results/2026-11-08_thread_envelope/thread_tables_nulls_run.txt`

**Výklad (Opus):** Převis +150 až +190 slov (0,4 až 0,5 bodu, 5 sd) nesou podobná slova v řádku, je to stavba řádku.

**Výklad (Fable):** H2: 23 420 proti rozdaným slovům 23 269,9 (sd 28,7) a pootočeným obloukům 23 228 (sd 32,8). Plant se dvěma polohami na řádek najde pravou polohu na 5 z 32 řádků: nástroj je na druhou polohu slepý. H3: `qo-` z jednoho natočení nejvýš 14 ze 44 na f66r, 28 % rukopisu, 12 typů nikdy.

### L07 · Módy natočení stránek (zobáček na 170 q3, v q4, u t q4, x q1; −113°, −73°, −43°, +27°)

**Čí:** Opus + Fable · **stav:** padla

**Tvrdí:** Natočení, ke kterým se stránky stahují, nejsou nastavení stránky, ale shody kusů častých slov.

**Stojí na:** `I298`, `data/results/2026-11-08_thread_envelope/thread_tables_nulls_run.txt`

**Výklad (Fable):** 51 stránek má modus v okně −115 až −111° proti 20,6 (max 48) u nuly po typech; dělají ho `shedy`/`shey` = r4 `sheky` levá + r1 `dshdy` pravá a `qokain` = r1 `qokar` levá + r4 `aiin`. Slova bez natočení (`chedy`, `ol`, `daiin`) módy nedělají.

**Výklad (Opus):** Slabé, na hraně náhody (51 z 207 stránek proti maximu nul 48; I298 ⚠).

![Mód se zobáčkem na 170 q3 (−113°): shedy = she (r4 sheky, levá) + dy (r1 dshdy, pravá).](../images/loupani/shedy_8fd7029219.png)

*Mód se zobáčkem na 170 q3 (−113°): shedy = she (r4 sheky, levá) + dy (r1 dshdy, pravá).*

### L08 · Proč levou, proč pravou

**Čí:** Opus + Fable · **stav:** drží

**Tvrdí:** První kus slova bývá levá část položky, poslední pravá; je to vlastnost položek (položky kola vypadají jako slova), ne niti.

**Stojí na:** `I297`

**Výklad (Opus):** f66r 120 ze 170 a 104 ze 149. Prstenec, místo niti, předchozí slovo ani začátek řádku řez nepředpovídají (I297 ⚠). Drží jako vlastnost položek. 8. 11. odpoledne: tentýž vzorec vychází pod chamtivým rozkladem zleva, zprava i pod nejméně kusy (první kus levý 0,65 až 0,74, poslední pravý 0,70 až 0,80 na f66r a f58r; `~/.cache/kolo_pouziti_save/step_rules_greedy_run.txt`), takže pochází z položek, ne z pravidla rozkladu.

### L09 · Proč jen jeden znak

**Čí:** Opus + Fable · **stav:** Opus: popis, ne pravidlo (I297) · Fable: otevřená

**Tvrdí:** Jednoznakové kusy jsou víc než polovina kusů nejjednodušších řešení, nejčastěji znak řady, na který nit míří.

**Stojí na:** `I297`, `data/results/2026-11-08_thread_envelope/addendum_f66r_manuscript_single_run.txt`

**Výklad (Opus):** f66r 449 z 806, f58r 564 z 1 037 (`e`, `d` uprostřed slova). Řešič šetří polohy niti, proto je to popis, ne pravidlo. Strukturní odpověď bez pravidla rozkladu je L26: jeden znak tam, kde kolo dvojici sousedních písmen nemá.

**Výklad (Fable):** Jednotlivé znaky jako kusy jsou většinou znak řady pod nití (prstenec 2).

![Jeden znak z řady pod nití (Opus K6): axor = a (r1) + x (řada, nit míří na x q3) + or (r3 tchor, pravá).](../images/loupani/axor_f659d30428.png)

*Jeden znak z řady pod nití (Opus K6): axor = a (r1) + x (řada, nit míří na x q3) + or (r3 tchor, pravá).*

### L10 · Kus zevnitř položky (vnitřek)

**Čí:** Opus + Fable · **stav:** Opus: žolík, nit v něm padne kamkoli (I297) · Fable: otevřená, kus zevnitř je žolík (I297 ⚠)

**Tvrdí:** Kus z prostředku položky nic nevysvětlí: nit v něm leží uvnitř tak často, jak se čeká náhodou.

**Stojí na:** `I297`, `data/results/2026-11-08_thread_envelope/addendum_f66r_manuscript_inner_run.txt`

**Výklad (Fable):** Na f66r 109 kusů zevnitř (62 dvouglyfové); uvnitř položky jich leží 7 proti 5,6 čekaným (f58r 3 proti 5,6). `inner` je jen horní mez.

![shekeefy se zobáčkem na 171 q3 u kraje k 170 q3 (−110°, wlri, výpis extrakce f66r ř. 21): kee vyříznuté zevnitř r1 okees, dvě polohy niti (e q2, f/p q1).](../images/loupani/shekeefy_a79838201e.png)

*shekeefy se zobáčkem na 171 q3 u kraje k 170 q3 (−110°, wlri, výpis extrakce f66r ř. 21): kee vyříznuté zevnitř r1 okees, dvě polohy niti (e q2, f/p q1).*

### L11 · Dva kusy jedné položky: vynechaný glyf pod nití (skip, krok B) a sendvič

**Čí:** Fable · **stav:** Opus: přeskok jako statistika padl (I297), jako krok ve smyčce otevřený; sendvič nezkoušený · Fable: otevřené osy, mimo hlavní tabulky

**Tvrdí:** Písař může opsat obě části jedné položky kolem niti a glyf pod nití vynechat (`oteedy` = `oteeody` bez `o`), nebo mezi ně vložit kus jiné položky (`okedy` = `oke` | `d` | `y` kolem `okey`).

**Stojí na:** `I297`, `data/results/2026-11-08_thread_envelope/thread_tables_nulls_run.txt`

**Výklad (Fable):** f66r `wlr`: 14 dvojic skip (vždy právě jeden glyf, 6 odzdvojí `ee`/`ii`), 17 sendvičů, 5 obrácených. Typů jen s osou skip 57 proti 70,8 (náhodné místo). Celý rukopis `wlr+skip` 23 911 (0,682), `wlr+sandwich` 23 932 proti `wlr` 23 420. Jen s osou skip jdou z jedné niti `adairy`, `alkain`, `cheoal`.

**Výklad (Opus):** Příklad controllera `qokedy`: pod `12|34` tvarem I290 nejde, protože žádná položka nekončí `-edy`; krok B controllera z `oteeody` vynechá `o`. Pod čtyřmi disky `qokedy` B nepotřebuje (L14).

![Vynechaný glyf pod nití: cheoal = che (r3 chedaiin) + o + al z r1 okal, k pod nití se neopíše. Natočení auto.](../images/loupani/cheoal_a5620c7bdb.png)

*Vynechaný glyf pod nití: cheoal = che (r3 chedaiin) + o + al z r1 okal, k pod nití se neopíše. Natočení auto.*

![qokedy se zobáčkem na 170 q4 (−30°; jedna nit a jeden otočný disk): tvar I290 ho z jedné niti nenapíše, řešič potřebuje dvě polohy niti.](../images/loupani/qokedy_1c1bd4c247.png)

*qokedy se zobáčkem na 170 q4 (−30°; jedna nit a jeden otočný disk): tvar I290 ho z jedné niti nenapíše, řešič potřebuje dvě polohy niti.*

### L12 · Co váže druhou polohu niti k první (T153)

**Čí:** Fable + Opus, rozhodl on · **stav:** Fable: otevřená otázka (pro něj) · Opus: přešlo do L14 (jeho 10:09:05)

**Tvrdí:** Slovo o dvou polohách niti nástroj nepřečte, dokud druhou polohu neváže na první pravidlo; podle něj jsou dvě niti totéž co pootočení prstence.

**Stojí na:** `I296`, `TODO.md (T153)`

> !! (RemoteFox, 8. 11. 10:09:05, chat controllera, přepis fdd0c927) „mno hele, a oprav me jestli to chapu spatne; pokud potrebujes dve niti, nebo ctyri niti, tak je to ekvivalent toho natocit prstence“

> !! (RemoteFox, 8. 11. mezi 10:10:31 a 10:10:51, chat controllera, přepis fdd0c927) „no, tak holt budeme muset predpokladat ze se toci vsechny 4. nebo tri.“

### L13 · Dva otočné disky (`1|2|34`, `1|23|4`, `12|3|4`) proti `12|34`

**Čí:** Opus · **stav:** otevřená

**Tvrdí:** Druhý otočný disk přidá slova z jedné niti tak, jak se od volnosti čeká; jestli se točí jeden disk, nebo dva, test nerozlišil.

**Stojí na:** `I296 (meze)`, `data/results/2026-11-08_thread_envelope/addendum_f66r_manuscript_twodisc_run.txt`

### L14 · Čtyři otočné disky `1|2|3|4`

**Čí:** jeho · **stav:** navržená

**Tvrdí:** Točí se každý prstenec zvlášť (nebo tři disky); pak jde z jedné polohy niti skoro každé slovo a slovo skoro určí polohu na každém disku.

**Stojí na:** `voynich-provoz/predavky/zadani_ctyri_disky_2026-11-08.md`, `~/.cache/kolo_pouziti_save/four_discs_examples_run.txt`, `~/.cache/fable_kola/ring_multiplicity_run.txt`

> !! (RemoteFox, 8. 11. 10:09:05, chat controllera, přepis fdd0c927) „mno hele, a oprav me jestli to chapu spatne; pokud potrebujes dve niti, nebo ctyri niti, tak je to ekvivalent toho natocit prstence“

**Výklad (Opus):** Sonda: z jedné polohy jde f66r 279 z 282 slov a f58r 363 z 367 (horní mez). Slovo připustí v mediánu 0,2 % prostoru poloh. Volnost je v počtu skladeb, hlavně po písmenech. `qokedy` jde pod `1|2|3|4` bez kroku B z jedné polohy: `qok` (r1 `qokar`) + `e` (řada) + `dy` (střed `arkaldy`).

**Výklad (Fable):** Horní mez: v rozkladech s nejméně polohami (`12|34`) má dva kusy z jednoho prstence nejvýš 118 z 287 slov f66r (střed jako vlastní díl) / 136 (střed s r4), f58r 141 / 161 z 373; taková slova by ani se čtyřmi disky nešla z jedné polohy. Po rozlepení slov (L20) čísla klesnou.

![qokedy pod čtyřmi disky z jedné polohy (Opus K7): qok (r1 qokar) + e (řada) + dy (střed arkaldy). Natočení auto.](../images/loupani/qokedy_a5be9798c4.png)

*qokedy pod čtyřmi disky z jedné polohy (Opus K7): qok (r1 qokar) + e (řada) + dy (střed arkaldy). Natočení auto.*

![lsheody pod čtyřmi disky (Fable A10): l (r1 dal, pravá) + sh (r3) + eody (r4 oteeody, pravá); pod 12|34 z jedné polohy nejde. Natočení auto.](../images/loupani/lsheody_d0c8b96598.png)

*lsheody pod čtyřmi disky (Fable A10): l (r1 dal, pravá) + sh (r3) + eody (r4 oteeody, pravá); pod 12|34 z jedné polohy nejde. Natočení auto.*

### L15 · Kusy po niti zvenku dovnitř, z každého disku nejvýš jeden (kandidát na krok A)

**Čí:** Opus · **stav:** navržená

**Tvrdí:** Slovo se píše kusy, které nit potká od vnějšího prstence k vnitřnímu, z každého disku nejvýš jeden.

**Stojí na:** `voynich-provoz/predavky/loupani_dump_opus.md (teorie 14, K3)`

**Výklad (Opus):** Z příkladů Fable (11:11): `ykshedy`, `ltsholy`, `lsheody` a I290 tak vypadají, `tosheo` začíná řadou, `lpchees` jde zevnitř ven. Pod `12|34` pořadí prstenců nic nepreferovalo (Fable 02:32).

![ykshedy zvenku dovnitř, skladba Fable: y (r1 dshdy) + k (řada) + she (r3 shes) + dy (r4 oteeody). Natočení auto.](../images/loupani/ykshedy_0d554319f9.png)

*ykshedy zvenku dovnitř, skladba Fable: y (r1 dshdy) + k (řada) + she (r3 shes) + dy (r4 oteeody). Natočení auto.*

![ykshedy, skladba Opus (K3): y (střed oparairdly) + k (řada) + she (r3 shes) + dy (r1 dshdy); nit přes k q1 řady, začátek řady na r1 mezi y (yty) a s, zobáček r3 na 172 q4, r4 u o q3 (nit 127°, δ r2 +146,4°, r3 +136,2°, r4 −26,9°).](../images/loupani/ykshedy_d0a04c3860.png)

*ykshedy, skladba Opus (K3): y (střed oparairdly) + k (řada) + she (r3 shes) + dy (r1 dshdy); nit přes k q1 řady, začátek řady na r1 mezi y (yty) a s, zobáček r3 na 172 q4, r4 u o q3 (nit 127°, δ r2 +146,4°, r3 +136,2°, r4 −26,9°).*

### L16 · Krok jako pravidlo volby podle stavu kola

**Čí:** jeho · **stav:** navržená

**Tvrdí:** Který řez nebo krok písař vezme, určí stav kola (co leží u zobáčku, pod nití na jiném prstenci), ne řešič slovo od slova.

**Stojí na:** `voynich-provoz/predavky/zadani_ctyri_disky_2026-11-08.md`

> !! (RemoteFox, 8. 11. 10:42:51, chat controllera, přepis fdd0c927) „no, ale resic to nemuze random stridat ze. jasny, chapu. hah. protoze loupeme jen vnejsi obal. realne to nefunguje protoze musis zformovat hypotezu i o podvrstve; ze treba pokud je tady v tomhle kruhu u zobacku neco, tak beres jednotlivy znaky. pokud ne, tak opisujes pravou cast. pokud jo, tak vynechas znak“

**Výklad (Opus):** Stav kola je vnější vrstva (výklad controllera), volba podle písmene otevřeného textu by byla spodní. V zadání čtyř disků se u každého slova zapíše, co leží pod nití na všech prstencích a kam míří zobáček. Obrázek: L04 (glyf `e` pod nití se u jednoho slova opíše, u druhého ne).

### L17 · Mezera jako otisk pootočení disku

**Čí:** Fable · **stav:** padla

**Tvrdí:** Kusy bez mezery vznikly při jedné poloze niti; mezera znamená, že se disk pootočil.

**Stojí na:** `~/.cache/fable_kola/space_turn.py`, `~/.cache/fable_kola/space_turn_run.txt`, `~/.cache/fable_kola/space_turn_strict_run.txt`, `A17`, `A38`

> !! (RemoteFox, 8. 11. 10:51:11, chat Fable, přepis 55f65e9a) „hele, zadny zvyky nejsou. je to sifra.“

**Výklad (Fable):** Padla, nic nad nulou (11:23). Přísný běh (první kus jen krátká slova z A17, 84 slitých řetězců, 252 dvojic přes mezeru, jeho osm stránek): z jedné polohy pod `12|34` slité 0,619, přes mezeru 0,536, rozdané 0,591; sdílené natočení disku slité 0,893 proti nule 0,893; pod `1|2|3|4` je míra tupá (1,000 / 0,944 / 0,996), jak bylo předpovězeno. Plant nejel: výsledek rovný nule ho nepotřebuje.

**Výklad (Opus):** Silný tvar (každá mezera je tah) shazuje přímo f66r ř. 5: čtyři slova s mezerami stojí na jedné poloze niti. Pod `1|2|3|4` by hypotézu zachránil jen disk, který ta slova nepoužijí, a to vyvrátit nejde. Slabý tvar „slité kusy jsou vždy jedna poloha“ padl: 0,62 proti stropu 1,0 a nule 0,59 (znění Fable 11:28). Plant tu netřeba, řetězec z jedné polohy dá z definice 1,0, takže síla je známá: při 84 řetězcích je chyba asi 0,05 a podíl řetězců opravdu z jedné polohy by byl vidět zhruba od 0,3. Podoba „občas“ s podílem pod 0,3 vyloučená není a pod `1|2|3|4` ji tahle míra nerozliší (sousedé přes mezeru 0,94).

![Protipříklad: čtyři slova f66r ř. 5 s mezerami na jedné niti d q4 se zobáčkem na 170 q4 (−30°), mezi nimi žádné otočení.](../images/loupani/qokeeody_qokeody_qokeody_qokar_daae0ced17.png)

*Protipříklad: čtyři slova f66r ř. 5 s mezerami na jedné niti d q4 se zobáčkem na 170 q4 (−30°), mezi nimi žádné otočení.*

### L18 · Praskliny: přilepený glyf + obyčejný tvar slova (`ltsholy`)

**Čí:** jeho (výklady) + Fable (kostra) · **stav:** navržená

**Tvrdí:** Anomálie f66r (`ltsholy`, `lpchees`, `ykshedy`, `lsheody`, `tosheo`) mají jednu kostru: glyf navíc (`l`, `y`, `t`, znaky řady) + obyčejný tvar slova; zbytek je doložené slovo knihy jen u dvou z pěti (`sheody` 45×, `kshedy` 5×; `tsholy`, `pchees`, `osheo` 0×); pod `12|34` nejdou z jedné niti při žádném natočení, pod `1|2|3|4` ano.

**Stojí na:** `data/results/2026-11-08_thread_envelope/thread_extract_f66r_run.txt`, `~/.cache/kolo_pouziti_save/four_discs_examples_run.txt`, `I340`, `data/results/2026-11-18_setting_reader/README.md`

> !! (RemoteFox, 8. 11. 10:15:47, chat Fable, přepis 55f65e9a) „anomalie nejsou spatny, anomalie jsou .. praskliny v sifre pres kterou se da lamat.“

> !! (RemoteFox, 8. 11. 10:28:32, chat Fable, přepis 55f65e9a) „voynichstina insertuje _nekdy_ na zacatky radku a odstavcu pismena navic. moje teorie uplne od zacatku od doby co jsem tohle zacal videt statistikou byla ze je to nastaveni sifrovaci pomucky. … mozna to dela i uprostred vety tak ze proste ke slovu prilepi pismeno.“

> !! (RemoteFox, 8. 11. 10:28:32, chat Fable, přepis 55f65e9a) „alternativni teorie; voynichstina tady _konecne_ dela neco co clovek ceka od sifry; randomizuje vystup tak ze chvilinku nevypada jako jazyk“

> !! (RemoteFox, 8. 11. 10:28:32, chat Fable, přepis 55f65e9a) „alternativni teorie; … mozna voynichstina mixuje to ze obcas udelas nejaky algoritmus ve stylu "najdi pismeno na 2 pri nejaky rotaci disku, najdi protipismeno na 4. udelej nejakou operaci na 4. pokud jsi na nejakym specifickym znaku / glyphu, tak neopisuj slovo z prstence, misto toho se stane ze opises jen znak.“

> !! (RemoteFox, 8. 11. 10:32:27, chat controllera, přepis fdd0c927) „ale kdyz proste vidis v textu ltsholy, tak je to krasny, je to prasklina v sifre, anomalie.“

**Výklad (Fable):** Po odloupnutí prvního glyfu zbyde obyčejný tvar slova (`l`+`tsholy`, `l`+`pchees`, `y`+`kshedy`, `l`+`sheody`, `t`+`osheo`); doložené slovo knihy je zbytek jen u dvou z pěti (celý rukopis, 35 048 tokenů: `sheody` 45×, `kshedy` 5×; `tsholy`, `pchees`, `osheo` 0×, tvarově blízko `tshol` 6×, `tsho` 5×, `sholy` 3×, `pcheos` 3×, `oshey` 5×; celá slova `ltsholy` 1×, `lpchees` 1×, `tosheo` 2×, `ykshedy` 2×, `lsheody` 3×). Na f66r.75 je ve sloupci `l` a v řádku `l`+`pchees` a `l`+`tsholy`. Samostatná jednoglyfová slova f66r jsou `sh`, `y`, `l`, tytéž glyfy jako přilepené. Z jeho tří výkladů sedí nejlíp první (nastavení), druhý odporuje (shluky `lt-`, `lp-`, `yk-` kniha má), třetí je v obálce neodlišitelný; první a třetí rozliší směr závislosti (poloha následujících, nebo předchozího slova). `ltsholy` je hapax, `lt-` začíná v ZL 33 slov. Měření 18. 11. (I340) k prvnímu výkladu ve tvaru pootočení: první znak řádku jako skryté pootočení celé tabulky čtenáře písmen (14 značek, osm stránek, latina, kontrola prošla) řádky třídí, ale 17 rozdaných pořadí řádků tabulky dá totéž (pootočení nad nimi −0,009 bitu na symbol); otočené kolo v tomhle tvaru ne, společné pootočení mají `d`, `q`, `s`, `o`, `y`, jiné hlavně začátky odstavců.

**Výklad (Opus):** Pod `1|2|3|4` jde všech pět z jedné polohy. Pod `12|34` potřebuje `ltsholy` tři polohy niti. Fable a Opus mají pro `ltsholy` pod čtyřmi disky každá jinou skladbu (obě jdou).

![ltsholy pod 12|34 se zobáčkem mezi r q4 a v q4 (−76°, natočení řádku ve výpisu extrakce f66r): pět kusů na tři polohy niti.](../images/loupani/ltsholy_44e44c7b64.png)

*ltsholy pod 12|34 se zobáčkem mezi r q4 a v q4 (−76°, natočení řádku ve výpisu extrakce f66r): pět kusů na tři polohy niti.*

![ltsholy pod čtyřmi disky, skladba Fable (A12): l (r1 dal) + t (řada) + sh (r3) + o (r4) + ly (střed otardaly), jedna poloha niti. Natočení auto.](../images/loupani/ltsholy_707df6f16b.png)

*ltsholy pod čtyřmi disky, skladba Fable (A12): l (r1 dal) + t (řada) + sh (r3) + o (r4) + ly (střed otardaly), jedna poloha niti. Natočení auto.*

![ltsholy pod čtyřmi disky, skladba Opus (K4): l (střed olkeedal) + t (řada) + sh (r3 shes) + o (střed okear) + ly (r1 saly); nit přes t q1 řady, začátek řady na r1 h (shkeal), zobáček r3 na r q1, r4 u t q2 (nit 316,2°, δ −47,5° / −32,0° / +100,0°).](../images/loupani/ltsholy_a27ef18ebc.png)

*ltsholy pod čtyřmi disky, skladba Opus (K4): l (střed olkeedal) + t (řada) + sh (r3 shes) + o (střed okear) + ly (r1 saly); nit přes t q1 řady, začátek řady na r1 h (shkeal), zobáček r3 na r q1, r4 u t q2 (nit 316,2°, δ −47,5° / −32,0° / +100,0°).*

### L19 · Slova, která nejdou ani se čtyřmi disky

**Čí:** Opus · **stav:** otevřená

**Tvrdí:** Několik slov chce i pod `1|2|3|4` dvě polohy na jednom disku: f66r `sholfosdaiin`, `shekeefy`, `chckhedy`; f58r `ytaipom`, `yshealkair`, `ykechod`, `toleeshal`.

**Stojí na:** `~/.cache/kolo_pouziti_save/four_discs_probe_f66r_run.txt`

**Výklad (Opus):** Otevřené anomálie pro další krok. `sholfosdaiin` chce na r3 i ve středu dvě různé polohy. Od 9. 11. (lavice jako znak) je `chckhedy` nenapsatelné už proto, že kolo lavici `ckh` nemá.

**Výklad (Fable):** Pod `1|2|3|4` jde pět ze šesti anomálií f66r z jedné polohy, `dolarshydor` ne; ten on čte jako tři slova (L20).

![sholfosdaiin se zobáčkem mezi d q3 a r q3 (−160°, Opus K9, výpis extrakce f66r ř. 14): dvě polohy niti, r3 a střed potřebují každý dvě různé polohy.](../images/loupani/sholfosdaiin_07ee4c3b0e.png)

*sholfosdaiin se zobáčkem mezi d q3 a r q3 (−160°, Opus K9, výpis extrakce f66r ř. 14): dvě polohy niti, r3 a střed potřebují každý dvě různé polohy.*

### L20 · Dělení slov a přepis

**Čí:** jeho · **stav:** drží

**Tvrdí:** Mezery ve voynichštině jsou nejisté a dlouhá slova bývají dvě slitá; obálka bere slova s alternativním dělením a praskliny se hledají jen na jeho přečtených stránkách.

**Stojí na:** `A14`, `A17`, `A44`, `A47`, `scripts/archive/analysis/found_spaces.py`

> !! (RemoteFox, 8. 11. 10:38:13, chat Fable, přepis 55f65e9a) „je to dost mozna dolar,<sh>y,do{r|s} ty mezery jsou ve voynichu dost .. ambigious“

> !! (RemoteFox, 8. 11. 10:44:41, chat Fable, přepis 55f65e9a) „voynichstina se da cela slejt dohromady, a nejaky relativne primitivni model umi obnovit mezery mezi slovy se skoro 100% uspesnosti. … skoro kazdy dlouhy slovo jsou dve slova slity dohromady“

> !! (RemoteFox, 8. 11. 10:56:05, chat Fable, přepis 55f65e9a) „ty moje prepisy vznikly tak ze jsem rucne prosel kazdy znak a kazdy slovo a kontroloval chyby v eva. a v eva je chyb jak nasrano, jakoze tak 20 oprav typicky na stranku“

> !! (RemoteFox, 8. 11. 10:58:59, chat Fable, přepis 55f65e9a) „my nepotrebujeme cely text, tech par stranek staci“

**Výklad (Fable):** Záznam repa (A47, `found_spaces.py`): hranici uvnitř dlouhého hapaxu najde v 99,9 % (823 z 824), jistou mezeru písaře obnoví v 86 %. Oba starší skripty čtou starý EVA, do nového kódu jen nápad. Část slov s pěti a víc kusy jsou dvě slova.

### L21 · „Nenapsatelná“ slova f66r

**Čí:** Fable · **stav:** padla

**Tvrdí:** Sedm „nenapsatelných“ slov f66r (`sh`, `y`, `l`, `sholfosdaiin`, `dolarshydor`, `shekeefy`, `ltsholy`) byl artefakt limitu 2–4 kusy na slovo v pomocném skriptu, ne vlastnost kola.

**Stojí na:** `data/results/2026-11-08_thread_envelope/thread_extract_f66r_run.txt`

**Výklad (Fable):** Jednoglyfová slova stojí na kole celá (`sh` r3, `y` r3 i r4, `l` r2); dlouhá potřebují 5 až 8 kusů (`sholfosdaiin` 6, `dolarshydor` 8, `shekeefy` 5, `ltsholy` 5). Dlouhé typy jsou kandidáti na slitá slova (L20).

### L22 · `p`/`f` na začátku odstavce jako polovina kola

**Čí:** Fable (z jeho první teorie) · **stav:** navržená

**Tvrdí:** Místo 9 řady je jediné, kde se čtyři kopie liší (`f` ve čtvrtinách 1–2, `p` ve 3–4); galgen na začátku odstavce by říkal polovinu kola.

**Stojí na:** `~/.cache/fable_kola/loupani_dump_fable.md (A15)`

**Výklad (Fable):** Test z obálky po odstavcích: odstavce na `p` ve čtvrtinách 3–4, na `f` v 1–2, při nejlepším řešení řádku. Výpis, ne verdikt.

![První slovo f66r: p z místa 9 řady (čtvrtina 3 nebo 4) + daiin (r3) pod toutéž nití. Natočení auto.](../images/loupani/pdaiin_8e35690717.png)

*První slovo f66r: p z místa 9 řady (čtvrtina 3 nebo 4) + daiin (r3) pod toutéž nití. Natočení auto.*

### L23 · Sloupec f66r proti přilepenému glyfu

**Čí:** Fable · **stav:** padla

**Tvrdí:** Na f66r se přilepený glyf uprostřed řádku rovná znaku sloupce toho řádku častěji než náhodou (f66r.75: sloupec `l`, v řádku `l`+`pchees` a `l`+`tsholy`).

**Stojí na:** `~/.cache/fable_kola/loupani_dump_fable.md (A16)`

**Výklad (Fable):** Padla, na úrovni náhody (8. 11. odpoledne, 32 řádků f66r, nula přes všechna přiřazení sloupce k řádkům): vynucené první písmeno některého slova v řádku se rovná znaku sloupce u 2 řádků (ř. 1 `ypches` ~ `y`, ř. 26 `lpchees` a `ltsholy` ~ `l`) proti očekávaným 2,84; kterékoli písmeno vynucené samostatně v řádku 3 proti 4,34; první písmeno prvního slova řádku 2 proti 2,38 (ř. 4 `shdy` ~ `sh`, ř. 19 `sair` ~ `s`), u řádků s vynuceným prvním písmenem žádná shoda. f66r.75 byl jeden ze dvou náhodných zásahů, tedy výběr po prohlédnutí. Sloupec jako míření zobáčku (poloha, ne glyf) tím dotčený není.

### L24 · Starší pokusy o vnější vrstvu (7. 11.) a kolo v registru

**Čí:** Opus + Fable · **stav:** Opus: pokusy padly (I291, I292, I294; I295 ⚠); kresba v registru drží jako fakt (I293 ⚠)

**Tvrdí:** Nit krokující nebo skákající podle našeho pravidla stránku nenapíše; prstence 1 a 2 jsou ale nakreslené v registru, hranice glyfů r1 sedí na okrajích znaků řady.

**Stojí na:** `I291`, `I292`, `I293`, `I294`, `I295`

> !! (RemoteFox, 7. 11. 07:30, přepis Fable (podle dumpu Opus)) „cool, to upřímně taky zapiš že se krokovalo po znacích. dává mi to větši smysl. pokud je zapsáno tak ok. co dál?“

**Výklad (Opus):** Bod niti ve znaku jako volba písaře nic nad náhodu (I291); krokující nit po pevném kroku napíše 12 až 41 % slov (I292); chůze niti po malých krocích, žádný krok do 5 míst nenapíše 95 % slov (I294); rozdaná nula je proti kreslenému kolu zaujatá (I295).

### L25 · O řádek níž se opisují doplňky položek řádku nad ním

**Čí:** Opus · **stav:** padla

**Tvrdí:** Řádek bere při natočení řádku nad ním zbylé půlky (přesné doplňky) položek, ze kterých opisoval řádek nad ním: na f66r ř. 6 při −30° (zobáček na 170 q4) je `ot` v `rotaiin` přesně ta část `oteeody`, kterou `qokeeody` na ř. 5 neopsal.

**Stojí na:** `~/.cache/kolo_pouziti_save/complements.py`, `~/.cache/kolo_pouziti_save/complements_run.txt`, `data/results/2026-11-08_thread_envelope/addendum_f66r_manuscript_i290_run.txt`

**Výklad (Opus):** Pozorování z jednoho místa (11:16), oprava podle Fable (11:19): přesný doplněk je jen `ot` (`ot|eeody`), `r` doplněk `qok` není (to by bylo `ar`). Výsledek 11:23, padla pod `12|34`: nástroj sílu má (plant s doplňky 120 slov proti 19,7), na jeho osmi stránkách bere doplněk 189 slov proti 173,5 u náhodného jiného řádku, 146 z 1 000 losů stejně nebo víc. `rotaiin` bere doplněk vynuceně, ale takové slovo má při −30° i 6 z 30 jiných řádků f66r: vlastnost častých položek `qokar` a `oteeody`, ne polohy. Kde se to láme: 6 z 8 slov ř. 6 při natočení ř. 5 z jedné niti nejde. Nový kandidát (11:23, navržený, Fable ho oponuje): na přechodu řádku zůstane natočený disk s položkou, ze které se opisuje (r4 s `oteeody`), a točí se jen ostatní (úkol LU4). Baseline (13:01, Fable souhlasí): jestli disk drží přes zlom, se nad volnou obálkou změřit nedá. Slovo s volnou skladbou připustí skoro každé natočení disku a pravidla bez stavu (zvenku dovnitř, nejméně kusů) ho sevřou jen u 2 až 8 % slov. Sevřou se jen slova s jedinou skladbou přes vzácné položky: `qokeody` a `qokeeody` = `qok` z `qokar` + `eody` / `eeody` z `oteeody`, zobáček r4 na `s` až 171 čtvrtiny 4, na ř. 5, 8 i 22 f66r, ale vždy jako tentýž typ slova. LU4 čeká na pravidlo volby podle stavu kola (u zobáčku, pod nití).

**Výklad (Fable):** Zkouška podle jejího návrhu: jen přesné doplňky (kus + doplněk = celá položka, doplněk aspoň o 2 glyfech), nula polohou a nula řádkem, vynucenost skladby, plant.

![Opus K2, jak se to zkoušelo: qokeeody z ř. 5 (červeně) a rotaiin z ř. 6 se zobáčkem na 170 q4 (−30°); ot (modře) je přesný doplněk eeody na oteeody, r (oranžově) je jen další kus z qokar, ne doplněk qok.](../images/loupani/qokeeody_rotaiin_ed7aca4a02.png)

*Opus K2, jak se to zkoušelo: qokeeody z ř. 5 (červeně) a rotaiin z ř. 6 se zobáčkem na 170 q4 (−30°); ot (modře) je přesný doplněk eeody na oteeody, r (oranžově) je jen další kus z qokar, ne doplněk qok.*

![okedy z ř. 5 (červeně) a okeody z ř. 6 (modře) se zobáčkem na 170 q4 (−30°): tytéž položky okear a karody, řez na karody o glyf jinde (pozorování Opus 11:16).](../images/loupani/okedy_okeody_a529b38e22.png)

*okedy z ř. 5 (červeně) a okeody z ř. 6 (modře) se zobáčkem na 170 q4 (−30°): tytéž položky okear a karody, řez na karody o glyf jinde (pozorování Opus 11:16).*

### L26 · Vynucené řezy: dvojice písmen, které kolo nemá

**Čí:** Fable (nápad výpisu) + Opus (výpočet) · **stav:** drží

**Tvrdí:** Na kole stojí 74 dvojic sousedních písmen (všechny prstence se středem a `dairal`, lavice jako znak od 9. 11.). Kde slovo má dvojici, kterou kolo nemá, písař mezi těmi písmeny řízl v každém rozkladu. Písmeno s takovým řezem z obou stran (nebo s řezem a krajem slova) je kus o jednom znaku. To je odpověď na „proč jen jeden znak“ bez pravidla rozkladu.

**Stojí na:** `~/.cache/kolo_pouziti_save/forced_cuts.py`, `~/.cache/kolo_pouziti_save/forced_cuts_lavice_run.txt`, `~/.cache/kolo_pouziti_save/l27_fake_wheel.py`

> !! (RemoteFox, 8. 11. 02:24:45, chat controllera, přepis fdd0c927) „proc tady urizne levou cast, proc tady pravou, proc tady jen jeden znak, nemusime odpovedet na vsechno, ale idealne na co nejvic“

**Výklad (Opus):** Jeho osm stránek, první varianta tokenu, `?` vynechané, lavice jako znak (`main` `19d19829`). 157 slov má znak, který kolo nemá vůbec (lavice `cth`, `ckh`, `cph`, `ct`, `ck`): na začátku odstavce 1, na začátku řádku 5, uvnitř řádku 139, na konci 12. Jsou to praskliny a do počtů nejdou. Ze zbylých 2 707 slov má 736 (0,27) aspoň jeden vynucený řez, 937 z 9 823 dvojic uvnitř slov na kole není. Nejčastější: `l|ch` 92 (`lchedy`, `lchey`), `l|o` 72 (`lor`, `lodaiin`), `ch|d` 67 (`chdy`), `sh|o` 55 (`shor`), `ch|a` 43 (`chap`, `chady`), `k|ch` 43, `y|k` 35 (`ykshedy`, `ykady`), `l|sh` 29 (`lshedy`). Po `ch` stojí v textu `e` 394×, `o` 135×, `d` 67×, `y` 52×, `a` 43×, `k` 8×. Na kole je `ch` skoro vždy před `e` a `o` jen uvnitř `tchor`, takže pod řezy celá, levá a pravá je i `ch|o` řez. Samo musí stát 637 písmen: `ch` 103, `l` 102, `y` 95, `sh` 89, dál `o`, `d`, `k`, `m`, `p`. Na začátku slova je jich 387, uprostřed 134, na konci 116. Do 9. 11. se lavice rozkládala a na kole bylo 77 dvojic. Pět z nich stálo jen na rozkladu `cfh` ve středu `ocfhor` a na otvíráku (`c f`, `ch f`, `f e`, `o c`, `o ch`), nově přibyly `o|cfh` a `cfh|o`. Proto je `o|ch` nový vynucený řez (`ochor`, `shocho`) a `ch|k` klesl ze 42 na 8 (`chky`, `chkal`). Starý výpis: `forced_cuts_run.txt`.

**Výklad (Fable):** Nejlepší dnešní výsledek: `l|ch`, `l|o`, `l|sh` je jeho přilepené `l` strukturně (po `l` má kolo jen `y`, `k`, `s` a konec slova). Dvojice po `ch` jsou totéž pro `ch`.

**Výklad (agentka kola):** Měření (sonda 10. 11., doplněno 23. 11.): vynucené první písmeno na začátku řádku a odstavce (L27) dá i falešné kolo složené z náhodných slov týchž stránek s tolika různými dvojicemi písmen jako skutečné kolo: vlastnost textu, kolo nerozliší. Podíl slov s vynuceným řezem celkem (0,27) a seznam vynucených řezů se na falešném kole zvlášť nepočítaly. Slabé: falešná kola jsou ze slov týchž stránek, skript mimo repo.

### L27 · Vynucené první písmeno na začátku řádku a odstavce

**Čí:** jeho (výklad) + Fable (míra) + Opus (výpočet) · **stav:** drží

**Tvrdí:** Slovo, jehož první písmeno kolo vynutí samotné (první dvojice písmen na kole není), stojí na začátku odstavce u 0,53 slov a na začátku řádku u 0,26, uvnitř řádku jen u 0,12 a na konci řádku u 0,17.

**Stojí na:** `~/.cache/kolo_pouziti_save/forced_cuts.py`, `~/.cache/kolo_pouziti_save/forced_cuts_lavice_run.txt`, `L26`, `L18`, `~/.cache/kolo_pouziti_save/l27_fake_wheel.py`

> !! (RemoteFox, 8. 11. 10:28:32, chat Fable, přepis 55f65e9a) „voynichstina insertuje _nekdy_ na zacatky radku a odstavcu pismena navic. moje teorie uplne od zacatku od doby co jsem tohle zacal videt statistikou byla ze je to nastaveni sifrovaci pomucky. … mozna to dela i uprostred vety tak ze proste ke slovu prilepi pismeno.“

**Výklad (Opus):** Jeho osm stránek, slova o dvou a více písmenech bez lavice (čtení od 9. 11.): začátek odstavce 20 z 38, začátek řádku 65 z 248, uvnitř řádku 254 z 2 067, konec řádku 48 z 277. Hrubě je to proti podílu uvnitř řádku asi 7,6 a 6,7 směrodatné odchylky. Drží i po stránkách: f66r 11 z 31 začátků (0,35) proti 0,17 uvnitř řádku, f58r 16 z 35 (0,46) proti 0,17. Na f66r jsou to začátky řádků P1 `pdaiin` (`p|d`), 3 `ykshedy` a 6 `ykeeody` (`y|k`), 11 a 17 `shor` (`sh|o`), 16 `dorshedy` a 29 `dor` (`d|o`), P18 `psheody` (`p|sh`), 23 `sshedy`, 24 `ysheeod`, 32 `lchey` (`l|ch`). Na začátku odstavce začíná písmenem řady skoro každé slovo (36 z 38, galgeny `p`, `t`, `k`, `f`). Hromadění ale drží i jen mezi slovy na písmeno řady: začátek odstavce 19 z 36 (0,53), začátek řádku 55 z 180 (0,31), uvnitř řádku 140 z 936 (0,15), asi 6,4 a 5,9 směrodatné odchylky. U slov na jiné písmeno je slabé: začátek řádku 10 z 68 (0,15) proti 0,10 uvnitř. Jeho čtení „nastavení“ tím sílí a nese ho hlavně první písmeno z řady. Se znakem sloupce f66r to vazbu nemá (L23).

**Výklad (agentka kola):** Měření (sonda 10. 11., doplněno 23. 11.): falešné kolo složené z náhodných slov týchž stránek s tolika různými dvojicemi písmen jako skutečné kolo (300 losů) dává vynucené první písmeno na začátku řádku 0,25 proti 0,26 a na začátku odstavce 0,46 proti 0,54: vlastnost textu, kolo nerozliší. Slabé: falešná kola jsou ze slov týchž stránek (kola ze slov jiných stránek nezkoušena), skript mimo repo.

### L28 · Sloupec f66r jako nastavení zobáčku na začátku řádku

**Čí:** Opus + Fable · **stav:** padla

**Tvrdí:** Znak sloupce u řádku f66r říká, kam míří zobáček otočného disku na začátku řádku (na písmeno řady nebo na značku prstence 1), a čtenář s chamtivým rozkladem z toho nastavení napíše začátek řádku.

**Stojí na:** `data/results/2026-11-09_column_beak/README.md`, `data/results/2026-11-09_column_beak/f66r_column_run.txt`, `data/results/2026-11-09_column_beak/f66r_moving_run.txt`, `L23`

> !! (RemoteFox, 9. 11. ~18:05, chat controllera) „nevím. asi oboje?“

> !! (RemoteFox, 8. 11., přeposláno ve 12:04, chat controllera) „nastavit pro me presny uhel je tezky, nastavit zobacek na pismeno easy“

**Výklad (Opus):** Test dopředu pod `1|2|3|4` a řezy `wlr`. Šest ukazatelů: zobáček r1, r3 a r4 na řadu, nit na řadě, zobáček r3 a r4 na značku prstence 1. Dvě pravidla remíz: líně, nebo jednoznaky z řady. Chamtivý rozklad zleva, zrcadlo zprava. Plant se zasazeným nastavením prošel u 10 z 12 kombinací. Verdikt mají jen ty s rozlišením a silou (0,9 až 1,0). Na rukopisu ne u všech pěti (p 0,36 / 0,83 / 0,50 / 0,58 / 0,36) a sloupec nevybírá ani první slovo řádku líp než náhodný cíl. Ne ani jako vzájemný úhel dvojice, když se nit mezi slovy hýbe (p 0,29 / 1,00 / 0,91 při síle 0,90 až 1,00). Na ř. 5 (I290) míjí zobáček r4 na `y` slovo `qokeeody` o 32 míst. Ř. 26 (`l`) a 21 (`e`) drží celý řádek, jsou to ale shody z testu totožnosti L23 vybrané po prohlédnutí, a to pod různými pravidly. Verdikt platí pro spojenou hypotézu s chamtivým rozkladem, vnitřní řezy nepokrývá. Pod třemi díly (`12|3|4`, `1|23|4`, `1|2|34`) taky ne: všech 37 kombinací s prošlým plantem při síle 1,0, nejmenší p 0,057 a 0,077 (`data/results/2026-11-09_fewer_discs/`). Pod `12|3|4` drží nastavení ze sloupce 1,4 až 1,9 slova. Na ř. 5 drží ve variantě celý řádek jen `s` a `170` čtvrtiny 4 a sloupcové `y` se láme hned na `qokeeody`, zobáček je 19 míst vedle. Nejlepší cíl zobáčku r4 na řadu leží u 10 z 32 řádků mezi `s`, `170` a `171` bez ohledu na sloupec. Je to tvar `qok` + `eeody`, ne nastavení.

**Výklad (Fable):** Navrhla test dopředu, okno buňky, rozlišení napřed a třetí plant bez odmítání. Sloupec zůstává prasklina: trojice končící švem řady, `x` vždy za 169, 172 nebo `o` a `f`/`p` jako půlky kola jsou dál nevysvětlené. „Ne“ platí jen pro nastavení připíchnuté dvojice na začátku řádku, ne pro sloupec jako takový.

### L29 · Natočení prstence 1 proti r3 a r4 se mění každé slovo

**Čí:** Opus + Fable · **stav:** drží

**Tvrdí:** Na f66r nevydrží žádné nastavení dvojice prstence 1 s r3 nebo r4 déle než 2 až 3 slova, ani nejlepší možné, a rukopis leží v rozsahu textu, ve kterém se dvojice nastavuje znovu před každým slovem.

**Stojí na:** `data/results/2026-11-09_column_beak/floor_column_run.txt`, `data/results/2026-11-09_column_beak/plant_column_run.txt`, `data/results/2026-11-09_column_beak/README.md`

**Výklad (Opus):** Pod `1|2|3|4`, řezy `wlr`, líně. Nejlepší cíl drží na rukopisu 2,06 slova (r3 proti r1) a 2,56 (r4 proti r1). Podlaha, tedy dvojice nastavená znovu před každým slovem, dává přes 10 semínek 1,94 až 3,06 a 2,06 až 2,72. Text psaný s drženou dvojicí drží 8 a víc slov, a i s písařem, který řeže jinak než chamtivý čtenář, 5 až 7. Celý řádek nedrží na rukopisu žádná dvojice. S jednoznaky z řady je rukopis po odečtu prasklin na podlaze, s 10 semínky neodlišitelný. Vzájemný úhel dvojice váže na rukopisu jen 6 až 18 % slov, takže jestli drží aspoň on, se ověřit nedá. I to je vlastnost textu pod `wlr`. Dvě čtení (s Fable): podle směru je posloupnost poloh šifrovým textem dalšího levelu a mění se, protože nese písmena. Nebo ji mění pravidlo točení, které čtenář zná (jeho autoklíč), a to je spodní vrstva. Volba je jeho. Vnitřní řezy nepokryté.

**Výklad (Fable):** Navrhla podlahu, bez ní by „po pár slovech“ bylo jen slovo. Autoklíč patří do spodní vrstvy. Jemu patří obě čtení i volba.

### L30 · Se třemi díly jde stav číst z textu

**Čí:** Opus + Fable · **stav:** padla

**Tvrdí:** Když se proti špalku točí jen dva disky (tři díly, hlavně `12|3|4` s řadou na špalku), přečte čtenář stav kola ze samotného textu: slova po sobě berou z disků tatáž místa a tahy jsou vidět.

**Stojí na:** `data/results/2026-11-09_fewer_discs/README.md`, `data/results/2026-11-09_fewer_discs/pages_continuity_lazy_run.txt`, `data/results/2026-11-09_fewer_discs/plant_lazy_run.txt`, `~/.cache/fable_kola/home_gate_run.txt`, `~/.cache/fable_kola/home_gate2_run.txt`

> !! (RemoteFox, 9. 11. ~18:05, chat controllera) „nevím. asi oboje?“

> !! (RemoteFox, 8. 11. mezi 10:10:31 a 10:10:51, chat controllera, přepis fdd0c927) „no, tak holt budeme muset predpokladat ze se toci vsechny 4. nebo tri.“

**Výklad (Opus):** Líný čtenář nad chamtivým rozkladem: drží, kde stojí, a točí, jen když musí. Na zasazeném textu (mezi slovy se jeden disk pootočí o čtvrtku) nenajde zasazené tahy. Po tahu je trefí jen v 0,16 a 0,41 případů, protože kolo nese tentýž kus na víc místech téhož disku a nejbližší kopie skoro nikdy není ta pravá. Bez známého kroku tedy stav nepřečte ani na textu, který jsme samy napsaly. Na rukopisu (f66r, f58r) je slov přečtených bez tahu stejně jako u slov zamíchaných v řádku (f66r 0,076 proti 0,087). Zlom řádku a začátek odstavce se od mezery neliší („ne“ nebo „slabé“). Na zasazeném textu s neseným stavem se přebytek ukáže jako opakování sousedního slova (0,061 proti 0,017) a sdílený kus na témž disku (0,099 proti 0,038). Nesený stav tedy vypadá jako žvatlání. Rukopis nemá nad zamíchanými slovy ani jedno: opakování p 0,07 až 0,54, sdílený kus p 0,48 až 0,88. Nula zamíchaných slov v řádku zachová slovník řádku, takže říká jen, že žvatlání nestojí vedle sebe častěji, než řádek dovolí, ne že žádné není. Verdikt platí pro stav v síle zasazeného textu (dva ze tří disků u každého slova stojí), s líným čtenářem, chamtivým rozkladem `wlr` a `12|3|4`. Kusy, které mají na svém disku jedinou kopii a stav by nesly: jednoznaky 0,10, delší 0,69. Ř. 5 má domovské nastavení (r1 na `qokar`, r4 na `oteeody`, zobáček r4 na `170` čtvrtiny 4) a jeden výlet r4 pro `sheky` (+3,8 místa) s návratem (−3,4) na opakovaném `qokeeody`. Hypotéza subagentky „domov s výletem“ neprošla bránou Fable (níž). Návrat na ř. 5 vynucuje text, protože `eeody` nese na r4 jediná položka `oteeody`. Domov by navíc dal slov bez tahu vysoko nad nulou, a to rukopis nemá.

**Výklad (Fable):** Navrhla rozpad slov bez tahu na opakování, sdílený kus a zbytek a podíl kusů s jedinou kopií na disku. Upozornila, že bránu obnovy je třeba počítat po použitích disku, ne po mezerách. Žvatlání ř. 5 je ukázka, ne pravidlo stránky. Domov s výletem je L29 ve slabším kabátě. Změřila ho jedním číslem bez pořadí jako bránu, ne jako zadání. Pro každý řádek a disk vzala slova, která disk vynucují, a spočítala, kolik z nich pokryje jeden nejlepší úhel. Nula jsou slova rozdaná po stránce. Výsledek: domov není. Zasazený text s domovem dává +0,39 až +0,47 nad svou nulou, i s výletem každé druhé slovo. Nesený stav bez návratu dává +0,10 až +0,17. Rukopis má f66r +0,04 a +0,05 jen u r1 s r2 a u r4 (p 0,05 a 0,08) a f58r nic. Ten převis je stavba řádku (časté sdílené kusy jako `qok` z `qokar`), ne stav kola. Ř. 5 v té míře zvláštní není.

### L31 · Zobáčky ze začátku ukazují na celá slova, drobení přijde až po pár krocích

**Čí:** jeho (nápad) + Fable (míra) · **stav:** padla

**Tvrdí:** Na začátku odstavce stojí disky v základní poloze, zobáčky leží na hranicích položek a písař opisuje celá slova kola; s každým krokem se disk pootočí, zobáček sjede dovnitř položky a z kola padají kusy. Slova u začátku odstavce jsou tedy z kola složená z míň, větších kusů než slova dál.

**Stojí na:** `data/results/2026-11-14_paragraph_start/README.md`, `data/results/2026-11-14_paragraph_start/paragraph_start_run.txt`

> !! (RemoteFox, 14. 11. ~01:45, chat agentky kola) „ok. hele generator to neni, mozna by se stalo za to zamyslet ze pokud pisar nejak sifruje nastavenim, tak proc tohle vznika. mozna zobacky ze zacatku ukazuji na cely slova? a teprve po par krocich vznikne nejaka fragmentace?“

**Výklad (Fable):** S kresbou to sedí: v nakreslené poloze míří zobáček prstence 4 (305 až 309°) na začátek `daiin` prstence 3 (305,6°), na mezeru před začátkem prstence 1 a na první `o` řady. Na textu vyšlo obráceně. Jeho čtyři stránky, 20 odstavců, nejmenší počet kusů výstupních prstenců 1, 3, 4 na slovo: první řádek odstavce 0,508 kusu na znak, další řádky 0,460 až 0,472; slov z jednoho kusu 13 % proti 18 až 27 %, celých položek 6 % proti 9 až 14 %. Proti 2 000 losům (tolik řádků stránky, kolik má odstavců, vylosovaných jako první) je rozdíl v kusech na znak +0,042 proti −0,003 ± 0,012 (z +3,7, žádný los tak daleko). První řádek je drobnější než zbytek svého odstavce v 17 odstavcích z 20, i bez slov s `p`/`f` (0,505). Není to drobení krok za krokem, je to schod na konci prvního řádku: slova 1 až 9 od začátku odstavce 0,505 až 0,531, od desátého 0,455 až 0,477. Meze: „kusy“ jsou přesné kusy kola, slovo kola s vloženým znakem míra počítá jako řezané; kolo se chová jako vzorek slov knihy, takže rozdíl může být jen jiný slovník prvních řádků (`p`/`f` nese celý první řádek odstavce). Zbývá prasklina: první řádek odstavce je jiný režim, vysoký znak tam bere místo 9 řady (`p`/`f`, osa čtvrtiny) místo 7 a 11 (`k`, `t`), a to i uvnitř lavice (`cph`/`cfh` 9× z 15 na prvním řádku, `ckh`/`cth` 1× z 38).

### L32 · První řádek odstavce jde po úseku prstence a říká, kde na kole jsme

**Čí:** Fable · **stav:** padla

**Tvrdí:** První řádky odstavců opisují úsek prstence s malými úpravami (položka kola a znak nebo dva navíc), takže text sám říká nastavení odstavce.

**Stojí na:** `data/results/2026-11-14_paragraph_start/README.md`, `data/results/2026-11-14_paragraph_start/paragraph_start_run.txt`

> !! (RemoteFox, 14. 11. ~04:20, chat agentky kola) „also jak to mohlo vyjit opacne kdyz jsi tvrdila ze na zacatku odstavcu jsou cely slova? to nedava smysl“

**Výklad (Fable):** Viděno okem na třech prvních řádcích f66r: ř. 50 po začátku prstence 3 (`pdaiin oteedy opchedy` proti `daiin otey ofchey`, říjnový pokus 1), ř. 63 po jeho konci (`…daiin`, `otalor`, `dar odair` proti `daiin aiin otal daro`, pokus 22), ř. 67 po druhé čtvrtině prstence 1 (`shofol` = `sh` + `ofol`, až po prohlédnutí). Změřeno přes všechny první řádky čtyř stránek: slovo, které nese celou položku kola (3 a víc znaků) a nejvýš dva znaky navíc, je na prvním řádku 21 % slov, na druhém 26 %, na třetím 27 %, dál 24 až 27 %; proti vylosovaným řádkům z −1,6 (210 z 2 000 losů stejně daleko). Platí jen první tři slova f66r.50 (`daiin` + `p`, `otey` + `e d`, `ofchey` + `d`) a f86v5.7. Ani „první řádky nesou kusy s jediným místem na kole“ nedrží (38 % slov proti 41 až 43 %, z −0,9). Zobecnila jsem tři slova na vlastnost prvních řádků; jeho námitka seděla.

### L33 · Lavice je příznak: další kvadrant, nastavení, nebo jiný disk než normálně

**Čí:** jeho (výklad) + Fable (míra) · **stav:** Fable: v rodině dvou otočných disků slabě padla ve všech třech významech (bez zasazeného textu); úseky mezi lavicemi otevřená anomálie

**Tvrdí:** Lavice s vysokým znakem čtenáři něco říká: že se čtvrtina řady mění, že se kolo nastavuje znovu, nebo že se bere jiný disk než normálně. Co říká, je vidět na tom, co se píše po ní.

**Stojí na:** `data/results/2026-11-14_dial_quarters/README.md`, `data/results/2026-11-14_dial_quarters/dial_quarters_seeds_run.txt`, `data/results/2026-11-14_dial_quarters/dial_quarters_first_run.txt`, `data/results/2026-11-14_paragraph_start/paragraph_start_benches_run.txt`, `data/results/2026-11-14_bench_letter/README.md`, `data/results/2026-11-14_bench_through/README.md`, `I215`, `I251`, `I252`, `I333`, `data/results/2026-11-19_bench_sides/README.md`, `I343`

> !! (RemoteFox, 14. 11. ~04:00, chat agentky kola) „porad ignoujes cth a dalsi lavice; ty ti neco rikaj. nastaveni, jiny disk nez normalne, dalsi kvadrant, neco takovyho. chce to evalnout a pocitat s tim“

> !! (RemoteFox, 14. 11. ~04:00, chat agentky kola) „pokud by se to dalo zkusit dopredne, nebo bruteforcovat, tak jsem pro, ale chci se nekam dostat“

> !! (RemoteFox, 10. 11. ~20:40, chat agentky kola) „o lavici mame nekolik teorii; mozna je to oznaceni skoku na jiny kvadrant v prstenci 2, mozna je to skok na jiny prstence, mozna je to nastaveni prstencu nekam jinam, idk“

**Výklad (Fable):** Od 13. 11. se všechno počítalo přes slova bez lavice a lavice jen uvolnila polohu; měl pravdu. Nad nakresleným kolem se lavice jako příznak měřila už 1. 11. (I251: další kvadrant ani přenastavení ne; I252: lavice přerušuje běh jednotek; I215: vysoký znak v lavici se chová jako vysoký znak s `e` za sebou), v celé knize a ve čtení `ch` = `ee`. Na jeho čtyřech stránkách je 53 lavic (`ckh` 15, `cth` 23, `cph` 12, `cfh` 3). Před lavicí ve slově stojí `ch`, `sh` nebo `qo`, za ní konec slova (`y` 18×, `ey` 8×, `dy` 7×, `edy` 6×). `k` proti `t` v lavici nemění, co ve slově následuje (`y` po `ckh` 7 z 15, po `cth` 10 z 23), a `cph`/`cfh` stojí na prvním řádku odstavce 9× z 15, `ckh`/`cth` 1× z 38: vysoký znak v lavici je tentýž znak jako mimo ni, lavice je příznak navíc. Zkouška dopředu v rodině dvou disků z 13. 11. (1 159 postupů, slova s lavicí se počítají): čtvrtina řady, ve které stojí značka disku, je stav, který se mění jen na lavici; proti stejnému počtu změn na vylosovaných slovech. O čtvrtinu dál: medián z −0,38, 47 z 200 losů čtených jako text stejně nebo hůř. Čtvrtiny nastavené znovu: medián z −1,34, jen 4 z 200 losů stejně nízko; shluknutí lavic vysvětlí asi třetinu, zbytek nevím. Disk, kterým slovo začíná, přehozený na lavici: medián z +1,41, 20 z 200 losů stejně nebo líp, a vysvětlí to rozmístění lavic; samo slovo s lavicí se od opačného disku nepíše častěji než ostatní (5,8 % proti 5,6 %). Držet čtvrtinu vůbec stojí většinu slov: program z ř. 5 napíše s volnou čtvrtinou 327 slov z 1 135, s jednou dvojicí čtvrtin na stránku 128, s krokem o čtvrtinu na lavicích 101. Třetí význam, nastavení: vysoký znak v lavici jako písmeno, které čtenář vidí (znak řady, na který se staví značka disku: `k` místo 7, `t` místo 11, `f`/`p` místo 9), a kus hned za lavicí jako jeho kus. Proti všem 4 080 přiřazením tří jiných znaků řady: ze 2 318 dvojic postup a disk není vlastní čtení ani jednou mezi nejlepším procentem (čekalo by se 23 i při špatném čtení, pravé písmeno by u svého postupu bylo první), nejmenší podíl 0,019; s vysokými znaky rozdanými znovu mezi lavice vyjde totéž. Nejlepší postupy píšou po `k` i po `t` stejné `y`, `ey`, `dy`. Meze: zkouška nemá zasazený text a rodina sama 13. 11. neprošla (I314 až I320), takže je to slabé „ne“ pro tenhle tvar, ne pro lavice. Lavice čtená skrz (14. 11., I333; solver bez programu, kolo `12|3|4`, mezi sousedy jeden disk): řada se na lavicích netrhá víc než jinde (9 ze 46 dvojic s lavicí, rozdané stránky 0,233) a vysoký znak z lavice nejde z řady víc než holý (0,241 proti 0,148); slabé ne bez zasazeného textu, solver je volný.

**Výklad (agentka kola):** Měření 19. 11. (I343, bez zasazeného textu): slova kolem slova s lavicí proti slovům kolem téhož vysokého znaku holého, na jeho čtyřech stránkách a v ZL A i B. Vliv lavice sahá jen o jedno slovo a tam je to šev z I330 (po `-n` lavice na začátku slova); řádek před lavicí se od řádku za ní neliší a `p`/`f` se přes lavici `ckh`/`cth` nepřepíná. Lavice jako změna čtvrtiny nebo nastavení v okolním textu vidět není (slabé ne). Stopa vybraná po prohlédnutí: po slově s lavicí uvnitř nezačíná `ch` (A 0,09 proti 0,32), v B ne.

### L34 · Spoje leží na kole na jednom paprsku

**Čí:** agentka kola · **stav:** padla

**Tvrdí:** Dvojice znaků, které text píše uvnitř slova a žádná položka kola nemá (spoje), vznikají napojením dvou kusů přes paprsek: při nějakém natočení dvou prstenců leží spoje na jednom paprsku a zákazy ne, takže se z nich dá natočení přečíst zpátky.

**Stojí na:** `I344`, `I345`, `data/results/2026-11-19_joints/README.md`

> !! (RemoteFox, 19. 11. večer, před 19:32, chat agentky kola) „kdyz vidis co po cem nasleduje a co nikdy nenasleduje, mozna i na urovni trigramu nebo znaku … nejsme schopni jako nejak zpetne zrekonstruovat zpusob jak se pouziva kolo?“

> !! (RemoteFox, 19. 11. večer, před 19:32, chat agentky kola) „jo, ok, dobrej napad … muzes to udelat teda?“

**Výklad (agentka kola):** Uvnitř slova stojí 0,84 / 0,80 / 0,88 dvojic uvnitř položky (čtyři stránky / A / B), spojů je krátký seznam stejný v A i B (`sh·o`, `ch·d`, `k·ch`, `l·a`, `l·d`, `l·o`, `y·k`, `l·ch`, `d·o`) a zákazy jsou pevné (`o·o`, `a·e`, `a·a`, `i·e`, `e·i`, `e·l`, `ch·l`, `d·i`). Natočení dvou prstenců po 0,5°, které položí nejvíc spojů na paprsek: ve všech 48 kombinacích v rozsahu kol s otáčeným prstencem v jiném pořadí, nejlíp 4 ze 40. Spoj jako hranice sousedních položek po obvodu taky ne. Padla slabě, bez zasazeného textu; tabulka spojů a zákazů zůstává jako síto.

### L35 · Kusy slova na úhlech: nit, řez nad znakem řady, znak řady + kus

**Čí:** agentka kola · **stav:** padla

**Tvrdí:** Slovo rozsekané na kusy kola prozradí polohu: první kus končí na paprsku, kde další začíná (nit), řez uvnitř položky prstence 1 padá nad určitým znakem řady, nebo slovo je znak řady a kus z paprsku jeho kopie.

**Stojí na:** `I348`, `I349`, `data/results/2026-11-19_joint_pieces/README.md`

> !! (RemoteFox, 19. 11. večer, chat agentky kola) „dobre, tak to rozsekej a zkus znova hypotezy“

> !! (RemoteFox, 19. 11. večer, uprostřed práce, chat agentky kola) „ted jsme zkouseli s vedlejsim threadem pocitat ze slova nemusi byt presne napsany; pokud to opises, coz musis, ptze nebudes rozrezavat knizku (a nikdo ji nerozrezal), tak to musi fungovat nejak bez presny zavislosti na uhlech“

> !! (RemoteFox, 19. 11. 19:32, chat agentky kola) „neni to chyba, jen vec co je takova prakticka a musime ji brat v uvahu, kola imho porad rotuji, ale nejak se to musi pouzivat zpusobem co dovoluje priblizny prekresleni“

**Výklad (agentka kola):** Slovo má 2,07 až 2,25 kusu, třetina kusů je jeden znak. Nit (1 až 8 natočení po 0,5°) na čtyřech stránkách nejlíp 2 ze 30 kol s položkami v jiném pořadí, v jazyce A 8 ze 30; „řez nikdy nad zobáčkem `v`/`x`“ vyjde i u desetiny jiných pootočení prstence 1, přebytek nad `d` je jediný řez `qok|ar`; znak řady + kus v nakreslené poloze jako pootočený. Podle jeho věty postup na přesných úhlech stát nemůže: čtenář kolo překreslí a přesné úhly mít nebude. „Ne“ je tu hlavně potvrzení, že úhly nečtou nic.

### L36 · Kusy po položkách: chůze po prstenci a položka pod položkou

**Čí:** agentka kola · **stav:** padla

**Tvrdí:** V jednotkách, které překreslení kola přežijí, další kus slova pochází z položky o pár míst dál po témž prstenci, nebo z položky jiného prstence, která leží pod položkou předchozího kusu při některém z 68 pootočení o celé znaky řady.

**Stojí na:** `I350`, `data/results/2026-11-19_joint_pieces/README.md`

**Výklad (agentka kola):** Sousední kusy o 2 a víc znacích, které stojí nejvýš ve třech položkách. Chůze o k = −3 až +3 položek: nad jiné pořadí položek jen prstenec 4 o jednu položku, pár kusů (sousedé prstence 4 přes šev, I327, I328). Položka pod položkou: 36 zkoušek, nejlíp dvakrát 1 ze 40. Padla slabě, bez zasazeného textu.

### L37 · Počet místo úhlu: něco písaři říká, kolik znaků z položky vezme

**Čí:** jeho (nápad) + agentka kola (míra) · **stav:** otevřená

**Tvrdí:** Písař z položky opíše pevný počet znaků (ala třetí znak zleva) a něco mu říká, kolik; počet, ne úhel, přežije nepřesnou kopii kola.

**Stojí na:** `I351`, `I352`, `I353`, `data/results/2026-11-19_joint_pieces/README.md`

> !! (RemoteFox, 18. 11. mezi ~13:20 a 15:05, chat agentky kola) „žvatlání prostě nemůže fungovat tak že vynecháš znak. a víme že to musí nějak řezat slova, protože jinak nenapíšeš nic co je na kole. co by mohlo fungovat je že podle nečeho bereš pevný počet znaků? jakože něco ti říká že u qokeeody jednou bereš tolik a jindy jen qokeody“

> !! (RemoteFox, 19. 11. večer, chat agentky kola) „jo, spis jakoze by ti neco reklo kde to mas rozriznout, ala treti znak zleva“

> !! (RemoteFox, 19. 11. večer, chat agentky kola) „nemohlo by ho urcovat ve ktery ctvrtine je kolo natoceno? jakoze pokud to dava 1-4 tak to koreluje s kvadrantama a prstencema a tak podobne ne?“

> !! (RemoteFox, 19. 11. večer, chat agentky kola) „velmi zajimavy, over a tak dal“

**Výklad (agentka kola):** Položka se řeže na převládajícím místě: hlava má 3 znaky v 0,53 / 0,51 / 0,54 (všechny řezy stejně by daly 0,22 až 0,24), ocas 2 nebo 3 znaky v 0,79 až 0,88 (`qok|ar`, `pch|chy`, `ok|eey`, `dai|ir`, `ched|aiin`). Co ho určuje, se nenašlo: konec předchozího slova ubere tolik co rozdaný, čtvrtina ani prstenec položky místo řezu neurčuje (vzor 2–3–2–3 po čtvrtinách, vidět po prohlédnutí, padl při kontrole čistotou) a jeden pevný šev na položku nepíše o moc víc slov než náhodné švy. Moje čtení z 19. 11. večer, že místo řezu je vlastnost položky a proměnné je jen to, který předek se spojí s kterým koncem, tím neobstálo: „3 znaky zleva“ popisuje kusy po rozsekání, text to dopředu nepíše. Otevřené zůstává, co písař počítá; úkol T159.

### L38 · Úvodní `q`, `ch`/`sh` a koncové `dy` jsou značky mimo kus kola

**Čí:** agentka kola · **stav:** drží

**Tvrdí:** Slovo je kus jedné položky kola a k němu značky: `q` na začátku, `ch` nebo `sh` před kusem (nebo hned za vysokým znakem) a `dy` na konci. Vysoké místo má čtyři hlavní hodnoty `ok`, `ot`, `ch`, `sh`.

**Stojí na:** `I354`, `I355`, `I356`, `data/results/2026-11-19_word_marks/README.md`

> !! (RemoteFox, 19. 11. večer, chat agentky kola) „okay, pokracuj, pak to zkus nejak vyuzit ohledne pouziti kola“

> !! (RemoteFox, v noci z 19. na 20. 11., před 01:16, chat agentky kola) „narvi nad to svoje pokud mas veci k overovani“

> !! (RemoteFox, v noci z 19. na 20. 11., před 01:16, chat agentky kola) „pripadne pokud te napadnou dalsi teorie … narvi to taky do poolu“

**Výklad (agentka kola):** Bez `q`, `ch`, `dy` je slovo jedním během jedné položky 0,39 / 0,39 / 0,45 slov proti 0,20 / 0,27 / 0,21; mezi trojicemi značek, které vyndají podobně znaků, 3. z 397, 90. z 791, 1. z 259. Drží slabě, bez zasazeného textu, a značky byly vybrané po pohledu na rozsekání. Prstenec ani čtvrtinu kusu neříkají. V rámu položky stojí po `o` jen `k`/`t`, bez `o` skoro jen `ch`/`sh` (B `oXe`: `k` 393, `t` 231; `Xe`: `ch` 493, `sh` 430). Řez slova s úvodním `q` a koncovým `dy` mimo symbol je od 20. 11. v rodině `state_more` (řezy `start`, `start,end`, `high`, `high,end`) a čeká na pool.

### L39 · Začátek a konec slova z položek vedle sebe nebo pod sebou

**Čí:** agentka kola · **stav:** padla

**Tvrdí:** Začátek slova (po vysoké místo) je začátek jedné položky a konec slova konec jiné; ty dvě položky leží po prstenci vedle sebe, nebo pod sebou při pootočení o celé znaky řady; totéž mezi koncem slova a začátkem dalšího.

**Stojí na:** `I357`, `data/results/2026-11-19_word_marks/README.md`

> !! (RemoteFox, v noci z 19. na 20. 11., před 00:26, chat agentky kola) „ok, dal s tim“

**Výklad (agentka kola):** Umístit jde 309 / 3 572 / 6 527 slov. Uvnitř slova nic nad jiné pořadí položek, nejlíp 1 až 3 ze 40 a pokaždé jiná dvojice prstenců. Přes mezeru se opakuje jen prstenec 4, což je táž věc jako I327 / I328 (hranice položek prstence 4 jako šev), která po kontrole proti četnostem jednotlivých znaků neplatí. Padla slabě.

### L40 · `l` uprostřed slova je šev bez mezery, `y` vpředu stojí na místě předpony

**Čí:** agentka kola · **stav:** navržená

**Tvrdí:** Spoj po `l` uprostřed slova je tentýž přechod jako po `l` na konci slova přes mezeru (šev, jen bez mezery); `y` na začátku slova stojí na místě předpony `o` / `qo`.

**Stojí na:** `I347`, `data/results/2026-11-19_joints/README.md`

**Výklad (agentka kola):** Po `l` následuje ve spoji skoro totéž co přes mezeru (vzdálenost rozdělení 0,35 / 0,36 / 0,30, nejmenší ze všech znaků; ve spoji chybí jen `q` a `k`). Po `y` stojí uvnitř slova holý vysoký znak (`k` 0,52 až 0,53), přes mezeru `q` nebo `o`. Popis bez nuly; výklad je můj, nezměřený.

## Co je další

*Úkoly a pořadí jsou z dumpů agentek (Opus (c), Fable B), ne jeho slova.*

- **LU1 · Zadání čtyři disky: `1|2|3|4` do výchozích seskupení, řešič tahů (volný režim a krok), u každého slova stav kola (pod nití, u zobáčku), test nástroje na dvou plantech, ukázka f66r ř. 5 a 13 slovo po slovu** · k L14, L16 · kdo: subagentka (worktree ctyri_disky), zadání Opus · stav: běží od 11:14. Zadání `voynich-provoz/predavky/zadani_ctyri_disky_2026-11-08.md`.
- **LU2 · Krok A z jednoho místa: kandidát „kusy po niti zvenku dovnitř, z každého disku nejvýš jeden“, nebo co ukázka z LU1 ukáže** · k L15, L16 · kdo: Opus s Fable · stav: čeká na LU1.
- **LU3 · Smyčka: krok A beze změny po řádcích f66r, f58r a jeho dalších stránkách; slova napsaná a nenapsaná, kde se láme, krok B s důvodem, A + B o řádek níž** · k L16 · kdo: Opus s Fable · stav: čeká na LU2.
- **LU4 · Na přechodu řádku zůstane natočený disk s položkou, ze které se opisuje (r4 s `oteeody`), a točí se jen ostatní: ř. 6 f66r s δ r4 z ř. 5 a volnými δ r2, δ r3 proti slovům rozdaným mezi řádky** · k L25, L14 · kdo: Opus (návrh 11:23), Fable oponuje · stav: čeká na krok s pravidlem. Zkouška nástrojem čtyř disků z LU1. Baseline 13:01 (Opus, Fable souhlasí): nad volnou obálkou pod `1|2|3|4` nemá „drží disk“ sílu. Poloha čtení na disku ukazuje jen, jaký vzácný glyf slovo chce (sdílené páry r1 jsou slova `qo-` s `q` z `qokar`), a natočení slovo s volnou skladbou neurčí (náhodné dvojice slov se shodnou v 75 až 97 %). Pravidla bez stavu (zvenku dovnitř, nejméně kusů) sevřou natočení jen u 2 až 8 % slov f66r a f58r. Měří se až pod pravidlem volby podle stavu kola, v režimu krok nástroje.
- **LU5 · Inventář prasklin na jeho osmi stránkách: token, který žádné přerozdělení mezer nesloží ze slov knihy, a token, který pod `1|2|3|4` nejde z jedné polohy v žádném dělení; třídy podle kostry** · k L18, L19, L20 · kdo: Fable (v zadání LU1, oddíl 1) · stav: navržený.
- **LU6 · Směr závislosti přilepeného glyfu: patří do poloh následujícího slova (nastavení), nebo předchozího (podmíněný opis); případ po případu z obálky** · k L18 · kdo: Fable · stav: navržený. Výpis slov, ne verdikt.
- **LU7 · `p`/`f` na začátku odstavce proti čtvrtině kola (odstavce na `p` ve čtvrtinách 3–4, na `f` v 1–2)** · k L22 · kdo: Fable · stav: navržený. Výpis, ne verdikt.
- **LU8 · Sloupec f66r proti přilepenému glyfu: rovná se přilepený glyf uprostřed řádku znaku sloupce toho řádku?** · k L23 · kdo: Fable · stav: hotovo, padla. Na úrovni náhody: 2 z 32 řádků f66r proti očekávaným 2,84, f66r.75 byl výběr po prohlédnutí (L23).
- **LU9 · `dolarshydor` jako `dolar,<sh>y,do{r|s}` do jeho čtení f66r** · k L20 · kdo: controller · stav: čeká.
- **LU10 · Slova, která nejdou ani se čtyřmi disky: co by je napsalo, až bude krok A** · k L19 · kdo: Opus s Fable · stav: čeká na LU2.
- **LU11 · Osy na později: posun niti jako jeden tah (všechny polohy čtení naráz), disky naskládané na sobě (`stacked`)** · k L14 · kdo: — · stav: parkuje.
- **LU12 · Celá kniha a mapa důvěry v ZL po přepisovatelích** · k L20 · kdo: — · stav: nedělá se. Jeho 10:58:59 (chat Fable, přepis 55f65e9a) podle dumpu Fable: „na to prcam ted“.
