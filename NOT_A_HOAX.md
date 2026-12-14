# Why the Voynich Manuscript Isn't Random Medieval Gibberish

Whenever someone meets the Voynich manuscript for the first time, the most reasonable skeptical question comes up within five minutes:

> *"Couldn't a 15th-century trickster—or a workshop trying to impress a wealthy buyer—just sit down and invent 240 pages of exotic-looking gibberish?"*

On the surface, it sounds plausible. People make up fake scripts and nonsense words all the time. And if you try to read Voynichese directly *as a plain language*, it really does behave like nonsense—nobody has ever extracted a single verified sentence of cleartext from its roughly 35,000–38,000 words (depending on how uncertain spaces are split).

The catch appears the moment you stop squinting at individual words and start **measuring what 35,000 words do together**.

Improvised human gibberish and pure randomness leave unmistakable statistical fingerprints. Voynichese breaks both of them—simultaneously, across five different scribes, for 240 parchment pages—while obeying hidden positional and cross-word constraints that a human cannot hold in working memory even *with* paper, let alone write fluently with almost zero cross-outs.

Here is why "someone just winged random nonsense" collapses when you check the numbers, and why **"rule-bound nonsense" is actually the exact fingerprint of a 15th-century mechanical cipher**.

---

## 1. Try mashing a keyboard (or inventing gibberish out loud)

Suppose you try to invent fake text right now by typing fast or making up syllables out of your head:

```text
aspokdap apokd apods oinasd ad nsapokdas pokaspokd aplasd posad pokasdpok aokmfaspokdas poads pokasdpo
```

Look closely at what happens automatically within a single line:

1. **Your brain falls into motor and sound loops.** Notice how `aspokd`, `pokasd`, and `apokd` keep echoing right next to each other. Neighboring chunks strongly predict each other because your fingers and working memory recycle whatever you just produced two seconds ago.
2. **Or you over-correct and invent too many one-off strings.** When people consciously try *not* to repeat themselves, they swing straight to the opposite extreme and coin far too many unique words.

You do not have to take our word for this—it has been tested directly on real people. In a controlled experiment by Claire Bowern and Lindie Gaskell (2022), **36 human participants** were asked to invent convincing gibberish texts. When we measure how many unique words appear inside sliding 150-word windows (C9) and compare those 36 human experiments against **481 real historical books** in 83 languages:

- **Humans inventing gibberish** scatter wildly all over the map: **47% to 98%** unique words per 150-word window (median **81%**). Either they loop, or they invent an avalanche of new words.
- **481 real languages** stay inside a tight band: **57% to 82%** (median **67%**).
- **The Voynich manuscript** sits dead inside the natural-language band across all three major scribes: **57% to 72%**. Its top ten most common words also cover **20–23%** of the text (C4)—right alongside period Italian (**20%**), Castilian (**24%**), and Latin (**16%**).

![Vocabulary discipline and scribal fluency: 36 human gibberish experiments vs. 481 books and 5 Voynich scribes](images/teorie/not_a_hoax_gibberish.png)

Now add the physical execution on the parchment:

- Paleographer Lisa Fagin Davis identified **five distinct scribes** (Hands 1 through 5) collaborating across the codex ([The Scribes](PISARI.md)).
- Across **5,225 manuscript lines**, a page-by-page audit found **only 3 certain scribal corrections** (P35)—such as a tiny sign inserted above line `f81v.13`—and fewer than twenty uncertain smudges or touch-ups in the entire book.

Five different people did not sit in a 1420s room "winging" meaningless syllables at clean calligraphic speed while secretly hitting natural-language vocabulary curves and zero cross-outs. Whatever they were doing, they were executing a **strict, external procedure**.

---

## 2. Inside every word: a rigid three-slot combination lock

If you pick apart a real European word—say Latin, Italian, German, or Czech—the same letters can roam fairly freely across the beginning, middle, and end (`t-r-a`, `a-r-t`, `r-a-t`). If you mash a keyboard, letters roam too.

A Voynich word does **not** work like spelling. It snaps together like a **three-wheel combination lock** (`[Prefix] + [Core] + [Ending]`), where almost every character is bolted to a single slot (A1, A3, A7, A12):

![Anatomy of a Voynich word: three rigid positional slots shared across all five scribes](images/teorie/not_a_hoax_word_lock.png)

