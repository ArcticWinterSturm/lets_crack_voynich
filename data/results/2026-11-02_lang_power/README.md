# 2026-11-02 lang_power

```toml
jmeno = "lang_power"
datum = 2026-11-02
co = "Výkonová křivka míry jazyka slepého čtení f58r na samotném otevřeném textu: kolik písmen při jakém podílu správně vrácených písmen q stačí, aby pravý jazyk byl ve 17 třídách řady první ze 75 a nad šumovým dnem"
otazka = "Při kolika písmenech N a jakém q je pravý jazyk první a nad dnem hledání (K = 34 kandidátů jako lamač, K = 10⁴ jako plná vlna), s modely lamače f58r_blind? Stačí jeho stránky, f58r, nebo až kniha?"
mira = "Na oknech textu vynechaného z modelu (N písmen, slova s pravděpodobností 1 − q nahrazená rovnoměrnými písmeny): zisk pravého jazyka nad společným modelem (search.letters_ratio), lift = zisk okna minus zisk jeho nuly (search.lift), z = lift po jazycích normovaný mediánem a MAD liftu na párech nul (jako z po jazycích v f58r_blind_floor); rank pravého ze 75; šumové dno = 95% kvantil maxima přes K kandidátů nejlepší hodnoty přes jazyky na nulách (Gumbel momenty, 300 párů nul na buňku). Bigram (míra lamače) a trigram 17 tříd ze stejné smyčky."
nula = "Písmena okna rozdaná mezi slova, délky slov drží (obdoba paragraph.null_page; řetěz běží přes hranice slov, takže je to permutace písmen okna)."
kontrola = "Held-out text sám (q = 1). Rozbité by bylo: pravý jazyk vede i na rozdaném textu; held-out text je v modelu; malé korpusy vyhrávají dno, protože jsou volnější. Všechny tři vypsané níž."
skript = "scripts/analysis/lang_power.py"
commit = "21e29986"
verdikt = "platí"
vysledek = "Míra, kterou lamač řadí (holý lift, search.lift), pravý jazyk nenajde při žádném N ani q: latina není první ani na 20 000 čistých písmenech, vyhrávají ostré modely (zulu, tibetan, swahili). Z po jazycích ho najde: latina při q 1,0 / 0,8 / 0,6 / 0,4 od 500 / 2 000 / 5 000 / 20 000 písmen s bigramem a od 200 / 1 000 / 1 000 / 2 000 s trigramem (K = 34 i 10⁴). Při q okolo 0,4 až 0,6 (pravé nastavení plantů vrátilo 0,38 a 0,59) nestačí f58r (~450 až 530 písmen) ani jeho stránky (~1 350 až 1 620) s bigramem; s trigramem jeho stránky na hraně, s bigramem až kniha (~42 000 až 50 000)."
fakta = []
soubory = ["lang_power_run.txt", "lang_power_cells.tsv"]
data_v_gitu = true
vyplneno = "ručně (agentka lang_power, 2. 11. 2026)"
```

**Co se dělalo.** Modely lamače `f58r_blind` (75 jazyků, `languages.py`, balík `scripts/f58r_blind_languages.json`) postavené znovu touž smyčkou; bigram se s balíkem shoduje na 5·10⁻⁷ (zaokrouhlení), trigram se počítá ve stejné smyčce. Text vynechaný z modelu: latina Bacon (`latin17.PLANT_TEXT`), ENHG text druhého plantu, jinde celé texty za řezem 300 000 písmen, pak zbytek řezaného textu; až 40 000 písmen. 16 jazyků má korpus v modelu celý (cornish, cuman, friulian, gaelic, gothic, ligurianapoc, lombardapoc, malay, manchu, mnd, mongolian, oldenglish, piedmontese, sardinian, sicilian, turkish): ty jsou přetrénované bez posledních písmen jen tehdy, když jsou pravým jazykem; ostatních 74 a společný model zůstávají modely lamače. Okna: ≤ 20 disjunktních na N (u N 20 000 dvě, u 10 000 čtyři), osa N 200 až 20 000, q 1,0 / 0,8 / 0,6 / 0,4. Lamač nemá rozložení písmen skluzu (skluz písmena nevrací, `core.decode` je schová za délky slov), proto se nahrazuje **rovnoměrně**.

## Kolik písmen (≥ 90 % oken první a nad dnem)

