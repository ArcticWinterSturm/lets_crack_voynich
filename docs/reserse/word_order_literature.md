# Word-order / word-bigram predictability in Voynich: literature

A survey for the finding: [the identity of the previous word adds nothing over the class-bigram](../pozorovani/poradi_slov.md) (the last glyph of the previous word + the first glyph after qo-/o- of the next one); the held-out gain of the word-bigram over the class-bigram is 0.005 (B) / 0.003 (A) bits/word vs. 0.04–0.67 for period texts.

Legend: **[V]** = verified directly in the text of the source (PDF/page read), **[V-sek]** = verified only through a citation in another verified source, **[NV]** = not verified.

---

## 1) Direct prior art: word-bigram predictability

### Rozanova & Temerev 2026: the closest, a practically identical finding [V]
"A Glyph Is Not a Letter, a Token Is Not a Word, a Space Is Not a Space: What the Units of Voynichese Are Not", arXiv:2608.17096v1 [cs.CL], 17 Aug 2026. https://arxiv.org/abs/2608.17096
- Data: ZL 3b (IVTFF 2.0), 3,950 paragraph lines, 32,747 tokens. Controls: 8 prose texts (Latin/EN/FR/DE/IT narrative, Celsus, Pliny, Culpeper) trimmed to the same number of tokens and wrapped by the Voynich line-length template, + Linnaeus Species Plantarum.
- Metric: shuffle-corrected adjacent-token MI, `I(T_t;T_t+1) − E_within-line-shuffle[I]`, cap 2,000 types, 100 shuffles; as a share of H(T).
- Numbers (Tab. 3/4):
  - Voynich 0.0661 bits = **0.79 %** of H(T); weak spaces merged 0.54 %; **Currier A −0.043 bits (−0.50 %), Currier B 0.029 bits (0.35 %)** ("approximately zero").
  - Controls 2.02 % (Latin botanical) to 9.72 % (French); Species Plantarum 15.81 %.
  - Edge MI (last glyph → first glyph, shuffle-corrected): Voynich **0.197 bits** (5.7 % of the entropy of the first glyph), A 0.137, B 0.248; prose 0.018–0.120; Linnaeus 0.322. Almost half = the pair y→q.
  - Edge-to-identity ratio: Voynich 2.9, languages 0.10–0.24 ("hierarchy is the reverse of every control").
  - Verbatim: "*knowing the whole preceding token predicts the next first glyph no better than its last glyph does*". Extending the window to 2 glyphs adds ~1/5 (controls 4–7×).
  - "Last glyph of t → identity of t+1": 2.0 % of H(T), i.e. at the bottom of the prose range (1.7–4.9 %).
  - The Timm & Schinner self-citation generator (their own implementation) and the Naibbe cipher (Greshko 2025) **reproduce weak token order**; they do not reproduce edge coupling (0.006–0.009 bits) or the hapax share (70 % vs 41 % / 59–60 %).
