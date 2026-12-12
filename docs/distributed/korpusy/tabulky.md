# Reference tables of the measures

Results for the fourth box of the [measurement system](../system.md): what the same set of measures gives on each of the 6 forms of the manuscript. Machines are tested against these numbers. The page is made by `scripts/archive/metrics_machines.py markdown` from `data/metrics/tables/`; not edited by hand.

## How to read the tables

Each row is one measure, each table one group of measures. What each measure computes in detail is in the [list of measures](miry.md).

The page has two axes. The **corpus** says how the text is edited (as written, cleaned, carefully or loosely split, split into standalone words, bucket corpus); each corpus has its own section below. The **columns** inside a section say which part of the manuscript was measured:

- **A, B:** the two "languages" of the manuscript, that is two groups of pages that differ in vocabulary and spelling (A is written mostly by hand 1, B by hands 2 and 3). Only the text of paragraphs is measured, without labels.
- **Halves of B:** language B split in the middle into a first and a second part. The difference between them shows how much a measure varies inside one text.
- **Hands 1 / 2 / 3:** the three scribes who wrote most of the text.
- **Machine must be between:** the range a machine has to fit into to "fit" in that measure. It is taken from the lowest to the highest value of B and its two halves and widened on both sides by their spread, at least by 5 % of the value.
- **Units:** percentages are shares; bits and millibits say how much information one thing carries about another (0 = nothing); "times" is a ratio against chance or against a shuffled text (1 = as chance).

An example, the seam in the form "as written": the last sign of a word says 0.137 bits about the first sign of the next one in language A and 0.244 bits in language B. The halves of B have 0.239 bits and 0.258 bits, so a machine fits when it has 0.221 bits to 0.277 bits. A machine without a seam (0 bits) fails on that measure.

A second example, words written once: in the first 9,000 words of B, 66 % of the distinct words occur only once; a machine must have 63 % to 70 %.

## Four corpora side by side

Since 6 Oct 2026 there are 6 of them: the one split into standalone words was added on 5 Oct and the bucket corpus on 6 Oct (the heading stayed because of the links that lead to it). Language B (the text of paragraphs), each column one form of the manuscript. This shows what each edit of the text does to a measure. The detailed tables with language A, the halves, the hands and the range for machines are below, for each corpus separately.

### Signs and the word

| measure | what it says | as written | cleaned | carefully split | loosely split | split into standalone words | bucket corpus |
|---|---|---|---|---|---|---|---|
| bits per sign | how much information one sign carries when the previous sign is known | 1.89 | 1.84 | 1.79 | 1.82 | 1.82 | 1.85 |
| firmness of sign positions | how often a sign stands at its usual place in the word (beginning, inside, end) | 80 % | 81 % | 82 % | 79 % | 81 % | 80 % |
| word length | average number of signs in a word | 4.50 | 4.46 | 3.71 | 3.56 | 3.97 | 4.43 |
| spread of word length | how much the lengths of words differ (first part of the text) | 1.54 | 1.54 | 1.58 | 1.55 | 1.53 | 1.44 |
| spread of length, whole text | the same on the whole text | 1.57 | 1.58 | 1.63 | 1.60 | 1.59 | 1.47 |
| length of the most frequent words | length of the twenty most frequent words against the average; below 1 the frequent words are shorter | 0.95 times | 0.95 times | 0.94 times | 0.91 times | 0.92 times | 0.95 times |
| words outside the pattern | words that cannot be written as front piece + number of `e` + back piece | 28 % | 27 % | 8.0 % | 1.7 % | 16 % | 25 % |
| four most frequent cores | how many words have one of the four most frequent cores | 54 % | 54 % | 70 % | 73 % | 62 % | 55 % |
| coupling of front and back piece | what the front piece of a word says about the back one | 0.326 bits | 0.341 bits | 0.724 bits | 0.722 bits | 0.482 bits | 0.319 bits |

### Vocabulary

| measure | what it says | as written | cleaned | carefully split | loosely split | split into standalone words | bucket corpus |
|---|---|---|---|---|---|---|---|
| words in the sample | how many words were measured | 23,084 | 22,873 | 27,485 | 28,621 | 25,695 | 23,050 |
| distinct words | how many distinct words there are in the first 9,000 words | 1,732 | 1,595 | 941 | 794 | 906 | 1,418 |
| of them once | how many of those distinct words occur only once | 66 % | 65 % | 61 % | 54 % | 54 % | 63 % |
| once of all words | how often a reader meets a word that does not repeat | 11 % | 9.8 % | 4.9 % | 3.2 % | 4.4 % | 8.0 % |
| once of the distinct words (sieve) | the same as "of them once", on the first 9,000 words | 66 % | 65 % | 61 % | 54 % | 54 % | 63 % |
| distinct words per word of the text | richness of the vocabulary on the first 9,000 words | 19 % | 18 % | 10 % | 8.8 % | 10 % | 16 % |
| entropy of words | how evenly the words alternate, in bits per word | 8.91 | 8.72 | 7.50 | 7.38 | 7.94 | 8.57 |
| the ten most frequent words | how much of the text the ten most frequent words make up | 23 % | 25 % | 34 % | 34 % | 26 % | 23 % |
| words known from B | how many words of the sample also occur in language B | 100 % | 100 % | 100 % | 100 % | 100 % | 100 % |

### The seam between words

| measure | what it says | as written | cleaned | carefully split | loosely split | split into standalone words | bucket corpus |
|---|---|---|---|---|---|---|---|
| seam | what the last sign of a word says about the first sign of the next, over a shuffled text | 0.244 bits | 0.242 bits | 0.352 bits | 0.408 bits | 0.276 bits | 0.268 bits |
| coupling across the space (sieve) | the same without subtracting chance | 0.239 bits | 0.219 bits | 0.291 bits | 0.360 bits | 0.230 bits | 0.228 bits |
| seam inside a line | the seam only between words of the same line | 247 mbit | 244 mbit | 353 mbit | 410 mbit | 277 mbit | 269 mbit |
| seam across the end of a line | the seam between the last word of a line and the first word of the next | 5 mbit | 6 mbit | 8 mbit | 7 mbit | 7 mbit | 7 mbit |
| last sign against the word | how many times better the last sign predicts the beginning of the next word than the whole word | 1.38 times | 1.30 times | 1.17 times | 1.12 times | 1.25 times | 1.39 times |
| `qok` after `-y` | how often a word in `k` after a word in `-y` has the form `qok` | 59 % | 59 % | 58 % | 59 % | 58 % | 58 % |
| `ok` after `-n` | how often a word in `k` after a word in `-n` has the form `ok` | 74 % | 74 % | 74 % | 74 % | 74 % | 74 % |
| `ch` with a prefix | how often a word in `ch` has `o` or `qo` before it | 1.0 % | 1.0 % | 0.9 % | 1.1 % | 0.8 % | 1.3 % |
| ending → next core | what the ending of a word says about the core of the next word | 0.082 bits | 0.085 bits | 0.116 bits | 0.112 bits | 0.097 bits | 0.092 bits |

### Word order

| measure | what it says | as written | cleaned | carefully split | loosely split | split into standalone words | bucket corpus |
|---|---|---|---|---|---|---|---|
| word linkage | what the previous word says about the next beyond what its first and last sign say | 0.005 bits | 0.004 bits | 0.031 bits | 0.045 bits | 0.022 bits | 0.010 bits |
| core linkage | the same for the cores of words | 0.003 bits | 0.002 bits | 0.011 bits | 0.012 bits | 0.007 bits | 0.004 bits |
| repeated pairs | how many times more often a pair of neighbouring words repeats than in a shuffled text | 1.24 times | 1.19 times | 1.13 times | 1.13 times | 1.20 times | 1.21 times |
| word after one | how many times more often a word returns after one than the seam alone would give | 2.47 times | 2.45 times | 2.27 times | 2.10 times | 2.42 times | 2.28 times |
| agreement of neighbours' endings | how many times more often neighbouring words have the same ending than by chance | 1.04 times | 1.04 times | 0.99 times | 0.95 times | 1.04 times | 1.02 times |

### Page and sheet

| measure | what it says | as written | cleaned | carefully split | loosely split | split into standalone words | bucket corpus |
|---|---|---|---|---|---|---|---|
| clusters of frequent words | do frequent words keep to neighbouring blocks of 200 words; 1 = a coin toss | 1.54 times | 1.50 times | 1.34 times | 1.33 times | 1.46 times | 1.55 times |
| preference for endings | what a block of a hundred words says about the ending of a word | 169 mbit | 168 mbit | 161 mbit | 159 mbit | 170 mbit | 178 mbit |
| sheet → back piece | what a block of 300 words says about the back piece of a word | 0.123 bits | 0.130 bits | 0.125 bits | 0.131 bits | 0.122 bits | 0.132 bits |
| own repeated words | how many sections of 90 words have a word that repeats only in them (the topic) | 1.6 % | 1.6 % | 1.0 % | 0.0 % | 1.4 % | 1.6 % |
| words bound to a section | how many times more the words keep to their section than when dealt by chance; 1 = no topic | 1.10 times | 1.04 times | 1.04 times | 1.04 times | 1.03 times | 1.05 times |
| once: line beginning | how many times more often a word written once stands at the beginning of a line than inside | 2.43 times | 2.11 times | 2.57 times | 2.50 times | 2.54 times | 1.96 times |

## Continuous text and text broken by a drawing side by side

After a drawing in the middle of a line the scribe starts again as at the beginning of a line, so a page with drawings has more beginnings and ends of writing. Three samples keep this apart: **B continuous** are the lines without a drawing on the pages of recipes, of text only and of the baths; **A unbroken** and **A broken** are the lines of language A without and with a drawing. A line stays a line, the sample is only a selection of lines. The samples differ in length (the number of words is in the table) and the measures of vocabulary depend on length; a comparison at the same length is in the [extreme corpora](../../pozorovani/krajni_korpusy.md).

### As written

| measure | A | A unbroken | A broken | B | B continuous | halves of continuous B | range from continuous B |
|---|---|---|---|---|---|---|---|
| bits per sign | 2.16 | 2.16 | 2.16 | 1.89 | 1.81 | 1.81 / 1.93 | 1.69 to 2.06 |
| firmness of sign positions | 77 % | 78 % | 77 % | 80 % | 81 % | 81 / 81 % | 76 to 85 % |
| word length | 4.01 | 4.06 | 3.88 | 4.50 | 4.54 | 4.48 / 4.63 | 4.26 to 4.86 |
| spread of word length | 1.48 | 1.51 | 1.52 | 1.54 | 1.53 | 1.53 / 1.62 | 1.45 to 1.71 |
| spread of length, whole text | 1.52 | 1.51 | 1.52 | 1.57 | 1.58 | 1.55 / 1.62 | 1.47 to 1.70 |
| length of the most frequent words | 0.70 times | 0.69 times | 0.75 times | 0.95 times | 0.92 times | 0.95 / 0.89 times | 0.82 to 1.01 times |
| words outside the pattern | 23 % | 23 % | 23 % | 28 % | 29 % | 27 / 31 % | 22 to 36 % |
| four most frequent cores | 45 % | 45 % | 47 % | 54 % | 54 % | 57 / 49 % | 40 to 66 % |
| coupling of front and back piece | 0.345 bits | 0.345 bits | 0.332 bits | 0.326 bits | 0.314 bits | 0.358 / 0.260 bits | 0.161 to 0.456 bits |
| words in the sample | 11,231 | 7,774 | 3,457 | 23,084 | 18,633 | 10,684 / 7,949 | no range |
| distinct words | 2,171 | 2,028 | 1,111 | 1,732 | 1,629 | 1,629 / 1,950 | 1,308 to 2,271 |
| of them once | 68 % | 69 % | 69 % | 66 % | 65 % | 65 / 67 % | 62 to 70 % |
| once of all words | 15 % | 18 % | 22 % | 11 % | 11 % | 13 / 16 % | 5.7 to 22 % |
| once of the distinct words (sieve) | 68 % | 69 % | 69 % | 66 % | 65 % | 65 / 67 % | 62 to 70 % |
| distinct words per word of the text | 24 % | 26 % | 32 % | 19 % | 18 % | 18 / 25 % | 12 to 31 % |
| entropy of words | 9.11 | 9.04 | 8.55 | 8.91 | 8.91 | 8.51 / 8.92 | 8.07 to 9.37 |
| the ten most frequent words | 20 % | 19 % | 23 % | 23 % | 24 % | 25 / 21 % | 17 to 29 % |
| words known from B | 81 % | 81 % | 79 % | 100 % | 100 % | 100 / 100 % | no range |
| seam | 0.137 bits | 0.145 bits | 0.122 bits | 0.244 bits | 0.255 bits | 0.254 / 0.258 bits | 0.241 to 0.270 bits |
| coupling across the space (sieve) | 0.139 bits | 0.144 bits | 0.154 bits | 0.239 bits | 0.230 bits | 0.230 / 0.266 bits | 0.194 to 0.302 bits |
| seam inside a line | 138 mbit | 147 mbit | 127 mbit | 247 mbit | 256 mbit | 258 / 260 mbit | 244 to 273 mbit |
| seam across the end of a line | 2 mbit | −11 mbit | 39 mbit | 5 mbit | 12 mbit | 28 / −8 mbit | −45 to 65 mbit |
| last sign against the word | 1.28 times | 1.21 times | 1.50 times | 1.38 times | 1.41 times | 1.31 / 1.50 times | 1.12 to 1.70 times |
| `qok` after `-y` | 33 % | 36 % | 26 % | 59 % | 63 % | 67 / 57 % | 47 to 76 % |
| `ok` after `-n` | 57 % | 57 % | 59 % | 74 % | 73 % | 77 / 71 % | 64 to 84 % |
| `ch` with a prefix | 1.5 % | 1.8 % | 1.0 % | 1.0 % | 1.0 % | 1.1 / 0.9 % | 0.8 to 1.2 % |
| ending → next core | 0.030 bits | 0.030 bits | −0.001 bits | 0.082 bits | 0.088 bits | 0.082 / 0.085 bits | 0.076 to 0.094 bits |
| word linkage | 0.003 bits | 0.002 bits | 0.001 bits | 0.005 bits | 0.002 bits | 0.002 / 0.004 bits | 0.001 to 0.006 bits |
| core linkage | 0.000 bits | 0.001 bits | 0.001 bits | 0.003 bits | 0.003 bits | 0.002 / 0.003 bits | 0.000 to 0.004 bits |
| repeated pairs | 1.31 times | 1.33 times | 1.27 times | 1.24 times | 1.28 times | 1.31 / 1.44 times | 1.11 to 1.60 times |
| word after one | 1.86 times | 1.73 times | 2.24 times | 2.47 times | 2.30 times | 2.71 / 2.01 times | 1.31 to 3.41 times |
| agreement of neighbours' endings | 1.14 times | 1.16 times | 1.14 times | 1.04 times | 1.02 times | 1.00 / 1.05 times | 0.94 to 1.11 times |
| clusters of frequent words | 1.43 times | 1.33 times | 1.50 times | 1.54 times | 1.61 times | 1.77 / 1.46 times | 1.14 to 2.09 times |
| preference for endings | 162 mbit | 184 mbit | 96 mbit | 169 mbit | 159 mbit | 163 / 120 mbit | 78 to 206 mbit |
| sheet → back piece | 0.126 bits | 0.120 bits | 0.051 bits | 0.123 bits | 0.135 bits | 0.136 / 0.081 bits | 0.025 to 0.192 bits |
| own repeated words | 4.8 % | 5.8 % | 5.3 % | 1.6 % | 1.4 % | 2.5 / 5.7 % | 0.0 to 9.9 % |
| words bound to a section | 1.17 times | 1.11 times | 1.15 times | 1.10 times | 1.07 times | 1.08 / 1.08 times | 1.02 to 1.14 times |
| once: line beginning | 1.83 times | 1.91 times | 1.54 times | 2.43 times | 2.43 times | 2.17 / 2.45 times | 1.90 to 2.73 times |

### Cleaned

