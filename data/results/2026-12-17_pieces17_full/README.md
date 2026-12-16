# I539: complete parses tighten the reversible 17-piece bound

```toml
datum = 2026-12-17
jmeno = "pieces17_full"
rodina = "astra"
co = "Bound I539 using complete parses."
otazka = "How much can a reversible 17-piece table cover?"
mira = "Integer upper bound and exhaustive output check."
nula = "Deterministic bound on the original inventory."
kontrola = "Enumerate all 88723 messages for both tables."
skript = "data/results/2026-12-17_pieces17_full/verify.py"
verdikt = "no"
vysledek = "At most 7101/11346 training tokens; new table 5978 train and 6072 test."
fakta = ["I539"]
skripty = ["data/results/2026-12-17_pieces17_full/verify.py"]
commit = "74592823"
soubory = ["verify.py"]
data_v_gitu = true
vyplneno = "17 Dec 2026"
```

Under [I539’s original rules](https://github.com/Bystroushaak/lets_crack_voynich/tree/74592823535801c10b6e663498fa714cfb8f569a/data/results/2026-12-16_pieces17), at most **7,101 of 11,346 training tokens** can be covered, versus the published upper bound of 8,395. The new reversible table `a aiin ch da dy e k keey l o pch qo r s sh t y` covers 5,978 training and 6,072 original test tokens; the original table covers 5,575 and 5,679 respectively. The original test pages are reused, not a new blind sample. Both tables produce 88,723 distinct spellings over all ordered two-to-four-piece messages.

The bound requires one complete parse for a credited token. It groups words with identical parse supports and uses the 17-piece budget, one support per group, piece membership, and necessary short collision constraints. The verifier reconstructs 2,261 groups, 13,939 supports, and 4,863 collision exclusions. It verifies integer row prices at scale 10,000,000: for Av ≤ b, nonnegative prices y, and v in [0,1], the upper bound is b·y + sum(max(0,c−Aᵀy)). Exact evaluation gives 71,012,241,111 / 10,000,000, which floors to 7,101.

Run `python3 data/results/2026-12-17_pieces17_full/verify.py` from upstream commit 74592823535801c10b6e663498fa714cfb8f569a with these two files applied. Standard library only; `--weights` prints nonzero certificate entries. No source corpus is included. This bounds the specific fixed reversible model, not moving tables or changed word breaks.

Contribution by ArcticWinter with AI coding assistance.
