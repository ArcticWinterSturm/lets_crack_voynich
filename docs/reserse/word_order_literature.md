# Word-order / word-bigram predictability ve Voynichu — literatura

Rešerše k nálezu: [identita předchozího slova nepřidává nic nad class-bigram](../pozorovani/poradi_slov.md) (poslední glyf předchozího + první glyf po qo-/o- dalšího); held-out gain word-bigramu nad class-bigramem 0.005 (B) / 0.003 (A) bits/word vs. 0.04–0.67 u dobových textů.

Legenda: **[V]** = ověřeno přímo v textu zdroje (PDF/stránka přečtena), **[V-sek]** = ověřeno jen přes citaci v jiném ověřeném zdroji, **[NV]** = neověřeno.

---

## 1) Přímá prior art: word-bigram predictability

### Rozanova & Temerev 2026 — nejbližší, prakticky totožný nález [V]
"A Glyph Is Not a Letter, a Token Is Not a Word, a Space Is Not a Space: What the Units of Voynichese Are Not", arXiv:2608.17096v1 [cs.CL], 17. 8. 2026. https://arxiv.org/abs/2608.17096
- Data: ZL 3b (IVTFF 2.0), 3 950 paragraph lines, 32 747 tokenů. Kontroly: 8 prose textů (Latin/EN/FR/DE/IT narrative, Celsus, Pliny, Culpeper) ořezaných na stejný počet tokenů a zalomených podle Voynich line-length template, + Linnaeus Species Plantarum.
- Metrika: shuffle-corrected adjacent-token MI, `I(T_t;T_t+1) − E_within-line-shuffle[I]`, cap 2 000 typů, 100 shufflů; podíl z H(T).
- Čísla (Tab. 3/4):
  - Voynich 0.0661 bits = **0.79 %** H(T); weak spaces merged 0.54 %; **Currier A −0.043 bits (−0.50 %), Currier B 0.029 bits (0.35 %)** ("approximately zero").
  - Kontroly 2.02 % (Latin botanical) až 9.72 % (French); Species Plantarum 15.81 %.
  - Edge MI (last glyph → first glyph, shuffle-corrected): Voynich **0.197 bits** (5.7 % entropie prvního glyfu), A 0.137, B 0.248; prose 0.018–0.120; Linnaeus 0.322. Téměř polovina = pár y→q.
  - Edge-to-identity ratio: Voynich 2.9, jazyky 0.10–0.24 ("hierarchy is the reverse of every control").
  - Doslova: "*knowing the whole preceding token predicts the next first glyph no better than its last glyph does*". Rozšíření okna na 2 glyfy přidá ~1/5 (kontroly 4–7×).
  - "Last glyph of t → identity of t+1": 2.0 % H(T), tj. na spodku prose rozsahu (1.7–4.9 %).
  - Timm & Schinner self-citation generator (vlastní implementace) i Naibbe cipher (Greshko 2025) **reprodukují weak token order**; nereprodukují edge coupling (0.006–0.009 bits) ani hapax share (70 % vs 41 % / 59–60 %).
- Sami uvádějí slabinu: při capu 2 000 je plug-in MI z 98 % shuffle bias, při capu 4 000 na noise floor; velikost deficitu závisí na capu.
- Forum diskuse: voynich.ninja thread 6034 (pfeaster, 20. 8. 2026; bi3mw reprodukce: I(head_glyph; prev_end) = 0.1834 bits, 23/536 stemů s významnou head-glyph závislostí). https://www.voynich.ninja/printthread.php?tid=6034

### Reddy & Knight 2011 [V]
"What We Know About The Voynich Manuscript", Proc. 5th ACL-HLT Workshop LaTeCH, Portland, s. 78–86. https://aclanthology.org/W11-1511.pdf
- Metrika: "predictability" = top-1 accuracy (argmax guess), 10-fold CV. Currier/FSG-like alfabet, jen VMS B.
- Tab. 4 (word given previous word vs unigram): VMS B 2.30 % → 2.50 % (**+8.85 %** relativně); English +151 %, Arabic +252 %, Hungarian +123 % (první 22 766 tokenů bible), Chinese +19.7 %.
- Tab. 5 (last m znaků předchozího slova → first n znaků dalšího): n=1, m=1: **VMS B 31.8 %**, English 31.1 %, Arabic 26.8 %; s rostoucím m u VMS nic nepřibývá (29.9 % při m=3), u angličtiny/arabštiny ano (60 %, 92 %). → kvalitativně už 2011: kontext mezi slovy je ve VMS jen na hranách.
- Latentní třídy: 10-class bigram HMM (EM) — třídy "show some regularities". Nemají nested test "word nad class".
- Fig. 5: "collocationness" (avg PMI) — VMS B bez korelací pro d > 1.

