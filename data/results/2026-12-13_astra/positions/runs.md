# Repeated words and the qok runs

Exploratory counts at ff89720e, using the local project sources. No key search or registered decipherment test. Run each file from data/ with the project interpreter. Substitute runs, clusters, cross or cuts for NAME.

```
OPENBLAS_NUM_THREADS=1 PYTHONPATH=../scripts:../workbench/b0/2026-12-07_disky:../workbench/b0/2026-12-08_vynech:../workbench/b0/2026-12-08_qok python3 results/2026-12-13_astra/positions/NAME.py
```

- runs.py uses I213's pair_distance with the current alphabet. The all sample is box.sources paragraph text with user readings where available. The parts sample breaks lines at changes of Word.part. Strict edges have distance 1 or 2, inclusive edges also admit 0. Readings are selected per pair as in I213. The qok graph links tokens starting with q,o,k in the first reading. A four-word window has all three consecutive edges. Windows may overlap. The expectation under uniform line permutation counts simple ordered paths of length three. For each oriented central edge subtract common neighbours from the product of the available endpoint counts, then divide the sum by n(n-1)(n-2). The code checks short lines by enumeration.
- clusters.py uses 2,000 draws on whole lines including drawing breaks, fixed page counts, shuffling across all positions or only words beginning with q. Columns count unordered pairs on one line, lines with at least five qok words and consecutive four-word windows. Pages that cannot contribute are omitted.
- cross.py excludes f66r. Rows 0,1,2 count pairs with neither, one or both words starting with q among (q)o[k/t] with different tails. The four columns are line distances 0,1,2,3+. Intervals use page bootstrap of the within-page difference between distance 0 and 1, weighted by the harmonic mean of sample sizes. The cleaner view omits ambiguous readings, uncertain words and comma boundaries.
- cuts.py checks I425 and I426 components at zero-based spoke 53, turn 64, without sliding. It tests tails of oteeody after qok. Whole outer qokar in I290 is a separate choice. No rule selecting the tail or omission of o was inferred.

The full-line counts give 6,572 / 30,920 strict pairs, 536 / 22,771 strict windows (391.78 expected), 8 / 22,771 qok windows (8.52 expected). The 8 windows occupy 5 lines. Splitting at drawing breaks gives 7 qok windows on 5 lines. These are descriptive counts on selected features.
