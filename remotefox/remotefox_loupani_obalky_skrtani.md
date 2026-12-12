# Peeling the envelope: ways and crossing out

State as of the evening of 10 Nov 2026. Continues [Peeling the envelope](loupani_obalky.md). Words and items in the wheel alphabet, f66r in his reading from paper. His words are in boxes verbatim with the time (chat of the wheel agent, 10 Nov 2026); everything else is a summary and reading of the wheel agent (Fable 5.2), which he did not confirm. None of it is a verdict against a null: it is a reading of what the wheel allows.

![The wheel on f57v, scan with Latin letters above every word](../images/teorie/f57v_kolo_sken_s_prepisem.jpg)

## What it is about

> !! (RemoteFox, ~18:40) "of course if you turn all discs however you want for every word, something will always come out right. my idea is something in the style of after every word i turn this disc by a letter and this one by two, or something (a clear pattern that repeats for the whole line), not after every word i turn all discs randomly."

> !! (RemoteFox, ~18:50) "those patterns can probably be more complicated, especially if some autokey is used, like i set the disc to the last letter of the previous word, or something. but there is no point testing completely free ones; i am not so much after testing all possible patterns, ideally i would want some constraint solver or ideas how to eliminate possibilities until you are left only with those that are visibly used in the text."

From this a procedure that does not need to know in advance how the wheel turns between words:

1. **Every word gets all the ways** in which the wheel writes it: from one to three pieces of rings, all cut at one position of the wheel.
2. **A word with a single way is an anchor**: it says where the wheel stood at that moment.
3. **Between neighbours it is crossed out.** Between two words at most one disc may turn, the others stand. A way that cannot be reached from the neighbours like this drops out.
4. **What remains is a trace of the setting**, word by word. Only on that does it make sense to look for a fixed step, an autokey or a plaintext.

## What wheel

- **Three parts:** rings 1 and 2 are the base and stand, ring 3 is one disc, ring 4 the other (`12|3|4`).

> !! (RemoteFox, ~16:41) "with two discs you can hardly do it probably, the illustration at the bottom of 66 suggests that there are 3 discs; one static, and two on it. it is just a theory, so it is ok to count with two, but theoretically there can be 4 right"

> !! (RemoteFox, ~18:30) "yeah, they are definitely not set to an angle, but to a sign."

- **Cut:** a mark of one disc lies on a sign of an item of another disc and divides it into a piece before the mark and a piece after it; the sign under the mark is left out. One takes the piece before, the piece after, or the whole item.
- **A thread is not needed.**

> !! (RemoteFox, ~16:27) "well, this is a theory. maybe there is no thread. i dont know; just for order, i dont know the solution. … maybe as you rotate you have a beak on something and you cut off some part according to where the beak is? idk"

> !! (RemoteFox, ~16:30) "listen and i say again that it does not have to be a beak. maybe it is the letter that we denote as "x", or 169v; the question is not whether a beak sits there, but whether something sits there."

- **Which mark cuts does not decide on three discs.** When two parts of a word are cut by marks between different pairs of discs, a shift of a mark along its disc only turns the whole picture: the same is written, only the setting is named differently. That is why "something sits there" cannot be tested like this and why it is not said here which mark it is. Only the **wiring** is chosen: which disc carries the mark that cuts which ring (sixteen possibilities; the numbers below are for the wiring 1,2,2,0, that is ring 1 is cut by the mark of ring 3, rings 2 and 3 by the mark of ring 4, ring 4 by the mark of the base).

## L. 5 on f66r is a fixed point

`qokeeody qokeody qokeody qokar sheky qokeeody okedy kodary`

| word | ways | after crossing out | what remained |
|---|---|---|---|
| `qokeeody` | 1 | 1 | `qok` from `qokar` (ring 1, mark on `a`) + `eeody` from `oteeody` (ring 4, mark on `t`) |
| `qokeody` | 1 | 1 | `qok` from `qokar` (mark on `a`) + `eody` from `oteeody` (mark on the first `e`) |
| `qokeody` | 1 | 1 | the same |
| `qokar` | 22 | 7 | between them `qok` from `qokar` + `ar` from `teodar` (ring 4, mark on `d`) |
| `sheky` | 23 | 1 | the whole item `sheky` of ring 4 |
| `qokeeody` | 1 | 1 | as the first word |
| `okedy` | 23 | 16 | the row breaks before it |
| `kodary` | 7 | 7 | |