| measure | A | A unbroken | A broken | B | B continuous | halves of continuous B | range from continuous B |
|---|---|---|---|---|---|---|---|
| bits per sign | 2.09 | 2.10 | 2.10 | 1.84 | 1.77 | 1.77 / 1.89 | 1.66 to 2.01 |
| firmness of sign positions | 78 % | 79 % | 78 % | 81 % | 82 % | 82 / 81 % | 77 to 86 % |
| word length | 3.95 | 4.00 | 3.84 | 4.46 | 4.51 | 4.45 / 4.59 | 4.22 to 4.82 |
| spread of word length | 1.47 | 1.51 | 1.51 | 1.54 | 1.54 | 1.54 / 1.62 | 1.46 to 1.71 |
| spread of length, whole text | 1.51 | 1.51 | 1.51 | 1.58 | 1.59 | 1.55 / 1.62 | 1.48 to 1.70 |
| length of the most frequent words | 0.71 times | 0.72 times | 0.77 times | 0.95 times | 0.93 times | 0.93 / 0.90 times | 0.86 to 0.98 times |
| words outside the pattern | 21 % | 21 % | 21 % | 27 % | 28 % | 26 / 30 % | 22 to 35 % |
| four most frequent cores | 47 % | 46 % | 49 % | 54 % | 55 % | 59 / 50 % | 41 to 68 % |
| coupling of front and back piece | 0.389 bits | 0.393 bits | 0.353 bits | 0.341 bits | 0.328 bits | 0.377 / 0.270 bits | 0.162 to 0.484 bits |
| words in the sample | 10,985 | 7,627 | 3,358 | 22,873 | 18,490 | 10,611 / 7,879 | no range |
| distinct words | 1,974 | 1,821 | 994 | 1,595 | 1,530 | 1,530 / 1,797 | 1,263 to 2,064 |
| of them once | 68 % | 68 % | 68 % | 65 % | 65 % | 65 / 67 % | 62 to 70 % |
| once of all words | 14 % | 16 % | 20 % | 9.8 % | 10 % | 12 / 15 % | 5.6 to 20 % |
| once of the distinct words (sieve) | 68 % | 68 % | 68 % | 65 % | 65 % | 65 / 67 % | 62 to 70 % |
| distinct words per word of the text | 22 % | 24 % | 30 % | 18 % | 17 % | 17 / 23 % | 11 to 29 % |
| entropy of words | 8.83 | 8.77 | 8.31 | 8.72 | 8.71 | 8.32 / 8.75 | 7.89 to 9.19 |
| the ten most frequent words | 22 % | 21 % | 25 % | 25 % | 26 % | 26 / 21 % | 17 to 31 % |
| words known from B | 83 % | 83 % | 82 % | 100 % | 100 % | 100 / 100 % | no range |
| seam | 0.137 bits | 0.146 bits | 0.124 bits | 0.242 bits | 0.252 bits | 0.252 / 0.257 bits | 0.239 to 0.269 bits |
| coupling across the space (sieve) | 0.132 bits | 0.136 bits | 0.138 bits | 0.219 bits | 0.216 bits | 0.216 / 0.245 bits | 0.187 to 0.274 bits |
| seam inside a line | 139 mbit | 147 mbit | 124 mbit | 244 mbit | 253 mbit | 254 / 258 mbit | 240 to 270 mbit |
| seam across the end of a line | 3 mbit | −5 mbit | 74 mbit | 6 mbit | 7 mbit | 26 / −16 mbit | −58 to 67 mbit |
| last sign against the word | 1.12 times | 1.09 times | 1.09 times | 1.30 times | 1.32 times | 1.25 / 1.44 times | 1.06 to 1.63 times |
| `qok` after `-y` | 33 % | 36 % | 26 % | 59 % | 63 % | 67 / 57 % | 47 to 77 % |
| `ok` after `-n` | 58 % | 56 % | 61 % | 74 % | 73 % | 77 / 70 % | 64 to 84 % |
| `ch` with a prefix | 1.4 % | 1.7 % | 0.9 % | 1.0 % | 0.9 % | 1.0 / 0.9 % | 0.9 to 1.0 % |
| ending → next core | 0.034 bits | 0.039 bits | 0.021 bits | 0.085 bits | 0.094 bits | 0.093 / 0.097 bits | 0.088 to 0.102 bits |
| word linkage | 0.001 bits | 0.002 bits | 0.000 bits | 0.004 bits | 0.003 bits | 0.003 / 0.004 bits | 0.002 to 0.005 bits |
| core linkage | 0.002 bits | 0.001 bits | 0.001 bits | 0.002 bits | 0.003 bits | 0.001 / 0.003 bits | −0.000 to 0.005 bits |
| repeated pairs | 1.25 times | 1.24 times | 1.18 times | 1.19 times | 1.22 times | 1.23 / 1.42 times | 1.02 to 1.61 times |
| word after one | 1.73 times | 1.61 times | 1.97 times | 2.45 times | 2.25 times | 2.31 / 1.84 times | 1.36 to 2.79 times |
| agreement of neighbours' endings | 1.15 times | 1.17 times | 1.13 times | 1.04 times | 1.03 times | 1.02 / 1.06 times | 0.97 to 1.11 times |
| clusters of frequent words | 1.47 times | 1.54 times | 1.61 times | 1.50 times | 1.51 times | 1.61 / 1.37 times | 1.13 to 1.84 times |
| preference for endings | 163 mbit | 185 mbit | 105 mbit | 168 mbit | 163 mbit | 166 / 114 mbit | 63 to 217 mbit |
| sheet → back piece | 0.136 bits | 0.129 bits | 0.056 bits | 0.130 bits | 0.130 bits | 0.137 / 0.088 bits | 0.039 to 0.186 bits |
| own repeated words | 3.3 % | 8.3 % | 8.1 % | 1.6 % | 1.5 % | 3.4 / 4.6 % | 0.0 to 7.7 % |
| words bound to a section | 1.11 times | 1.12 times | 1.12 times | 1.04 times | 1.16 times | 1.18 / 1.09 times | 1.00 to 1.27 times |
| once: line beginning | 1.59 times | 1.55 times | 1.30 times | 2.11 times | 2.00 times | 1.73 / 1.86 times | 1.45 to 2.27 times |

### Carefully split

| measure | A | A unbroken | A broken | B | B continuous | halves of continuous B | range from continuous B |
|---|---|---|---|---|---|---|---|
| bits per sign | 2.04 | 2.05 | 2.05 | 1.79 | 1.68 | 1.68 / 1.84 | 1.52 to 2.00 |
| firmness of sign positions | 79 % | 80 % | 79 % | 82 % | 84 % | 84 / 80 % | 76 to 88 % |
| word length | 3.46 | 3.50 | 3.37 | 3.71 | 3.73 | 3.71 / 3.74 | 3.53 to 3.93 |
| spread of word length | 1.35 | 1.41 | 1.40 | 1.58 | 1.60 | 1.60 / 1.72 | 1.48 to 1.84 |
| spread of length, whole text | 1.41 | 1.41 | 1.40 | 1.63 | 1.66 | 1.62 / 1.71 | 1.52 to 1.81 |
| length of the most frequent words | 0.69 times | 0.69 times | 0.77 times | 0.94 times | 0.99 times | 0.97 / 0.95 times | 0.90 to 1.04 times |
| words outside the pattern | 8.2 % | 8.1 % | 8.5 % | 8.0 % | 7.6 % | 6.9 / 8.6 % | 5.2 to 10 % |
| four most frequent cores | 56 % | 56 % | 57 % | 70 % | 71 % | 74 / 67 % | 60 to 81 % |
| coupling of front and back piece | 0.621 bits | 0.635 bits | 0.569 bits | 0.724 bits | 0.722 bits | 0.781 / 0.650 bits | 0.518 to 0.913 bits |
| words in the sample | 12,553 | 8,732 | 3,821 | 27,485 | 22,385 | 12,710 / 9,675 | no range |
| distinct words | 1,204 | 1,236 | 741 | 941 | 817 | 817 / 1,147 | 487 to 1,477 |
| of them once | 60 % | 61 % | 58 % | 61 % | 59 % | 59 / 61 % | 56 to 64 % |
| once of all words | 7.5 % | 8.7 % | 11 % | 4.9 % | 5.0 % | 5.8 / 7.4 % | 2.5 to 9.9 % |
| once of the distinct words (sieve) | 60 % | 61 % | 58 % | 61 % | 59 % | 59 / 61 % | 56 to 64 % |
| distinct words per word of the text | 13 % | 14 % | 19 % | 10 % | 9.1 % | 9.1 / 13 % | 5.4 to 16 % |
| entropy of words | 7.96 | 7.92 | 7.64 | 7.50 | 7.44 | 7.23 / 7.53 | 6.85 to 7.91 |
| the ten most frequent words | 29 % | 28 % | 30 % | 34 % | 35 % | 35 / 32 % | 30 to 38 % |
| words known from B | 90 % | 90 % | 89 % | 100 % | 100 % | 100 / 100 % | no range |
| seam | 0.189 bits | 0.194 bits | 0.190 bits | 0.352 bits | 0.372 bits | 0.363 / 0.391 bits | 0.335 to 0.419 bits |
| coupling across the space (sieve) | 0.181 bits | 0.181 bits | 0.194 bits | 0.291 bits | 0.323 bits | 0.323 / 0.370 bits | 0.276 to 0.417 bits |
| seam inside a line | 191 mbit | 195 mbit | 191 mbit | 353 mbit | 373 mbit | 366 / 391 mbit | 340 to 417 mbit |
| seam across the end of a line | 2 mbit | −11 mbit | 77 mbit | 8 mbit | 8 mbit | 29 / −14 mbit | −57 to 72 mbit |
| last sign against the word | 1.15 times | 1.06 times | 1.08 times | 1.17 times | 1.17 times | 1.12 / 1.22 times | 1.01 to 1.32 times |
| `qok` after `-y` | 32 % | 35 % | 25 % | 58 % | 62 % | 66 / 56 % | 46 to 75 % |
| `ok` after `-n` | 58 % | 56 % | 61 % | 74 % | 73 % | 77 / 70 % | 63 to 84 % |
| `ch` with a prefix | 1.4 % | 1.6 % | 1.1 % | 0.9 % | 0.8 % | 0.9 / 0.8 % | 0.7 to 0.9 % |
| ending → next core | 0.057 bits | 0.066 bits | 0.038 bits | 0.116 bits | 0.121 bits | 0.118 / 0.136 bits | 0.101 to 0.153 bits |
| word linkage | 0.005 bits | 0.007 bits | 0.002 bits | 0.031 bits | 0.031 bits | 0.024 / 0.025 bits | 0.018 to 0.037 bits |
| core linkage | 0.004 bits | 0.003 bits | 0.001 bits | 0.011 bits | 0.010 bits | 0.008 / 0.008 bits | 0.006 to 0.012 bits |
| repeated pairs | 1.18 times | 1.20 times | 1.25 times | 1.13 times | 1.13 times | 1.16 / 1.23 times | 1.03 to 1.32 times |
| word after one | 1.85 times | 1.99 times | 1.88 times | 2.27 times | 1.95 times | 1.96 / 1.73 times | 1.50 to 2.20 times |
| agreement of neighbours' endings | 1.10 times | 1.12 times | 1.09 times | 0.99 times | 0.96 times | 0.93 / 1.00 times | 0.86 to 1.08 times |
| clusters of frequent words | 1.44 times | 1.64 times | 1.68 times | 1.34 times | 1.40 times | 1.49 / 1.37 times | 1.25 to 1.62 times |
| preference for endings | 179 mbit | 198 mbit | 98 mbit | 161 mbit | 156 mbit | 151 / 131 mbit | 107 to 180 mbit |
| sheet → back piece | 0.137 bits | 0.134 bits | 0.067 bits | 0.125 bits | 0.127 bits | 0.129 / 0.099 bits | 0.069 to 0.159 bits |
| own repeated words | 0.7 % | 1.0 % | 4.8 % | 1.0 % | 1.2 % | 0.7 / 2.8 % | 0.0 to 4.9 % |
| words bound to a section | 1.16 times | 1.18 times | 1.25 times | 1.04 times | 1.06 times | 0.98 / 1.17 times | 0.79 to 1.36 times |
| once: line beginning | 1.84 times | 1.67 times | 1.72 times | 2.57 times | 2.58 times | 2.14 / 2.22 times | 1.71 to 3.01 times |

### Loosely split

| measure | A | A unbroken | A broken | B | B continuous | halves of continuous B | range from continuous B |
|---|---|---|---|---|---|---|---|
| bits per sign | 2.06 | 2.08 | 2.09 | 1.82 | 1.69 | 1.69 / 1.86 | 1.51 to 2.04 |
| firmness of sign positions | 78 % | 79 % | 78 % | 79 % | 82 % | 82 / 78 % | 74 to 86 % |
| word length | 3.31 | 3.35 | 3.23 | 3.56 | 3.59 | 3.59 / 3.60 | 3.41 to 3.78 |
| spread of word length | 1.35 | 1.41 | 1.39 | 1.55 | 1.59 | 1.59 / 1.67 | 1.51 to 1.75 |
| spread of length, whole text | 1.40 | 1.41 | 1.39 | 1.60 | 1.63 | 1.60 / 1.67 | 1.52 to 1.75 |
| length of the most frequent words | 0.75 times | 0.70 times | 0.76 times | 0.91 times | 0.95 times | 0.98 / 0.94 times | 0.90 to 1.02 times |
| words outside the pattern | 1.4 % | 1.3 % | 1.5 % | 1.7 % | 1.8 % | 1.6 / 2.1 % | 1.0 to 2.7 % |
| four most frequent cores | 59 % | 59 % | 61 % | 73 % | 74 % | 76 / 70 % | 64 to 82 % |
| coupling of front and back piece | 0.582 bits | 0.600 bits | 0.519 bits | 0.722 bits | 0.721 bits | 0.777 / 0.649 bits | 0.520 to 0.906 bits |
| words in the sample | 13,104 | 9,116 | 3,988 | 28,621 | 23,225 | 13,163 / 10,062 | no range |
| distinct words | 989 | 1,059 | 669 | 794 | 700 | 700 / 943 | 457 to 1,186 |
| of them once | 50 % | 53 % | 49 % | 54 % | 55 % | 55 / 53 % | 50 to 58 % |
| once of all words | 4.9 % | 6.1 % | 8.2 % | 3.2 % | 3.4 % | 4.0 / 5.3 % | 1.6 to 7.1 % |
| once of the distinct words (sieve) | 50 % | 53 % | 49 % | 54 % | 55 % | 55 / 53 % | 50 to 58 % |
| distinct words per word of the text | 11 % | 12 % | 17 % | 8.8 % | 7.8 % | 7.8 / 10 % | 5.1 to 13 % |
| entropy of words | 7.85 | 7.83 | 7.58 | 7.38 | 7.33 | 7.16 / 7.46 | 6.79 to 7.82 |
| the ten most frequent words | 28 % | 27 % | 30 % | 34 % | 35 % | 35 / 31 % | 28 to 38 % |
| words known from B | 93 % | 93 % | 93 % | 100 % | 100 % | 100 / 100 % | no range |
| seam | 0.264 bits | 0.275 bits | 0.254 bits | 0.408 bits | 0.425 bits | 0.416 / 0.458 bits | 0.374 to 0.499 bits |
| coupling across the space (sieve) | 0.250 bits | 0.249 bits | 0.254 bits | 0.360 bits | 0.378 bits | 0.378 / 0.428 bits | 0.327 to 0.478 bits |
| seam inside a line | 266 mbit | 275 mbit | 253 mbit | 410 mbit | 427 mbit | 417 / 458 mbit | 376 to 500 mbit |
| seam across the end of a line | 5 mbit | −11 mbit | 69 mbit | 7 mbit | 8 mbit | 30 / −15 mbit | −60 to 75 mbit |
| last sign against the word | 1.33 times | 1.25 times | 1.43 times | 1.12 times | 1.10 times | 1.03 / 1.20 times | 0.85 to 1.38 times |
| `qok` after `-y` | 33 % | 36 % | 26 % | 59 % | 63 % | 67 / 57 % | 47 to 76 % |
| `ok` after `-n` | 58 % | 56 % | 61 % | 74 % | 73 % | 77 / 70 % | 64 to 84 % |
| `ch` with a prefix | 2.6 % | 2.6 % | 2.7 % | 1.1 % | 1.0 % | 1.0 / 1.1 % | 0.9 to 1.2 % |
| ending → next core | 0.064 bits | 0.067 bits | 0.047 bits | 0.112 bits | 0.121 bits | 0.123 / 0.124 bits | 0.115 to 0.130 bits |
| word linkage | 0.007 bits | 0.009 bits | 0.003 bits | 0.045 bits | 0.052 bits | 0.040 / 0.034 bits | 0.017 to 0.069 bits |
| core linkage | 0.003 bits | 0.003 bits | 0.000 bits | 0.012 bits | 0.012 bits | 0.012 / 0.011 bits | 0.009 to 0.014 bits |
| repeated pairs | 1.21 times | 1.22 times | 1.25 times | 1.13 times | 1.15 times | 1.17 / 1.27 times | 1.02 to 1.40 times |
| word after one | 2.01 times | 1.91 times | 1.93 times | 2.10 times | 2.01 times | 1.96 / 1.93 times | 1.83 to 2.11 times |
| agreement of neighbours' endings | 1.06 times | 1.09 times | 1.08 times | 0.95 times | 0.91 times | 0.89 / 0.96 times | 0.83 to 1.02 times |
| clusters of frequent words | 1.59 times | 1.71 times | 1.41 times | 1.33 times | 1.47 times | 1.58 / 1.37 times | 1.16 to 1.79 times |
| preference for endings | 169 mbit | 186 mbit | 102 mbit | 159 mbit | 150 mbit | 148 / 122 mbit | 94 to 178 mbit |
| sheet → back piece | 0.138 bits | 0.139 bits | 0.061 bits | 0.131 bits | 0.132 bits | 0.135 / 0.092 bits | 0.049 to 0.178 bits |
| own repeated words | 2.1 % | 1.0 % | 2.3 % | 0.0 % | 0.0 % | 0.7 / 0.9 % | 0.0 to 1.8 % |
| words bound to a section | 1.16 times | 1.12 times | 1.13 times | 1.04 times | 1.05 times | 1.00 / 1.15 times | 0.86 to 1.29 times |
| once: line beginning | 1.51 times | 1.42 times | 1.27 times | 2.50 times | 2.52 times | 2.15 / 2.62 times | 1.67 to 3.10 times |