- They themselves state a weakness: at a cap of 2,000 the plug-in MI is 98 % shuffle bias, at a cap of 4,000 at the noise floor; the size of the deficit depends on the cap.
- Forum discussion: voynich.ninja thread 6034 (pfeaster, 20 Aug 2026; bi3mw's reproduction: I(head_glyph; prev_end) = 0.1834 bits, 23/536 stems with a significant head-glyph dependence). https://www.voynich.ninja/printthread.php?tid=6034

### Reddy & Knight 2011 [V]
"What We Know About The Voynich Manuscript", Proc. 5th ACL-HLT Workshop LaTeCH, Portland, pp. 78–86. https://aclanthology.org/W11-1511.pdf
- Metric: "predictability" = top-1 accuracy (argmax guess), 10-fold CV. Currier/FSG-like alphabet, only VMS B.
- Tab. 4 (word given previous word vs unigram): VMS B 2.30 % → 2.50 % (**+8.85 %** relatively); English +151 %, Arabic +252 %, Hungarian +123 % (the first 22,766 tokens of the Bible), Chinese +19.7 %.
- Tab. 5 (last m characters of the previous word → first n characters of the next): n=1, m=1: **VMS B 31.8 %**, English 31.1 %, Arabic 26.8 %; with growing m nothing is added for VMS (29.9 % at m=3), for English/Arabic it is (60 %, 92 %). → qualitatively already in 2011: the context between words in VMS is only at the edges.
- Latent classes: a 10-class bigram HMM (EM), the classes "show some regularities". They have no nested test "word over class".
- Fig. 5: "collocationness" (avg PMI): VMS B without correlations for d > 1.

### Timm 2014 / Timm & Schinner 2020 [V for arXiv 2014, V-sek for 2020]
- Timm, "How the Voynich Manuscript was created", arXiv:1407.6639: "weak word order" as a key feature; only 35 sequences of ≥3 words repeated ≥3×, of them 30 with variable order. Qualitative, without entropy.
- Timm & Schinner 2020, Cryptologia 44(1):1–19, doi:10.1080/01611194.2019.1596999: a generator; they emphasize the similarity of neighboring words (edit distance), not a bigram LM. [text not read, V-sek via R&T]

---

## 2) Related measures with numbers

| Source | What it measures | Numbers | Status |
|---|---|---|---|
| nablator, voynich.ninja "Word Entropy" (13–14 Sep 2019, Koen G, ReneZ, MarcoP) https://www.voynich.ninja/printthread.php?tid=2928 | word h2 (conditional word entropy) vs within-text shuffle | h2 = 4.36 vs shuffled 4.52 bits; ReneZ: h2 strongly dependent on length, proposes h1−h2 | [V] (forum) |
| Zandbergen, "From bigram entropy to word entropy" http://www.voynich.nu/extra/wordent.html | only single-word entropy HW (Cuva alphabet) | 8,000 words: Dante 9.19, Pliny 10.58, VMs stars 9.90 bits → "not anomalous" | [V]; does not address word order |
| Smith & Ponzi 2019, "Glyph combinations across word breaks in the Voynich Manuscript", Cryptologia 43(6):466–485, doi:10.1080/01611194.2019.1596998 | last glyph × first glyph of the next word (observed/expected) | the dependence exists, groups of glyphs; no word-level comparison | [V-sek] (abstract via ninja thread 2808 + a ref in R&T) |
| Currier 1976 | first: the word-initial glyph depends on the word-final one of the previous | qualitative | [V-sek] (R&K, R&T) |
| Parisel 2026a, arXiv:2604.19762 | directional constraints; left-to-right dependency at the word boundary | ~0.23 bits edge MI (according to R&T) | [V] abstract, the number [V-sek] |
| Amancio et al. 2013, PLOS ONE 8(7):e67310 https://doi.org/10.1371/journal.pone.0067310 | word adjacency networks, intermittency, normalized to shuffled text | VMS "not compatible with shuffled texts"; the differences mainly in intermittency, assortativity, shortest path | [V] (summary of the page; tables not read). Note: it measures network topology/distribution, not held-out prediction; R&T claim "not contradicted — edge scale or longer-range co-occurrence" |
| Montemurro & Zanette 2013, PLOS ONE 8(6):e66344 | information in the distribution of words across sections (~600–800 words) vs shuffle | ~0.4–0.5 bits/word at the optimal scale | [V]; it is **not** adjacent word order |
| Caruana, Layfield, Abela 2022, ICVM 2022, CEUR 3313 paper 8 https://ceur-ws.org/Vol-3313/paper8.pdf | "skewed pairs" (A,B) vs (B,A), original vs shuffle | for VMS the orig–shuffle gap is smaller than for the Bible/Dante/Shakespeare, but non-zero; pairs also non-adjacent (a window) | [V] (abstract) |
| Marke Fincher, Word Pair Permutation Analysis; ninja thread 3371 (9/2020) https://www.voynich.ninja/printthread.php?tid=3371 | statistics of pairs at distance D | VMS "randomizes" already at D2, languages only at D9–D10 | [V] (forum summary); Fincher's original [NV] |
| Zandbergen, voynich.nu/a5_synt.html | overview: missing repeated phrases, Fincher, Tiltman/Currier edge rules | qualitative | [V] |
| mjtemkin, ninja thread 5878 (5 Jul 2026) https://www.voynich.ninja/printthread.php?tid=5878 | asymmetry of the order of word classes (class = 2-char suffix, Stolfi) | z = 4.72 (A), 4.77 (B) | [V] (forum); relevant: the order is carried by classes |
| quimqu / nablator, ninja thread 5380 (2/2026) https://www.voynich.ninja/thread-5380-page-4.html | long-range char MI after word shuffle | shuffle within a line/paragraph/page → gap ≈ 0; the effect is macro (between blocks) | [V] (forum) |
| Bowern & Gaskell 2022, "Enciphered after all?", CEUR 3313 paper 6 | 22 text manipulations (bigraphy, nulls, …) on the same metrics as Gaskell & Bowern | they show that some ciphers lower the h2 of characters; they do not measure word-bigram predictability | [V] (abstract + grep) |
| Lindemann & Bowern 2020/21, arXiv:2010.14697 | only character entropy (h2) | — | [V] (grep: no word-level order metric) |
| Bowern & Lindemann 2021, Annual Review of Linguistics 7:285–308 | review | — | [NV] in detail |

---

## 3) Human gibberish (Gaskell & Bowern 2022) and word order

Gaskell, D. E. & Bowern, C. L. (2022), "Gibberish after all? Voynichese is statistically similar to human-produced samples of meaningless text", ICVM 2022, CEUR Workshop Proceedings 3313, paper 4. https://ceur-ws.org/Vol-3313/paper4.pdf [V: the whole text read]

- 42 volunteers (39 students of a Yale course 2018/2019 + 3 public + 3 samples of the authors), 1–3 handwritten pages, Latin letters without punctuation.
- 42 metrics, computed on random **200-word** crops (an average over 100 iterations). **No word-bigram / conditional word entropy / held-out prediction.** Closest to word order:
  - `flipped_pairs`: the share of 2-word pairs that also occur reversed,
  - `wordchange_*`: Levenshtein between neighboring words,
  - `repeated_words`, `tripled_words`, `wordlen_autocorr` (Moran's I of the lengths of neighboring words).
- Results: gibberish has higher repeated/tripled words, a positive autocorrelation of lengths (long-long-short-short), the same as VMS; a random forest ranks all 5 VMS samples closer to gibberish (low confidence). `flipped_pairs` is not among the top-10 discriminating variables.
- The data are public: https://github.com/danielgaskell/voynich (`data/gibberish_transcriptions.zip`). Checked: **38 files, 79–482 words per sample (median ~270), in total ~10,100 words.** → a per-sample held-out word-bigram LM is infeasible on that (vocab ~ number of tokens, bigram count ≈ 1); pooling over 38 different "languages" makes no sense. Usable at most for edge-glyph MI or within-sample shuffle tests with a large variance.
- The authors themselves: "our writing samples are too short to test whether the higher-level structure … could also be produced by gibberish."

**Conclusion for §3:** a calibration "human gibberish word-bigram gain" does not exist in the literature. The only machine pseudo-texts with measured token order are the T&S generator and the Naibbe cipher in R&T 2026 (both weak order).

---

## 4) What is new in our result

The core ("token identity almost does not predict the next token; the order sits at the edges; the T&S generator also gives ~0") is **already published**: Reddy & Knight 2011 qualitatively, Rozanova & Temerev 2026 quantitatively on ZL3b with the same controls (A/B separately ≈ 0, edge 0.197 bits, T&S generator weak order). Our result is to a large extent an **independent replication by a different method**.

What R&T do not have and we do:
1. **[A nested / screening-off test on the whole next word](../archiv/EXPERIMENTY_do_2026-10-29.md#kolik-vazby-sousedu-je-slovni-a-kolik-hranicni).** R&T show "whole previous token predicts next *first glyph* no better than last glyph" and separately the token→token MI. They do not test I(W_t; W_t+1 | class_t, class_t+1) ≈ 0, i.e. that the whole adjacent dependence is Markov on (last glyph, first glyph after the prefix). That is a stronger claim: the previous word is fully "screened off" by its last glyph.
2. **[A held-out interpolated LM (bits/word)](../pozorovani/poradi_slov.md#2-held-out-language-model) instead of a plug-in MI with a cap.** R&T themselves admit 98 % shuffle bias and a dependence on the cap; a held-out cross-entropy gain does not have this problem (and there is no need to choose a cap). Hypothesis: more robust, but verify that smoothing/interpolation does not suppress the gain for small corpora.
3. **A check of orthographic instability:** an ENHG verse with unstable spelling (the lowest, still 0.04) and **consonant skeletons (0.13–0.32)**: it refutes the objection "an abjad / verbose cipher / variant spelling smears word bigrams", which R&T do not address (their controls are normalized editions).
4. **The class definition via the prefix (qo-/o-):** R&T take the raw first glyph (hence y→q dominates). Our class after removing the prefix is a different decomposition; in B it carries most of the MI (last, first), compatible with R&T's 0.248 bits for B, but the numbers are not directly comparable.

What is **not** new / weaknesses:
- [The T&S generator](../archiv/EXPERIMENTY_do_2026-10-29.md#opisovani-s-obmenou-timm-schinner) = 0.000 replicates R&T (and it is against us: this test **does not discriminate** the generator vs VMS; according to R&T edge coupling and the hapax share discriminate).
- A calibration on human gibberish is missing: the literature does not have it and the G&B data are too short for it.
- Amancio 2013 claims "word order not by chance"; R&T interpret it as an edge/long-range effect; our nested test can decide this directly (if the class-bigram also explains their network statistics), but we did not compute that.

Recommendation for citation: Reddy & Knight 2011 (Tab. 4–5), Smith & Ponzi 2019, Rozanova & Temerev 2026 (Tab. 3–4) as direct predecessors; our added value = points 1 + 3.
