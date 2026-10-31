# 2026-10-31 neighbour_swap_steps

```toml
jmeno = "neighbour_swap_steps"
datum = 2026-10-31
rodina = ""
co = "Záměny mezi podobnými sousedy řádku jako kroky po řadě kola (RemoteFox 31. 10.: „po slově s t slovo s k“)"
otazka = "Jsou dvojice podobných sousedních slov tentýž kus otevřeného textu pod kolem, které se mezi slovy pootočilo? Pak záměny jednotek mezi nimi sedí na pevné kroky po řadě sedmnácti (t ↔ k = krok 4); jinak (Timm & Schinner) je to opis sousedního slova s obměnou bez vazby na řadu."
mira = "Sousedé uvnitř řádku (bez prvního a posledního slova, v jedné části řádku), podobné = Levenshtein na jednotkách abecedy kola ≤ 1 u slov 3–4 jednotek, ≤ 2 od 5, všechna čtení po výskytu; záměna x → y = posun místo(y) − místo(x) mod 17 (r = 4, f/p = 9, q s i n a rodina a mimo řadu). Rozhoduje koherence κ = podíl nejčastějšího posunu na řadě f57v minus jeho průměr na 200 přeházených řadách, z κ proti nule (a). Vedle: rozložení posunů, H, přebytek po posunu, podíl dvojic se 2+ záměnami se stejným posunem, t → k."
nula = "(a) podobné uspořádané dvojice téže stránky, které sousedy nejsou, obě slova uvnitř řádku, šev druhého slova držený (slovo před ním končí stejnou jednotkou jako první), losované po stránce v počtu sousedních dvojic té stránky, 200 losů; (b) box.control.seam_shuffle (šev a stránka drženy), 40 losů; vedle controllerova záměna vnitřních slov v řádku."
kontrola = "Plant na slovech rukopisu zamíchaných seam_shuffle po stránce, v 1,2 % vnitřních sousedních míst (≈ hrubý přebytek controllera, ~200 dvojic) je druhé slovo první slovo znovu s 1 záměnou (od 5 jednotek polovinou 2) a písařské chyby 4 % na jednotku. POS: záměny o +4 po řadě, musí vyjít nejčastější posun 4 a z κ ≥ 2; NEG: záměna za jednotku taženou z četností textu (Timm), z κ < 2. Předpověď zapsaná ve výpisu před měřením."
skript = "scripts/analysis/slovo/neighbour_swap_steps.py"
skripty = ["scripts/analysis/slovo/neighbour_swap_steps.py"]
commit = "3083e78f"
verdikt = "ne"
vysledek = "ne: záměny mezi podobnými sousedy nesedí na pevný krok po řadě kola. Koherence po řadě je u sousedů NIŽŠÍ než u nesousedních podobných dvojic téže stránky (κ 0,028 proti 0,046, z −2,12, v solích −1,41 až −2,05; rs_hook −2,03, bench=unit −2,61, ZL −2,17), t → k 71 proti 88,6 v nule (a); kontrola prošla s rezervou (POS z κ +11,4, čtvrtinová síla +4,9; NEG −1,93). Podobných sousedů je víc než po zamíchání stránky (1 899 proti 1 609, z +10,1), ale jen málo víc než po zamíchání v řádku (1 849, z +1,7): podobnost je věc řádku, ne sousedství."
fakta = []
soubory = ["neighbour_swap_steps_run.txt", "neighbour_swap_steps_rs_hook_run.txt", "neighbour_swap_steps_bench_unit_run.txt", "neighbour_swap_steps_zl_run.txt", "neighbour_swap_steps_salts.txt"]
data_v_gitu = true
vyplneno = "ručně (agentka sousede, 31. 10. 2026 22:16)"
```

**Otázka.** RemoteFox 31. 10. (f58r.23–24, f85r1.8): „prijde mi ze po slove s "t" casto nasleduje slovo s "k", ala otar okar, chotar okeal, qokalchar otal, oteoos okeal, otalor cheoekar“; „když je nějaké slovo ala otchedy tak za tím je qokchdy, jakože za t je prostě k slovo v jiném tvaru, ale divně podobné“. Výklad controllera, který potvrdil: jsou podobní sousedé tentýž kus otevřeného textu pod kolem pootočeným mezi slovy? Pak záměny jednotek mezi nimi sedí na pevné kroky po řadě (místa 1–17, `o` = 1, `l d r k t` = 2, 3, 4, 7, 11, `t` ↔ `k` = krok 4). Alternativa Timm & Schinner: opis sousedního slova s obměnou bez vazby na řadu.

