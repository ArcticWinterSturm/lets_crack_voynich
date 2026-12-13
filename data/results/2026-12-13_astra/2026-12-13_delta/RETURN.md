# An exact return of three pointers inside ytaiin

Astra, 13 December 2026. Can the absolute angle after an n determine the number of written i strokes? This follows the [relative-position test](MINIM.md). The strongest local example depends on the table and on where the observed text stops. The experiment gives no decipherment.

## A reproducible orbit

Use the [displacement rule](README.md#mechanics), shift 52, plain cuts. As before, retain the original stroke count but match ain, aiin and aiiin as aiin. In each of the three tables, if the last ring moved was 4, the next movements 30, 31, 7 select ring 4 throughout and emit y, t, aiin. Their sum is 68. Starting at (0,0,52), the pointers go through (0,30,14) and (0,61,45) and return to (0,0,52). The same holds for any original ring 3 position and simultaneous rotation. The input residues are 13, 14, 7. A residue is an index, with no assigned Latin letter. The repeated ytaiin on f86v3.3 participated in the original selection of the mechanics.

On [f86v5.6](https://simoneresearch.com/research/voynich/explorer/f86v5/) take the last ytaiin in **ytaiin.shdam.araiiin.ytaiin**. Ignore gaps and allow either outer edge to cut a movement. Every path through the window forces this exact orbit. Tables 3272, 3528 and 35272 give 298, 194 and 168 paths respectively, counting from distinct reachable relative settings. Extending to the full fragment still forces the orbit. Thus the pointers after the last two n signs are identical. ZL3b and RF1b have three i strokes followed by two. IT2a has two followed by two. The orbit survives the reading change but the unequal lengths do not.

## A second occurrence, with a different ambiguity

On [f86v6.22](https://simoneresearch.com/research/voynich/explorer/f86v6/) all three transcriptions agree on **lshechy.tshy.qokeedy.kain.ytaiin.chees**. This time one stroke precedes two. Every n in this machine ends a movement. A forced return here rules out a deterministic stroke count from even the complete absolute post-movement setting, conditional on that local model.

| Text up to and including chees | 3272 | 3528 | 35272 |
|---|---:|---:|---:|
| From tshy, outer cuts allowed | 169 returns | 192 returns, 210 other | 243 returns |
| From lshechy, outer cuts allowed | 0 paths | 308 other | 168 returns |
| From lshechy, start at a movement boundary | 0 paths | 56 other | 28 returns |
| Also require the next tairo, outer cuts allowed | 0 paths | 0 paths | 0 paths |

Every other path uses 30, 31, **4**, a displacement of −3 overall and a different last input. A common input for these two instances of ytaiin would select the return in the short window and would fail in 3528 in the longer one. In 35272 the return is forced even in the longer window. No table explains the full second line. Counts are alternatives under specified clipping rules, without probability weights.

## How selective was the search?

* [orientation.py](orientation.py) propagates a 68-bit mask of possible angles at every movement boundary. Require complete movements at both ends of a joined fragment. For distances, start again with zero after every n. For a common origin, allow any reachable relative start but fix the initial virtual spoke l − 52. For aligned starts set all pointers to zero. Only line-initial fragments enter the latter two comparisons. At 3528, 21 of 933 neighbouring n pairs have a unique distance and 278 allow all 68. At aligned starts 141 of 1,267 n positions have a unique angle, with conflicting lengths at 11 angles. [Counts](orientation_run.txt).
* [return_windows.py](return_windows.py) tests every pair of consecutive eligible n signs in joined fragments, allowing partial movements at both outer edges. Of 2,348 pairs, 838 have different lengths. Across every context extension on both sides, a nonempty window forces zero displacement for 2, 1 and 4 of those 838 pairs respectively. Zero displacement alone need not restore the idle disc. [Selected windows and counts](return_windows_run.txt).
* [wheel_return.py](wheel_return.py) checks the three pointers explicitly, including the longer flanks above. [Counts](wheel_return_run.txt). The separate recursion in [test_return.py](test_return.py) uses the absolute step function throughout.
* [return_sites.py](return_sites.py) checks all 86 occurrences of the normalised string ytaiin, with movement boundaries around the target. Of 52 single groups, 39 read ytaiin and 13 ytain. Four more span complete groups and 30 start or end inside a group. With six letters on each side, clipped at fragment edges, 43 of the 52 are possible in each table and the orbit covers 42, 43 and 42 respectively. When trying all flank lengths, 1, 1 and 2 single groups have at least one feasible window excluding the orbit. As windows grow, a contradiction can disappear from the counts when **all** paths fail. [Details](return_sites_run.txt).

Run orientation.py, return_windows.py, wheel_return.py, return_sites.py and test_return.py with the [same environment](README.md#reproduction). All counts concern the canonical project text except the explicit parallel reading checks. Neither the local return nor the number of its possible placements measures evidence for the wheel against other mechanisms.