- `qokeeody` and `qokeody` have a single way on the whole wheel. Nobody chose it, there is no other.
- From them the crossing out determines `sheky`: of 23 ways the one remains where the whole item `sheky` is taken. It stands on ring 4 between `teodar` and `oteeody`.
- The mark on ring 1 does not move for the five determined words (`qokar` in the middle has seven ways, one of them lets it stand; it stands on `a` in `qokar`; on the same ray is `d` of the fourth quadrant of the row). Under the second mark ring 4 goes along the neighbouring items `oteeody`, `teodar`, `sheky`.
- The signs under the second mark go along the words `t`, `e`, `e`, `d`, (`sheky` whole), `t`. It is not a fixed step.

> !! (RemoteFox, ~18:50) "l 5 will not be a coincidence, it is specific behaviour … on the contrary you want to find a setting of rotations such that it also works out for other lines."

> !! (RemoteFox, ~18:50) "careful that there is a difference between peeling the last layer of the skin (where it is written on the wheel and how) and the whole run. that wheel has to be used somehow for encryption; what you describe corresponds a bit to the idea that you set a beak, say on wheel 3, to the sign of wheel 2 that you want to encrypt, or something. i.e. maybe you detect that the cleartext crawls into it, which causes rotations of the wheel and then the ciphertext crawls out of it with these jumps? just a theory."

## Whole pages

Wiring 1,2,2,0, a word of at most three pieces, a bench as an instruction (below).

| page | words and sections | without a way | the row breaks inside lines | with a single way, before → after crossing out | longest row without a break |
|---|---|---|---|---|---|
| f66r | 287 | 65 | at 128 of 255 places | 26 → 58 | 7 |
| f80r | 473 | 63 | at 173 of 430 places | 32 → 80 | 11 |
| f85r1 | 355 | 70 | at 146 of 320 places | 36 → 64 | 11 |
| f85r2 | 112 | 23 | at 39 of 90 places | 8 → 13 | 6 |

(f66r in the table was still run with words with a bench as unwritable.)

- Crossing out removes roughly half of the ways (f66r: 4,324 to 1,991).
- L. 5 of f66r is special in that three words there have a single way by themselves. It is not the longest determined section: three words in a row, then `qokar` with seven ways, then two more. Five determined words in a row are on f66r l. 11 (`qopchy qoty chedaiir chees kardy`) and f85r1 l. 23 (`yteody ypar ches aiin chol`), four on f80r l. 35 (`shedy qol shedy qokain`); there, however, they are determined only by neighbours.
- A quarter to a fifth of the words are written by no way and the row breaks at 40 to 50 % of places. So the shape "up to three pieces at one position, one disc between words" does not write the page.
- The same places of the wheel return on all pages: `qokar` of ring 1 gives `q`, `qo`, `qok`, `qoka` depending on whether the mark stands on `o`, `k`, `a` or `r`; `she` goes from `shes` of ring 3, `dy` from `dshdy` of ring 1, `ch` and `che` from `chety` and `chedaiin` of ring 3.

## Bench as an instruction

> !! (RemoteFox, ~20:40) "we have several theories about the bench; maybe it is a marking of a jump to another quadrant in ring 2, maybe it is a jump to another ring, maybe it is a setting of the rings somewhere else, idk"

A bench with a gallows (`ckh`, `cth`, `cph`, `cfh`) is not on the wheel. The reading therefore does not take it as a piece but as an instruction: the word is written from the section before the bench and from the section after it (`chckhy` = `ch` · bench · `y`) and the wheel is set anew at the bench.

On four pages (f66r, f58r, f49v, f85r1) there are 53 benches: `cth` 18, `ckh` 13, `cph` 10, `cfh` 3.

| before the bench | how many times | where the wheel has it from |
|---|---|---|
| `ch` | 16 | single way: ring 3, mark on `e` right after `ch` (`chety`, where that `e` is followed by `t`; the same letters are given by `chedaiin`) |
| `sh` | 7 | more ways |
| `qo` | 6 | single way: `qokar` of ring 1, mark on `k` |
| end of the previous word or start of a line | 11 | |