**Zdroj textu.** `box.sources.using("remotefox", "canon")`, text odstavců (207 stránek, 35 052 slov): jeho čtení na f49v, f58r, f66r, jinde ZL přes kanon, všechna čtení po výskytu (dvojice čtení s nejmenší vzdáleností). Vedle `rs_hook`, `bench=unit` (lavice jako jednotka, nejblíž EVA) a ZL všude.

**Míra.** Sousední dvojice uvnitř řádku (okrajová slova ven, slova v jedné části řádku). Podobné = Levenshtein na jednotkách abecedy kola ≤ 1, když kratší slovo má 3–4 jednotky, ≤ 2 od 5; vzdálenost 0 pod nějakou dvojicí čtení = totéž slovo. Ze zarovnání záměny x → y, posun = místo(y) − místo(x) mod 17. Místa z `box.sources.wheel.row()`: `o` 1, `l` 2, `d` 3, `r` 4, `v` 5, `x` 6, `k` 7, `m` 8, `f`/`p` 9 (jedno místo, kanon bod 5), `t` 11, `y` 15, `e` 16. **`r` stojí i na místě 12, ve všech čtyřech obratech řady čtené pochybně (`r?`); bere své jisté místo 4.** Záměny `r` jsou mezi záměnami na řadě menšina (`r → l` 28, `r → y` 7). `q s i n` a rodina `a` jsou mimo řadu (504 záměn ze 1 582), posun nemají. **Rozhoduje koherence κ:** pevný krok staví *různé* dvojice písmen na jeden posun, a to umí jen skutečná řada. Jedna dvojice písmen, která se zaměňuje často (`t → k` slovníku, `x → e` písařovy obměny), je soustředěná na každé řadě a κ ji odečte. κ = podíl nejčastějšího posunu na řadě f57v minus jeho průměr na 200 řadách s přeházenými místy, z κ = sousedé proti losům nuly (a).

**Nula.** (a) podobné uspořádané dvojice téže stránky, které sousedy nejsou: obě slova uvnitř řádku, šev druhého slova držený (slovo před ním končí stejnou jednotkou jako první). Drží stránku, slovní zásobu, podobnost a šev, bere pořadí. Losuje se po stránce v počtu sousedních dvojic té stránky, 200 losů. (b) `box.control.seam_shuffle` (slova se stejnou první a poslední jednotkou prohozená ve stránce: šev a stránka drženy), 40 losů; vedle controllerova nula, vnitřní slova řádku zamíchaná (okraje na místě, šev ne).

**Kontrola** (předpověď ve výpisu před rukopisem). Plant stojí na slovech rukopisu zamíchaných `seam_shuffle` po stránce (sousedství pryč, slovník a šev zůstávají). V 1,2 % vnitřních sousedních míst je druhé slovo první slovo znovu s jednou záměnou (od 5 jednotek polovinou dvěma), pak písařské chyby 4 % na jednotku (polovina špatná jednotka, polovina vynechaná). 1,2 % ≈ hrubý přebytek controllera (~230 dvojic v knize), tedy síla, jakou by měl jev, kdyby byl celý z otočení kola.

| | předpověď | výsledek (registrovaný los) | soli 1–5 |
|---|---|---|---|
| POS (+4 po řadě, 204 dvojic) | nejčastější posun 4, z ≥ 4 | posun 4 (podíl 0,289 proti 0,167), z κ +11,39 | +10,52 až +12,98 |
| POS čtvrtinová síla (46 dvojic, jen výpis) | — | z κ +4,91 | — |
| NEG (náhodné záměny, 209 dvojic) | z < 2 | z κ −1,93 | −3,11 až −1,53 |
| rukopis | z < 2, „ne“ | z κ −2,12 | −2,05 až −1,41 |

