# MANIFEST_orient

## Status as of 13 Oct 2026

The manifest covers the groups `arabic`, `persian`, `hebrew`, `judeoarabic` and one file from `greek` (Anna Komnene); the other file of the group `greek`, `greek_dioscorides_materia_medica.txt`, is described in `MANIFEST_mediterranean.md`, the table above does not count it.

| group | files | words (`\w+`, as in `docs/distributed/korpusy/jazyky_skupiny.md`) | words (`wc -w`) | to scans |
|---|---|---|---|---|
| arabic | 20 | 3366095 | 3503567 | 20 |
| greek | 1 | 145836 | 146887 | 1 |
| hebrew | 17 | 2268747 | 2249011 | 17 |
| judeoarabic | 2 | 215405 | 189140 | 2 |
| persian | 8 | 740032 | 749706 | 8 |
| total | 48 | 6736115 | 6838311 | 48 |

The word counts in the manifest are `wc -w` (whitespace) and match the disk for all 48 files; the column `\w+` is the one the scripts read. I did not change any count.

Readers: the per-text scans (`lm_scan.py`, `burst_scan.py`) take every text with at least 12,000 words (column "to scans"), the per-group samples (`period_battery.load_period_samples`: `ending_typology.py`, `parts_hmm.py`, `bruteforce.py`) take 30,000 words per group, the same portion from each work, in chunks of 2,000 words; the overview is in `docs/distributed/korpusy/jazyky_skupiny.md`.

Oriental/Greek period corpora (agent: orient). Cleaned: headers, page/milestone markers, HTML, footnotes, diacritics/nikud/tatweel, Latin script, digits stripped; punctuation and paragraph breaks kept. Words = whitespace tokens.