- After the bench stands `y` (18×), then `dy`, `ey`, `edy`. These are endings with lots of ways, so the position of the wheel after the bench is not determined and his three theories cannot be distinguished from these pages.
- A bench comes after a stem that goes on the wheel from only one place, and at the mark there stands a gallows (for `qokar` under it, for `chety` right after it).
- Two words with a bench are exactly items of the wheel when the bench is read as `e` + gallows: `ch cth y` = `chety` (three times) and `sh ckh y` = `sheky` (once). `sh cth y` (three times) does not come out so.

## The margin of f66r describes a place on the wheel

Measured in the drawn position of the wheel:

| word from the margin | where it is on ring 1 | sign of the row under it | signs of its block |
|---|---|---|---|
| `saiin` | the last item before the zero beak | 172 of the fourth quadrant (2.4 of 2.7°) | 195 (= 172), `l` |
| `saly` | the first item after the zero beak | `l` and `d` of the first quadrant | `d`, `sh` |

- For both words that are whole on the wheel, the block has a sign of the row that lies under the word. The `l` from the block of `saiin` is the sign under the neighbouring `saly`.
- `qokal` does not come out like this: `okal` lies above `v x k`, the block has `r t`.
- `rary`, `dary`, `fary` can be read from one sector of rings 3 and 4 (roughly 50 to 100°): on the three `dkedar yf aros s y`, under it on the four `l r 171' ar o s y`. Between `ar` and `y`, however, stand `o s`. Chosen after looking.

> !! (RemoteFox, ~20:00) "the second text maybe has the point that the word there can be composed of two things, like fary f+ary"

> !! (RemoteFox, ~20:05) "i dont know how you would set that disc according to words, but it would be worth trying"

A test (the word says what is on the disc; the sign says where in the row; setting means putting them above each other) on `dary`, `fary`, `rary` showed nothing. It measured, however, with two-piece programs that write at most two to three words out of a line, so no "no" follows from it.

The column test of 9 Nov (L28) assigned the signs of the column to lines by height on the scan, not according to his paper transcription: five lines (f66r.75 to 79) have a different sign and two `o` from empty lines are stuck to neighbours.

## What failed before (the same day)

Two rigid shapes, both against a wheel with shuffled marks or items, both "no":

- **Two fixed marks, one rotating disc** ([result](../data/results/2026-11-10_knife_sieve/README.md)): the best pair of special signs writes 90 to 114 words of 1,135, the best pair of marks at random angles 77 to 116.
- **Three discs, two set once per line, the third carries the words** ([result](../data/results/2026-11-10_knife_hold/README.md)): the best program holds on one setting of a line 236 to 241 words of 1,135, a wheel with shuffled items 231 to 260.

## What this does not say

- There is no null here. That `qokar` and `shes` return may be just because `qok-` and `she-` are the most frequent starts of words and the wheel has each in one place.
- The counts depend on the rule for the sign under the mark (leave out), on the highest count of pieces (three) and on shorter composition not having precedence.
- "One disc between words" is a choice. A stricter form (the disc does not move for the whole line) and a looser one can be run with the same tool.
- How many settings a word carries is not known.

> !! (RemoteFox, ~19:45) "one sign seems terribly few to me, that would be the whole voynich really a few pages of text. i would rather expect 2-4"

## What next

- Words without a way one by one: what they lack for the nearest way (a glued-on sign like `y` in `ykeeody`, an inserted piece as in `qotedy`, a swapped one as in `kodary`) and whether the missing thing repeats.
- The position of the wheel after a bench: without it his three theories cannot be distinguished.
- His idea to try on a determined trace:

> !! (RemoteFox, ~19:00) "what if you simply set something (i will say beak, but maybe it is not a beak, i think it is, because it does not occur in the text, only on the wheel, i mean the letter "v") to the letter you want to encrypt. like you set a beak on 3 to "o" in 2. then some other beaks and rotations of other discs tell you what to cut off from which word, you just copy it from those rings and so on."

## Added 11 Nov: words without a way and `q`

- On six pages (f66r, f80r, f85r1, f85r2, f58r, f49v) 338 words and sections have no way. Exactly one edit helps 57 of them: leaving out `ch` inside a word 17×, the first `q` 9× (`qotchdy` three times on three pages), the first `ch` 5×.
- I tried one relaxation: `q` or `ch` at the start of a word may have its own position of the wheel and one disc may turn relative to the rest of the word. It writes 86 of 143 such words, but it determines nothing: after `q` disc 1 must always move and jumps elsewhere every time (`okal`, `oty`, `otey`, `opaiin`, `dydas`, `dal`, `saiin`).
- The rest after `q` is almost always an ordinary word of ring 1 starting with `o`. A hypothesis to try (wheel agent): `q` is not a piece copied from `qokar`, but an instruction like a bench.