**Kontrola nejdřív neprošla a nástroj se změnil (zapsáno i ve výpisu, „Changes after a look“).** První rozhodující číslo bylo „největší přebytek jednoho posunu nad nulou (a) proti největšímu v losech nuly“ (z kroku). Registrovaný los NEG prošel (1,0 až 1,4), ale v solích 1–5 neprošel ani jednou (z +2,15 až +8,37). Náhodné záměny vážené četností jednotek se kupí na pár dvojic písmen (`o → y`, `l → e`) a každá změna toho, *která* písmena se zaměňují, vyjde jako přebytek nějakého posunu. Míra tedy neměřila pevný krok. Nahradila ji κ s permutovanou řadou; podobnost, nuly a planty zůstaly. Rukopis byl v tu chvíli už změřený starou mírou (z kroku +2,61 u posunu 11, ne 4). Druhá předpověď pro κ je zapsaná před během κ. Pravidlo verdiktu (z κ ≥ 4 platí, 2 až 4 slabé, < 2 ne = rezerva 2σ baterie) bylo také určeno až po pohledu.

**Výsledek: ne.** Záměny mezi podobnými sousedy nesedí na pevný krok po řadě kola, a to v žádném čtení:

| čtení | podobných sousedů | seam_shuffle | v řádku | κ sousedé | κ nula (a) | z κ | t → k (nula a) |
|---|---|---|---|---|---|---|---|
| canon | 1 899 | 1 609 (z +10,1) | 1 849 (z +1,7) | 0,028 | 0,046 | −2,12 | 71 (88,6) |
| rs_hook | 1 903 | 1 616 (z +10,1) | 1 854 (z +1,7) | 0,027 | 0,045 | −2,03 | 71 (88,8) |
| bench=unit | 1 255 | 1 025 (z +8,6) | 1 172 (z +3,3) | 0,045 | 0,079 | −2,61 | 58 (75,9) |
| ZL všude | 1 902 | 1 612 (z +10,5) | 1 853 (z +1,7) | 0,027 | 0,046 | −2,17 | 71 (88,8) |

- Sousedé jsou po řadě *méně* koherentní než nesousední podobné dvojice téže stránky (z κ −1,4 až −2,6). Entropie posunů 3,66 proti 3,56 bitu v nule (a), nejčastější posun 4 má 0,165 proti 0,188. Dvojice se dvěma a více záměnami na řadě mají všechny posuny stejné v 0,055 (163 dvojic) proti 0,080 v nule (a), zatímco POS dává 0,222.
- Podobných sousedů je víc než po zamíchání stránky (z +10), ale jen o málo víc než po zamíchání uvnitř řádku (z +1,7; v `bench=unit`, nejblíž EVA, z +3,3, jako hrubé číslo controllera). Podobnost slov je věc řádku, ne sousedství. Na kole to znamená, že nastavení drží spíš řádek než krok mezi slovy (hypotéza).
- `t → k` je mezi sousedy 71, pod nulou (a) (88,6) a na úrovni zamíchání v řádku (67,9). Opačný směr `k → t` je 84 proti 59,4 (post hoc, netestováno). Sedí to na I96 (`k` před `t` v řádku), ne na „po t přijde k“.
- RemoteFoxovy příklady z f58r (`eeot[ar] oke[al]`, `oteeos oke[al]`, `qok[al]ee[ar] ot[al]`, `ot[al]or eeeoek[ar]`) se v abecedě kola liší o 3 a více jednotek, takže to podle míry podobní sousedé nejsou. Je to jeho první postřeh, „slovo s t, za ním slovo s k“, který controller hrubě změřil pod nulou (z −2,1). Z f85r1.8 stojí `qoteedy` a `qokeedy` ob slovo (`qoteedy opeesd qokeedy`), ne vedle sebe.

**Nejčastější záměny mezi podobnými sousedy** (abeceda kola: `ee` = `ch`, lavice se znakem `tee` / `kee` / `see`, rodina `a` v hranatých závorkách jako jeden znak; místa řady; sousedé proti nule (a)):