Look at how unforgiving those internal rules are across tens of thousands of words:

- **`q` is locked to the very first letter:** Out of **5,434** words containing `q`, **99.4%** place `q` at position 1 (almost always as `qo-`). Seeing `q` anywhere in the middle or end of a word happens **0.6%** of the time (A1).
- **`n` and `m` are locked to the very end:** `n` ends its word **98.8%** of the time; `m` ends its word **96.2%** of the time (A1). Even weirder: words ending in `-am` appear **27× more often at the end of a manuscript line** than inside a line (A30).
- **At most one tall "gallows" sign per word:** **98.5%** of all words contain zero or one gallows letter (`k`, `t`, `p`, `f`), or a single "benched gallows" ligature (`ckh`, `cth`, `cph`, `cfh`) sitting inside the core slot (A7).
- **Hard neighbor bans inside the slots:** After `k`, the letter `e` follows **39%** of the time; after `p`—another gallows in the very same slot—`e` follows **~0%** of the time (A12). Runs of `i`-strokes (`i`, `ii`, `iii`, as in `daiin` or `qokaiin`) have rigorously policed lengths and close **95.4%** of the time in `n` or `r` (I225).
- **Measurably stiffer than natural language:** Overall positional rigidity—how tightly characters are pinned to fixed slots—scores **0.80** in Voynichese, well above ordinary European prose (**0.58–0.71**, A3).

Every single one of the five scribes obeys this exact same slot lock. When you lay the actual parchment signs onto those slots, the word grammar looks like a **one-way four-station railway** with hard mechanical interlocks—certain signs sit in the exact same station yet obey opposite neighbor laws (`k + e` at **39%** vs. `p + e` at **~0%**, A12; plain `ch`/`sh` refusing `qo-` **99–100%** of the time, D3; `i`-strokes locked inside `-ain / -aiin / -air`, I225; full breakdown in [Grammar synthesis](docs/gramatika/SYNTEZA.md)):

![Visual Grammar Map: four-station word railway and forbidden neighbor moves with real parchment signs](images/teorie/not_a_hoax_grammar_rails.png)

---

## 3. The Seam Paradox: why human brains fail here

If strict word-building templates were the *only* strange thing in the manuscript, a dedicated sceptic could still say: *"Fine—maybe the author drew a little cardboard word-building chart (`pick column 1, column 2, column 3`) to crank out fake words."*

That is the classic "Cardan grille / syllable table" hoax theory. And it dies immediately on the sharpest statistical paradox in the entire book—what happens **between neighboring words**:

![The Seam Paradox: zero word-to-word prediction paired with a strong character seam that shuts off on every newline](images/teorie/not_a_hoax_seam_paradox.png)

Here are the two measurements standing side by side:

1. **Whole Word 1 does NOT predict Whole Word 2 (dead zero).**  
   In every real language—and in every human improvisation test—knowing one word gives you huge information about what word can come next (*"New" → "York"*, noun → verb, article → noun; median **0.250 bits** across 503 historical books). In the Voynich manuscript, word-to-word mutual information is **0.002 to 0.005 bits** (F1, C14)—statistically flat zero, lower than **every single one of 83 tested languages**. Even if you look across a window of **±20 words**, neighboring words refuse to predict one another.
2. **Yet the *last character* of Word 1 strongly reshapes the *first characters* of Word 2 (`~0.25 bits`).**  
   Right across the space between two uncorrelated words sits a razor-sharp **character seam** (D1, D2). In fact, knowing *only the final letter* of Word 1 tells you **1.5–1.6× more** about the opening letter of Word 2 than knowing the entire previous word as a unit (D5)!
   - Take any word built around the core `k` (like `-keedy`). What prefix goes in front of `k`?
   - If the previous word ended in **`-y`** (e.g. `shedy`), the next `k`-word takes **`qo-`** (`qokeedy`) **68%** of the time.
   - If the previous word ended in **`-n`** (e.g. `daiin`), the next `k`-word takes **`o-`** (`okeedy`) **66%** of the time.
   - If the previous word ended in **`-o`** (e.g. `cheo`), the next `k`-word takes **no prefix at all** (`keedy`) **56%** of the time (D2, I171).