| file | language | script | work | author | date (CE) | genre | source | words | notes |
|---|---|---|---|---|---|---|---|---|---|
| arabic_ibn_baytar_jami.txt | Arabic | Arabic | al-Jami li-mufradat al-adwiya wa-l-aghdhiya | Ibn al-Baytar (d. 646 AH) | c.1240s | pharmacology/herbal | https://github.com/OpenITI/RELEASE (OpenITI RELEASE 2025-1-9, id JK009278) | 389837 | Dar al-Kutub al-Ilmiyya 2001; human-corrected |
| arabic_ibn_sina_qanun.txt | Arabic | Arabic | al-Qanun fi l-tibb | Ibn Sina (d. 428 AH) | c.1025 | medicine | https://github.com/OpenITI/RELEASE (OpenITI RELEASE 2025-1-9, id Shamela0010706) | 704002 | 11th c. but THE medical text of 15th c.; ed. Dinnawi |
| arabic_ibn_rushd_kulliyyat.txt | Arabic | Arabic | al-Kulliyyat fi l-tibb | Ibn Rushd (d. 595 AH) | c.1180 | medicine | https://github.com/OpenITI/RELEASE (OpenITI RELEASE 2025-1-9, id ALCorpus00021) | 126929 |  |
| arabic_ibn_nafis_sharh_tashrih.txt | Arabic | Arabic | Sharh tashrih al-Qanun | Ibn al-Nafis (d. 687 AH) | c.1250 | anatomy commentary | https://github.com/OpenITI/RELEASE (OpenITI RELEASE 2025-1-9, id JK009287) | 105226 |  |
| arabic_ibn_nafis_shamil.txt | Arabic | Arabic | al-Shamil fi l-sina'a al-tibbiyya | Ibn al-Nafis (d. 687 AH) | c.1250 | medicine | https://github.com/OpenITI/RELEASE (OpenITI RELEASE 2025-1-9, id Shamela0000240) | 42242 | partial edition (small) |
| arabic_baghdadi_sharh_fusul_buqrat.txt | Arabic | Arabic | Sharh Fusul Buqrat (Hippocratic Aphorisms) | Abd al-Latif al-Baghdadi (d. 629 AH) | c.1220 | medicine | https://github.com/OpenITI/RELEASE (OpenITI RELEASE 2025-1-9, id ArabCommAph051688866Vols) | 71865 |  |
| arabic_razi_mansuri.txt | Arabic | Arabic | al-Mansuri fi l-tibb | al-Razi (d. 313 AH) | c.920 | medicine | https://github.com/OpenITI/RELEASE (OpenITI RELEASE 2025-1-9, id ALCorpus00034) | 102304 | 10th c., classic read in 15th c. |
| arabic_israili_aghdhiya.txt | Arabic | Arabic | Kitab al-Aghdhiya wa-l-adwiya | Isaac Israeli (d. c.320 AH) | c.930 | dietetics/pharmacology | https://github.com/OpenITI/RELEASE (OpenITI RELEASE 2025-1-9, id Shia004668) | 171645 | 10th c.; Jewish physician, Arabic |
| arabic_ibn_zuhr_taysir.txt | Arabic | Arabic | al-Taysir fi l-mudawat wa-l-tadbir | Ibn Zuhr (d. 557 AH) | c.1160 | medicine | https://github.com/OpenITI/RELEASE (OpenITI RELEASE 2025-1-9, id AOCP20251104042) | 101393 | uncorrected OCR (Kraken) |
| arabic_ibn_jazla_taqwim_abdan.txt | Arabic | Arabic | Taqwim al-abdan | Ibn Jazla (d. 493 AH) | c.1090 | medicine (tables) | https://github.com/OpenITI/RELEASE (OpenITI RELEASE 2025-1-9, id AOCP20251104033) | 72967 | uncorrected OCR |
| arabic_ibn_qayyim_tibb_nabawi.txt | Arabic | Arabic | al-Tibb al-nabawi | Ibn Qayyim al-Jawziyya (d. 751 AH) | c.1350 | medicine/prophetic | https://github.com/OpenITI/RELEASE (OpenITI RELEASE 2025-1-9, id JK000010) | 74169 |  |
| arabic_dhahabi_tibb_nabawi.txt | Arabic | Arabic | al-Tibb al-nabawi | al-Dhahabi (d. 748 AH) | c.1340 | medicine/prophetic | https://github.com/OpenITI/RELEASE (OpenITI RELEASE 2025-1-9, id ShamAY0033562BK1) | 36544 |  |
| arabic_abu_bakr_baytar_kamil_sinaatayn.txt | Arabic | Arabic | Kamil al-sina'atayn (veterinary/hippiatry) | Abu Bakr b. Badr al-Baytar (d. 741 AH) | c.1340 | veterinary | https://github.com/OpenITI/RELEASE (OpenITI RELEASE 2025-1-9, id Archive20210208) | 60250 |  |
| arabic_damiri_hayat_hayawan.txt | Arabic | Arabic | Hayat al-hayawan al-kubra | al-Damiri (d. 808 AH) | 1371 | zoology/materia medica | https://github.com/OpenITI/RELEASE (OpenITI RELEASE 2025-1-9, id JK009229) | 515085 |  |
| arabic_qazwini_ajaib_makhluqat.txt | Arabic | Arabic | Aja'ib al-makhluqat | al-Qazwini (d. 682 AH) | c.1270 | cosmography/natural history | https://github.com/OpenITI/RELEASE (OpenITI RELEASE 2025-1-9, id Masaha004844) | 114046 |  |
| arabic_ibn_wasif_shah_ajaib.txt | Arabic | Arabic | Mukhtasar aja'ib al-dunya | Ibn Wasif Shah (d. c.596 AH) | c.1200 | mirabilia/history | https://github.com/OpenITI/RELEASE (OpenITI RELEASE 2025-1-9, id Masaha004092) | 99715 |  |
| arabic_ibn_abi_usaybia_uyun.txt | Arabic | Arabic | Uyun al-anba fi tabaqat al-atibba | Ibn Abi Usaybi'a (d. 668 AH) | c.1245 | biographies of physicians | https://github.com/OpenITI/RELEASE (OpenITI RELEASE 2025-1-9, id Shamela0006687) | 256637 |  |
| arabic_ibn_khaldun_muqaddima.txt | Arabic | Arabic | al-Muqaddima | Ibn Khaldun (d. 808 AH) | 1377 | history/sociology | https://github.com/OpenITI/RELEASE (OpenITI RELEASE 2025-1-9, id JK000420 (ara2)) | 188399 | ~188k tokens, Muqaddima only |
| arabic_ibn_battuta_rihla.txt | Arabic | Arabic | al-Rihla | Ibn Battuta (d. 779 AH) | 1355 | travel | https://github.com/OpenITI/RELEASE (OpenITI RELEASE 2025-1-9, id Shamela0011769) | 197207 |  |
| arabic_ibn_jubayr_rihla.txt | Arabic | Arabic | al-Rihla | Ibn Jubayr (d. 614 AH) | 1185 | travel | https://github.com/OpenITI/RELEASE (OpenITI RELEASE 2025-1-9, id JK000416) | 73105 |  |
| persian_abu_maali_kalila_dimna.txt | Persian | Arabic (Persian) | Kalila u Dimna | Abu al-Ma'ali Nasrallah Munshi | c.1144 | fables/prose | https://github.com/OpenITI/RELEASE (OpenITI RELEASE 2025-1-9, id PDL00018) | 81150 |  |
| persian_nizam_mulk_siyar_muluk.txt | Persian | Arabic (Persian) | Siyar al-muluk (Siyasatnama) | Nizam al-Mulk (d. 485 AH) | c.1090 | statecraft prose | https://github.com/OpenITI/RELEASE (OpenITI RELEASE 2025-1-9, id EShia0012496) | 72959 |  |
| persian_hujwiri_kashf_mahjub.txt | Persian | Arabic (Persian) | Kashf al-mahjub | Hujwiri (d. c.465 AH) | c.1070 | Sufism prose | https://github.com/OpenITI/RELEASE (OpenITI RELEASE 2025-1-9, id PDL00009) | 145531 | 11th c. |
| persian_tusi_ajaib_nama.txt | Persian | Arabic (Persian) | Aja'ib-nama (Aja'ib al-makhluqat) | Muhammad b. Mahmud Tusi Salmani | c.1160 | cosmography/natural history | https://github.com/OpenITI/RELEASE (OpenITI RELEASE 2025-1-9, id AOCP20251117010) | 155871 | OCR of print edition |
| persian_ibn_ilyas_kifaya_mansuri.txt | Persian | Arabic (Persian) | Kifayat-i Mansuri (anatomy) | Mansur b. Muhammad b. Ilyas Shirazi | c.1400 | medicine/anatomy | https://github.com/OpenITI/RELEASE (OpenITI RELEASE 2025-1-9, id AOCP20251117026) | 125762 | OCR; begins with library catalogue record (few lines) - not stripped |
| persian_madkhal_ahkam_nujum.txt | Persian | Arabic (Persian) | Tarjuma-yi Madkhal ila ilm ahkam al-nujum (Abu Nasr Qummi) | Abu Nasr Qummi; anonymous Persian translator | 12th c. | astrology | https://github.com/OpenITI/RELEASE (OpenITI RELEASE 2025-1-9, id AOCP20251117008) | 57443 | OCR; editorial preface at start; some Arabic quotations; stray "<" from OCR |
| persian_nizami_arudi_chahar_maqala.txt | Persian | Arabic (Persian) | Chahar maqala (includes chapters on medicine & astrology) | Nizami Arudi | c.1155 | prose (secretaries, poets, astrologers, physicians) | https://github.com/OpenITI/RELEASE (OpenITI RELEASE 2025-1-9, id AOCP202502141202) | 27767 | OCR |
| persian_najjar_qazwini_yawaqit_ulum.txt | Persian | Arabic (Persian) | Yawaqit al-ulum wa-mawaqit al-nujum | Najjar Qazwini | c.1180 | sciences/astronomy | https://github.com/OpenITI/RELEASE (OpenITI RELEASE 2025-1-9, id AOCP202502141217) | 83223 | OCR; some word-joining errors |
| hebrew_maimonides_guide_ibn_tibbon.txt | Hebrew | Hebrew | Moreh Nevukhim (Guide of the Perplexed), Ibn Tibbon translation + translator intro | Maimonides / Samuel ibn Tibbon | 1190 / 1204 | philosophy/science (cosmology, astronomy) | Sefaria-Export (storage.googleapis.com/sefaria-export/json/...) version "Moreh Nevuchim, translated by Ibn Tibon" | 145458 | Translation from Judeo-Arabic |
| judeoarabic_maimonides_guide.txt | Judeo-Arabic | Hebrew | Dalalat al-ha'irin (Guide), original Judeo-Arabic text | Maimonides | 1190 | philosophy/science | Sefaria-Export (storage.googleapis.com/sefaria-export/json/...) version "Judeo Arabic, Paris, 1856 [jrb]" | 142251 | Munk edition; Arabic language in Hebrew script; same content as previous |
| judeoarabic_yehuda_halevi_kuzari.txt | Judeo-Arabic | Hebrew | Kitab al-Khazari (Kuzari), original | Yehuda Halevi | c.1140 | philosophy/apologetics | Sefaria-Export (storage.googleapis.com/sefaria-export/json/...) version "Kitab al Khazari [jrb]" | 46889 |  |
| hebrew_yehuda_halevi_kuzari.txt | Hebrew | Hebrew | Sefer ha-Kuzari, Ibn Tibbon translation | Yehuda Halevi / Yehuda ibn Tibbon | 1140 / c.1167 | philosophy | Sefaria-Export (storage.googleapis.com/sefaria-export/json/...) version "Sefer haKuzari - Project Ben-Yehuda" | 47902 |  |
| hebrew_gersonides_milhamot_hashem.txt | Hebrew | Hebrew | Milhamot Hashem (incl. astronomy bk 5, physics) | Gersonides (Ralbag) | 1329 | philosophy/astronomy/science | Sefaria-Export (storage.googleapis.com/sefaria-export/json/...) version "Milhamot Hashem, Leipzig, 1866" | 168626 |  |
| hebrew_ralbag_torah.txt | Hebrew | Hebrew | Commentary on the Torah | Gersonides | c.1330 | biblical commentary w/ science | Sefaria-Export (storage.googleapis.com/sefaria-export/json/...) version "Ralbag on Torah, Venice, 1547" | 234683 |  |
| hebrew_albo_ikkarim.txt | Hebrew | Hebrew | Sefer ha-Ikkarim | Joseph Albo | 1425 | philosophy | Sefaria-Export (storage.googleapis.com/sefaria-export/json/...) version "Sefer Ha-'ikkarim" | 175393 |  |
| hebrew_bahya_hovot_halevavot.txt | Hebrew | Hebrew | Hovot ha-Levavot (Ibn Tibbon translation) | Bahya ibn Paquda / Yehuda ibn Tibbon | c.1080 / 1161 | ethics/philosophy | Sefaria-Export (storage.googleapis.com/sefaria-export/json/...) version "Chovat Halevavot, Warsaw 1875" | 85813 | only ~86k of ~89k merged; 11th c. original |
| hebrew_bahya_ben_asher_kad_hakemach.txt | Hebrew | Hebrew | Kad ha-Kemach | Bahya ben Asher | c.1300 | ethics/homiletics | Sefaria-Export (storage.googleapis.com/sefaria-export/json/...) version "Kad HaKemach, Warsaw 1872" | 169008 |  |
| hebrew_sefer_hasidim.txt | Hebrew | Hebrew | Sefer Hasidim | Judah he-Hasid | c.1200 | ethics/folk practice | Sefaria-Export (storage.googleapis.com/sefaria-export/json/...) version "Sefer Chassidim, Zhitomir, 1857" | 113684 |  |
| hebrew_maalot_hamiddot.txt | Hebrew | Hebrew | Ma'alot ha-Middot | Yehiel b. Yekutiel | c.1300 | ethics | Sefaria-Export (storage.googleapis.com/sefaria-export/json/...) version "Warsaw, 1887" | 74961 |  |
| hebrew_orchot_tzadikim.txt | Hebrew | Hebrew | Orchot Tzadikim | anonymous | c.1500 | ethics | Sefaria-Export (storage.googleapis.com/sefaria-export/json/...) version "Torat Emet 357" | 65072 |  |
| hebrew_maimonides_mishneh_torah_madda_astronomy.txt | Hebrew | Hebrew | Mishneh Torah: Foundations, Human Dispositions (medicine/diet), Torah Study, Foreign Worship (astrology), Repentance, Sanctification of the New Month (astronomy) | Maimonides | 1180 | halakha/science excerpts | Sefaria-Export (storage.googleapis.com/sefaria-export/json/...) version "Torat Emet 363" | 51862 |  |
| hebrew_maimonides_minor_ibn_ezra_yesod_mora.txt | Hebrew | Hebrew | Eight Chapters, Millot ha-Higgayon, Ibn Ezra Yesod Mora | Maimonides; Abraham ibn Ezra | 12th c. | ethics/psychology, logic, philosophy | Sefaria-Export (storage.googleapis.com/sefaria-export/json/...) version "Wikisource / Milot Higayon Warsaw 1928 / Yesod Mora Jerusalem 1931" | 27914 | mixed small works |
| hebrew_radak_genesis.txt | Hebrew | Hebrew | Commentary on Genesis | David Kimhi (Radak) | c.1200 | biblical commentary | Sefaria-Export (storage.googleapis.com/sefaria-export/json/...) version "Presburg A. Schmid, 1842" | 85421 |  |
| hebrew_rashi_torah.txt | Hebrew | Hebrew | Commentary on the Torah | Rashi | c.1090 | biblical commentary | Sefaria-Export (storage.googleapis.com/sefaria-export/json/...) version "Rosenbaum & Silbermann 1929-34 (Sefaria)" | 166292 |  |
| hebrew_ibn_ezra_torah.txt | Hebrew | Hebrew | Commentary on the Torah | Abraham ibn Ezra | c.1150 | biblical commentary/grammar/astronomy | Sefaria-Export (storage.googleapis.com/sefaria-export/json/...) version "Piotrkow 1907-11 (Gen, Ex); "On Your Way" (Lev, Num, Deut)" | 166170 | Lev-Deut from Sefaria "On Your Way" version (only one available; edition unverified) |
| hebrew_ramban_torah.txt | Hebrew | Hebrew | Commentary on the Torah | Nahmanides (Ramban) | c.1270 | biblical commentary | Sefaria-Export (storage.googleapis.com/sefaria-export/json/...) version "Sefaria Vocalized Edition" | 366893 |  |
| hebrew_sforno_torah.txt | Hebrew | Hebrew | Commentary on the Torah | Obadiah Sforno | c.1520 | biblical commentary | Sefaria-Export (storage.googleapis.com/sefaria-export/json/...) version "Sefaria Vocalized Edition" | 103859 | early 16th c. - slightly out of period |
| greek_anna_comnena_alexiad.txt | Greek | Greek (polytonic, accents kept) | Alexiad | Anna Komnene | c.1148 | history | First1KGreek tlg2703.tlg001.1st1K-grc1.xml | 146887 | github.com/OpenGreekAndLatin/First1KGreek; OCR-derived, noisy (stray periods, wrong accents); hyphenation repaired |