### Split into standalone words

| measure | A | A unbroken | A broken | B | B continuous | halves of continuous B | range from continuous B |
|---|---|---|---|---|---|---|---|
| bits per sign | 2.03 | 2.05 | 2.05 | 1.82 | 1.73 | 1.73 / 1.87 | 1.60 to 2.00 |
| firmness of sign positions | 79 % | 80 % | 79 % | 81 % | 83 % | 83 / 81 % | 77 to 87 % |
| word length | 3.50 | 3.55 | 3.40 | 3.97 | 4.01 | 3.99 / 4.03 | 3.79 to 4.23 |
| spread of word length | 1.38 | 1.43 | 1.42 | 1.53 | 1.53 | 1.53 / 1.66 | 1.40 to 1.79 |
| spread of length, whole text | 1.43 | 1.43 | 1.42 | 1.59 | 1.61 | 1.56 / 1.66 | 1.46 to 1.76 |
| length of the most frequent words | 0.70 times | 0.72 times | 0.68 times | 0.92 times | 0.99 times | 0.95 / 0.87 times | 0.75 to 1.10 times |
| words outside the pattern | 10.0 % | 10.0 % | 9.9 % | 16 % | 16 % | 15 / 17 % | 13 to 19 % |
| four most frequent cores | 54 % | 53 % | 56 % | 62 % | 62 % | 65 / 58 % | 51 to 72 % |
| coupling of front and back piece | 0.509 bits | 0.525 bits | 0.464 bits | 0.482 bits | 0.471 bits | 0.512 / 0.418 bits | 0.325 to 0.606 bits |
| words in the sample | 12,398 | 8,606 | 3,792 | 25,695 | 20,803 | 11,827 / 8,976 | no range |
| distinct words | 1,100 | 1,153 | 696 | 906 | 819 | 819 / 1,105 | 533 to 1,391 |
| of them once | 55 % | 58 % | 55 % | 54 % | 51 % | 51 / 57 % | 46 to 62 % |
| once of all words | 6.3 % | 7.7 % | 10 % | 4.4 % | 4.6 % | 5.2 / 7.0 % | 2.3 to 9.3 % |
| once of the distinct words (sieve) | 55 % | 58 % | 55 % | 54 % | 51 % | 51 / 57 % | 46 to 62 % |
| distinct words per word of the text | 12 % | 13 % | 18 % | 10 % | 9.1 % | 9.1 / 12 % | 5.9 to 16 % |
| entropy of words | 8.06 | 8.04 | 7.74 | 7.94 | 7.98 | 7.71 / 8.02 | 7.31 to 8.42 |
| the ten most frequent words | 25 % | 24 % | 27 % | 26 % | 26 % | 26 / 23 % | 20 to 30 % |
| words known from B | 92 % | 92 % | 91 % | 100 % | 100 % | 100 / 100 % | no range |
| seam | 0.158 bits | 0.164 bits | 0.151 bits | 0.276 bits | 0.290 bits | 0.285 / 0.305 bits | 0.266 to 0.324 bits |
| coupling across the space (sieve) | 0.153 bits | 0.153 bits | 0.161 bits | 0.230 bits | 0.249 bits | 0.249 / 0.287 bits | 0.212 to 0.324 bits |
| seam inside a line | 159 mbit | 165 mbit | 152 mbit | 277 mbit | 291 mbit | 287 / 304 mbit | 270 to 322 mbit |
| seam across the end of a line | 4 mbit | −13 mbit | 69 mbit | 7 mbit | 10 mbit | 28 / −16 mbit | −60 to 73 mbit |
| last sign against the word | 1.10 times | 1.07 times | 1.02 times | 1.25 times | 1.26 times | 1.21 / 1.29 times | 1.12 to 1.38 times |
| `qok` after `-y` | 31 % | 34 % | 24 % | 58 % | 62 % | 65 / 56 % | 46 to 75 % |
| `ok` after `-n` | 58 % | 56 % | 61 % | 74 % | 73 % | 77 / 70 % | 63 to 84 % |
| `ch` with a prefix | 1.2 % | 1.4 % | 0.9 % | 0.8 % | 0.8 % | 0.9 / 0.7 % | 0.6 to 1.0 % |
| ending → next core | 0.057 bits | 0.059 bits | 0.036 bits | 0.097 bits | 0.103 bits | 0.103 / 0.110 bits | 0.096 to 0.116 bits |
| word linkage | 0.006 bits | 0.009 bits | 0.007 bits | 0.022 bits | 0.021 bits | 0.014 / 0.015 bits | 0.007 to 0.028 bits |
| core linkage | 0.004 bits | 0.003 bits | 0.001 bits | 0.007 bits | 0.008 bits | 0.005 / 0.006 bits | 0.001 to 0.012 bits |
| repeated pairs | 1.21 times | 1.22 times | 1.27 times | 1.20 times | 1.21 times | 1.25 / 1.39 times | 1.03 to 1.56 times |
| word after one | 1.74 times | 1.94 times | 2.00 times | 2.42 times | 2.17 times | 2.32 / 2.24 times | 2.03 to 2.46 times |
| agreement of neighbours' endings | 1.13 times | 1.14 times | 1.11 times | 1.04 times | 1.02 times | 1.00 / 1.07 times | 0.94 to 1.14 times |
| clusters of frequent words | 1.54 times | 1.64 times | 1.65 times | 1.46 times | 1.54 times | 1.61 / 1.42 times | 1.23 to 1.80 times |
| preference for endings | 184 mbit | 194 mbit | 96 mbit | 170 mbit | 159 mbit | 162 / 120 mbit | 78 to 205 mbit |
| sheet → back piece | 0.137 bits | 0.133 bits | 0.062 bits | 0.122 bits | 0.130 bits | 0.130 / 0.082 bits | 0.034 to 0.178 bits |
| own repeated words | 2.2 % | 3.2 % | 0.0 % | 1.4 % | 0.9 % | 1.5 / 3.0 % | 0.0 to 5.2 % |
| words bound to a section | 1.12 times | 1.22 times | 1.21 times | 1.03 times | 1.02 times | 1.04 / 1.04 times | 0.97 to 1.09 times |
| once: line beginning | 1.77 times | 1.66 times | 1.44 times | 2.54 times | 2.40 times | 2.03 / 2.30 times | 1.65 to 2.78 times |

### Bucket corpus

| measure | A | A unbroken | A broken | B | B continuous | halves of continuous B | range from continuous B |
|---|---|---|---|---|---|---|---|
| bits per sign | 2.11 | 2.12 | 2.13 | 1.85 | 1.80 | 1.80 / 1.92 | 1.68 to 2.04 |
| firmness of sign positions | 77 % | 78 % | 77 % | 80 % | 80 % | 80 / 80 % | 76 to 85 % |
| word length | 3.90 | 3.95 | 3.79 | 4.43 | 4.49 | 4.47 / 4.52 | 4.25 to 4.74 |
| spread of word length | 1.33 | 1.36 | 1.38 | 1.44 | 1.43 | 1.43 / 1.51 | 1.35 to 1.59 |
| spread of length, whole text | 1.37 | 1.36 | 1.38 | 1.47 | 1.48 | 1.45 / 1.51 | 1.37 to 1.58 |
| length of the most frequent words | 0.77 times | 0.79 times | 0.75 times | 0.95 times | 0.95 times | 0.92 / 0.95 times | 0.87 to 1.00 times |
| words outside the pattern | 17 % | 17 % | 17 % | 25 % | 26 % | 25 / 27 % | 23 to 29 % |
| four most frequent cores | 51 % | 50 % | 53 % | 55 % | 55 % | 59 / 51 % | 43 to 67 % |
| coupling of front and back piece | 0.302 bits | 0.319 bits | 0.254 bits | 0.319 bits | 0.306 bits | 0.341 / 0.264 bits | 0.187 to 0.418 bits |
| words in the sample | 11,133 | 7,736 | 3,397 | 23,050 | 18,574 | 10,557 / 8,017 | no range |
| distinct words | 1,645 | 1,558 | 918 | 1,418 | 1,394 | 1,394 / 1,543 | 1,245 to 1,692 |
| of them once | 62 % | 65 % | 65 % | 63 % | 62 % | 62 / 63 % | 59 to 66 % |
| once of all words | 11 % | 13 % | 18 % | 8.0 % | 8.5 % | 9.9 / 12 % | 4.8 to 16 % |
| once of the distinct words (sieve) | 62 % | 65 % | 65 % | 63 % | 62 % | 62 / 63 % | 59 to 66 % |
| distinct words per word of the text | 18 % | 20 % | 27 % | 16 % | 15 % | 15 / 19 % | 12 to 23 % |
| entropy of words | 8.60 | 8.52 | 8.19 | 8.57 | 8.59 | 8.27 / 8.58 | 7.84 to 9.02 |
| the ten most frequent words | 23 % | 23 % | 26 % | 23 % | 24 % | 24 / 22 % | 19 to 27 % |
| words known from B | 86 % | 87 % | 85 % | 100 % | 100 % | 100 / 100 % | no range |
| seam | 0.146 bits | 0.148 bits | 0.148 bits | 0.268 bits | 0.283 bits | 0.274 / 0.300 bits | 0.248 to 0.326 bits |
| coupling across the space (sieve) | 0.142 bits | 0.138 bits | 0.162 bits | 0.228 bits | 0.237 bits | 0.237 / 0.282 bits | 0.193 to 0.326 bits |
| seam inside a line | 147 mbit | 147 mbit | 151 mbit | 269 mbit | 284 mbit | 277 / 300 mbit | 253 to 324 mbit |
| seam across the end of a line | 5 mbit | −8 mbit | 77 mbit | 7 mbit | 8 mbit | 27 / −12 mbit | −50 to 66 mbit |
| last sign against the word | 1.31 times | 1.27 times | 1.32 times | 1.39 times | 1.40 times | 1.31 / 1.50 times | 1.12 to 1.69 times |
| `qok` after `-y` | 33 % | 36 % | 25 % | 58 % | 62 % | 66 / 56 % | 47 to 75 % |
| `ok` after `-n` | 58 % | 56 % | 62 % | 74 % | 73 % | 77 / 70 % | 64 to 84 % |
| `ch` with a prefix | 2.3 % | 2.5 % | 1.8 % | 1.3 % | 1.3 % | 1.1 / 1.5 % | 0.8 to 1.9 % |
| ending → next core | 0.051 bits | 0.053 bits | 0.028 bits | 0.092 bits | 0.095 bits | 0.088 / 0.111 bits | 0.065 to 0.134 bits |
| word linkage | 0.003 bits | 0.006 bits | 0.003 bits | 0.010 bits | 0.010 bits | 0.009 / 0.004 bits | −0.002 to 0.015 bits |
| core linkage | 0.002 bits | 0.001 bits | 0.000 bits | 0.004 bits | 0.003 bits | 0.001 / 0.002 bits | −0.001 to 0.005 bits |
| repeated pairs | 1.25 times | 1.25 times | 1.29 times | 1.21 times | 1.25 times | 1.27 / 1.38 times | 1.12 to 1.52 times |
| word after one | 2.04 times | 1.86 times | 1.71 times | 2.28 times | 2.25 times | 2.21 / 1.82 times | 1.40 to 2.68 times |
| agreement of neighbours' endings | 1.12 times | 1.13 times | 1.12 times | 1.02 times | 1.01 times | 0.99 / 1.04 times | 0.94 to 1.09 times |
| clusters of frequent words | 1.56 times | 1.55 times | 1.52 times | 1.55 times | 1.70 times | 1.87 / 1.41 times | 0.96 to 2.32 times |
| preference for endings | 176 mbit | 187 mbit | 89 mbit | 178 mbit | 174 mbit | 174 / 132 mbit | 90 to 216 mbit |
| sheet → back piece | 0.133 bits | 0.122 bits | 0.056 bits | 0.132 bits | 0.137 bits | 0.147 / 0.094 bits | 0.040 to 0.200 bits |
| own repeated words | 3.3 % | 3.5 % | 8.1 % | 1.6 % | 1.5 % | 4.3 / 2.2 % | 0.0 to 7.1 % |
| words bound to a section | 1.19 times | 1.14 times | 1.29 times | 1.05 times | 1.09 times | 1.09 / 1.05 times | 0.99 to 1.15 times |
| once: line beginning | 1.37 times | 1.42 times | 1.27 times | 1.96 times | 1.97 times | 1.73 / 1.87 times | 1.49 to 2.21 times |

## Dense text only

Dense text is the lines of paragraphs that no drawing breaks, on all pages (continuous B above takes only recipes, pages with text and baths). The sample is a selection of lines, the form of the text does not change; dense A is the column "A unbroken" in the tables above. The samples differ in length (the number of words is in the table) and the measures of vocabulary depend on length.

### As written

