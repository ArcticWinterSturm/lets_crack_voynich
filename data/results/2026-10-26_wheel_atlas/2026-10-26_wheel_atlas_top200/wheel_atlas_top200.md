# Wheel atlas: the 200 most frequent words of the book

Every word composed of pieces of the f57v wheel, from the smallest number of pieces. A piece is a whole ring item, its start or end, a piece inside an item, or a single sign (a mark or a sign of the row of seventeen). No statistics, no null: an atlas for reading. Script `scripts/analysis/kolo/wheel_atlas.py`, full listing `data/results/2026-10-26_wheel_atlas/wheel_atlas_run.txt` (up to five decompositions per word and their count), for programs `data/wheel_atlas_paths.jsonl`.

Text: the whole book via `corpus.py` (`use_reading("remotefox")`: f49v and f66r in RemoteFox's reading, ZL elsewhere), all kinds of loci, words with an illegible sign left out; the 200 most frequent written forms.

Wheel alphabet according to the canon, reading per occurrence: `ch` = `ee`, bench gallows `kee` / `eke` / `eek`, `sh` = bench with `s`, `r` or `d` (9 readings), family `a` one sign (`aiin`, `ar`, `al` …), `k` ≠ `t`, `f` ≠ `p`, `r` ≠ `s`. A word takes the reading that the wheel composes with the fewest pieces; which one it was is in the note. Pieces only forwards; backwards and with `r`/`s` swapped separately in the note, when they give fewer pieces.

## Summary

- **By a whole wheel item** (24): `daiin`, `aiin`, `ar`, `s`, `dar`, `y`, `dal`, `o`, `l`, `okeey`, `r`, `qokar`, `okal`, `otal`, `saiin`, `oty`, `sar`, `d`, `okey`, `otey`, `cthor`, `chedaiin`, `sheky`, `okchy`
- **By one piece of an item (start, end or inside)** (37): `ol`, `chol`, `or`, `chey`, `dy`, `al`, `chor`, `cheey`, `chy`, `otar`, `chdy`, `okar`, `sho`, `dair`, `cthy`, `shy`, `chody`, `dam`, `am`, `air`, `cho`, `cheky`, `kar`, `keey`, `qo`, `sal`, `ody`, `shdy`, `ches`, `tar`, `chees`, `kchy`, `ckhy`, `os`, `daly`, `ky`, `chl`
- **From halves and whole items, without single letters** (100): `chedy`, `shedy`, `qokeedy`, `qokeey`, `shey`, `qokedy`, `qokaiin`, `okaiin`, `qokal`, `shol`, `cheol`, `otedy`, `otaiin`, `sheey`, `qoky`, `oteey`, `chckhy`, `okedy`, `okeedy`, `qokey`, `sheol`, `oteedy`, `qokol`, `shor`, `cheor`, `cheody`, `qotedy`, `qoty`, `char`, `sheedy`, `otol`, `chcthy`, `okol`, `qoteedy`, `cheo`, `qokchy`, `odaiin`, `okeol`, `qotar`, `keedy`, `qotchy`, `shckhy`, `cheedy`, `qotal`, `cthol`, `shody`, `olaiin`, `chear`, `qokchdy`, `cthey`, `opchedy`, `qokeol`, `sheody`, `checkhy`, `lkaiin`, `sheo`, `chaiin`, `kedy`, `sheor`, `chodaiin`, `olkeedy`, `otchy`, `qodaiin`, `qoteey`, `oteody`, `choky`, `otor`, `qokchedy`, `tedy`, `chos`, `choty`, `lkeey`, `olchedy`, `ytaiin`, `olkeey`, `cheos`, `lkeedy`, `okeody`, `oteol`, `pchedy`, `okor`, `otchedy`, `chedar`, `dshedy`, `oraiin`, `shar`, `tchedy`, `otchdy`, `otchey`, `qokeody`, `sheckhy`, `okchey`, `qokor`, `shcthy`, `chckhey`, `olkaiin`, `qopchedy`, `yteey`, `cheal`, `checthy`
- **Pieces and single letters** (26): `qol`, `lchedy`, `dol`, `oky`, `kaiin`, `qotaiin`, `sol`, `dor`, `raiin`, `oly`, `ykeey`, `sor`, `chal`, `lchey`, `otam`, `ykaiin`, `taiin`, `tol`, `qotol`, `lshedy`, `lor`, `lol`, `kol`, `ykar`, `okam`, `ykeedy`
- **Only from single letters** (1): `sy`
- **With a sign that is not on the wheel** (12): `qokain`, `dain`, `okain`, `ain`, `otain`, `sain`, `qotain`, `aiiin`, `kain`, `oiin`, `lkain`, `olkain`
- **Fewer pieces backwards** (4): `lchedy`, `ykaiin`, `lshedy`, `ykeedy`
- **Fewer pieces with `r`/`s` swapped** (3): `raiin`, `sor`, `chos`

**Items that repeat across words** (pieces of at least two units in the first decomposition of each word; how many words take the item and which):

- P1 #27 (123.0°) `dshdy`: 32 words: `chedy`, `shedy`, `qokeedy`, `qokedy`, `dy`, `otedy`, `chdy`, `okedy`, `lchedy`, `okeedy`, `oteedy`, `shy`, `sheedy`, `qoteedy`, `keedy`, `cheedy`, `qokchdy`, `opchedy`, `olkeedy`, `shdy`, `lshedy`, `qokchedy`, `olchedy`, `lkeedy`, `pchedy` … (+7)
- P1 #40 (222.3°) `qokar`: 31 words: `qokeedy`, `qokeey`, `qokain`, `qokedy`, `qokaiin`, `qokal`, `qokar`, `qoky`, `qol`, `okar`, `qokey`, `qokol`, `qotedy`, `qoty`, `qotaiin`, `qoteedy`, `qokchy`, `qotar`, `qotchy`, `qotain`, `qotal`, `qo`, `qokchdy`, `qokeol`, `qotol` … (+6)
- P1 #46 (258.7°) `shkeal`: 19 words: `chedy`, `cheol`, `chckhy`, `cheor`, `cheody`, `char`, `chcthy`, `cheo`, `cheedy`, `cthey`, `chal`, `checkhy`, `chaiin`, `chos`, `choty`, `cheos`, `sheckhy`, `cheal`, `checthy`
- P3 #10 (32.1°) `lkeeol`: 17 words: `chol`, `shol`, `cheol`, `dol`, `sheol`, `okol`, `okeol`, `cthol`, `qokeol`, `lkaiin`, `sheo`, `tol`, `lkeey`, `lol`, `lkeedy`, `oteol`, `lkain`
- P1 #26 (114.1°) `otey`: 15 words: `otedy`, `otaiin`, `oteey`, `oteedy`, `otain`, `otol`, `otey`, `otam`, `otchy`, `oteody`, `otor`, `oteol`, `otchedy`, `otchdy`, `otchey`
- P3 #22 (181.9°) `tchor`: 15 words: `or`, `chor`, `shor`, `qotedy`, `qoteedy`, `qotchy`, `cthol`, `sor`, `sheor`, `cthor`, `qoteey`, `otor`, `tedy`, `oraiin`, `tchedy`
- P1 #14 (30.2°) `defo`: 12 words: `shedy`, `shey`, `shol`, `sheey`, `sheol`, `shor`, `shckhy`, `shody`, `sheody`, `sheo`, `sheor`, `shcthy`
- P1 #38 (202.3°) `okeey`: 11 words: `qokeey`, `okeey`, `qokchy`, `qotchy`, `ykeey`, `keey`, `qoteey`, `olkeey`, `kchy`, `chckhey`, `okchy`
- P4 #31 (228.8°) `sheky`: 11 words: `qoky`, `chckhy`, `oky`, `cheky`, `shckhy`, `checkhy`, `choky`, `ckhy`, `sheky`, `sheckhy`, `ky`
- P1 #6 (343.6°) `okees`: 10 words: `okaiin`, `okain`, `okedy`, `okeedy`, `okol`, `okeol`, `okeody`, `okor`, `okam`, `okchey`
- P1 #30 (148.3°) `pchchy`: 9 words: `chey`, `cheey`, `chy`, `oteey`, `otchy`, `pchedy`, `otchey`, `qopchedy`, `yteey`
- P4 #32 (248.8°) `oteeody`: 8 words: `chody`, `cheody`, `cheo`, `shody`, `sheody`, `oteody`, `okeody`, `qokeody`
- P1 #19 (61.8°) `ofol`: 6 words: `ol`, `otol`, `sol`, `olaiin`, `olchedy`, `olkeey`
- P1 #35 (182.7°) `karody`: 6 words: `qotedy`, `kar`, `kedy`, `ody`, `tedy`, `ykar`
- S (196.0°) `olkeedal`: 6 words: `qokol`, `olkeedy`, `qotol`, `kol`, `olkain`, `olkaiin`
- P3 #16 (102.4°) `chedaiin`: 5 words: `chear`, `chedaiin`, `olchedy`, `chedar`, `chckhey`
- P3 #18 (130.9°) `chety`: 5 words: `cthy`, `chcthy`, `opchedy`, `shcthy`, `checthy`
- P3 #3 (329.3°) `ofchey`: 5 words: `shey`, `sheey`, `lchey`, `lkeey`, `okchey`
- S (224.0°) `ocfhor`: 5 words: `cheor`, `dor`, `lor`, `okor`, `qokor`
- P3 #24 (207.2°) `kedar`: 4 words: `keedy`, `kedy`, `qokchedy`, `ykeedy`
- P3 #7 (8.1°) `okeeod`: 4 words: `cho`, `odaiin`, `chodaiin`, `choky`
- S (255.0°) `otardaly`: 4 words: `otar`, `qotar`, `tar`, `daly`
- P1 #29 (143.8°) `oty`: 3 words: `oty`, `qoty`, `choty`
- P1 #3 (323.5°) `soeos`: 3 words: `chos`, `cheos`, `os`
- P1 #13 (21.8°) `okey`: 2 words: `qokey`, `okey`
- P1 #22 (89.5°) `yty`: 2 words: `ytaiin`, `yteey`
- P1 #41 (233.3°) `okal`: 2 words: `qokal`, `okal`
- P1 #9 (357.8°) `soefchees`: 2 words: `ches`, `chees`
- P3 #29 (267.7°) `otal`: 2 words: `otal`, `qotal`
- P3 #4 (344.1°) `shes`: 2 words: `lchedy`, `lshedy`
- P4 #28 (160.6°) `dar`: 2 words: `dar`, `chedar`
- S (135.0°) `okeely`: 2 words: `oly`, `chl`

## Words

Piece ← ring #item (angle) `item text` [which part]. P1 to P4 = rings from the outside inward (P2 = row of seventeen), S = inscription of the centre, V = `dairal` outside the wheel. The decomposition in the table is the first of the decompositions with the fewest pieces (order: fewer single letters, more whole items, more pieces from the edge of an item).

| word | pieces | decomposition | note |
|---|---|---|---|
| `daiin` | 1 | `daiin` ← P3 #1 (305.6°) `daiin` [whole] | 848×; decompositions with the fewest pieces: 1 |
| `ol` | 1 | `ol` ← P1 #19 (61.8°) `ofol` [end 3–4 of 4] | 559×; decompositions with the fewest pieces: 1 |
| `chedy` | 2 | `ee` ← P1 #46 (258.7°) `shkeal` [start 1–2 of 6, item read as `eeskeal`] + `edy` ← P1 #27 (123.0°) `dshdy` [end 4–6 of 6, item read as `dseedy`] | 507×; decompositions with the fewest pieces: 4 |
| `aiin` | 1 | `aiin` ← P3 #28 (256.1°) `aiin` [whole] | 504×; decompositions with the fewest pieces: 1 |
| `shedy` | 2 | `de` ← P1 #14 (30.2°) `defo` [start 1–2 of 4] + `eedy` ← P1 #27 (123.0°) `dshdy` [end 3–6 of 6, item read as `dseedy`] | 433×; reading `sh→dee`; decompositions with the fewest pieces: 33 |
| `ar` | 1 | `ar` ← P4 #19 (85.9°) `ar` [whole] | 402×; decompositions with the fewest pieces: 1 |
| `chol` | 1 | `eeol` ← P3 #10 (32.1°) `lkeeol` [end 3–6 of 6] | 393×; decompositions with the fewest pieces: 1 |
| `or` | 1 | `or` ← P3 #22 (181.9°) `tchor` [end 4–5 of 5] | 390×; decompositions with the fewest pieces: 1 |
| `chey` | 1 | `eeey` ← P1 #30 (148.3°) `pchchy` [end 3–6 of 6] | 352×; decompositions with the fewest pieces: 1 |
| `s` | 1 | `s` ← P1 #23 (96.2°) `s` [whole] | 348×; decompositions with the fewest pieces: 1; impossible without letters |
| `dar` | 1 | `dar` ← P4 #28 (160.6°) `dar` [whole] | 323×; decompositions with the fewest pieces: 1 |
| `qokeedy` | 2 | `qok` ← P1 #40 (222.3°) `qokar` [start 1–3 of 4] + `eedy` ← P1 #27 (123.0°) `dshdy` [end 3–6 of 6, item read as `dseedy`] | 307×; decompositions with the fewest pieces: 1 |
| `qokeey` | 2 | `qo` ← P1 #40 (222.3°) `qokar` [start 1–2 of 4] + `keey` ← P1 #38 (202.3°) `okeey` [end 2–5 of 5] | 307×; decompositions with the fewest pieces: 3 |
| `y` | 1 | `y` ← P1 #24 (100.2°) `y` [whole] | 306×; decompositions with the fewest pieces: 1; impossible without letters |
| `qokain` | 2 | `qok` ← P1 #40 (222.3°) `qokar` [start 1–3 of 4] + `ain` ← not on the wheel | 279×; decompositions with the fewest pieces: 1; impossible without letters |
| `shey` | 2 | `de` ← P1 #14 (30.2°) `defo` [start 1–2 of 4] + `eey` ← P3 #3 (329.3°) `ofchey` [end 4–6 of 6] | 278×; reading `sh→dee`; decompositions with the fewest pieces: 27 |
| `qokedy` | 2 | `qok` ← P1 #40 (222.3°) `qokar` [start 1–3 of 4] + `edy` ← P1 #27 (123.0°) `dshdy` [end 4–6 of 6, item read as `dseedy`] | 276×; decompositions with the fewest pieces: 1 |
| `dy` | 1 | `dy` ← P1 #27 (123.0°) `dshdy` [end 5–6 of 6, item read as `dseedy`] | 274×; decompositions with the fewest pieces: 1 |
| `qokaiin` | 2 | `qok` ← P1 #40 (222.3°) `qokar` [start 1–3 of 4] + `aiin` ← P3 #28 (256.1°) `aiin` [whole] | 265×; decompositions with the fewest pieces: 1 |
| `al` | 1 | `al` ← V (317.0°) `dairal` [end 3 of 3] | 261×; decompositions with the fewest pieces: 1; impossible without letters |
| `dal` | 1 | `dal` ← P1 #34 (176.6°) `dal` [whole] | 240×; decompositions with the fewest pieces: 1 |
| `okaiin` | 2 | `ok` ← P1 #6 (343.6°) `okees` [start 1–2 of 5] + `aiin` ← P4 #6 (337.1°) `aiin` [whole] | 216×; decompositions with the fewest pieces: 1 |
| `dain` | 2 | `d` ← P1 #8 (353.9°) `d` [whole] + `ain` ← not on the wheel | 214×; decompositions with the fewest pieces: 1; impossible without letters |
| `chor` | 1 | `eeor` ← P3 #22 (181.9°) `tchor` [end 2–5 of 5] | 209×; decompositions with the fewest pieces: 1 |
| `o` | 1 | `o` ← P1 #7 (351.2°) `o` [whole] | 200×; decompositions with the fewest pieces: 1; impossible without letters |
| `qokal` | 2 | `qo` ← P1 #40 (222.3°) `qokar` [start 1–2 of 4] + `kal` ← P1 #41 (233.3°) `okal` [end 2–3 of 3] | 197×; decompositions with the fewest pieces: 3 |
| `l` | 1 | `l` ← P1 #10 (9.4°) `l` [whole] | 188×; decompositions with the fewest pieces: 1; impossible without letters |
| `shol` | 2 | `de` ← P1 #14 (30.2°) `defo` [start 1–2 of 4] + `eol` ← P3 #10 (32.1°) `lkeeol` [end 4–6 of 6] | 186×; reading `sh→dee`; decompositions with the fewest pieces: 19 |
| `cheey` | 1 | `eeeey` ← P1 #30 (148.3°) `pchchy` [end 2–6 of 6] | 185×; decompositions with the fewest pieces: 1 |
| `okeey` | 1 | `okeey` ← P1 #38 (202.3°) `okeey` [whole] | 184×; decompositions with the fewest pieces: 1 |
| `cheol` | 2 | `ee` ← P1 #46 (258.7°) `shkeal` [start 1–2 of 6, item read as `eeskeal`] + `eol` ← P3 #10 (32.1°) `lkeeol` [end 4–6 of 6] | 172×; decompositions with the fewest pieces: 3 |
| `r` | 1 | `r` ← P1 #32 (162.7°) `r` [whole] | 168×; decompositions with the fewest pieces: 1; impossible without letters |
| `otedy` | 2 | `ot` ← P1 #26 (114.1°) `otey` [start 1–2 of 4] + `edy` ← P1 #27 (123.0°) `dshdy` [end 4–6 of 6, item read as `dseedy`] | 165×; decompositions with the fewest pieces: 2 |
| `chy` | 1 | `eey` ← P1 #30 (148.3°) `pchchy` [end 4–6 of 6] | 164×; decompositions with the fewest pieces: 1 |
| `qokar` | 1 | `qokar` ← P1 #40 (222.3°) `qokar` [whole] | 159×; decompositions with the fewest pieces: 1 |
| `okal` | 1 | `okal` ← P1 #41 (233.3°) `okal` [whole] | 156×; decompositions with the fewest pieces: 1 |
| `otaiin` | 2 | `ot` ← P1 #26 (114.1°) `otey` [start 1–2 of 4] + `aiin` ← P4 #6 (337.1°) `aiin` [whole] | 155×; decompositions with the fewest pieces: 1 |
| `otar` | 1 | `otar` ← S (255.0°) `otardaly` [start 1–3 of 6] | 152×; decompositions with the fewest pieces: 1 |
| `sheey` | 2 | `de` ← P1 #14 (30.2°) `defo` [start 1–2 of 4] + `eeey` ← P3 #3 (329.3°) `ofchey` [end 3–6 of 6] | 149×; reading `sh→dee`; decompositions with the fewest pieces: 27 |
| `chdy` | 1 | `eedy` ← P1 #27 (123.0°) `dshdy` [end 3–6 of 6, item read as `dseedy`] | 146×; decompositions with the fewest pieces: 1 |
| `qoky` | 2 | `qo` ← P1 #40 (222.3°) `qokar` [start 1–2 of 4] + `ky` ← P4 #31 (228.8°) `sheky` [end 5–6 of 6, item read as `seeeky`] | 146×; decompositions with the fewest pieces: 2 |
| `oteey` | 2 | `ot` ← P1 #26 (114.1°) `otey` [start 1–2 of 4] + `eey` ← P1 #30 (148.3°) `pchchy` [end 4–6 of 6] | 145×; decompositions with the fewest pieces: 3 |
| `qol` | 2 | `qo` ← P1 #40 (222.3°) `qokar` [start 1–2 of 4] + `l` ← P2 #53 (222.3°, row 2/4) `l` [whole] | 142×; decompositions with the fewest pieces: 2; impossible without letters |
| `chckhy` | 2 | `ee` ← P1 #46 (258.7°) `shkeal` [start 1–2 of 6, item read as `eeskeal`] + `eeky` ← P4 #31 (228.8°) `sheky` [end 3–6 of 6, item read as `seeeky`] | 141×; reading `ckh→eek`; decompositions with the fewest pieces: 9 |
| `okain` | 2 | `ok` ← P1 #6 (343.6°) `okees` [start 1–2 of 5] + `ain` ← not on the wheel | 141×; decompositions with the fewest pieces: 1; impossible without letters |
| `okar` | 1 | `okar` ← P1 #40 (222.3°) `qokar` [end 2–4 of 4] | 140×; decompositions with the fewest pieces: 1 |
| `otal` | 1 | `otal` ← P3 #29 (267.7°) `otal` [whole] | 137×; decompositions with the fewest pieces: 1 |
| `saiin` | 1 | `saiin` ← P1 #51 (297.6°) `saiin` [whole] | 127×; decompositions with the fewest pieces: 1 |
| `sho` | 1 | `deeo` ← P3 #20 (154.3°) `deeodal` [start 1–4 of 6] | 125×; reading `sh→dee`; decompositions with the fewest pieces: 1 |
| `okedy` | 2 | `ok` ← P1 #6 (343.6°) `okees` [start 1–2 of 5] + `edy` ← P1 #27 (123.0°) `dshdy` [end 4–6 of 6, item read as `dseedy`] | 120×; decompositions with the fewest pieces: 2 |
| `oty` | 1 | `oty` ← P1 #29 (143.8°) `oty` [whole] | 118×; decompositions with the fewest pieces: 1 |
| `lchedy` | 3 | `l` ← P1 #10 (9.4°) `l` [whole] + `ee` ← P3 #4 (344.1°) `shes` [start 1–2 of 5, item read as `eeses`] + `edy` ← P1 #27 (123.0°) `dshdy` [end 4–6 of 6, item read as `dseedy`] | 116×; decompositions with the fewest pieces: 4; impossible without letters; backwards: 2 pieces (`le` ← S (135.0°) `okeely` [backwards, inside 4–5 of 6] + `eedy` ← P1 #27 (123.0°) `dshdy` [end 3–6 of 6, item read as `dseedy`]) |
| `ain` | 1 | `ain` ← not on the wheel | 113×; decompositions with the fewest pieces: 1; impossible without letters |
| `dair` | 1 | `dair` ← V (317.0°) `dairal` [start 1–2 of 3] | 111×; decompositions with the fewest pieces: 1 |
| `okeedy` | 2 | `ok` ← P1 #6 (343.6°) `okees` [start 1–2 of 5] + `eedy` ← P1 #27 (123.0°) `dshdy` [end 3–6 of 6, item read as `dseedy`] | 111×; decompositions with the fewest pieces: 3 |
| `dol` | 2 | `d` ← P1 #8 (353.9°) `d` [whole] + `ol` ← P3 #10 (32.1°) `lkeeol` [end 5–6 of 6] | 109×; decompositions with the fewest pieces: 1; impossible without letters |
| `qokey` | 2 | `qo` ← P1 #40 (222.3°) `qokar` [start 1–2 of 4] + `key` ← P1 #13 (21.8°) `okey` [end 2–4 of 4] | 108×; decompositions with the fewest pieces: 3 |
| `sheol` | 2 | `de` ← P1 #14 (30.2°) `defo` [start 1–2 of 4] + `eeol` ← P3 #10 (32.1°) `lkeeol` [end 3–6 of 6] | 108×; reading `sh→dee`; decompositions with the fewest pieces: 24 |
| `oteedy` | 2 | `ot` ← P1 #26 (114.1°) `otey` [start 1–2 of 4] + `eedy` ← P1 #27 (123.0°) `dshdy` [end 3–6 of 6, item read as `dseedy`] | 106×; decompositions with the fewest pieces: 3 |
| `cthy` | 1 | `eety` ← P3 #18 (130.9°) `chety` [end 2–5 of 5] | 104×; reading `cth→eet`; decompositions with the fewest pieces: 1 |
| `oky` | 2 | `o` ← P1 #7 (351.2°) `o` [whole] + `ky` ← P4 #31 (228.8°) `sheky` [end 5–6 of 6, item read as `seeeky`] | 104×; decompositions with the fewest pieces: 2; impossible without letters |
| `qokol` | 2 | `qok` ← P1 #40 (222.3°) `qokar` [start 1–3 of 4] + `ol` ← S (196.0°) `olkeedal` [start 1–2 of 7] | 98×; decompositions with the fewest pieces: 1 |
| `shy` | 1 | `eedy` ← P1 #27 (123.0°) `dshdy` [end 3–6 of 6, item read as `dseedy`] | 98×; reading `sh→eed`; decompositions with the fewest pieces: 1 |
| `otain` | 2 | `ot` ← P1 #26 (114.1°) `otey` [start 1–2 of 4] + `ain` ← not on the wheel | 96×; decompositions with the fewest pieces: 1; impossible without letters |
| `shor` | 2 | `de` ← P1 #14 (30.2°) `defo` [start 1–2 of 4] + `eor` ← P3 #22 (181.9°) `tchor` [end 3–5 of 5] | 96×; reading `sh→dee`; decompositions with the fewest pieces: 19 |
| `cheor` | 2 | `ee` ← P1 #46 (258.7°) `shkeal` [start 1–2 of 6, item read as `eeskeal`] + `eor` ← S (224.0°) `ocfhor` [end 4–6 of 6, item read as `ofeeor`] | 94×; decompositions with the fewest pieces: 3 |
| `chody` | 1 | `eeody` ← P4 #32 (248.8°) `oteeody` [end 3–7 of 7] | 92×; decompositions with the fewest pieces: 1 |
| `cheody` | 2 | `ee` ← P1 #46 (258.7°) `shkeal` [start 1–2 of 6, item read as `eeskeal`] + `eody` ← P4 #32 (248.8°) `oteeody` [end 4–7 of 7] | 91×; decompositions with the fewest pieces: 3 |
| `qotedy` | 3 | `qo` ← P1 #40 (222.3°) `qokar` [start 1–2 of 4] + `te` ← P3 #22 (181.9°) `tchor` [start 1–2 of 5] + `dy` ← P1 #35 (182.7°) `karody` [end 4–5 of 5] | 89×; decompositions with the fewest pieces: 4 |
| `dam` | 1 | `dam` ← P1 #17 (43.8°) `rkedam` [end 4–5 of 5] | 88×; decompositions with the fewest pieces: 1 |
| `qoty` | 2 | `qo` ← P1 #40 (222.3°) `qokar` [start 1–2 of 4] + `ty` ← P1 #29 (143.8°) `oty` [end 2–3 of 3] | 88×; decompositions with the fewest pieces: 2 |
| `am` | 1 | `am` ← P1 #17 (43.8°) `rkedam` [end 5 of 5] | 86×; decompositions with the fewest pieces: 1; impossible without letters |
| `air` | 1 | `air` ← V (317.0°) `dairal` [inside 2 of 3] | 84×; decompositions with the fewest pieces: 1; impossible without letters |
| `char` | 2 | `ee` ← P1 #46 (258.7°) `shkeal` [start 1–2 of 6, item read as `eeskeal`] + `ar` ← P4 #19 (85.9°) `ar` [whole] | 84×; decompositions with the fewest pieces: 2 |
| `sheedy` | 2 | `dee` ← P1 #27 (123.0°) `dshdy` [start 1–3 of 6, item read as `deesdy`] + `eedy` ← P1 #27 (123.0°) `dshdy` [end 3–6 of 6, item read as `dseedy`] | 83×; reading `sh→dee`; decompositions with the fewest pieces: 21 |
| `otol` | 2 | `ot` ← P1 #26 (114.1°) `otey` [start 1–2 of 4] + `ol` ← P1 #19 (61.8°) `ofol` [end 3–4 of 4] | 82×; decompositions with the fewest pieces: 2 |
| `chcthy` | 2 | `ee` ← P1 #46 (258.7°) `shkeal` [start 1–2 of 6, item read as `eeskeal`] + `eety` ← P3 #18 (130.9°) `chety` [end 2–5 of 5] | 81×; reading `cth→eet`; decompositions with the fewest pieces: 7 |
| `sar` | 1 | `sar` ← P1 #20 (69.5°) `sar` [whole] | 81×; decompositions with the fewest pieces: 1 |
| `kaiin` | 2 | `k` ← P1 #49 (284.6°) `k` [whole] + `aiin` ← P3 #28 (256.1°) `aiin` [whole] | 79×; decompositions with the fewest pieces: 1; impossible without letters |
| `qotaiin` | 3 | `qo` ← P1 #40 (222.3°) `qokar` [start 1–2 of 4] + `t` ← P2 #62 (264.4°, row 11/4) `t` [whole] + `aiin` ← P3 #28 (256.1°) `aiin` [whole] | 79×; decompositions with the fewest pieces: 2; impossible without letters |
| `cho` | 1 | `eeo` ← P3 #7 (8.1°) `okeeod` [inside 3–5 of 6] | 78×; decompositions with the fewest pieces: 1 |
| `okol` | 2 | `ok` ← P1 #6 (343.6°) `okees` [start 1–2 of 5] + `ol` ← P3 #10 (32.1°) `lkeeol` [end 5–6 of 6] | 78×; decompositions with the fewest pieces: 1 |
| `qoteedy` | 3 | `qo` ← P1 #40 (222.3°) `qokar` [start 1–2 of 4] + `te` ← P3 #22 (181.9°) `tchor` [start 1–2 of 5] + `edy` ← P1 #27 (123.0°) `dshdy` [end 4–6 of 6, item read as `dseedy`] | 77×; decompositions with the fewest pieces: 6 |
| `cheo` | 2 | `ee` ← P1 #46 (258.7°) `shkeal` [start 1–2 of 6, item read as `eeskeal`] + `eo` ← P4 #32 (248.8°) `oteeody` [inside 4–5 of 7] | 76×; decompositions with the fewest pieces: 3 |
| `qokchy` | 2 | `qo` ← P1 #40 (222.3°) `qokar` [start 1–2 of 4] + `keey` ← P1 #38 (202.3°) `okeey` [end 2–5 of 5] | 68×; decompositions with the fewest pieces: 3 |
| `sol` | 2 | `s` ← P1 #23 (96.2°) `s` [whole] + `ol` ← P1 #19 (61.8°) `ofol` [end 3–4 of 4] | 67×; decompositions with the fewest pieces: 2; impossible without letters |
| `dor` | 2 | `d` ← P1 #8 (353.9°) `d` [whole] + `or` ← S (224.0°) `ocfhor` [end 5–6 of 6, item read as `ofeeor`] | 66×; decompositions with the fewest pieces: 1; impossible without letters |
| `odaiin` | 2 | `od` ← P3 #7 (8.1°) `okeeod` [end 5–6 of 6] + `aiin` ← P4 #6 (337.1°) `aiin` [whole] | 66×; decompositions with the fewest pieces: 2 |
| `cheky` | 1 | `eeeky` ← P4 #31 (228.8°) `sheky` [end 2–6 of 6, item read as `seeeky`] | 65×; decompositions with the fewest pieces: 1 |
| `d` | 1 | `d` ← P1 #8 (353.9°) `d` [whole] | 65×; decompositions with the fewest pieces: 1; impossible without letters |
| `okey` | 1 | `okey` ← P1 #13 (21.8°) `okey` [whole] | 65×; decompositions with the fewest pieces: 1 |
| `okeol` | 2 | `ok` ← P1 #6 (343.6°) `okees` [start 1–2 of 5] + `eol` ← P3 #10 (32.1°) `lkeeol` [end 4–6 of 6] | 64×; decompositions with the fewest pieces: 2 |
| `qotar` | 2 | `qo` ← P1 #40 (222.3°) `qokar` [start 1–2 of 4] + `tar` ← S (255.0°) `otardaly` [inside 2–3 of 6] | 64×; decompositions with the fewest pieces: 2 |
| `raiin` | 2 | `r` ← P1 #32 (162.7°) `r` [whole] + `aiin` ← P3 #28 (256.1°) `aiin` [whole] | 64×; decompositions with the fewest pieces: 1; impossible without letters; s `r`↔`s`: 1 pieces (`saiin` ← P1 #51 (297.6°) `saiin` [whole]) |
| `sain` | 2 | `s` ← P1 #23 (96.2°) `s` [whole] + `ain` ← not on the wheel | 64×; decompositions with the fewest pieces: 1; impossible without letters |
| `keedy` | 2 | `ke` ← P3 #24 (207.2°) `kedar` [start 1–2 of 4] + `edy` ← P1 #27 (123.0°) `dshdy` [end 4–6 of 6, item read as `dseedy`] | 62×; decompositions with the fewest pieces: 4 |
| `qotchy` | 3 | `qo` ← P1 #40 (222.3°) `qokar` [start 1–2 of 4] + `te` ← P3 #22 (181.9°) `tchor` [start 1–2 of 5] + `ey` ← P1 #38 (202.3°) `okeey` [end 4–5 of 5] | 62×; decompositions with the fewest pieces: 6 |
| `oly` | 2 | `o` ← P1 #7 (351.2°) `o` [whole] + `ly` ← S (135.0°) `okeely` [end 5–6 of 6] | 61×; decompositions with the fewest pieces: 2; impossible without letters |
| `otey` | 1 | `otey` ← P1 #26 (114.1°) `otey` [whole] | 60×; decompositions with the fewest pieces: 1 |
| `qotain` | 3 | `qo` ← P1 #40 (222.3°) `qokar` [start 1–2 of 4] + `t` ← P2 #62 (264.4°, row 11/4) `t` [whole] + `ain` ← not on the wheel | 60×; decompositions with the fewest pieces: 2; impossible without letters |
| `shckhy` | 2 | `de` ← P1 #14 (30.2°) `defo` [start 1–2 of 4] + `eeeky` ← P4 #31 (228.8°) `sheky` [end 2–6 of 6, item read as `seeeky`] | 60×; reading `sh→dee`, `ckh→eek`; decompositions with the fewest pieces: 78 |
| `cheedy` | 2 | `ee` ← P1 #46 (258.7°) `shkeal` [start 1–2 of 6, item read as `eeskeal`] + `eedy` ← P1 #27 (123.0°) `dshdy` [end 3–6 of 6, item read as `dseedy`] | 59×; decompositions with the fewest pieces: 3 |
| `kar` | 1 | `kar` ← P1 #35 (182.7°) `karody` [start 1–2 of 5] | 59×; decompositions with the fewest pieces: 1 |
| `qotal` | 2 | `qo` ← P1 #40 (222.3°) `qokar` [start 1–2 of 4] + `tal` ← P3 #29 (267.7°) `otal` [end 2–3 of 3] | 59×; decompositions with the fewest pieces: 2 |
| `ykeey` | 2 | `y` ← P1 #24 (100.2°) `y` [whole] + `keey` ← P1 #38 (202.3°) `okeey` [end 2–5 of 5] | 57×; decompositions with the fewest pieces: 1; impossible without letters |
| `cthol` | 2 | `te` ← P3 #22 (181.9°) `tchor` [start 1–2 of 5] + `eol` ← P3 #10 (32.1°) `lkeeol` [end 4–6 of 6] | 56×; reading `cth→tee`; decompositions with the fewest pieces: 6 |
| `keey` | 1 | `keey` ← P1 #38 (202.3°) `okeey` [end 2–5 of 5] | 56×; decompositions with the fewest pieces: 1 |
| `shody` | 2 | `de` ← P1 #14 (30.2°) `defo` [start 1–2 of 4] + `eody` ← P4 #32 (248.8°) `oteeody` [end 4–7 of 7] | 53×; reading `sh→dee`; decompositions with the fewest pieces: 20 |
| `olaiin` | 2 | `ol` ← P1 #19 (61.8°) `ofol` [end 3–4 of 4] + `aiin` ← P4 #6 (337.1°) `aiin` [whole] | 52×; decompositions with the fewest pieces: 1 |
| `chear` | 2 | `eee` ← P3 #16 (102.4°) `chedaiin` [start 1–3 of 5] + `ar` ← P4 #19 (85.9°) `ar` [whole] | 51×; decompositions with the fewest pieces: 2 |
| `qo` | 1 | `qo` ← P1 #40 (222.3°) `qokar` [start 1–2 of 4] | 51×; decompositions with the fewest pieces: 1 |
| `qokchdy` | 2 | `qok` ← P1 #40 (222.3°) `qokar` [start 1–3 of 4] + `eedy` ← P1 #27 (123.0°) `dshdy` [end 3–6 of 6, item read as `dseedy`] | 51×; decompositions with the fewest pieces: 1 |
| `sor` | 2 | `s` ← P1 #23 (96.2°) `s` [whole] + `or` ← P3 #22 (181.9°) `tchor` [end 4–5 of 5] | 51×; decompositions with the fewest pieces: 2; impossible without letters; s `r`↔`s`: 1 pieces (`sos` ← P1 #12 (16.1°) `sos` [whole]) |
| `cthey` | 2 | `ee` ← P1 #46 (258.7°) `shkeal` [start 1–2 of 6, item read as `eeskeal`] + `tey` ← P3 #2 (316.6°) `otey` [end 2–4 of 4] | 50×; reading `cth→eet`; decompositions with the fewest pieces: 6 |
| `opchedy` | 3 | `op` ← P1 #33 (166.1°) `opaiin` [start 1–2 of 3] + `ee` ← P3 #18 (130.9°) `chety` [start 1–2 of 5] + `edy` ← P1 #27 (123.0°) `dshdy` [end 4–6 of 6, item read as `dseedy`] | 50×; decompositions with the fewest pieces: 7 |
| `qokeol` | 2 | `qok` ← P1 #40 (222.3°) `qokar` [start 1–3 of 4] + `eol` ← P3 #10 (32.1°) `lkeeol` [end 4–6 of 6] | 50×; decompositions with the fewest pieces: 1 |
| `chal` | 2 | `e` ← P2 #16 (33.6°, row 16/1) `e` [whole] + `eal` ← P1 #46 (258.7°) `shkeal` [end 5–6 of 6, item read as `seekeal`] | 49×; decompositions with the fewest pieces: 2; impossible without letters |
| `lchey` | 2 | `l` ← P1 #10 (9.4°) `l` [whole] + `eeey` ← P3 #3 (329.3°) `ofchey` [end 3–6 of 6] | 49×; decompositions with the fewest pieces: 1; impossible without letters |
| `sal` | 1 | `sal` ← P1 #2 (311.6°) `saly` [start 1–2 of 3] | 49×; decompositions with the fewest pieces: 1 |
| `sheody` | 2 | `de` ← P1 #14 (30.2°) `defo` [start 1–2 of 4] + `eeody` ← P4 #32 (248.8°) `oteeody` [end 3–7 of 7] | 49×; reading `sh→dee`; decompositions with the fewest pieces: 24 |
| `checkhy` | 2 | `ee` ← P1 #46 (258.7°) `shkeal` [start 1–2 of 6, item read as `eeskeal`] + `eeeky` ← P4 #31 (228.8°) `sheky` [end 2–6 of 6, item read as `seeeky`] | 48×; reading `ckh→eek`; decompositions with the fewest pieces: 6 |
| `lkaiin` | 2 | `lk` ← P3 #10 (32.1°) `lkeeol` [start 1–2 of 6] + `aiin` ← P4 #6 (337.1°) `aiin` [whole] | 48×; decompositions with the fewest pieces: 1 |
| `otam` | 2 | `ot` ← P1 #26 (114.1°) `otey` [start 1–2 of 4] + `am` ← S (43.0°) `otodaram` [end 6 of 6] | 48×; decompositions with the fewest pieces: 1; impossible without letters |
| `sheo` | 2 | `de` ← P1 #14 (30.2°) `defo` [start 1–2 of 4] + `eeo` ← P3 #10 (32.1°) `lkeeol` [inside 3–5 of 6] | 48×; reading `sh→dee`; decompositions with the fewest pieces: 25 |
| `aiiin` | 1 | `aiiin` ← not on the wheel | 47×; decompositions with the fewest pieces: 1; impossible without letters |
| `chaiin` | 2 | `ee` ← P1 #46 (258.7°) `shkeal` [start 1–2 of 6, item read as `eeskeal`] + `aiin` ← P3 #28 (256.1°) `aiin` [whole] | 47×; decompositions with the fewest pieces: 1 |
| `kedy` | 2 | `ke` ← P3 #24 (207.2°) `kedar` [start 1–2 of 4] + `dy` ← P1 #35 (182.7°) `karody` [end 4–5 of 5] | 47×; decompositions with the fewest pieces: 3 |
| `ody` | 1 | `ody` ← P1 #35 (182.7°) `karody` [end 3–5 of 5] | 47×; decompositions with the fewest pieces: 1 |
| `sheor` | 2 | `de` ← P1 #14 (30.2°) `defo` [start 1–2 of 4] + `eeor` ← P3 #22 (181.9°) `tchor` [end 2–5 of 5] | 47×; reading `sh→dee`; decompositions with the fewest pieces: 24 |
| `chodaiin` | 2 | `eeod` ← P3 #7 (8.1°) `okeeod` [end 3–6 of 6] + `aiin` ← P4 #6 (337.1°) `aiin` [whole] | 46×; decompositions with the fewest pieces: 2 |
| `ykaiin` | 3 | `y` ← P1 #24 (100.2°) `y` [whole] + `k` ← P2 #24 (74.8°, row 7/2) `k` [whole] + `aiin` ← P4 #6 (337.1°) `aiin` [whole] | 46×; decompositions with the fewest pieces: 1; impossible without letters; backwards: 2 pieces (`yk` ← P4 #31 (228.8°) `sheky` [backwards, end 5–6 of 6, item read as `seeeky`] + `aiin` ← P3 #28 (256.1°) `aiin` [whole]) |
| `olkeedy` | 2 | `olk` ← S (196.0°) `olkeedal` [start 1–3 of 7] + `eedy` ← P1 #27 (123.0°) `dshdy` [end 3–6 of 6, item read as `dseedy`] | 45×; decompositions with the fewest pieces: 4 |
| `shdy` | 1 | `deedy` ← P1 #27 (123.0°) `dshdy` [end 2–6 of 6, item read as `ddeedy`] | 45×; reading `sh→dee`; decompositions with the fewest pieces: 9 |
| `taiin` | 2 | `t` ← P2 #11 (1.7°, row 11/1) `t` [whole] + `aiin` ← P4 #6 (337.1°) `aiin` [whole] | 45×; decompositions with the fewest pieces: 1; impossible without letters |
| `tol` | 2 | `t` ← P2 #11 (1.7°, row 11/1) `t` [whole] + `ol` ← P3 #10 (32.1°) `lkeeol` [end 5–6 of 6] | 45×; decompositions with the fewest pieces: 2; impossible without letters |
| `otchy` | 2 | `ot` ← P1 #26 (114.1°) `otey` [start 1–2 of 4] + `eey` ← P1 #30 (148.3°) `pchchy` [end 4–6 of 6] | 44×; decompositions with the fewest pieces: 3 |
| `qotol` | 3 | `qo` ← P1 #40 (222.3°) `qokar` [start 1–2 of 4] + `t` ← P2 #62 (264.4°, row 11/4) `t` [whole] + `ol` ← S (196.0°) `olkeedal` [start 1–2 of 7] | 44×; decompositions with the fewest pieces: 4; impossible without letters |
| `cthor` | 1 | `teeor` ← P3 #22 (181.9°) `tchor` [whole] | 43×; reading `cth→tee`; decompositions with the fewest pieces: 1 |
| `kain` | 2 | `k` ← P1 #49 (284.6°) `k` [whole] + `ain` ← not on the wheel | 43×; decompositions with the fewest pieces: 1; impossible without letters |
| `qodaiin` | 2 | `qo` ← P1 #40 (222.3°) `qokar` [start 1–2 of 4] + `daiin` ← P3 #27 (242.2°) `daiin` [whole] | 43×; decompositions with the fewest pieces: 1 |
| `ches` | 1 | `eees` ← P1 #9 (357.8°) `soefchees` [end 6–9 of 9] | 42×; decompositions with the fewest pieces: 1 |
| `qoteey` | 3 | `qo` ← P1 #40 (222.3°) `qokar` [start 1–2 of 4] + `te` ← P3 #22 (181.9°) `tchor` [start 1–2 of 5] + `ey` ← P1 #38 (202.3°) `okeey` [end 4–5 of 5] | 42×; decompositions with the fewest pieces: 6 |
| `tar` | 1 | `tar` ← S (255.0°) `otardaly` [inside 2–3 of 6] | 42×; decompositions with the fewest pieces: 1 |
| `oteody` | 2 | `ot` ← P1 #26 (114.1°) `otey` [start 1–2 of 4] + `eody` ← P4 #32 (248.8°) `oteeody` [end 4–7 of 7] | 41×; decompositions with the fewest pieces: 2 |
| `choky` | 2 | `eeo` ← P3 #7 (8.1°) `okeeod` [inside 3–5 of 6] + `ky` ← P4 #31 (228.8°) `sheky` [end 5–6 of 6, item read as `seeeky`] | 40×; decompositions with the fewest pieces: 1 |
| `lshedy` | 3 | `l` ← P1 #10 (9.4°) `l` [whole] + `de` ← P3 #4 (344.1°) `shes` [start 1–2 of 5, item read as `deees`] + `eedy` ← P1 #27 (123.0°) `dshdy` [end 3–6 of 6, item read as `dseedy`] | 40×; reading `sh→dee`; decompositions with the fewest pieces: 33; impossible without letters; backwards: 2 pieces (`le` ← S (135.0°) `okeely` [backwards, inside 4–5 of 6] + `deedy` ← P1 #27 (123.0°) `dshdy` [end 2–6 of 6, item read as `ddeedy`]) |
| `otor` | 2 | `ot` ← P1 #26 (114.1°) `otey` [start 1–2 of 4] + `or` ← P3 #22 (181.9°) `tchor` [end 4–5 of 5] | 40×; decompositions with the fewest pieces: 2 |
| `qokchedy` | 3 | `qo` ← P1 #40 (222.3°) `qokar` [start 1–2 of 4] + `ke` ← P3 #24 (207.2°) `kedar` [start 1–2 of 4] + `eedy` ← P1 #27 (123.0°) `dshdy` [end 3–6 of 6, item read as `dseedy`] | 40×; decompositions with the fewest pieces: 8 |
| `tedy` | 2 | `te` ← P3 #22 (181.9°) `tchor` [start 1–2 of 5] + `dy` ← P1 #35 (182.7°) `karody` [end 4–5 of 5] | 40×; decompositions with the fewest pieces: 2 |
| `chedaiin` | 1 | `eeedaiin` ← P3 #16 (102.4°) `chedaiin` [whole] | 39×; decompositions with the fewest pieces: 1 |
| `chos` | 2 | `ee` ← P1 #46 (258.7°) `shkeal` [start 1–2 of 6, item read as `eeskeal`] + `os` ← P1 #3 (323.5°) `soeos` [end 4–5 of 5] | 39×; decompositions with the fewest pieces: 3; s `r`↔`s`: 1 pieces (`eeor` ← P3 #22 (181.9°) `tchor` [end 2–5 of 5]) |
| `choty` | 2 | `ee` ← P1 #46 (258.7°) `shkeal` [start 1–2 of 6, item read as `eeskeal`] + `oty` ← P1 #29 (143.8°) `oty` [whole] | 39×; decompositions with the fewest pieces: 2 |
| `lkeey` | 2 | `lk` ← P3 #10 (32.1°) `lkeeol` [start 1–2 of 6] + `eey` ← P3 #3 (329.3°) `ofchey` [end 4–6 of 6] | 39×; decompositions with the fewest pieces: 4 |
| `lor` | 2 | `l` ← P1 #10 (9.4°) `l` [whole] + `or` ← S (224.0°) `ocfhor` [end 5–6 of 6, item read as `ofeeor`] | 39×; decompositions with the fewest pieces: 1; impossible without letters |
| `olchedy` | 3 | `ol` ← P1 #19 (61.8°) `ofol` [end 3–4 of 4] + `ee` ← P3 #16 (102.4°) `chedaiin` [start 1–2 of 5] + `edy` ← P1 #27 (123.0°) `dshdy` [end 4–6 of 6, item read as `dseedy`] | 39×; decompositions with the fewest pieces: 4 |
| `ytaiin` | 2 | `yt` ← P1 #22 (89.5°) `yty` [start 1–2 of 3] + `aiin` ← P4 #6 (337.1°) `aiin` [whole] | 39×; decompositions with the fewest pieces: 1 |
| `chees` | 1 | `eeees` ← P1 #9 (357.8°) `soefchees` [end 5–9 of 9] | 38×; decompositions with the fewest pieces: 1 |
| `lol` | 2 | `l` ← P1 #10 (9.4°) `l` [whole] + `ol` ← P3 #10 (32.1°) `lkeeol` [end 5–6 of 6] | 38×; decompositions with the fewest pieces: 1; impossible without letters |
| `olkeey` | 2 | `ol` ← P1 #19 (61.8°) `ofol` [end 3–4 of 4] + `keey` ← P1 #38 (202.3°) `okeey` [end 2–5 of 5] | 38×; decompositions with the fewest pieces: 4 |
| `cheos` | 2 | `ee` ← P1 #46 (258.7°) `shkeal` [start 1–2 of 6, item read as `eeskeal`] + `eos` ← P1 #3 (323.5°) `soeos` [end 3–5 of 5] | 37×; decompositions with the fewest pieces: 2 |
| `kol` | 2 | `k` ← P1 #49 (284.6°) `k` [whole] + `ol` ← S (196.0°) `olkeedal` [start 1–2 of 7] | 37×; decompositions with the fewest pieces: 1; impossible without letters |
| `lkeedy` | 2 | `lk` ← P3 #10 (32.1°) `lkeeol` [start 1–2 of 6] + `eedy` ← P1 #27 (123.0°) `dshdy` [end 3–6 of 6, item read as `dseedy`] | 37×; decompositions with the fewest pieces: 4 |
| `okeody` | 2 | `ok` ← P1 #6 (343.6°) `okees` [start 1–2 of 5] + `eody` ← P4 #32 (248.8°) `oteeody` [end 4–7 of 7] | 37×; decompositions with the fewest pieces: 2 |
| `oteol` | 2 | `ot` ← P1 #26 (114.1°) `otey` [start 1–2 of 4] + `eol` ← P3 #10 (32.1°) `lkeeol` [end 4–6 of 6] | 37×; decompositions with the fewest pieces: 2 |
| `sy` | 2 | `s` ← P1 #23 (96.2°) `s` [whole] + `y` ← P3 #15 (96.3°) `y` [whole] | 37×; decompositions with the fewest pieces: 1; impossible without letters |
| `kchy` | 1 | `keey` ← P1 #38 (202.3°) `okeey` [end 2–5 of 5] | 36×; decompositions with the fewest pieces: 1 |
| `oiin` | 3 | `o` ← P1 #7 (351.2°) `o` [whole] + `i` ← not on the wheel + `n` ← not on the wheel | 36×; decompositions with the fewest pieces: 1; impossible without letters |
| `pchedy` | 2 | `pe` ← P1 #30 (148.3°) `pchchy` [start 1–2 of 6] + `eedy` ← P1 #27 (123.0°) `dshdy` [end 3–6 of 6, item read as `dseedy`] | 36×; decompositions with the fewest pieces: 3 |
| `ykar` | 2 | `y` ← P1 #24 (100.2°) `y` [whole] + `kar` ← P1 #35 (182.7°) `karody` [start 1–2 of 5] | 36×; decompositions with the fewest pieces: 1; impossible without letters |
| `ckhy` | 1 | `eeky` ← P4 #31 (228.8°) `sheky` [end 3–6 of 6, item read as `seeeky`] | 35×; reading `ckh→eek`; decompositions with the fewest pieces: 2 |
| `okor` | 2 | `ok` ← P1 #6 (343.6°) `okees` [start 1–2 of 5] + `or` ← S (224.0°) `ocfhor` [end 5–6 of 6, item read as `ofeeor`] | 35×; decompositions with the fewest pieces: 1 |
| `otchedy` | 2 | `ote` ← P1 #26 (114.1°) `otey` [start 1–3 of 4] + `eedy` ← P1 #27 (123.0°) `dshdy` [end 3–6 of 6, item read as `dseedy`] | 35×; decompositions with the fewest pieces: 2 |
| `chedar` | 2 | `eee` ← P3 #16 (102.4°) `chedaiin` [start 1–3 of 5] + `dar` ← P4 #28 (160.6°) `dar` [whole] | 34×; decompositions with the fewest pieces: 3 |
| `dshedy` | 2 | `dde` ← P1 #27 (123.0°) `dshdy` [start 1–3 of 6, item read as `ddeedy`] + `eedy` ← P1 #27 (123.0°) `dshdy` [end 3–6 of 6, item read as `dseedy`] | 34×; reading `sh→dee`; decompositions with the fewest pieces: 24 |
| `lkain` | 2 | `lk` ← P3 #10 (32.1°) `lkeeol` [start 1–2 of 6] + `ain` ← not on the wheel | 34×; decompositions with the fewest pieces: 1; impossible without letters |
| `olkain` | 2 | `olk` ← S (196.0°) `olkeedal` [start 1–3 of 7] + `ain` ← not on the wheel | 34×; decompositions with the fewest pieces: 1; impossible without letters |
| `oraiin` | 2 | `or` ← P3 #22 (181.9°) `tchor` [end 4–5 of 5] + `aiin` ← P3 #28 (256.1°) `aiin` [whole] | 34×; decompositions with the fewest pieces: 1 |
| `shar` | 2 | `dee` ← P1 #27 (123.0°) `dshdy` [start 1–3 of 6, item read as `deesdy`] + `ar` ← P4 #19 (85.9°) `ar` [whole] | 34×; reading `sh→dee`; decompositions with the fewest pieces: 18 |
| `sheky` | 1 | `deeeky` ← P4 #31 (228.8°) `sheky` [whole, item read as `deeeky`] | 34×; reading `sh→dee`; decompositions with the fewest pieces: 9 |
| `tchedy` | 2 | `te` ← P3 #22 (181.9°) `tchor` [start 1–2 of 5] + `eedy` ← P1 #27 (123.0°) `dshdy` [end 3–6 of 6, item read as `dseedy`] | 34×; decompositions with the fewest pieces: 2 |
| `okam` | 2 | `ok` ← P1 #6 (343.6°) `okees` [start 1–2 of 5] + `am` ← P1 #17 (43.8°) `rkedam` [end 5 of 5] | 33×; decompositions with the fewest pieces: 1; impossible without letters |
| `os` | 1 | `os` ← P1 #3 (323.5°) `soeos` [end 4–5 of 5] | 33×; decompositions with the fewest pieces: 1 |
| `otchdy` | 2 | `ot` ← P1 #26 (114.1°) `otey` [start 1–2 of 4] + `eedy` ← P1 #27 (123.0°) `dshdy` [end 3–6 of 6, item read as `dseedy`] | 33×; decompositions with the fewest pieces: 3 |
| `otchey` | 2 | `ot` ← P1 #26 (114.1°) `otey` [start 1–2 of 4] + `eeey` ← P1 #30 (148.3°) `pchchy` [end 3–6 of 6] | 33×; decompositions with the fewest pieces: 3 |
| `qokeody` | 2 | `qok` ← P1 #40 (222.3°) `qokar` [start 1–3 of 4] + `eody` ← P4 #32 (248.8°) `oteeody` [end 4–7 of 7] | 33×; decompositions with the fewest pieces: 1 |
| `sheckhy` | 2 | `ee` ← P1 #46 (258.7°) `shkeal` [start 1–2 of 6, item read as `eeskeal`] + `deeeky` ← P4 #31 (228.8°) `sheky` [whole, item read as `deeeky`] | 33×; reading `sh→eed`, `ckh→eek`; decompositions with the fewest pieces: 39 |
| `okchey` | 2 | `ok` ← P1 #6 (343.6°) `okees` [start 1–2 of 5] + `eeey` ← P3 #3 (329.3°) `ofchey` [end 3–6 of 6] | 32×; decompositions with the fewest pieces: 3 |
| `qokor` | 2 | `qok` ← P1 #40 (222.3°) `qokar` [start 1–3 of 4] + `or` ← S (224.0°) `ocfhor` [end 5–6 of 6, item read as `ofeeor`] | 32×; decompositions with the fewest pieces: 1 |
| `shcthy` | 2 | `de` ← P1 #14 (30.2°) `defo` [start 1–2 of 4] + `eeety` ← P3 #18 (130.9°) `chety` [whole] | 32×; reading `sh→dee`, `cth→eet`; decompositions with the fewest pieces: 33 |
| `ykeedy` | 3 | `y` ← P1 #24 (100.2°) `y` [whole] + `ke` ← P3 #24 (207.2°) `kedar` [start 1–2 of 4] + `edy` ← P1 #27 (123.0°) `dshdy` [end 4–6 of 6, item read as `dseedy`] | 32×; decompositions with the fewest pieces: 4; impossible without letters; backwards: 2 pieces (`yk` ← P4 #31 (228.8°) `sheky` [backwards, end 5–6 of 6, item read as `seeeky`] + `eedy` ← P1 #27 (123.0°) `dshdy` [end 3–6 of 6, item read as `dseedy`]) |
| `chckhey` | 2 | `eee` ← P3 #16 (102.4°) `chedaiin` [start 1–3 of 5] + `keey` ← P1 #38 (202.3°) `okeey` [end 2–5 of 5] | 31×; reading `ckh→eke`; decompositions with the fewest pieces: 5 |
| `daly` | 1 | `daly` ← S (255.0°) `otardaly` [end 4–6 of 6] | 31×; decompositions with the fewest pieces: 1 |
| `ky` | 1 | `ky` ← P4 #31 (228.8°) `sheky` [end 5–6 of 6, item read as `seeeky`] | 31×; decompositions with the fewest pieces: 1 |
| `okchy` | 1 | `okeey` ← P1 #38 (202.3°) `okeey` [whole] | 31×; decompositions with the fewest pieces: 1 |
| `olkaiin` | 2 | `olk` ← S (196.0°) `olkeedal` [start 1–3 of 7] + `aiin` ← P3 #28 (256.1°) `aiin` [whole] | 31×; decompositions with the fewest pieces: 1 |
| `qopchedy` | 3 | `qo` ← P1 #40 (222.3°) `qokar` [start 1–2 of 4] + `pe` ← P1 #30 (148.3°) `pchchy` [start 1–2 of 6] + `eedy` ← P1 #27 (123.0°) `dshdy` [end 3–6 of 6, item read as `dseedy`] | 31×; decompositions with the fewest pieces: 3 |
| `yteey` | 2 | `yt` ← P1 #22 (89.5°) `yty` [start 1–2 of 3] + `eey` ← P1 #30 (148.3°) `pchchy` [end 4–6 of 6] | 31×; decompositions with the fewest pieces: 1 |
| `cheal` | 2 | `ee` ← P1 #46 (258.7°) `shkeal` [start 1–2 of 6, item read as `eeskeal`] + `eal` ← P1 #46 (258.7°) `shkeal` [end 5–6 of 6, item read as `seekeal`] | 30×; decompositions with the fewest pieces: 2 |
| `checthy` | 2 | `ee` ← P1 #46 (258.7°) `shkeal` [start 1–2 of 6, item read as `eeskeal`] + `eeety` ← P3 #18 (130.9°) `chety` [whole] | 30×; reading `cth→eet`; decompositions with the fewest pieces: 5 |
| `chl` | 1 | `eel` ← S (135.0°) `okeely` [inside 3–5 of 6] | 30×; decompositions with the fewest pieces: 1 |

## Geometry of the pieces

For each piece of the first decomposition: where the item lies and what is around it. ¼ = quarter of the row (boundaries in the gaps between copies of the row), from line = degrees clockwise from the start of the first quarter, row = nearest sign of the row of seventeen (place/quarter), before / after = neighbouring items of the same ring, outward / inward = item on the same ray one ring farther from the centre / closer to the centre (– = gap), marks = nearest group of marks before and after on the same ring, beak = nearest `v`, relation = how the piece lies relative to the piece before it (Δ° clockwise, Δ places of the row).

### `daiin`

| piece | from | part | angle | ¼ / from line | row | before / after | outward / inward | marks before / after | beak | relation to previous |
|---|---|---|---|---|---|---|---|---|---|---|
| `daiin` | P3 #1 (305.6°) `daiin` (3 places) | whole | 305.6°–314.8° | 1 / 5.9° | `o` 1/1 | `v` / `otey` | `o` `l` / `v` `l` | – / `o d` +52.5° | P1 `v` -1.1° |  |

### `ol`

| piece | from | part | angle | ¼ / from line | row | before / after | outward / inward | marks before / after | beak | relation to previous |
|---|---|---|---|---|---|---|---|---|---|---|
| `ol` | P1 #19 (61.8°) `ofol` (3 places) | end 3–4 of 4 | 61.8°–67.2° | 2 / 120.2° | `v` 5/2 | `sh` / `sar` | – / `r` `v` | `sh` -7.6° / `s y` +36.6° | P2 `v` +0.7° |  |

### `chedy`

| piece | from | part | angle | ¼ / from line | row | before / after | outward / inward | marks before / after | beak | relation to previous |
|---|---|---|---|---|---|---|---|---|---|---|
| `ee` | P1 #46 (258.7°) `shkeal` (83 places) | start 1–2 of 6, item read as `eeskeal` | 258.7°–268.1° | 4 / 319.1° | `169v` 10/4 | `l` / `dydas` | – / `169v` `t` | `d o l` -11.1° / `o k` +22.6° | P2 `169v` -2.8° |  |
| `edy` | P1 #27 (123.0°) `dshdy` (6 places) | end 4–6 of 6, item read as `dseedy` | 123.0°–130.3° | 2 / 182.4° | `e` 16/2 | `otey` / `dkals` | – / `e` `172` | `s y` -25.6° / `a r` +36.8° | P2 `v` +28.4° | by -19 items, -136.8°, -28 row places |

### `aiin`

| piece | from | part | angle | ¼ / from line | row | before / after | outward / inward | marks before / after | beak | relation to previous |
|---|---|---|---|---|---|---|---|---|---|---|
| `aiin` | P3 #28 (256.1°) `aiin` (7 places) | whole | 256.1°–264.7° | 4 / 316.1° | `169v` 10/4 | `daiin` / `otal` | `p` `169v` `t` / `oteeody` | `172` -25.2° / `v` +33.6° | P2 `169v` +0.2° |  |

### `shedy`

| piece | from | part | angle | ¼ / from line | row | before / after | outward / inward | marks before / after | beak | relation to previous |
|---|---|---|---|---|---|---|---|---|---|---|
| `de` | P1 #14 (30.2°) `defo` (25 places) | start 1–2 of 4 | 30.2°–35.1° | 1 / 88.4° | `e` 16/1 | `okey` / `f` | – / `y` `e` | `l m` -19.9° / `f o` +8.4° | P2 `v` +32.5° |  |
| `eedy` | P1 #27 (123.0°) `dshdy` (3 places) | end 3–6 of 6, item read as `dseedy` | 123.0°–130.3° | 2 / 182.4° | `e` 16/2 | `otey` / `dkals` | – / `e` `172` | `s y` -25.6° / `a r` +36.8° | P2 `v` +28.4° | by +13 items, +94.0°, +17 row places, same row place in another quadrant |

### `ar`

| piece | from | part | angle | ¼ / from line | row | before / after | outward / inward | marks before / after | beak | relation to previous |
|---|---|---|---|---|---|---|---|---|---|---|
| `ar` | P4 #19 (85.9°) `ar` (20 places) | whole | 85.9°–93.3° | 2 / 145.3° | `169v` 10/2 | `171` / `o` | `aros` `s` / – | `d 170 e f s y l k x l r 171` -51.4° / `o r y t l s d y` +38.8° | P2 `169v` +0.7° |  |

### `chol`

| piece | from | part | angle | ¼ / from line | row | before / after | outward / inward | marks before / after | beak | relation to previous |
|---|---|---|---|---|---|---|---|---|---|---|
| `eeol` | P3 #10 (32.1°) `lkeeol` | end 3–6 of 6 | 32.1°–45.9° | 1 / 94.7° | `172` 17/1 | `o` / `dkedar` | `e` `172` / `y` `l` `k` | `l o` -11.3° / `yf` +31.9° | P2 `v` +26.2° |  |

### `or`

| piece | from | part | angle | ¼ / from line | row | before / after | outward / inward | marks before / after | beak | relation to previous |
|---|---|---|---|---|---|---|---|---|---|---|
| `or` | P3 #22 (181.9°) `tchor` (4 places) | end 4–5 of 5 | 181.9°–196.2° | 3 / 244.8° | `r` 12/3 | `vo` / `sh` | `169v` `t` `r` `170` / `teodar` | `vo` -12.7° / `sh` +12.1° | P1 `v` +7.3° |  |

### `chey`

| piece | from | part | angle | ¼ / from line | row | before / after | outward / inward | marks before / after | beak | relation to previous |
|---|---|---|---|---|---|---|---|---|---|---|
| `eeey` | P1 #30 (148.3°) `pchchy` (2 places) | end 3–6 of 6 | 148.3°–156.2° | 3 / 208.0° | `r` 4/3 | `oty` / `a` | – / `r` `v` | `s y` -51.2° / `a r` +11.1° | P2 `v` +2.7° |  |

### `s`

| piece | from | part | angle | ¼ / from line | row | before / after | outward / inward | marks before / after | beak | relation to previous |
|---|---|---|---|---|---|---|---|---|---|---|
| `s` | P1 #23 (96.2°) `s` (49 places) | whole | 96.2°–98.8° | 2 / 153.2° | `t` 11/2 | `yty` / `y` | – / `t` `r` | `sh` -40.6° / `y` +3.5° | P2 `169v` -7.2° |  |

### `dar`

| piece | from | part | angle | ¼ / from line | row | before / after | outward / inward | marks before / after | beak | relation to previous |
|---|---|---|---|---|---|---|---|---|---|---|
| `dar` | P4 #28 (160.6°) `dar` (7 places) | whole | 160.6°–172.4° | 3 / 222.2° | `k` 7/3 | `y` / `teodar` | `deeodal` / – | `o r y t l s d y` -38.1° / `x s l` +115.5° | P3 `vo` +9.8° |  |

### `qokeedy`

| piece | from | part | angle | ¼ / from line | row | before / after | outward / inward | marks before / after | beak | relation to previous |
|---|---|---|---|---|---|---|---|---|---|---|
| `qok` | P1 #40 (222.3°) `qokar` | start 1–3 of 4 | 222.3°–231.4° | 4 / 282.6° | `d` 3/4 | `daram` / `okal` | – / `l` `d` `r` | `v r` -27.6° / `d o l` +25.4° | P2 `v` +8.6° |  |
| `eedy` | P1 #27 (123.0°) `dshdy` (3 places) | end 3–6 of 6, item read as `dseedy` | 123.0°–130.3° | 2 / 182.4° | `e` 16/2 | `otey` / `dkals` | – / `e` `172` | `s y` -25.6° / `a r` +36.8° | P2 `v` +28.4° | by -13 items, -100.2°, -21 row places |

### `qokeey`

| piece | from | part | angle | ¼ / from line | row | before / after | outward / inward | marks before / after | beak | relation to previous |
|---|---|---|---|---|---|---|---|---|---|---|
| `qo` | P1 #40 (222.3°) `qokar` | start 1–2 of 4 | 222.3°–231.4° | 4 / 282.6° | `d` 3/4 | `daram` / `okal` | – / `l` `d` `r` | `v r` -27.6° / `d o l` +25.4° | P2 `v` +8.6° |  |
| `keey` | P1 #38 (202.3°) `okeey` | end 2–5 of 5 | 202.3°–209.3° | 3 / 261.5° | `y` 15/3 | `r` / `daram` | – / `171` `y` | `v r` -6.5° / `d o l` +46.5° | P1 `v` -9.5° | by -2 items, -21.1°, -5 row places |

### `y`

| piece | from | part | angle | ¼ / from line | row | before / after | outward / inward | marks before / after | beak | relation to previous |
|---|---|---|---|---|---|---|---|---|---|---|
| `y` | P1 #24 (100.2°) `y` (46 places) | whole | 100.2°–101.9° | 2 / 156.8° | `r` 12/2 | `s` / `daiir` | – / `r` | `s` -3.6° / `a r` +62.4° | P2 `169v` -10.8° |  |

### `qokain`

| piece | from | part | angle | ¼ / from line | row | before / after | outward / inward | marks before / after | beak | relation to previous |
|---|---|---|---|---|---|---|---|---|---|---|
| `qok` | P1 #40 (222.3°) `qokar` | start 1–3 of 4 | 222.3°–231.4° | 4 / 282.6° | `d` 3/4 | `daram` / `okal` | – / `l` `d` `r` | `v r` -27.6° / `d o l` +25.4° | P2 `v` +8.6° |  |
| `ain` | not on the wheel | | | | | | | | | |

### `shey`

| piece | from | part | angle | ¼ / from line | row | before / after | outward / inward | marks before / after | beak | relation to previous |
|---|---|---|---|---|---|---|---|---|---|---|
| `de` | P1 #14 (30.2°) `defo` (25 places) | start 1–2 of 4 | 30.2°–35.1° | 1 / 88.4° | `e` 16/1 | `okey` / `f` | – / `y` `e` | `l m` -19.9° / `f o` +8.4° | P2 `v` +32.5° |  |
| `eey` | P3 #3 (329.3°) `ofchey` (3 places) | end 4–6 of 6 | 329.3°–341.9° | 1 / 31.3° | `x` 6/1 | `otey` / `shes` | `v` `x` `k` / `m` `aiin` | – / `o d` +27.1° | P1 `vs` -1.2° | other ring, -57.1°, -10 row places |

### `qokedy`

| piece | from | part | angle | ¼ / from line | row | before / after | outward / inward | marks before / after | beak | relation to previous |
|---|---|---|---|---|---|---|---|---|---|---|
| `qok` | P1 #40 (222.3°) `qokar` | start 1–3 of 4 | 222.3°–231.4° | 4 / 282.6° | `d` 3/4 | `daram` / `okal` | – / `l` `d` `r` | `v r` -27.6° / `d o l` +25.4° | P2 `v` +8.6° |  |
| `edy` | P1 #27 (123.0°) `dshdy` (6 places) | end 4–6 of 6, item read as `dseedy` | 123.0°–130.3° | 2 / 182.4° | `e` 16/2 | `otey` / `dkals` | – / `e` `172` | `s y` -25.6° / `a r` +36.8° | P2 `v` +28.4° | by -13 items, -100.2°, -21 row places |

### `dy`

| piece | from | part | angle | ¼ / from line | row | before / after | outward / inward | marks before / after | beak | relation to previous |
|---|---|---|---|---|---|---|---|---|---|---|
| `dy` | P1 #27 (123.0°) `dshdy` (13 places) | end 5–6 of 6, item read as `dseedy` | 123.0°–130.3° | 2 / 182.4° | `e` 16/2 | `otey` / `dkals` | – / `e` `172` | `s y` -25.6° / `a r` +36.8° | P2 `v` +28.4° |  |

### `qokaiin`

| piece | from | part | angle | ¼ / from line | row | before / after | outward / inward | marks before / after | beak | relation to previous |
|---|---|---|---|---|---|---|---|---|---|---|
| `qok` | P1 #40 (222.3°) `qokar` | start 1–3 of 4 | 222.3°–231.4° | 4 / 282.6° | `d` 3/4 | `daram` / `okal` | – / `l` `d` `r` | `v r` -27.6° / `d o l` +25.4° | P2 `v` +8.6° |  |
| `aiin` | P3 #28 (256.1°) `aiin` (7 places) | whole | 256.1°–264.7° | 4 / 316.1° | `169v` 10/4 | `daiin` / `otal` | `p` `169v` `t` / `oteeody` | `172` -25.2° / `v` +33.6° | P2 `169v` +0.2° | other ring, +33.5°, +7 row places |

### `al`

| piece | from | part | angle | ¼ / from line | row | before / after | outward / inward | marks before / after | beak | relation to previous |
|---|---|---|---|---|---|---|---|---|---|---|
| `al` | V (317.0°) `dairal` (24 places) | end 3 of 3 | 317.0°–317.0° | 1 / 12.7° | `d` 3/1 | – / – | – / `saly` | – / – | P1 `v` -7.8° |  |

### `dal`

| piece | from | part | angle | ¼ / from line | row | before / after | outward / inward | marks before / after | beak | relation to previous |
|---|---|---|---|---|---|---|---|---|---|---|
| `dal` | P1 #34 (176.6°) `dal` (7 places) | whole | 176.6°–180.7° | 3 / 234.4° | `169v` 10/3 | `opaiin` / `karody` | – / `p` `169v` | `a r` -15.2° / `v r` +20.7° | P2 `169v` +2.1° |  |

### `okaiin`

| piece | from | part | angle | ¼ / from line | row | before / after | outward / inward | marks before / after | beak | relation to previous |
|---|---|---|---|---|---|---|---|---|---|---|
| `ok` | P1 #6 (343.6°) `okees` (9 places) | start 1–2 of 5 | 343.6°–350.1° | 1 / 42.6° | `m` 8/1 | `ar` / `o` | – / `m` `f` | `vs ar` -7.3° / `o d` +7.8° | P2 `169v` +9.8° |  |
| `aiin` | P4 #6 (337.1°) `aiin` (7 places) | whole | 337.1°–348.4° | 1 / 38.5° | `k` 7/1 | `m` / `d` | `ofchey` `shes` / – | `o v l r m` -27.5° / `d 170 e f s y l k x l r 171` +55.4° | P1 `vs` -8.3° | other ring, same ray, -4.1°, -1 row place |

### `dain`

| piece | from | part | angle | ¼ / from line | row | before / after | outward / inward | marks before / after | beak | relation to previous |
|---|---|---|---|---|---|---|---|---|---|---|
| `d` | P1 #8 (353.9°) `d` (80 places) | whole | 353.9°–355.4° | 1 / 50.4° | `169v` 10/1 | `o` / `soefchees` | – / `169v` | `o` -2.8° / `l m` +18.1° | P2 `169v` +2.0° |  |
| `ain` | not on the wheel | | | | | | | | | |

### `chor`

| piece | from | part | angle | ¼ / from line | row | before / after | outward / inward | marks before / after | beak | relation to previous |
|---|---|---|---|---|---|---|---|---|---|---|
| `eeor` | P3 #22 (181.9°) `tchor` (2 places) | end 2–5 of 5 | 181.9°–196.2° | 3 / 244.8° | `r` 12/3 | `vo` / `sh` | `169v` `t` `r` `170` / `teodar` | `vo` -12.7° / `sh` +12.1° | P1 `v` +7.3° |  |

### `o`

| piece | from | part | angle | ¼ / from line | row | before / after | outward / inward | marks before / after | beak | relation to previous |
|---|---|---|---|---|---|---|---|---|---|---|
| `o` | P1 #7 (351.2°) `o` (58 places) | whole | 351.2°–352.5° | 1 / 47.6° | `f` 9/1 | `okees` / `d` | – / `f` | `vs ar` -12.3° / `d` +2.8° | P2 `169v` +4.8° |  |

### `qokal`

| piece | from | part | angle | ¼ / from line | row | before / after | outward / inward | marks before / after | beak | relation to previous |
|---|---|---|---|---|---|---|---|---|---|---|
| `qo` | P1 #40 (222.3°) `qokar` | start 1–2 of 4 | 222.3°–231.4° | 4 / 282.6° | `d` 3/4 | `daram` / `okal` | – / `l` `d` `r` | `v r` -27.6° / `d o l` +25.4° | P2 `v` +8.6° |  |
| `kal` | P1 #41 (233.3°) `okal` (4 places) | end 2–3 of 3 | 233.3°–239.1° | 4 / 291.9° | `v` 5/4 | `qokar` / `okal` | – / `v` `x` | `v r` -36.9° / `d o l` +16.0° | P2 `v` -0.7° | neighbouring item, +9.3°, +2 row places |

### `l`

| piece | from | part | angle | ¼ / from line | row | before / after | outward / inward | marks before / after | beak | relation to previous |
|---|---|---|---|---|---|---|---|---|---|---|
| `l` | P1 #10 (9.4°) `l` (18 places) | whole | 9.4°–11.1° | 1 / 66.0° | `r` 12/1 | `soefchees` / `m` | – / `r` | `o d` -15.6° / `m` +2.5° | P2 `169v` -13.6° |  |

### `shol`

| piece | from | part | angle | ¼ / from line | row | before / after | outward / inward | marks before / after | beak | relation to previous |
|---|---|---|---|---|---|---|---|---|---|---|
| `de` | P1 #14 (30.2°) `defo` (25 places) | start 1–2 of 4 | 30.2°–35.1° | 1 / 88.4° | `e` 16/1 | `okey` / `f` | – / `y` `e` | `l m` -19.9° / `f o` +8.4° | P2 `v` +32.5° |  |
| `eol` | P3 #10 (32.1°) `lkeeol` | end 4–6 of 6 | 32.1°–45.9° | 1 / 94.7° | `172` 17/1 | `o` / `dkedar` | `e` `172` / `y` `l` `k` | `l o` -11.3° / `yf` +31.9° | P2 `v` +26.2° | other ring, same ray, +6.3°, +1 row place |

### `cheey`

| piece | from | part | angle | ¼ / from line | row | before / after | outward / inward | marks before / after | beak | relation to previous |
|---|---|---|---|---|---|---|---|---|---|---|
| `eeeey` | P1 #30 (148.3°) `pchchy` | end 2–6 of 6 | 148.3°–156.2° | 3 / 208.0° | `r` 4/3 | `oty` / `a` | – / `r` `v` | `s y` -51.2° / `a r` +11.1° | P2 `v` +2.7° |  |

### `okeey`

| piece | from | part | angle | ¼ / from line | row | before / after | outward / inward | marks before / after | beak | relation to previous |
|---|---|---|---|---|---|---|---|---|---|---|
| `okeey` | P1 #38 (202.3°) `okeey` | whole | 202.3°–209.3° | 3 / 261.5° | `y` 15/3 | `r` / `daram` | – / `171` `y` | `v r` -6.5° / `d o l` +46.5° | P1 `v` -9.5° |  |

### `cheol`

| piece | from | part | angle | ¼ / from line | row | before / after | outward / inward | marks before / after | beak | relation to previous |
|---|---|---|---|---|---|---|---|---|---|---|
| `ee` | P1 #46 (258.7°) `shkeal` (83 places) | start 1–2 of 6, item read as `eeskeal` | 258.7°–268.1° | 4 / 319.1° | `169v` 10/4 | `l` / `dydas` | – / `169v` `t` | `d o l` -11.1° / `o k` +22.6° | P2 `169v` -2.8° |  |
| `eol` | P3 #10 (32.1°) `lkeeol` | end 4–6 of 6 | 32.1°–45.9° | 1 / 94.7° | `172` 17/1 | `o` / `dkedar` | `e` `172` / `y` `l` `k` | `l o` -11.3° / `yf` +31.9° | P2 `v` +26.2° | other ring, +135.6°, +24 row places |

### `r`

| piece | from | part | angle | ¼ / from line | row | before / after | outward / inward | marks before / after | beak | relation to previous |
|---|---|---|---|---|---|---|---|---|---|---|
| `r` | P1 #32 (162.7°) `r` (48 places) | whole | 162.7°–164.2° | 3 / 219.2° | `k` 7/3 | `a` / `opaiin` | – / – | `a` -4.0° / `v r` +35.9° | P2 `v` -8.4° |  |

### `otedy`

| piece | from | part | angle | ¼ / from line | row | before / after | outward / inward | marks before / after | beak | relation to previous |
|---|---|---|---|---|---|---|---|---|---|---|
| `ot` | P1 #26 (114.1°) `otey` (8 places) | start 1–2 of 4 | 114.1°–119.9° | 2 / 172.7° | `171` 14/2 | `daiir` / `dshdy` | – / `171` `y` | `s y` -15.9° / `a r` +46.4° | P2 `169v` -26.7° |  |
| `edy` | P1 #27 (123.0°) `dshdy` (6 places) | end 4–6 of 6, item read as `dseedy` | 123.0°–130.3° | 2 / 182.4° | `e` 16/2 | `otey` / `dkals` | – / `e` `172` | `s y` -25.6° / `a r` +36.8° | P2 `v` +28.4° | neighbouring item, +9.7°, +2 row places |

### `chy`

| piece | from | part | angle | ¼ / from line | row | before / after | outward / inward | marks before / after | beak | relation to previous |
|---|---|---|---|---|---|---|---|---|---|---|
| `eey` | P1 #30 (148.3°) `pchchy` (3 places) | end 4–6 of 6 | 148.3°–156.2° | 3 / 208.0° | `r` 4/3 | `oty` / `a` | – / `r` `v` | `s y` -51.2° / `a r` +11.1° | P2 `v` +2.7° |  |

### `qokar`

| piece | from | part | angle | ¼ / from line | row | before / after | outward / inward | marks before / after | beak | relation to previous |
|---|---|---|---|---|---|---|---|---|---|---|
| `qokar` | P1 #40 (222.3°) `qokar` | whole | 222.3°–231.4° | 4 / 282.6° | `d` 3/4 | `daram` / `okal` | – / `l` `d` `r` | `v r` -27.6° / `d o l` +25.4° | P2 `v` +8.6° |  |

### `okal`

| piece | from | part | angle | ¼ / from line | row | before / after | outward / inward | marks before / after | beak | relation to previous |
|---|---|---|---|---|---|---|---|---|---|---|
| `okal` | P1 #41 (233.3°) `okal` (2 places) | whole | 233.3°–239.1° | 4 / 291.9° | `v` 5/4 | `qokar` / `okal` | – / `v` `x` | `v r` -36.9° / `d o l` +16.0° | P2 `v` -0.7° |  |

### `otaiin`

| piece | from | part | angle | ¼ / from line | row | before / after | outward / inward | marks before / after | beak | relation to previous |
|---|---|---|---|---|---|---|---|---|---|---|
| `ot` | P1 #26 (114.1°) `otey` (8 places) | start 1–2 of 4 | 114.1°–119.9° | 2 / 172.7° | `171` 14/2 | `daiir` / `dshdy` | – / `171` `y` | `s y` -15.9° / `a r` +46.4° | P2 `169v` -26.7° |  |
| `aiin` | P4 #6 (337.1°) `aiin` (7 places) | whole | 337.1°–348.4° | 1 / 38.5° | `k` 7/1 | `m` / `d` | `ofchey` `shes` / – | `o v l r m` -27.5° / `d 170 e f s y l k x l r 171` +55.4° | P1 `vs` -8.3° | other ring, -134.2°, -24 row places |

### `otar`

| piece | from | part | angle | ¼ / from line | row | before / after | outward / inward | marks before / after | beak | relation to previous |
|---|---|---|---|---|---|---|---|---|---|---|
| `otar` | S (255.0°) `otardaly` | start 1–3 of 6 | 255.0°–306.0° | 4 / 336.2° | `170` 13/4 | – / – | `o` `v` `oteeody` `x` `s` `l` / – | – / – | P3 `v` +13.5° |  |

### `sheey`

| piece | from | part | angle | ¼ / from line | row | before / after | outward / inward | marks before / after | beak | relation to previous |
|---|---|---|---|---|---|---|---|---|---|---|
| `de` | P1 #14 (30.2°) `defo` (25 places) | start 1–2 of 4 | 30.2°–35.1° | 1 / 88.4° | `e` 16/1 | `okey` / `f` | – / `y` `e` | `l m` -19.9° / `f o` +8.4° | P2 `v` +32.5° |  |
| `eeey` | P3 #3 (329.3°) `ofchey` (2 places) | end 3–6 of 6 | 329.3°–341.9° | 1 / 31.3° | `x` 6/1 | `otey` / `shes` | `v` `x` `k` / `m` `aiin` | – / `o d` +27.1° | P1 `vs` -1.2° | other ring, -57.1°, -10 row places |

### `chdy`

| piece | from | part | angle | ¼ / from line | row | before / after | outward / inward | marks before / after | beak | relation to previous |
|---|---|---|---|---|---|---|---|---|---|---|
| `eedy` | P1 #27 (123.0°) `dshdy` (3 places) | end 3–6 of 6, item read as `dseedy` | 123.0°–130.3° | 2 / 182.4° | `e` 16/2 | `otey` / `dkals` | – / `e` `172` | `s y` -25.6° / `a r` +36.8° | P2 `v` +28.4° |  |

### `qoky`

| piece | from | part | angle | ¼ / from line | row | before / after | outward / inward | marks before / after | beak | relation to previous |
|---|---|---|---|---|---|---|---|---|---|---|
| `qo` | P1 #40 (222.3°) `qokar` | start 1–2 of 4 | 222.3°–231.4° | 4 / 282.6° | `d` 3/4 | `daram` / `okal` | – / `l` `d` `r` | `v r` -27.6° / `d o l` +25.4° | P2 `v` +8.6° |  |
| `ky` | P4 #31 (228.8°) `sheky` (9 places) | end 5–6 of 6, item read as `seeeky` | 228.8°–243.8° | 4 / 292.1° | `v` 5/4 | `otodal` / `oteeody` | `dal` `172` `daiin` / – | `o r y t l s d y` -107.9° / `x s l` +45.6° | P2 `v` -0.8° | other ring, same ray, +9.5°, +2 row places |

### `oteey`

| piece | from | part | angle | ¼ / from line | row | before / after | outward / inward | marks before / after | beak | relation to previous |
|---|---|---|---|---|---|---|---|---|---|---|
| `ot` | P1 #26 (114.1°) `otey` (8 places) | start 1–2 of 4 | 114.1°–119.9° | 2 / 172.7° | `171` 14/2 | `daiir` / `dshdy` | – / `171` `y` | `s y` -15.9° / `a r` +46.4° | P2 `169v` -26.7° |  |
| `eey` | P1 #30 (148.3°) `pchchy` (3 places) | end 4–6 of 6 | 148.3°–156.2° | 3 / 208.0° | `r` 4/3 | `oty` / `a` | – / `r` `v` | `s y` -51.2° / `a r` +11.1° | P2 `v` +2.7° | by +4 items, +35.3°, +7 row places |

### `qol`

| piece | from | part | angle | ¼ / from line | row | before / after | outward / inward | marks before / after | beak | relation to previous |
|---|---|---|---|---|---|---|---|---|---|---|
| `qo` | P1 #40 (222.3°) `qokar` | start 1–2 of 4 | 222.3°–231.4° | 4 / 282.6° | `d` 3/4 | `daram` / `okal` | – / `l` `d` `r` | `v r` -27.6° / `d o l` +25.4° | P2 `v` +8.6° |  |
| `l` | P2 #53 (222.3°, row 2/4) `l` (18 places) | whole | 222.3°–224.2° | 4 / 278.9° | `l` 2/4 | `o` / `d` | `qokar` / `dal` | – / – | P2 `v` +12.3° | other ring, same ray, -3.6°, -1 row place |

### `chckhy`

| piece | from | part | angle | ¼ / from line | row | before / after | outward / inward | marks before / after | beak | relation to previous |
|---|---|---|---|---|---|---|---|---|---|---|
| `ee` | P1 #46 (258.7°) `shkeal` (83 places) | start 1–2 of 6, item read as `eeskeal` | 258.7°–268.1° | 4 / 319.1° | `169v` 10/4 | `l` / `dydas` | – / `169v` `t` | `d o l` -11.1° / `o k` +22.6° | P2 `169v` -2.8° |  |
| `eeky` | P4 #31 (228.8°) `sheky` (6 places) | end 3–6 of 6, item read as `seeeky` | 228.8°–243.8° | 4 / 292.1° | `v` 5/4 | `otodal` / `oteeody` | `dal` `172` `daiin` / – | `o r y t l s d y` -107.9° / `x s l` +45.6° | P2 `v` -0.8° | other ring, -27.1°, -5 row places |

### `okain`

| piece | from | part | angle | ¼ / from line | row | before / after | outward / inward | marks before / after | beak | relation to previous |
|---|---|---|---|---|---|---|---|---|---|---|
| `ok` | P1 #6 (343.6°) `okees` (9 places) | start 1–2 of 5 | 343.6°–350.1° | 1 / 42.6° | `m` 8/1 | `ar` / `o` | – / `m` `f` | `vs ar` -7.3° / `o d` +7.8° | P2 `169v` +9.8° |  |
| `ain` | not on the wheel | | | | | | | | | |

### `okar`

| piece | from | part | angle | ¼ / from line | row | before / after | outward / inward | marks before / after | beak | relation to previous |
|---|---|---|---|---|---|---|---|---|---|---|
| `okar` | P1 #40 (222.3°) `qokar` | end 2–4 of 4 | 222.3°–231.4° | 4 / 282.6° | `d` 3/4 | `daram` / `okal` | – / `l` `d` `r` | `v r` -27.6° / `d o l` +25.4° | P2 `v` +8.6° |  |

### `otal`

| piece | from | part | angle | ¼ / from line | row | before / after | outward / inward | marks before / after | beak | relation to previous |
|---|---|---|---|---|---|---|---|---|---|---|
| `otal` | P3 #29 (267.7°) `otal` | whole | 267.7°–278.0° | 4 / 328.6° | `r` 12/4 | `aiin` / `daro` | `t` `r` `170` / `oteeody` `x` | `172` -37.7° / `v` +21.1° | P2 `169v` -12.2° |  |

### `saiin`

| piece | from | part | angle | ¼ / from line | row | before / after | outward / inward | marks before / after | beak | relation to previous |
|---|---|---|---|---|---|---|---|---|---|---|
| `saiin` | P1 #51 (297.6°) `saiin` | whole | 297.6°–306.1° | 4 / 357.6° | `172` 17/4 | `sher` / `v` | – / `172` | `o k` -15.8° / – | P4 `v` +5.3° |  |

### `sho`

| piece | from | part | angle | ¼ / from line | row | before / after | outward / inward | marks before / after | beak | relation to previous |
|---|---|---|---|---|---|---|---|---|---|---|
| `deeo` | P3 #20 (154.3°) `deeodal` | start 1–4 of 6 | 154.3°–169.1° | 3 / 217.4° | `x` 6/3 | `x` / `vo` | `v` `x` `k` `m` / `dar` | `x` -13.1° / `vo` +14.6° | P2 `v` -6.7° |  |

### `okedy`

| piece | from | part | angle | ¼ / from line | row | before / after | outward / inward | marks before / after | beak | relation to previous |
|---|---|---|---|---|---|---|---|---|---|---|
| `ok` | P1 #6 (343.6°) `okees` (9 places) | start 1–2 of 5 | 343.6°–350.1° | 1 / 42.6° | `m` 8/1 | `ar` / `o` | – / `m` `f` | `vs ar` -7.3° / `o d` +7.8° | P2 `169v` +9.8° |  |
| `edy` | P1 #27 (123.0°) `dshdy` (6 places) | end 4–6 of 6, item read as `dseedy` | 123.0°–130.3° | 2 / 182.4° | `e` 16/2 | `otey` / `dkals` | – / `e` `172` | `s y` -25.6° / `a r` +36.8° | P2 `v` +28.4° | by +21 items, +139.8°, +25 row places |

### `oty`

| piece | from | part | angle | ¼ / from line | row | before / after | outward / inward | marks before / after | beak | relation to previous |
|---|---|---|---|---|---|---|---|---|---|---|
| `oty` | P1 #29 (143.8°) `oty` | whole | 143.8°–147.7° | 3 / 201.5° | `d` 3/3 | `dkals` / `pchchy` | – / `d` | `s y` -44.7° / `a r` +17.7° | P2 `v` +9.3° |  |

### `lchedy`

| piece | from | part | angle | ¼ / from line | row | before / after | outward / inward | marks before / after | beak | relation to previous |
|---|---|---|---|---|---|---|---|---|---|---|
| `l` | P1 #10 (9.4°) `l` (18 places) | whole | 9.4°–11.1° | 1 / 66.0° | `r` 12/1 | `soefchees` / `m` | – / `r` | `o d` -15.6° / `m` +2.5° | P2 `169v` -13.6° |  |
| `ee` | P3 #4 (344.1°) `shes` (83 places) | start 1–2 of 5, item read as `eeses` | 344.1°–353.1° | 1 / 44.3° | `f` 9/1 | `ofchey` / `o` | `m` `f` / `aiin` `d` | – / `o d` +14.1° | P2 `169v` +8.1° | other ring, -21.7°, -3 row places |
| `edy` | P1 #27 (123.0°) `dshdy` (6 places) | end 4–6 of 6, item read as `dseedy` | 123.0°–130.3° | 2 / 182.4° | `e` 16/2 | `otey` / `dkals` | – / `e` `172` | `s y` -25.6° / `a r` +36.8° | P2 `v` +28.4° | other ring, +138.1°, +24 row places |

### `ain`

| piece | from | part | angle | ¼ / from line | row | before / after | outward / inward | marks before / after | beak | relation to previous |
|---|---|---|---|---|---|---|---|---|---|---|
| `ain` | not on the wheel | | | | | | | | | |

### `dair`

| piece | from | part | angle | ¼ / from line | row | before / after | outward / inward | marks before / after | beak | relation to previous |
|---|---|---|---|---|---|---|---|---|---|---|
| `dair` | V (317.0°) `dairal` | start 1–2 of 3 | 317.0°–317.0° | 1 / 12.7° | `d` 3/1 | – / – | – / `saly` | – / – | P1 `v` -7.8° |  |

### `okeedy`

| piece | from | part | angle | ¼ / from line | row | before / after | outward / inward | marks before / after | beak | relation to previous |
|---|---|---|---|---|---|---|---|---|---|---|
| `ok` | P1 #6 (343.6°) `okees` (9 places) | start 1–2 of 5 | 343.6°–350.1° | 1 / 42.6° | `m` 8/1 | `ar` / `o` | – / `m` `f` | `vs ar` -7.3° / `o d` +7.8° | P2 `169v` +9.8° |  |
| `eedy` | P1 #27 (123.0°) `dshdy` (3 places) | end 3–6 of 6, item read as `dseedy` | 123.0°–130.3° | 2 / 182.4° | `e` 16/2 | `otey` / `dkals` | – / `e` `172` | `s y` -25.6° / `a r` +36.8° | P2 `v` +28.4° | by +21 items, +139.8°, +25 row places |

### `dol`

| piece | from | part | angle | ¼ / from line | row | before / after | outward / inward | marks before / after | beak | relation to previous |
|---|---|---|---|---|---|---|---|---|---|---|
| `d` | P1 #8 (353.9°) `d` (80 places) | whole | 353.9°–355.4° | 1 / 50.4° | `169v` 10/1 | `o` / `soefchees` | – / `169v` | `o` -2.8° / `l m` +18.1° | P2 `169v` +2.0° |  |
| `ol` | P3 #10 (32.1°) `lkeeol` (3 places) | end 5–6 of 6 | 32.1°–45.9° | 1 / 94.7° | `172` 17/1 | `o` / `dkedar` | `e` `172` / `y` `l` `k` | `l o` -11.3° / `yf` +31.9° | P2 `v` +26.2° | other ring, +44.3°, +7 row places |

### `qokey`

| piece | from | part | angle | ¼ / from line | row | before / after | outward / inward | marks before / after | beak | relation to previous |
|---|---|---|---|---|---|---|---|---|---|---|
| `qo` | P1 #40 (222.3°) `qokar` | start 1–2 of 4 | 222.3°–231.4° | 4 / 282.6° | `d` 3/4 | `daram` / `okal` | – / `l` `d` `r` | `v r` -27.6° / `d o l` +25.4° | P2 `v` +8.6° |  |
| `key` | P1 #13 (21.8°) `okey` | end 2–4 of 4 | 21.8°–26.9° | 1 / 80.0° | `171` 14/1 | `sos` / `defo` | – / `171` | `l m` -11.6° / `f o` +16.8° | P2 `169v` -27.6° | by +24 items, +157.4°, +28 row places |

### `sheol`

| piece | from | part | angle | ¼ / from line | row | before / after | outward / inward | marks before / after | beak | relation to previous |
|---|---|---|---|---|---|---|---|---|---|---|
| `de` | P1 #14 (30.2°) `defo` (25 places) | start 1–2 of 4 | 30.2°–35.1° | 1 / 88.4° | `e` 16/1 | `okey` / `f` | – / `y` `e` | `l m` -19.9° / `f o` +8.4° | P2 `v` +32.5° |  |
| `eeol` | P3 #10 (32.1°) `lkeeol` | end 3–6 of 6 | 32.1°–45.9° | 1 / 94.7° | `172` 17/1 | `o` / `dkedar` | `e` `172` / `y` `l` `k` | `l o` -11.3° / `yf` +31.9° | P2 `v` +26.2° | other ring, same ray, +6.3°, +1 row place |

### `oteedy`

| piece | from | part | angle | ¼ / from line | row | before / after | outward / inward | marks before / after | beak | relation to previous |
|---|---|---|---|---|---|---|---|---|---|---|
| `ot` | P1 #26 (114.1°) `otey` (8 places) | start 1–2 of 4 | 114.1°–119.9° | 2 / 172.7° | `171` 14/2 | `daiir` / `dshdy` | – / `171` `y` | `s y` -15.9° / `a r` +46.4° | P2 `169v` -26.7° |  |
| `eedy` | P1 #27 (123.0°) `dshdy` (3 places) | end 3–6 of 6, item read as `dseedy` | 123.0°–130.3° | 2 / 182.4° | `e` 16/2 | `otey` / `dkals` | – / `e` `172` | `s y` -25.6° / `a r` +36.8° | P2 `v` +28.4° | neighbouring item, +9.7°, +2 row places |

### `cthy`

| piece | from | part | angle | ¼ / from line | row | before / after | outward / inward | marks before / after | beak | relation to previous |
|---|---|---|---|---|---|---|---|---|---|---|
| `eety` | P3 #18 (130.9°) `chety` | end 2–5 of 5 | 130.9°–141.6° | 3 / 192.0° | `o` 1/3 | `k` / `x` | `172` `o` `l` / `s` | `k` -10.0° / `x` +12.4° | P2 `v` +18.8° |  |

### `oky`

| piece | from | part | angle | ¼ / from line | row | before / after | outward / inward | marks before / after | beak | relation to previous |
|---|---|---|---|---|---|---|---|---|---|---|
| `o` | P1 #7 (351.2°) `o` (58 places) | whole | 351.2°–352.5° | 1 / 47.6° | `f` 9/1 | `okees` / `d` | – / `f` | `vs ar` -12.3° / `d` +2.8° | P2 `169v` +4.8° |  |
| `ky` | P4 #31 (228.8°) `sheky` (9 places) | end 5–6 of 6, item read as `seeeky` | 228.8°–243.8° | 4 / 292.1° | `v` 5/4 | `otodal` / `oteeody` | `dal` `172` `daiin` / – | `o r y t l s d y` -107.9° / `x s l` +45.6° | P2 `v` -0.8° | other ring, -115.5°, -21 row places |

### `qokol`

| piece | from | part | angle | ¼ / from line | row | before / after | outward / inward | marks before / after | beak | relation to previous |
|---|---|---|---|---|---|---|---|---|---|---|
| `qok` | P1 #40 (222.3°) `qokar` | start 1–3 of 4 | 222.3°–231.4° | 4 / 282.6° | `d` 3/4 | `daram` / `okal` | – / `l` `d` `r` | `v r` -27.6° / `d o l` +25.4° | P2 `v` +8.6° |  |
| `ol` | S (196.0°) `olkeedal` (3 places) | start 1–2 of 7 | 196.0°–226.0° | 3 / 266.7° | `e` 16/3 | – / – | `teodar` `otodal` / – | – / – | P1 `v` -14.7° | other ring, same ray, -15.9°, -4 row places |

### `shy`

| piece | from | part | angle | ¼ / from line | row | before / after | outward / inward | marks before / after | beak | relation to previous |
|---|---|---|---|---|---|---|---|---|---|---|
| `eedy` | P1 #27 (123.0°) `dshdy` (3 places) | end 3–6 of 6, item read as `dseedy` | 123.0°–130.3° | 2 / 182.4° | `e` 16/2 | `otey` / `dkals` | – / `e` `172` | `s y` -25.6° / `a r` +36.8° | P2 `v` +28.4° |  |

### `otain`

| piece | from | part | angle | ¼ / from line | row | before / after | outward / inward | marks before / after | beak | relation to previous |
|---|---|---|---|---|---|---|---|---|---|---|
| `ot` | P1 #26 (114.1°) `otey` (8 places) | start 1–2 of 4 | 114.1°–119.9° | 2 / 172.7° | `171` 14/2 | `daiir` / `dshdy` | – / `171` `y` | `s y` -15.9° / `a r` +46.4° | P2 `169v` -26.7° |  |
| `ain` | not on the wheel | | | | | | | | | |

### `shor`

| piece | from | part | angle | ¼ / from line | row | before / after | outward / inward | marks before / after | beak | relation to previous |
|---|---|---|---|---|---|---|---|---|---|---|
| `de` | P1 #14 (30.2°) `defo` (25 places) | start 1–2 of 4 | 30.2°–35.1° | 1 / 88.4° | `e` 16/1 | `okey` / `f` | – / `y` `e` | `l m` -19.9° / `f o` +8.4° | P2 `v` +32.5° |  |
| `eor` | P3 #22 (181.9°) `tchor` (3 places) | end 3–5 of 5 | 181.9°–196.2° | 3 / 244.8° | `r` 12/3 | `vo` / `sh` | `169v` `t` `r` `170` / `teodar` | `vo` -12.7° / `sh` +12.1° | P1 `v` +7.3° | other ring, +156.4°, +30 row places |

### `cheor`

| piece | from | part | angle | ¼ / from line | row | before / after | outward / inward | marks before / after | beak | relation to previous |
|---|---|---|---|---|---|---|---|---|---|---|
| `ee` | P1 #46 (258.7°) `shkeal` (83 places) | start 1–2 of 6, item read as `eeskeal` | 258.7°–268.1° | 4 / 319.1° | `169v` 10/4 | `l` / `dydas` | – / `169v` `t` | `d o l` -11.1° / `o k` +22.6° | P2 `169v` -2.8° |  |
| `eor` | S (224.0°) `ocfhor` (3 places) | end 4–6 of 6, item read as `ofeeor` | 224.0°–224.0° | 4 / 279.7° | `l` 2/4 | – / – | `otodal` / – | – / – | P2 `v` +11.5° | other ring, -39.4°, -8 row places |

### `chody`

| piece | from | part | angle | ¼ / from line | row | before / after | outward / inward | marks before / after | beak | relation to previous |
|---|---|---|---|---|---|---|---|---|---|---|
| `eeody` | P4 #32 (248.8°) `oteeody` | end 3–7 of 7 | 248.8°–269.0° | 4 / 314.6° | `169v` 10/4 | `sheky` / `x` | `daiin` `aiin` `otal` / `otardaly` | `o r y t l s d y` -130.5° / `x s l` +23.0° | P2 `169v` +1.7° |  |

### `cheody`

| piece | from | part | angle | ¼ / from line | row | before / after | outward / inward | marks before / after | beak | relation to previous |
|---|---|---|---|---|---|---|---|---|---|---|
| `ee` | P1 #46 (258.7°) `shkeal` (83 places) | start 1–2 of 6, item read as `eeskeal` | 258.7°–268.1° | 4 / 319.1° | `169v` 10/4 | `l` / `dydas` | – / `169v` `t` | `d o l` -11.1° / `o k` +22.6° | P2 `169v` -2.8° |  |
| `eody` | P4 #32 (248.8°) `oteeody` | end 4–7 of 7 | 248.8°–269.0° | 4 / 314.6° | `169v` 10/4 | `sheky` / `x` | `daiin` `aiin` `otal` / `otardaly` | `o r y t l s d y` -130.5° / `x s l` +23.0° | P2 `169v` +1.7° | other ring, same ray, -4.5°, +0 row places |

### `qotedy`

| piece | from | part | angle | ¼ / from line | row | before / after | outward / inward | marks before / after | beak | relation to previous |
|---|---|---|---|---|---|---|---|---|---|---|
| `qo` | P1 #40 (222.3°) `qokar` | start 1–2 of 4 | 222.3°–231.4° | 4 / 282.6° | `d` 3/4 | `daram` / `okal` | – / `l` `d` `r` | `v r` -27.6° / `d o l` +25.4° | P2 `v` +8.6° |  |
| `te` | P3 #22 (181.9°) `tchor` (5 places) | start 1–2 of 5 | 181.9°–196.2° | 3 / 244.8° | `r` 12/3 | `vo` / `sh` | `169v` `t` `r` `170` / `teodar` | `vo` -12.7° / `sh` +12.1° | P1 `v` +7.3° | other ring, -37.8°, -8 row places |
| `dy` | P1 #35 (182.7°) `karody` (13 places) | end 4–5 of 5 | 182.7°–192.2° | 3 / 243.2° | `t` 11/3 | `dal` / `v` | – / `169v` `t` `r` | `a r` -24.0° / `v r` +11.9° | P2 `169v` -6.7° | other ring, same ray, -1.6°, -1 row place |

### `dam`

| piece | from | part | angle | ¼ / from line | row | before / after | outward / inward | marks before / after | beak | relation to previous |
|---|---|---|---|---|---|---|---|---|---|---|
| `dam` | P1 #17 (43.8°) `rkedam` | end 4–5 of 5 | 43.8°–52.5° | 2 / 103.8° | `o` 1/2 | `o` / `sh` | – / `o` `l` | `f o` -7.0° / `sh` +8.8° | P2 `v` +17.1° |  |

### `qoty`

| piece | from | part | angle | ¼ / from line | row | before / after | outward / inward | marks before / after | beak | relation to previous |
|---|---|---|---|---|---|---|---|---|---|---|
| `qo` | P1 #40 (222.3°) `qokar` | start 1–2 of 4 | 222.3°–231.4° | 4 / 282.6° | `d` 3/4 | `daram` / `okal` | – / `l` `d` `r` | `v r` -27.6° / `d o l` +25.4° | P2 `v` +8.6° |  |
| `ty` | P1 #29 (143.8°) `oty` (3 places) | end 2–3 of 3 | 143.8°–147.7° | 3 / 201.5° | `d` 3/3 | `dkals` / `pchchy` | – / `d` | `s y` -44.7° / `a r` +17.7° | P2 `v` +9.3° | by -11 items, -81.1°, -17 row places, same row place in another quadrant |

### `am`

| piece | from | part | angle | ¼ / from line | row | before / after | outward / inward | marks before / after | beak | relation to previous |
|---|---|---|---|---|---|---|---|---|---|---|
| `am` | P1 #17 (43.8°) `rkedam` (3 places) | end 5 of 5 | 43.8°–52.5° | 2 / 103.8° | `o` 1/2 | `o` / `sh` | – / `o` `l` | `f o` -7.0° / `sh` +8.8° | P2 `v` +17.1° |  |

### `air`

| piece | from | part | angle | ¼ / from line | row | before / after | outward / inward | marks before / after | beak | relation to previous |
|---|---|---|---|---|---|---|---|---|---|---|
| `air` | V (317.0°) `dairal` (2 places) | inside 2 of 3 | 317.0°–317.0° | 1 / 12.7° | `d` 3/1 | – / – | – / `saly` | – / – | P1 `v` -7.8° |  |

### `char`

| piece | from | part | angle | ¼ / from line | row | before / after | outward / inward | marks before / after | beak | relation to previous |
|---|---|---|---|---|---|---|---|---|---|---|
| `ee` | P1 #46 (258.7°) `shkeal` (83 places) | start 1–2 of 6, item read as `eeskeal` | 258.7°–268.1° | 4 / 319.1° | `169v` 10/4 | `l` / `dydas` | – / `169v` `t` | `d o l` -11.1° / `o k` +22.6° | P2 `169v` -2.8° |  |
| `ar` | P4 #19 (85.9°) `ar` (20 places) | whole | 85.9°–93.3° | 2 / 145.3° | `169v` 10/2 | `171` / `o` | `aros` `s` / – | `d 170 e f s y l k x l r 171` -51.4° / `o r y t l s d y` +38.8° | P2 `169v` +0.7° | other ring, -173.8°, +34 row places, same row place in another quadrant |

### `sheedy`

| piece | from | part | angle | ¼ / from line | row | before / after | outward / inward | marks before / after | beak | relation to previous |
|---|---|---|---|---|---|---|---|---|---|---|
| `dee` | P1 #27 (123.0°) `dshdy` (14 places) | start 1–3 of 6, item read as `deesdy` | 123.0°–130.3° | 2 / 182.4° | `e` 16/2 | `otey` / `dkals` | – / `e` `172` | `s y` -25.6° / `a r` +36.8° | P2 `v` +28.4° |  |
| `eedy` | P1 #27 (123.0°) `dshdy` (3 places) | end 3–6 of 6, item read as `dseedy` | 123.0°–130.3° | 2 / 182.4° | `e` 16/2 | `otey` / `dkals` | – / `e` `172` | `s y` -25.6° / `a r` +36.8° | P2 `v` +28.4° | same item |

### `otol`

| piece | from | part | angle | ¼ / from line | row | before / after | outward / inward | marks before / after | beak | relation to previous |
|---|---|---|---|---|---|---|---|---|---|---|
| `ot` | P1 #26 (114.1°) `otey` (8 places) | start 1–2 of 4 | 114.1°–119.9° | 2 / 172.7° | `171` 14/2 | `daiir` / `dshdy` | – / `171` `y` | `s y` -15.9° / `a r` +46.4° | P2 `169v` -26.7° |  |
| `ol` | P1 #19 (61.8°) `ofol` (3 places) | end 3–4 of 4 | 61.8°–67.2° | 2 / 120.2° | `v` 5/2 | `sh` / `sar` | – / `r` `v` | `sh` -7.6° / `s y` +36.6° | P2 `v` +0.7° | by -7 items, -52.5°, -9 row places |

### `chcthy`

| piece | from | part | angle | ¼ / from line | row | before / after | outward / inward | marks before / after | beak | relation to previous |
|---|---|---|---|---|---|---|---|---|---|---|
| `ee` | P1 #46 (258.7°) `shkeal` (83 places) | start 1–2 of 6, item read as `eeskeal` | 258.7°–268.1° | 4 / 319.1° | `169v` 10/4 | `l` / `dydas` | – / `169v` `t` | `d o l` -11.1° / `o k` +22.6° | P2 `169v` -2.8° |  |
| `eety` | P3 #18 (130.9°) `chety` | end 2–5 of 5 | 130.9°–141.6° | 3 / 192.0° | `o` 1/3 | `k` / `x` | `172` `o` `l` / `s` | `k` -10.0° / `x` +12.4° | P2 `v` +18.8° | other ring, -127.1°, -26 row places |

### `sar`

| piece | from | part | angle | ¼ / from line | row | before / after | outward / inward | marks before / after | beak | relation to previous |
|---|---|---|---|---|---|---|---|---|---|---|
| `sar` | P1 #20 (69.5°) `sar` | whole | 69.5°–74.7° | 2 / 127.8° | `x` 6/2 | `ofol` / `ddal` | – / `x` | `sh` -15.2° / `s y` +29.0° | P2 `v` -7.0° |  |

### `kaiin`

| piece | from | part | angle | ¼ / from line | row | before / after | outward / inward | marks before / after | beak | relation to previous |
|---|---|---|---|---|---|---|---|---|---|---|
| `k` | P1 #49 (284.6°) `k` (42 places) | whole | 284.6°–287.4° | 4 / 341.7° | `171` 14/4 | `o` / `sher` | – / `171` | `o` -3.7° / – | P3 `v` +8.0° |  |
| `aiin` | P3 #28 (256.1°) `aiin` (7 places) | whole | 256.1°–264.7° | 4 / 316.1° | `169v` 10/4 | `daiin` / `otal` | `p` `169v` `t` / `oteeody` | `172` -25.2° / `v` +33.6° | P2 `169v` +0.2° | other ring, -25.6°, -4 row places |

### `qotaiin`

| piece | from | part | angle | ¼ / from line | row | before / after | outward / inward | marks before / after | beak | relation to previous |
|---|---|---|---|---|---|---|---|---|---|---|
| `qo` | P1 #40 (222.3°) `qokar` | start 1–2 of 4 | 222.3°–231.4° | 4 / 282.6° | `d` 3/4 | `daram` / `okal` | – / `l` `d` `r` | `v r` -27.6° / `d o l` +25.4° | P2 `v` +8.6° |  |
| `t` | P2 #62 (264.4°, row 11/4) `t` (17 places) | whole | 264.4°–269.2° | 4 / 322.6° | `t` 11/4 | `169v` / `r` | `shkeal` / `aiin` `otal` | – / – | P2 `169v` -6.2° | other ring, +40.0°, +8 row places |
| `aiin` | P3 #28 (256.1°) `aiin` (7 places) | whole | 256.1°–264.7° | 4 / 316.1° | `169v` 10/4 | `daiin` / `otal` | `p` `169v` `t` / `oteeody` | `172` -25.2° / `v` +33.6° | P2 `169v` +0.2° | other ring, same ray, -6.4°, -1 row place |

### `cho`

| piece | from | part | angle | ¼ / from line | row | before / after | outward / inward | marks before / after | beak | relation to previous |
|---|---|---|---|---|---|---|---|---|---|---|
| `eeo` | P3 #7 (8.1°) `okeeod` (6 places) | inside 3–5 of 6 | 8.1°–20.1° | 1 / 69.8° | `170` 13/1 | `d` / `l` | `r` `170` / `e` `f` | `o d` -11.4° / `l o` +13.6° | P2 `169v` -17.4° |  |

### `okol`

| piece | from | part | angle | ¼ / from line | row | before / after | outward / inward | marks before / after | beak | relation to previous |
|---|---|---|---|---|---|---|---|---|---|---|
| `ok` | P1 #6 (343.6°) `okees` (9 places) | start 1–2 of 5 | 343.6°–350.1° | 1 / 42.6° | `m` 8/1 | `ar` / `o` | – / `m` `f` | `vs ar` -7.3° / `o d` +7.8° | P2 `169v` +9.8° |  |
| `ol` | P3 #10 (32.1°) `lkeeol` (3 places) | end 5–6 of 6 | 32.1°–45.9° | 1 / 94.7° | `172` 17/1 | `o` / `dkedar` | `e` `172` / `y` `l` `k` | `l o` -11.3° / `yf` +31.9° | P2 `v` +26.2° | other ring, +52.1°, +9 row places |

### `qoteedy`

| piece | from | part | angle | ¼ / from line | row | before / after | outward / inward | marks before / after | beak | relation to previous |
|---|---|---|---|---|---|---|---|---|---|---|
| `qo` | P1 #40 (222.3°) `qokar` | start 1–2 of 4 | 222.3°–231.4° | 4 / 282.6° | `d` 3/4 | `daram` / `okal` | – / `l` `d` `r` | `v r` -27.6° / `d o l` +25.4° | P2 `v` +8.6° |  |
| `te` | P3 #22 (181.9°) `tchor` (5 places) | start 1–2 of 5 | 181.9°–196.2° | 3 / 244.8° | `r` 12/3 | `vo` / `sh` | `169v` `t` `r` `170` / `teodar` | `vo` -12.7° / `sh` +12.1° | P1 `v` +7.3° | other ring, -37.8°, -8 row places |
| `edy` | P1 #27 (123.0°) `dshdy` (6 places) | end 4–6 of 6, item read as `dseedy` | 123.0°–130.3° | 2 / 182.4° | `e` 16/2 | `otey` / `dkals` | – / `e` `172` | `s y` -25.6° / `a r` +36.8° | P2 `v` +28.4° | other ring, -62.4°, -13 row places |

### `cheo`

| piece | from | part | angle | ¼ / from line | row | before / after | outward / inward | marks before / after | beak | relation to previous |
|---|---|---|---|---|---|---|---|---|---|---|
| `ee` | P1 #46 (258.7°) `shkeal` (83 places) | start 1–2 of 6, item read as `eeskeal` | 258.7°–268.1° | 4 / 319.1° | `169v` 10/4 | `l` / `dydas` | – / `169v` `t` | `d o l` -11.1° / `o k` +22.6° | P2 `169v` -2.8° |  |
| `eo` | P4 #32 (248.8°) `oteeody` (9 places) | inside 4–5 of 7 | 248.8°–269.0° | 4 / 314.6° | `169v` 10/4 | `sheky` / `x` | `daiin` `aiin` `otal` / `otardaly` | `o r y t l s d y` -130.5° / `x s l` +23.0° | P2 `169v` +1.7° | other ring, same ray, -4.5°, +0 row places |

### `qokchy`

| piece | from | part | angle | ¼ / from line | row | before / after | outward / inward | marks before / after | beak | relation to previous |
|---|---|---|---|---|---|---|---|---|---|---|
| `qo` | P1 #40 (222.3°) `qokar` | start 1–2 of 4 | 222.3°–231.4° | 4 / 282.6° | `d` 3/4 | `daram` / `okal` | – / `l` `d` `r` | `v r` -27.6° / `d o l` +25.4° | P2 `v` +8.6° |  |
| `keey` | P1 #38 (202.3°) `okeey` | end 2–5 of 5 | 202.3°–209.3° | 3 / 261.5° | `y` 15/3 | `r` / `daram` | – / `171` `y` | `v r` -6.5° / `d o l` +46.5° | P1 `v` -9.5° | by -2 items, -21.1°, -5 row places |

### `sol`

| piece | from | part | angle | ¼ / from line | row | before / after | outward / inward | marks before / after | beak | relation to previous |
|---|---|---|---|---|---|---|---|---|---|---|
| `s` | P1 #23 (96.2°) `s` (49 places) | whole | 96.2°–98.8° | 2 / 153.2° | `t` 11/2 | `yty` / `y` | – / `t` `r` | `sh` -40.6° / `y` +3.5° | P2 `169v` -7.2° |  |
| `ol` | P1 #19 (61.8°) `ofol` (3 places) | end 3–4 of 4 | 61.8°–67.2° | 2 / 120.2° | `v` 5/2 | `sh` / `sar` | – / `r` `v` | `sh` -7.6° / `s y` +36.6° | P2 `v` +0.7° | by -4 items, -33.0°, -6 row places |

### `dor`

| piece | from | part | angle | ¼ / from line | row | before / after | outward / inward | marks before / after | beak | relation to previous |
|---|---|---|---|---|---|---|---|---|---|---|
| `d` | P1 #8 (353.9°) `d` (80 places) | whole | 353.9°–355.4° | 1 / 50.4° | `169v` 10/1 | `o` / `soefchees` | – / `169v` | `o` -2.8° / `l m` +18.1° | P2 `169v` +2.0° |  |
| `or` | S (224.0°) `ocfhor` (4 places) | end 5–6 of 6, item read as `ofeeor` | 224.0°–224.0° | 4 / 279.7° | `l` 2/4 | – / – | `otodal` / – | – / – | P2 `v` +11.5° | other ring, -130.7°, -25 row places |

### `odaiin`

| piece | from | part | angle | ¼ / from line | row | before / after | outward / inward | marks before / after | beak | relation to previous |
|---|---|---|---|---|---|---|---|---|---|---|
| `od` | P3 #7 (8.1°) `okeeod` (7 places) | end 5–6 of 6 | 8.1°–20.1° | 1 / 69.8° | `170` 13/1 | `d` / `l` | `r` `170` / `e` `f` | `o d` -11.4° / `l o` +13.6° | P2 `169v` -17.4° |  |
| `aiin` | P4 #6 (337.1°) `aiin` (7 places) | whole | 337.1°–348.4° | 1 / 38.5° | `k` 7/1 | `m` / `d` | `ofchey` `shes` / – | `o v l r m` -27.5° / `d 170 e f s y l k x l r 171` +55.4° | P1 `vs` -8.3° | other ring, -31.4°, -6 row places |

### `cheky`

| piece | from | part | angle | ¼ / from line | row | before / after | outward / inward | marks before / after | beak | relation to previous |
|---|---|---|---|---|---|---|---|---|---|---|
| `eeeky` | P4 #31 (228.8°) `sheky` (3 places) | end 2–6 of 6, item read as `seeeky` | 228.8°–243.8° | 4 / 292.1° | `v` 5/4 | `otodal` / `oteeody` | `dal` `172` `daiin` / – | `o r y t l s d y` -107.9° / `x s l` +45.6° | P2 `v` -0.8° |  |

### `d`

| piece | from | part | angle | ¼ / from line | row | before / after | outward / inward | marks before / after | beak | relation to previous |
|---|---|---|---|---|---|---|---|---|---|---|
| `d` | P1 #8 (353.9°) `d` (80 places) | whole | 353.9°–355.4° | 1 / 50.4° | `169v` 10/1 | `o` / `soefchees` | – / `169v` | `o` -2.8° / `l m` +18.1° | P2 `169v` +2.0° |  |

### `okey`

| piece | from | part | angle | ¼ / from line | row | before / after | outward / inward | marks before / after | beak | relation to previous |
|---|---|---|---|---|---|---|---|---|---|---|
| `okey` | P1 #13 (21.8°) `okey` | whole | 21.8°–26.9° | 1 / 80.0° | `171` 14/1 | `sos` / `defo` | – / `171` | `l m` -11.6° / `f o` +16.8° | P2 `169v` -27.6° |  |

### `okeol`

| piece | from | part | angle | ¼ / from line | row | before / after | outward / inward | marks before / after | beak | relation to previous |
|---|---|---|---|---|---|---|---|---|---|---|
| `ok` | P1 #6 (343.6°) `okees` (9 places) | start 1–2 of 5 | 343.6°–350.1° | 1 / 42.6° | `m` 8/1 | `ar` / `o` | – / `m` `f` | `vs ar` -7.3° / `o d` +7.8° | P2 `169v` +9.8° |  |
| `eol` | P3 #10 (32.1°) `lkeeol` | end 4–6 of 6 | 32.1°–45.9° | 1 / 94.7° | `172` 17/1 | `o` / `dkedar` | `e` `172` / `y` `l` `k` | `l o` -11.3° / `yf` +31.9° | P2 `v` +26.2° | other ring, +52.1°, +9 row places |

### `qotar`

| piece | from | part | angle | ¼ / from line | row | before / after | outward / inward | marks before / after | beak | relation to previous |
|---|---|---|---|---|---|---|---|---|---|---|
| `qo` | P1 #40 (222.3°) `qokar` | start 1–2 of 4 | 222.3°–231.4° | 4 / 282.6° | `d` 3/4 | `daram` / `okal` | – / `l` `d` `r` | `v r` -27.6° / `d o l` +25.4° | P2 `v` +8.6° |  |
| `tar` | S (255.0°) `otardaly` | inside 2–3 of 6 | 255.0°–306.0° | 4 / 336.2° | `170` 13/4 | – / – | `o` `v` `oteeody` `x` `s` `l` / – | – / – | P3 `v` +13.5° | other ring, +53.6°, +10 row places |

### `raiin`

| piece | from | part | angle | ¼ / from line | row | before / after | outward / inward | marks before / after | beak | relation to previous |
|---|---|---|---|---|---|---|---|---|---|---|
| `r` | P1 #32 (162.7°) `r` (48 places) | whole | 162.7°–164.2° | 3 / 219.2° | `k` 7/3 | `a` / `opaiin` | – / – | `a` -4.0° / `v r` +35.9° | P2 `v` -8.4° |  |
| `aiin` | P3 #28 (256.1°) `aiin` (7 places) | whole | 256.1°–264.7° | 4 / 316.1° | `169v` 10/4 | `daiin` / `otal` | `p` `169v` `t` / `oteeody` | `172` -25.2° / `v` +33.6° | P2 `169v` +0.2° | other ring, +97.0°, +20 row places |

### `sain`

| piece | from | part | angle | ¼ / from line | row | before / after | outward / inward | marks before / after | beak | relation to previous |
|---|---|---|---|---|---|---|---|---|---|---|
| `s` | P1 #23 (96.2°) `s` (49 places) | whole | 96.2°–98.8° | 2 / 153.2° | `t` 11/2 | `yty` / `y` | – / `t` `r` | `sh` -40.6° / `y` +3.5° | P2 `169v` -7.2° |  |
| `ain` | not on the wheel | | | | | | | | | |

### `keedy`

| piece | from | part | angle | ¼ / from line | row | before / after | outward / inward | marks before / after | beak | relation to previous |
|---|---|---|---|---|---|---|---|---|---|---|
| `ke` | P3 #24 (207.2°) `kedar` (20 places) | start 1–2 of 4 | 207.2°–220.3° | 3 / 269.5° | `e` 16/3 | `sh` / `dal` | `y` `e` `172` `o` / `otodal` | `sh` -12.6° / `172` +21.4° | P1 `v` -17.4° |  |
| `edy` | P1 #27 (123.0°) `dshdy` (6 places) | end 4–6 of 6, item read as `dseedy` | 123.0°–130.3° | 2 / 182.4° | `e` 16/2 | `otey` / `dkals` | – / `e` `172` | `s y` -25.6° / `a r` +36.8° | P2 `v` +28.4° | other ring, -87.1°, -17 row places, same row place in another quadrant |

### `qotchy`

| piece | from | part | angle | ¼ / from line | row | before / after | outward / inward | marks before / after | beak | relation to previous |
|---|---|---|---|---|---|---|---|---|---|---|
| `qo` | P1 #40 (222.3°) `qokar` | start 1–2 of 4 | 222.3°–231.4° | 4 / 282.6° | `d` 3/4 | `daram` / `okal` | – / `l` `d` `r` | `v r` -27.6° / `d o l` +25.4° | P2 `v` +8.6° |  |
| `te` | P3 #22 (181.9°) `tchor` (5 places) | start 1–2 of 5 | 181.9°–196.2° | 3 / 244.8° | `r` 12/3 | `vo` / `sh` | `169v` `t` `r` `170` / `teodar` | `vo` -12.7° / `sh` +12.1° | P1 `v` +7.3° | other ring, -37.8°, -8 row places |
| `ey` | P1 #38 (202.3°) `okeey` (6 places) | end 4–5 of 5 | 202.3°–209.3° | 3 / 261.5° | `y` 15/3 | `r` / `daram` | – / `171` `y` | `v r` -6.5° / `d o l` +46.5° | P1 `v` -9.5° | other ring, +16.8°, +3 row places |

### `oly`

| piece | from | part | angle | ¼ / from line | row | before / after | outward / inward | marks before / after | beak | relation to previous |
|---|---|---|---|---|---|---|---|---|---|---|
| `o` | P1 #7 (351.2°) `o` (58 places) | whole | 351.2°–352.5° | 1 / 47.6° | `f` 9/1 | `okees` / `d` | – / `f` | `vs ar` -12.3° / `d` +2.8° | P2 `169v` +4.8° |  |
| `ly` | S (135.0°) `okeely` (2 places) | end 5–6 of 6 | 135.0°–135.0° | 3 / 190.7° | `o` 1/3 | – / – | – / – | – / – | P2 `v` +20.0° | other ring, +143.1°, +26 row places |

### `otey`

| piece | from | part | angle | ¼ / from line | row | before / after | outward / inward | marks before / after | beak | relation to previous |
|---|---|---|---|---|---|---|---|---|---|---|
| `otey` | P1 #26 (114.1°) `otey` (2 places) | whole | 114.1°–119.9° | 2 / 172.7° | `171` 14/2 | `daiir` / `dshdy` | – / `171` `y` | `s y` -15.9° / `a r` +46.4° | P2 `169v` -26.7° |  |

### `qotain`

| piece | from | part | angle | ¼ / from line | row | before / after | outward / inward | marks before / after | beak | relation to previous |
|---|---|---|---|---|---|---|---|---|---|---|
| `qo` | P1 #40 (222.3°) `qokar` | start 1–2 of 4 | 222.3°–231.4° | 4 / 282.6° | `d` 3/4 | `daram` / `okal` | – / `l` `d` `r` | `v r` -27.6° / `d o l` +25.4° | P2 `v` +8.6° |  |
| `t` | P2 #62 (264.4°, row 11/4) `t` (17 places) | whole | 264.4°–269.2° | 4 / 322.6° | `t` 11/4 | `169v` / `r` | `shkeal` / `aiin` `otal` | – / – | P2 `169v` -6.2° | other ring, +40.0°, +8 row places |
| `ain` | not on the wheel | | | | | | | | | |

### `shckhy`

| piece | from | part | angle | ¼ / from line | row | before / after | outward / inward | marks before / after | beak | relation to previous |
|---|---|---|---|---|---|---|---|---|---|---|
| `de` | P1 #14 (30.2°) `defo` (25 places) | start 1–2 of 4 | 30.2°–35.1° | 1 / 88.4° | `e` 16/1 | `okey` / `f` | – / `y` `e` | `l m` -19.9° / `f o` +8.4° | P2 `v` +32.5° |  |
| `eeeky` | P4 #31 (228.8°) `sheky` (3 places) | end 2–6 of 6, item read as `seeeky` | 228.8°–243.8° | 4 / 292.1° | `v` 5/4 | `otodal` / `oteeody` | `dal` `172` `daiin` / – | `o r y t l s d y` -107.9° / `x s l` +45.6° | P2 `v` -0.8° | other ring, -156.3°, -28 row places |

### `cheedy`

| piece | from | part | angle | ¼ / from line | row | before / after | outward / inward | marks before / after | beak | relation to previous |
|---|---|---|---|---|---|---|---|---|---|---|
| `ee` | P1 #46 (258.7°) `shkeal` (83 places) | start 1–2 of 6, item read as `eeskeal` | 258.7°–268.1° | 4 / 319.1° | `169v` 10/4 | `l` / `dydas` | – / `169v` `t` | `d o l` -11.1° / `o k` +22.6° | P2 `169v` -2.8° |  |
| `eedy` | P1 #27 (123.0°) `dshdy` (3 places) | end 3–6 of 6, item read as `dseedy` | 123.0°–130.3° | 2 / 182.4° | `e` 16/2 | `otey` / `dkals` | – / `e` `172` | `s y` -25.6° / `a r` +36.8° | P2 `v` +28.4° | by -19 items, -136.8°, -28 row places |

### `kar`

| piece | from | part | angle | ¼ / from line | row | before / after | outward / inward | marks before / after | beak | relation to previous |
|---|---|---|---|---|---|---|---|---|---|---|
| `kar` | P1 #35 (182.7°) `karody` (2 places) | start 1–2 of 5 | 182.7°–192.2° | 3 / 243.2° | `t` 11/3 | `dal` / `v` | – / `169v` `t` `r` | `a r` -24.0° / `v r` +11.9° | P2 `169v` -6.7° |  |

### `qotal`

| piece | from | part | angle | ¼ / from line | row | before / after | outward / inward | marks before / after | beak | relation to previous |
|---|---|---|---|---|---|---|---|---|---|---|
| `qo` | P1 #40 (222.3°) `qokar` | start 1–2 of 4 | 222.3°–231.4° | 4 / 282.6° | `d` 3/4 | `daram` / `okal` | – / `l` `d` `r` | `v r` -27.6° / `d o l` +25.4° | P2 `v` +8.6° |  |
| `tal` | P3 #29 (267.7°) `otal` | end 2–3 of 3 | 267.7°–278.0° | 4 / 328.6° | `r` 12/4 | `aiin` / `daro` | `t` `r` `170` / `oteeody` `x` | `172` -37.7° / `v` +21.1° | P2 `169v` -12.2° | other ring, +46.0°, +9 row places |

### `ykeey`

| piece | from | part | angle | ¼ / from line | row | before / after | outward / inward | marks before / after | beak | relation to previous |
|---|---|---|---|---|---|---|---|---|---|---|
| `y` | P1 #24 (100.2°) `y` (46 places) | whole | 100.2°–101.9° | 2 / 156.8° | `r` 12/2 | `s` / `daiir` | – / `r` | `s` -3.6° / `a r` +62.4° | P2 `169v` -10.8° |  |
| `keey` | P1 #38 (202.3°) `okeey` | end 2–5 of 5 | 202.3°–209.3° | 3 / 261.5° | `y` 15/3 | `r` / `daram` | – / `171` `y` | `v r` -6.5° / `d o l` +46.5° | P1 `v` -9.5° | by +14 items, +104.7°, +20 row places |

### `cthol`

| piece | from | part | angle | ¼ / from line | row | before / after | outward / inward | marks before / after | beak | relation to previous |
|---|---|---|---|---|---|---|---|---|---|---|
| `te` | P3 #22 (181.9°) `tchor` (5 places) | start 1–2 of 5 | 181.9°–196.2° | 3 / 244.8° | `r` 12/3 | `vo` / `sh` | `169v` `t` `r` `170` / `teodar` | `vo` -12.7° / `sh` +12.1° | P1 `v` +7.3° |  |
| `eol` | P3 #10 (32.1°) `lkeeol` | end 4–6 of 6 | 32.1°–45.9° | 1 / 94.7° | `172` 17/1 | `o` / `dkedar` | `e` `172` / `y` `l` `k` | `l o` -11.3° / `yf` +31.9° | P2 `v` +26.2° | by -12 items, -150.1°, -29 row places |

### `keey`

| piece | from | part | angle | ¼ / from line | row | before / after | outward / inward | marks before / after | beak | relation to previous |
|---|---|---|---|---|---|---|---|---|---|---|
| `keey` | P1 #38 (202.3°) `okeey` | end 2–5 of 5 | 202.3°–209.3° | 3 / 261.5° | `y` 15/3 | `r` / `daram` | – / `171` `y` | `v r` -6.5° / `d o l` +46.5° | P1 `v` -9.5° |  |

### `shody`

| piece | from | part | angle | ¼ / from line | row | before / after | outward / inward | marks before / after | beak | relation to previous |
|---|---|---|---|---|---|---|---|---|---|---|
| `de` | P1 #14 (30.2°) `defo` (25 places) | start 1–2 of 4 | 30.2°–35.1° | 1 / 88.4° | `e` 16/1 | `okey` / `f` | – / `y` `e` | `l m` -19.9° / `f o` +8.4° | P2 `v` +32.5° |  |
| `eody` | P4 #32 (248.8°) `oteeody` | end 4–7 of 7 | 248.8°–269.0° | 4 / 314.6° | `169v` 10/4 | `sheky` / `x` | `daiin` `aiin` `otal` / `otardaly` | `o r y t l s d y` -130.5° / `x s l` +23.0° | P2 `169v` +1.7° | other ring, -133.8°, -23 row places |

### `olaiin`

| piece | from | part | angle | ¼ / from line | row | before / after | outward / inward | marks before / after | beak | relation to previous |
|---|---|---|---|---|---|---|---|---|---|---|
| `ol` | P1 #19 (61.8°) `ofol` (3 places) | end 3–4 of 4 | 61.8°–67.2° | 2 / 120.2° | `v` 5/2 | `sh` / `sar` | – / `r` `v` | `sh` -7.6° / `s y` +36.6° | P2 `v` +0.7° |  |
| `aiin` | P4 #6 (337.1°) `aiin` (7 places) | whole | 337.1°–348.4° | 1 / 38.5° | `k` 7/1 | `m` / `d` | `ofchey` `shes` / – | `o v l r m` -27.5° / `d 170 e f s y l k x l r 171` +55.4° | P1 `vs` -8.3° | other ring, -81.8°, -15 row places |

### `chear`

| piece | from | part | angle | ¼ / from line | row | before / after | outward / inward | marks before / after | beak | relation to previous |
|---|---|---|---|---|---|---|---|---|---|---|
| `eee` | P3 #16 (102.4°) `chedaiin` (16 places) | start 1–3 of 5 | 102.4°–120.0° | 2 / 166.9° | `171` 14/2 | `y` / `k` | `170` `171` `y` / `r` `y` `t` | `s y` -13.5° / `k` +15.1° | P2 `169v` -20.9° |  |
| `ar` | P4 #19 (85.9°) `ar` (20 places) | whole | 85.9°–93.3° | 2 / 145.3° | `169v` 10/2 | `171` / `o` | `aros` `s` / – | `d 170 e f s y l k x l r 171` -51.4° / `o r y t l s d y` +38.8° | P2 `169v` +0.7° | other ring, -21.6°, -4 row places |

### `qo`

| piece | from | part | angle | ¼ / from line | row | before / after | outward / inward | marks before / after | beak | relation to previous |
|---|---|---|---|---|---|---|---|---|---|---|
| `qo` | P1 #40 (222.3°) `qokar` | start 1–2 of 4 | 222.3°–231.4° | 4 / 282.6° | `d` 3/4 | `daram` / `okal` | – / `l` `d` `r` | `v r` -27.6° / `d o l` +25.4° | P2 `v` +8.6° |  |

### `qokchdy`

| piece | from | part | angle | ¼ / from line | row | before / after | outward / inward | marks before / after | beak | relation to previous |
|---|---|---|---|---|---|---|---|---|---|---|
| `qok` | P1 #40 (222.3°) `qokar` | start 1–3 of 4 | 222.3°–231.4° | 4 / 282.6° | `d` 3/4 | `daram` / `okal` | – / `l` `d` `r` | `v r` -27.6° / `d o l` +25.4° | P2 `v` +8.6° |  |
| `eedy` | P1 #27 (123.0°) `dshdy` (3 places) | end 3–6 of 6, item read as `dseedy` | 123.0°–130.3° | 2 / 182.4° | `e` 16/2 | `otey` / `dkals` | – / `e` `172` | `s y` -25.6° / `a r` +36.8° | P2 `v` +28.4° | by -13 items, -100.2°, -21 row places |

### `sor`

| piece | from | part | angle | ¼ / from line | row | before / after | outward / inward | marks before / after | beak | relation to previous |
|---|---|---|---|---|---|---|---|---|---|---|
| `s` | P1 #23 (96.2°) `s` (49 places) | whole | 96.2°–98.8° | 2 / 153.2° | `t` 11/2 | `yty` / `y` | – / `t` `r` | `sh` -40.6° / `y` +3.5° | P2 `169v` -7.2° |  |
| `or` | P3 #22 (181.9°) `tchor` (4 places) | end 4–5 of 5 | 181.9°–196.2° | 3 / 244.8° | `r` 12/3 | `vo` / `sh` | `169v` `t` `r` `170` / `teodar` | `vo` -12.7° / `sh` +12.1° | P1 `v` +7.3° | other ring, +91.5°, +18 row places |

### `cthey`

| piece | from | part | angle | ¼ / from line | row | before / after | outward / inward | marks before / after | beak | relation to previous |
|---|---|---|---|---|---|---|---|---|---|---|
| `ee` | P1 #46 (258.7°) `shkeal` (83 places) | start 1–2 of 6, item read as `eeskeal` | 258.7°–268.1° | 4 / 319.1° | `169v` 10/4 | `l` / `dydas` | – / `169v` `t` | `d o l` -11.1° / `o k` +22.6° | P2 `169v` -2.8° |  |
| `tey` | P3 #2 (316.6°) `otey` (2 places) | end 2–4 of 4 | 316.6°–325.9° | 1 / 17.0° | `d` 3/1 | `daiin` / `ofchey` | `d` `r` / `l` `r` | – / `o d` +41.5° | P2 `v` +8.5° | other ring, +57.9°, +10 row places |

### `opchedy`

| piece | from | part | angle | ¼ / from line | row | before / after | outward / inward | marks before / after | beak | relation to previous |
|---|---|---|---|---|---|---|---|---|---|---|
| `op` | P1 #33 (166.1°) `opaiin` (2 places) | start 1–2 of 3 | 166.1°–174.7° | 3 / 226.1° | `m` 8/3 | `r` / `dal` | – / `k` `m` `p` | `a r` -7.0° / `v r` +28.9° | P3 `vo` +5.9° |  |
| `ee` | P3 #18 (130.9°) `chety` (83 places) | start 1–2 of 5 | 130.9°–141.6° | 3 / 192.0° | `o` 1/3 | `k` / `x` | `172` `o` `l` / `s` | `k` -10.0° / `x` +12.4° | P2 `v` +18.8° | other ring, -34.1°, -7 row places |
| `edy` | P1 #27 (123.0°) `dshdy` (6 places) | end 4–6 of 6, item read as `dseedy` | 123.0°–130.3° | 2 / 182.4° | `e` 16/2 | `otey` / `dkals` | – / `e` `172` | `s y` -25.6° / `a r` +36.8° | P2 `v` +28.4° | other ring, -9.6°, -2 row places |

### `qokeol`

| piece | from | part | angle | ¼ / from line | row | before / after | outward / inward | marks before / after | beak | relation to previous |
|---|---|---|---|---|---|---|---|---|---|---|
| `qok` | P1 #40 (222.3°) `qokar` | start 1–3 of 4 | 222.3°–231.4° | 4 / 282.6° | `d` 3/4 | `daram` / `okal` | – / `l` `d` `r` | `v r` -27.6° / `d o l` +25.4° | P2 `v` +8.6° |  |
| `eol` | P3 #10 (32.1°) `lkeeol` | end 4–6 of 6 | 32.1°–45.9° | 1 / 94.7° | `172` 17/1 | `o` / `dkedar` | `e` `172` / `y` `l` `k` | `l o` -11.3° / `yf` +31.9° | P2 `v` +26.2° | other ring, +172.1°, +31 row places |

### `chal`

| piece | from | part | angle | ¼ / from line | row | before / after | outward / inward | marks before / after | beak | relation to previous |
|---|---|---|---|---|---|---|---|---|---|---|
| `e` | P2 #16 (33.6°, row 16/1) `e` (219 places) | whole | 33.6°–37.1° | 1 / 91.1° | `e` 16/1 | `y` / `172` | `defo` `f` / `lkeeol` | – / – | P2 `v` +29.8° |  |
| `eal` | P1 #46 (258.7°) `shkeal` (9 places) | end 5–6 of 6, item read as `seekeal` | 258.7°–268.1° | 4 / 319.1° | `169v` 10/4 | `l` / `dydas` | – / `169v` `t` | `d o l` -11.1° / `o k` +22.6° | P2 `169v` -2.8° | other ring, -132.0°, -23 row places |

### `lchey`

| piece | from | part | angle | ¼ / from line | row | before / after | outward / inward | marks before / after | beak | relation to previous |
|---|---|---|---|---|---|---|---|---|---|---|
| `l` | P1 #10 (9.4°) `l` (18 places) | whole | 9.4°–11.1° | 1 / 66.0° | `r` 12/1 | `soefchees` / `m` | – / `r` | `o d` -15.6° / `m` +2.5° | P2 `169v` -13.6° |  |
| `eeey` | P3 #3 (329.3°) `ofchey` (2 places) | end 3–6 of 6 | 329.3°–341.9° | 1 / 31.3° | `x` 6/1 | `otey` / `shes` | `v` `x` `k` / `m` `aiin` | – / `o d` +27.1° | P1 `vs` -1.2° | other ring, -34.7°, -6 row places |

### `sal`

| piece | from | part | angle | ¼ / from line | row | before / after | outward / inward | marks before / after | beak | relation to previous |
|---|---|---|---|---|---|---|---|---|---|---|
| `sal` | P1 #2 (311.6°) `saly` | start 1–2 of 3 | 311.6°–321.0° | 1 / 12.0° | `l` 2/1 | `v` / `soeos` | `dairal` / `l` `d` | `v` -7.2° / `vs ar` +23.3° | P1 `v` -7.2° |  |

### `sheody`

| piece | from | part | angle | ¼ / from line | row | before / after | outward / inward | marks before / after | beak | relation to previous |
|---|---|---|---|---|---|---|---|---|---|---|
| `de` | P1 #14 (30.2°) `defo` (25 places) | start 1–2 of 4 | 30.2°–35.1° | 1 / 88.4° | `e` 16/1 | `okey` / `f` | – / `y` `e` | `l m` -19.9° / `f o` +8.4° | P2 `v` +32.5° |  |
| `eeody` | P4 #32 (248.8°) `oteeody` | end 3–7 of 7 | 248.8°–269.0° | 4 / 314.6° | `169v` 10/4 | `sheky` / `x` | `daiin` `aiin` `otal` / `otardaly` | `o r y t l s d y` -130.5° / `x s l` +23.0° | P2 `169v` +1.7° | other ring, -133.8°, -23 row places |

### `checkhy`

| piece | from | part | angle | ¼ / from line | row | before / after | outward / inward | marks before / after | beak | relation to previous |
|---|---|---|---|---|---|---|---|---|---|---|
| `ee` | P1 #46 (258.7°) `shkeal` (83 places) | start 1–2 of 6, item read as `eeskeal` | 258.7°–268.1° | 4 / 319.1° | `169v` 10/4 | `l` / `dydas` | – / `169v` `t` | `d o l` -11.1° / `o k` +22.6° | P2 `169v` -2.8° |  |
| `eeeky` | P4 #31 (228.8°) `sheky` (3 places) | end 2–6 of 6, item read as `seeeky` | 228.8°–243.8° | 4 / 292.1° | `v` 5/4 | `otodal` / `oteeody` | `dal` `172` `daiin` / – | `o r y t l s d y` -107.9° / `x s l` +45.6° | P2 `v` -0.8° | other ring, -27.1°, -5 row places |

### `lkaiin`

| piece | from | part | angle | ¼ / from line | row | before / after | outward / inward | marks before / after | beak | relation to previous |
|---|---|---|---|---|---|---|---|---|---|---|
| `lk` | P3 #10 (32.1°) `lkeeol` (2 places) | start 1–2 of 6 | 32.1°–45.9° | 1 / 94.7° | `172` 17/1 | `o` / `dkedar` | `e` `172` / `y` `l` `k` | `l o` -11.3° / `yf` +31.9° | P2 `v` +26.2° |  |
| `aiin` | P4 #6 (337.1°) `aiin` (7 places) | whole | 337.1°–348.4° | 1 / 38.5° | `k` 7/1 | `m` / `d` | `ofchey` `shes` / – | `o v l r m` -27.5° / `d 170 e f s y l k x l r 171` +55.4° | P1 `vs` -8.3° | other ring, -56.2°, -10 row places |

### `otam`

| piece | from | part | angle | ¼ / from line | row | before / after | outward / inward | marks before / after | beak | relation to previous |
|---|---|---|---|---|---|---|---|---|---|---|
| `ot` | P1 #26 (114.1°) `otey` (8 places) | start 1–2 of 4 | 114.1°–119.9° | 2 / 172.7° | `171` 14/2 | `daiir` / `dshdy` | – / `171` `y` | `s y` -15.9° / `a r` +46.4° | P2 `169v` -26.7° |  |
| `am` | S (43.0°) `otodaram` (3 places) | end 6 of 6 | 43.0°–72.0° | 2 / 113.2° | `d` 3/2 | – / – | `k` `x` `l` `r` / – | – / – | P2 `v` +7.7° | other ring, -59.5°, -11 row places |

### `sheo`

| piece | from | part | angle | ¼ / from line | row | before / after | outward / inward | marks before / after | beak | relation to previous |
|---|---|---|---|---|---|---|---|---|---|---|
| `de` | P1 #14 (30.2°) `defo` (25 places) | start 1–2 of 4 | 30.2°–35.1° | 1 / 88.4° | `e` 16/1 | `okey` / `f` | – / `y` `e` | `l m` -19.9° / `f o` +8.4° | P2 `v` +32.5° |  |
| `eeo` | P3 #10 (32.1°) `lkeeol` (6 places) | inside 3–5 of 6 | 32.1°–45.9° | 1 / 94.7° | `172` 17/1 | `o` / `dkedar` | `e` `172` / `y` `l` `k` | `l o` -11.3° / `yf` +31.9° | P2 `v` +26.2° | other ring, same ray, +6.3°, +1 row place |

### `aiiin`

| piece | from | part | angle | ¼ / from line | row | before / after | outward / inward | marks before / after | beak | relation to previous |
|---|---|---|---|---|---|---|---|---|---|---|
| `aiiin` | not on the wheel | | | | | | | | | |

### `chaiin`

| piece | from | part | angle | ¼ / from line | row | before / after | outward / inward | marks before / after | beak | relation to previous |
|---|---|---|---|---|---|---|---|---|---|---|
| `ee` | P1 #46 (258.7°) `shkeal` (83 places) | start 1–2 of 6, item read as `eeskeal` | 258.7°–268.1° | 4 / 319.1° | `169v` 10/4 | `l` / `dydas` | – / `169v` `t` | `d o l` -11.1° / `o k` +22.6° | P2 `169v` -2.8° |  |
| `aiin` | P3 #28 (256.1°) `aiin` (7 places) | whole | 256.1°–264.7° | 4 / 316.1° | `169v` 10/4 | `daiin` / `otal` | `p` `169v` `t` / `oteeody` | `172` -25.2° / `v` +33.6° | P2 `169v` +0.2° | other ring, same ray, -3.0°, +0 row places |

### `kedy`

| piece | from | part | angle | ¼ / from line | row | before / after | outward / inward | marks before / after | beak | relation to previous |
|---|---|---|---|---|---|---|---|---|---|---|
| `ke` | P3 #24 (207.2°) `kedar` (20 places) | start 1–2 of 4 | 207.2°–220.3° | 3 / 269.5° | `e` 16/3 | `sh` / `dal` | `y` `e` `172` `o` / `otodal` | `sh` -12.6° / `172` +21.4° | P1 `v` -17.4° |  |
| `dy` | P1 #35 (182.7°) `karody` (13 places) | end 4–5 of 5 | 182.7°–192.2° | 3 / 243.2° | `t` 11/3 | `dal` / `v` | – / `169v` `t` `r` | `a r` -24.0° / `v r` +11.9° | P2 `169v` -6.7° | other ring, -26.3°, -5 row places |

### `ody`

| piece | from | part | angle | ¼ / from line | row | before / after | outward / inward | marks before / after | beak | relation to previous |
|---|---|---|---|---|---|---|---|---|---|---|
| `ody` | P1 #35 (182.7°) `karody` (2 places) | end 3–5 of 5 | 182.7°–192.2° | 3 / 243.2° | `t` 11/3 | `dal` / `v` | – / `169v` `t` `r` | `a r` -24.0° / `v r` +11.9° | P2 `169v` -6.7° |  |

### `sheor`

| piece | from | part | angle | ¼ / from line | row | before / after | outward / inward | marks before / after | beak | relation to previous |
|---|---|---|---|---|---|---|---|---|---|---|
| `de` | P1 #14 (30.2°) `defo` (25 places) | start 1–2 of 4 | 30.2°–35.1° | 1 / 88.4° | `e` 16/1 | `okey` / `f` | – / `y` `e` | `l m` -19.9° / `f o` +8.4° | P2 `v` +32.5° |  |
| `eeor` | P3 #22 (181.9°) `tchor` (2 places) | end 2–5 of 5 | 181.9°–196.2° | 3 / 244.8° | `r` 12/3 | `vo` / `sh` | `169v` `t` `r` `170` / `teodar` | `vo` -12.7° / `sh` +12.1° | P1 `v` +7.3° | other ring, +156.4°, +30 row places |

### `chodaiin`

| piece | from | part | angle | ¼ / from line | row | before / after | outward / inward | marks before / after | beak | relation to previous |
|---|---|---|---|---|---|---|---|---|---|---|
| `eeod` | P3 #7 (8.1°) `okeeod` (3 places) | end 3–6 of 6 | 8.1°–20.1° | 1 / 69.8° | `170` 13/1 | `d` / `l` | `r` `170` / `e` `f` | `o d` -11.4° / `l o` +13.6° | P2 `169v` -17.4° |  |
| `aiin` | P4 #6 (337.1°) `aiin` (7 places) | whole | 337.1°–348.4° | 1 / 38.5° | `k` 7/1 | `m` / `d` | `ofchey` `shes` / – | `o v l r m` -27.5° / `d 170 e f s y l k x l r 171` +55.4° | P1 `vs` -8.3° | other ring, -31.4°, -6 row places |

### `ykaiin`

| piece | from | part | angle | ¼ / from line | row | before / after | outward / inward | marks before / after | beak | relation to previous |
|---|---|---|---|---|---|---|---|---|---|---|
| `y` | P1 #24 (100.2°) `y` (46 places) | whole | 100.2°–101.9° | 2 / 156.8° | `r` 12/2 | `s` / `daiir` | – / `r` | `s` -3.6° / `a r` +62.4° | P2 `169v` -10.8° |  |
| `k` | P2 #24 (74.8°, row 7/2) `k` (42 places) | whole | 74.8°–77.4° | 2 / 131.8° | `k` 7/2 | `x` / `m` | – / `yf` | – / – | P2 `v` -10.9° | other ring, -25.0°, -5 row places |
| `aiin` | P4 #6 (337.1°) `aiin` (7 places) | whole | 337.1°–348.4° | 1 / 38.5° | `k` 7/1 | `m` / `d` | `ofchey` `shes` / – | `o v l r m` -27.5° / `d 170 e f s y l k x l r 171` +55.4° | P1 `vs` -8.3° | other ring, -93.3°, -17 row places, same row place in another quadrant |

### `olkeedy`

| piece | from | part | angle | ¼ / from line | row | before / after | outward / inward | marks before / after | beak | relation to previous |
|---|---|---|---|---|---|---|---|---|---|---|
| `olk` | S (196.0°) `olkeedal` | start 1–3 of 7 | 196.0°–226.0° | 3 / 266.7° | `e` 16/3 | – / – | `teodar` `otodal` / – | – / – | P1 `v` -14.7° |  |
| `eedy` | P1 #27 (123.0°) `dshdy` (3 places) | end 3–6 of 6, item read as `dseedy` | 123.0°–130.3° | 2 / 182.4° | `e` 16/2 | `otey` / `dkals` | – / `e` `172` | `s y` -25.6° / `a r` +36.8° | P2 `v` +28.4° | other ring, -84.3°, -17 row places, same row place in another quadrant |

### `shdy`

| piece | from | part | angle | ¼ / from line | row | before / after | outward / inward | marks before / after | beak | relation to previous |
|---|---|---|---|---|---|---|---|---|---|---|
| `deedy` | P1 #27 (123.0°) `dshdy` | end 2–6 of 6, item read as `ddeedy` | 123.0°–130.3° | 2 / 182.4° | `e` 16/2 | `otey` / `dkals` | – / `e` `172` | `s y` -25.6° / `a r` +36.8° | P2 `v` +28.4° |  |

### `taiin`

| piece | from | part | angle | ¼ / from line | row | before / after | outward / inward | marks before / after | beak | relation to previous |
|---|---|---|---|---|---|---|---|---|---|---|
| `t` | P2 #11 (1.7°, row 11/1) `t` (17 places) | whole | 1.7°–5.7° | 1 / 59.4° | `t` 11/1 | `169v` / `r` | `soefchees` / `d` | – / – | P2 `169v` -7.0° |  |
| `aiin` | P4 #6 (337.1°) `aiin` (7 places) | whole | 337.1°–348.4° | 1 / 38.5° | `k` 7/1 | `m` / `d` | `ofchey` `shes` / – | `o v l r m` -27.5° / `d 170 e f s y l k x l r 171` +55.4° | P1 `vs` -8.3° | other ring, -20.9°, -4 row places |

### `tol`

| piece | from | part | angle | ¼ / from line | row | before / after | outward / inward | marks before / after | beak | relation to previous |
|---|---|---|---|---|---|---|---|---|---|---|
| `t` | P2 #11 (1.7°, row 11/1) `t` (17 places) | whole | 1.7°–5.7° | 1 / 59.4° | `t` 11/1 | `169v` / `r` | `soefchees` / `d` | – / – | P2 `169v` -7.0° |  |
| `ol` | P3 #10 (32.1°) `lkeeol` (3 places) | end 5–6 of 6 | 32.1°–45.9° | 1 / 94.7° | `172` 17/1 | `o` / `dkedar` | `e` `172` / `y` `l` `k` | `l o` -11.3° / `yf` +31.9° | P2 `v` +26.2° | other ring, +35.3°, +6 row places |

### `otchy`

| piece | from | part | angle | ¼ / from line | row | before / after | outward / inward | marks before / after | beak | relation to previous |
|---|---|---|---|---|---|---|---|---|---|---|
| `ot` | P1 #26 (114.1°) `otey` (8 places) | start 1–2 of 4 | 114.1°–119.9° | 2 / 172.7° | `171` 14/2 | `daiir` / `dshdy` | – / `171` `y` | `s y` -15.9° / `a r` +46.4° | P2 `169v` -26.7° |  |
| `eey` | P1 #30 (148.3°) `pchchy` (3 places) | end 4–6 of 6 | 148.3°–156.2° | 3 / 208.0° | `r` 4/3 | `oty` / `a` | – / `r` `v` | `s y` -51.2° / `a r` +11.1° | P2 `v` +2.7° | by +4 items, +35.3°, +7 row places |

### `qotol`

| piece | from | part | angle | ¼ / from line | row | before / after | outward / inward | marks before / after | beak | relation to previous |
|---|---|---|---|---|---|---|---|---|---|---|
| `qo` | P1 #40 (222.3°) `qokar` | start 1–2 of 4 | 222.3°–231.4° | 4 / 282.6° | `d` 3/4 | `daram` / `okal` | – / `l` `d` `r` | `v r` -27.6° / `d o l` +25.4° | P2 `v` +8.6° |  |
| `t` | P2 #62 (264.4°, row 11/4) `t` (17 places) | whole | 264.4°–269.2° | 4 / 322.6° | `t` 11/4 | `169v` / `r` | `shkeal` / `aiin` `otal` | – / – | P2 `169v` -6.2° | other ring, +40.0°, +8 row places |
| `ol` | S (196.0°) `olkeedal` (3 places) | start 1–2 of 7 | 196.0°–226.0° | 3 / 266.7° | `e` 16/3 | – / – | `teodar` `otodal` / – | – / – | P1 `v` -14.7° | other ring, -55.8°, -12 row places |

### `cthor`

| piece | from | part | angle | ¼ / from line | row | before / after | outward / inward | marks before / after | beak | relation to previous |
|---|---|---|---|---|---|---|---|---|---|---|
| `teeor` | P3 #22 (181.9°) `tchor` | whole | 181.9°–196.2° | 3 / 244.8° | `r` 12/3 | `vo` / `sh` | `169v` `t` `r` `170` / `teodar` | `vo` -12.7° / `sh` +12.1° | P1 `v` +7.3° |  |

### `kain`

| piece | from | part | angle | ¼ / from line | row | before / after | outward / inward | marks before / after | beak | relation to previous |
|---|---|---|---|---|---|---|---|---|---|---|
| `k` | P1 #49 (284.6°) `k` (42 places) | whole | 284.6°–287.4° | 4 / 341.7° | `171` 14/4 | `o` / `sher` | – / `171` | `o` -3.7° / – | P3 `v` +8.0° |  |
| `ain` | not on the wheel | | | | | | | | | |

### `qodaiin`

| piece | from | part | angle | ¼ / from line | row | before / after | outward / inward | marks before / after | beak | relation to previous |
|---|---|---|---|---|---|---|---|---|---|---|
| `qo` | P1 #40 (222.3°) `qokar` | start 1–2 of 4 | 222.3°–231.4° | 4 / 282.6° | `d` 3/4 | `daram` / `okal` | – / `l` `d` `r` | `v r` -27.6° / `d o l` +25.4° | P2 `v` +8.6° |  |
| `daiin` | P3 #27 (242.2°) `daiin` (3 places) | whole | 242.2°–253.3° | 4 / 303.5° | `m` 8/4 | `172` / `aiin` | `k` `m` `p` / `sheky` `oteeody` | `172` -12.6° / `v` +46.2° | P2 `v` -12.3° | other ring, +20.9°, +5 row places |

### `ches`

| piece | from | part | angle | ¼ / from line | row | before / after | outward / inward | marks before / after | beak | relation to previous |
|---|---|---|---|---|---|---|---|---|---|---|
| `eees` | P1 #9 (357.8°) `soefchees` (4 places) | end 6–9 of 9 | 357.8°–8.4° | 1 / 58.8° | `t` 11/1 | `d` / `l` | – / `169v` `t` | `o d` -8.4° / `l m` +9.7° | P2 `169v` -6.4° |  |

### `qoteey`

| piece | from | part | angle | ¼ / from line | row | before / after | outward / inward | marks before / after | beak | relation to previous |
|---|---|---|---|---|---|---|---|---|---|---|
| `qo` | P1 #40 (222.3°) `qokar` | start 1–2 of 4 | 222.3°–231.4° | 4 / 282.6° | `d` 3/4 | `daram` / `okal` | – / `l` `d` `r` | `v r` -27.6° / `d o l` +25.4° | P2 `v` +8.6° |  |
| `te` | P3 #22 (181.9°) `tchor` (5 places) | start 1–2 of 5 | 181.9°–196.2° | 3 / 244.8° | `r` 12/3 | `vo` / `sh` | `169v` `t` `r` `170` / `teodar` | `vo` -12.7° / `sh` +12.1° | P1 `v` +7.3° | other ring, -37.8°, -8 row places |
| `ey` | P1 #38 (202.3°) `okeey` (6 places) | end 4–5 of 5 | 202.3°–209.3° | 3 / 261.5° | `y` 15/3 | `r` / `daram` | – / `171` `y` | `v r` -6.5° / `d o l` +46.5° | P1 `v` -9.5° | other ring, +16.8°, +3 row places |

### `tar`

| piece | from | part | angle | ¼ / from line | row | before / after | outward / inward | marks before / after | beak | relation to previous |
|---|---|---|---|---|---|---|---|---|---|---|
| `tar` | S (255.0°) `otardaly` | inside 2–3 of 6 | 255.0°–306.0° | 4 / 336.2° | `170` 13/4 | – / – | `o` `v` `oteeody` `x` `s` `l` / – | – / – | P3 `v` +13.5° |  |

### `oteody`

| piece | from | part | angle | ¼ / from line | row | before / after | outward / inward | marks before / after | beak | relation to previous |
|---|---|---|---|---|---|---|---|---|---|---|
| `ot` | P1 #26 (114.1°) `otey` (8 places) | start 1–2 of 4 | 114.1°–119.9° | 2 / 172.7° | `171` 14/2 | `daiir` / `dshdy` | – / `171` `y` | `s y` -15.9° / `a r` +46.4° | P2 `169v` -26.7° |  |
| `eody` | P4 #32 (248.8°) `oteeody` | end 4–7 of 7 | 248.8°–269.0° | 4 / 314.6° | `169v` 10/4 | `sheky` / `x` | `daiin` `aiin` `otal` / `otardaly` | `o r y t l s d y` -130.5° / `x s l` +23.0° | P2 `169v` +1.7° | other ring, +141.9°, +30 row places |

### `choky`

| piece | from | part | angle | ¼ / from line | row | before / after | outward / inward | marks before / after | beak | relation to previous |
|---|---|---|---|---|---|---|---|---|---|---|
| `eeo` | P3 #7 (8.1°) `okeeod` (6 places) | inside 3–5 of 6 | 8.1°–20.1° | 1 / 69.8° | `170` 13/1 | `d` / `l` | `r` `170` / `e` `f` | `o d` -11.4° / `l o` +13.6° | P2 `169v` -17.4° |  |
| `ky` | P4 #31 (228.8°) `sheky` (9 places) | end 5–6 of 6, item read as `seeeky` | 228.8°–243.8° | 4 / 292.1° | `v` 5/4 | `otodal` / `oteeody` | `dal` `172` `daiin` / – | `o r y t l s d y` -107.9° / `x s l` +45.6° | P2 `v` -0.8° | other ring, -137.8°, -25 row places |

### `lshedy`

| piece | from | part | angle | ¼ / from line | row | before / after | outward / inward | marks before / after | beak | relation to previous |
|---|---|---|---|---|---|---|---|---|---|---|
| `l` | P1 #10 (9.4°) `l` (18 places) | whole | 9.4°–11.1° | 1 / 66.0° | `r` 12/1 | `soefchees` / `m` | – / `r` | `o d` -15.6° / `m` +2.5° | P2 `169v` -13.6° |  |
| `de` | P3 #4 (344.1°) `shes` (25 places) | start 1–2 of 5, item read as `deees` | 344.1°–353.1° | 1 / 44.3° | `f` 9/1 | `ofchey` / `o` | `m` `f` / `aiin` `d` | – / `o d` +14.1° | P2 `169v` +8.1° | other ring, -21.7°, -3 row places |
| `eedy` | P1 #27 (123.0°) `dshdy` (3 places) | end 3–6 of 6, item read as `dseedy` | 123.0°–130.3° | 2 / 182.4° | `e` 16/2 | `otey` / `dkals` | – / `e` `172` | `s y` -25.6° / `a r` +36.8° | P2 `v` +28.4° | other ring, +138.1°, +24 row places |

### `otor`

| piece | from | part | angle | ¼ / from line | row | before / after | outward / inward | marks before / after | beak | relation to previous |
|---|---|---|---|---|---|---|---|---|---|---|
| `ot` | P1 #26 (114.1°) `otey` (8 places) | start 1–2 of 4 | 114.1°–119.9° | 2 / 172.7° | `171` 14/2 | `daiir` / `dshdy` | – / `171` `y` | `s y` -15.9° / `a r` +46.4° | P2 `169v` -26.7° |  |
| `or` | P3 #22 (181.9°) `tchor` (4 places) | end 4–5 of 5 | 181.9°–196.2° | 3 / 244.8° | `r` 12/3 | `vo` / `sh` | `169v` `t` `r` `170` / `teodar` | `vo` -12.7° / `sh` +12.1° | P1 `v` +7.3° | other ring, +72.0°, +15 row places |

### `qokchedy`

| piece | from | part | angle | ¼ / from line | row | before / after | outward / inward | marks before / after | beak | relation to previous |
|---|---|---|---|---|---|---|---|---|---|---|
| `qo` | P1 #40 (222.3°) `qokar` | start 1–2 of 4 | 222.3°–231.4° | 4 / 282.6° | `d` 3/4 | `daram` / `okal` | – / `l` `d` `r` | `v r` -27.6° / `d o l` +25.4° | P2 `v` +8.6° |  |
| `ke` | P3 #24 (207.2°) `kedar` (20 places) | start 1–2 of 4 | 207.2°–220.3° | 3 / 269.5° | `e` 16/3 | `sh` / `dal` | `y` `e` `172` `o` / `otodal` | `sh` -12.6° / `172` +21.4° | P1 `v` -17.4° | other ring, -13.1°, -4 row places |
| `eedy` | P1 #27 (123.0°) `dshdy` (3 places) | end 3–6 of 6, item read as `dseedy` | 123.0°–130.3° | 2 / 182.4° | `e` 16/2 | `otey` / `dkals` | – / `e` `172` | `s y` -25.6° / `a r` +36.8° | P2 `v` +28.4° | other ring, -87.1°, -17 row places, same row place in another quadrant |

### `tedy`

| piece | from | part | angle | ¼ / from line | row | before / after | outward / inward | marks before / after | beak | relation to previous |
|---|---|---|---|---|---|---|---|---|---|---|
| `te` | P3 #22 (181.9°) `tchor` (5 places) | start 1–2 of 5 | 181.9°–196.2° | 3 / 244.8° | `r` 12/3 | `vo` / `sh` | `169v` `t` `r` `170` / `teodar` | `vo` -12.7° / `sh` +12.1° | P1 `v` +7.3° |  |
| `dy` | P1 #35 (182.7°) `karody` (13 places) | end 4–5 of 5 | 182.7°–192.2° | 3 / 243.2° | `t` 11/3 | `dal` / `v` | – / `169v` `t` `r` | `a r` -24.0° / `v r` +11.9° | P2 `169v` -6.7° | other ring, same ray, -1.6°, -1 row place |

### `chedaiin`

| piece | from | part | angle | ¼ / from line | row | before / after | outward / inward | marks before / after | beak | relation to previous |
|---|---|---|---|---|---|---|---|---|---|---|
| `eeedaiin` | P3 #16 (102.4°) `chedaiin` | whole | 102.4°–120.0° | 2 / 166.9° | `171` 14/2 | `y` / `k` | `170` `171` `y` / `r` `y` `t` | `s y` -13.5° / `k` +15.1° | P2 `169v` -20.9° |  |

### `chos`

| piece | from | part | angle | ¼ / from line | row | before / after | outward / inward | marks before / after | beak | relation to previous |
|---|---|---|---|---|---|---|---|---|---|---|
| `ee` | P1 #46 (258.7°) `shkeal` (83 places) | start 1–2 of 6, item read as `eeskeal` | 258.7°–268.1° | 4 / 319.1° | `169v` 10/4 | `l` / `dydas` | – / `169v` `t` | `d o l` -11.1° / `o k` +22.6° | P2 `169v` -2.8° |  |
| `os` | P1 #3 (323.5°) `soeos` (3 places) | end 4–5 of 5 | 323.5°–330.8° | 1 / 22.9° | `r` 4/1 | `saly` / `vs` | – / `r` `v` | `v` -18.0° / `vs ar` +12.4° | P2 `v` +2.6° | by +8 items, +63.7°, +11 row places |

### `choty`

| piece | from | part | angle | ¼ / from line | row | before / after | outward / inward | marks before / after | beak | relation to previous |
|---|---|---|---|---|---|---|---|---|---|---|
| `ee` | P1 #46 (258.7°) `shkeal` (83 places) | start 1–2 of 6, item read as `eeskeal` | 258.7°–268.1° | 4 / 319.1° | `169v` 10/4 | `l` / `dydas` | – / `169v` `t` | `d o l` -11.1° / `o k` +22.6° | P2 `169v` -2.8° |  |
| `oty` | P1 #29 (143.8°) `oty` | whole | 143.8°–147.7° | 3 / 201.5° | `d` 3/3 | `dkals` / `pchchy` | – / `d` | `s y` -44.7° / `a r` +17.7° | P2 `v` +9.3° | by -17 items, -117.7°, -24 row places |

### `lkeey`

| piece | from | part | angle | ¼ / from line | row | before / after | outward / inward | marks before / after | beak | relation to previous |
|---|---|---|---|---|---|---|---|---|---|---|
| `lk` | P3 #10 (32.1°) `lkeeol` (2 places) | start 1–2 of 6 | 32.1°–45.9° | 1 / 94.7° | `172` 17/1 | `o` / `dkedar` | `e` `172` / `y` `l` `k` | `l o` -11.3° / `yf` +31.9° | P2 `v` +26.2° |  |
| `eey` | P3 #3 (329.3°) `ofchey` (3 places) | end 4–6 of 6 | 329.3°–341.9° | 1 / 31.3° | `x` 6/1 | `otey` / `shes` | `v` `x` `k` / `m` `aiin` | – / `o d` +27.1° | P1 `vs` -1.2° | by -7 items, -63.4°, -11 row places |

### `lor`

| piece | from | part | angle | ¼ / from line | row | before / after | outward / inward | marks before / after | beak | relation to previous |
|---|---|---|---|---|---|---|---|---|---|---|
| `l` | P1 #10 (9.4°) `l` (18 places) | whole | 9.4°–11.1° | 1 / 66.0° | `r` 12/1 | `soefchees` / `m` | – / `r` | `o d` -15.6° / `m` +2.5° | P2 `169v` -13.6° |  |
| `or` | S (224.0°) `ocfhor` (4 places) | end 5–6 of 6, item read as `ofeeor` | 224.0°–224.0° | 4 / 279.7° | `l` 2/4 | – / – | `otodal` / – | – / – | P2 `v` +11.5° | other ring, -146.3°, -27 row places |

### `olchedy`

| piece | from | part | angle | ¼ / from line | row | before / after | outward / inward | marks before / after | beak | relation to previous |
|---|---|---|---|---|---|---|---|---|---|---|
| `ol` | P1 #19 (61.8°) `ofol` (3 places) | end 3–4 of 4 | 61.8°–67.2° | 2 / 120.2° | `v` 5/2 | `sh` / `sar` | – / `r` `v` | `sh` -7.6° / `s y` +36.6° | P2 `v` +0.7° |  |
| `ee` | P3 #16 (102.4°) `chedaiin` (83 places) | start 1–2 of 5 | 102.4°–120.0° | 2 / 166.9° | `171` 14/2 | `y` / `k` | `170` `171` `y` / `r` `y` `t` | `s y` -13.5° / `k` +15.1° | P2 `169v` -20.9° | other ring, +46.7°, +9 row places |
| `edy` | P1 #27 (123.0°) `dshdy` (6 places) | end 4–6 of 6, item read as `dseedy` | 123.0°–130.3° | 2 / 182.4° | `e` 16/2 | `otey` / `dkals` | – / `e` `172` | `s y` -25.6° / `a r` +36.8° | P2 `v` +28.4° | other ring, +15.5°, +2 row places |

### `ytaiin`

| piece | from | part | angle | ¼ / from line | row | before / after | outward / inward | marks before / after | beak | relation to previous |
|---|---|---|---|---|---|---|---|---|---|---|
| `yt` | P1 #22 (89.5°) `yty` | start 1–2 of 3 | 89.5°–94.3° | 2 / 147.7° | `169v` 10/2 | `ddal` / `s` | – / `169v` `t` | `sh` -35.0° / `s y` +9.1° | P2 `169v` -1.6° |  |
| `aiin` | P4 #6 (337.1°) `aiin` (7 places) | whole | 337.1°–348.4° | 1 / 38.5° | `k` 7/1 | `m` / `d` | `ofchey` `shes` / – | `o v l r m` -27.5° / `d 170 e f s y l k x l r 171` +55.4° | P1 `vs` -8.3° | other ring, -109.2°, -20 row places |

### `chees`

| piece | from | part | angle | ¼ / from line | row | before / after | outward / inward | marks before / after | beak | relation to previous |
|---|---|---|---|---|---|---|---|---|---|---|
| `eeees` | P1 #9 (357.8°) `soefchees` | end 5–9 of 9 | 357.8°–8.4° | 1 / 58.8° | `t` 11/1 | `d` / `l` | – / `169v` `t` | `o d` -8.4° / `l m` +9.7° | P2 `169v` -6.4° |  |

### `lol`

| piece | from | part | angle | ¼ / from line | row | before / after | outward / inward | marks before / after | beak | relation to previous |
|---|---|---|---|---|---|---|---|---|---|---|
| `l` | P1 #10 (9.4°) `l` (18 places) | whole | 9.4°–11.1° | 1 / 66.0° | `r` 12/1 | `soefchees` / `m` | – / `r` | `o d` -15.6° / `m` +2.5° | P2 `169v` -13.6° |  |
| `ol` | P3 #10 (32.1°) `lkeeol` (3 places) | end 5–6 of 6 | 32.1°–45.9° | 1 / 94.7° | `172` 17/1 | `o` / `dkedar` | `e` `172` / `y` `l` `k` | `l o` -11.3° / `yf` +31.9° | P2 `v` +26.2° | other ring, +28.7°, +5 row places |

### `olkeey`

| piece | from | part | angle | ¼ / from line | row | before / after | outward / inward | marks before / after | beak | relation to previous |
|---|---|---|---|---|---|---|---|---|---|---|
| `ol` | P1 #19 (61.8°) `ofol` (3 places) | end 3–4 of 4 | 61.8°–67.2° | 2 / 120.2° | `v` 5/2 | `sh` / `sar` | – / `r` `v` | `sh` -7.6° / `s y` +36.6° | P2 `v` +0.7° |  |
| `keey` | P1 #38 (202.3°) `okeey` | end 2–5 of 5 | 202.3°–209.3° | 3 / 261.5° | `y` 15/3 | `r` / `daram` | – / `171` `y` | `v r` -6.5° / `d o l` +46.5° | P1 `v` -9.5° | by +19 items, +141.3°, +27 row places |

### `cheos`

| piece | from | part | angle | ¼ / from line | row | before / after | outward / inward | marks before / after | beak | relation to previous |
|---|---|---|---|---|---|---|---|---|---|---|
| `ee` | P1 #46 (258.7°) `shkeal` (83 places) | start 1–2 of 6, item read as `eeskeal` | 258.7°–268.1° | 4 / 319.1° | `169v` 10/4 | `l` / `dydas` | – / `169v` `t` | `d o l` -11.1° / `o k` +22.6° | P2 `169v` -2.8° |  |
| `eos` | P1 #3 (323.5°) `soeos` | end 3–5 of 5 | 323.5°–330.8° | 1 / 22.9° | `r` 4/1 | `saly` / `vs` | – / `r` `v` | `v` -18.0° / `vs ar` +12.4° | P2 `v` +2.6° | by +8 items, +63.7°, +11 row places |

### `kol`

| piece | from | part | angle | ¼ / from line | row | before / after | outward / inward | marks before / after | beak | relation to previous |
|---|---|---|---|---|---|---|---|---|---|---|
| `k` | P1 #49 (284.6°) `k` (42 places) | whole | 284.6°–287.4° | 4 / 341.7° | `171` 14/4 | `o` / `sher` | – / `171` | `o` -3.7° / – | P3 `v` +8.0° |  |
| `ol` | S (196.0°) `olkeedal` (3 places) | start 1–2 of 7 | 196.0°–226.0° | 3 / 266.7° | `e` 16/3 | – / – | `teodar` `otodal` / – | – / – | P1 `v` -14.7° | other ring, -75.0°, -15 row places |

### `lkeedy`

| piece | from | part | angle | ¼ / from line | row | before / after | outward / inward | marks before / after | beak | relation to previous |
|---|---|---|---|---|---|---|---|---|---|---|
| `lk` | P3 #10 (32.1°) `lkeeol` (2 places) | start 1–2 of 6 | 32.1°–45.9° | 1 / 94.7° | `172` 17/1 | `o` / `dkedar` | `e` `172` / `y` `l` `k` | `l o` -11.3° / `yf` +31.9° | P2 `v` +26.2° |  |
| `eedy` | P1 #27 (123.0°) `dshdy` (3 places) | end 3–6 of 6, item read as `dseedy` | 123.0°–130.3° | 2 / 182.4° | `e` 16/2 | `otey` / `dkals` | – / `e` `172` | `s y` -25.6° / `a r` +36.8° | P2 `v` +28.4° | other ring, +87.7°, +16 row places |

### `okeody`

| piece | from | part | angle | ¼ / from line | row | before / after | outward / inward | marks before / after | beak | relation to previous |
|---|---|---|---|---|---|---|---|---|---|---|
| `ok` | P1 #6 (343.6°) `okees` (9 places) | start 1–2 of 5 | 343.6°–350.1° | 1 / 42.6° | `m` 8/1 | `ar` / `o` | – / `m` `f` | `vs ar` -7.3° / `o d` +7.8° | P2 `169v` +9.8° |  |
| `eody` | P4 #32 (248.8°) `oteeody` | end 4–7 of 7 | 248.8°–269.0° | 4 / 314.6° | `169v` 10/4 | `sheky` / `x` | `daiin` `aiin` `otal` / `otardaly` | `o r y t l s d y` -130.5° / `x s l` +23.0° | P2 `169v` +1.7° | other ring, -87.9°, -15 row places |

### `oteol`

| piece | from | part | angle | ¼ / from line | row | before / after | outward / inward | marks before / after | beak | relation to previous |
|---|---|---|---|---|---|---|---|---|---|---|
| `ot` | P1 #26 (114.1°) `otey` (8 places) | start 1–2 of 4 | 114.1°–119.9° | 2 / 172.7° | `171` 14/2 | `daiir` / `dshdy` | – / `171` `y` | `s y` -15.9° / `a r` +46.4° | P2 `169v` -26.7° |  |
| `eol` | P3 #10 (32.1°) `lkeeol` | end 4–6 of 6 | 32.1°–45.9° | 1 / 94.7° | `172` 17/1 | `o` / `dkedar` | `e` `172` / `y` `l` `k` | `l o` -11.3° / `yf` +31.9° | P2 `v` +26.2° | other ring, -78.0°, -14 row places |

### `sy`

| piece | from | part | angle | ¼ / from line | row | before / after | outward / inward | marks before / after | beak | relation to previous |
|---|---|---|---|---|---|---|---|---|---|---|
| `s` | P1 #23 (96.2°) `s` (49 places) | whole | 96.2°–98.8° | 2 / 153.2° | `t` 11/2 | `yty` / `y` | – / `t` `r` | `sh` -40.6° / `y` +3.5° | P2 `169v` -7.2° |  |
| `y` | P3 #15 (96.3°) `y` (46 places) | whole | 96.3°–99.0° | 2 / 153.4° | `t` 11/2 | `s` / `chedaiin` | `t` `r` / `o` | `s` -5.2° / `k` +28.7° | P2 `169v` -7.3° | other ring, same ray, +0.1°, +0 row places |

### `kchy`

| piece | from | part | angle | ¼ / from line | row | before / after | outward / inward | marks before / after | beak | relation to previous |
|---|---|---|---|---|---|---|---|---|---|---|
| `keey` | P1 #38 (202.3°) `okeey` | end 2–5 of 5 | 202.3°–209.3° | 3 / 261.5° | `y` 15/3 | `r` / `daram` | – / `171` `y` | `v r` -6.5° / `d o l` +46.5° | P1 `v` -9.5° |  |

### `oiin`

| piece | from | part | angle | ¼ / from line | row | before / after | outward / inward | marks before / after | beak | relation to previous |
|---|---|---|---|---|---|---|---|---|---|---|
| `o` | P1 #7 (351.2°) `o` (58 places) | whole | 351.2°–352.5° | 1 / 47.6° | `f` 9/1 | `okees` / `d` | – / `f` | `vs ar` -12.3° / `d` +2.8° | P2 `169v` +4.8° |  |
| `i` | not on the wheel | | | | | | | | | |
| `n` | not on the wheel | | | | | | | | | |

### `pchedy`

| piece | from | part | angle | ¼ / from line | row | before / after | outward / inward | marks before / after | beak | relation to previous |
|---|---|---|---|---|---|---|---|---|---|---|
| `pe` | P1 #30 (148.3°) `pchchy` | start 1–2 of 6 | 148.3°–156.2° | 3 / 208.0° | `r` 4/3 | `oty` / `a` | – / `r` `v` | `s y` -51.2° / `a r` +11.1° | P2 `v` +2.7° |  |
| `eedy` | P1 #27 (123.0°) `dshdy` (3 places) | end 3–6 of 6, item read as `dseedy` | 123.0°–130.3° | 2 / 182.4° | `e` 16/2 | `otey` / `dkals` | – / `e` `172` | `s y` -25.6° / `a r` +36.8° | P2 `v` +28.4° | by -3 items, -25.6°, -5 row places |

### `ykar`

| piece | from | part | angle | ¼ / from line | row | before / after | outward / inward | marks before / after | beak | relation to previous |
|---|---|---|---|---|---|---|---|---|---|---|
| `y` | P1 #24 (100.2°) `y` (46 places) | whole | 100.2°–101.9° | 2 / 156.8° | `r` 12/2 | `s` / `daiir` | – / `r` | `s` -3.6° / `a r` +62.4° | P2 `169v` -10.8° |  |
| `kar` | P1 #35 (182.7°) `karody` (2 places) | start 1–2 of 5 | 182.7°–192.2° | 3 / 243.2° | `t` 11/3 | `dal` / `v` | – / `169v` `t` `r` | `a r` -24.0° / `v r` +11.9° | P2 `169v` -6.7° | by +11 items, +86.4°, +16 row places |

### `ckhy`

| piece | from | part | angle | ¼ / from line | row | before / after | outward / inward | marks before / after | beak | relation to previous |
|---|---|---|---|---|---|---|---|---|---|---|
| `eeky` | P4 #31 (228.8°) `sheky` (6 places) | end 3–6 of 6, item read as `seeeky` | 228.8°–243.8° | 4 / 292.1° | `v` 5/4 | `otodal` / `oteeody` | `dal` `172` `daiin` / – | `o r y t l s d y` -107.9° / `x s l` +45.6° | P2 `v` -0.8° |  |

### `okor`

| piece | from | part | angle | ¼ / from line | row | before / after | outward / inward | marks before / after | beak | relation to previous |
|---|---|---|---|---|---|---|---|---|---|---|
| `ok` | P1 #6 (343.6°) `okees` (9 places) | start 1–2 of 5 | 343.6°–350.1° | 1 / 42.6° | `m` 8/1 | `ar` / `o` | – / `m` `f` | `vs ar` -7.3° / `o d` +7.8° | P2 `169v` +9.8° |  |
| `or` | S (224.0°) `ocfhor` (4 places) | end 5–6 of 6, item read as `ofeeor` | 224.0°–224.0° | 4 / 279.7° | `l` 2/4 | – / – | `otodal` / – | – / – | P2 `v` +11.5° | other ring, -122.8°, -23 row places |

### `otchedy`

| piece | from | part | angle | ¼ / from line | row | before / after | outward / inward | marks before / after | beak | relation to previous |
|---|---|---|---|---|---|---|---|---|---|---|
| `ote` | P1 #26 (114.1°) `otey` (3 places) | start 1–3 of 4 | 114.1°–119.9° | 2 / 172.7° | `171` 14/2 | `daiir` / `dshdy` | – / `171` `y` | `s y` -15.9° / `a r` +46.4° | P2 `169v` -26.7° |  |
| `eedy` | P1 #27 (123.0°) `dshdy` (3 places) | end 3–6 of 6, item read as `dseedy` | 123.0°–130.3° | 2 / 182.4° | `e` 16/2 | `otey` / `dkals` | – / `e` `172` | `s y` -25.6° / `a r` +36.8° | P2 `v` +28.4° | neighbouring item, +9.7°, +2 row places |

### `chedar`

| piece | from | part | angle | ¼ / from line | row | before / after | outward / inward | marks before / after | beak | relation to previous |
|---|---|---|---|---|---|---|---|---|---|---|
| `eee` | P3 #16 (102.4°) `chedaiin` (16 places) | start 1–3 of 5 | 102.4°–120.0° | 2 / 166.9° | `171` 14/2 | `y` / `k` | `170` `171` `y` / `r` `y` `t` | `s y` -13.5° / `k` +15.1° | P2 `169v` -20.9° |  |
| `dar` | P4 #28 (160.6°) `dar` (7 places) | whole | 160.6°–172.4° | 3 / 222.2° | `k` 7/3 | `y` / `teodar` | `deeodal` / – | `o r y t l s d y` -38.1° / `x s l` +115.5° | P3 `vo` +9.8° | other ring, +55.3°, +10 row places |

### `dshedy`

| piece | from | part | angle | ¼ / from line | row | before / after | outward / inward | marks before / after | beak | relation to previous |
|---|---|---|---|---|---|---|---|---|---|---|
| `dde` | P1 #27 (123.0°) `dshdy` | start 1–3 of 6, item read as `ddeedy` | 123.0°–130.3° | 2 / 182.4° | `e` 16/2 | `otey` / `dkals` | – / `e` `172` | `s y` -25.6° / `a r` +36.8° | P2 `v` +28.4° |  |
| `eedy` | P1 #27 (123.0°) `dshdy` (3 places) | end 3–6 of 6, item read as `dseedy` | 123.0°–130.3° | 2 / 182.4° | `e` 16/2 | `otey` / `dkals` | – / `e` `172` | `s y` -25.6° / `a r` +36.8° | P2 `v` +28.4° | same item |

### `lkain`

| piece | from | part | angle | ¼ / from line | row | before / after | outward / inward | marks before / after | beak | relation to previous |
|---|---|---|---|---|---|---|---|---|---|---|
| `lk` | P3 #10 (32.1°) `lkeeol` (2 places) | start 1–2 of 6 | 32.1°–45.9° | 1 / 94.7° | `172` 17/1 | `o` / `dkedar` | `e` `172` / `y` `l` `k` | `l o` -11.3° / `yf` +31.9° | P2 `v` +26.2° |  |
| `ain` | not on the wheel | | | | | | | | | |

### `olkain`

| piece | from | part | angle | ¼ / from line | row | before / after | outward / inward | marks before / after | beak | relation to previous |
|---|---|---|---|---|---|---|---|---|---|---|
| `olk` | S (196.0°) `olkeedal` | start 1–3 of 7 | 196.0°–226.0° | 3 / 266.7° | `e` 16/3 | – / – | `teodar` `otodal` / – | – / – | P1 `v` -14.7° |  |
| `ain` | not on the wheel | | | | | | | | | |

### `oraiin`

| piece | from | part | angle | ¼ / from line | row | before / after | outward / inward | marks before / after | beak | relation to previous |
|---|---|---|---|---|---|---|---|---|---|---|
| `or` | P3 #22 (181.9°) `tchor` (4 places) | end 4–5 of 5 | 181.9°–196.2° | 3 / 244.8° | `r` 12/3 | `vo` / `sh` | `169v` `t` `r` `170` / `teodar` | `vo` -12.7° / `sh` +12.1° | P1 `v` +7.3° |  |
| `aiin` | P3 #28 (256.1°) `aiin` (7 places) | whole | 256.1°–264.7° | 4 / 316.1° | `169v` 10/4 | `daiin` / `otal` | `p` `169v` `t` / `oteeody` | `172` -25.2° / `v` +33.6° | P2 `169v` +0.2° | by +6 items, +71.3°, +15 row places |

### `shar`

| piece | from | part | angle | ¼ / from line | row | before / after | outward / inward | marks before / after | beak | relation to previous |
|---|---|---|---|---|---|---|---|---|---|---|
| `dee` | P1 #27 (123.0°) `dshdy` (14 places) | start 1–3 of 6, item read as `deesdy` | 123.0°–130.3° | 2 / 182.4° | `e` 16/2 | `otey` / `dkals` | – / `e` `172` | `s y` -25.6° / `a r` +36.8° | P2 `v` +28.4° |  |
| `ar` | P4 #19 (85.9°) `ar` (20 places) | whole | 85.9°–93.3° | 2 / 145.3° | `169v` 10/2 | `171` / `o` | `aros` `s` / – | `d 170 e f s y l k x l r 171` -51.4° / `o r y t l s d y` +38.8° | P2 `169v` +0.7° | other ring, -37.0°, -6 row places |

### `sheky`

| piece | from | part | angle | ¼ / from line | row | before / after | outward / inward | marks before / after | beak | relation to previous |
|---|---|---|---|---|---|---|---|---|---|---|
| `deeeky` | P4 #31 (228.8°) `sheky` | whole, item read as `deeeky` | 228.8°–243.8° | 4 / 292.1° | `v` 5/4 | `otodal` / `oteeody` | `dal` `172` `daiin` / – | `o r y t l s d y` -107.9° / `x s l` +45.6° | P2 `v` -0.8° |  |

### `tchedy`

| piece | from | part | angle | ¼ / from line | row | before / after | outward / inward | marks before / after | beak | relation to previous |
|---|---|---|---|---|---|---|---|---|---|---|
| `te` | P3 #22 (181.9°) `tchor` (5 places) | start 1–2 of 5 | 181.9°–196.2° | 3 / 244.8° | `r` 12/3 | `vo` / `sh` | `169v` `t` `r` `170` / `teodar` | `vo` -12.7° / `sh` +12.1° | P1 `v` +7.3° |  |
| `eedy` | P1 #27 (123.0°) `dshdy` (3 places) | end 3–6 of 6, item read as `dseedy` | 123.0°–130.3° | 2 / 182.4° | `e` 16/2 | `otey` / `dkals` | – / `e` `172` | `s y` -25.6° / `a r` +36.8° | P2 `v` +28.4° | other ring, -62.4°, -13 row places |

### `okam`

| piece | from | part | angle | ¼ / from line | row | before / after | outward / inward | marks before / after | beak | relation to previous |
|---|---|---|---|---|---|---|---|---|---|---|
| `ok` | P1 #6 (343.6°) `okees` (9 places) | start 1–2 of 5 | 343.6°–350.1° | 1 / 42.6° | `m` 8/1 | `ar` / `o` | – / `m` `f` | `vs ar` -7.3° / `o d` +7.8° | P2 `169v` +9.8° |  |
| `am` | P1 #17 (43.8°) `rkedam` (3 places) | end 5 of 5 | 43.8°–52.5° | 2 / 103.8° | `o` 1/2 | `o` / `sh` | – / `o` `l` | `f o` -7.0° / `sh` +8.8° | P2 `v` +17.1° | by +11 items, +61.3°, +10 row places |

### `os`

| piece | from | part | angle | ¼ / from line | row | before / after | outward / inward | marks before / after | beak | relation to previous |
|---|---|---|---|---|---|---|---|---|---|---|
| `os` | P1 #3 (323.5°) `soeos` (3 places) | end 4–5 of 5 | 323.5°–330.8° | 1 / 22.9° | `r` 4/1 | `saly` / `vs` | – / `r` `v` | `v` -18.0° / `vs ar` +12.4° | P2 `v` +2.6° |  |

### `otchdy`

| piece | from | part | angle | ¼ / from line | row | before / after | outward / inward | marks before / after | beak | relation to previous |
|---|---|---|---|---|---|---|---|---|---|---|
| `ot` | P1 #26 (114.1°) `otey` (8 places) | start 1–2 of 4 | 114.1°–119.9° | 2 / 172.7° | `171` 14/2 | `daiir` / `dshdy` | – / `171` `y` | `s y` -15.9° / `a r` +46.4° | P2 `169v` -26.7° |  |
| `eedy` | P1 #27 (123.0°) `dshdy` (3 places) | end 3–6 of 6, item read as `dseedy` | 123.0°–130.3° | 2 / 182.4° | `e` 16/2 | `otey` / `dkals` | – / `e` `172` | `s y` -25.6° / `a r` +36.8° | P2 `v` +28.4° | neighbouring item, +9.7°, +2 row places |

### `otchey`

| piece | from | part | angle | ¼ / from line | row | before / after | outward / inward | marks before / after | beak | relation to previous |
|---|---|---|---|---|---|---|---|---|---|---|
| `ot` | P1 #26 (114.1°) `otey` (8 places) | start 1–2 of 4 | 114.1°–119.9° | 2 / 172.7° | `171` 14/2 | `daiir` / `dshdy` | – / `171` `y` | `s y` -15.9° / `a r` +46.4° | P2 `169v` -26.7° |  |
| `eeey` | P1 #30 (148.3°) `pchchy` (2 places) | end 3–6 of 6 | 148.3°–156.2° | 3 / 208.0° | `r` 4/3 | `oty` / `a` | – / `r` `v` | `s y` -51.2° / `a r` +11.1° | P2 `v` +2.7° | by +4 items, +35.3°, +7 row places |

### `qokeody`

| piece | from | part | angle | ¼ / from line | row | before / after | outward / inward | marks before / after | beak | relation to previous |
|---|---|---|---|---|---|---|---|---|---|---|
| `qok` | P1 #40 (222.3°) `qokar` | start 1–3 of 4 | 222.3°–231.4° | 4 / 282.6° | `d` 3/4 | `daram` / `okal` | – / `l` `d` `r` | `v r` -27.6° / `d o l` +25.4° | P2 `v` +8.6° |  |
| `eody` | P4 #32 (248.8°) `oteeody` | end 4–7 of 7 | 248.8°–269.0° | 4 / 314.6° | `169v` 10/4 | `sheky` / `x` | `daiin` `aiin` `otal` / `otardaly` | `o r y t l s d y` -130.5° / `x s l` +23.0° | P2 `169v` +1.7° | other ring, +32.0°, +7 row places |

### `sheckhy`

| piece | from | part | angle | ¼ / from line | row | before / after | outward / inward | marks before / after | beak | relation to previous |
|---|---|---|---|---|---|---|---|---|---|---|
| `ee` | P1 #46 (258.7°) `shkeal` (83 places) | start 1–2 of 6, item read as `eeskeal` | 258.7°–268.1° | 4 / 319.1° | `169v` 10/4 | `l` / `dydas` | – / `169v` `t` | `d o l` -11.1° / `o k` +22.6° | P2 `169v` -2.8° |  |
| `deeeky` | P4 #31 (228.8°) `sheky` | whole, item read as `deeeky` | 228.8°–243.8° | 4 / 292.1° | `v` 5/4 | `otodal` / `oteeody` | `dal` `172` `daiin` / – | `o r y t l s d y` -107.9° / `x s l` +45.6° | P2 `v` -0.8° | other ring, -27.1°, -5 row places |

### `okchey`

| piece | from | part | angle | ¼ / from line | row | before / after | outward / inward | marks before / after | beak | relation to previous |
|---|---|---|---|---|---|---|---|---|---|---|
| `ok` | P1 #6 (343.6°) `okees` (9 places) | start 1–2 of 5 | 343.6°–350.1° | 1 / 42.6° | `m` 8/1 | `ar` / `o` | – / `m` `f` | `vs ar` -7.3° / `o d` +7.8° | P2 `169v` +9.8° |  |
| `eeey` | P3 #3 (329.3°) `ofchey` (2 places) | end 3–6 of 6 | 329.3°–341.9° | 1 / 31.3° | `x` 6/1 | `otey` / `shes` | `v` `x` `k` / `m` `aiin` | – / `o d` +27.1° | P1 `vs` -1.2° | other ring, -11.2°, -2 row places |

### `qokor`

| piece | from | part | angle | ¼ / from line | row | before / after | outward / inward | marks before / after | beak | relation to previous |
|---|---|---|---|---|---|---|---|---|---|---|
| `qok` | P1 #40 (222.3°) `qokar` | start 1–3 of 4 | 222.3°–231.4° | 4 / 282.6° | `d` 3/4 | `daram` / `okal` | – / `l` `d` `r` | `v r` -27.6° / `d o l` +25.4° | P2 `v` +8.6° |  |
| `or` | S (224.0°) `ocfhor` (4 places) | end 5–6 of 6, item read as `ofeeor` | 224.0°–224.0° | 4 / 279.7° | `l` 2/4 | – / – | `otodal` / – | – / – | P2 `v` +11.5° | other ring, same ray, -2.9°, -1 row place |

### `shcthy`

| piece | from | part | angle | ¼ / from line | row | before / after | outward / inward | marks before / after | beak | relation to previous |
|---|---|---|---|---|---|---|---|---|---|---|
| `de` | P1 #14 (30.2°) `defo` (25 places) | start 1–2 of 4 | 30.2°–35.1° | 1 / 88.4° | `e` 16/1 | `okey` / `f` | – / `y` `e` | `l m` -19.9° / `f o` +8.4° | P2 `v` +32.5° |  |
| `eeety` | P3 #18 (130.9°) `chety` | whole | 130.9°–141.6° | 3 / 192.0° | `o` 1/3 | `k` / `x` | `172` `o` `l` / `s` | `k` -10.0° / `x` +12.4° | P2 `v` +18.8° | other ring, +103.6°, +19 row places |

### `ykeedy`

| piece | from | part | angle | ¼ / from line | row | before / after | outward / inward | marks before / after | beak | relation to previous |
|---|---|---|---|---|---|---|---|---|---|---|
| `y` | P1 #24 (100.2°) `y` (46 places) | whole | 100.2°–101.9° | 2 / 156.8° | `r` 12/2 | `s` / `daiir` | – / `r` | `s` -3.6° / `a r` +62.4° | P2 `169v` -10.8° |  |
| `ke` | P3 #24 (207.2°) `kedar` (20 places) | start 1–2 of 4 | 207.2°–220.3° | 3 / 269.5° | `e` 16/3 | `sh` / `dal` | `y` `e` `172` `o` / `otodal` | `sh` -12.6° / `172` +21.4° | P1 `v` -17.4° | other ring, +112.7°, +21 row places |
| `edy` | P1 #27 (123.0°) `dshdy` (6 places) | end 4–6 of 6, item read as `dseedy` | 123.0°–130.3° | 2 / 182.4° | `e` 16/2 | `otey` / `dkals` | – / `e` `172` | `s y` -25.6° / `a r` +36.8° | P2 `v` +28.4° | other ring, -87.1°, -17 row places, same row place in another quadrant |

### `chckhey`

| piece | from | part | angle | ¼ / from line | row | before / after | outward / inward | marks before / after | beak | relation to previous |
|---|---|---|---|---|---|---|---|---|---|---|
| `eee` | P3 #16 (102.4°) `chedaiin` (16 places) | start 1–3 of 5 | 102.4°–120.0° | 2 / 166.9° | `171` 14/2 | `y` / `k` | `170` `171` `y` / `r` `y` `t` | `s y` -13.5° / `k` +15.1° | P2 `169v` -20.9° |  |
| `keey` | P1 #38 (202.3°) `okeey` | end 2–5 of 5 | 202.3°–209.3° | 3 / 261.5° | `y` 15/3 | `r` / `daram` | – / `171` `y` | `v r` -6.5° / `d o l` +46.5° | P1 `v` -9.5° | other ring, +94.6°, +18 row places |

### `daly`

| piece | from | part | angle | ¼ / from line | row | before / after | outward / inward | marks before / after | beak | relation to previous |
|---|---|---|---|---|---|---|---|---|---|---|
| `daly` | S (255.0°) `otardaly` | end 4–6 of 6 | 255.0°–306.0° | 4 / 336.2° | `170` 13/4 | – / – | `o` `v` `oteeody` `x` `s` `l` / – | – / – | P3 `v` +13.5° |  |

### `ky`

| piece | from | part | angle | ¼ / from line | row | before / after | outward / inward | marks before / after | beak | relation to previous |
|---|---|---|---|---|---|---|---|---|---|---|
| `ky` | P4 #31 (228.8°) `sheky` (9 places) | end 5–6 of 6, item read as `seeeky` | 228.8°–243.8° | 4 / 292.1° | `v` 5/4 | `otodal` / `oteeody` | `dal` `172` `daiin` / – | `o r y t l s d y` -107.9° / `x s l` +45.6° | P2 `v` -0.8° |  |

### `okchy`

| piece | from | part | angle | ¼ / from line | row | before / after | outward / inward | marks before / after | beak | relation to previous |
|---|---|---|---|---|---|---|---|---|---|---|
| `okeey` | P1 #38 (202.3°) `okeey` | whole | 202.3°–209.3° | 3 / 261.5° | `y` 15/3 | `r` / `daram` | – / `171` `y` | `v r` -6.5° / `d o l` +46.5° | P1 `v` -9.5° |  |

### `olkaiin`

| piece | from | part | angle | ¼ / from line | row | before / after | outward / inward | marks before / after | beak | relation to previous |
|---|---|---|---|---|---|---|---|---|---|---|
| `olk` | S (196.0°) `olkeedal` | start 1–3 of 7 | 196.0°–226.0° | 3 / 266.7° | `e` 16/3 | – / – | `teodar` `otodal` / – | – / – | P1 `v` -14.7° |  |
| `aiin` | P3 #28 (256.1°) `aiin` (7 places) | whole | 256.1°–264.7° | 4 / 316.1° | `169v` 10/4 | `daiin` / `otal` | `p` `169v` `t` / `oteeody` | `172` -25.2° / `v` +33.6° | P2 `169v` +0.2° | other ring, +49.4°, +11 row places |

### `qopchedy`

| piece | from | part | angle | ¼ / from line | row | before / after | outward / inward | marks before / after | beak | relation to previous |
|---|---|---|---|---|---|---|---|---|---|---|
| `qo` | P1 #40 (222.3°) `qokar` | start 1–2 of 4 | 222.3°–231.4° | 4 / 282.6° | `d` 3/4 | `daram` / `okal` | – / `l` `d` `r` | `v r` -27.6° / `d o l` +25.4° | P2 `v` +8.6° |  |
| `pe` | P1 #30 (148.3°) `pchchy` | start 1–2 of 6 | 148.3°–156.2° | 3 / 208.0° | `r` 4/3 | `oty` / `a` | – / `r` `v` | `s y` -51.2° / `a r` +11.1° | P2 `v` +2.7° | by -10 items, -74.6°, -16 row places |
| `eedy` | P1 #27 (123.0°) `dshdy` (3 places) | end 3–6 of 6, item read as `dseedy` | 123.0°–130.3° | 2 / 182.4° | `e` 16/2 | `otey` / `dkals` | – / `e` `172` | `s y` -25.6° / `a r` +36.8° | P2 `v` +28.4° | by -3 items, -25.6°, -5 row places |

### `yteey`

| piece | from | part | angle | ¼ / from line | row | before / after | outward / inward | marks before / after | beak | relation to previous |
|---|---|---|---|---|---|---|---|---|---|---|
| `yt` | P1 #22 (89.5°) `yty` | start 1–2 of 3 | 89.5°–94.3° | 2 / 147.7° | `169v` 10/2 | `ddal` / `s` | – / `169v` `t` | `sh` -35.0° / `s y` +9.1° | P2 `169v` -1.6° |  |
| `eey` | P1 #30 (148.3°) `pchchy` (3 places) | end 4–6 of 6 | 148.3°–156.2° | 3 / 208.0° | `r` 4/3 | `oty` / `a` | – / `r` `v` | `s y` -51.2° / `a r` +11.1° | P2 `v` +2.7° | by +8 items, +60.4°, +11 row places |

### `cheal`

| piece | from | part | angle | ¼ / from line | row | before / after | outward / inward | marks before / after | beak | relation to previous |
|---|---|---|---|---|---|---|---|---|---|---|
| `ee` | P1 #46 (258.7°) `shkeal` (83 places) | start 1–2 of 6, item read as `eeskeal` | 258.7°–268.1° | 4 / 319.1° | `169v` 10/4 | `l` / `dydas` | – / `169v` `t` | `d o l` -11.1° / `o k` +22.6° | P2 `169v` -2.8° |  |
| `eal` | P1 #46 (258.7°) `shkeal` (9 places) | end 5–6 of 6, item read as `seekeal` | 258.7°–268.1° | 4 / 319.1° | `169v` 10/4 | `l` / `dydas` | – / `169v` `t` | `d o l` -11.1° / `o k` +22.6° | P2 `169v` -2.8° | same item |

### `checthy`

| piece | from | part | angle | ¼ / from line | row | before / after | outward / inward | marks before / after | beak | relation to previous |
|---|---|---|---|---|---|---|---|---|---|---|
| `ee` | P1 #46 (258.7°) `shkeal` (83 places) | start 1–2 of 6, item read as `eeskeal` | 258.7°–268.1° | 4 / 319.1° | `169v` 10/4 | `l` / `dydas` | – / `169v` `t` | `d o l` -11.1° / `o k` +22.6° | P2 `169v` -2.8° |  |
| `eeety` | P3 #18 (130.9°) `chety` | whole | 130.9°–141.6° | 3 / 192.0° | `o` 1/3 | `k` / `x` | `172` `o` `l` / `s` | `k` -10.0° / `x` +12.4° | P2 `v` +18.8° | other ring, -127.1°, -26 row places |

### `chl`

| piece | from | part | angle | ¼ / from line | row | before / after | outward / inward | marks before / after | beak | relation to previous |
|---|---|---|---|---|---|---|---|---|---|---|
| `eel` | S (135.0°) `okeely` | inside 3–5 of 6 | 135.0°–135.0° | 3 / 190.7° | `o` 1/3 | – / – | – / – | – / – | P2 `v` +20.0° |  |