- **Null (on a prompt from the second thread):** when the words of every page are dealt anew over its places, there are as many determined words (text 280, dealt pages 253 to 301). So the determined sections are not carried by the order of words. The text has somewhat fewer breaks (624 against 653 to 700), which corresponds to neighbouring words being similar more often than random ones.

> !! (RemoteFox, 11 Nov ~06:20) "listen careful also that q66 is a very special page that probably changes the setting after every line - it is good for quick detection, but can be bad the other way because it maybe does not mix the settings much"

- **Close neighbours:** 73 neighbouring pairs of words that differ little (`qokeeody`→`qokeody`), against 20 dealings. By one piece of the wheel differ 32 pairs of the text, in the dealings 28.2 (18 to 38). A swap `k`↔`t` does not fall on one ring. Nothing above the null; there are few pairs.

## Added 11 Nov: `q` as an instruction to a fixed place

- The tried shape: `q` is not a piece of the word but an instruction. It places a mark of one ring on one sign of the wheel and the rest of the word is written at that setting. As the target I tried every sign of the wheel (386).
- **No for this shape.** On f66r, f58r, f49v and f85r1 `q` starts 127 words. The best target writes 78 remainders; the best target of equally long ordinary words with the same first sign 78.7 (68 to 86). Without f66r 47 against 50.4. For `ch` the same (143 against 144.3).
- **A target at `qokar`** writes at most 51 remainders of 127, by sign and wiring 18 to 51. A jump to `qokar`, after which the rest of the word is written from the same setting, the text does not write.
- This says nothing about a target that changes word by word (the last sign of the previous word, a sign of the plaintext). That is another thing to try.
- In detail: [`q` as an instruction](../data/results/2026-11-11_orders/README.md).

## Added 11 Nov: autokey

> ?? (RemoteFox, 10 Nov ~18:50) "those patterns can probably be more complicated, especially if some autokey is used, like i set the disc to the last letter of the previous word, or something."

- The tried shape: a mark of one ring lies on the sign with which the previous word ends (on any of its occurrences on the ring) and the word is written at that setting. For the remainder after `q`, after `ch` and for whole words, each ring separately.
- Null: the same keys shuffled among the same words.
- **No for this shape.** `q` on four pages: 67 / 71 / 61 / 81 words of 112 by ring, shuffled keys 64.0 / 71.5 / 63.4 / 79.4. Whole words: 489 / 473 / 437 / 565 of 988 against 488.9 / 457.4 / 424.4 / 550.6 (200 draws, all inside the range). Without f66r the same, with the key "first sign" too.
- One sign held for all words always writes more than the key.
- A weakness: before `q` a word ends in 80 cases of 112 in `y`, so shuffled keys are almost the same as the true ones. The test would see only a strong link.
- In detail: [autokey](../data/results/2026-11-11_autokey/README.md).

## Added 11 Nov: does it depend on the layout of the wheel?

- All negative measurements counted with the wheel `12|3|4` (rings 1 and 2 together) and one wiring of the marks. That is an assumption of the solver. So I ran the same solver under all three layouts of three discs, five rules for the sign under the mark and 16 wirings: 240 combinations.
- **It does not depend on the layout.** The best combination of each layout leaves on four pages without a way 223 (`1|2|34`), 230 (`1|23|4`) and 233 (`12|3|4`) words of 1,175 and the row breaks at 393 to 414 places.
- **L. 5 of f66r does not select the layout.** The whole line without a break is written by 6 combinations of 240, five of them `1|23|4`. Four of those six are, however, among the worst on the pages; the two best are from different layouts and both with the loosest rule.
- The differences are made by the looseness of the rule, not by which rings hold together. The limit is in the shape "all pieces of a word at one position".
- A hypothesis further (wheel agent): a fifth of the words without a way is under every layout almost equally large. Whether they are the same words, it is a list of places where the scribe does something different.
- In detail: [layouts](../data/results/2026-11-11_layouts/README.md).

## Added 11 Nov: words that cannot be written ever, and `ch` inside a word

> !! (RemoteFox, 11 Nov ~15:20) "the goal is to somehow unpack the envelope, i remind you. if words cannot be written ever, we do not understand something about the way the wheel is used and we have to somehow get to how it is supposed to work"