## Totals

| language | files | words |
|---|---|---|
| Arabic | 20 | 3503567 |
| Persian | 8 | 749706 |
| Hebrew | 17 | 2249011 |
| Judeo-Arabic | 2 | 189140 |
| Greek | 1 | 146887 |

## Notes

- OpenITI dates in the file name are AH; CE dates above are approximate. OpenITI Persian/Arabic files with AOCP*/Kraken ids are uncorrected OCR.
- Judeo-Arabic Guide and Hebrew Ibn Tibbon Guide are the same work in two languages (near-parallel text) - do not pool for cross-language comparisons without care. Same for the two Kuzari files.
- Hebrew nikud/cantillation removed; maqaf replaced with space; final letter forms untouched. Sefaria HTML footnotes and section-heading spans removed.
- Arabic pre-1100 texts kept as classics of medicine read in the 15th c. (Qanun, Mansuri, Israili).

## Tried, not obtained

- Medieval Hebrew medical/scientific texts (Maimonides Medical Aphorisms, Regimen of Health, Hebrew Qanun/Canon translations, Zerahiah/Shem Tov medical works): not in Sefaria; web search found no free digital full text. Hebrew closest scientific content: Gersonides Milhamot Hashem (astronomy), Maimonides Guide, Mishneh Torah Madda + New Month.
- Byzantine Greek: First1KGreek covers mostly antiquity to ~6th c.; only Anna Komnene (12th c.) found. Byzantine medicine/astrology (Actuarius, Psellos, Photius, Nicephorus Gregoras) not on GitHub in open form (TLG-only); Greek Wikisource not pursued in depth.
- Judeo-Arabic: only two works found on Sefaria (Guide, Kuzari; ~189k words total); no medical Judeo-Arabic. OpenITI has none (only Judeo-Persian Geniza documents).
- Persian: OpenITI has few corrected Persian prose texts; mostly OCR. Persian poetry (Sa'di, Hafiz, Rumi, Nizami) deliberately skipped (prose preferred). Persian medicine: only Kifayat-i Mansuri.
- Not downloaded, available if wanted: al-Razi al-Hawi (1.1M tokens), Ibn Sina Shifa natural sciences, Ibn Hubal Mukhtarat fi l-tibb (OCR), Mujarrad of Abd al-Latif (OCR), Ibn al-Hajj etc.
