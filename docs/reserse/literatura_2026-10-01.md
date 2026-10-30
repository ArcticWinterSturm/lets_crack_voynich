# Rešerše literatury k našim nálezům (1. 10. 2026)

Značení: **[V]** = primární zdroj jsem stáhl (curl, surový HTML/PDF → text) a přečetl příslušnou pasáž; **[V-sek]** = přečteno jen jako citace v jiném [V] zdroji; **[S]** = druhotný zdroj, výtah vyhledávače nebo příspěvek na fóru, který jen odkazuje jinam; **[?]** = z paměti, neověřeno.
Fórum voynich.ninja skrývá nepřihlášeným odkazy a přílohy (grafy, PDF) — čísla z příspěvků jsou [V], ale přílohy jsem neviděl.
Nedostupné: nsa.gov (Tiltman 1967, D'Imperio 1978 → 403), Medium (Edwards → 403), Davis 2020 v Manuscript Studies (paywall, nezkoušeno). WebFetch jsem pro čísla nepoužil, všechno citované je ze surového textu.

Čísla FAKTA.md, o která jde: H3–H10, G5–G7, E11, I2, I9, oddíl M.

---

## 1. Arch (bifolio) jako jednotka textu

### Co je publikováno

**Layfield & Davis 2026b**, "Singulion Structure and the Voynich Manuscript", Digital Medievalist 19 (online 10. 7. 2026), doi:10.4000/16k0a, https://journals.openedition.org/digitalmedievalist/2331 **[V, celý text]**. Nejbližší prior art, prakticky náš H5.
- Metoda: LSA (TF-IDF, SVD, k = 75, „dokumenty" po 40 slovech), ZL 2a, cosine mezi celými stránkami; tři vztahy: *confoliate* (recto/verso listu), *facing* (protilehlé strany v dnešní vazbě), *conjoint* (vnitřní strany téhož archu). Kontroly: Aberdeen Bestiary, Speculum Humanae Salvationis.
- Table 8 (průměr na kvír, confoliate / facing / conjoint):

  | kvír | confoliate | facing | conjoint |
  |---|---|---|---|
  | 1 (herbář) | 0,266 | 0,246 | 0,399 |
  | 2 | 0,273 | 0,301 | 0,206 |
  | 3 | 0,276 | 0,268 | 0,394 |
  | 4 | 0,320 | 0,201 | 0,296 |
  | 5 | 0,403 | 0,339 | 0,430 |
  | 6 | 0,355 | 0,166 | 0,448 |
  | 7 | 0,326 | 0,138 | 0,336 |
  | 13 (lázně) | 0,530 | 0,460 | 0,603 |
  | 20 (hvězdy) | 0,568 | 0,438 | 0,600 |

- Table 10 (celek): Voynich confoliate 0,383 / facing 0,298 / conjoint 0,433; Aberdeen 0,428 / 0,398 / 0,207; Speculum 0,398 / 0,398 / 0,277. Table 11 (p): Voynich conf/facing 0,005, conf/conj 0,168, facing/conj 0,000.
- Doslova: „For the Voynich, however, it is the facing score that tends to be the lowest of the three while the confoliate and conjoint scores are higher."
- Závěr autorů: rukopis byl zamýšlen jako hromádka nesešitých „singulionů"; pokus o rekonstrukci pořadí vyčerpáním permutací (maximalizace facing skóre): lázně 77|82, 78|81, 75|84, 76|83, 79|80 (0,461 → 0,517), hvězdy 105|114, 104|115, 106|113, 107|112, 108|111, 103|116 (0,438 → 0,526). **Herbář z přeřazování vyřadili** („each page is a distinct botanical topic").
- Rozpor uvnitř jejich vlastní prezentace: Davis na fóru (13. 12. 2025, vlákno 5131) píše „We did NOT find that correlation across conjoint bifolia in the herbal section" [V, fórum], ale Table 8 ji v kvírech 1, 3, 5, 6, 7 ukazuje (opačně jen kvír 2, nerozhodně kvír 4).

**Layfield & Davis 2026a**, "The Application of Latent Semantic Analysis to the Voynich Manuscript", Digital Humanities Quarterly 20(1), https://dhq.digitalhumanities.org/vol/20/1/000857/000857.html **[V, pasáže o A/B a koherenci]**. Průměrné skóre na přechodech A→B 0,206, B→B 0,332; 77 % nejnižších 5 % skóre jsou přechody herbář→herbář na zlomu stránky.

**Timm 2026**, "The Singulion and the Sequence: A Methodological Review of Layfield and Davis 2026" **[S — četl jsem jen abstrakt a autorovy odpovědi ve vlákně https://www.voynich.ninja/thread-5911.html; PDF je za přihlášením]**. Abstrakt: „The empirical core of the first hypothesis, an elevated textual similarity within physical bifolia, is real and independently confirmed. The reading-order interpretation built upon it, however, is underdetermined by the data" a „page-to-page similarity reflects proximity of production rather than continuity of meaning" — to je přesně výklad našich H6/H10. Ve vlákně [V]: „Pages on the same bifolium share vocabulary characteristics that they do not share with pages on other bifolia — even adjacent ones in the same quire"; příklad EVA `m` v kvírech 1–3 (archy 3|6 a 17|24 hodně, 2|7 a 20|21 vůbec). Zkratka **BAAFU** („Bifolio As A Functional Unit") podle Timma z prosince 2022 [S].

**Teddington 1998** (zápis ze setkání, 21. 6. 1998), https://www.voynich.nu/extra/teddington.html **[V]**: „The order in which the pages are bound may not be the order in which they were written, causing statistically dissimilar material to be brought together. Individual bifolios are relatively homogeneous. (see René's bigram data plots)" a „Analysis should be done on 'bifolio' order (i.e. take four pages at a time)."

**Stolfi 1999**, Notes 052 „Reordering the biological pages by shared key words" a 053 „Reordering the pages by word and element frequencies", https://www.ic.unicamp.br/~stolfi/voynich/Notes/053/Note-053.txt **[V 053 celé, 052 jen grep]**. První publikovaný pokus o rekonstrukci pořadí z textové statistiky: vektor četností slov na list/arch, čtverec euklidovské vzdálenosti, vyčerpání fyzicky možných vazeb pro 5 archů lázní. Věta k matici z 10 nejčastějších slov: „According to this matrix, the two halves of each bifolio are more similar to each other than to other folios. The only exception is bifolio A." Odkazuje na totéž od Zandbergena a Landiniho na digrafech (Teddington).

**Zandbergen** (voynich.nu) **[V]**:
- https://www.voynich.nu/origin.html : „There is every reason to believe that the Voynich MS was basically produced bifolio per bifolio (or foldout folio), as the properties discovered by Currier (different hands and different text statistics throughout the MS) are generally consistent for each bifolio."
- https://www.voynich.nu/extra/sp_origin.html : „The interesting task of identifying the original page order has not been completed, and has mainly been driven by Nick Pelling."
- https://www.voynich.nu/extra/rz_lang.html (2024): „The herbal pages classified by Currier as A language, that appear near the pharmaceutical pages towards the end of the MS, have been grouped together with the pharmceutical pages, because it was already known from earlier experiments that their text properties are more similar to those of the pharmaceutical pages." — **to je náš H6**. Čísla: bigram `eo` ve 4,89 % slov raného herbáře A, ve 24,66 % slov skupiny „pharma text + late herbal-A". Dále: „the old observation after Currier's work, that all four (or more) pages in a bifolio tend to be classified the same, still largely holds, but there are plenty of exceptions."
- https://www.voynich.nu/extra/curabcd.html (2019): kód `hp` = 10 stránek herbáře A mezi farmacií; dialekt „Ap mostly used in the Pharma section, but also in some of the higher-numbered Herbal-A pages".
- https://www.voynich.nu/extra/lang.html (1997–98): ve hvězdách (Q20) tři archy (ff. 103, 107, 108, 111, 112, 116) v dialektu „Bio-B", druhé tři jinak.

**Currier 1976** (přepis https://www.voynich.nu/extra/curr_main.html) **[V]**: jazyk a ruka jdou spolu po foliích; představa „one man took one off and did his thing, in his own language". Slovo „bifolio" v přepisu nepadne; L&D připisují pozorování „each of the scribes consistently wrote both sides of any particular page" D'Imperio 1978, s. 45 [V-sek].

**Davis 2022**, "Voynich Paleography", CEUR-WS 3313 keynote2, https://ceur-ws.org/Vol-3313/keynote2.pdf **[V]**: „the scribal work in the botanical section varies by bifolia – not by page, text, or quire. This is utterly atypical and provides additional evidence that the current sequence of bifolia is not original." O Q15: vnější foldout „a series of botanical pages that would seem to have been intended for the first section" — tedy podle obrázků by patřil do herbáře; podle textu (Zandbergen, my) jde s farmacií. **Davis 2020** (Manuscript Studies 5(1):164–180) [S]: 5 písařů, s výjimkou 57|66 a 85|86 píše každý arch jeden písař [V-sek přes L&D].

**Timm 2014**, arXiv:1407.6639, s. 17 **[V]**: „For the glyph groups which occur seven or eight times, this happens more often on subsequent sheets (37 times) than on the front- and back of a page (5 times)." Pozor: příklad `qodal` na f51v, f52r, f53v, f54v ukazuje, že „sheets" tu jsou po sobě jdoucí *listy*, ne archy; Timm to v roce 2026 cituje jako doklad pro arch — to z textu 2014 neplyne.

**Sterneck, Polish & Bowern 2021**, arXiv:2107.02858 **[V, celé]**: LDA/LSA/NMF po stránkách (Takahashi), MCA proti písaři, jazyku, sekci. Závěr: „computationally derived clusters match closely to a conjunction of scribe and subject matter"; „scribe, NMF topic, and Currier language are not the same". **Arch ani kvír netestují** (číslo kvíru je jen sloupec v tabulce). Jediná ozvěna H6: po vyřazení 7 krátkých herbářových stránek (mj. f65r, f65v, f90r2) se herbář a recepty oddělí → „those seven folios provide some link … between recipes and botanicals".

**Fórum, nezávislá potvrzení** [V, příspěvky bez příloh]: nablator (14. 12. 2025, vlákno 5131) — Jaccard slovníku stránek Q20: 4 z 10 verz nejsou blíž svému conjoint rectu než následujícímu; dashstofsk (26. 2. 2026) — Q13 a Q20 „written sheet-by-sheet", rysy: častá slova, předpony, přípony, páry znaků, slova s gallows, jednorázová slova; Stolfi (18. 9. 2026): „I am satisfied that the Scribe penned the book bifolio by bifolio." Bunn, https://julianbunn.org/Voynich/Folios_Similarities.htm [V]: Jaccard slovníku všech stránek, nejpodobnější f1v je f24r (bez rozboru po arších).

**Pelling**: 2013, https://ciphermysteries.com/2013/05/30/evidence-of-bifolio-reordering-in-the-voynich-manuscript [V] — kodikologické důkazy přeřazení (kresby přes hřbet, čísla kvírů, trhliny pergamenu), ne textové; *Curse of the Voynich* 2006 [V-sek]. K L&D: „rests on a wobbly foundation of text similarity metrics" (https://ciphermysteries.com/2025/10/11/lisa-fagin-davis-the-materiality-of-the-voynich-manuscript) [V].

Nenašel jsem nic od Emmy May Smith, Marca Ponziho, Koena Gheuense ani Feastera přímo o podobnosti po arších; Wladimir D (šití kvírů, „foreign bifolio" v Q2) jen [S, fórum].

### Verdikt
**Známé.** Podobnost textu uvnitř archu je publikovaná (Teddington 1998, Stolfi 1999, Zandbergen, Layfield & Davis 2026, Timm 2026) a „pozdní herbář A jde s farmacií" taky (Zandbergen 2019/2024). Rekonstrukce pořadí z textu: Stolfi 1999 (lázně), L&D 2026 (lázně, hvězdy). **U nás částečně nové:** (a) herbář A zvlášť se třemi vztahy měřenými na koncovkách/předponách a vzácném slovníku místo LSA a s p-hodnotami — L&D herbář odsunuli a Davis tvrdí, že tam efekt není; (b) H10 (žádný drift v pořadí čtení) jako přímé měření; (c) H9 (které pravopisné volby jdou s archem).

---

## 2. Kontinuum mezi A a B

### Co je publikováno
- **Currier 1976** [V]: už on má mezistupně — astro „mostly A but without some of the more pronounced A features", recepty „modified B (i.e., contains certain A characteristics)". Rozlišovací znaky (a)–(f); glyfy v HTML přepisu vypadly, podle Zandbergena [V] a Davis 2022 [V] jde o: koncové `-dy` (B), `chol`/`chor` (A), počáteční `cth` (A), „unattached finals" (B); ostatní dvě položky [?].
- **Teddington 1998** [V]: „if pages are reordered a bit, the change in characteristics from A to B are a continuous trend"; námitka Roea: dva elipsoidy promítnuté tak, že se konce překrývají; Zandbergen: „the N-space clouds are not separated in any dimension".
- **Zandbergen 2019**, curabcd.html [V]: vektory 355 bigramů na stránku, postupná ortogonalizace. „…his criteria for distinguishing the languages did not allow him to see that the overall statistics demonstrate that there is a continuum, and the other (not herbal) pages actually 'bridge the gap'." První osa míří od lázní k herbáři A (rms 0,051). „The 'bridging' between the two languages is located exclusively on the foldout pages."
- **Zandbergen 2024**, rz_lang.html [V]: jazyk C (astro/kosmo/zodiak) jako mezistupeň. Podíl slov s `ed`: raný herbář A 0,10 %, farmacie 0,56 %, zodiak 6,49 %, kosmo 8,22 %, herbář B 16,46 %, Q20 17,69 / 20,61 %, lázně 27,94 %. Řada „chol, cheol, cheody, chedy". Slova na `q-`: herbář A 9,15 %, lázně 24,35 %, zodiak 1,41 %. `qol` hlavně v lázních (1,6 % slov). Odkaz na **Guy 1997** (Cryptologia): jeden znak v A systematicky tam, kde jiný v B [V-sek; glyfy v HTML vypadly, `o` ↔ `e` je můj odhad z navazující řady chol → chedy, ověřit] — to by byl náš H1 (`chol` ↔ `chedy`).
- **Timm 2014** [V]: `chody`/`shody` v A proti `chedy` v B, obecně `od` ↔ `ed`; „the pages using Currier B were written after the pages in Currier A". **Timm & Schinner 2020**: cosine mezi všemi páry stránek, „no sudden transition … gradual evolution" [V-sek přes L&D 2026a].
- **Parisel 2026b**, arXiv:2604.25979v2 [V, celé]: proti čistému kontinuu. Beta-Binomial směs na 11 poměrech párů znaků volí k = 2 (BIC), 89,2 % přesnost; ale A/B vysvětlí jen 29,3 % rozptylu mezi folii. Rozklad: (1) **diskrétní** přepínač `cho`/`che` na folio (195 ze 197 folií jednoznačně, p₁ = 0,682, p₀ = 0,160, bimodalita 0,661, drží i uvnitř herbáře), (2) šablony slov (`chXdy`, `shXdy` přepínatelné; `chXl`, `chXey`, `chXol` pevné), (3) **spojitý** gradient `d/l`, na přepínači nezávislý (r = −0,016). Cramérovo V: d/l 0,375, or/ar 0,337, s/r 0,228, e/ee 0,203, ol/al 0,147, y/dy 0,056. `qo-` netestuje.
- **Layfield & Davis 2026a** [V]: přechod A→B „very abrupt".
- **Bowern & Lindemann 2021** [V]: v B je `qo-` asi 2× a `-dy` asi 3× častější; po smazání obou je h2 A i B skoro stejné (2,23 / 2,24).
- **Lindemann 2022**, CEUR-WS 3313 paper9 [V, závěr]: A je morfologicky složitější než B (MATTR/MCW).
- **Zattera 2022** [V]: A a B jsou „only major divisions" mezi nejméně pěti „jazyky".
- Donald Fisk, PCA „caterpillar-shaped cloud" [S, zmínka ve vlákně 5751].

### Verdikt
**Známé.** Plynulost i mezistupně jsou u Zandbergena od 1998, všechny naše rysy jsou pojmenované (`-edy`/`ed`, `qo-`, `-ol/-or` proti `-al/-ar`, `chol` ↔ `chedy`; `lk` jsem ve čtených zdrojích nenašel [?]). **Pozor na konflikt:** náš H7 („hlavní je plynulý přechod") stojí proti Pariselovu [diskrétnímu přepínači](../archiv/EXPERIMENTY_do_2026-10-29.md#je-prechod-a-b-plynuly-nebo-skokovy-prepinac-cho-che) `cho/che` a strmému skoku u L&D; u nás nové je nanejvýš kvantifikace „1. osa 52 %, 35× nad šum" a H2 (A–B menší než kolísání uvnitř A).

---

## 3. „Slova stavěná jako slabiky / jako čísla"

### (a) Stolfi
- **„The Generalized Chinese Theory"**, 23. 11. 1997, https://www.ic.unicamp.br/~stolfi/voynich/00-EXPORT/97-11-23-tonal/ [V]: předpona = tón (asi 4), midfix = počáteční souhláska (24), přípona = finála (30); sám uvádí problémy (víceznakové midfixy, dlouhý chvost vzácných přípon, „unifixy" bez souhlásky).
- **Prefix-midfix-suffix** (1997), https://www.voynich.nu/hist/stolfi/prefix-midfix-suffix.html [V]; **OKOKOKO**; **„A grammar for Voynichese words"** (2000), https://www.voynich.nu/hist/stolfi/grammar.html [V]: crust–mantle–core; „normal words account for over 88% of all label tokens, and over 96.5% of all the tokens".
- **„On the VMS Word Length Distribution"**, 23. 12. 2000, https://www.voynich.nu/hist/stolfi/word-length-distr.html [V]: délky typů slov = binomické rozdělení pro 9 hodů mincí posunuté o 1, střed 5,5. „…all these hints point towards Voynichese words being 'numbers' rather than linguistic entities. Therefore, the encoding is probably a codebook-based cipher." Vlastní námitka: „such a system would have been extremely slow to write and read". Tamtéž: přítomnost gallows a přítomnost „bench" ve slově jsou obě asi 50 % a navzájem nezávislé.
- **„Chinese Theory Redux"**, 18. 1. 2002, https://www.ic.unicamp.br/~stolfi/voynich/00-EXPORT/02-01-18-chinese-redux/ [V]: po měření na vietnamštině (VIQR), pinyinu a tibetštině (35 027 tokenů; typů 6 525 Voynich, 1 706 vietnamština): „the East Asian monosyllabic languages *do* have symmetric, binomial-like word length distributions, just like Roman numerals"; vysvětlení sloty: „almost all scripts follow the model of Roman numerals, where one value for each slot is assigned as 'default' and not written". Jediné kvantitativní srovnání je délka slova.
- **Note 002** „Transforming Chinese into Voynichese" [V]: párování četností složek pinyinu a Voynichu nevyšlo — „That's no good", „Suggestive, but not really a match", „We can't get a god match". **Note 111** [V]: délky slotů vietnamské slabiky.

### (b) Slova jako čísla / kódová kniha
- **Tiltman 1967** [V-sek, citát u Zandbergena, https://www.voynich.nu/a3_para.html]: Peter Long navrhl, že skupiny s `a…` jsou římské číslice (`iij`, `xxv`); Tiltman: „it produces many impossible ones".
- **Currier 1976** [V]: opakované skupiny „would have to be numbers"; hranová vazba by šla vysvětlit, kdyby „slova" byla „syllables, letters, even digits"; D'Imperio tamtéž: kód nebo syntetický jazyk, kde se skupiny z jedné části kódu pojí se skupinami z jiné.
- **Friedman** (syntetický jazyk), **Brumbaugh** (písmena → číslice 0–9 → znaky) [V-sek, https://www.voynich.nu/solvers.html]: Brumbaughův výstup „very far from convincing".
- Fórum: Anton, „Any chance for nomenclator?" (25. 2. 2023, vlákno 3956) [V]: ~8 100 typů → nomenklátor o 16 200 položkách ≈ 49 stran; „Voynichese is a numeric cipher?" (4. 6. 2026, vlákno 5798, 23 stran) [V jen úvod].
- **Proti:** Reddy & Knight 2011 [V]: čtení „syllables or digits" je „unlikely given the rarity of repeated sequences"; Stolfi sám (pomalost); Zandbergen 2026 o popiscích (viz 6) — generátor/kód by potřeboval zvláštní pravidla pro popisky.

### (c) Sloty
- **Zattera 2022**, CEUR-WS 3313 paper10, https://ceur-ws.org/Vol-3313/paper10.pdf [V]: 12 slotů; „regular" 27 114 tokenů (86,6 %) = 2 617 typů (51,3 %); „separable" 3 249 tokenů (10,4 %); „unstructured" 954 (3,0 %); jeho formální gramatika 62 % tokenů. Závěr: „Since no natural language exhibits such a slot structure, any simple substitution cypher … should at this point be clearly ruled out." — netestováno na slabičných přepisech; Stolfi 2002 tvrdí opak.
- Starší sloty: ThomasCoon (voynich.ninja, 30. 10. 2016), Zandbergen 2021 (Ruggova mřížka jako slotová abeceda) [V-sek, a3_para.html].

### Slabiková hypotéza — co mluví proti
- **Rozanova & Temerev 2026**, arXiv:2608.17096, §3.10 „A token is not a syllable" + Table 12 [V]: pinyin Bencao Beiyao a Tří říší při 10 729 tokenech má 335–749 typů a 10–20 % hapaxů; Currier A 3 343 typů a 72,2 % hapaxů; pořadí sousedních tokenů 5,2–6,4 % entropie proti −0,5 / +0,4 %. „A syllabary is a closed inventory whose syllables carry sequential structure; Voynich tokens are neither closed nor sequentially constrained."
- **Reddy & Knight 2011** [V]: binomické délky mají i arabština (Buckwalter) a angličtina bez samohlásek → abjad; předvídatelnost písmen „similarly to Pinyin". Zandbergen (a4_word.html) [V]: texty bez samohlásek mají entropii mnohem vyšší než Voynich.

### Verdikt
**Známé.** „Slovo = slabika se sloty" je Stolfi 1997–2002, „jako římské číslice / kódová kniha" Tiltman 1967 a Stolfi 2000, sloty Zattera 2022. Náš G5 a [oddíl M](../FAKTA.md#m-sito-faktu-scripts-archive-facts-py-tests-archive-test-facts-py) („do rozsahu se dostane jen klasická čínština v pinyinu") je kvantitativní **replikace Stolfiho 2002 jinou mírou** a musí se uvádět s protiargumentem R&T (uzavřený inventář, pořadí) — ten ostatně náš oddíl M potvrzuje („čínština … žádný šev a silnou návaznost"). **U nás nové:** šíře srovnání (503 textů, 84 skupin) a míry koncovek; samotná teze ne.

---

## 4. Málo koncovek × každý kmen bere skoro všechny

### Co je publikováno
- **Tiltman 1967** [V-sek, Zandbergen a3_para.html]: tabulka „roots" × „suffixes"; „Every combination of a 'root' and a 'suffix' gives a valid word" (272 slov); „each of these combinations … has its own characteristic frequency which it maintains throughout the MS and independent of context". To je kvalitativně náš G5.
- **Stolfi 1997** (PMS) [V]: lázně, 4 666 slov s tvrdým jádrem: přípony `-dy` 1 728, `-y` 1 239, `-aiin` 422, `-al` 254, `-ol` 245, `-ar` 157, `-ain` 86, `-or` 66 (prvních osm = 90 %); předpony: prázdná 1 859, `qo-` 1 296, `o-` 607, `ol-` 255, `l-` 209. Počet konců na kmen neuvádí.
- **Reddy & Knight 2011**, §4.3 [V]: Linguistica (MDL), „signatures" = množiny afixů sdílené stejnými kmeny; bez čísel o počtu koncovek.
- **Bowern & Lindemann 2021**, §3.2 [V]: tři pole; přípony `-y -dy -l -r -m -iin -in`; pole jsou zdrojem nízké h2.
- **Lindemann 2022** [V]: MATTR/MCW → „middle range of morphological complexity", mezi románskými/germánskými a semitskými/slovanskými; vylučuje turkické, filipínské, nejspíš uralské a keltské.
- Bunn, „Prefix Stem and Suffix Analysis", https://julianbunn.org/Voynich/Voynich_PSS_Analysis.htm [V]: top 10 přípon herbáře a receptů (v obou vede `y` ~0,11), srovnání s latinou (Augustin).
- Emma May Smith, „[ey] and [dy] Feature Patterns" (vlákno 4340) [S, nečteno]; mjtemkin (vlákno 5878, třída = dvouznaková přípona) — viz `word_order_literature.md`.

### Verdikt
**Částečně známé.** Že koncovek je málo a kombinují se volně s kmeny, je Tiltman 1967 a Stolfi 1997. **U nás nové:** obě míry jako čísla (konců na 90 % tokenů; konců na kmen) a jejich kalibrace na 503 textech a 85 skupinách (G5, G6). Nenašel jsem žádnou publikovanou typologickou kalibraci koncovek kromě Lindemannova MATTR/MCW, který měří něco jiného.

---

## 5. Předvídatelnost mezer z okolních glyfů

### Co je publikováno
- **Rozanova & Temerev 2026**, §3.11 [V]: „The raw flanking pair alone also predicts space presence out of quire: held-out AUC is 0.980 and the reduction from marginal cross-entropy is 71.9% over 162,330 positions, positive in every quire fold." (jeden glyf z každé strany, trénink na 15 kvírech, test na šestnáctém). BPE na řádcích bez mezer (64 sloučení): jednotky překročí jen 2,5 % jistých mezer, 20,3 % nejistých, 60,0 % všech pozic; latina 15,5 %. Internality: nejistá mezera 0,494, jistá 0,029.
- **quimqu**, „Confirmation that spaces are really spaces" (14. 11. 2025, https://www.voynich.ninja/thread-5049.html) [V]: BPE bez mezer, 265 segmentů, „correctly recovers around 90 percent of word beginnings and endings", obě hranice správně u ~8 z 10 slov; latina 82 % / 67 %.
- **Zandbergen**, a4_word.html §4.3 [V]: před a za mezerami je jen pár určitých znaků, „as if this were similar to the rules in the Arabic script that certain characters cannot be connected to the next character. Such spaces would not be real word spaces."
- **Marco Ponzi**, „labels as words" (11. 9. 2016, vlákno 738) [V]: test mezer přes popisky (čísla v 6).
- Koen Gheuens, „Spaces and Entropy" (3. 5. 2022, vlákno 3791) [V]: bez mezer h2 stoupne ~10 % (medián srovnávacích textů 9 %).
- Currier 1976; Smith & Ponzi 2019 (viz `anchors.md`).

### Verdikt
**Známé.** Náš E11 (94–96 % ze dvou znaků na každé straně; okolí odstraní 68–80 % nejistoty) odpovídá R&T (71,9 % z jednoho páru). **U nás nové:** srovnání s 503 texty (medián 58 %; pinyin 88–89 %, kastilské tabulky 83 %) a okno 2+2.

---

## 6. Popisky proti souvislému textu

### Co je publikováno
- **Zandbergen 2026**, „Some special properties of labels in the Voynich MS", https://www.voynich.nu/extra/labels.html (poslední změna 11. 9. 2026) [V, celé]. RF 1b, nejisté mezery ignorovány. Celkem 1 029 [popisků](../popisky/PREHLED.md). Zodiak: 299 popisků, nejčastější 5× (`otaly`, `okal`), 238 hapaxů = 80 %; farmacie: 234 popisků, nejčastější 3×, 89 %; srovnání po 299 slovech: kruhy zodiaku 65 %, astro/kosmo 62 %, hvězdy 59 %, herbář A 57 %, herbář B 56 %, farmacie 54 %, lázně 42 %. „For the zodiac labels, these two [`ok`, `ot`] cover 52% of all word tokens and for the pharma labels 32%." „The most frequent words in the MS text (such as 'daiin', 'chedy', 'chol') do not appear as labels words." Zodiak a farmacie sdílejí jen 13 typů. První slova odstavců hvězd (292) mají rozdělení nejbližší popiskům; první slova odstavců herbáře 78 %. Neudává, kolik popisků se vyskytuje v textu („many if not most label words do appear in the running text").
- **Marco Ponzi 2016**, https://www.voynich.ninja/thread-738.html [V]: Takahashi, 504 různých jednoslovných popisků délky ≥ 4: 235 (47 %) je v textu jako slovo; 21 (4 %) jako sled slov; 37 (7 %) jako část delšího slova; 39 (8 %) jen po smazání všech mezer; **172 (34 %) nikde**.
- **Vlákno 2013** „Matching 'pharma' / 'small plants' labels in context" (2020) [V jen komentář RenegadeHealer; Ponziho PDF je příloha]: „the pharma labels do not recur in the paragraphs next to them … Even with a lot of reasonable equivalencies, matches between labels and paragraphs are still rare."
- **Stolfi** Note 042 „Label occurrences in the text", 060 „Complete and strict label concordance" [V 042]: konkordance popisků f101v2 proti celému textu (`otol` 76 výskytů, `yty` 23, `orar` 22, …).
- **Zandbergen 2024**, rz_lang.html [V]: slova na `q-` v popiscích farmacie 0,47 %, zodiaku 0,29 %, ostatních 1,70 % (text 14 %); „unattached finals hardly appear at all in labels (9 out of over 2000)". **Bowern & Lindemann 2021** [V]: popisky nemají `qo-`.
- Vlákno 6044 (Karlov, 27. 8. 2026) [V úvod]: návrh testu „odpovídající si rostliny herbář ↔ farmacie sdílejí vzácné pod-slovní struktury" — týká se našeho I4.

### Verdikt
**Známé.** I1–I3 jsou u Zandbergena 2026 (naše 53 % `ok-/ot-` v zodiaku = jeho 52 %), I5 je kvalitativně ve vlákně 2013. **Pozor na I2:** naše „47 % se v textu nevyskytuje" proti Ponziho „47 % se vyskytuje jako slovo, 34 % nikde" — jiná množina a jiný přepis, ale shoda čísla s opačným významem stojí za přepočet. **U nás nové:** I2 první část (13 % mezi 100 nejčastějšími typy proti 45 % u náhodného slova) a číselná kontrola u I5.

---

## 7. Gallows jako oddělovače

### Co je publikováno
- **Morningstar 2001**, „Gallows Variants as Null Characters in the Voynich Manuscript", MS paper, UNC, doi:10.17615/z51f-vq07 [V jen abstrakt]: hypotéza „gallows variants … are null characters"; Spearman na 9 upravených vzorcích + latina, arabština; odstranění „effected the statistical measures…" (abstrakt na stránce useknutý; podle výtahu vyhledávače „in ways inconsistent with null characters" [S]).
- **Bunn 2021**, „The Gallows and Benched Gallows", https://voynichattacks.wordpress.com/2021/06/24/the-gallows-and-benched-gallows/ [V]: počet glyfů mezi dvěma gallows s ignorováním mezer, v rámci řádku: modus 5 pro `t`, `k`, 7/6 pro `p`, `f`, 3 po gallows s lavicí; „GG" skoro neexistuje („Just as capital letters are uncommonly found together"). Motivace: šifrovací kotouče, gallows v pevných intervalech. Nejbližší věc k našemu řezu, ale bez testu závislosti mezi kusy.
- **Stolfi 2000** [V]: slovo má gallows v ~50 % případů, nezávisle na „bench".
- **Currier 1976** [V]: `p`, `f` z 90–95 % na prvních řádcích odstavců; nejsou to varianty `t`, `k` (nikdy nenásleduje `e`). **Stafford 2022**, CEUR-WS 3313 paper13 [V jen grep]: gallows jako iniciály odstavců, `p`/`f` v horním řádku, rozdíly písařů. **Davis 2022** [V]: `p` = zkratka `ke`, `f` = `te` (`pe` jen 2×, `fe` 0×).
- Koen Gheuens, „Entropy Hunting IV: nulls" (2020), https://herculeaf.wordpress.com/2020/09/28/entropy-hunting-iv-nulls/ [V]: h2 po odebrání jednotlivých glyfů; Pelling v komentáři: nuly poznáš podle plochých kontaktních tabulek, ne podle entropie.

### Verdikt
**U nás nové, ale proti hypotéze, kterou nikdo vážně nehájí.** [Test „řez před gallows → závislost mezi kusy"](../archiv/EXPERIMENTY_do_2026-10-29.md#je-vysoky-znak-skutecny-oddelovac-slov) (I9, zisk 0,000 / 0,001 proti mediánu 0,094 u 450 textů) jsem nikde nenašel. Publikované jsou jen gallows jako nuly (Morningstar, vyvráceno), jako iniciály/ozdoby (Currier, Stafford), jako zkratky (Davis) a rozestupy (Bunn). Citovat Bunna jako nejbližší.

---

## 8. Zkratky / těsnopis se ztrátovým kódováním

### Kdo to navrhl
- **Feely 1943** [V-sek, voynich.nu/solvers.html]: jednoduchá substituce silně zkrácené latiny; Tiltman: „unacceptable medieval Latin, in unauthentic abbreviated forms".
- **Currier 1976** [V]: `y` (tvar „9") jako latinská zkratka con-/cum-/-us na začátku i konci slova — jako původ znaku, ne jako čtení.
- **D'Imperio 1978** — přehled zkratkových a těsnopisných hypotéz [?, nedostupné].
- **Pelling 2006**, *Curse* — verbose šifra + zkratky [?].
- **Gibbs 2017** (TLS) [V-sek přes B&L 2021]: „a type of abbreviated Latin"; B&L: „deeply unconvincing".
- **Lockerby 2017**, https://science20.com/patrick_lockerby/patterns_of_latin_in_the_voynich_manuscript-225418 [V úvod]: „written almost entirely using a form of Latin shorthand, or breviographs"; bez testu.
- **Davis 2022** [V]: dílčí — `p`, `f` jako zkratky, „bridge gallows" jako ligatury; nabízí rozepsaný přepis.
- Geoffrey Caveney / JKP 2020 (komentáře u Koena) [V]: `y` jako univerzální koncovka/zkratka „for a wide variety of grammatical suffixes".
- Helmut Winkler, „The Voynich-Ms as a concatenation of abbreviations" (23. 5. 2023, vlákno 4008, 7 stran) [S, jen titul a výtah].
- Edwards 2024, „abbreviated Latin revisited" (Medium) [S, 403]; „truncation effect" [V]: po odříznutí prvního a/nebo posledního glyfu klesá podíl hapaxů.

### Statistické testy
- **Lindemann & Bowern 2020**, arXiv:2010.14697, §4 + Fig. 14 [V, grep]: „abbreviated Latin has higher conditional character entropy than unabbreviated Latin"; **Bowern & Lindemann 2021** [V]: Secreta Secretorum se zkratkami h2 3,4, bez nich 3,2; „The only manipulation of this type that brings the conditional entropy to Voynich levels is systematic conflation of phonemic distinctions, such as conflating all vowels to a single character… or sorting all characters in the word into alphabetical order." **Bowern & Gaskell 2022** [V grep]: zkrácená Secreta mezi 22 manipulacemi.
- Reddy & Knight 2011 [V]: abjad; Hauer & Kondrak 2016 (alphagram + bez samohlásek) [S].

### Verdikt
**Hypotéza známá od roku 1943, konkrétní tvar ne.** Model „[první písmena + třída koncovky](../archiv/EXPERIMENTY_do_2026-10-29.md#sifry-na-dvou-slotech-slova-zkratka-zacatek-trida-konce)" jsem nenašel; nejblíž je Caveney/JKP (`y` = libovolná koncovka) a Davis (`p`/`f`). Publikované testy měří jen znakovou entropii skutečných písařských zkratek (vyjde opačným směrem) — test ztrátového zkracování na úrovni slov (hapaxy, pořadí, hrany) v literatuře není. Pokud takový máme, je **u nás nový**; citovat L&B 2020 a B&L 2021 jako předchozí negativní výsledek.

---

## Co před tvrzením novosti ještě zkontrolovat

1. **Timm 2026 (review L&D)** — sehnat PDF (za přihlášením na voynich.ninja): podle abstraktu obsahuje nezávislé potvrzení podobnosti uvnitř archu a tři navržené experimenty; může pokrývat i náš kontrolní vztah „sousední list z jiného archu".
2. **L&D Table 8 proti H5 po kvírech** — přepočítat naše tři vzdálenosti zvlášť pro kvír 2 (u nich obráceně: conjoint 0,206 < facing 0,301) a kvír 4 (nerozhodně). Wladimir D: Q2 je šitý 1+2+1, možná „cizí" arch.
3. **Pořadí psaní uvnitř archu** — dashstofsk tvrdí, že nejpodobnější jsou stránky na téže *straně* archu; náš H5 říká „strana archu nerozhoduje". Jeho PDF je příloha, neviděl jsem.
4. **Parisel 2026b proti H7** — zkusit jeho `r_cho` na našich blocích: je-li přepínač opravdu bimodální po foliích, „plynulý přechod" platí jen pro `d/l`, `ed`, `qo-`.
5. **I2** — srovnat definici s Ponzim 2016 (504 typů, délka ≥ 4, Takahashi) a rozseknout 47 % proti 34 %.
6. **Davis 2020** (Manuscript Studies) a **D'Imperio 1978** s. 45 — primár pro „arch = jeden písař" a pro Currierovo pozorování; teď jen [V-sek].
7. **Tiltman 1967** — primár pro „every root × suffix"; teď jen citát u Zandbergena.
8. **Emma May Smith** (agnosticvoynich.wordpress.com) a **Marco Ponzi** (viridisgreen) — blogy jsem systematicky neprošel; u otázek 4 a 6 tam může být víc.
9. **Stolfi Note 052** — přečíst celé (závěr o struktuře lázní: nevnořené archy, „E bM4 conclusion").
10. **`lk` jako rys B** — v čtených zdrojích nepojmenováno; ověřit u Curriera (tabulky) a Zandbergena.