- **A list:** 161 words of 1,175 are written by none of the 240 combinations of layout, rule and wiring. Almost all are in the text only once.
- **What they have in common:** `ch` or `sh` inside the word is in 58 % of them, of the other words 14 %. The most frequent single edit that writes the word is to leave out the inner `ch`.
- **The wheel hardly offers `ch`.** In the text of four pages it is the seventh most frequent sign (382 of 5,348), on the wheel it stands at 7 places of 386 (`soefchees`, `pchchy`, `ofchey`, `chedaiin`, `chety`, `tchor`). The row of seventeen has no `ch`, `sh` or `q` at all.
- **Without `ch` the rest is an ordinary word of the wheel.** Of 164 words with `ch` inside, 40 % are written whole, without `ch` 75 %. For other signs leaving out hardly helps: `k` 66 → 70 %, `t` 67 → 69 %, `e` 66 → 72 %, `o` 62 → 60 %, `d` 64 → 72 %. It holds without f66r, with another wiring and under another layout.
- **The old reading `ch` = `ee` does not explain it:** with it the fewest words are written (29 %).
- On words: `qok[ch]dy` 4×, `chot[ch]y` 3×, `chok[ch]y` 3×, `ok[ch]dy`, `ok[ch]ody`, `otal[ch]al`, `d[ch]ol`, `qot[ch]y`. The rest (`qokdy`, `okdy`, `okody`, `otalal`, `dol`, `qoty`) the wheel writes commonly.
- I read it so (wheel agent) that `ch` inside a word is not a piece copied from the wheel with its surroundings, but something added to an ordinary word, like a bench. What it is does not follow from this. A fixed step of one disc at the place of `ch` did not show up, but that shape had no way to show it.

> ?? A hypothesis to try (wheel agent): the text has seven glyphs that the wheel does not give as single signs (`q`, `ch`, `sh`, four benches), and the row has six special signs that the text never writes (`v`, `x`, 169v, 170, 171, 172). The scribe perhaps does not write a special sign under a mark in its shape, but as `ch`, `sh` or `q`.

- In detail: [list of words](../data/results/2026-11-11_never/README.md), [`ch` left out](../data/results/2026-11-11_left_out/README.md), [fixed step](../data/results/2026-11-11_stepped/README.md).

## Added 11 Nov: `ch` taken from the wheel

> !! (RemoteFox, 11 Nov 17:13) "well, i dont know, they are on the wheel, so simply imho they are taken from the wheel right?"

The interpretation "`ch` inside a word is added" from the section above is only one of two readings of the same number. The other: `ch` is from the wheel, but from a different position than the rest of the word. The hypothesis with special signs of the row I therefore put aside and tried this.

- The wheel has `ch` at seven places of six items: `soefchees`, `pchchy` (ring 1), `ofchey`, `chedaiin`, `chety`, `tchor` (ring 3).
- **Where the word is written at one position of the wheel (65 of 164), `ch` can in 60 words be copied together with a neighbour:** `tch` from `tchor`, `pch` and `chy` from `pchchy`, `che` and `ched` from `chety` and `chedaiin`, `chey` from `ofchey`. That fits with it being taken from the wheel.
- **One turn of the wheel inside a word writes 93 of the 99 remaining words.** But the same is done for `k` (73 of 81), `t` (49 of 54) and `e` (106 of 122). Two sections are a free shape, they write almost everything, and between the two interpretations they do not decide.
- For the remaining words `ch` comes out almost always as a bare `ch` from the start of `chety` or `chedaiin`. That is a limit of the solver, not a finding: it can take from an item only the whole, the start up to the mark and the end from the mark.

> ?? A hypothesis to try (wheel agent): words like `qokchdy`, `okchdy`, `chotchy` lack a piece from the middle of an item. A wheel of three discs can do it itself: every ring lies between the marks of two other discs, and what is between two marks is a piece from the middle (`ch` from `tchor` between the mark on `t` and the mark on `o`). The position of the wheel would thereby be determined whole, so more would be crossed out.

- In detail: [where `ch` is from](../data/results/2026-11-11_taken/README.md).

## Added 11 Nov: a piece from the middle between two marks

> !! (RemoteFox, 11 Nov ~17:30) "well so update the solver right?"