Latina / medián přes jazyky; K = 34 a K = 10⁴ dávají u z skoro totéž (dno z ≈ 4,7 a 7,0).

| kritérium | model | q 1,0 | q 0,8 | q 0,6 | q 0,4 |
|---|---|---|---|---|---|
| z po jazycích (verdikt lamače) | bigram (lamač) | 500 / 1 000 | 2 000 / 2 000 | 5 000 / 5 000 | 20 000 / 5 000 |
| z po jazycích | trigram | 200 / 500 | 1 000 / 500 | 1 000 / 1 000 | 2 000 / 2 000 |
| holý lift (`search.lift`) | bigram (lamač) | nikdy / nikdy | nikdy / nikdy | nikdy / nikdy | nikdy / nikdy |
| holý lift | trigram | 500 / 500 | 1 000 / 500 | 1 000 / 1 000 | 5 000 / 2 000 |
| zisk nad společným modelem | bigram | 1 000 / 500 | 10 000 / 5 000 | nikdy / nikdy | nikdy / nikdy |
| zisk | trigram | 500 / 200 | 1 000 / 500 | nikdy / 5 000 | nikdy / nikdy |

(K = 10⁴; „nikdy“ = ne do 20 000. Kolik jazyků cíle do 20 000 dosáhne: bigram z 53 až 61 ze 74, trigram z 64 až 69.)

- **Holý lift bigramu jazyk neurčuje vůbec**: pravý jazyk je první ve 29 až 43 % oken při každém N, latina v 0 až 5 %; první bývá zulu, tibetan, swahili, chinese. Lift odměňuje model, který na rozdaném textu ztratí nejvíc, tedy ostrý model, ne pravý jazyk. Lamač tak řadí programy v `search.lift`; verdikt `f58r_blind_floor` to opravuje z po jazycích.
- **Zisk** padá s rovnoměrnými písmeny: od q 0,6 vychází záporný pro skoro každý jazyk (společný model je k cizím písmenům nejvolnější), latina při q 0,6 je první v 0 % oken.
- **Jazyk nejblíž směsi** (KL rychlost od společného bigramu): lombardapoc 0,169, lombard 0,170, friulian 0,177, occitan 0,179, italianmed 0,182 bitu na písmeno; latina 0,216 (9. ze 75). Ten shluk se ve 17 třídách mezi sebou nerozliší: lombard bigram z nikdy, trigram z 5 000 při q 1 a pak skáče; occitan trigram z 1 000 / 500 / 2 000 / 20 000; italianmed 10 000 až nikdy. Lombardapoc prohrává s lombard, venetian, northitalian. Rozliší se rodina, ne nářečí.

## Latina podrobně (z po jazycích, K = 10⁴; podíl oken první a nad dnem)

| N | bigram q 1,0 | 0,8 | 0,6 | 0,4 | trigram q 1,0 | 0,8 | 0,6 | 0,4 |
|---|---|---|---|---|---|---|---|---|
| 200 | 0,05 | 0,00 | 0,00 | 0,00 | 0,90 | 0,15 | 0,05 | 0,00 |
| 500 | 1,00 | 0,15 | 0,00 | 0,00 | 1,00 | 0,80 | 0,40 | 0,00 |
| 1 000 | 0,60 | 0,55 | 0,00 | 0,00 | 1,00 | 1,00 | 0,90 | 0,20 |
| 2 000 | 1,00 | 1,00 | 0,45 | 0,00 | 1,00 | 1,00 | 1,00 | 1,00 |
| 5 000 | 1,00 | 1,00 | 1,00 | 0,62 | 1,00 | 1,00 | 1,00 | 1,00 |
| 10 000 | 1,00 | 1,00 | 1,00 | 0,25 | 1,00 | 1,00 | 1,00 | 1,00 |
| 20 000 | 1,00 | 1,00 | 1,00 | 1,00 | 1,00 | 1,00 | 1,00 | 1,00 |

Bigram z při N 1 000 a q 1: v 8 z 20 oken je první italian (příbuzný jazyk, z obou nad dnem).

**Okno plantu I257.** 193 písmen latinského plantu (Bacon od písmene 2 000) dá latině +3,0 bitu, rank 1; 100 oken po 193 písmenech dál z téhož textu: medián +31,9, 10. až 90. percentil +14,2 až +49,8, rank 1 v 99 %. +3,0 je spodní ocas, ne typická hodnota. Dno zisku pro K = 10⁴ je při N 200 ale +62 bitu, takže i typické okno odstavce leží pod ním.