| measure | B | dense B | hands 1 / 2 / 3 | hands 1 / 2 / 3, dense text |
|---|---|---|---|---|
| bits per sign | 1.89 | 1.85 | 2.15 / 1.83 / 1.96 | 2.15 / 1.84 / 1.96 |
| firmness of sign positions | 80 % | 81 % | 77 / 81 / 80 % | 78 / 81 / 80 % |
| word length | 4.50 | 4.52 | 3.98 / 4.36 / 4.60 | 4.02 / 4.39 / 4.61 |
| spread of word length | 1.54 | 1.53 | 1.48 / 1.53 / 1.59 | 1.50 / 1.53 / 1.59 |
| spread of length, whole text | 1.57 | 1.58 | 1.51 / 1.53 / 1.60 | 1.50 / 1.53 / 1.60 |
| length of the most frequent words | 0.95 times | 0.96 times | 0.72 / 0.94 / 0.86 times | 0.71 / 0.93 / 0.86 times |
| words outside the pattern | 28 % | 28 % | 22 / 25 / 31 % | 22 / 25 / 31 % |
| four most frequent cores | 54 % | 53 % | 46 / 59 / 49 % | 45 / 59 / 49 % |
| coupling of front and back piece | 0.326 bits | 0.321 bits | 0.353 / 0.394 / 0.267 bits | 0.359 / 0.394 / 0.265 bits |
| words in the sample | 23,084 | 21,404 | 10,481 / 10,806 / 11,703 | 7,024 / 9,574 / 11,520 |
| distinct words | 1,732 | 1,695 | 2,112 / 1,603 / 2,179 | 1,818 / 1,642 / 2,188 |
| of them once | 66 % | 65 % | 67 / 65 / 66 % | 68 / 65 / 66 % |
| once of all words | 11 % | 11 % | 15 / 11 / 15 % | 18 / 12 / 15 % |
| once of the distinct words (sieve) | 66 % | 65 % | 67 / 65 / 66 % | 68 / 65 / 66 % |
| distinct words per word of the text | 19 % | 19 % | 23 / 18 / 24 % | 26 / 18 / 24 % |
| entropy of words | 8.91 | 8.97 | 9.00 / 8.40 / 9.15 | 8.89 / 8.35 / 9.14 |
| the ten most frequent words | 23 % | 24 % | 21 / 25 / 20 % | 21 / 25 / 20 % |
| words known from B | 100 % | 100 % | 81 / 100 / 99 % | 81 / 100 / 99 % |
| seam | 0.244 bits | 0.247 bits | 0.139 / 0.259 / 0.239 bits | 0.147 / 0.259 / 0.240 bits |
| coupling across the space (sieve) | 0.239 bits | 0.234 bits | 0.137 / 0.246 / 0.249 bits | 0.145 / 0.236 / 0.250 bits |
| seam inside a line | 247 mbit | 249 mbit | 139 / 262 / 239 mbit | 149 / 263 / 240 mbit |
| seam across the end of a line | 5 mbit | 6 mbit | 1 / 6 / 3 mbit | −13 / 12 / 1 mbit |
| last sign against the word | 1.38 times | 1.39 times | 1.30 / 1.23 / 1.48 times | 1.25 / 1.25 / 1.45 times |
| `qok` after `-y` | 59 % | 60 % | 32 / 62 / 55 % | 35 / 64 / 55 % |
| `ok` after `-n` | 74 % | 74 % | 56 / 78 / 73 % | 55 / 77 / 73 % |
| `ch` with a prefix | 1.0 % | 1.0 % | 1.6 / 0.9 / 1.2 % | 1.8 / 0.8 / 1.2 % |
| ending → next core | 0.082 bits | 0.082 bits | 0.028 / 0.079 / 0.069 bits | 0.035 / 0.074 / 0.069 bits |
| word linkage | 0.005 bits | 0.005 bits | 0.002 / 0.003 / 0.002 bits | 0.002 / 0.002 / 0.001 bits |
| core linkage | 0.003 bits | 0.004 bits | 0.000 / 0.001 / 0.001 bits | 0.000 / 0.002 / 0.002 bits |
| repeated pairs | 1.24 times | 1.24 times | 1.29 / 1.25 / 1.39 times | 1.29 / 1.26 / 1.39 times |
| word after one | 2.47 times | 2.27 times | 2.01 / 2.32 / 2.28 times | 1.46 / 2.22 / 2.21 times |
| agreement of neighbours' endings | 1.04 times | 1.03 times | 1.14 / 1.02 / 1.06 times | 1.14 / 1.01 / 1.07 times |
| clusters of frequent words | 1.54 times | 1.59 times | 1.44 / 1.70 / 1.40 times | 1.38 / 1.72 / 1.39 times |
| preference for endings | 169 mbit | 171 mbit | 149 / 172 / 150 mbit | 153 / 159 / 148 mbit |
| sheet → back piece | 0.123 bits | 0.126 bits | 0.095 / 0.121 / 0.114 bits | 0.077 / 0.116 / 0.115 bits |
| own repeated words | 1.6 % | 0.8 % | 5.2 / 5.0 / 3.1 % | 6.4 / 5.7 / 3.1 % |
| words bound to a section | 1.10 times | 1.06 times | 1.12 / 1.11 / 1.12 times | 1.16 / 1.09 / 1.09 times |
| once: line beginning | 2.43 times | 2.45 times | 1.85 / 2.33 / 2.35 times | 1.91 / 2.29 / 2.40 times |

### Cleaned

| measure | B | dense B | hands 1 / 2 / 3 | hands 1 / 2 / 3, dense text |
|---|---|---|---|---|
| bits per sign | 1.84 | 1.81 | 2.08 / 1.78 / 1.92 | 2.08 / 1.79 / 1.92 |
| firmness of sign positions | 81 % | 81 % | 78 / 81 / 81 % | 79 / 81 / 81 % |
| word length | 4.46 | 4.48 | 3.92 / 4.33 / 4.57 | 3.96 / 4.36 / 4.57 |
| spread of word length | 1.54 | 1.54 | 1.48 / 1.53 / 1.59 | 1.50 / 1.53 / 1.59 |
| spread of length, whole text | 1.58 | 1.58 | 1.50 / 1.53 / 1.60 | 1.50 / 1.53 / 1.60 |
| length of the most frequent words | 0.95 times | 0.97 times | 0.73 / 0.95 / 0.86 times | 0.73 / 0.94 / 0.86 times |
| words outside the pattern | 27 % | 28 % | 20 / 24 / 30 % | 20 / 25 / 30 % |
| four most frequent cores | 54 % | 54 % | 47 / 60 / 49 % | 46 / 60 / 49 % |
| coupling of front and back piece | 0.341 bits | 0.336 bits | 0.397 / 0.416 / 0.280 bits | 0.409 / 0.413 / 0.277 bits |
| words in the sample | 22,873 | 21,218 | 10,246 / 10,711 / 11,591 | 6,888 / 9,495 / 11,411 |
| distinct words | 1,595 | 1,566 | 1,929 / 1,467 / 2,027 | 1,623 / 1,514 / 2,039 |
| of them once | 65 % | 65 % | 67 / 64 / 66 % | 67 / 64 / 66 % |
| once of all words | 9.8 % | 10 % | 14 / 10 / 14 % | 16 / 11 / 14 % |
| once of the distinct words (sieve) | 65 % | 65 % | 67 / 64 / 66 % | 67 / 64 / 66 % |
| distinct words per word of the text | 18 % | 17 % | 21 / 16 / 23 % | 24 / 17 / 23 % |
| entropy of words | 8.72 | 8.77 | 8.72 / 8.20 / 8.96 | 8.61 / 8.14 / 8.95 |
| the ten most frequent words | 25 % | 25 % | 23 / 27 / 21 % | 23 / 27 / 21 % |
| words known from B | 100 % | 100 % | 83 / 100 / 99 % | 84 / 100 / 99 % |
| seam | 0.242 bits | 0.245 bits | 0.139 / 0.257 / 0.235 bits | 0.147 / 0.255 / 0.235 bits |
| coupling across the space (sieve) | 0.219 bits | 0.217 bits | 0.127 / 0.227 / 0.227 bits | 0.138 / 0.221 / 0.228 bits |
| seam inside a line | 244 mbit | 246 mbit | 140 / 260 / 236 mbit | 149 / 259 / 236 mbit |
| seam across the end of a line | 6 mbit | 7 mbit | 1 / 4 / −4 mbit | −10 / 5 / −2 mbit |
| last sign against the word | 1.30 times | 1.31 times | 1.15 / 1.17 / 1.40 times | 1.14 / 1.17 / 1.40 times |
| `qok` after `-y` | 59 % | 60 % | 32 / 63 / 55 % | 35 / 64 / 55 % |
| `ok` after `-n` | 74 % | 73 % | 57 / 78 / 72 % | 55 / 77 / 72 % |
| `ch` with a prefix | 1.0 % | 0.9 % | 1.5 / 0.9 / 1.1 % | 1.7 / 0.8 / 1.1 % |
| ending → next core | 0.085 bits | 0.085 bits | 0.031 / 0.087 / 0.082 bits | 0.030 / 0.084 / 0.081 bits |
| word linkage | 0.004 bits | 0.005 bits | 0.001 / 0.003 / 0.002 bits | 0.002 / 0.002 / 0.001 bits |
| core linkage | 0.002 bits | 0.003 bits | 0.001 / 0.001 / 0.001 bits | 0.000 / 0.001 / 0.002 bits |
| repeated pairs | 1.19 times | 1.20 times | 1.20 / 1.22 / 1.33 times | 1.27 / 1.23 / 1.34 times |
| word after one | 2.45 times | 2.30 times | 1.70 / 2.22 / 2.06 times | 1.69 / 2.24 / 2.01 times |
| agreement of neighbours' endings | 1.04 times | 1.04 times | 1.14 / 1.02 / 1.05 times | 1.18 / 1.02 / 1.06 times |
| clusters of frequent words | 1.50 times | 1.64 times | 1.52 / 1.59 / 1.30 times | 1.46 / 1.76 / 1.34 times |
| preference for endings | 168 mbit | 169 mbit | 146 / 161 / 148 mbit | 154 / 172 / 148 mbit |
| sheet → back piece | 0.130 bits | 0.128 bits | 0.092 / 0.121 / 0.111 bits | 0.069 / 0.122 / 0.115 bits |
| own repeated words | 1.6 % | 1.7 % | 5.3 / 4.2 / 3.1 % | 9.2 / 4.8 / 3.2 % |
| words bound to a section | 1.04 times | 0.98 times | 1.12 / 1.11 / 1.05 times | 1.18 / 1.09 / 1.15 times |
| once: line beginning | 2.11 times | 2.10 times | 1.59 / 1.81 / 1.92 times | 1.52 / 1.74 / 1.98 times |

### Carefully split

| measure | B | dense B | hands 1 / 2 / 3 | hands 1 / 2 / 3, dense text |
|---|---|---|---|---|
| bits per sign | 1.79 | 1.74 | 2.03 / 1.74 / 1.87 | 2.03 / 1.70 / 1.87 |
| firmness of sign positions | 82 % | 83 % | 80 / 82 / 80 % | 80 / 83 / 80 % |
| word length | 3.71 | 3.72 | 3.45 / 3.65 / 3.74 | 3.49 / 3.67 / 3.74 |
| spread of word length | 1.58 | 1.60 | 1.35 / 1.58 / 1.65 | 1.40 / 1.59 / 1.66 |
| spread of length, whole text | 1.63 | 1.64 | 1.40 / 1.57 / 1.67 | 1.40 / 1.57 / 1.67 |
| length of the most frequent words | 0.94 times | 0.94 times | 0.75 / 0.92 / 0.95 times | 0.76 / 0.93 / 0.95 times |
| words outside the pattern | 8.0 % | 8.0 % | 8.1 / 6.7 / 8.8 % | 7.9 / 6.6 / 8.7 % |
| four most frequent cores | 70 % | 70 % | 56 / 75 / 67 % | 55 / 75 / 67 % |
| coupling of front and back piece | 0.724 bits | 0.719 bits | 0.624 / 0.808 / 0.644 bits | 0.639 / 0.812 / 0.645 bits |
| words in the sample | 27,485 | 25,558 | 11,630 / 12,693 / 14,160 | 7,809 / 11,274 / 13,951 |
| distinct words | 941 | 896 | 1,202 / 855 / 1,173 | 1,139 / 828 / 1,171 |
| of them once | 61 % | 61 % | 59 / 61 / 63 % | 61 / 60 / 63 % |
| once of all words | 4.9 % | 5.0 % | 7.5 / 5.1 / 6.9 % | 8.8 / 5.1 / 6.9 % |
| once of the distinct words (sieve) | 61 % | 61 % | 59 / 61 / 63 % | 61 / 60 / 63 % |
| distinct words per word of the text | 10 % | 10.0 % | 13 / 9.5 / 13 % | 15 / 9.2 / 13 % |
| entropy of words | 7.50 | 7.48 | 7.90 / 7.16 / 7.69 | 7.84 / 7.11 / 7.68 |
| the ten most frequent words | 34 % | 34 % | 29 / 35 / 31 % | 29 / 35 / 31 % |
| words known from B | 100 % | 100 % | 90 / 100 / 99 % | 90 / 100 / 99 % |
| seam | 0.352 bits | 0.359 bits | 0.197 / 0.350 / 0.353 bits | 0.203 / 0.358 / 0.356 bits |
| coupling across the space (sieve) | 0.291 bits | 0.312 bits | 0.188 / 0.304 / 0.332 bits | 0.187 / 0.321 / 0.335 bits |
| seam inside a line | 353 mbit | 361 mbit | 198 / 354 / 354 mbit | 204 / 361 / 356 mbit |
| seam across the end of a line | 8 mbit | 8 mbit | 2 / 4 / −1 mbit | −7 / 1 / −8 mbit |
| last sign against the word | 1.17 times | 1.19 times | 1.08 / 1.00 / 1.23 times | 1.08 / 1.01 / 1.23 times |
| `qok` after `-y` | 58 % | 59 % | 31 / 61 / 54 % | 34 / 63 / 55 % |
| `ok` after `-n` | 74 % | 73 % | 57 / 78 / 72 % | 55 / 77 / 72 % |
| `ch` with a prefix | 0.9 % | 0.8 % | 1.5 / 0.8 / 1.0 % | 1.6 / 0.7 / 1.0 % |
| ending → next core | 0.116 bits | 0.116 bits | 0.056 / 0.118 / 0.115 bits | 0.061 / 0.117 / 0.112 bits |
| word linkage | 0.031 bits | 0.037 bits | 0.005 / 0.021 / 0.022 bits | 0.006 / 0.021 / 0.018 bits |
| core linkage | 0.011 bits | 0.012 bits | 0.004 / 0.006 / 0.005 bits | 0.004 / 0.007 / 0.007 bits |
| repeated pairs | 1.13 times | 1.13 times | 1.18 / 1.14 / 1.19 times | 1.21 / 1.14 / 1.21 times |
| word after one | 2.27 times | 2.05 times | 1.72 / 2.00 / 1.95 times | 1.78 / 1.82 / 1.98 times |
| agreement of neighbours' endings | 0.99 times | 0.99 times | 1.11 / 0.96 / 1.01 times | 1.16 / 0.96 / 1.02 times |
| clusters of frequent words | 1.34 times | 1.41 times | 1.55 / 1.54 / 1.46 times | 1.64 / 1.62 / 1.44 times |
| preference for endings | 161 mbit | 160 mbit | 152 / 158 / 148 mbit | 163 / 156 / 147 mbit |
| sheet → back piece | 0.125 bits | 0.129 bits | 0.097 / 0.115 / 0.131 bits | 0.092 / 0.111 / 0.122 bits |
| own repeated words | 1.0 % | 1.4 % | 0.8 / 2.1 / 1.9 % | 2.3 / 0.8 / 2.6 % |
| words bound to a section | 1.04 times | 1.02 times | 1.09 / 0.92 / 1.13 times | 1.03 / 0.99 / 1.07 times |
| once: line beginning | 2.57 times | 2.57 times | 1.78 / 2.28 / 2.54 times | 1.58 / 2.12 / 2.61 times |

### Loosely split

