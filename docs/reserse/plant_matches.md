# Pharma ↔ herbal: automatické párování obrázků

Běh 2026-09-30. Skripty jsou v `scripts/plants/`, data v `data/plants/`. Všechno se pouští z `data/` jako `PYTHONPATH=../scripts uv run --project .. python ../scripts/plants/<x>.py` v pořadí fetch → crops → embed → match → report.

## Metoda

1. **Skeny** (`fetch.py`): Yale IIIF, jednostránkové canvasy v šířce 1500 px, vícepanelové spready ve výšce 2100 px. Přibylo 108 souborů v `data/scans/`, foldouty mají jména `c_<slug>.jpg`. Existující full-res skeny jsem nechal a při načtení je přeškáluji.
   - Rozřezání foldoutů (`crops.py`, `SPREAD_PANELS`) jsem ručně odečetl z náhledů: `c_88v_and_89r` = f88v | f89r1 | f89r2, `c_89v_part_and_90r` = f89v1 | f90r1 | f90r2, `c_94v_and_95r` = f94v | f95r1 | f95r2, `c_100v_and_101r` = f100v | f101r, `c_101v_part_and_102r` = f101v (část b) | f102r1 | f102r2.
   - **Hypotézy, neověřené:** `c_89v_part` = f89v2, `c_90v_part` = f90v1 (má gathering mark), canvas „90r“ = f90v2 (ZL: „Osmunda“), `f95v` = f95v2 (ZL: „Actaea“, modré bobule), `c_95v_part` = f95v1.
   - **f102v2 v manifestu samostatně není.** Chybí tedy ve výsledcích (týká se jen slabého páru #225→f36r).
2. **Segmentace** (`segment.py`):
   - Foreground = ΔE (Lab) > 14 od hladkého odhadu pergamenu. Pergamen se odhaduje jen z pixelů podobných pergamenu, na 1/8 rozlišení.
   - Komponenty = text, pokud jsou nízké (≤ 110 px) a zároveň nemají „tlusté“ malované plochy (opening 7×7). Tmavé okraje stránky se ořezávají.
   - Herbal: sjednocení velkých clusterů → jeden crop na stránku, pozadí vybělené.
   - Pharma: clustery s mezerou 12 px jsou jemné fragmenty (`<panel>_NN`). K nim přidávám hrubé clustery s mezerou 45 px (`<panel>_mNN`), pokud spojují ≥ 2 fragmenty.
   - Celkem 129 herbal stránek a 451 pharma cropů. CLIP zero-shot je dělí na 393 plant, 52 jar a 6 text.
3. **Embedding** (`embed.py`): CLIP ViT-B/32 (laion2b), DINOv2 ViT-S/14 (timm) a baseline (HS histogram + mřížka obsazenosti 16×16).
   - Herbal stránka = celý obrázek plus 12 svislých pásů (1/3, 1/2 a 2/3 výšky), protože pharma fragment je často jen kořen nebo vršek.
   - Skóre stránky = max kosinus přes okna.

## Validace (9 silných párů z `pharma_herbal_matches.md`)

Crop pro každý fragment jsem určil podle polohy v mřížce a labelů na skenu, **dřív než jsem viděl výsledky**:

| pár | crop | rank DINOv2 | rank DINOv2 centrovaný | CLIP | baseline |
|---|---|---|---|---|---|
| #203→f37v | f102r1_13 | **1** | 1 | 9 | 59 |
| #204→f1v | f102r1_15 (rostlina rozpadlá na 3 kusy) | 84 | 120 | 16 | 37 |
| #205→f47v | f102r2_00 | 8 | 1 | 101 | 117 |
| #206→f32v | f102r2_02 (jen modrý květ, listy nesegmentované) | 54 | 40 | 88 | 9 |
| #212→f18v | f102r2_m09 (oddenek) | **1** | 1 | 1 | 13 |
| #213→f23r | f102r2_15 (bledý kořen, špatná segmentace) | 69 | 17 | 103 | 111 |
| #240→f19r | f102v1_16 | **1** | 1 | 2 | 2 |
| #54→f48v | f89v2_09 (zelený list, (1,5)) | 10 | 7 | 46 | 91 |
| #61→f48r | f89v2_m13 | **1** | 1 | 60 | 86 |
| **medián** | | **8** | 1 | 46 | 59 |

- Náhoda má medián ≈ 65 ze 129 stránek. DINOv2 dává 4/9 na ranku 1 a 6/9 v top 10. Pro hrubý odhad: P(≥ 5 z 9 ranků ≤ 8 při náhodě) ≈ 1e-4, po korekci na 4 zkoušené features < 1e-3. **Metoda náhodu jasně poráží.**
- CLIP a baseline jsou u náhody.
- „Centrovaný“ = od skóre odečtu průměr stránky přes všechny pharma cropy (korekce hubness: bez ní vyhrávají stránky f27r, f42r, f28v…). Tuhle variantu jsem **zkusil až po prvním výsledku** na stejných 9 párech, takže její medián 1 je optimistický. Předem zvolená čísla jsou medián 8 pro surové DINOv2.
- Selhání jsou převážně chyby segmentace: rozpadlá rostlina (#204), chybějící bledé listy (#206), slabá kresba (#213).

## Výstupy

- `data/plants/pairs.tsv`, jeden řádek na pharma crop: `pharma_folio, crop_id, bbox, label_locus, label_word, label_confidence, herbal_top1, score1, herbal_top2, score2, margin`. Navíc obsahuje `herbal_top3, score3, crop_class, page_rank_of_crop, candidate, scan`.
  - Skóre jsou centrované DINOv2, takže nejsou to kosiny.
  - `bbox` je v pixelech souboru `scan`.
- `data/plants/montage_validation.png` a `montage_candidates_00/01.png` (crop | top1 | top2 | top3), `overlay_<panel>.png` (segmentace + text bloby).

## Kandidáti

Pravidlo: crop třídy plant, margin top1−top2 ≥ 0.035 (horní kvartil), reciprocita (crop je mezi 3 nejlepšími pharma cropy pro svou top1 stránku) a crop aspoň 100×100 px.

**26 kandidátů.** Jeden z nich je známý pár f102r1_13→f37v, což je sanity check. Margin ale **pravé páry spolehlivě neodděluje**: validační hity mají margin 0.008–0.088, tedy stejné rozpětí jako šum. Seznam proto ber jako frontu k prohlédnutí, ne jako nálezy. Poznámky „vizuálně“ jsou můj pohled na montáže.

| crop | top1 (skóre) | top2 | margin | label (konf.) | vizuálně |
|---|---|---|---|---|---|
| f102r2_07 | f6v (0.352) | f32v | 0.143 | — | jen kořen, slabé |
| f99v_12 | f41v (0.253) | f51r | 0.120 | — | cibule vs. kořen, slabé |
| f101v_b_13 | f18r (0.395) | f47v | 0.118 | — | **stojí za kontrolu:** kopinaté listy + malý kořen, podobné f18r i f47v |
| f88v_02 | f6v (0.374) | f36v | 0.111 | — | **stojí za kontrolu:** hvězdicový list jako listy f6v (ale jde jen o jeden list) |
| f89v1_15 | f31r (0.321) | f50r | 0.091 | f89v1.23 opol,olaiin (low) | generické kořeny |
| f102r1_13 | f37v (0.331) | f37r | 0.088 | — | **známý pár #203** |
| f102v1_18 | f45v (0.206) | f2v | 0.077 | f102v1.3 okeody (low) | artefakt (okrajová čára), zahodit |
| f88r_25 | f50r (0.259) | f31r | 0.074 | — | generický kořen, hub |
| f89v1_m04 | f7v (0.277) | f30v | 0.072 | — | dva listy, slabé |
| f101r_16 | f27r (0.248) | f11r | 0.068 | — (f101r nemá labely) | slabé |
| f89r2_06 | f50r (0.336) | f65v | 0.067 | — | generický kořen |
| f101v_b_02 | f32r (0.344) | f37r | 0.060 | — | slabé |
| f102v1_15 | f31r (0.363) | f93v | 0.060 | — | kořen + list, hub f31r |
| f99v_18 | f15v (0.225) | f51r | 0.058 | — | slabé |
| f89r1_m15 | f32v (0.310) | f6v | 0.056 | f89r1.25 saldam (low) | zpeřený list, slabé až střední |
| f89r2_m08 | f21v (0.353) | f36v | 0.051 | f89r2.31 ofakal (low) | slepenec fragmentů |
| f99v_03 | f13v (0.262) | f31r | 0.051 | — | generický kořen |
| f100v_04 | f95v1 (0.292) | f25v | 0.050 | f100v.1 tolchd (low) | **stojí za kontrolu:** shluky zubatých listů jako f95v1. ZL k f100v #131 (tolchd) uvádí „same root as f3v“ |
| f102v1_m04 | f31r (0.342) | f93v | 0.044 | — | slepenec, hub |
| f89v2_20 | f2r (0.215) | f52r | 0.043 | — | sklenice + kořen, špatný crop |
| f88v_05 | f8v (0.231) | f93v | 0.043 | f88v.2 cheocthy (low) | kořen, slabé |
| f89r2_m02 | f30r (0.269) | f25v | 0.043 | f89r2.2 doly (low) | slabé |
| f101r_06 | f49v (0.219) | f27r | 0.042 | — | slabé |
| f101r_01 | f27r (0.244) | f35v | 0.043 | — | slabé |
| f89r1_07 | f17v (0.189) | f90r2 | 0.036 | f89r1.3 oldam (low) | slabé |
| f101r_m11 | f21r (0.288) | f4r | 0.035 | — | slabé |

## Labely: asociace selhala

- Automatika (`report.py`) dělá tohle: najde krátké izolované text bloby, seřadí je v pořadí čtení, namapuje je na ne-kontejnerové `@L` lokusy ZL a každému cropu přiřadí nejbližší blob.
- **Na 4 lokusech s Petersenovým tagem (koldarod, odalydary, loralody, daseky) trefila 0/4.** Příčiny:
  - detekce blobů je zašuměná, na f102r2 je 6 blobů proti 2 lokusům;
  - na Q19 labely splývají s odstavci a kresbami (f99r: 3 bloby proti 33 lokusům);
  - kontejnerové labely u okraje panelu chybí.
- Sloupce `label_*` s konfidencí `low`/`medium` jsou proto **nepoužitelné**. Jediné spolehlivé asociace jsou 4 řádky s konfidencí `manual`: f102r2_m09=koldarod, f102r2_15=odalydary, f102v1_16=loralody, f89v2_m13=daseky. Ty pocházejí z tagů ZL a z mé vizuální identifikace.
- Pro [předregistrovaný test label-vs-text](../archiv/EXPERIMENTY_do_2026-10-29.md#taz-rostlina-dvakrat-podoba-se-popisek-slovu-na-herbarove-strance) doporučuji brát jen asociace s ručním nebo ZL tagem, ne automatiku.

## Omezení

- Segmentace: bledé zelené/modré malby a nemalované obrysy často chybí (f102r1 listy, f102r2 #206). Velké rostliny se rozpadají, sousední fragmenty v hustých řadách Q19 se slévají (horní řada f102v1). Zůstává několik okrajových artefaktů.
- Validace má jen 9 párů a výběr featury (DINOv2 ze 4, pak centrování) je udělaný na nich. Předem zvolené číslo je medián 8.
- Pravá herbal stránka typicky skončí v top ~10, ale ne na ranku 1 s rozpoznatelným marginem. Nástroj tedy **zužuje hledání** z 129 stránek na desítku k ručnímu prohlédnutí, sám nové páry spolehlivě nenajde.
- Mapování foldout panelů f89v, f90v a f95v je hypotéza (viz výše). f102v2 chybí.
- Závislosti přidané `uv add`: `torch` + `torchvision` (CPU index `pytorch-cpu`, v pyproject jako `[[tool.uv.index]]` a `[tool.uv.sources]`), `open-clip-torch`, `timm`.
