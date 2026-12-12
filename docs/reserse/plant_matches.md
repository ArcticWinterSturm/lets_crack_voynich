# Pharma ↔ herbal: automatic matching of images

Run 2026-09-30. The scripts are in `scripts/plants/`, the data in `data/plants/`. Everything is run from `data/` as `PYTHONPATH=../scripts uv run --project .. python ../scripts/plants/<x>.py` in the order fetch → crops → embed → match → report.

## Method

1. **Scans** (`fetch.py`): Yale IIIF, single-page canvases at a width of 1500 px, multi-panel spreads at a height of 2100 px. 108 files were added in `data/scans/`, the foldouts have names `c_<slug>.jpg`. I left the existing full-res scans alone and rescale them on loading.
   - The cutting of the foldouts (`crops.py`, `SPREAD_PANELS`) I read off by hand from the previews: `c_88v_and_89r` = f88v | f89r1 | f89r2, `c_89v_part_and_90r` = f89v1 | f90r1 | f90r2, `c_94v_and_95r` = f94v | f95r1 | f95r2, `c_100v_and_101r` = f100v | f101r, `c_101v_part_and_102r` = f101v (part b) | f102r1 | f102r2.
   - **Hypotheses, unverified:** `c_89v_part` = f89v2, `c_90v_part` = f90v1 (has a gathering mark), canvas "90r" = f90v2 (ZL: "Osmunda"), `f95v` = f95v2 (ZL: "Actaea", blue berries), `c_95v_part` = f95v1.
   - **f102v2 is not in the manifest separately.** So it is missing from the results (it concerns only the weak pair #225→f36r).
2. **Segmentation** (`segment.py`):
   - Foreground = ΔE (Lab) > 14 from a smooth estimate of the parchment. The parchment is estimated only from pixels similar to parchment, at 1/8 resolution.
   - Components = text if they are low (≤ 110 px) and at the same time have no "thick" painted areas (opening 7×7). Dark edges of the page are trimmed.
   - Herbal: union of large clusters → one crop per page, background whitened.
   - Pharma: clusters with a gap of 12 px are fine fragments (`<panel>_NN`). To them I add coarse clusters with a gap of 45 px (`<panel>_mNN`) if they join ≥ 2 fragments.
   - In total 129 herbal pages and 451 pharma crops. CLIP zero-shot divides them into 393 plant, 52 jar and 6 text.
3. **Embedding** (`embed.py`): CLIP ViT-B/32 (laion2b), DINOv2 ViT-S/14 (timm) and a baseline (HS histogram + a 16×16 occupancy grid).
   - Herbal page = the whole image plus 12 vertical strips (1/3, 1/2 and 2/3 of the height), because a pharma fragment is often only a root or a top.
   - Page score = max cosine over the windows.

## Validation (9 strong pairs from `pharma_herbal_matches.md`)

The crop for each fragment I determined by its position in the grid and the labels on the scan, **before I saw the results**:

| pair | crop | rank DINOv2 | rank DINOv2 centered | CLIP | baseline |
|---|---|---|---|---|---|
| #203→f37v | f102r1_13 | **1** | 1 | 9 | 59 |
| #204→f1v | f102r1_15 (the plant fell apart into 3 pieces) | 84 | 120 | 16 | 37 |
| #205→f47v | f102r2_00 | 8 | 1 | 101 | 117 |
| #206→f32v | f102r2_02 (only a blue flower, leaves not segmented) | 54 | 40 | 88 | 9 |
| #212→f18v | f102r2_m09 (rhizome) | **1** | 1 | 1 | 13 |
| #213→f23r | f102r2_15 (pale root, bad segmentation) | 69 | 17 | 103 | 111 |
| #240→f19r | f102v1_16 | **1** | 1 | 2 | 2 |
| #54→f48v | f89v2_09 (green leaf, (1,5)) | 10 | 7 | 46 | 91 |
| #61→f48r | f89v2_m13 | **1** | 1 | 60 | 86 |
| **median** | | **8** | 1 | 46 | 59 |

- Chance has a median ≈ 65 of 129 pages. DINOv2 gives 4/9 at rank 1 and 6/9 in the top 10. As a rough estimate: P(≥ 5 of 9 ranks ≤ 8 by chance) ≈ 1e-4, after a correction for the 4 features tried < 1e-3. **The method clearly beats chance.**
- CLIP and the baseline are at chance.
- "Centered" = from the score I subtract the page mean over all pharma crops (a hubness correction: without it the pages f27r, f42r, f28v… win). This variant I **tried only after the first result** on the same 9 pairs, so its median of 1 is optimistic. The numbers chosen in advance are a median of 8 for raw DINOv2.
- The failures are mostly segmentation errors: a plant that fell apart (#204), missing pale leaves (#206), a weak drawing (#213).

## Outputs

- `data/plants/pairs.tsv`, one row per pharma crop: `pharma_folio, crop_id, bbox, label_locus, label_word, label_confidence, herbal_top1, score1, herbal_top2, score2, margin`. In addition it contains `herbal_top3, score3, crop_class, page_rank_of_crop, candidate, scan`.
  - The scores are centered DINOv2, so they are not cosines.
  - `bbox` is in pixels of the file `scan`.
- `data/plants/montage_validation.png` and `montage_candidates_00/01.png` (crop | top1 | top2 | top3), `overlay_<panel>.png` (segmentation + text blobs).

## Candidates

The rule: a crop of class plant, margin top1−top2 ≥ 0.035 (upper quartile), reciprocity (the crop is among the 3 best pharma crops for its top1 page) and a crop of at least 100×100 px.

**26 candidates.** One of them is the known pair f102r1_13→f37v, which is a sanity check. But the margin **does not reliably separate true pairs**: the validation hits have a margin of 0.008–0.088, the same range as noise. So take the list as a queue to inspect, not as findings. The "visually" notes are my view of the montages.

| crop | top1 (score) | top2 | margin | label (conf.) | visually |
|---|---|---|---|---|---|
| f102r2_07 | f6v (0.352) | f32v | 0.143 | — | only a root, weak |
| f99v_12 | f41v (0.253) | f51r | 0.120 | — | bulb vs. root, weak |
| f101v_b_13 | f18r (0.395) | f47v | 0.118 | — | **worth checking:** lanceolate leaves + a small root, similar to both f18r and f47v |
| f88v_02 | f6v (0.374) | f36v | 0.111 | — | **worth checking:** a star-shaped leaf like the leaves of f6v (but it is only one leaf) |
| f89v1_15 | f31r (0.321) | f50r | 0.091 | f89v1.23 opol,olaiin (low) | generic roots |
| f102r1_13 | f37v (0.331) | f37r | 0.088 | — | **known pair #203** |
| f102v1_18 | f45v (0.206) | f2v | 0.077 | f102v1.3 okeody (low) | artifact (an edge line), discard |
| f88r_25 | f50r (0.259) | f31r | 0.074 | — | a generic root, hub |
| f89v1_m04 | f7v (0.277) | f30v | 0.072 | — | two leaves, weak |
| f101r_16 | f27r (0.248) | f11r | 0.068 | — (f101r has no labels) | weak |
| f89r2_06 | f50r (0.336) | f65v | 0.067 | — | a generic root |
| f101v_b_02 | f32r (0.344) | f37r | 0.060 | — | weak |
| f102v1_15 | f31r (0.363) | f93v | 0.060 | — | a root + a leaf, hub f31r |
| f99v_18 | f15v (0.225) | f51r | 0.058 | — | weak |
| f89r1_m15 | f32v (0.310) | f6v | 0.056 | f89r1.25 saldam (low) | a pinnate leaf, weak to moderate |
| f89r2_m08 | f21v (0.353) | f36v | 0.051 | f89r2.31 ofakal (low) | a conglomerate of fragments |
| f99v_03 | f13v (0.262) | f31r | 0.051 | — | a generic root |
| f100v_04 | f95v1 (0.292) | f25v | 0.050 | f100v.1 tolchd (low) | **worth checking:** clusters of serrated leaves like f95v1. ZL for f100v #131 (tolchd) states "same root as f3v" |
| f102v1_m04 | f31r (0.342) | f93v | 0.044 | — | a conglomerate, hub |
| f89v2_20 | f2r (0.215) | f52r | 0.043 | — | a jar + a root, bad crop |
| f88v_05 | f8v (0.231) | f93v | 0.043 | f88v.2 cheocthy (low) | a root, weak |
| f89r2_m02 | f30r (0.269) | f25v | 0.043 | f89r2.2 doly (low) | weak |
| f101r_06 | f49v (0.219) | f27r | 0.042 | — | weak |
| f101r_01 | f27r (0.244) | f35v | 0.043 | — | weak |
| f89r1_07 | f17v (0.189) | f90r2 | 0.036 | f89r1.3 oldam (low) | weak |
| f101r_m11 | f21r (0.288) | f4r | 0.035 | — | weak |

## Labels: the association failed

- The automatic procedure (`report.py`) does this: it finds short isolated text blobs, sorts them in reading order, maps them to the non-container `@L` loci of ZL and assigns the nearest blob to each crop.
- **On the 4 loci with Petersen's tag (koldarod, odalydary, loralody, daseky) it hit 0/4.** Causes:
  - blob detection is noisy, on f102r2 there are 6 blobs against 2 loci;
  - on Q19 the labels merge with paragraphs and drawings (f99r: 3 blobs against 33 loci);
  - container labels at the edge of a panel are missing.
- The columns `label_*` with confidence `low`/`medium` are therefore **unusable**. The only reliable associations are the 4 rows with confidence `manual`: f102r2_m09=koldarod, f102r2_15=odalydary, f102v1_16=loralody, f89v2_m13=daseky. Those come from the ZL tags and my visual identification.
- For the [preregistered label-vs-text test](../archiv/EXPERIMENTY_do_2026-10-29.md#taz-rostlina-dvakrat-podoba-se-popisek-slovu-na-herbarove-strance) I recommend taking only associations with a manual or ZL tag, not the automatic procedure.

## Limitations

- Segmentation: pale green/blue paintings and unpainted outlines are often missing (f102r1 leaves, f102r2 #206). Large plants fall apart, neighboring fragments in the dense rows of Q19 merge (the upper row of f102v1). Several edge artifacts remain.
- The validation has only 9 pairs and the choice of the feature (DINOv2 of 4, then centering) was made on them. The number chosen in advance is a median of 8.
- The true herbal page typically ends up in the top ~10, but not at rank 1 with a recognizable margin. The tool thus **narrows the search** from 129 pages to ten for manual inspection, by itself it will not reliably find new pairs.
- The mapping of the foldout panels f89v, f90v and f95v is a hypothesis (see above). f102v2 is missing.
- Dependencies added by `uv add`: `torch` + `torchvision` (CPU index `pytorch-cpu`, in pyproject as `[[tool.uv.index]]` and `[tool.uv.sources]`), `open-clip-torch`, `timm`.