| measure | B | dense B | hands 1 / 2 / 3 | hands 1 / 2 / 3, dense text |
|---|---|---|---|---|
| bits per sign | 1.82 | 1.77 | 2.06 / 1.76 / 1.90 | 2.06 / 1.72 / 1.90 |
| firmness of sign positions | 79 % | 81 % | 78 / 80 / 78 % | 79 / 82 / 78 % |
| word length | 3.56 | 3.58 | 3.31 / 3.53 / 3.58 | 3.34 / 3.55 / 3.59 |
| spread of word length | 1.55 | 1.58 | 1.35 / 1.55 / 1.61 | 1.40 / 1.58 / 1.61 |
| spread of length, whole text | 1.60 | 1.61 | 1.40 / 1.55 / 1.63 | 1.40 / 1.56 / 1.63 |
| length of the most frequent words | 0.91 times | 0.95 times | 0.76 / 0.99 / 0.95 times | 0.70 / 0.96 / 0.95 times |
| words outside the pattern | 1.7 % | 1.8 % | 1.2 / 1.5 / 2.0 % | 1.1 / 1.5 / 2.0 % |
| four most frequent cores | 73 % | 73 % | 59 / 77 / 70 % | 58 / 78 / 70 % |
| coupling of front and back piece | 0.722 bits | 0.721 bits | 0.583 / 0.803 / 0.648 bits | 0.599 / 0.807 / 0.647 bits |
| words in the sample | 28,621 | 26,602 | 12,153 / 13,126 / 14,774 | 8,165 / 11,653 / 14,548 |
| distinct words | 794 | 767 | 981 / 734 / 962 | 981 / 711 / 962 |
| of them once | 54 % | 55 % | 49 / 54 / 55 % | 51 / 53 / 55 % |
| once of all words | 3.2 % | 3.3 % | 4.9 / 3.8 / 4.6 % | 6.2 / 3.9 / 4.6 % |
| once of the distinct words (sieve) | 54 % | 55 % | 49 / 54 / 55 % | 51 / 53 / 55 % |
| distinct words per word of the text | 8.8 % | 8.5 % | 11 / 8.2 / 11 % | 12 / 7.9 / 11 % |
| entropy of words | 7.38 | 7.36 | 7.79 / 7.08 / 7.59 | 7.75 / 7.04 / 7.58 |
| the ten most frequent words | 34 % | 34 % | 28 / 35 / 29 % | 28 / 34 / 29 % |
| words known from B | 100 % | 100 % | 93 / 100 / 100 % | 93 / 100 / 100 % |
| seam | 0.408 bits | 0.416 bits | 0.271 / 0.412 / 0.419 bits | 0.281 / 0.419 / 0.419 bits |
| coupling across the space (sieve) | 0.360 bits | 0.377 bits | 0.260 / 0.368 / 0.380 bits | 0.256 / 0.387 / 0.384 bits |
| seam inside a line | 410 mbit | 417 mbit | 271 / 415 / 418 mbit | 283 / 422 / 420 mbit |
| seam across the end of a line | 7 mbit | 4 mbit | 2 / 2 / −5 mbit | −12 / 3 / −4 mbit |
| last sign against the word | 1.12 times | 1.12 times | 1.40 / 1.01 / 1.19 times | 1.30 / 1.00 / 1.18 times |
| `qok` after `-y` | 59 % | 60 % | 32 / 63 / 55 % | 35 / 64 / 55 % |
| `ok` after `-n` | 74 % | 73 % | 57 / 78 / 72 % | 55 / 77 / 72 % |
| `ch` with a prefix | 1.1 % | 1.0 % | 2.7 / 0.9 / 1.2 % | 2.7 / 0.8 / 1.2 % |
| ending → next core | 0.112 bits | 0.115 bits | 0.064 / 0.123 / 0.111 bits | 0.068 / 0.122 / 0.111 bits |
| word linkage | 0.045 bits | 0.053 bits | 0.005 / 0.034 / 0.035 bits | 0.007 / 0.037 / 0.036 bits |
| core linkage | 0.012 bits | 0.013 bits | 0.003 / 0.007 / 0.004 bits | 0.003 / 0.011 / 0.007 bits |
| repeated pairs | 1.13 times | 1.14 times | 1.19 / 1.17 / 1.22 times | 1.21 / 1.17 / 1.22 times |
| word after one | 2.10 times | 2.18 times | 2.17 / 2.14 / 1.97 times | 1.98 / 1.87 / 1.98 times |
| agreement of neighbours' endings | 0.95 times | 0.95 times | 1.07 / 0.92 / 0.96 times | 1.09 / 0.93 / 0.96 times |
| clusters of frequent words | 1.33 times | 1.37 times | 1.63 / 1.62 / 1.30 times | 1.72 / 1.55 / 1.46 times |
| preference for endings | 159 mbit | 158 mbit | 140 / 162 / 148 mbit | 145 / 152 / 144 mbit |
| sheet → back piece | 0.131 bits | 0.128 bits | 0.095 / 0.118 / 0.124 bits | 0.084 / 0.113 / 0.122 bits |
| own repeated words | 0.0 % | 0.3 % | 0.7 / 1.4 / 0.6 % | 1.1 / 1.6 / 0.0 % |
| words bound to a section | 1.04 times | 1.10 times | 1.05 / 1.09 / 1.18 times | 1.24 / 1.06 / 1.11 times |
| once: line beginning | 2.50 times | 2.55 times | 1.45 / 2.19 / 2.53 times | 1.34 / 2.23 / 2.60 times |

### Split into standalone words

| measure | B | dense B | hands 1 / 2 / 3 | hands 1 / 2 / 3, dense text |
|---|---|---|---|---|
| bits per sign | 1.82 | 1.77 | 2.02 / 1.77 / 1.89 | 2.03 / 1.74 / 1.88 |
| firmness of sign positions | 81 % | 82 % | 80 / 82 / 81 % | 80 / 82 / 81 % |
| word length | 3.97 | 3.99 | 3.49 / 3.91 / 4.00 | 3.54 / 3.94 / 4.00 |
| spread of word length | 1.53 | 1.53 | 1.39 / 1.52 / 1.61 | 1.43 / 1.52 / 1.61 |
| spread of length, whole text | 1.59 | 1.59 | 1.43 / 1.52 / 1.63 | 1.43 / 1.52 / 1.63 |
| length of the most frequent words | 0.92 times | 0.97 times | 0.72 / 0.93 / 0.86 times | 0.72 / 0.93 / 0.86 times |
| words outside the pattern | 16 % | 16 % | 9.8 / 15 / 17 % | 9.7 / 15 / 17 % |
| four most frequent cores | 62 % | 62 % | 54 / 67 / 59 % | 53 / 67 / 59 % |
| coupling of front and back piece | 0.482 bits | 0.478 bits | 0.508 / 0.540 / 0.437 bits | 0.525 / 0.537 / 0.435 bits |
| words in the sample | 25,695 | 23,857 | 11,497 / 11,849 / 13,236 | 7,705 / 10,502 / 13,036 |
| distinct words | 906 | 851 | 1,104 / 829 / 1,135 | 1,065 / 798 / 1,131 |
| of them once | 54 % | 53 % | 55 / 52 / 57 % | 57 / 50 / 56 % |
| once of all words | 4.4 % | 4.5 % | 6.4 / 4.3 / 6.4 % | 7.9 / 4.3 / 6.4 % |
| once of the distinct words (sieve) | 54 % | 53 % | 55 / 52 / 57 % | 57 / 50 / 56 % |
| distinct words per word of the text | 10 % | 9.5 % | 12 / 9.2 / 13 % | 14 / 8.9 / 13 % |
| entropy of words | 7.94 | 7.95 | 8.00 / 7.62 / 8.14 | 7.96 / 7.58 / 8.13 |
| the ten most frequent words | 26 % | 26 % | 26 / 27 / 23 % | 25 / 27 / 23 % |
| words known from B | 100 % | 100 % | 91 / 100 / 99 % | 92 / 100 / 100 % |
| seam | 0.276 bits | 0.281 bits | 0.162 / 0.282 / 0.278 bits | 0.170 / 0.281 / 0.280 bits |
| coupling across the space (sieve) | 0.230 bits | 0.246 bits | 0.157 / 0.251 / 0.262 bits | 0.157 / 0.250 / 0.263 bits |
| seam inside a line | 277 mbit | 281 mbit | 163 / 283 / 278 mbit | 171 / 284 / 280 mbit |
| seam across the end of a line | 7 mbit | 9 mbit | 0 / 2 / −6 mbit | −8 / −3 / −5 mbit |
| last sign against the word | 1.25 times | 1.27 times | 1.14 / 1.13 / 1.28 times | 1.08 / 1.13 / 1.27 times |
| `qok` after `-y` | 58 % | 59 % | 30 / 61 / 54 % | 33 / 62 / 54 % |
| `ok` after `-n` | 74 % | 73 % | 57 / 78 / 72 % | 55 / 77 / 72 % |
| `ch` with a prefix | 0.8 % | 0.8 % | 1.2 / 0.8 / 1.0 % | 1.4 / 0.7 / 1.0 % |
| ending → next core | 0.097 bits | 0.098 bits | 0.055 / 0.107 / 0.099 bits | 0.063 / 0.100 / 0.091 bits |
| word linkage | 0.022 bits | 0.025 bits | 0.005 / 0.011 / 0.015 bits | 0.006 / 0.012 / 0.011 bits |
| core linkage | 0.007 bits | 0.009 bits | 0.003 / 0.003 / 0.006 bits | 0.002 / 0.004 / 0.007 bits |
| repeated pairs | 1.20 times | 1.20 times | 1.20 / 1.20 / 1.31 times | 1.23 / 1.20 / 1.32 times |
| word after one | 2.42 times | 2.41 times | 1.97 / 2.41 / 1.87 times | 1.55 / 2.38 / 1.94 times |
| agreement of neighbours' endings | 1.04 times | 1.05 times | 1.12 / 1.03 / 1.04 times | 1.15 / 1.02 / 1.06 times |
| clusters of frequent words | 1.46 times | 1.50 times | 1.46 / 1.68 / 1.40 times | 1.55 / 1.68 / 1.40 times |
| preference for endings | 170 mbit | 159 mbit | 154 / 162 / 149 mbit | 156 / 168 / 151 mbit |
| sheet → back piece | 0.122 bits | 0.122 bits | 0.096 / 0.113 / 0.118 bits | 0.081 / 0.118 / 0.118 bits |
| own repeated words | 1.4 % | 0.8 % | 2.4 / 2.3 / 2.0 % | 4.7 / 1.7 / 1.4 % |
| words bound to a section | 1.03 times | 1.08 times | 1.16 / 1.04 / 1.08 times | 1.19 / 0.99 / 1.03 times |
| once: line beginning | 2.54 times | 2.47 times | 1.69 / 2.11 / 2.46 times | 1.55 / 1.99 / 2.53 times |

### Bucket corpus

| measure | B | dense B | hands 1 / 2 / 3 | hands 1 / 2 / 3, dense text |
|---|---|---|---|---|
| bits per sign | 1.85 | 1.83 | 2.11 / 1.80 / 1.93 | 2.10 / 1.82 / 1.93 |
| firmness of sign positions | 80 % | 80 % | 77 / 80 / 79 % | 78 / 80 / 79 % |
| word length | 4.43 | 4.45 | 3.89 / 4.36 / 4.47 | 3.94 / 4.39 / 4.47 |
| spread of word length | 1.44 | 1.43 | 1.34 / 1.44 / 1.48 | 1.35 / 1.43 / 1.49 |
| spread of length, whole text | 1.47 | 1.47 | 1.36 / 1.43 / 1.49 | 1.35 / 1.43 / 1.50 |
| length of the most frequent words | 0.95 times | 0.94 times | 0.77 / 0.90 / 0.94 times | 0.79 / 0.92 / 0.95 times |
| words outside the pattern | 25 % | 25 % | 17 / 24 / 26 % | 17 / 24 / 26 % |
| four most frequent cores | 55 % | 54 % | 51 / 61 / 51 % | 49 / 61 / 51 % |
| coupling of front and back piece | 0.319 bits | 0.314 bits | 0.302 / 0.375 / 0.271 bits | 0.320 / 0.374 / 0.270 bits |
| words in the sample | 23,050 | 21,394 | 10,330 / 10,633 / 11,856 | 6,933 / 9,422 / 11,675 |
| distinct words | 1,418 | 1,383 | 1,664 / 1,339 / 1,682 | 1,420 / 1,346 / 1,678 |
| of them once | 63 % | 61 % | 63 / 62 / 63 % | 64 / 60 / 63 % |
| once of all words | 8.0 % | 8.1 % | 11 / 8.8 / 11 % | 13 / 8.8 / 11 % |
| once of the distinct words (sieve) | 63 % | 61 % | 63 / 62 / 63 % | 64 / 60 / 63 % |
| distinct words per word of the text | 16 % | 15 % | 18 / 15 / 19 % | 20 / 15 / 19 % |
| entropy of words | 8.57 | 8.61 | 8.52 / 8.13 / 8.72 | 8.41 / 8.09 / 8.71 |
| the ten most frequent words | 23 % | 23 % | 24 / 24 / 21 % | 24 / 25 / 21 % |
| words known from B | 100 % | 100 % | 86 / 100 / 99 % | 87 / 100 / 99 % |
| seam | 0.268 bits | 0.272 bits | 0.147 / 0.268 / 0.271 bits | 0.147 / 0.270 / 0.271 bits |
| coupling across the space (sieve) | 0.228 bits | 0.231 bits | 0.139 / 0.231 / 0.256 bits | 0.138 / 0.234 / 0.256 bits |
| seam inside a line | 269 mbit | 273 mbit | 148 / 271 / 270 mbit | 149 / 273 / 272 mbit |
| seam across the end of a line | 7 mbit | 7 mbit | 1 / 3 / −3 mbit | −14 / −2 / −8 mbit |
| last sign against the word | 1.39 times | 1.41 times | 1.37 / 1.23 / 1.45 times | 1.38 / 1.24 / 1.45 times |
| `qok` after `-y` | 58 % | 59 % | 32 / 62 / 55 % | 35 / 63 / 55 % |
| `ok` after `-n` | 74 % | 73 % | 57 / 78 / 72 % | 55 / 77 / 72 % |
| `ch` with a prefix | 1.3 % | 1.2 % | 2.4 / 1.0 / 1.5 % | 2.6 / 0.9 / 1.5 % |
| ending → next core | 0.092 bits | 0.091 bits | 0.050 / 0.095 / 0.092 bits | 0.046 / 0.089 / 0.092 bits |
| word linkage | 0.010 bits | 0.012 bits | 0.002 / 0.006 / 0.005 bits | 0.006 / 0.006 / 0.004 bits |
| core linkage | 0.004 bits | 0.005 bits | 0.002 / 0.001 / 0.002 bits | 0.000 / 0.002 / 0.002 bits |
| repeated pairs | 1.21 times | 1.22 times | 1.20 / 1.25 / 1.33 times | 1.22 / 1.26 / 1.34 times |
| word after one | 2.28 times | 2.34 times | 1.83 / 2.15 / 1.96 times | 1.72 / 2.08 / 2.02 times |
| agreement of neighbours' endings | 1.02 times | 1.03 times | 1.13 / 1.01 / 1.03 times | 1.14 / 1.00 / 1.04 times |
| clusters of frequent words | 1.55 times | 1.58 times | 1.57 / 1.67 / 1.45 times | 1.51 / 1.81 / 1.50 times |
| preference for endings | 178 mbit | 181 mbit | 151 / 166 / 155 mbit | 156 / 170 / 164 mbit |
| sheet → back piece | 0.132 bits | 0.131 bits | 0.091 / 0.122 / 0.120 bits | 0.070 / 0.124 / 0.122 bits |
| own repeated words | 1.6 % | 0.8 % | 3.5 / 5.1 / 1.5 % | 3.9 / 2.9 / 1.6 % |
| words bound to a section | 1.05 times | 1.02 times | 1.17 / 1.07 / 1.05 times | 1.16 / 1.03 / 1.13 times |
| once: line beginning | 1.96 times | 1.97 times | 1.30 / 1.64 / 2.00 times | 1.30 / 1.66 / 2.04 times |

## As written