### Timm 2014 / Timm & Schinner 2020 [V pro arXiv 2014, V-sek pro 2020]
- Timm, "How the Voynich Manuscript was created", arXiv:1407.6639: "weak word order" jako klíčový rys; jen 35 sekvencí ≥3 slov opakovaných ≥3×, z toho 30 s proměnlivým pořadím. Kvalitativní, bez entropie.
- Timm & Schinner 2020, Cryptologia 44(1):1–19, doi:10.1080/01611194.2019.1596999 — generator; zdůrazňují podobnost sousedních slov (edit-distance), ne bigram LM. [text nečten, V-sek přes R&T]

---

## 2) Příbuzné míry s čísly

| Zdroj | Co měří | Čísla | Status |
|---|---|---|---|
| nablator, voynich.ninja "Word Entropy" (13.–14. 9. 2019, Koen G, ReneZ, MarcoP) https://www.voynich.ninja/printthread.php?tid=2928 | word h2 (conditional word entropy) vs within-text shuffle | h2 = 4.36 vs shuffled 4.52 bits; ReneZ: h2 silně závislé na délce, navrhuje h1−h2 | [V] (forum) |
| Zandbergen, "From bigram entropy to word entropy" http://www.voynich.nu/extra/wordent.html | jen single-word entropy HW (Cuva alfabet) | 8 000 slov: Dante 9.19, Pliny 10.58, VMs stars 9.90 bits → "not anomalous" | [V]; word-order neřeší |
| Smith & Ponzi 2019, "Glyph combinations across word breaks in the Voynich Manuscript", Cryptologia 43(6):466–485, doi:10.1080/01611194.2019.1596998 | last glyph × first glyph dalšího slova (observed/expected) | závislost existuje, skupiny glyfů; bez word-level srovnání | [V-sek] (abstrakt přes ninja thread 2808 + ref v R&T) |
| Currier 1976 | poprvé: word-initial glyf závisí na word-final předchozího | kvalitativní | [V-sek] (R&K, R&T) |
| Parisel 2026a, arXiv:2604.19762 | directional constraints; left-to-right dependency na word boundary | ~0.23 bits edge MI (dle R&T) | [V] abstrakt, číslo [V-sek] |
| Amancio et al. 2013, PLOS ONE 8(7):e67310 https://doi.org/10.1371/journal.pone.0067310 | word adjacency networks, intermittency, normováno na shuffled text | VMS "not compatible with shuffled texts" — rozdíly hlavně v intermittency, assortativity, shortest path | [V] (souhrn stránky; tabulky nečteny). Pozor: měří topologii sítě/distribuci, ne held-out predikci; R&T tvrdí "not contradicted — edge scale or longer-range co-occurrence" |
| Montemurro & Zanette 2013, PLOS ONE 8(6):e66344 | informace v distribuci slov přes sekce (~600–800 slov) vs shuffle | ~0.4–0.5 bits/word při optimální škále | [V]; **není** adjacent word order |
| Caruana, Layfield, Abela 2022, ICVM 2022, CEUR 3313 paper 8 https://ceur-ws.org/Vol-3313/paper8.pdf | "skewed pairs" (A,B) vs (B,A), originál vs shuffle | u VMS gap orig–shuffle menší než u Bible/Dante/Shakespeare, ale nenulový; pairs i neadjacentní (okno) | [V] (abstrakt) |
| Marke Fincher, Word Pair Permutation Analysis; ninja thread 3371 (9/2020) https://www.voynich.ninja/printthread.php?tid=3371 | statistiky párů na vzdálenost D | VMS se "randomizuje" už na D2, jazyky až D9–D10 | [V] (forum souhrn); originál Fincher [NV] |
| Zandbergen, voynich.nu/a5_synt.html | přehled: chybějící opakované fráze, Fincher, Tiltman/Currier edge rules | kvalitativní | [V] |
| mjtemkin, ninja thread 5878 (5. 7. 2026) https://www.voynich.ninja/printthread.php?tid=5878 | asymetrie pořadí tříd slov (třída = 2-char suffix, Stolfi) | z = 4.72 (A), 4.77 (B) | [V] (forum) — relevantní: pořadí nesou třídy |
| quimqu / nablator, ninja thread 5380 (2/2026) https://www.voynich.ninja/thread-5380-page-4.html | long-range char MI po word shuffle | shuffle uvnitř řádku/odstavce/stránky → gap ≈ 0; efekt je makro (mezi bloky) | [V] (forum) |
| Bowern & Gaskell 2022, "Enciphered after all?", CEUR 3313 paper 6 | 22 manipulací textu (bigraphy, nully, …) na stejných metrikách jako Gaskell & Bowern | ukazují, že některé šifry snižují h2 znaků; word-bigram predictability neměří | [V] (abstrakt + grep) |
| Lindemann & Bowern 2020/21, arXiv:2010.14697 | jen character entropy (h2) | — | [V] (grep: žádná word-level order metrika) |
| Bowern & Lindemann 2021, Annual Review of Linguistics 7:285–308 | review | — | [NV] detailně |

---

## 3) Human gibberish (Gaskell & Bowern 2022) a word order

Gaskell, D. E. & Bowern, C. L. (2022), "Gibberish after all? Voynichese is statistically similar to human-produced samples of meaningless text", ICVM 2022, CEUR Workshop Proceedings 3313, paper 4. https://ceur-ws.org/Vol-3313/paper4.pdf [V — celý text přečten]