## Kolik textu máme (text odstavců)

Písmena odhadem 1,19 až 1,43 na slovo (dva planty f58r.1: 161 a 193 písmen na 135 slov).

| co | odstavců | slov | písmen odhadem |
|---|---|---|---|
| f49v (jeho čtení) | 3 (49, 20, 63) | 132 | 157 až 189 |
| f66r (jeho čtení) | 5 (56, 56, 36, 28, 111) | 287 | 342 až 410 |
| f58r (jeho čtení) | 3 (135, 94, 144) | 373 | 445 až 533 |
| f85r1 (jeho čtení) | 9 (61, 35, 64, 25, 28, 26, 22, 34, 48) | 343 | 409 až 490 |
| jeho přečtené stránky dohromady | 20 | 1 135 | 1 354 až 1 623 |
| f85r2 (ZL; v `READ_BY_REMOTEFOX` není, jen šablona) | 4 (19, 27, 26, 36) | 108 | 129 až 154 |
| celá kniha (jeho čtení kde je, jinde ZL přes kanon) | 750 na 207 stránkách, medián 39 slov | 35 048 | 41 798 až 50 106 |
| celá kniha (ZL přes kanon) | 750 | 35 075 | 41 830 až 50 144 |

## Kontrola

- **Held-out není v modelu:** smyčka postaví všech 75 modelů balíku znovu (rozdíl 5·10⁻⁷), held-out jsou písmena, která ta smyčka nečte. Zisk na písmeno pravého jazyka na 5 000 trénovaných minus 5 000 vynechaných písmenech: medián −0,003 bitu (73 jazyků, rozsah −0,30 až +0,31); latina +0,209 proti +0,178.
- **Pravý jazyk na rozdaném textu:** vede podle zisku v 13 až 18 % oken (bigram) a 3 až 6 % (trigram); je to složení písmen. Holý zisk ho proto má v sobě, lift a z ho odečítají.
- **Malé korpusy na dně:** dno zisku trigramu vyhrávají piedmontese 0,455 a cuman 0,426 (modely z 20 000 písmen; Spearman podílu výher proti písmenům modelu −0,27), dno zisku bigramu oldenglish 0,351 (−0,10). Dno liftu vyhrávají naopak velké ostré modely (+0,35 / +0,39). Dno z je rovné (romansh 0,027 nejvíc při rovnoměrném 0,013; Spearman +0,02 / 0,00): z jako jediné kritérium projde všemi třemi.

**Meze:** Okno = souvislý otevřený text, ne čtení VM: skutečný lamač vrací méně písmen než otevřený text (plant 145 ze 193) a skluzy přeruší řetěz. Nahrazení je rovnoměrné; skutečná chybná písmena jsou nejlepší cesta pod společným modelem (I257: latina −45 bitů při 0,378 vrácených), takže zisk na skutečném čtení bude spíš horší. Dno je z párů nul téhož okna, ne ze čtení špatných programů; z se normuje přes páry nul, ne přes rodinu programů. Pravý kandidát se srovnává s dnem sám, ne jako maximum přes 34 kandidátů. Velká N mají málo oken (20 000: 2, 10 000: 4), podíly tam skáčou po 0,25 až 0,5. U 16 přetrénovaných jazyků je model pravého jazyka menší než u lamače (cuman a piedmontese mají held-out 1 252 a 0 písmen, chybí ve velkých N). Ve výpisu u výher dna stojí u přetrénovaných jazyků písmena přetrénovaného modelu, dno ale počítá s modely balíku. Písmena na slovo jsou odhad ze dvou plantů jednoho odstavce.

**Soubory:** `lang_power_run.txt` (výpis: held-out po jazycích, kontroly, tabulky po kritériích, kolik textu), `lang_power_cells.tsv` (jazyk × N × q: medián, rank, podíl prvních, dna K 34 a 10⁴, podíl nalezených, pro bigram a trigram × zisk, lift, z). Skript `scripts/analysis/lang_power.py`, test `tests/test_lang_power.py`. Běh 6 min 38 s na jednom jádře (aarch64), špička 307 MB.
