# MANIFEST_apocope

## State as of 13 Oct 2026 (Romansh counts updated 15 Dec 2026)

The manifest describes 16 files in 8 groups; all are on disk and all are in the table below, nothing is missing and nothing is extra. The groups `lombard` and `northitalian` have further files in `MANIFEST_candidates.md` (`lombard_bonvesin_opere_minori.txt` and seven `northitalian_*` files: five `genovese`, `piedmontese_alione` and `short_verse`).

| group | files | words (`wc -w`) | words (`\w+`) |
|---|---|---|---|
| `northitalian` | 1 | 68,730 | 67,674 |
| `friulian` | 1 | 20,209 | 20,664 |
| `romansh` | 2 | 101,390 | 103,135 |
| `lombardapoc` | 2 | 9,825 | 9,695 |
| `lombard` | 6 | 365,169 | 354,777 |
| `ligurianapoc` | 2 | 59,237 | 59,399 |
| `piedmontese` | 1 | 5,174 | 5,290 |
| `sardinian` | 1 | 34,716 | 32,976 |
| total | 16 | 664,450 | 653,610 |

The word counts in the tables below are `\w+` tokens, as the introduction says, and they match today's files exactly; for several files `wc -w` gives a different number by more than 2% only because of a different word division (apostrophes, hyphens), not because of a change in the text, so it was not replaced in the file rows. The Ricettario galante (Guerrini 1883) was here until 13 Oct 2026 as `northitalian_ricettario_galante_bologna_1500_1520.txt`; it was a second processing of the same edition that is in `MANIFEST_italianmed.md`, and the file is deleted. It is read by the per-text scans (`lm_scan.py`, `burst_scan.py`; they take texts with at least 12,000 words, of which 11 are from this manifest) and the per-group samples (`period_battery.load_period_samples`: `ending_typology.py`, `parts_hmm.py`, `bruteforce.py`; 30,000 words per group, the same part from each work, in pieces of 2,000 words).

Period corpora for apocope-oriented northern Italo-Romance / Rhaeto-Romance / Sardinian, Voynich project. Downloaded 2026-09-30. UTF-8, original spelling as in the source edition; editorial apparatus, notes, translations, page numbers removed heuristically (Python). Word = regex \w+ token; 'cons.-final' = share of tokens whose last letter is not a vowel (aeiou + accented), computed on the saved file. Prose is stored as paragraphs (OCR blocks joined, hyphenation repaired), verse one line per line.

