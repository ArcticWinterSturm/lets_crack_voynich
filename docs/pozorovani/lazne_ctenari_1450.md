# The baths through the eyes of six readers from the year 1450

A small experiment from 5 Oct 2026, RemoteFox's suggestion: give subagents only the pictures and no information from the project and ask "you live in the year 1450 with the knowledge of the world of that time, what does this mean to you?". The form was tested, not fifty readings.

## What they got

- **Six readers**, each with a trade and a region: a bathkeeper from Nuremberg, a physician from Padua, an apothecary from Venice, an astronomer from Prague, an alchemist from the Rhineland, a midwife from Florence.
- **Twenty folios of the baths** (f75r to f84v), shuffled, under random names `list_01` to `list_20`, with the folio number covered. Nothing from the project.
- **The task:** describe what is drawn and can be counted; say what kind of book it is; put the folios in order; write three things that would have to hold about the script if the reading were correct.

The assignment is in `data/readers_1450/zadani.txt`, the answers in `data/readers_1450/<reader>.json`, the key of names in `data/readers_1450/key.json`. The evaluation is done by `scripts/archive/analysis/readers_1450.py`, the output is in `data/results/2026-10-05_readers/readers_1450_run.txt`.

## What came out

### The description of the drawings is repeatable

The number of figures on a folio was given by all six readers the same or with a difference of one figure on 16 folios of 20. Only the overcrowded tanks differ (f75v 26 to 28, f84r 31 to 33, f82r 14 to 16, f78r 15 to 17). The colour of the water was given the same on 18 folios of 20.

Mind: six readers are six runs of the same model. Agreement says that the description can be repeated, not that it is correct. We did not check the counts against the scan.

### This experiment does not measure the order of folios

The readers put the order together almost correctly (11 to 17 adjacencies of 19 as in the binding), but all of them write themselves that it was not from the story: at the edge of each image a strip of the opposite page is visible and on the verso colour bleeds through. Covering the folio number was not enough. Whoever wants to measure whether the drawings tell a story in some order must crop the images to the page itself.

### What kind of book it is: two readings and the same objections

All six arrived at the same two readings and did not decide between them:

1. **A book on baths and waters for women.** Green water is a herbal decoction or mineral water, blue clean. It would belong to the physician of a rich lady, not to a bathkeeper.
2. **A parable of the inside of the body.** The pipes branch like veins and twist like intestines, ending in sacs and balls. The physician and the midwife see in them the womb and the paths of blood and humours; the apothecary and the alchemist distillation (two flasks neck to neck on f83v, a coiled pipe like a cooler on f77v).

And the same objections against both: there is not a single man, child, sick person or bathkeeper; no fire, furnace, cauldron, herb or tool; the women are too small against the vessels; nowhere is there a number, a sign or a month. To nobody do the animals and the woman in the fish on f79v, the rainbows on f82v and the stars on a string on f82r fit.

This agreement probably says more about the model than about the manuscript: the same stands in the literature on the manuscript and the model knows it, though it was to have forgotten it. The frame of the year 1450 helped in that the readers spoke about the trade and about what they miss, instead of listing modern theories.

### Predictions about the script

| prediction | who | result |
|---|---|---|
| there is a word that is on every folio with green water and on folios with blue only at least three times rarer | bathkeeper, apothecary, midwife, alchemist | **inconclusive.** There are three such words (`chckhy`, `dy`, `okar`), but when the same eleven folios are split at random 7 to 4, at least three come out in 7.5% of cases. Moreover the green folios lie on sheets 1 and 4 and the blue mainly on sheets 2 and 3, so the difference may be the preference of a sheet |
| the inscriptions by the figures on f75v differ from each other | all | **does not hold.** Of 36 words six repeat (`dal`, `daldy`, `ykedy`, `okeey`, `l`, `s`) |
| at least two inscriptions from f75v return among the inscriptions on f84r | five readers | **holds, but says nothing.** `okedy` and `okoly` return; `okedy` is one of the most frequent words of the section and stands as a label on four folios of twenty |
| more than half of the inscriptions begin with the same sign | physician, midwife | **holds** (`o` in 76 words of 134) and we have long known it: the labels are words in `ok-` and `ot-` |
| the paragraphs are prescriptions, so more than half begin with the same sign | apothecary | **holds** and we have long known it: the first word of a paragraph begins with a gallows in 85% of cases. It does not prove a prescription |
| lines with a mark at the margin of f76r begin with the same word more often than the others | bathkeeper, astronomer, physician | not measured; there are nine marks |

The readers noticed the column of lone signs at the margin of f76r and counted them (nine to eleven; the transcription has nine). That is a place we have in the [write-ups of experiments](../../remotefox_analyza_kola_pokusy.md).

## What to take from this

- **Weak as a source of hypotheses.** The predictions either repeat what we already know, or fail on general words, or cannot be told from the preference of a sheet. Nothing new about the text came out of them.
- **Usable as a source of a description of the drawings.** The counts of figures, vessels and colours of water by folio are repeatable and we have not had them in a table so far. They can be used where we ask whether the text goes with the drawing.
- **For the next round:** crop the images to the page itself, otherwise the order measures nothing; ask the readers only for a description and predictions; choose a section where we looked less (rosettes, cosmological circles, vessels in the pharmacy).
