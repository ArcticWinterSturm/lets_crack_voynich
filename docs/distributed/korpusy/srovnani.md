# Comparison: two text sources, one question

The fourth box of the [measurement system](../system.md). Until 5 Oct 2026 the system knew a single comparison: a machine against the range of language B. Now the comparison is a function of two texts: one gives the range, the other is supposed to fit into it. Any source can be on either side.

## What a source is

A text that has gone through the layers of one [form](korpusy.md) and been measured by the [set of measures](miry.md), both as a whole and in two halves:

- a piece of the manuscript (language A or B, a hand, continuous or interrupted text),
- the text of a machine or cipher ([machines](stroje.md)),
- the text of a language as is ([languages](jazyky.md)),
- the text of a language damaged the same way as the manuscript: glued, or glued and split again.

In code it is `metrics.source_of(name, text, form)`, the result is `Source` (the whole and two halves). A stored machine run has no halves; it can be compared with the range of another source, but cannot give a range itself.

## How a range is made

The same way the range of B has always been made: for each measure from the lowest to the highest value of the whole and its two halves, widened on both sides by their spread, by at least 5 % of the value. The range thus says how much two pieces of the same text differ.

For a text to be halved and the halves to say anything, it must have at least 10,000 words. A shorter text the function rejects as a reference with an error.

## One function

`metrics.similar(reference, text, form)` returns a list of the measures that `text` has in the range of `reference`, and a list of those it has outside. The count of the first is "how many measures fit".

The old comparison "machine against B" is the same function with B as the reference. A check on 822 stored runs: for 814 the list comes out identical to the measure; eight runs differ, most likely because the table of the manuscript is stored to four significant digits and the machine's value lies on the edge of the range; I did not go through them one by one. The pages with the results of machines are still computed from the table as before.

## Why both directions

The comparison is not symmetric. A varied text has wide ranges and a monotonous one fits into them more easily than the other way round. That is why both are given: `text` in the range of `reference` and `reference` in the range of `text`. Example (as written): the scribe's manual has 26 measures of 36 in the range of B, B in the range of the manual 20.

## Three reference scales

The count of measures cannot be read without knowing how many a text has about which we know the answer:

| what against what | as written | cleaned | careful | loose | standalone words |
|---|---|---|---|---|---|
| every second page of B against the range of B from the table | 36 | 36 | 36 | 36 | 34 |
| odd pages of B against the range from even ones and vice versa | 35 and 35 | 34 and 32 | 34 and 33 | 30 and 34 | 33 and 34 |
| a half of B against the range from the other half (another hand and section) | 23 and 26 | 25 and 28 | 26 and 21 | 25 and 21 | 21 and 23 |
| language A against the range of B | 24 | 23 | 18 | 17 | 20 |

A machine or language with 25 measures is thus as close as another part of the manuscript, not as a sample of the same text.

## A ruler between languages

For the number "language A against B has 17 to 24 measures" it was missing how many two real texts have. Six pairs of texts from `data/period` (the first 20,000 words, as they are), in both directions:

| pair | measures of 36 in the range of the other |
|---|---|
| two texts of the same language: Latin, two works | 25 and 23 |
| two texts of the same language: Italian, two works | 18 and 20 |
| related languages: Italian and Castilian | 13 and 14 |
| related languages: Early New and Middle High German | 21 and 20 |
| unrelated languages: Latin and Hebrew | 11 and 10 |
| unrelated languages: Old Czech and Arabic | 12 and 8 |
| **manuscript: A in the range of B, B in the range of A (as written)** | **24 and 25** |

Languages A and B of the manuscript are thus as close as two works in the same speech, at the upper end of that band, and are not even remotely as far apart as unrelated languages. Limits: six pairs are few, 11 of the 36 measures are tailored to the signs of the manuscript and say little on Latin script, and "the same speech" here means only "as similar as two works in one speech"; a single procedure written by two people about two things would give the same.

## Where the results are

- [Tables of the manuscript](tabulky.md): every measure on every piece of the manuscript, with ranges.
- [Machines against the tables](vysledky_stroju.md).
- [Languages against the tables](vysledky_jazyku.md).
- A table of both directions (pieces of the manuscript, machines, a dozen languages) and the analysis: [extreme corpora](../../pozorovani/krajni_korpusy.md). It is produced by `scripts/metrics.py compare`, output `data/metrics/compare_run.txt`.