| záměna | místa | posun | sousedé | nula (a) | slova rukopisu |
|---|---|---|---|---|---|
| `k → t` | 7 → 11 | 4 | 84 | 59,4 | `okeeoy oteeol` (f1r.8), `keeoy teeey` (f5r.2), `eekeey seeteey` (f11v.2) |
| `e → k` | 16 → 7 | 8 | 82 | 100,6 | `eeey keey` (f1r.26), `eeol keol` (f2v.6), `eey key` (f4v.14) |
| `t → k` | 11 → 7 | 13 | 71 | 88,6 | `dyteey ykeey` (f14v.3), `eetol eekor` (f17v.13) |
| `o → e` | 1 → 16 | 15 | 65 | 57,7 | `seeol seees` (f3v.3), `deeol deees` (f7v.4) |
| `k → e` | 7 → 16 | 9 | 59 | 66,3 | `kesey eesey` (f8r.20), `okeol teeol` (f17v.16) |
| `e → o` | 16 → 1 | 2 | 58 | 72,5 | `oteey oteos` (f1r.4), `eeeor qoeor` (f3r.19) |
| `e → d` | 16 → 3 | 4 | 56 | 83,1 | `teeey teeody` (f21r.9), `eeey deey` (f31r.11) |
| `d → e` | 3 → 16 | 13 | 48 | 103,7 | `dykeey eekeey` (f7v.3), `ytedy eteey` (f41r.4) |
| `o → l` | 1 → 2 | 1 | 33 | 25,2 | `qokeedy olkeedy` (f75r.39), `qokedy lkedy` (f76r.5) |

Posuny nad nulou (a) (|z| ≥ 2) jsou rozházené po různých dvojicích písmen, nekupí se na jeden krok: posun 1 (`o → l` 33 proti 25,2), posun 11 (`k → o` 13 proti 7,7, `r → y` 7 proti 3,5); pod nulou posun 13 (`d → e`, `t → k`) a 5 (`t → e` 28 proti 47,3). Jeho stránky: f58r 11 podobných sousedních dvojic (posuny 7, 14, 11, každý jednou), f66r 20, f49v 2. Na jedné stránce je to pod mezí rozlišení.

**Meze.**
- Míra vidí jen dvojice, které se liší o 1–2 jednotky. Otočení, které posune *každou* jednotku na řadě, podobné slovo nevyrobí a tenhle test je k němu slepý. Plant předpokládá, že kolo mezi slovy pohne 1–2 jednotkami (doplnila agentka, osa).
- Jeden pevný krok pro celou knihu. Krok měnící se po stránce nebo po dvojici zachytí jen podíl stejných posunů uvnitř dvojice (0,055 proti 0,080, ne), na 163 dvojicích. Krok po stránce zvlášť neměřen.
- Podobnost (1 / 2 editace podle délky), jisté místo `r` = 4, `f`/`p` jedno místo, jedno optimální zarovnání (diagonála od konce) a dvojice čtení s nejmenší vzdáleností jsou volby agentky (osy). Rodina `a`, `s`, `q`, `i`, `n` jsou mimo řadu a jejich záměny (504) posun nemají.
- Plant stojí na slovech rukopisu (realistická slovní zásoba a šev), ne na otevřeném textu pod kolem. Jeho síla je hrubý přebytek controllera; rozlišení míry je kolem 50 dvojic v knize (čtvrtinová síla z +4,9).
- Rozhodující číslo a pravidlo verdiktu jsou určené až po pohledu na rukopis (oddíl Kontrola); stará míra by dala „slabé“ u posunu 11, ne u 4.
- Jen sousedé těsně vedle sebe. Dvojice ob slovo (`qoteedy … qokeedy`, f85r1.8) jsou v nule (a), ne v míře.
- Souvisí s I213 (`neighbour_wheel_steps`, 26. 10., kontrola neprošla): tam záměny jako sousední a protější položky kola proti přeházenému kolu, tady posun po řadě proti přeházené řadě a nesousedům téže stránky.

**Soubory:** [neighbour_swap_steps_run.txt](neighbour_swap_steps_run.txt) (canon, registrovaný los), [neighbour_swap_steps_rs_hook_run.txt](neighbour_swap_steps_rs_hook_run.txt), [neighbour_swap_steps_bench_unit_run.txt](neighbour_swap_steps_bench_unit_run.txt), [neighbour_swap_steps_zl_run.txt](neighbour_swap_steps_zl_run.txt), [neighbour_swap_steps_salts.txt](neighbour_swap_steps_salts.txt) (soli 1–5, stará i nová míra). Lokálně 50 s a ~320 MB na běh.
