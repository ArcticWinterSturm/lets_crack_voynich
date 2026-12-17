# Does one reset per page side need 17 letters? (I572)

```toml
datum = "2026-12-17"
jmeno = "page_capacity"
rodina = "astra"
co = "Compare the I571 page-side fit to random groups of the same sizes and measure the number of different contacts after qo."
otazka = "Does a perfect fit at 17 inputs distinguish real pages from shuffled ones?"
mira = "Smallest number of input slots for an exact tree fit and sum of distinct first contacts per side."
nula = "999 deals of whole tails across the book and within scribal hand. Then exchange whole lines with equal numbers of starts within hand, quire or leaf."
kontrola = "I571 score, direct prefix counts, slot agreement with IT, raw ZL and independent checks of recurrence on other lines."
skript = "data/results/2026-12-17_page_capacity/page_capacity.py"
verdikt = "open"
vysledek = "13 choices suffice per node on the original pages. All 999 within-hand agreement deals fit at 17. First contacts cluster locally, but the recto-verso exchange gives 172/999 at least as concentrated on agreement."
fakta = ["I572"]
commit = "6fb5955c"
skripty = ["data/results/2026-12-17_page_capacity/page_capacity.py", "data/results/2026-12-17_page_capacity/page_lines.py"]
soubory = ["deals.tsv", "line_deals.tsv", "line_plan.md", "lines.tsv", "lines.txt", "plan.md", "scores.txt", "sides.tsv"]
data_v_gitu = true
vyplneno = "17 Dec 2026"
```

[The 17-input test](../2026-12-17_contact_budget/README.md) could
fit every observed continuation after qo if each page side had
its own response tree. How much does that tell us? Each state
may have its own assignment of contacts to input letters. A node
is a prefix of contacts following qo, including the empty prefix.
Count different next contacts at each node on each side. The
largest count is the minimum alphabet size in this permissive
model. It tests a necessary condition only.

## Small groups already pass

Use the I571 repeat, unit, unit, closed reading. Each e takes a
step. The i lengths and bench forms are distinct choices. Count up
to and including the next qo or the clean run boundary. There are
4,220 nonempty tails on 200 sides at clean slots agreeing with IT.
The maximum is **13**, reached after qo k on f107v. In raw ZL,
5,154 tails on 204 sides also need 13. See [the side table](sides.tsv).

Shuffle tails while preserving the number assigned to each side.
Each cell counts deals out of 999. Smaller maxima fit more easily.

| Sample | Exchange within | Fit at 17 | Fit at 13 |
|---|---|---:|---:|
| Agreement | Book | 999 | 661 |
| Agreement | Hand | 999 | 892 |
| ZL | Book | 995 | 135 |
| ZL | Hand | 996 | 476 |

A perfect fit at 17 gives little reason to infer a page reset.
This does not test the physical assignments of a particular wheel.

## Local reuse of contacts

Count each distinct first contact once per side, then sum across
sides. For instance, 30 occurrences of k after qo on a side count
as one. The total on agreement is 800. The median for random groups
within hand is 869. None of the 999 deals give 800 or less.

Could repeated writing on a single line account for this? Keep
whole lines together, exchanging only lines with the same number
of observed starts and the same hand. As a second measure, count
individual starts whose first contact does not occur after qo on
any other line of that side. The real count is 417 on agreement.
Both measures count ties in the direction of stronger reuse.

| Agreement, whole lines | Movable starts | Median distinct total | Deals ≤ 800 | Median without another line | Deals ≤ 417 |
|---|---:|---:|---:|---:|---:|
| Same hand | 4,127 | 862 | 0 | 471 | 0 |
| Also same quire | 4,084 | 826 | 0 | 441 | 34 |
| Also same numbered leaf within hand | 3,230 | 805 | 172 | 430 | 96 |

Leaf exchange is restricted to ordinary r/v side names. Other
sides stay fixed. Unknown hands form a separate stratum. A movable
start belongs to a block containing at least two sides. Raw ZL has a
stronger apparent side effect, with 7 of 999 leaf deals as low as
its total of 898 and 7 as low as its 467 starts without a match on
another line. These samples overlap. They differ in size, eligible
sites and where clean runs break. See [both samples](lines.tsv).

There is local reuse across lines. Whether a page boundary itself
matters remains uncertain. Subject matter, scribal habits, repeated
input and settings shared across nearby lines could all contribute.
The whole-line tests followed inspection of the first results.

## Reproduction

1. Put the project scripts directory on the Python path. Run
   `page_capacity.py` with an empty scratch directory via `--out`.
   It checks the capacity test against I571 on every draw and
   against direct prefix counts on each original and two deals.
   Compare scores.txt, sides.tsv and deals.tsv.
2. Run `page_lines.py` with the same output directory. Compare
   lines.txt, lines.tsv and line_deals.tsv. It verifies the page
   sizes on every deal and checks both original statistics by
   direct counting. The plans record the seeds and test order.
