# Words by page

> !! **[Open the tool](reverse_index/index.html)**

A reverse index of the manuscript: for each word it shows on which pages it stands and in what role. Indy wrote it on 8 Oct 2026.

## What it shows

On the left is a list of words. One can search in it by a part of a word, sort alphabetically or by the number of pages and restrict it to words that stand at least once for certain. The left and right arrows go to the previous and next word.

On the right are eight grids. Each has one square per page, in the order of the book (227 pages):

| grid | when the square is coloured |
|---|---|
| whole page | the word stands anywhere on the page |
| paragraph | in the text of a paragraph |
| label | in a label next to a drawing |
| text along the circle | in text written around |
| text along the ray | in text written from the centre |
| line beginning | as the first word of a line |
| line end | as the last word of a line |
| paragraph beginning | as the first word of the line that begins a paragraph |

A line here is one locus of the transcription, whether it is a line of a paragraph, a label or a ring. The grids overlap: a word at the beginning of a paragraph is coloured in four.

| colour | what it means |
|---|---|
| white | the word is not on the page |
| green | it stands there for certain |
| red | only possibly |
| orange | once for certain and once possibly |

A click on a square opens the scan of the page.

## What is "only possible"

The words come from the transcription as it is written; nothing is cut or merged. Uncertain are:

- **every reading of a word with variants:** `[o:a]` gives both readings, two such places in one word all four combinations;
- **every word in a stretch with an uncertain space:** `or,y` gives `or`, `y` and `ory`.

Readings with an illegible sign are left out. Rare signs keep their code (`@169;`).

An example from the wheel on f57v: the transcription has `sal,y` at the beginning of the first ring, so on that page `sal`, `y` and `saly` are only possible. [On the wheel we read `saly`](../remotefox_analyza_kola.md#where-we-read-the-wheel-differently-from-the-transcription); in the tool `saly` has five pages, four for certain and f57v possibly.

## Numbers

227 pages and 10,403 distinct words, of which 7,392 stand at least once for certain. There are more distinct words than in the text as it is written, because all possible readings are counted.

| grid | words that have something in it |
|---|---|
| whole page | 10,403 |
| paragraph | 9,094 |
| label | 946 |
| text along the circle | 1,365 |
| text along the ray | 312 |
| line beginning | 3,030 |
| line end | 3,181 |
| paragraph beginning | 654 |

Check: with the first reading of every bracket, the comma read as a space and a rare sign as `?`, the words come out word for word the same as the column `written` in `data/corpus/tokens.tsv`. If not, the script fails.

## Limits

- **The number of pages of a word includes "only possible".** `dairal` has nine pages in the tool, it stands for certain on five; on f58v, f106r, f108v and f111r it arises only by joining across an uncertain space (`dair,al`; on f108v additionally with an uncertain reading, `da[ir:is],al`).
- **The tool knows neither our reading nor the forms of the text:** no splitting of merged words, no merging of free shapes. It is the transcription.

**Files:** `scripts/archive/reverse_index.py`, `data/results/2026-10-08_reverse_index/reverse_index.json`, `tools/reverse_index/index.html`, `tools/reverse_index/data.js`