- 42 dobrovolníků (39 studentů Yale kurzu 2018/2019 + 3 veřejnost + 3 vzorky autorů), 1–3 ručně psané stránky, latinka bez interpunkce.
- 42 metrik, počítané na náhodných **200-word** výřezech (průměr přes 100 iterací). **Žádná word-bigram / conditional word entropy / held-out predikce.** Nejblíže word order:
  - `flipped_pairs` — podíl 2-word párů, které se vyskytnou i obráceně,
  - `wordchange_*` — Levenshtein mezi sousedními slovy,
  - `repeated_words`, `tripled_words`, `wordlen_autocorr` (Moran's I délek sousedních slov).
- Výsledky: gibberish má vyšší repeated/tripled words, pozitivní autokorelaci délek (long-long-short-short) — stejně jako VMS; random forest řadí všech 5 VMS vzorků blíž ke gibberish (low confidence). `flipped_pairs` mezi top-10 diskriminujícími proměnnými není.
- Data jsou veřejná: https://github.com/danielgaskell/voynich (`data/gibberish_transcriptions.zip`). Zkontrolováno: **38 souborů, 79–482 slov na vzorek (medián ~270), celkem ~10 100 slov.** → per-sample held-out word-bigram LM je na tom nerealizovatelný (vocab ~ počet tokenů, bigram count ≈ 1); pooling přes 38 různých "jazyků" nedává smysl. Použitelné nanejvýš pro edge-glyph MI nebo within-sample shuffle testy s velkým rozptylem.
- Sami autoři: "our writing samples are too short to test whether the higher-level structure … could also be produced by gibberish."

**Závěr k §3:** kalibrace "human gibberish word-bigram gain" v literatuře neexistuje. Jediné strojové pseudo-texty s měřeným token order jsou T&S generator a Naibbe cipher v R&T 2026 (oba weak order).

---

## 4) Co je v našem výsledku nové

Jádro ("token identity téměř nepredikuje další token; pořadí sedí na hranách; T&S generator dává taky ~0") je **už publikováno** — Reddy & Knight 2011 kvalitativně, Rozanova & Temerev 2026 kvantitativně na ZL3b se stejnými kontrolami (A/B zvlášť ≈ 0, edge 0.197 bits, T&S generator weak order). Náš výsledek je z velké části **nezávislá replikace jinou metodou**.

Co R&T nemají a my ano:
1. **[Nested / screening-off test na celé další slovo](../archiv/EXPERIMENTY_do_2026-10-29.md#kolik-vazby-sousedu-je-slovni-a-kolik-hranicni).** R&T ukazují "whole previous token predicts next *first glyph* no better than last glyph" a zvlášť MI token→token. Netestují I(W_t; W_t+1 | class_t, class_t+1) ≈ 0, tj. že celá adjacent závislost je Markov na (last glyph, first-glyph-po-prefixu). To je silnější tvrzení: předchozí slovo je svým posledním glyfem plně "screened off".
2. **[Held-out interpolated LM (bits/word)](../pozorovani/poradi_slov.md#2-held-out-jazykovy-model) místo plug-in MI s capem.** R&T sami přiznávají 98 % shuffle bias a závislost na capu; held-out cross-entropy gain tenhle problém nemá (a není nutné volit cap). Hypotéza: robustnější, ale ověřit, že smoothing/interpolace nepotlačuje gain u malých korpusů.
3. **Kontrola pravopisné nestability:** ENHG verš s nestabilním spellingem (nejnižší, stále 0.04) a **consonant skeletons (0.13–0.32)** — vyvrací námitku "abjad / verbose cipher / variantní spelling rozmaže word bigramy", kterou R&T neřeší (jejich kontroly jsou normalizované edice).
4. **Class definice přes prefix (qo-/o-)** — R&T berou surový první glyf (proto dominuje y→q). Naše třída po odstranění prefixu je jiná dekompozice; v B nese většinu MI (last, first) — kompatibilní s R&T 0.248 bits pro B, ale čísla nejsou přímo srovnatelná.

Co nové **není** / slabiny:
- [T&S generator](../archiv/EXPERIMENTY_do_2026-10-29.md#opisovani-s-obmenou-timm-schinner) = 0.000 replikuje R&T (i je to proti nám: tenhle test **nediskriminuje** generator vs VMS; diskriminují podle R&T edge coupling a hapax share).
- Chybí kalibrace na human gibberish — literatura ji nemá a G&B data jsou na to příliš krátká.
- Amancio 2013 tvrdí "word order not by chance" — R&T to vykládají jako edge/long-range efekt; náš nested test to umí rozhodnout přímo (pokud class-bigram vysvětlí i jejich network statistiky), ale to jsme nespočítali.

Doporučení k citaci: Reddy & Knight 2011 (Tab. 4–5), Smith & Ponzi 2019, Rozanova & Temerev 2026 (Tab. 3–4) jako přímé předchůdce; naše přidaná hodnota = bod 1 + 3.