**Ulrich, Joseph (15 Dec 2026).** The [1882 scan](https://archive.org/download/rhtoromanischec01ulrigoog/rhtoromanischec01ulrigoog.pdf#page=31) repeats pp. [16]–17 (PDF pages 32–33 and 34–35). The [source OCR](https://archive.org/download/rhtoromanischec01ulrigoog/rhtoromanischec01ulrigoog_djvu.txt) contains both copies. In the [original input](https://github.com/Bystroushaak/lets_crack_voynich/blob/8491cec85b84b081a3b71160d38b9634c6479d98/data/period/romansh_ulrich_engadin_16c_travers_joseph_tobia_bifrun.txt#L712-L870) (Git blob `c8618f216773f76caf874e33c93deb8b329f0110`), lines 712–790 and 791–869 cover the same passage. Only 60 of 79 lines match exactly. Kept the first copy (e.g. `Abraham`, `Isach` and `Sichem` agree with the print) and dropped the second without other OCR edits. The word counts above and below are updated. The consonant-final estimates and archived `lm_scan.tsv` and `burst_scan.tsv` rows predate this correction.

## Totals per prefix

| prefix | files | words | cons.-final share |
|---|---|---|---|
| northitalian | 1 | 67674 | 13.6% |
| friulian | 1 | 20664 | 48.3% |
| romansh | 2 | 103135 | 67.9% |
| lombardapoc | 2 | 9695 | 21.4% |
| lombard | 6 | 354777 | 18.1% |
| ligurianapoc | 2 | 59399 | 26.2% |
| piedmontese | 1 | 5290 | 51.6% |
| sardinian | 1 | 32976 | 38.0% |

## Files

| file | variety | work | date | genre | prose/verse | source | words | cons.-final | notes |
|---|---|---|---|---|---|---|---|---|---|
| northitalian_bolognese_mattiolo_cronaca.txt | Bolognese | Cronaca (Pietro di Mattiolo, rector of S. Michele in Mercato di Mezzo) | 1371-1424 | chronicle | prose | https://archive.org/details/cronacabolognes01riccgoog (ed. C. Ricci, Bologna 1885) | 67674 | 13.6% | Vernacular Bolognese-koine ('cittade', 'vezude', 'zoè'); final vowels kept, so NOT apocopating. OCR good (some l/t, u/n errors); editor's preface and index cut, page numbers removed, hyphenation joined; paragraph = OCR block. |
| friulian_joppi_testi_inediti_sec14_16.txt | Friulian (Udine, Cividale) | Joppi, Testi inediti friulani: sec. XIV-XVI sections (account books of Cividale/Udine confraternities, 1340-1425 docs, 16th-c. verse e.g. Morlupino, anon. epic stanzas) | 1340-c.1590 | account books + verse | mixed | https://archive.org/details/testiineditifri00fiskgoog (AGI 4, 1878) | 20664 | 48.3% | Original spelling of the mss. OCR noisy (Google, i/1/l, accents); editor's Italian notes, headings, source brackets stripped heuristically, some Italian note lines may remain. Sec. XVII-XIX and Italianizing appendix excluded. Sigmatic plurals (lis, las) present in Friulian. |
| romansh_chiampel_psalter_1562.txt | Romansh (Lower/Upper Engadine Ladin, Süs) | Ün cudesch da Psalms (Durich Chiampell's psalter, incl. own prose summaries and hymns) | 1562 (Basel print; Ulrich reprint 1906) | psalter, verse + prose arguments | mostly verse | https://archive.org/details/DesEngadinischePsalterDesChiampel (also DerEngadinischePsalter, same book) | 81864 | 69.0% | OCR NOISY (Google scan of Renaissance typography: u/n, ü/ii, y/g; e.g. 'schkoa', 'chia'); verse numbers, page markers, editor's notes/glossary removed. Consonant-final share inflated by OCR garbage and Ladin sigmatic plurals (-s). |
| romansh_ulrich_engadin_16c_travers_joseph_tobia_bifrun.txt | Romansh (Engadine Ladin) | Ulrich, Engadinische Chrestomathie (1882) part: J. Travers, Chanzun dalla guerra dalg Chiaste d'Müsch (1527); Travers, Joseph (1534) and Tobia dramas; Bifrun (1560) and Gritti NT gospel excerpts | 1527-1560 | poem/drama + NT | mostly verse | https://archive.org/details/rhtoromanischec01ulrigoog | 21271 | 64.0% | OCR moderately noisy; editorial footnotes largely absent from selected range but line numbers ('lo'=10 etc.) may leak; the rest of the chrestomathy (17th-19th c.) excluded. |
| lombardapoc_pietro_da_barsegape_sermone.txt | Old Milanese (Lombard) | Poemetto/Sermone of Pietro da Barsegapè (Bescapè) | c. 1274 (13th c.) | biblical/didactic poem | verse | https://archive.org/details/poesielombardei01biongoog (Biondelli 1856) | 8209 | 21.9% | Genuinely apocopating ('sermon', 'mundo' mix: 'raxon', 'cel', 'bon'). Filtered from Biondelli's facing Italian footnotes with a stop-word classifier; verse-note markers stripped; some Italian/editor lines may survive. EARLY (13th c.). Only the ~1400 lines Biondelli printed. |
| lombardapoc_biondelli_vergine_e_decalogo_bergamasco.txt | Old Lombard / Bergamasque | De la dignitade de la glorioxa Vergene Maria + Decalogo (anonymous Bergamasque, 1253/55) | 13th c. | religious | verse | https://archive.org/details/poesielombardei01biongoog | 1486 | 18.7% | Tiny (1.5k words); Bergamasque Decalogo ('ol di', 'chol cor') strongly apocopating. One stray Italian editorial line at start of Decalogo. EARLY. |
| lombard_gagnola_storia_di_milano_1497.txt | Lombard-koine (Milan/Sartirana) | Storia di Milano (G. P. Cagnola/Gagnola, castellan of Sartirana) | 1497 | chronicle | prose | https://archive.org/details/cronachemilanes00burigoog (Archivio storico italiano III, 1843) | 84314 | 14.3% | Milanese-flavoured cancelleresco ('de la', 'ne lo', 'gionto'), final vowels kept. OCR moderate (o/e, l/t, u/n slips). Latin paragraphs, footnotes, headers dropped heuristically. |
| lombard_prato_storia_di_milano_1499_1519.txt | Lombard-koine (Milan) | Storia di Milano 1499-1519 (Giovanni Andrea Prato) | 1499-1519 | chronicle | prose | same volume | 63404 | 20.0% | As above; Latin preface removed; OCR a bit noisier. |
| lombard_burigozzo_cronica_milanese_1500_1544.txt | Lombard-koine (Milan) | Cronica milanese (Gian Marco Burigozzo, merzaro) | 1500-1544 | chronicle | prose | same volume | 54014 | 18.7% | Most dialectal of the three ('anegare', 'zugno', 'romaxe', 'fumo' = furono). Glossary/index excluded. |
| lombard_grumello_cronaca_pavese_1467_1529.txt | Lombard-koine (Pavia/Pizzighettone) | Cronaca (Antonio Grumello, pavese) | 1467-1529 | chronicle | prose | https://archive.org/details/cronacadiantoni00grumgoog (ed. G. Müller, Milano 1856) | 133037 | 19.0% | Latinizing Lombard ('Di la prexa', 'lassato', 'hserede'). OCR moderate; footnotes cut by page-position heuristic; alphabetical index removed. Largest single file. |
| lombard_schivenoglia_cronaca_mantovana_1445_1484.txt | Mantuan (Lombard-Emilian) | Cronaca mantovana (Andrea Schivenoglia) | 1445-1484 | chronicle | prose | https://archive.org/details/raccoltadicroni00mlgoog (Raccolta di cronisti lombardi II, 1857) | 16947 | 23.2% | True dialect spelling ('luij', 'chosij', 'adij', 'milanexi', 'chavaij'); OCR ok but 'ch' often OCRed 'cb'. Editor footnotes removed by position (may lose a few text lines at page bottoms). |
| lombard_salvioni_statuti_volgari_disciplini.txt | Lombard (Como area codex) | Statuti volgari della confraternita dei Disciplini | 15th c. | confraternity statutes | prose | https://archive.org/details/SalvioniStatutiVolgari (Salvioni 1904) | 3061 | 11.0% | Lombard-koine of Como area, very regular ('zaschaduno', 'uoyamo', 'uole'); u for v. Salvioni 1904 edition. Only the 15th-c. statutes (3k words) kept; editor's linguistic commentary/glossary cut; OCR good. |
| ligurianapoc_anonimo_genovese_rime_lagomaggiore.txt | Genoese (Ligurian) | Anonimo Genovese, rime (140 poems, ed. Lagomaggiore in AGI II 1876) | late 13th - early 14th c. | didactic/moral/political verse | verse | https://it.wikisource.org/wiki/Archivio_Glottologico_Italiano,_vol._II,_1876 (subpages; Wikisource, ~75% proofread) | 48316 | 26.2% | Wikisource transcription, original spelling ('chi', 'zo', 'De', 'vem'); line numbers, Latin rubrics, ms. folio refs removed; lacunae dots removed. Consonant-final share includes short function words. Overlaps in theme with existing northitalian_genovese_* files but is distinct text (verse rime). |
| ligurianapoc_rime_genovesi_parodi.txt | Genoese (Ligurian) | Rime genovesi (ed. E. G. Parodi, AGI 10, 1886-88) | late 13th - early 14th c. | verse | verse | https://it.wikisource.org/wiki/Archivio_Glottologico_Italiano,_vol._10,_1886-88 | 11083 | 26.3% | As above; 9 poems; partly overlaps edition-wise with the Anonimo. |
| piedmontese_sermoni_subalpini_sec12.txt | Old Piedmontese (Franco-Provençal-tinged) | Sermoni subalpini (sermons/exempla) | 12th c. (EARLY) | sermons | prose | https://it.wikisource.org/wiki/Sermoni_subalpini | 5290 | 51.6% | Latin italic headings/lemmata removed; only ~5k words; language strongly French-like ('les desmes', 'feel Deu'), not Lombard-type apocope. |
| sardinian_carta_de_logu_1392.txt | Sardinian (Logudorese/Arborean) | Carta de Logu (Eleonora d'Arborea), printed text with Aragonese pragmatics | 1392 (text as in 18th/19th-c. printed edition, modernized spelling: 'siat','deppiat') | legal code | prose | https://archive.org/details/carta-de-logu-eleonora-d-arborea-editrice-archivio-fotografico-sardo-2003-ocr | 32976 | 38.0% | Sardinian lines extracted by classifier from a bilingual book (Italian translation + notes interleaved): some Italian/Latin residue (Aragonese pragmatic Latin lines partly filtered), footnote markers stripped, 1805-print orthography, not the 14th-c. ms. spelling. |

## Findings / gaps

- True apocope (final -e/-o dropped after n/l/r) is written only in the 13th-c. Lombard verse (Barsegape, Bergamasque Decalogo), Genoese rhymes, Friulian, Romansh and Sardinian. Renaissance Lombard/Emilian/Mantuan prose chronicles keep final vowels (koine or semi-koine spelling): cons.-final 13-23%. Schivenoglia (Mantua) and Grumello (Pavia) are the most dialectal.
- Wikisource: lmo, eml, fur have no wikisource; pms/lij wikisource contain only modern (19-20th c.) literature (checked page lists), so nothing period there except the Genoese rhymes transcribed on it.wikisource (AGI volumes).
- NOT obtained (no scriptable full text found): Bifrun's NT 1560 (only excerpts inside Ulrich chrestomathy), Bolognese statutes, Ferrarese diaries (RIS 1738 scans have long-s OCR ruin), Piedmontese statutes, Lombard/Emilian herbals or medical prose, Condaghi (Silki, Trullas, Bonarcado), Statuti di Sassari, Cagliari carte volgari (only Google-scan OCR of Archivio storico sardo too corrupt), early Corsican (Filippini 1594 is literary Tuscan; Della Grossa not found). Serapiom-type herbals are Venetian and already covered elsewhere.
- Also fetched but rejected: Brisighella chronicle (Calegari; literary Italian), Verri/Bellintani/Sabbioneta parts of Raccolta cronisti (Italianized), Mussafia Monumenti antichi (Venetian), Decurtins Chrestomathie vols (17th c.+ or modern).
- Consonant-final share is confounded by OCR noise in the Romansh files and by sigmatic plurals in Friulian/Romansh/Sardinian(-s absent).