3. **And at the end of every physical line, that seam drops to zero.**  
   Inside a line, the cross-word character seam carries **242–259 millibits**. Across a line break—from the last word of line 1 to the first word of line 2—it collapses to **1–2 millibits** (E1). When you wrap normal Italian or Latin prose into lines, the link between consecutive words keeps right on going across the line break (**67 mbit → 44 mbit**). In Voynichese, **every newline resets the state**.

You can literally watch the four-station word grammar and the cross-word seam chaining together on a real strip of 15th-century parchment (`f76v`, line 8). Notice how `qokeedy` and `okeedy` on the very same line are **not** two different grammatical inflections—they are the **exact same `[k + eedy]` core** wearing whichever front bumper (`qo-`, `o-`, or `Ø`) the previous word's final character forced onto it (and when a `k`-word stands alone as a drawing label with no previous word at all, it defaults to `ok-` **92%** of the time, D9):

![X-Ray of real manuscript line f76v.8: six consecutive parchment words decomposed into slot bricks and live seam arrows](images/teorie/not_a_hoax_line_xray.png)

Stop and try to imagine doing those three things in your head—or with a static syllable chart—for 35,000 words:

- Every time you start a word, you must bend its opening prefix (`qo-`, `o-`, `d-`, `Ø`) to match the exact ending letter of the word before it.
- **At the very same time**, you must make sure the resulting whole words have **zero correlation** with the previous word—or with any word within **±20 positions** (no favorite pairs, no rhythmic loops, no accidental phrases).
- And on every newline, you must cleanly cut the carry-over.

For a human improvising on paper, that combination is practically impossible.  
**For a rotating mechanical disc, you get it completely for free.**

Think of two concentric rings of letters. If reading out the second half of Word 1 leaves the wheel pointing at a particular sector, and you advance the ring in one direction to read out the opening prefix of Word 2, the ending of Word 1 *automatically* governs the prefix of Word 2—and never runs backward (A35)—while the *meaning* of Word 2 comes from the next fresh piece of plaintext you feed in! And when you reach the right margin of the parchment and start a new line, you reset the pointer.

---

## 4. Two more mechanical tracks: line drift and page drift

If a rotating aid is advancing along each line and resetting at the margin, it should leave another trace: **the mix of characters itself should drift smoothly from the left margin of a line to the right margin, and snap back on the next line.**

We checked. It does—across all three major scribes (I95, I96):

![Left-to-right drift along every line and page-level dial drift, compared against natural language and modern vs. 15th-century ciphers](images/teorie/not_a_hoax_drift_and_cipher.png)

- **Along every single line (left → right):** Words containing the `a`-family (`aiin`, `ar`, `al`) climb steadily from **33%** near the start of a line to **52%** near the end of the line (I95). At the exact same time, the ratio of `t`-gallows to `k`-gallows climbs from **27% to 38%** (I96). Hit the newline, and both curves **snap straight back to 33% and 27%**!
- **Why does that specific order matter?** When we tested abstract mechanical models purely to see *what device geometry reproduces Voynich statistics*—before looking at any diagram in the manuscript—models with **rotating discs of 17 columns** came closest. When we then checked the manuscript itself for 17-element scales, folio **`f57v`** jumped out: a four-ring circular diagram whose outer ring repeats the **exact same sequence of 17 signs four times in a row** ([Folio f57v as a Cipher Machine](remotefox/remotefox_f57v_cipher_machine.md)). And on that `f57v` ring, `o` sits on the left, `a` sits in the middle, and `t` sits after `k`—**the exact order in which every manuscript line drifts from left to right**.
- **Across pages (a slow second dial):** Even when two pages use the *exact same word skeletons*, the number of `e`-strokes (`ch` vs `che` vs `chee`, **10–11σ**, I219) and the number of `i`-strokes inside `aiin` (**32–49σ**, I220) shift systematically from page to page. Adjacent pages correlate strongly (`r = +0.38` to `+0.40`), while pages 16 leaves apart no longer correlate at all (I202, I213)—behaving just like a secondary setting dial nudged by a click or two from folio to folio.

---

## 5. "Wait—as a language it's super-complicated nonsense!" Yes: that is what ciphertext *is*

