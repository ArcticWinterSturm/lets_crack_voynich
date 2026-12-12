# f66r line 5: the whole line from the `qokar` ray (27-28 Oct 2026)

An observation from a conversation between RemoteFox and the controller, and two measurements on it. Status: **open, to be checked** (TODO P0 "f66r l. 5 and the `qokar` ray"). The reading of f66r is RemoteFox's from paper (`papir_prepis.txt`, `box.sources.f66r.blocks(by="paper")`), the wheel is `box.sources.wheel`, the canon `sh` = bench with `d`/`s`/`r`/`y`.

## The line

```
y   qokeeody  qokeody  qokeody  qokar  sheky  qokeeody  okedy  kodary
```

`y` is the sign at the line (block `qor`, first line of the block; the word of column `qor` stands alone on `q`). Six words of eight start with `q`. RemoteFox: "the fact that the ciphertext suddenly writes a line full of q is really weird".

## Where the line takes its pieces from

Breakdown from `scripts/analysis/f66r/qline_moves.py` (grammar "both, skip 2"; `r1.39` = ring 1, place 39; letter angles of the piece from the scan):

| word | moves and pieces |
|---|---|
| `qokeeody` | `qok` from r1.39 `qokar` [222.3-226.2°] → thread to r4.29 `otodal` → jump +2 to r4.31 `oteeody` → `eeody` [256.1-269.0°] |
| `qokeody` (2×) | the same, from `oteeody` only `eody` [257.2-269.0°] |
| `qokar` | the whole item r1.39 |
| `sheky` | from `qokar` thread to r4.30 `sheky` [228.8-243.8°], whole item |
| `okedy` | `ok` from `qokar` + `ed`, `y` from `sheky` |
| `kodary` | `k` from `sheky`, `odar` from r4.28 `teodar` [182.2-197.8°], `y` from r1.34 `karody` |

The whole line lives in one sector of the wheel, roughly 183-269°, on rings 1 and 4. `sheky` (r4, 228.8-243.8°) lies exactly across from `qokar` (r1, 222.3-231.45°), on the same line from the centre.

## The sector, the quadrants and the centre of the wheel

- The sector lies across the boundary of quadrants 3 and 4 (quadrant 4 starts at 219.85°): `karody` 183°, `okeey` 202° in quadrant 3; `qokar`, `sheky`, `oteeody` in quadrant 4. `qokar` is 2.5° past the boundary.
- According to RemoteFox's reading of the centre ([wheel analysis, transition graph](../../remotefox/remotefox_analyza_kola.md#transition-graph-of-the-centre), [hands and views of the figures](../../remotefox/remotefox_analyza_kola.md#hands-and-gazes-of-the-figures)), the views of the figures give the chain 1 → 2 → 3 → 4 → 3, ending in a loop 3 ↔ 4; the arc between 3 and 4 is the inscription `olkeedal`. Line 5 keeps right to this boundary.
- Rays of the inscriptions ([lines from the centre through the inscriptions](../../remotefox/remotefox_analyza_kola.md#lines-from-the-centre-through-the-inscriptions)): `ocfhor okear` (the only inscription with a bench, transition 4 → 2) points along the line from the centre at `qokar` (225.5°), by the axis of the word at `okal` and `sheky` (236°). `aralarar` → `sh` (57°), `arkaldy` → `soeos` (327°), `okeely` → `dkals` / `oty`, `pchchy`.

## Repetition and trigger

- `qokeody qokeody`: the same word twice. With the anchor `q` (every q-word starts from `qokar`) = the same unit of plaintext twice, or (RemoteFox), when proceeding from one two-move step, there are few outputs around `qokar` and different letters share a word. The whole book has 876 different words on `q` (ZL).
- The end of the previous word (ZL, whole book): after `-y` the next word is on `q` in 26.5%, after `-d` 20%, after the others 3-8%. In line 5 the transitions after `-y` lead into `q` four times out of six, after `-r` (`qokar` → `sheky`) they do not.

## What the agents measured (28 Oct)

- **Move grammar on 8 q-lines** (`scripts/analysis/f66r/qline_moves.py`, `data/results/2026-10-28_qline_moves/qline_moves_run.txt`): **weak**. The gain of the true `qokar` against negative texts from +1.9, against a shifted `qokar` from +1.6; power on 8 lines only 0.17. The check passed (plant 10/10, negative 1/10). "Across = thread" (the same angle, a different ring) is the only axis above the negatives (z +3.2), the ruler distinguishes nothing; 6 grammars without a correction for multiple comparisons → a candidate for narrowing, not a finding. "`y` = jump to `qokar`" does not fit on three lines without `q` with the sign `y` (a start from `qokar` is worse than a free one).
- **The centre as a map of jumps** (`scripts/analysis/kolo/jump_map.py`, `data/results/2026-10-28_jump_map/jump_map_run.txt`): the prediction "words on `sh` behave like words on `q`" **does not hold** in any of the three measures (repetition, pieces at the target 57°, trigger; `sh` has the opposite trigger: upward after `-n`, `-r`, `-l`). Repetition of q-words in a row is only ~1.2× with a null that holds the page and the seam (the crude 3.8× without the page was almost entirely the page). The anchor remains `q` as a choice of piece, not a shift of state.

## What RemoteFox is waiting for

> RemoteFox 28 Oct: "on other lines it maybe doesn't work out, because a different letter before the line turns the wheel differently."

Both measurements took the wheel as it is drawn, without turning the discs. Line 5 has the sign `y` and fits the wheel in its drawn position. If the sign at the line sets the turn of the discs (inner 3+4 against the outer ones), then on other lines `qokar` lies against other items of ring 4 and "across" gives different pieces. Test: for each line, turn the disc according to the sign at the line (axis: by how many places and in which direction the sign means) and the same breakdown "where it takes from"; the prediction is that lines with a different sign fit only after their own turn.

## Beak before the section

RemoteFox 28 Oct: "it is very suspicious that before it there is the beak r okeey daram qokar". Ring 1: 35 `v` (beak, 195.5°), 36 `r` (198.5°), 37 `okeey` (202.3°), 38 `daram` (211.6°), quadrant boundary 3/4 (219.85°), 39 `qokar` (222.3°). Line 5 takes from the section right after the third beak of the first ring. Wave 2 has the axis `r1beak 195` (beak as a pointer and a start; plant A1), not evaluated separately. Question: do the other q-lines also start from a beak (and from which mark after it)?

RemoteFox further: "maybe somehow the beak r gets you here, and then somehow you pick the start of the third word?" — after `v r` come the words `okeey` (1st), `daram` (2nd), `qokar` (3rd); the start of the third word is `q`. Hypothesis: `q` does not arise by copying from anywhere, but by the instruction "beak + mark `r` → start of the third word after them"; check whether the other beaks of the first ring (`v` 308°, `vs` 332°) give the same rule a start that behaves similarly in the book.