What this form is: [corpora](korpusy.md#as-written). Words in paragraphs: language A 11,231, language B 23,084.

### Signs and the word

| measure | what it says | A | B | halves of B | hands 1 / 2 / 3 | machine must be between |
|---|---|---|---|---|---|---|
| bits per sign | how much information one sign carries when the previous sign is known | 2.16 | 1.89 | 1.89 / 1.96 | 2.15 / 1.83 / 1.96 | 1.79 to 2.06 |
| firmness of sign positions | how often a sign stands at its usual place in the word (beginning, inside, end) | 77 % | 80 % | 80 / 80 % | 77 / 81 / 80 % | 76 to 84 % |
| word length | average number of signs in a word | 4.01 | 4.50 | 4.40 / 4.63 | 3.98 / 4.36 / 4.60 | 4.17 to 4.87 |
| spread of word length | how much the lengths of words differ (first part of the text) | 1.48 | 1.54 | 1.54 / 1.62 | 1.48 / 1.53 / 1.59 | 1.46 to 1.70 |
| spread of length, whole text | the same on the whole text | 1.52 | 1.57 | 1.53 / 1.62 | 1.51 / 1.53 / 1.60 | 1.45 to 1.71 |
| length of the most frequent words | length of the twenty most frequent words against the average; below 1 the frequent words are shorter | 0.70 times | 0.95 times | 0.93 / 0.90 times | 0.72 / 0.94 / 0.86 times | 0.85 to 0.99 times |
| words outside the pattern | words that cannot be written as front piece + number of `e` + back piece | 23 % | 28 % | 26 / 31 % | 22 / 25 / 31 % | 21 to 36 % |
| four most frequent cores | how many words have one of the four most frequent cores | 45 % | 54 % | 57 / 48 % | 46 / 59 / 49 % | 38 to 67 % |
| coupling of front and back piece | what the front piece of a word says about the back one | 0.345 bits | 0.326 bits | 0.374 / 0.265 bits | 0.353 / 0.394 / 0.267 bits | 0.157 to 0.482 bits |

### Vocabulary

| measure | what it says | A | B | halves of B | hands 1 / 2 / 3 | machine must be between |
|---|---|---|---|---|---|---|
| words in the sample | how many words were measured | 11,231 | 23,084 | 13,580 / 9,504 | 10,481 / 10,806 / 11,703 | no range |
| distinct words | how many distinct words there are in the first 9,000 words | 2,171 | 1,732 | 1,732 / 2,207 | 2,112 / 1,603 / 2,179 | 1,257 to 2,682 |
| of them once | how many of those distinct words occur only once | 68 % | 66 % | 66 / 66 % | 67 / 65 / 66 % | 63 to 70 % |
| once of all words | how often a reader meets a word that does not repeat | 15 % | 11 % | 11 / 16 % | 15 / 11 / 15 % | 5.2 to 21 % |
| once of the distinct words (sieve) | the same as "of them once", on the first 9,000 words | 68 % | 66 % | 66 / 66 % | 67 / 65 / 66 % | 63 to 70 % |
| distinct words per word of the text | richness of the vocabulary on the first 9,000 words | 24 % | 19 % | 19 / 25 % | 23 / 18 / 24 % | 14 to 30 % |
| entropy of words | how evenly the words alternate, in bits per word | 9.11 | 8.91 | 8.62 / 9.06 | 9.00 / 8.40 / 9.15 | 8.17 to 9.51 |
| the ten most frequent words | how much of the text the ten most frequent words make up | 20 % | 23 % | 23 / 20 % | 21 / 25 / 20 % | 17 to 27 % |
| words known from B | how many words of the sample also occur in language B | 81 % | 100 % | 100 / 100 % | 81 / 100 / 99 % | no range |

### The seam between words

| measure | what it says | A | B | halves of B | hands 1 / 2 / 3 | machine must be between |
|---|---|---|---|---|---|---|
| seam | what the last sign of a word says about the first sign of the next, over a shuffled text | 0.137 bits | 0.244 bits | 0.239 / 0.258 bits | 0.139 / 0.259 / 0.239 bits | 0.221 to 0.277 bits |
| coupling across the space (sieve) | the same without subtracting chance | 0.139 bits | 0.239 bits | 0.239 / 0.264 bits | 0.137 / 0.246 / 0.249 bits | 0.214 to 0.289 bits |
| seam inside a line | the seam only between words of the same line | 138 mbit | 247 mbit | 243 / 259 mbit | 139 / 262 / 239 mbit | 227 to 275 mbit |
| seam across the end of a line | the seam between the last word of a line and the first word of the next | 2 mbit | 5 mbit | 11 / 3 mbit | 1 / 6 / 3 mbit | −4 to 18 mbit |
| last sign against the word | how many times better the last sign predicts the beginning of the next word than the whole word | 1.28 times | 1.38 times | 1.25 / 1.54 times | 1.30 / 1.23 / 1.48 times | 0.96 to 1.83 times |
| `qok` after `-y` | how often a word in `k` after a word in `-y` has the form `qok` | 33 % | 59 % | 60 / 57 % | 32 / 62 / 55 % | 54 to 63 % |
| `ok` after `-n` | how often a word in `k` after a word in `-n` has the form `ok` | 57 % | 74 % | 79 / 71 % | 56 / 78 / 73 % | 64 to 86 % |
| `ch` with a prefix | how often a word in `ch` has `o` or `qo` before it | 1.5 % | 1.0 % | 1.0 / 1.1 % | 1.6 / 0.9 / 1.2 % | 0.9 to 1.2 % |
| ending → next core | what the ending of a word says about the core of the next word | 0.030 bits | 0.082 bits | 0.079 / 0.076 bits | 0.028 / 0.079 / 0.069 bits | 0.070 to 0.087 bits |

### Word order

| measure | what it says | A | B | halves of B | hands 1 / 2 / 3 | machine must be between |
|---|---|---|---|---|---|---|
| word linkage | what the previous word says about the next beyond what its first and last sign say | 0.003 bits | 0.005 bits | 0.002 / 0.002 bits | 0.002 / 0.003 / 0.002 bits | −0.001 to 0.007 bits |
| core linkage | the same for the cores of words | 0.000 bits | 0.003 bits | 0.002 / 0.001 bits | 0.000 / 0.001 / 0.001 bits | 0.000 to 0.004 bits |
| repeated pairs | how many times more often a pair of neighbouring words repeats than in a shuffled text | 1.31 times | 1.24 times | 1.26 / 1.46 times | 1.29 / 1.25 / 1.39 times | 1.02 to 1.68 times |
| word after one | how many times more often a word returns after one than the seam alone would give | 1.86 times | 2.47 times | 2.33 / 2.07 times | 2.01 / 2.32 / 2.28 times | 1.68 to 2.86 times |
| agreement of neighbours' endings | how many times more often neighbouring words have the same ending than by chance | 1.14 times | 1.04 times | 1.03 / 1.05 times | 1.14 / 1.02 / 1.06 times | 0.98 to 1.10 times |

### Page and sheet

| measure | what it says | A | B | halves of B | hands 1 / 2 / 3 | machine must be between |
|---|---|---|---|---|---|---|
| clusters of frequent words | do frequent words keep to neighbouring blocks of 200 words; 1 = a coin toss | 1.43 times | 1.54 times | 1.62 / 1.34 times | 1.44 / 1.70 / 1.40 times | 1.07 to 1.89 times |
| preference for endings | what a block of a hundred words says about the ending of a word | 162 mbit | 169 mbit | 174 / 125 mbit | 149 / 172 / 150 mbit | 76 to 224 mbit |
| sheet → back piece | what a block of 300 words says about the back piece of a word | 0.126 bits | 0.123 bits | 0.120 / 0.081 bits | 0.095 / 0.121 / 0.114 bits | 0.039 to 0.165 bits |
| own repeated words | how many sections of 90 words have a word that repeats only in them (the topic) | 4.8 % | 1.6 % | 4.7 / 5.7 % | 5.2 / 5.0 / 3.1 % | 0.0 to 9.9 % |
| words bound to a section | how many times more the words keep to their section than when dealt by chance; 1 = no topic | 1.17 times | 1.10 times | 1.12 / 1.08 times | 1.12 / 1.11 / 1.12 times | 1.03 to 1.18 times |
| once: line beginning | how many times more often a word written once stands at the beginning of a line than inside | 1.83 times | 2.43 times | 2.26 / 2.43 times | 1.85 / 2.33 / 2.35 times | 2.10 to 2.60 times |

## Cleaned

What this form is: [corpora](korpusy.md#cleaned). Words in paragraphs: language A 10,985, language B 22,873.

### Signs and the word

| measure | what it says | A | B | halves of B | hands 1 / 2 / 3 | machine must be between |
|---|---|---|---|---|---|---|
| bits per sign | how much information one sign carries when the previous sign is known | 2.09 | 1.84 | 1.84 / 1.92 | 2.08 / 1.78 / 1.92 | 1.74 to 2.01 |
| firmness of sign positions | how often a sign stands at its usual place in the word (beginning, inside, end) | 78 % | 81 % | 81 / 81 % | 78 / 81 / 81 % | 77 to 85 % |
| word length | average number of signs in a word | 3.95 | 4.46 | 4.36 / 4.60 | 3.92 / 4.33 / 4.57 | 4.12 to 4.84 |
| spread of word length | how much the lengths of words differ (first part of the text) | 1.47 | 1.54 | 1.54 / 1.62 | 1.48 / 1.53 / 1.59 | 1.46 to 1.71 |
| spread of length, whole text | the same on the whole text | 1.51 | 1.58 | 1.54 / 1.62 | 1.50 / 1.53 / 1.60 | 1.45 to 1.71 |
| length of the most frequent words | length of the twenty most frequent words against the average; below 1 the frequent words are shorter | 0.71 times | 0.95 times | 0.94 / 0.90 times | 0.73 / 0.95 / 0.86 times | 0.85 to 1.00 times |
| words outside the pattern | words that cannot be written as front piece + number of `e` + back piece | 21 % | 27 % | 25 / 30 % | 20 / 24 / 30 % | 20 to 35 % |
| four most frequent cores | how many words have one of the four most frequent cores | 47 % | 54 % | 58 / 49 % | 47 / 60 / 49 % | 39 to 68 % |
| coupling of front and back piece | what the front piece of a word says about the back one | 0.389 bits | 0.341 bits | 0.390 / 0.276 bits | 0.397 / 0.416 / 0.280 bits | 0.162 to 0.504 bits |

### Vocabulary

| measure | what it says | A | B | halves of B | hands 1 / 2 / 3 | machine must be between |
|---|---|---|---|---|---|---|
| words in the sample | how many words were measured | 10,985 | 22,873 | 13,457 / 9,416 | 10,246 / 10,711 / 11,591 | no range |
| distinct words | how many distinct words there are in the first 9,000 words | 1,974 | 1,595 | 1,595 / 2,051 | 1,929 / 1,467 / 2,027 | 1,139 to 2,507 |
| of them once | how many of those distinct words occur only once | 68 % | 65 % | 65 / 66 % | 67 / 64 / 66 % | 62 to 70 % |
| once of all words | how often a reader meets a word that does not repeat | 14 % | 9.8 % | 10 / 15 % | 14 / 10 / 14 % | 4.8 to 20 % |
| once of the distinct words (sieve) | the same as "of them once", on the first 9,000 words | 68 % | 65 % | 65 / 66 % | 67 / 64 / 66 % | 62 to 70 % |
| distinct words per word of the text | richness of the vocabulary on the first 9,000 words | 22 % | 18 % | 18 / 23 % | 21 / 16 / 23 % | 13 to 28 % |
| entropy of words | how evenly the words alternate, in bits per word | 8.83 | 8.72 | 8.41 / 8.89 | 8.72 / 8.20 / 8.96 | 7.94 to 9.36 |
| the ten most frequent words | how much of the text the ten most frequent words make up | 22 % | 25 % | 25 / 21 % | 23 / 27 / 21 % | 16 to 30 % |
| words known from B | how many words of the sample also occur in language B | 83 % | 100 % | 100 / 100 % | 83 / 100 / 99 % | no range |

### The seam between words

| measure | what it says | A | B | halves of B | hands 1 / 2 / 3 | machine must be between |
|---|---|---|---|---|---|---|
| seam | what the last sign of a word says about the first sign of the next, over a shuffled text | 0.137 bits | 0.242 bits | 0.238 / 0.254 bits | 0.139 / 0.257 / 0.235 bits | 0.222 to 0.271 bits |
| coupling across the space (sieve) | the same without subtracting chance | 0.132 bits | 0.219 bits | 0.219 / 0.240 bits | 0.127 / 0.227 / 0.227 bits | 0.199 to 0.261 bits |
| seam inside a line | the seam only between words of the same line | 139 mbit | 244 mbit | 241 / 255 mbit | 140 / 260 / 236 mbit | 227 to 269 mbit |
| seam across the end of a line | the seam between the last word of a line and the first word of the next | 3 mbit | 6 mbit | 10 / −10 mbit | 1 / 4 / −4 mbit | −31 to 30 mbit |
| last sign against the word | how many times better the last sign predicts the beginning of the next word than the whole word | 1.12 times | 1.30 times | 1.18 / 1.47 times | 1.15 / 1.17 / 1.40 times | 0.89 to 1.76 times |
| `qok` after `-y` | how often a word in `k` after a word in `-y` has the form `qok` | 33 % | 59 % | 60 / 57 % | 32 / 63 / 55 % | 54 to 64 % |
| `ok` after `-n` | how often a word in `k` after a word in `-n` has the form `ok` | 58 % | 74 % | 78 / 71 % | 57 / 78 / 72 % | 63 to 86 % |
| `ch` with a prefix | how often a word in `ch` has `o` or `qo` before it | 1.4 % | 1.0 % | 0.9 / 1.0 % | 1.5 / 0.9 / 1.1 % | 0.8 to 1.2 % |
| ending → next core | what the ending of a word says about the core of the next word | 0.034 bits | 0.085 bits | 0.085 / 0.081 bits | 0.031 / 0.087 / 0.082 bits | 0.077 to 0.089 bits |

### Word order

| measure | what it says | A | B | halves of B | hands 1 / 2 / 3 | machine must be between |
|---|---|---|---|---|---|---|
| word linkage | what the previous word says about the next beyond what its first and last sign say | 0.001 bits | 0.004 bits | 0.002 / 0.001 bits | 0.001 / 0.003 / 0.002 bits | −0.001 to 0.006 bits |
| core linkage | the same for the cores of words | 0.002 bits | 0.002 bits | 0.001 / 0.001 bits | 0.001 / 0.001 / 0.001 bits | −0.000 to 0.003 bits |
| repeated pairs | how many times more often a pair of neighbouring words repeats than in a shuffled text | 1.25 times | 1.19 times | 1.21 / 1.39 times | 1.20 / 1.22 / 1.33 times | 0.99 to 1.60 times |
| word after one | how many times more often a word returns after one than the seam alone would give | 1.73 times | 2.45 times | 2.41 / 2.33 times | 1.70 / 2.22 / 2.06 times | 2.20 to 2.57 times |
| agreement of neighbours' endings | how many times more often neighbouring words have the same ending than by chance | 1.15 times | 1.04 times | 1.03 / 1.06 times | 1.14 / 1.02 / 1.05 times | 0.98 to 1.11 times |

### Page and sheet

| measure | what it says | A | B | halves of B | hands 1 / 2 / 3 | machine must be between |
|---|---|---|---|---|---|---|
| clusters of frequent words | do frequent words keep to neighbouring blocks of 200 words; 1 = a coin toss | 1.47 times | 1.50 times | 1.62 / 1.42 times | 1.52 / 1.59 / 1.30 times | 1.23 to 1.81 times |
| preference for endings | what a block of a hundred words says about the ending of a word | 163 mbit | 168 mbit | 174 / 129 mbit | 146 / 161 / 148 mbit | 84 to 219 mbit |
| sheet → back piece | what a block of 300 words says about the back piece of a word | 0.136 bits | 0.130 bits | 0.126 / 0.088 bits | 0.092 / 0.121 / 0.111 bits | 0.046 to 0.172 bits |
| own repeated words | how many sections of 90 words have a word that repeats only in them (the topic) | 3.3 % | 1.6 % | 4.0 / 2.9 % | 5.3 / 4.2 / 3.1 % | 0.0 to 6.5 % |
| words bound to a section | how many times more the words keep to their section than when dealt by chance; 1 = no topic | 1.11 times | 1.04 times | 1.07 / 1.06 times | 1.12 / 1.11 / 1.05 times | 0.99 to 1.12 times |
| once: line beginning | how many times more often a word written once stands at the beginning of a line than inside | 1.59 times | 2.11 times | 1.86 / 1.94 times | 1.59 / 1.81 / 1.92 times | 1.62 to 2.35 times |

## Carefully split

What this form is: [corpora](korpusy.md#carefully-split). Words in paragraphs: language A 12,553, language B 27,485.

### Signs and the word

| measure | what it says | A | B | halves of B | hands 1 / 2 / 3 | machine must be between |
|---|---|---|---|---|---|---|
| bits per sign | how much information one sign carries when the previous sign is known | 2.04 | 1.79 | 1.79 / 1.85 | 2.03 / 1.74 / 1.87 | 1.70 to 1.94 |
| firmness of sign positions | how often a sign stands at its usual place in the word (beginning, inside, end) | 79 % | 82 % | 82 / 80 % | 80 / 82 / 80 % | 76 to 86 % |
| word length | average number of signs in a word | 3.46 | 3.71 | 3.68 / 3.76 | 3.45 / 3.65 / 3.74 | 3.50 to 3.94 |
| spread of word length | how much the lengths of words differ (first part of the text) | 1.35 | 1.58 | 1.58 / 1.71 | 1.35 / 1.58 / 1.65 | 1.45 to 1.84 |
| spread of length, whole text | the same on the whole text | 1.41 | 1.63 | 1.57 / 1.71 | 1.40 / 1.57 / 1.67 | 1.44 to 1.84 |
| length of the most frequent words | length of the twenty most frequent words against the average; below 1 the frequent words are shorter | 0.69 times | 0.94 times | 0.91 / 0.94 times | 0.75 / 0.92 / 0.95 times | 0.86 to 0.99 times |
| words outside the pattern | words that cannot be written as front piece + number of `e` + back piece | 8.2 % | 8.0 % | 7.5 / 8.7 % | 8.1 / 6.7 / 8.8 % | 6.3 to 10.0 % |
| four most frequent cores | how many words have one of the four most frequent cores | 56 % | 70 % | 73 / 66 % | 56 / 75 / 67 % | 59 to 81 % |
| coupling of front and back piece | what the front piece of a word says about the back one | 0.621 bits | 0.724 bits | 0.781 / 0.652 bits | 0.624 / 0.808 / 0.644 bits | 0.523 to 0.910 bits |

### Vocabulary

| measure | what it says | A | B | halves of B | hands 1 / 2 / 3 | machine must be between |
|---|---|---|---|---|---|---|
| words in the sample | how many words were measured | 12,553 | 27,485 | 15,953 / 11,532 | 11,630 / 12,693 / 14,160 | no range |
| distinct words | how many distinct words there are in the first 9,000 words | 1,204 | 941 | 941 / 1,186 | 1,202 / 855 / 1,173 | 696 to 1,431 |
| of them once | how many of those distinct words occur only once | 60 % | 61 % | 61 / 62 % | 59 / 61 / 63 % | 58 to 65 % |
| once of all words | how often a reader meets a word that does not repeat | 7.5 % | 4.9 % | 5.2 / 7.4 % | 7.5 / 5.1 / 6.9 % | 2.5 to 9.8 % |
| once of the distinct words (sieve) | the same as "of them once", on the first 9,000 words | 60 % | 61 % | 61 / 62 % | 59 / 61 / 63 % | 58 to 65 % |
| distinct words per word of the text | richness of the vocabulary on the first 9,000 words | 13 % | 10 % | 10 / 13 % | 13 / 9.5 / 13 % | 7.7 to 16 % |
| entropy of words | how evenly the words alternate, in bits per word | 7.96 | 7.50 | 7.34 / 7.64 | 7.90 / 7.16 / 7.69 | 6.96 to 8.02 |
| the ten most frequent words | how much of the text the ten most frequent words make up | 29 % | 34 % | 34 / 32 % | 29 / 35 / 31 % | 29 to 36 % |
| words known from B | how many words of the sample also occur in language B | 90 % | 100 % | 100 / 100 % | 90 / 100 / 99 % | no range |

### The seam between words

| measure | what it says | A | B | halves of B | hands 1 / 2 / 3 | machine must be between |
|---|---|---|---|---|---|---|
| seam | what the last sign of a word says about the first sign of the next, over a shuffled text | 0.189 bits | 0.352 bits | 0.337 / 0.381 bits | 0.197 / 0.350 / 0.353 bits | 0.293 to 0.425 bits |
| coupling across the space (sieve) | the same without subtracting chance | 0.181 bits | 0.291 bits | 0.291 / 0.363 bits | 0.188 / 0.304 / 0.332 bits | 0.219 to 0.435 bits |
| seam inside a line | the seam only between words of the same line | 191 mbit | 353 mbit | 338 / 382 mbit | 198 / 354 / 354 mbit | 294 to 426 mbit |
| seam across the end of a line | the seam between the last word of a line and the first word of the next | 2 mbit | 8 mbit | 11 / −7 mbit | 2 / 4 / −1 mbit | −24 to 28 mbit |
| last sign against the word | how many times better the last sign predicts the beginning of the next word than the whole word | 1.15 times | 1.17 times | 1.04 / 1.23 times | 1.08 / 1.00 / 1.23 times | 0.87 to 1.41 times |
| `qok` after `-y` | how often a word in `k` after a word in `-y` has the form `qok` | 32 % | 58 % | 59 / 56 % | 31 / 61 / 54 % | 53 to 62 % |
| `ok` after `-n` | how often a word in `k` after a word in `-n` has the form `ok` | 58 % | 74 % | 78 / 71 % | 57 / 78 / 72 % | 63 to 86 % |
| `ch` with a prefix | how often a word in `ch` has `o` or `qo` before it | 1.4 % | 0.9 % | 0.8 / 1.0 % | 1.5 / 0.8 / 1.0 % | 0.7 to 1.1 % |
| ending → next core | what the ending of a word says about the core of the next word | 0.057 bits | 0.116 bits | 0.110 / 0.124 bits | 0.056 / 0.118 / 0.115 bits | 0.096 to 0.139 bits |

### Word order

| measure | what it says | A | B | halves of B | hands 1 / 2 / 3 | machine must be between |
|---|---|---|---|---|---|---|
| word linkage | what the previous word says about the next beyond what its first and last sign say | 0.005 bits | 0.031 bits | 0.023 / 0.018 bits | 0.005 / 0.021 / 0.022 bits | 0.006 to 0.044 bits |
| core linkage | the same for the cores of words | 0.004 bits | 0.011 bits | 0.009 / 0.007 bits | 0.004 / 0.006 / 0.005 bits | 0.003 to 0.015 bits |
| repeated pairs | how many times more often a pair of neighbouring words repeats than in a shuffled text | 1.18 times | 1.13 times | 1.14 / 1.20 times | 1.18 / 1.14 / 1.19 times | 1.05 to 1.27 times |
| word after one | how many times more often a word returns after one than the seam alone would give | 1.85 times | 2.27 times | 2.05 / 1.85 times | 1.72 / 2.00 / 1.95 times | 1.44 to 2.69 times |
| agreement of neighbours' endings | how many times more often neighbouring words have the same ending than by chance | 1.10 times | 0.99 times | 0.98 / 1.03 times | 1.11 / 0.96 / 1.01 times | 0.93 to 1.08 times |

### Page and sheet

| measure | what it says | A | B | halves of B | hands 1 / 2 / 3 | machine must be between |
|---|---|---|---|---|---|---|
| clusters of frequent words | do frequent words keep to neighbouring blocks of 200 words; 1 = a coin toss | 1.44 times | 1.34 times | 1.44 / 1.43 times | 1.55 / 1.54 / 1.46 times | 1.25 to 1.53 times |
| preference for endings | what a block of a hundred words says about the ending of a word | 179 mbit | 161 mbit | 159 / 121 mbit | 152 / 158 / 148 mbit | 81 to 200 mbit |
| sheet → back piece | what a block of 300 words says about the back piece of a word | 0.137 bits | 0.125 bits | 0.119 / 0.093 bits | 0.097 / 0.115 / 0.131 bits | 0.062 to 0.157 bits |
| own repeated words | how many sections of 90 words have a word that repeats only in them (the topic) | 0.7 % | 1.0 % | 2.3 / 3.1 % | 0.8 / 2.1 / 1.9 % | 0.0 to 5.3 % |
| words bound to a section | how many times more the words keep to their section than when dealt by chance; 1 = no topic | 1.16 times | 1.04 times | 0.97 / 1.02 times | 1.09 / 0.92 / 1.13 times | 0.90 to 1.11 times |
| once: line beginning | how many times more often a word written once stands at the beginning of a line than inside | 1.84 times | 2.57 times | 2.27 / 2.42 times | 1.78 / 2.28 / 2.54 times | 1.96 to 2.87 times |

## Loosely split

What this form is: [corpora](korpusy.md#loosely-split). Words in paragraphs: language A 13,104, language B 28,621.

### Signs and the word

| measure | what it says | A | B | halves of B | hands 1 / 2 / 3 | machine must be between |
|---|---|---|---|---|---|---|
| bits per sign | how much information one sign carries when the previous sign is known | 2.06 | 1.82 | 1.82 / 1.87 | 2.06 / 1.76 / 1.90 | 1.73 to 1.96 |
| firmness of sign positions | how often a sign stands at its usual place in the word (beginning, inside, end) | 78 % | 79 % | 79 / 78 % | 78 / 80 / 78 % | 74 to 83 % |
| word length | average number of signs in a word | 3.31 | 3.56 | 3.54 / 3.60 | 3.31 / 3.53 / 3.58 | 3.36 to 3.78 |
| spread of word length | how much the lengths of words differ (first part of the text) | 1.35 | 1.55 | 1.55 / 1.66 | 1.35 / 1.55 / 1.61 | 1.45 to 1.76 |
| spread of length, whole text | the same on the whole text | 1.40 | 1.60 | 1.56 / 1.66 | 1.40 / 1.55 / 1.63 | 1.46 to 1.76 |
| length of the most frequent words | length of the twenty most frequent words against the average; below 1 the frequent words are shorter | 0.75 times | 0.91 times | 0.98 / 0.90 times | 0.76 / 0.99 / 0.95 times | 0.83 to 1.05 times |
| words outside the pattern | words that cannot be written as front piece + number of `e` + back piece | 1.4 % | 1.7 % | 1.5 / 2.0 % | 1.2 / 1.5 / 2.0 % | 1.0 to 2.6 % |
| four most frequent cores | how many words have one of the four most frequent cores | 59 % | 73 % | 76 / 69 % | 59 / 77 / 70 % | 62 to 82 % |
| coupling of front and back piece | what the front piece of a word says about the back one | 0.582 bits | 0.722 bits | 0.774 / 0.657 bits | 0.583 / 0.803 / 0.648 bits | 0.539 to 0.891 bits |

### Vocabulary

| measure | what it says | A | B | halves of B | hands 1 / 2 / 3 | machine must be between |
|---|---|---|---|---|---|---|
| words in the sample | how many words were measured | 13,104 | 28,621 | 16,597 / 12,024 | 12,153 / 13,126 / 14,774 | no range |
| distinct words | how many distinct words there are in the first 9,000 words | 989 | 794 | 794 / 958 | 981 / 734 / 962 | 630 to 1,122 |
| of them once | how many of those distinct words occur only once | 50 % | 54 % | 54 / 54 % | 49 / 54 / 55 % | 51 to 57 % |
| once of all words | how often a reader meets a word that does not repeat | 4.9 % | 3.2 % | 3.6 / 5.0 % | 4.9 / 3.8 / 4.6 % | 1.3 to 6.9 % |
| once of the distinct words (sieve) | the same as "of them once", on the first 9,000 words | 50 % | 54 % | 54 / 54 % | 49 / 54 / 55 % | 51 to 57 % |
| distinct words per word of the text | richness of the vocabulary on the first 9,000 words | 11 % | 8.8 % | 8.8 / 11 % | 11 / 8.2 / 11 % | 7.0 to 12 % |
| entropy of words | how evenly the words alternate, in bits per word | 7.85 | 7.38 | 7.24 / 7.55 | 7.79 / 7.08 / 7.59 | 6.87 to 7.92 |
| the ten most frequent words | how much of the text the ten most frequent words make up | 28 % | 34 % | 34 / 30 % | 28 / 35 / 29 % | 27 to 37 % |
| words known from B | how many words of the sample also occur in language B | 93 % | 100 % | 100 / 100 % | 93 / 100 / 100 % | no range |

### The seam between words

| measure | what it says | A | B | halves of B | hands 1 / 2 / 3 | machine must be between |
|---|---|---|---|---|---|---|
| seam | what the last sign of a word says about the first sign of the next, over a shuffled text | 0.264 bits | 0.408 bits | 0.398 / 0.449 bits | 0.271 / 0.412 / 0.419 bits | 0.346 to 0.500 bits |
| coupling across the space (sieve) | the same without subtracting chance | 0.250 bits | 0.360 bits | 0.360 / 0.425 bits | 0.260 / 0.368 / 0.380 bits | 0.296 to 0.489 bits |
| seam inside a line | the seam only between words of the same line | 266 mbit | 410 mbit | 400 / 450 mbit | 271 / 415 / 418 mbit | 350 to 500 mbit |
| seam across the end of a line | the seam between the last word of a line and the first word of the next | 5 mbit | 7 mbit | 12 / −10 mbit | 2 / 2 / −5 mbit | −32 to 34 mbit |
| last sign against the word | how many times better the last sign predicts the beginning of the next word than the whole word | 1.33 times | 1.12 times | 1.04 / 1.21 times | 1.40 / 1.01 / 1.19 times | 0.87 to 1.38 times |
| `qok` after `-y` | how often a word in `k` after a word in `-y` has the form `qok` | 33 % | 59 % | 60 / 57 % | 32 / 63 / 55 % | 54 to 63 % |
| `ok` after `-n` | how often a word in `k` after a word in `-n` has the form `ok` | 58 % | 74 % | 78 / 71 % | 57 / 78 / 72 % | 63 to 86 % |
| `ch` with a prefix | how often a word in `ch` has `o` or `qo` before it | 2.6 % | 1.1 % | 1.0 / 1.2 % | 2.7 / 0.9 / 1.2 % | 0.7 to 1.5 % |
| ending → next core | what the ending of a word says about the core of the next word | 0.064 bits | 0.112 bits | 0.115 / 0.119 bits | 0.064 / 0.123 / 0.111 bits | 0.106 to 0.126 bits |

### Word order

| measure | what it says | A | B | halves of B | hands 1 / 2 / 3 | machine must be between |
|---|---|---|---|---|---|---|
| word linkage | what the previous word says about the next beyond what its first and last sign say | 0.007 bits | 0.045 bits | 0.033 / 0.036 bits | 0.005 / 0.034 / 0.035 bits | 0.021 to 0.057 bits |
| core linkage | the same for the cores of words | 0.003 bits | 0.012 bits | 0.011 / 0.007 bits | 0.003 / 0.007 / 0.004 bits | 0.001 to 0.017 bits |
| repeated pairs | how many times more often a pair of neighbouring words repeats than in a shuffled text | 1.21 times | 1.13 times | 1.15 / 1.24 times | 1.19 / 1.17 / 1.22 times | 1.03 to 1.34 times |
| word after one | how many times more often a word returns after one than the seam alone would give | 2.01 times | 2.10 times | 2.03 / 1.85 times | 2.17 / 2.14 / 1.97 times | 1.61 to 2.34 times |
| agreement of neighbours' endings | how many times more often neighbouring words have the same ending than by chance | 1.06 times | 0.95 times | 0.94 / 0.97 times | 1.07 / 0.92 / 0.96 times | 0.89 to 1.02 times |

### Page and sheet

| measure | what it says | A | B | halves of B | hands 1 / 2 / 3 | machine must be between |
|---|---|---|---|---|---|---|
| clusters of frequent words | do frequent words keep to neighbouring blocks of 200 words; 1 = a coin toss | 1.59 times | 1.33 times | 1.43 / 1.33 times | 1.63 / 1.62 / 1.30 times | 1.23 to 1.54 times |
| preference for endings | what a block of a hundred words says about the ending of a word | 169 mbit | 159 mbit | 166 / 115 mbit | 140 / 162 / 148 mbit | 64 to 217 mbit |
| sheet → back piece | what a block of 300 words says about the back piece of a word | 0.138 bits | 0.131 bits | 0.129 / 0.100 bits | 0.095 / 0.118 / 0.124 bits | 0.070 to 0.161 bits |
| own repeated words | how many sections of 90 words have a word that repeats only in them (the topic) | 2.1 % | 0.0 % | 1.6 / 0.8 % | 0.7 / 1.4 / 0.6 % | 0.0 to 3.3 % |
| words bound to a section | how many times more the words keep to their section than when dealt by chance; 1 = no topic | 1.16 times | 1.04 times | 1.01 / 1.12 times | 1.05 / 1.09 / 1.18 times | 0.90 to 1.23 times |
| once: line beginning | how many times more often a word written once stands at the beginning of a line than inside | 1.51 times | 2.50 times | 2.17 / 2.56 times | 1.45 / 2.19 / 2.53 times | 1.79 to 2.94 times |

## Split into standalone words

What this form is: [corpora](korpusy.md#split-into-standalone-words). Words in paragraphs: language A 12,398, language B 25,695.

### Signs and the word

| measure | what it says | A | B | halves of B | hands 1 / 2 / 3 | machine must be between |
|---|---|---|---|---|---|---|
| bits per sign | how much information one sign carries when the previous sign is known | 2.03 | 1.82 | 1.82 / 1.88 | 2.02 / 1.77 / 1.89 | 1.73 to 1.97 |
| firmness of sign positions | how often a sign stands at its usual place in the word (beginning, inside, end) | 79 % | 81 % | 81 / 81 % | 80 / 82 / 81 % | 77 to 85 % |
| word length | average number of signs in a word | 3.50 | 3.97 | 3.92 / 4.04 | 3.49 / 3.91 / 4.00 | 3.73 to 4.24 |
| spread of word length | how much the lengths of words differ (first part of the text) | 1.38 | 1.53 | 1.53 / 1.66 | 1.39 / 1.52 / 1.61 | 1.39 to 1.79 |
| spread of length, whole text | the same on the whole text | 1.43 | 1.59 | 1.53 / 1.66 | 1.43 / 1.52 / 1.63 | 1.40 to 1.79 |
| length of the most frequent words | length of the twenty most frequent words against the average; below 1 the frequent words are shorter | 0.70 times | 0.92 times | 0.92 / 0.89 times | 0.72 / 0.93 / 0.86 times | 0.85 to 0.96 times |
| words outside the pattern | words that cannot be written as front piece + number of `e` + back piece | 10.0 % | 16 % | 15 / 17 % | 9.8 / 15 / 17 % | 13 to 19 % |
| four most frequent cores | how many words have one of the four most frequent cores | 54 % | 62 % | 65 / 57 % | 54 / 67 / 59 % | 50 to 73 % |
| coupling of front and back piece | what the front piece of a word says about the back one | 0.509 bits | 0.482 bits | 0.526 / 0.433 bits | 0.508 / 0.540 / 0.437 bits | 0.340 to 0.619 bits |

### Vocabulary

| measure | what it says | A | B | halves of B | hands 1 / 2 / 3 | machine must be between |
|---|---|---|---|---|---|---|
| words in the sample | how many words were measured | 12,398 | 25,695 | 14,959 / 10,736 | 11,497 / 11,849 / 13,236 | no range |
| distinct words | how many distinct words there are in the first 9,000 words | 1,100 | 906 | 906 / 1,167 | 1,104 / 829 / 1,135 | 645 to 1,428 |
| of them once | how many of those distinct words occur only once | 55 % | 54 % | 54 / 56 % | 55 / 52 / 57 % | 51 to 59 % |
| once of all words | how often a reader meets a word that does not repeat | 6.3 % | 4.4 % | 4.4 / 6.9 % | 6.4 / 4.3 / 6.4 % | 1.8 to 9.4 % |
| once of the distinct words (sieve) | the same as "of them once", on the first 9,000 words | 55 % | 54 % | 54 / 56 % | 55 / 52 / 57 % | 51 to 59 % |
| distinct words per word of the text | richness of the vocabulary on the first 9,000 words | 12 % | 10 % | 10 / 13 % | 12 / 9.2 / 13 % | 7.2 to 16 % |
| entropy of words | how evenly the words alternate, in bits per word | 8.06 | 7.94 | 7.78 / 8.12 | 8.00 / 7.62 / 8.14 | 7.38 to 8.52 |
| the ten most frequent words | how much of the text the ten most frequent words make up | 25 % | 26 % | 26 / 23 % | 26 / 27 / 23 % | 20 to 29 % |
| words known from B | how many words of the sample also occur in language B | 92 % | 100 % | 100 / 100 % | 91 / 100 / 99 % | no range |

### The seam between words

| measure | what it says | A | B | halves of B | hands 1 / 2 / 3 | machine must be between |
|---|---|---|---|---|---|---|
| seam | what the last sign of a word says about the first sign of the next, over a shuffled text | 0.158 bits | 0.276 bits | 0.265 / 0.302 bits | 0.162 / 0.282 / 0.278 bits | 0.228 to 0.340 bits |
| coupling across the space (sieve) | the same without subtracting chance | 0.153 bits | 0.230 bits | 0.230 / 0.287 bits | 0.157 / 0.251 / 0.262 bits | 0.173 to 0.344 bits |
| seam inside a line | the seam only between words of the same line | 159 mbit | 277 mbit | 268 / 302 mbit | 163 / 283 / 278 mbit | 234 to 336 mbit |
| seam across the end of a line | the seam between the last word of a line and the first word of the next | 4 mbit | 7 mbit | 12 / −8 mbit | 0 / 2 / −6 mbit | −29 to 32 mbit |
| last sign against the word | how many times better the last sign predicts the beginning of the next word than the whole word | 1.10 times | 1.25 times | 1.15 / 1.32 times | 1.14 / 1.13 / 1.28 times | 0.98 to 1.49 times |
| `qok` after `-y` | how often a word in `k` after a word in `-y` has the form `qok` | 31 % | 58 % | 59 / 56 % | 30 / 61 / 54 % | 53 to 62 % |
| `ok` after `-n` | how often a word in `k` after a word in `-n` has the form `ok` | 58 % | 74 % | 78 / 71 % | 57 / 78 / 72 % | 63 to 86 % |
| `ch` with a prefix | how often a word in `ch` has `o` or `qo` before it | 1.2 % | 0.8 % | 0.8 / 0.9 % | 1.2 / 0.8 / 1.0 % | 0.8 to 0.9 % |
| ending → next core | what the ending of a word says about the core of the next word | 0.057 bits | 0.097 bits | 0.099 / 0.101 bits | 0.055 / 0.107 / 0.099 bits | 0.092 to 0.106 bits |

### Word order

| measure | what it says | A | B | halves of B | hands 1 / 2 / 3 | machine must be between |
|---|---|---|---|---|---|---|
| word linkage | what the previous word says about the next beyond what its first and last sign say | 0.006 bits | 0.022 bits | 0.014 / 0.014 bits | 0.005 / 0.011 / 0.015 bits | 0.006 to 0.030 bits |
| core linkage | the same for the cores of words | 0.004 bits | 0.007 bits | 0.004 / 0.009 bits | 0.003 / 0.003 / 0.006 bits | −0.001 to 0.014 bits |
| repeated pairs | how many times more often a pair of neighbouring words repeats than in a shuffled text | 1.21 times | 1.20 times | 1.20 / 1.35 times | 1.20 / 1.20 / 1.31 times | 1.04 to 1.50 times |
| word after one | how many times more often a word returns after one than the seam alone would give | 1.74 times | 2.42 times | 2.39 / 2.11 times | 1.97 / 2.41 / 1.87 times | 1.80 to 2.73 times |
| agreement of neighbours' endings | how many times more often neighbouring words have the same ending than by chance | 1.13 times | 1.04 times | 1.03 / 1.05 times | 1.12 / 1.03 / 1.04 times | 0.97 to 1.10 times |

### Page and sheet

| measure | what it says | A | B | halves of B | hands 1 / 2 / 3 | machine must be between |
|---|---|---|---|---|---|---|
| clusters of frequent words | do frequent words keep to neighbouring blocks of 200 words; 1 = a coin toss | 1.54 times | 1.46 times | 1.67 / 1.24 times | 1.46 / 1.68 / 1.40 times | 0.81 to 2.10 times |
| preference for endings | what a block of a hundred words says about the ending of a word | 184 mbit | 170 mbit | 171 / 121 mbit | 154 / 162 / 149 mbit | 71 to 221 mbit |
| sheet → back piece | what a block of 300 words says about the back piece of a word | 0.137 bits | 0.122 bits | 0.118 / 0.083 bits | 0.096 / 0.113 / 0.118 bits | 0.044 to 0.161 bits |
| own repeated words | how many sections of 90 words have a word that repeats only in them (the topic) | 2.2 % | 1.4 % | 1.8 / 2.5 % | 2.4 / 2.3 / 2.0 % | 0.3 to 3.6 % |
| words bound to a section | how many times more the words keep to their section than when dealt by chance; 1 = no topic | 1.12 times | 1.03 times | 1.04 / 0.98 times | 1.16 / 1.04 / 1.08 times | 0.93 to 1.09 times |
| once: line beginning | how many times more often a word written once stands at the beginning of a line than inside | 1.77 times | 2.54 times | 2.19 / 2.40 times | 1.69 / 2.11 / 2.46 times | 1.83 to 2.90 times |

## Bucket corpus

What this form is: [corpora](korpusy.md#bucket-corpus). Words in paragraphs: language A 11,133, language B 23,050.

### Signs and the word

| measure | what it says | A | B | halves of B | hands 1 / 2 / 3 | machine must be between |
|---|---|---|---|---|---|---|
| bits per sign | how much information one sign carries when the previous sign is known | 2.11 | 1.85 | 1.85 / 1.94 | 2.11 / 1.80 / 1.93 | 1.76 to 2.03 |
| firmness of sign positions | how often a sign stands at its usual place in the word (beginning, inside, end) | 77 % | 80 % | 80 / 79 % | 77 / 80 / 79 % | 75 to 84 % |
| word length | average number of signs in a word | 3.90 | 4.43 | 4.37 / 4.51 | 3.89 / 4.36 / 4.47 | 4.14 to 4.74 |
| spread of word length | how much the lengths of words differ (first part of the text) | 1.33 | 1.44 | 1.44 / 1.52 | 1.34 / 1.44 / 1.48 | 1.36 to 1.59 |
| spread of length, whole text | the same on the whole text | 1.37 | 1.47 | 1.44 / 1.51 | 1.36 / 1.43 / 1.49 | 1.36 to 1.59 |
| length of the most frequent words | length of the twenty most frequent words against the average; below 1 the frequent words are shorter | 0.77 times | 0.95 times | 0.90 / 0.95 times | 0.77 / 0.90 / 0.94 times | 0.86 to 1.00 times |
| words outside the pattern | words that cannot be written as front piece + number of `e` + back piece | 17 % | 25 % | 24 / 27 % | 17 / 24 / 26 % | 21 to 30 % |
| four most frequent cores | how many words have one of the four most frequent cores | 51 % | 55 % | 59 / 50 % | 51 / 61 / 51 % | 40 to 68 % |
| coupling of front and back piece | what the front piece of a word says about the back one | 0.302 bits | 0.319 bits | 0.357 / 0.280 bits | 0.302 / 0.375 / 0.271 bits | 0.202 to 0.435 bits |

### Vocabulary

| measure | what it says | A | B | halves of B | hands 1 / 2 / 3 | machine must be between |
|---|---|---|---|---|---|---|
| words in the sample | how many words were measured | 11,133 | 23,050 | 13,451 / 9,599 | 10,330 / 10,633 / 11,856 | no range |
| distinct words | how many distinct words there are in the first 9,000 words | 1,645 | 1,418 | 1,418 / 1,711 | 1,664 / 1,339 / 1,682 | 1,125 to 2,004 |
| of them once | how many of those distinct words occur only once | 62 % | 63 % | 63 / 63 % | 63 / 62 / 63 % | 60 to 66 % |
| once of all words | how often a reader meets a word that does not repeat | 11 % | 8.0 % | 8.6 / 12 % | 11 / 8.8 / 11 % | 4.3 to 16 % |
| once of the distinct words (sieve) | the same as "of them once", on the first 9,000 words | 62 % | 63 % | 63 / 63 % | 63 / 62 / 63 % | 60 to 66 % |
| distinct words per word of the text | richness of the vocabulary on the first 9,000 words | 18 % | 16 % | 16 / 19 % | 18 / 15 / 19 % | 12 to 22 % |
| entropy of words | how evenly the words alternate, in bits per word | 8.60 | 8.57 | 8.31 / 8.69 | 8.52 / 8.13 / 8.72 | 7.88 to 9.12 |
| the ten most frequent words | how much of the text the ten most frequent words make up | 23 % | 23 % | 23 / 21 % | 24 / 24 / 21 % | 19 to 26 % |
| words known from B | how many words of the sample also occur in language B | 86 % | 100 % | 100 / 100 % | 86 / 100 / 99 % | no range |

### The seam between words

| measure | what it says | A | B | halves of B | hands 1 / 2 / 3 | machine must be between |
|---|---|---|---|---|---|---|
| seam | what the last sign of a word says about the first sign of the next, over a shuffled text | 0.146 bits | 0.268 bits | 0.257 / 0.293 bits | 0.147 / 0.268 / 0.271 bits | 0.221 to 0.329 bits |
| coupling across the space (sieve) | the same without subtracting chance | 0.142 bits | 0.228 bits | 0.228 / 0.275 bits | 0.139 / 0.231 / 0.256 bits | 0.180 to 0.322 bits |
| seam inside a line | the seam only between words of the same line | 147 mbit | 269 mbit | 260 / 294 mbit | 148 / 271 / 270 mbit | 226 to 328 mbit |
| seam across the end of a line | the seam between the last word of a line and the first word of the next | 5 mbit | 7 mbit | 11 / −10 mbit | 1 / 3 / −3 mbit | −31 to 32 mbit |
| last sign against the word | how many times better the last sign predicts the beginning of the next word than the whole word | 1.31 times | 1.39 times | 1.25 / 1.50 times | 1.37 / 1.23 / 1.45 times | 0.99 to 1.76 times |
| `qok` after `-y` | how often a word in `k` after a word in `-y` has the form `qok` | 33 % | 58 % | 60 / 57 % | 32 / 62 / 55 % | 54 to 62 % |
| `ok` after `-n` | how often a word in `k` after a word in `-n` has the form `ok` | 58 % | 74 % | 79 / 71 % | 57 / 78 / 72 % | 63 to 86 % |
| `ch` with a prefix | how often a word in `ch` has `o` or `qo` before it | 2.3 % | 1.3 % | 1.0 / 1.6 % | 2.4 / 1.0 / 1.5 % | 0.5 to 2.1 % |
| ending → next core | what the ending of a word says about the core of the next word | 0.051 bits | 0.092 bits | 0.085 / 0.101 bits | 0.050 / 0.095 / 0.092 bits | 0.069 to 0.116 bits |

### Word order

| measure | what it says | A | B | halves of B | hands 1 / 2 / 3 | machine must be between |
|---|---|---|---|---|---|---|
| word linkage | what the previous word says about the next beyond what its first and last sign say | 0.003 bits | 0.010 bits | 0.008 / 0.005 bits | 0.002 / 0.006 / 0.005 bits | 0.000 to 0.015 bits |
| core linkage | the same for the cores of words | 0.002 bits | 0.004 bits | 0.002 / 0.003 bits | 0.002 / 0.001 / 0.002 bits | 0.000 to 0.005 bits |
| repeated pairs | how many times more often a pair of neighbouring words repeats than in a shuffled text | 1.25 times | 1.21 times | 1.22 / 1.41 times | 1.20 / 1.25 / 1.33 times | 1.02 to 1.60 times |
| word after one | how many times more often a word returns after one than the seam alone would give | 2.04 times | 2.28 times | 2.36 / 2.15 times | 1.83 / 2.15 / 1.96 times | 1.95 to 2.56 times |
| agreement of neighbours' endings | how many times more often neighbouring words have the same ending than by chance | 1.12 times | 1.02 times | 1.02 / 1.06 times | 1.13 / 1.01 / 1.03 times | 0.97 to 1.11 times |

### Page and sheet

| measure | what it says | A | B | halves of B | hands 1 / 2 / 3 | machine must be between |
|---|---|---|---|---|---|---|
| clusters of frequent words | do frequent words keep to neighbouring blocks of 200 words; 1 = a coin toss | 1.56 times | 1.55 times | 1.63 / 1.45 times | 1.57 / 1.67 / 1.45 times | 1.27 to 1.80 times |
| preference for endings | what a block of a hundred words says about the ending of a word | 176 mbit | 178 mbit | 176 / 137 mbit | 151 / 166 / 155 mbit | 96 to 218 mbit |
| sheet → back piece | what a block of 300 words says about the back piece of a word | 0.133 bits | 0.132 bits | 0.125 / 0.093 bits | 0.091 / 0.122 / 0.120 bits | 0.054 to 0.171 bits |
| own repeated words | how many sections of 90 words have a word that repeats only in them (the topic) | 3.3 % | 1.6 % | 4.0 / 0.9 % | 3.5 / 5.1 / 1.5 % | 0.0 to 7.1 % |
| words bound to a section | how many times more the words keep to their section than when dealt by chance; 1 = no topic | 1.19 times | 1.05 times | 1.03 / 0.97 times | 1.17 / 1.07 / 1.05 times | 0.89 to 1.13 times |
| once: line beginning | how many times more often a word written once stands at the beginning of a line than inside | 1.37 times | 1.96 times | 1.66 / 1.98 times | 1.30 / 1.64 / 2.00 times | 1.35 to 2.30 times |