At this point, people often look at all those fussy rules—*what letter may follow what, what may never follow, where benched gallows sit, how many `i` strokes go into `aiin`, which prefix follows `-y`, zero word prediction out to ±20 words*—and say:

> *"See?! Looked at as a language, that is completely insane, rule-obsessed nonsense! No real human language works like that!"*

**And they are 100% right.** Looked at *as an unencrypted language*, Voynichese is complete nonsense—very specifically, super-complicated, rule-following nonsense.

Which is also, **by definition, the property of every nontrivial cipher ever built**.

When you encrypt a message, the output is called **ciphertext**. Its entire purpose is to smear and scatter the original message so that, if an outsider tries to read it as a language, sentence flow disappears and neighboring words stop predicting each other.

Compare the three regimes side by side:

| What you are looking at | Rigid local rules? | Do words predict neighboring words? | What an outsider sees |
| :--- | :--- | :--- | :--- |
| **Plain natural language** | Moderate (normal spelling & grammar) | **Yes — strongly** (`~0.25 bits`) | Readable sentences and phrases |
| **Improvised human hoax** | Loose, inconsistent, drifts by author | **Yes — motor loops** or wild scatter | Repetitive riffs, cross-outs, broken invariants |
| **Modern cipher (AES / One-Time Pad)** | **None visible** (flat white noise) | **Zero** (`0.000 bits`) | Pure featureless randomness — **impossible to reverse-engineer from ciphertext alone** |
| **15th-century mechanical cipher (Voynich)** | **Extreme** (slot lock, directional seam, line reset, page drift) | **Zero** (`0.002–0.005 bits`, flat to `±20` words) | **"Rule-bound nonsense"** — kills sentence order, but leaks the geometry of the device |

Look at the bottom two rows. By **modern** cryptographic standards, the Voynich system is *not* a perfect cipher—precisely because a modern cipher hides all internal structure. In cryptography, leaking any structure into your ciphertext (positional locks, directional wheel seams, line-break resets) is a **weakness**.

By **1420s** standards, however, flattening word-to-word predictability down to `0.003 bits` across 35,000 handwritten words—at a time when European court ciphers were still mostly simple letter substitutions (`A → Δ`) augmented with homophones and a few dummy symbols—is astonishingly strong. It defeated every reader for six centuries.

And for anyone trying to solve it today, **that leaked mechanical structure is the one thing that makes reverse-engineering possible**. You cannot reverse-engineer white noise. You *can* reverse-engineer a physical mechanism that leaves 17-column tracks, unidirectional seams, line-break resets, and page-by-page dial shifts across 5,225 lines of parchment.

---

## Summary: what we know, and what we don't

- **Have we read the plaintext yet?** No—zero verified words of cleartext so far. Every candidate mechanism we build must first encrypt and losslessly decrypt known period texts in a forward-and-reverse check, and then pass blind statistical controls on Voynichese before anything counts ([Introduction](UVOD.md), [Distributed system](docs/distributed/system.md)).
- **Could it be casual freehand gibberish?** No. The measurements rule out unaided human improvisation completely, and static syllable-table hoaxes fail simultaneously on the cross-word seam, the newline reset, the left-to-right line drift, and the page-level dial drift.
- **Where to dig deeper next:**
  - **[Folio f57v as a Cipher Machine (Illustrated)](remotefox/remotefox_f57v_cipher_machine.md)** — scans of the 17-column wheel on `f57v`, step-by-step diagrams of how a word peels off into envelope + core, and the margin key on `f66r`.
  - **[What Is Odd About the Manuscript](DIVNE.md)** and **[Properties on One Page](VLASTNOSTI.md)** — the broader paradoxes of the codex, written without heavy jargon.
  - **[Grammar Synthesis (`SYNTEZA.md`)](docs/gramatika/SYNTEZA.md)** — why subtracting positional and seam rules leaves morphology without syntax.
  - **[Facts (`FAKTA.md`)](docs/FAKTA.md)** — every measurement cited above (`C4`, `C9`, `F1`, `C14`, `A1`, `A3`, `A7`, `A12`, `A30`, `A35`, `D1`, `D2`, `D3`, `D5`, `D9`, `E1`, `P35`, `I95`, `I96`, `I171`, `I202`, `I213`, `I219`, `I220`, `I225`) with exact corpus controls and scripts.