- The solver got a fourth kind of piece: what lies on a ring between the marks of both other discs. A bare `ch` can thus be taken from 11 places instead of one (also from `tchor`, `pchchy`, `ofchey`, `soefchees`).
- **It did not help.** Words with `ch` inside written at one position of the wheel: 65 → 67 of 164. Members of rows without a way: 257 → 252 of 1,175, breaks 454 → 447. `qokchdy`, `okchdy`, `chotchy` are still not written.
- Why: two cuts on one item determine the wheel whole and `qok` from `qokar` or `dy` from `oteeody` then do not lie under their marks.
- The shape "all pieces of a word at one position of the wheel" has a floor around a fifth of words. The layout, the rule, the wiring and the piece from the middle did not move it.

> ?? A hypothesis to try (wheel agent): a word is not written at one position, the wheel moves inside the word ("i would rather expect 2-4"). A free turn writes everything, so the movement must be tied: after copying a piece the mark moves to the sign that the scribe has just written, and from that position the next piece is copied. An autokey inside a word, not between words.

- In detail: [piece between marks](../data/results/2026-11-11_between/README.md).

## Added 11 Nov: an hour of ideas on how the wheel moves inside a word

> !! (RemoteFox, 11 Nov 17:54) "just try X ideas, you have a time budget ~ an hour and then give me some summary"

Tried on the 256 words that the wheel does not write at one position.

- **Autokey inside a word: no.** The next piece with the mark on the sign just written: by ring 109 / 67 / 97 / 77 words against 113.0 / 65.3 / 99.8 / 108.9 for a key drawn randomly from the same distribution. The same for "the sign with which the piece starts" and "the sign that lay under the mark".
- **A fixed turn by a sign, a quarter, a half: no.** None of them writes more words than an ordinary angle.
- **`kch`, `tch` as a written-out bench: no.** `ch` after a gallows behaves the same as `ch` elsewhere.
- **The sign under the mark as a standalone piece: a weak trace.** Words with `ch` inside are written in 51 % instead of 40 % (other signs +4 to +6 points). For 11 of 18 newly written ones the piece is precisely `ch`, for `sh` 4 of 4, for `k`, `t`, `e`, `o`, `d`, `l`, `a` together 3 of 110. The solver is, however, freer by it (four times as many ways) and the counts are small.

> ?? A hypothesis to try (wheel agent): the rule "the sign under the mark is left out" does not always hold. When `ch` or `sh` lies under the mark, the scribe writes it; otherwise he leaves it out. It fits his sentence of 8 Nov that what happens at the beak depends on what lies there.

- In detail: [four ideas](../data/results/2026-11-11_inner/README.md).

## Added 11 Nov: the second hour, what the marks lie on

> !! (RemoteFox, 11 Nov 18:46) "ok, you have another hour"

- **A printout of what each mark lies on** (`line_ways.py marks`). L. 5 of f66r: over six words `qokeeody qokeody qokeody qokar sheky qokeeody` the mark of the disc of ring 3 stays on `d` of the row and on `a` in `qokar`; only the disc of ring 4 moves, by one sign there and back (`t`, 169v, 169v, …, `t`; neighbours in the row).
- **`q`-words pin down the disc of ring 3:** `q` is on the wheel only in `qokar`. But 48 of 112 `q`-words the wheel does not write at one position, and they are the most common ones (`qokeedy`, `qotedy`, `qokchdy`).
- **Which disc turns between words I cannot tell from this:** it looks like the middle one, but words dealt randomly over the page give the same numbers. A property of the solver.
- **`-eedy` is not on the wheel.** The wheel has `-eody` (`oteeody`), not `-eedy` or `-edy`. Inserting `o` or `e` inside a piece writes 32 words (`chee[o]dy`, `shee[o]dy`, `qokee[o]dy`, `olkee[o]dy`).
- **A skipped sign under the second mark: no.** At the position that writes the word with the inserted sign, no special sign lies systematically on that sign (at most for 4 of 38 words).
- **All special signs of a disc as marks at once: no.** They write 122 of the 256 remaining words, the same number of marks on random signs 121.8 (110–130).

- **One turn for the family `-eedy`: no.** 31 words divided before `dy`: the best turn writes 22, `dy` after random other starts 21.1 (16–26).
- **Inserting `o` or `e`** inside a piece helps 18 and 14 words (summed in the bullet above as 32; a word can be in both).

