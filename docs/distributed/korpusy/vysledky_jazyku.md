# Languages against the tables

Made by the script `scripts/archive/metrics_machines.py markdown` from `data/metrics/languages.jsonl`; not edited by hand. How the texts of languages are measured is in the [description](stroje.md#languages-by-the-same-route), what follows from it in the [extreme corpora](../../pozorovani/krajni_korpusy.md).

Measured 83 texts from 83 language groups (the first 20,000 words, in lines and paragraphs as long as in language B). Each text in three forms: as it is; glued by the habit of the manuscript (a space after a word drops out as often as the manuscript leaves it out after a word of the same length); glued and split again by a careful cut (Latin letters only). The first two are read against the table "as written", the third against "carefully split". Reference of the scale: a homogeneous sample of the manuscript 36 of 36, another part of the manuscript 21 to 28, language A against B 17 to 24.

Eleven measures are tailored to the signs of the manuscript (`qok` after `-y`, cores, front and back piece) and say little in another script; they are marked with a dagger and the second count is without them.

## As it is

83 texts against the table "as written". Measures in the range of B out of 36: median 7, nine texts of ten between 2 and 11, at most 13. Without the measures tailored to the signs of the manuscript, out of 25: median 6, at most 10.

| measure | manuscript B | range of B | texts: median | 5 % to 95 % of texts | texts in range |
|---|---|---|---|---|---|
| bits per sign | 1.89 | 1.79 to 2.06 | 3.10 | 2.69 to 3.48 | 0 of 83 |
| firmness of sign positions | 80 % | 76 to 84 % | 64 % | 58 to 80 % | 5 of 83 |
| spread of word length | 1.54 | 1.46 to 1.70 | 2.46 | 1.49 to 4.23 | 4 of 83 |
| once of the distinct words (sieve) | 66 % | 63 to 70 % | 63 % | 38 to 76 % | 27 of 83 |
| distinct words per word of the text | 19 % | 14 to 30 % | 26 % | 11 to 49 % | 44 of 83 |
| coupling across the space (sieve) | 0.239 bits | 0.214 to 0.289 bits | 0.111 bits | 0.043 to 0.335 bits | 5 of 83 |
| agreement of neighbours' endings † | 1.04 times | 0.98 to 1.10 times | 1.10 times | 0.93 to 1.52 times | 25 of 83 |
| seam inside a line | 247 mbit | 227 to 275 mbit | 77 mbit | 25 to 255 mbit | 6 of 83 |
| seam across the end of a line | 5 mbit | −4 to 18 mbit | 70 mbit | 26 to 212 mbit | 3 of 83 |
| last sign against the word | 1.38 times | 0.96 to 1.83 times | 0.39 times | 0.18 to 0.93 times | 2 of 83 |
| length of the most frequent words | 0.95 times | 0.85 to 0.99 times | 0.62 times | 0.50 to 0.81 times | 2 of 83 |
| entropy of words | 8.91 | 8.17 to 9.51 | 9.35 | 8.13 to 11.59 | 41 of 83 |
| the ten most frequent words | 23 % | 17 to 27 % | 22 % | 8.9 to 34 % | 45 of 83 |
| `qok` after `-y` † | 59 % | 54 to 63 % | 0.0 % | 0.0 to 0.0 % | 0 of 83 |
| `ok` after `-n` † | 74 % | 64 to 86 % | 0.0 % | 0.0 to 1.6 % | 0 of 83 |
| `ch` with a prefix † | 1.0 % | 0.9 to 1.2 % | 100 % | 100 to 100 % | 0 of 83 |
| repeated pairs | 1.24 times | 1.02 to 1.68 times | 1.93 times | 1.52 to 8.62 times | 17 of 83 |
| word linkage | 0.005 bits | −0.001 to 0.007 bits | 0.302 bits | 0.103 to 0.596 bits | 0 of 83 |
| word after one | 2.47 times | 1.68 to 2.86 times | 0.98 times | 0.48 to 3.58 times | 8 of 83 |
| clusters of frequent words | 1.54 times | 1.07 to 1.89 times | 1.31 times | 1.13 to 1.71 times | 79 of 83 |
| preference for endings † | 169 mbit | 76 to 224 mbit | 12 mbit | 0 to 38 mbit | 0 of 83 |
| core linkage † | 0.003 bits | 0.000 to 0.004 bits | 0.464 bits | 0.142 to 0.878 bits | 0 of 83 |
| ending → next core † | 0.082 bits | 0.070 to 0.087 bits | 0.081 bits | 0.000 to 0.257 bits | 7 of 83 |
| four most frequent cores † | 54 % | 38 to 67 % | 16 % | 5.3 to 25 % | 0 of 83 |
| distinct words | 1,732 | 1,257 to 2,682 | 2,303 | 1,020 to 4,450 | 44 of 83 |
| of them once | 66 % | 63 to 70 % | 63 % | 38 to 76 % | 27 of 83 |
| once of all words | 11 % | 5.2 to 21 % | 12 % | 2.5 to 27 % | 62 of 83 |
| once: line beginning | 2.43 times | 2.10 to 2.60 times | 1.00 times | 0.92 to 1.10 times | 0 of 83 |
| word length | 4.50 | 4.17 to 4.87 | 4.54 | 3.51 to 8.87 | 30 of 83 |
| spread of length, whole text | 1.57 | 1.45 to 1.71 | 2.47 | 1.48 to 4.20 | 6 of 83 |
| words outside the pattern † | 28 % | 21 to 36 % | 84 % | 66 to 100 % | 0 of 83 |
| seam | 0.244 bits | 0.221 to 0.277 bits | 0.077 bits | 0.024 to 0.255 bits | 6 of 83 |
| coupling of front and back piece † | 0.326 bits | 0.157 to 0.482 bits | 0.173 bits | 0.000 to 0.410 bits | 47 of 83 |
| own repeated words | 1.6 % | 0.0 to 9.9 % | 36 % | 11 to 91 % | 2 of 83 |
| words bound to a section | 1.10 times | 1.03 to 1.18 times | 1.45 times | 1.21 to 1.80 times | 3 of 83 |
| sheet → back piece † | 0.123 bits | 0.039 to 0.165 bits | 0.038 bits | 0.000 to 0.115 bits | 41 of 83 |

## Glued by the habit of the manuscript

83 texts against the table "as written". Measures in the range of B out of 36: median 4, nine texts of ten between 1 and 11, at most 12. Without the measures tailored to the signs of the manuscript, out of 25: median 3, at most 10.

| measure | manuscript B | range of B | texts: median | 5 % to 95 % of texts | texts in range |
|---|---|---|---|---|---|
| bits per sign | 1.89 | 1.79 to 2.06 | 3.17 | 2.78 to 3.58 | 0 of 83 |
| firmness of sign positions | 80 % | 76 to 84 % | 66 % | 60 to 80 % | 5 of 83 |
| spread of word length | 1.54 | 1.46 to 1.70 | 2.68 | 1.80 to 4.69 | 1 of 83 |
| once of the distinct words (sieve) | 66 % | 63 to 70 % | 72 % | 62 to 80 % | 24 of 83 |
| distinct words per word of the text | 19 % | 14 to 30 % | 37 % | 21 to 56 % | 19 of 83 |
| coupling across the space (sieve) | 0.239 bits | 0.214 to 0.289 bits | 0.104 bits | 0.041 to 0.271 bits | 7 of 83 |
| agreement of neighbours' endings † | 1.04 times | 0.98 to 1.10 times | 1.09 times | 0.91 to 1.49 times | 22 of 83 |
| seam inside a line | 247 mbit | 227 to 275 mbit | 67 mbit | 26 to 230 mbit | 3 of 83 |
| seam across the end of a line | 5 mbit | −4 to 18 mbit | 70 mbit | 24 to 214 mbit | 3 of 83 |
| last sign against the word | 1.38 times | 0.96 to 1.83 times | 0.48 times | 0.21 to 1.01 times | 2 of 83 |
| length of the most frequent words | 0.95 times | 0.85 to 0.99 times | 0.58 times | 0.46 to 0.76 times | 2 of 83 |
| entropy of words | 8.91 | 8.17 to 9.51 | 10.45 | 9.07 to 11.90 | 9 of 83 |
| the ten most frequent words | 23 % | 17 to 27 % | 16 % | 6.6 to 24 % | 34 of 83 |
| `qok` after `-y` † | 59 % | 54 to 63 % | 0.0 % | 0.0 to 0.0 % | 0 of 83 |
| `ok` after `-n` † | 74 % | 64 to 86 % | 0.0 % | 0.0 to 1.5 % | 0 of 83 |
| `ch` with a prefix † | 1.0 % | 0.9 to 1.2 % | 100 % | 100 to 100 % | 0 of 83 |
| repeated pairs | 1.24 times | 1.02 to 1.68 times | 2.73 times | 1.82 to 11.87 times | 1 of 83 |
| word linkage | 0.005 bits | −0.001 to 0.007 bits | 0.206 bits | 0.056 to 0.469 bits | 0 of 83 |
| word after one | 2.47 times | 1.68 to 2.86 times | 1.04 times | 0.54 to 3.40 times | 11 of 83 |
| clusters of frequent words | 1.54 times | 1.07 to 1.89 times | 1.24 times | 1.07 to 1.57 times | 75 of 83 |
| preference for endings † | 169 mbit | 76 to 224 mbit | 12 mbit | 0 to 41 mbit | 0 of 83 |
| core linkage † | 0.003 bits | 0.000 to 0.004 bits | 0.293 bits | 0.071 to 0.647 bits | 0 of 83 |
| ending → next core † | 0.082 bits | 0.070 to 0.087 bits | 0.060 bits | 0.000 to 0.163 bits | 5 of 83 |
| four most frequent cores † | 54 % | 38 to 67 % | 11 % | 4.1 to 17 % | 0 of 83 |
| distinct words | 1,732 | 1,257 to 2,682 | 3,304 | 1,927 to 5,025 | 19 of 83 |
| of them once | 66 % | 63 to 70 % | 72 % | 62 to 80 % | 24 of 83 |
| once of all words | 11 % | 5.2 to 21 % | 22 % | 10 to 38 % | 36 of 83 |
| once: line beginning | 2.43 times | 2.10 to 2.60 times | 1.06 times | 0.97 to 1.15 times | 0 of 83 |
| word length | 4.50 | 4.17 to 4.87 | 5.34 | 4.28 to 9.34 | 18 of 83 |
| spread of length, whole text | 1.57 | 1.45 to 1.71 | 2.72 | 1.82 to 4.67 | 1 of 83 |
| words outside the pattern † | 28 % | 21 to 36 % | 90 % | 78 to 100 % | 0 of 83 |
| seam | 0.244 bits | 0.221 to 0.277 bits | 0.067 bits | 0.026 to 0.226 bits | 3 of 83 |
| coupling of front and back piece † | 0.326 bits | 0.157 to 0.482 bits | 0.118 bits | 0.000 to 0.268 bits | 22 of 83 |
| own repeated words | 1.6 % | 0.0 to 9.9 % | 44 % | 15 to 92 % | 1 of 83 |
| words bound to a section | 1.10 times | 1.03 to 1.18 times | 1.50 times | 1.24 to 1.86 times | 1 of 83 |
| sheet → back piece † | 0.123 bits | 0.039 to 0.165 bits | 0.039 bits | 0.000 to 0.106 bits | 40 of 83 |

## Glued and split again

70 texts against the table "carefully split". Measures in the range of B out of 36: median 2, nine texts of ten between 0 and 6, at most 10. Without the measures tailored to the signs of the manuscript, out of 25: median 2, at most 8.

| measure | manuscript B | range of B | texts: median | 5 % to 95 % of texts | texts in range |
|---|---|---|---|---|---|
| bits per sign | 1.79 | 1.70 to 1.94 | 3.11 | 2.70 to 3.34 | 0 of 70 |
| firmness of sign positions | 82 % | 76 to 86 % | 63 % | 58 to 80 % | 5 of 70 |
| spread of word length | 1.58 | 1.45 to 1.84 | 2.73 | 1.82 to 5.06 | 3 of 70 |
| once of the distinct words (sieve) | 61 % | 58 to 65 % | 67 % | 53 to 78 % | 16 of 70 |
| distinct words per word of the text | 10 % | 7.7 to 16 % | 26 % | 13 to 49 % | 7 of 70 |
| coupling across the space (sieve) | 0.291 bits | 0.219 to 0.435 bits | 0.118 bits | 0.040 to 0.315 bits | 8 of 70 |
| agreement of neighbours' endings † | 0.99 times | 0.93 to 1.08 times | 1.10 times | 0.91 to 1.48 times | 29 of 70 |
| seam inside a line | 353 mbit | 294 to 426 mbit | 81 mbit | 30 to 237 mbit | 1 of 70 |
| seam across the end of a line | 8 mbit | −24 to 28 mbit | 69 mbit | 25 to 228 mbit | 7 of 70 |
| last sign against the word | 1.17 times | 0.87 to 1.41 times | 0.40 times | 0.18 to 0.65 times | 1 of 70 |
| length of the most frequent words | 0.94 times | 0.86 to 0.99 times | 0.60 times | 0.45 to 0.75 times | 2 of 70 |
| entropy of words | 7.50 | 6.96 to 8.02 | 9.13 | 7.95 to 11.47 | 2 of 70 |
| the ten most frequent words | 34 % | 29 to 36 % | 24 % | 9.1 to 35 % | 13 of 70 |
| `qok` after `-y` † | 58 % | 53 to 62 % | 0.0 % | 0.0 to 0.0 % | 0 of 70 |
| `ok` after `-n` † | 74 % | 63 to 86 % | 0.0 % | 0.0 to 1.5 % | 0 of 70 |
| `ch` with a prefix † | 0.9 % | 0.7 to 1.1 % | 100 % | 100 to 100 % | 0 of 70 |
| repeated pairs | 1.13 times | 1.05 to 1.27 times | 1.82 times | 1.40 to 7.01 times | 2 of 70 |
| word linkage | 0.031 bits | 0.006 to 0.044 bits | 0.287 bits | 0.094 to 0.612 bits | 1 of 70 |
| word after one | 2.27 times | 1.44 to 2.69 times | 0.92 times | 0.49 to 2.96 times | 7 of 70 |
| clusters of frequent words | 1.34 times | 1.25 to 1.53 times | 1.27 times | 1.09 to 1.62 times | 31 of 70 |
| preference for endings † | 161 mbit | 81 to 200 mbit | 13 mbit | 0 to 39 mbit | 0 of 70 |
| core linkage † | 0.011 bits | 0.003 to 0.015 bits | 0.439 bits | 0.123 to 0.809 bits | 0 of 70 |
| ending → next core † | 0.116 bits | 0.096 to 0.139 bits | 0.092 bits | 0.000 to 0.234 bits | 13 of 70 |
| four most frequent cores † | 70 % | 59 to 81 % | 18 % | 5.4 to 28 % | 0 of 70 |
| distinct words | 941 | 696 to 1,431 | 2,336 | 1,186 to 4,414 | 7 of 70 |
| of them once | 61 % | 58 to 65 % | 67 % | 53 to 78 % | 16 of 70 |
| once of all words | 4.9 % | 2.5 to 9.8 % | 14 % | 4.1 to 29 % | 14 of 70 |
| once: line beginning | 2.57 times | 1.96 to 2.87 times | 1.23 times | 1.02 to 1.44 times | 1 of 70 |
| word length | 3.71 | 3.50 to 3.94 | 4.59 | 3.43 to 9.42 | 4 of 70 |
| spread of length, whole text | 1.63 | 1.44 to 1.84 | 2.72 | 1.81 to 5.04 | 3 of 70 |
| words outside the pattern † | 8.0 % | 6.3 to 10.0 % | 81 % | 67 to 99 % | 0 of 70 |
| seam | 0.352 bits | 0.293 to 0.425 bits | 0.079 bits | 0.029 to 0.237 bits | 1 of 70 |
| coupling of front and back piece † | 0.724 bits | 0.523 to 0.910 bits | 0.190 bits | 0.020 to 0.396 bits | 1 of 70 |
| own repeated words | 1.0 % | 0.0 to 5.3 % | 24 % | 7.4 to 73 % | 2 of 70 |
| words bound to a section | 1.04 times | 0.90 to 1.11 times | 1.41 times | 1.20 to 1.76 times | 0 of 70 |
| sheet → back piece † | 0.125 bits | 0.062 to 0.157 bits | 0.041 bits | 0.009 to 0.106 bits | 10 of 70 |

## Glued by the rank of short words

83 texts against the table "as written". Measures in the range of B out of 36: median 4, nine texts of ten between 1 and 10, at most 12. Without the measures tailored to the signs of the manuscript, out of 25: median 3, at most 10.

| measure | manuscript B | range of B | texts: median | 5 % to 95 % of texts | texts in range |
|---|---|---|---|---|---|
| bits per sign | 1.89 | 1.79 to 2.06 | 3.18 | 2.79 to 3.56 | 0 of 83 |
| firmness of sign positions | 80 % | 76 to 84 % | 66 % | 60 to 80 % | 5 of 83 |
| spread of word length | 1.54 | 1.46 to 1.70 | 2.87 | 1.91 to 4.75 | 1 of 83 |
| once of the distinct words (sieve) | 66 % | 63 to 70 % | 71 % | 62 to 79 % | 24 of 83 |
| distinct words per word of the text | 19 % | 14 to 30 % | 36 % | 20 to 55 % | 22 of 83 |
| coupling across the space (sieve) | 0.239 bits | 0.214 to 0.289 bits | 0.108 bits | 0.041 to 0.288 bits | 7 of 83 |
| agreement of neighbours' endings † | 1.04 times | 0.98 to 1.10 times | 1.10 times | 0.91 to 1.53 times | 24 of 83 |
| seam inside a line | 247 mbit | 227 to 275 mbit | 73 mbit | 26 to 243 mbit | 3 of 83 |
| seam across the end of a line | 5 mbit | −4 to 18 mbit | 72 mbit | 25 to 216 mbit | 2 of 83 |
| last sign against the word | 1.38 times | 0.96 to 1.83 times | 0.43 times | 0.20 to 1.00 times | 2 of 83 |
| length of the most frequent words | 0.95 times | 0.85 to 0.99 times | 0.58 times | 0.43 to 0.75 times | 1 of 83 |
| entropy of words | 8.91 | 8.17 to 9.51 | 10.31 | 9.05 to 11.85 | 13 of 83 |
| the ten most frequent words | 23 % | 17 to 27 % | 16 % | 7.0 to 25 % | 34 of 83 |
| `qok` after `-y` † | 59 % | 54 to 63 % | 0.0 % | 0.0 to 0.0 % | 0 of 83 |
| `ok` after `-n` † | 74 % | 64 to 86 % | 0.0 % | 0.0 to 2.9 % | 0 of 83 |
| `ch` with a prefix † | 1.0 % | 0.9 to 1.2 % | 100 % | 100 to 100 % | 0 of 83 |
| repeated pairs | 1.24 times | 1.02 to 1.68 times | 2.64 times | 1.83 to 12.47 times | 3 of 83 |
| word linkage | 0.005 bits | −0.001 to 0.007 bits | 0.227 bits | 0.061 to 0.464 bits | 0 of 83 |
| word after one | 2.47 times | 1.68 to 2.86 times | 1.15 times | 0.53 to 4.12 times | 12 of 83 |
| clusters of frequent words | 1.54 times | 1.07 to 1.89 times | 1.28 times | 1.10 to 1.71 times | 79 of 83 |
| preference for endings † | 169 mbit | 76 to 224 mbit | 13 mbit | 0 to 41 mbit | 0 of 83 |
| core linkage † | 0.003 bits | 0.000 to 0.004 bits | 0.326 bits | 0.091 to 0.700 bits | 0 of 83 |
| ending → next core † | 0.082 bits | 0.070 to 0.087 bits | 0.058 bits | 0.000 to 0.178 bits | 7 of 83 |
| four most frequent cores † | 54 % | 38 to 67 % | 12 % | 3.9 to 18 % | 0 of 83 |
| distinct words | 1,732 | 1,257 to 2,682 | 3,211 | 1,807 to 4,917 | 22 of 83 |
| of them once | 66 % | 63 to 70 % | 71 % | 62 to 79 % | 24 of 83 |
| once of all words | 11 % | 5.2 to 21 % | 21 % | 9.7 to 35 % | 40 of 83 |
| once: line beginning | 2.43 times | 2.10 to 2.60 times | 1.06 times | 0.99 to 1.18 times | 0 of 83 |
| word length | 4.50 | 4.17 to 4.87 | 5.26 | 4.11 to 9.35 | 18 of 83 |
| spread of length, whole text | 1.57 | 1.45 to 1.71 | 2.83 | 1.91 to 4.70 | 1 of 83 |
| words outside the pattern † | 28 % | 21 to 36 % | 88 % | 77 to 100 % | 0 of 83 |
| seam | 0.244 bits | 0.221 to 0.277 bits | 0.072 bits | 0.026 to 0.242 bits | 3 of 83 |
| coupling of front and back piece † | 0.326 bits | 0.157 to 0.482 bits | 0.120 bits | 0.000 to 0.302 bits | 29 of 83 |
| own repeated words | 1.6 % | 0.0 to 9.9 % | 45 % | 14 to 96 % | 1 of 83 |
| words bound to a section | 1.10 times | 1.03 to 1.18 times | 1.48 times | 1.24 to 1.83 times | 1 of 83 |
| sheet → back piece † | 0.123 bits | 0.039 to 0.165 bits | 0.041 bits | 0.000 to 0.107 bits | 41 of 83 |

## Glued by rank and split again

70 texts against the table "carefully split". Measures in the range of B out of 36: median 2, nine texts of ten between 0 and 6, at most 10. Without the measures tailored to the signs of the manuscript, out of 25: median 2, at most 8.

| measure | manuscript B | range of B | texts: median | 5 % to 95 % of texts | texts in range |
|---|---|---|---|---|---|
| bits per sign | 1.79 | 1.70 to 1.94 | 3.11 | 2.70 to 3.34 | 0 of 70 |
| firmness of sign positions | 82 % | 76 to 86 % | 63 % | 59 to 80 % | 5 of 70 |
| spread of word length | 1.58 | 1.45 to 1.84 | 2.86 | 1.95 to 5.06 | 2 of 70 |
| once of the distinct words (sieve) | 61 % | 58 to 65 % | 67 % | 52 to 77 % | 13 of 70 |
| distinct words per word of the text | 10 % | 7.7 to 16 % | 26 % | 13 to 49 % | 7 of 70 |
| coupling across the space (sieve) | 0.291 bits | 0.219 to 0.435 bits | 0.118 bits | 0.039 to 0.312 bits | 9 of 70 |
| agreement of neighbours' endings † | 0.99 times | 0.93 to 1.08 times | 1.09 times | 0.92 to 1.47 times | 29 of 70 |
| seam inside a line | 353 mbit | 294 to 426 mbit | 85 mbit | 26 to 238 mbit | 1 of 70 |
| seam across the end of a line | 8 mbit | −24 to 28 mbit | 69 mbit | 27 to 229 mbit | 7 of 70 |
| last sign against the word | 1.17 times | 0.87 to 1.41 times | 0.39 times | 0.18 to 0.62 times | 1 of 70 |
| length of the most frequent words | 0.94 times | 0.86 to 0.99 times | 0.59 times | 0.45 to 0.75 times | 2 of 70 |
| entropy of words | 7.50 | 6.96 to 8.02 | 9.18 | 7.93 to 11.46 | 2 of 70 |
| the ten most frequent words | 34 % | 29 to 36 % | 24 % | 8.8 to 35 % | 8 of 70 |
| `qok` after `-y` † | 58 % | 53 to 62 % | 0.0 % | 0.0 to 0.0 % | 0 of 70 |
| `ok` after `-n` † | 74 % | 63 to 86 % | 0.0 % | 0.0 to 2.1 % | 0 of 70 |
| `ch` with a prefix † | 0.9 % | 0.7 to 1.1 % | 100 % | 100 to 100 % | 0 of 70 |
| repeated pairs | 1.13 times | 1.05 to 1.27 times | 1.82 times | 1.41 to 7.70 times | 2 of 70 |
| word linkage | 0.031 bits | 0.006 to 0.044 bits | 0.287 bits | 0.090 to 0.613 bits | 1 of 70 |
| word after one | 2.27 times | 1.44 to 2.69 times | 0.94 times | 0.54 to 3.07 times | 8 of 70 |
| clusters of frequent words | 1.34 times | 1.25 to 1.53 times | 1.26 times | 1.09 to 1.56 times | 35 of 70 |
| preference for endings † | 161 mbit | 81 to 200 mbit | 15 mbit | 0 to 38 mbit | 0 of 70 |
| core linkage † | 0.011 bits | 0.003 to 0.015 bits | 0.440 bits | 0.132 to 0.814 bits | 0 of 70 |
| ending → next core † | 0.116 bits | 0.096 to 0.139 bits | 0.080 bits | 0.000 to 0.233 bits | 10 of 70 |
| four most frequent cores † | 70 % | 59 to 81 % | 18 % | 5.0 to 27 % | 0 of 70 |
| distinct words | 941 | 696 to 1,431 | 2,328 | 1,192 to 4,401 | 7 of 70 |
| of them once | 61 % | 58 to 65 % | 67 % | 52 to 77 % | 13 of 70 |
| once of all words | 4.9 % | 2.5 to 9.8 % | 15 % | 4.3 to 29 % | 15 of 70 |
| once: line beginning | 2.57 times | 1.96 to 2.87 times | 1.23 times | 1.02 to 1.48 times | 0 of 70 |
| word length | 3.71 | 3.50 to 3.94 | 4.63 | 3.51 to 9.42 | 6 of 70 |
| spread of length, whole text | 1.63 | 1.44 to 1.84 | 2.85 | 1.94 to 5.07 | 2 of 70 |
| words outside the pattern † | 8.0 % | 6.3 to 10.0 % | 81 % | 66 to 99 % | 0 of 70 |
| seam | 0.352 bits | 0.293 to 0.425 bits | 0.084 bits | 0.026 to 0.238 bits | 1 of 70 |
| coupling of front and back piece † | 0.724 bits | 0.523 to 0.910 bits | 0.196 bits | 0.018 to 0.400 bits | 1 of 70 |
| own repeated words | 1.0 % | 0.0 to 5.3 % | 26 % | 7.8 to 95 % | 1 of 70 |
| words bound to a section | 1.04 times | 0.90 to 1.11 times | 1.41 times | 1.16 to 1.82 times | 0 of 70 |
| sheet → back piece † | 0.125 bits | 0.062 to 0.157 bits | 0.039 bits | 0.010 to 0.107 bits | 11 of 70 |

## Checks without words and without order

The largest text of each group with the words shuffled and with the signs shuffled inside each word, by the same route. Measures in the range of B (median):

| check | as it is | glued | glued and split |
|---|---|---|---|
| words shuffled (74 texts) | 9 | 5 | 6 |
| signs shuffled within words (73 texts) | 6 | 5 | 4 |
