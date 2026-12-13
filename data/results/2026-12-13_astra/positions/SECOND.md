# Astra — free alphabet, spacing and leaf pairs

Local research notes for ff89720e. All runs are exploratory.

## Unknown order of the seventeen letters (no)

A position is the tall anchor plus three weights for e-count, presence of e-o-d, and a dy ending. The difference to the previous position is a symbol. Its labelling is now free, absorbing the previous offset. Source and breaks follow README.md. The second version also applies I442 cut_after_l before assigning anchors.

1. Rank all 4,913 triples on training pages by adjacent mutual information minus the KL divergence of the sorted symbol frequencies from sorted Latin frequencies. Both terms ignore the names of the letters. Only the leading candidate goes into language fitting. This is a search shortcut and can miss the truth.
2. Fit its labelling with box.battery.many_to_one and the project's latin17 trigram distribution. The solver allows mergers. If fewer than 17 distinct letters appear in its table, try another seed and take the better training score. This budget was chosen after failures on controls. The language model, formula and alphabet of the test messages are favourable to the method.
3. On alternating held-out pages, verify projected positions and transitions in VM2. Evaluate trigram gain over unigram in bits per letter, compared with 200 draws per null on the held-out pages with the fitted key frozen. A positive Latin control must return at least 75% of letters and beat every draw of all three nulls.
4. Four plant seeds per hand, with and without splitting. The same seeds reuse source passages across variants. These are engineering checks on recovery under a known model, not independent trial populations. Final output files are free/test_blind.final.txt and free/cut_test.final.txt. The halves are determined by zero-based page index, not by recto vs verso. No Latin reading was established. With splitting on hand 2 a line shuffle alone loses to the candidate but preserving the seam removes that advantage. In the first two hands the selected weights all vanish, making the anchor control identical by construction. A score of zero or less means the order is not helping relative to the unigram.

## Spacing (description)

- spaces.py hashes twelve consecutive canonical units taken from box.sources, six either side of a prospective gap. Records break at drawings, line limits, uncertain words and unknown signs. The central uncertain comma is ignored. For each matching window on distinct pages, compare centre spacing, then extend the exact match in both directions. No word seeds are required. The unit definition itself can depend on original segmentation. Run this before loading lines.pkl in the other scripts.
- gaps.py finds 24 of 30 discrepant pairs resolved by the I442 split, from 9 of 13 connected components when edges sharing a locus and offset are joined. The rule only introduces boundaries, and the same two units always get the same treatment in an intact word. This is a coverage observation. It cannot establish meaning. The f83 example is a separate finding from floating.py, not a 12-unit centred match.
- spans.py requires both ends of a repeated span to be word boundaries, at least ten units and at least three words on one side. It retains one longest match per pair of fragments. embed.py instead asks for full rows with matching initial word and last word (allow one terminal y), with the interior of the shorter row obtainable by dropping whole words in the longer and ignoring spaces. Of 3,136 rows admitted, only f79v.8 and f81r.12 match. The longest interior has 17 units. In 214 of 5,000 shuffles of the interior words a match this long occurs. This definition was chosen after seeing the pair.
- floating.py scans complete neighbouring contexts for alternative attachments. The f83r.6 / f83v.7 overlap, qokal olchedy / qokalol chedy, is visible in the scans. Both give qokal | ol | chedy with I442. The original f79v.8 / f81r.12 difference is still unresolved by this rule.

## Exploratory leaf comparisons (weak)

faces.py tests segments at least eight units long at matching word ordinals within one line either way. After excluding f83, no other aligned split discrepancy was found in the eligible leaf groups. adjacent.py compares matches anywhere on a page. Frequent qok pairs heavily influence the count. mates.py and vocab.py use cosine of binary type incidence. A comparison involves two consecutive leaves. Add the similarities of the true front-back pairs and compare with the sum when their backs are exchanged. It is not a prediction of either leaf in isolation.

In f75 through f84, using only distinct qok types, all nine adjacent comparisons favour the exchanged pairing. Jaccard agrees. Weighting by occurrence count reduces this to four. The comparisons overlap and many features were explored, so this is not a significance claim. Averaged over the ten leaves, only about half a qok type per leaf separates the observed overlap (82 total) from shuffled backs (mean 87). There is no comparable rule in hand 3. Transforming k to t does not restore an unusual overlap. See bath*.py and clean.py. No basis to reorder the manuscript.

## Reproduction

From data/ with the compiled library in README.md available, run each script with this environment, replacing SCRIPT. The two reader scripts take arguments 1 2 3. The other scripts take none.

```
OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 PYTHONPATH=../scripts python3 results/2026-12-13_astra/positions/SCRIPT
```

Reader entry points are free/test_blind.py and free/cut_test.py. Pass 1 2 3 as three arguments. The installed workbench modules must match the checkout.