> ?? I read it so (wheel agent): short pieces (`dy`, `y`, `o`) lie everywhere on the wheel. Every shape that allows them at the second position writes almost anything; every one that does not allow them fails to write a fifth of the words. Another shape blindly makes no sense; it is worth going through, with the scan in hand, the places where the text differs from the wheel the least: `-eedy` against `-eody` and `ch` inside a word.

- In detail: [what the marks lie on](../data/results/2026-11-11_marks/README.md).

## Added 14 Nov: the first line of a paragraph and the bench

> !! (RemoteFox, 14 Nov ~01:45) "maybe the beaks at the start point to whole words? and only after a few steps some fragmentation arises?"

> !! (RemoteFox, 14 Nov ~04:00) "you keep ignoring cth and other benches; they tell you something. a setting, a different disc than normally, the next quadrant, something like that. it needs to be evaluated and taken into account"

- **Whole words at the start of a paragraph and crumbling afterwards: the other way round.** The first line of a paragraph is composed of the wheel most finely: 0.508 pieces per sign against 0.460 to 0.472 on the following lines, words of one piece 13 % against 18 to 27 %. It holds in 17 paragraphs of 20 and against 2,000 draws "the same number of lines of the page as first lines" (from +3.7). It is a step at the end of the first line, not a crumbling step by step.
- **First lines are not a copy of a section of a ring.** Only the first three words of f66r.50 fit (`daiin` + `p`, `otey` + `e d`, `ofchey` + `d`) and f86v5.7. "An item of the wheel and at most two extra signs" is on the first line 21 % of words, on the others 24 to 27 %.
- **Bench** (53 on four pages): `k` against `t` in a bench does not change what follows in the word; `cph`/`cfh` stand on the first line of a paragraph 9× of 15, `ckh`/`cth` 1× of 38. A gallows in a bench is the same sign as outside it, a bench is an extra flag.
- **Bench as a place where the quadrant or disc changes: not in the family of two rotating discs** (1,159 procedures of 13 Nov, words with a bench counted, against the same number of changes on drawn words). A quadrant further at a bench: median from −0.38. Quadrants set anew: −1.34, benches are among the worst two percent of placements. A disc swapped at a bench: +1.41, the placement of benches explains it. A forced step by a quadrant writes fewer words than no change (program from l. 5: 101 against 128, at drawn places 110.9). Without a planted text, weak.
- **Bench as a setting (a gallows in it is a letter that is visible): in the same family also no.** The piece right after a bench should be the one that the disc copies with the mark on the sign from the bench (`k` place 7 of the row, `t` place 11, `f`/`p` place 9). Against 4,080 assignments of three other signs of the row the own reading is in none of 1,159 procedures and no disc among the best percent. The best procedures write after `k` and after `t` the same `y`, `ey`, `dy`. Without a planted text, weak.

> ?? I read it so (wheel agent): two cracks remain. The first line of a paragraph is a different regime: a gallows takes there place 9 of the row (`p`/`f`, the axis of the quadrant) instead of 7 and 11 (`k`, `t`), also inside a bench, and the words are the finest against the wheel. And sections between benches hold one quadrant worse than sections between drawn places; the clustering of benches explains from it about a third.

- In detail: [first line of a paragraph and a printout of benches](../data/results/2026-11-14_paragraph_start/README.md), [benches in the family of two discs](../data/results/2026-11-14_dial_quarters/README.md), [bench as a visible letter](../data/results/2026-11-14_bench_letter/README.md); runs of 13 Nov: [two discs set by letters](../data/results/2026-11-13_dial_sieve/README.md), [seam from one setting](../data/results/2026-11-13_dial_seam/README.md).

## Where it is

- Tools: `scripts/box/wheel/knife.py` (a mark as a knife, positions of a wheel of three discs), `scripts/box/wheel/ways.py` (ways and crossing out), `scripts/analysis/kolo/line_ways.py` (reading lines, benches), `scripts/analysis/kolo/knife_sieve.py` (both sieves).
- Results with printouts of whole pages: [ways and crossing out](../data/results/2026-11-10_line_ways/README.md), [two marks](../data/results/2026-11-10_knife_sieve/README.md), [three discs](../data/results/2026-11-10_knife_hold/README.md).
- Run on another line: `PYTHONPATH=../scripts ~/voynich_venv/bin/python3 ../scripts/analysis/kolo/line_ways.py read --pages f66r --wiring 1,2,2,0 --lines f66r.54,f66r.55` (from `data/`).
