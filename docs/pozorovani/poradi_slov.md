# Pořadí slov ve Voynichově rukopisu: slovo neříká sousedovi nic

*Writeup, 30. 9. 2026. Přepis ZL3b (EVA, sloučené volné varianty), dobové korpusy v `data/period`. Skripty: `lexical_share.py`, `order_null.py`, `lm_gain.py`, `lm_scan.py`, `class_search.py`. Čísla v `log.md`, literatura v `word_order_literature.md`.*

## Shrnutí

Jazykový model trénovaný na polovině textu a testovaný na druhé: když ke třídě předchozího slova (jeho poslední znak a první znak po předponě) přidáme i to, **které** slovo to bylo, předpověď dalšího slova se u Voynichu zlepší o 0,003–0,005 bitu. U 412 dobových textů je to 0,031–0,67 bitu, medián 0,24. Voynich je tedy desetkrát pod nejnižším skutečným textem.

Nejde o nový objev: podobně měřili [Reddy & Knight (2011)](../reserse/word_order_literature.md#reddy-knight-2011-v) a [Rozanova & Temerev (2026)](../reserse/word_order_literature.md#rozanova-temerev-2026-nejblizsi-prakticky-totozny-nalez-v). Přidáváme přísnější provedení a hlavně kalibrace, které říkají, **co z toho plyne a co ne**.

## 1. Rozklad vazby sousedů

Vzájemná informace předchozího slova a dalšího slova se dá rozložit na dvě části. Jedna je informace o tom, jak další slovo začíná. Druhá je informace o tom, které slovo to je. Tu druhou očišťujeme od tématu (slova ob dvě):

| | slovní vazba nad tématem (mbit) | hranice poslední→první znak |
|---|---|---|
| Voynich B / A | 14 / 21 | 245 / 132 |
| jazyky (vzorky) | 57–195 | 19–85 |
| jazyky bez funkčních slov | −10–33 | 11–33 |
| jednotlivé texty (herbáře, kuchařky, verše, hebrejština, arabština) | 43–376 | |

Voynich B má skoro celou vazbu sousedů na hranici. Pravidlo `qo-/ok-` z ní vysvětlí čtvrtinu. Zbytek je volba třídy slova podle konce předchozího: po `-n` přichází `ch-`, po `-y` spíš ne.

## 2. Held-out jazykový model

[Zisk slovního bigramu](../archiv/EXPERIMENTY_do_2026-10-29.md#pomaha-predchozi-slovo-hadat-dalsi-zisk-slova) nad třídním bigramem (bity na slovo):

- Voynich B 0,005, A 0,003. Když se předchozí slovo redukuje na jádro a konec, vychází 0,008 / 0,005. Když se na jádra redukuje i cíl, 0,001.
- 412 dobových textů (≥ 12k slov): minimum 0,031 (latinský *Philobiblon*). Nejníž leží raně novohornoněmecké verše s rozkolísaným pravopisem. Mezi texty se stejně chudým slovníkem (unigram < 10 bitů) je minimum 0,054.
- Souhláskové kostry jednotlivých textů: 0,13–0,32.
- Velikost vzorku to nevysvětlí: *Aldobrandino* má stejně malý trénink jako Voynich A a zisk 0,62.

## 3. Co z toho plyne — kalibrace

| model | zisk slova |
|---|---|
| [opisovací generátor (Timm & Schinner)](../archiv/EXPERIMENTY_do_2026-10-29.md#opisovani-s-obmenou-timm-schinner) | 0,000 |
| **písmeno italského textu → náhodně vybrané voynichovské slovo z „jeho“ sady** | **0,011** |
| totéž se zamíchanými písmeny | 0,000 |
| italský text, každé slovo v k náhodných zápisech (k = 2 / 4 / 8) | 0,19 / 0,055 / 0,012 |

**Závěr:** voynichovské slovo **není slovo otevřeného textu**. To vylučuje přirozený jazyk zapsaný vlastním písmem i každou šifru, která zachovává slova: záměnu písmen, kódovou knihu, zkratky i slabiky zapsané 1:1. Záchrana přes volné varianty zápisu by potřebovala asi 8 zápisů na slovo. Výchozí jazyk by pak měl kolem 6,8 bitu na slovo, což je chudší než kterýkoli skutečný text.

**Nerozliší to:** nesmysl od šifry, kde slovo nese menší jednotku (písmeno) plus náhodnou výplň. [Hledání nejlepšího rozdělení slov do tříd](../archiv/EXPERIMENTY_do_2026-10-29.md#hledani-skrytych-trid-slov) (výměnný algoritmus) má na takové šifře tak malou sílu, že simulace (0,045) i Voynich B (0,046) vycházejí stejně.

## 3b. Přímý útok na šifru „písmeno na slovo“

HMM se skrytými stavy = písmena, s přechody pevně z bigramů písmen šesti jazyků (s mezerou jako písmenem i bez ní). Emise P(slovo | písmeno) se učí EM na sudých odstavcích, hodnotí se na lichých. Srovnává se se stejným textem zamíchaným v odstavcích.

| text | skutečný − zamíchaný (bity/slovo) |
|---|---|
| simulovaná šifra, italština pod ní | italština **+0,28**, ostatní jazyky +0,11 až +0,21 |
| Voynich B | +0,01 až +0,07 (žádný jazyk nevede) |
| Voynich A | −0,02 až +0,08 |

Na simulaci útok najde správný jazyk. Ve Voynichu není skrytý řetězec písmen o síle přirozeného jazyka ani pro nesprávný jazyk. Varianta (b) s písmenem na slovo je tím silně oslabená.

## 4. Opakování ob jedno slovo

Voynich B [opakuje slovo ob jedno](../archiv/EXPERIMENTY_do_2026-10-29.md#opakovani-slova-ob-jedno-aba) (`chedy qokain chedy`) 2,6× častěji, než by dal řetězec prvního řádu. U A je to 1,9×. Jazyky mají 0,5–1,15, simulovaná šifra 0,8 a opisovací generátor 49. Opisovací generátor je tím vyloučený i z druhé strany (zarovnaná opakování 4–6× na všech vzdálenostech, Voynich jen na vzdálenosti 2).

## 5. Popisky

[87 % z 1029 popisků je jednoslovných](../archiv/EXPERIMENTY_do_2026-10-29.md#jsou-popisky-jedno-slovo). Kdyby slovo neslo slabiku, jméno rostliny nebo hvězdy by mělo jednu slabiku. Kdyby neslo písmeno, popisky by musely být klíčová písmena odkazující do textu.

## Dopad na dosavadní hypotézu

[Italská obdoba hláskového spojování](hranice_slov.md#6-italska-obdoba) (`writeup_sandhi.md`) předpokládala, že voynichovská slova jsou slova. Tenhle výsledek to vylučuje. Pravidlo na hranici slov je tedy buď konvence zápisu (šifry nebo generátoru), nebo spojování přes hranice jednotek, které nejsou slovy jazyka. Jako doklad konkrétního jazyka ztrácí váhu.

## Literatura

- Reddy, S. & Knight, K. (2011): What we know about the Voynich manuscript. ACL LaTeCH workshop. Kontext předchozího slova zlepší predikci VMS B o 8,85 %, angličtiny o 151 %.
- Rozanova, L. & Temerev, A. (2026): arXiv 2608.17096. Token→token MI přibližně nulová, hrana last→first 0,197 bitu.
- Gaskell, D. & Bowern, C. (2022): lidský „gibberish“ (CEUR 3313). Slovní bigramy neměřili a jejich vzorky jsou na tento test krátké.
