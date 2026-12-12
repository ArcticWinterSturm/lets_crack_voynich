# Period corpora, north set (Germanic/Slavic/French) - MANIFEST

## Status as of 13 Oct 2026

The manifest covers the groups `enhg`, `mhg`, `oldczech`, `me`, `frm`, `ofr`, `mdu`, `mnd` and `polish`; all files of these groups on disk are in the manifest.

| group | files | words (`\w+`, as in `docs/distributed/korpusy/jazyky_skupiny.md`) | words (`wc -w`) | to scans |
|---|---|---|---|---|
| enhg | 98 | 1668540 | 1579489 | 73 |
| frm | 5 | 436409 | 412098 | 5 |
| mdu | 13 | 1214654 | 1207818 | 9 |
| me | 33 | 3257600 | 3379354 | 32 |
| mhg | 47 | 618400 | 579163 | 30 |
| mnd | 1 | 44728 | 44757 | 1 |
| ofr | 3 | 126106 | 122980 | 3 |
| oldczech | 90 | 1070061 | 1070473 | 40 |
| polish | 2 | 145540 | 146131 | 1 |
| total | 292 | 8582038 | 8542263 | 194 |

The word counts in the tables below are `wc -w` (whitespace) and match the disk; the column `\w+` is the one the scripts read. The group `ofr` (Old French) is in section 5 and was added on 12 Oct 2026; its row was missing from the Totals table at the end, added. Section 8 (Hungarian) says "not delivered", but there are seven files `hungarian_*.txt` on disk; they are described in `MANIFEST_mediterranean.md`, not here.

Readers: the per-text scans (`lm_scan.py`, `burst_scan.py`) take every text with at least 12,000 words (column "to scans"), the per-group samples (`period_battery.load_period_samples`: `ending_typology.py`, `parts_hmm.py`, `bruteforce.py`) take 30,000 words per group, the same portion from each work, in chunks of 2,000 words; the overview is in `docs/distributed/korpusy/jazyky_skupiny.md`.

Generated for the Voynich statistics project. Word counts = whitespace-separated tokens of the delivered file (punctuation tokens attached to words; ReF/ReM texts contain original punctuation only). All files UTF-8, medieval spelling as in the edition (see per-row notes).

## 1. Early New High German (ReF, 1350-1500 + 3 early-16c practical texts) - `enhg_*.txt`

Source: Referenzkorpus Frühneuhochdeutsch (ReF v1.0.2, Wegera/Solms/Demske/Dipper 2021), CC BY-SA 4.0, https://zenodo.org/record/5793616 (via https://www.linguistics.rub.de/ref/). Diplomatic transcriptions in original spelling (long s kept as `ſ`, superscript letters as Unicode combining/modifier chars). Time filter: ReF periods 14,2 / 15,1 / 15,2 plus three 16,1 practical texts (F166 dye recipes, F167 herbal/recipe collection 1511, F081 Gersdorff Feldbuch der Wundarznei 1517). Each ReF text is an excerpt of typically 12-25k words, not the whole work. Editorial modern punctuation tokens `(,)` `(.)` etc. dropped; original virgules kept. Line break = sentence (prose, punctuation-based; where a text has no punctuation: manuscript line) or manuscript/print line (verse). Line-end hyphen marks `=` removed and words re-joined. Where ReF has the text in two annotation versions only one is used. Cf. ReF `text-type` for genre (RE = Realientexte/science/medicine, RG = legal, CB = chronicle, EB = devotional, KT = theology, UN = entertainment).

| file | dialect | work | author | date | genre (ReF) | P/V | edition | words |
|---|---|---|---|---|---|---|---|---|
| enhg_25_farbrezepte_fur_garne.txt | ripuarisch (-) | 25 Farbrezepte für Garne | - | 1. Hälfte 16. Jh. | nicht definiert | prose/other | Keine Edition vorhanden. | 1246 |
| enhg_altdeutsche_predigten_unbekannt.txt | obersächsisch (unbekannt (Schreibort)) | Altdeutsche Predigten | unbekannt | Anfang bis Mitte 14. Jh. | 7. EB: Erbauliche Texte; Predigt(-sammlung) | prose | Schönbach 1896 1. Bd.: Texte. Graz 1886. XVIII, 531 S. | 21102 |
| enhg_altestes_stadtbuch_dresden.txt | obersächsisch (Schreibort: Dresden) | Ältestes Stadtbuch Dresden | - | Auswahl: 1413-1423 | RG (Rechts- und Geschäftstexte: Stadtbuch/Rechtsbu | prose | Die drei ältesten Stadtbücher Dresdens (1404-1476). Bearbeitet von Jens Klingner und Robert Mund. Hrsg. v. Tho | 8940 |
| enhg_augsburger_passionsspiel.txt | ostschwäbisch (Augsburg (unklar)) | Augsburger Passionsspiel | - | letztes Viertel 15. Jh. | UN (Unterhaltende Literatur, geistl. Spiel) | verse | Hartmann, August (Hg.): Das Oberammergauer Passionsspiel in seiner ältesten Gestalt. Leipzig 1880. | 19492 |
| enhg_bayerische_chronik_ulrich_fuetrer.txt | mittelbairisch (Herstellungsort/Schreibort München) | Bayerische Chronik | Ulrich Füetrer | 4. Viertel 15. Jh. | CB (chronikalische und Berichtstexte) | prose | Spiller, Reinhold (1909) | 19509 |
| enhg_begencknus_kayserlicher_maiestat.txt | mittelbairisch (-) | Begencknus:Kayserlicher Maiestat | vom kaiserl. Rat autorisierte Fassu | nach 12.07.1493 | CB Chronikalische und Berichts-Texte (Bericht) | prose | nicht vorhanden | 2048 |
| enhg_bergrecht_johann_von_gelnhausen_ubersetzer.txt | - (-) | Bergrecht | Johann von Gelnhausen (Übersetzer) | 2. Dekade 15. Jh. (d.h. zw.  | RG (Rechts- und Geschäftstexte: Bergrecht) | prose | Constitutiones Juris Metallici Wenceslai II. (Jus Regale Montanorum) b. Deutsche Uebersetzung des Johannes von | 18078 |
| enhg_biblia_bibel_koln.txt | ripuarisch (-) | Biblia [Bibel; Köln] | - | 1478 | - | prose | - | 23545 |
| enhg_bihtebuoch.txt | südrheinfränkisch (-) | Bihtebuoch | - | 3. Viertel 14. Jh. | KT, kirchlich theologische Texte | prose | keine | 12467 |
| enhg_breydenbach_die_heyligen_reyssen_gen.txt | hessisch (-) | Breydenbach: die heyligen reyßen gen Jherusalem | Bernhard von Breidenbach | 1486 | CB Reisebericht | prose | Mozer, Isolde (Hrsg.): Bernhard von Breydenbach. Peregrinatio in terram sanctam. Frühneuhochdeutscher Text und | 24741 |
| enhg_buch_aller_verbotenen_kunste.txt | ostschwäbisch (Schreibort: Augsburg) | Buch aller verbotenen Künste | Johannes Hartlieb | 1465 | RE (Realientexte: Alchemie/Magie/Mantik) | prose | Johann Hartliebs Buch aller verbotenen Kunst. Untersucht und herausgegeben von Dora Ulm, Halle 1914. (z.T. feh | 21245 |
| enhg_buch_altvater_vitaspatrum_dt_alemannische.txt | schwäbisch (-) | Buch Altväter, 'Vitaspatrum', dt. ('Alemannische Vitaspatrum' [S4]) | Rufinus &lt;Aquileiensis&gt;, Klost | um 1400 | EB | prose | keine Edition vorhanden | 20968 |
| enhg_buch_der_natur.txt | mittelbairisch ((Schreibort) Regensburg (?)) | Buch der Natur | Konrad Megenberg | ca. 1350-75 | RE Realientexte/Wissenschaftstexte | prose | Franz Pfeiffer 1861 (vgl. Titus) | 17022 |
| enhg_buch_der_sieben_grade.txt | - (-) | Buch der sieben grade | Mönch von Heilsbronn | um 1400 | EB (Erbauliche Literatur, Mystik) | verse | Der Mönch von Heilsbronn. Zum ersten Male vollständig herausgegeben von Dr. J. F. L. Theod. Merzdorf Berlin: H | 11703 |
| enhg_buch_von_den_sechs_namen.txt | - (-) | Buch von den sechs Namen des Fronleichnams | Mönch von Heilsbronn | Ende 14. Jh. (Schneider) bis | KT (Kirchlich-Theologisches Schrifttum) | prose | Dr. J. F. L. Theod. Merzdorf, (Hrsg.): Der Mönch von Heilsbronn. Berlin 1870, S. 1-68. | 21971 |
| enhg_buch_von_troja.txt | ostschwäbisch (Nördlingen (?)) | Buch von Troja | Hans Mair | vollendet 1392 | UN | prose | Das "Buch von Troja" von Hans Mair. Kritische Textausgabe und Untersuchung von Hans-Josef Dreckmann. München 1 | 28743 |
| enhg_buchlein_der_ewigen_weisheit.txt | oberrheinisch (Straßburg, Kloster zum grünen Wörth (Schreibort)) | Büchlein der ewigen Weisheit | Heinrich Seuse | um 1370 | EB | prose | Heinrich Seuse: Deutsche Schriften. Im Auftrag der Württembergischen Kommission für Landesgeschichte hg. v. Ka | 16207 |
| enhg_buchlein_von_der_fialen_gerechtigkeit.txt | nordbairisch (-) | Büchlein von der fialen Gerechtigkeit | Roritzer, Matthäus | 1486 | RE Realientexte/Wissenschaftstexte | prose | - | 3653 |
| enhg_chronik_des_konzils_zu_konstanz.txt | oberrheinisch (-) | Chronik des Konzils zu Konstanz | Ulrich von Richental | um 1465 | CB Chronikalische und Berichtstexte (Chronik/Beric | prose | Chronik des Konstanzer Konzils. 1414-1418. Von Ulrich Richental. Eingel. und hrsg. v. Thomas Martin Buck. (Kon | 20259 |
| enhg_das_buch_der_cirurgia.txt | oberrheinisch (-) | Das Buch der Cirurgia | Hieronymus Brun$chwig | 1497 | RE | prose | ohne Edition | 20877 |
| enhg_das_buoch_von_dem_leben.txt | ostschwäbisch (-) | Das buoch von dem leben und sitten der heydnischen maister | Burlaeus, Gualtherus | 1490 | CB | prose | - | 21247 |
| enhg_das_narrenschiff_sebastian_brant.txt | hochalemannisch (-) | Das Narrenschiff | Sebastian Brant | 1499 | UN (Unterhaltende Literatur, Satire) | verse | - | 30360 |
| enhg_das_rote_buch_der_stadt.txt | schwäbisch (Schreibort: Ulm) | Das rote Buch der Stadt Ulm | - | 1376 | RG (Rechts- und Geschäftstexte; Stadtbuch) | prose | Mollwo, Carl: Das rote Buch der Stadt Ulm. Stuttgart 1905. | 11254 |
| enhg_de_nabuchodonosor_marquard_von_lindau.txt | oberrheinisch (-) | De Nabuchodonosor | Marquard von Lindau | Mitte 15. Jh. (Handschriften | 6 KT Kirchlich-Theologisches Schrifttum | prose | Horwege, Ronald: Marquard von Lindau. De Nabuchodonosor (Kritische Ausgabe), Diss. phil. Indiana University (B | 23476 |
| enhg_denkwurdigkeiten_helene_kottanerin.txt | mittelbairisch (Schreibort Wien) | Denkwürdigkeiten | Helene Kottanerin | nach 1442 | CB (Bericht) | prose | Mollay, Karl (Hrsg.) (1971): Die Denkwürdigkeiten der Helene Kottannerin (1439-1440). Wien (Wiener Neudrucke 2 | 14030 |
| enhg_der_huge_scheppel_der_grafin.txt | hessisch (-) | Der Huge Scheppel der Gräfin Elisabeth von Nassau | - | zwischen 1455 und 1472, Ergä | 5.3. Epik (UN: Erzählung/ Roman) | prose | Hermann Urtel: Der Huge Scheppel der Gräfin Elisabeth von Nassau-Saarbrücken. Nach der Handschrift der Hamburg | 21987 |
| enhg_der_karrenritter_episode_des_mhd.txt | südrheinfränkisch (-) | Der Karrenritter. Episode des mhd. Prosa Lancelot. | - | um 1430 | UN, Epik | prose | Kluge, Reinhold: Der Karrenritter Episode des mittelhochdeutschen Prosa-Lancelot. München 1972. | 21643 |
| enhg_der_nuwen_liebe_bu_och.txt | schwäbisch (-) | Der nüwen liebe bu\och | - | 1486/87 | UN (Unterhaltende Literatur (Lyrik: Minnerede) | verse | Hofmann, Hans: Ein Nachahmer Hermann von Sachsenheim. Diss. Marburg 1893: Edition S. 9-29. | 8021 |
| enhg_der_ring_heinrich_wittenwiler.txt | oberrheinisch (-) | Der Ring | Heinrich Wittenwiler | etwa 1410/1420 | untrhaltende Literatur | verse | - | 16506 |
| enhg_der_rosengarten_zu_worms_r.txt | südrheinfränkisch (-) | Der Rosengarten zu Worms (R) | - | 1370/80 | UN | verse | Wilhelm Grimm: Der Rosengarte, Göttingen 1836. | 18857 |
| enhg_des_gottesfreundes_im_oberland_buch.txt | oberrheinisch (Straßburg) | Des Gottesfreundes im Oberland: Buch von den zwei Mannen | Rulmann Merswin | 1352-1370 | EB | prose | Friedrich Lauchert (Hg.), Des Gottesfreundes im Oberland [= Rulmann Merswin's] Buch v\n den zwei Mannen. Nach  | 20929 |
| enhg_des_pfaffen_geschicht_vnd_histori.txt | südrheinfränkisch (-) | Des pfaffen geschicht vnd histori vom Kalenberg | Phillipp Frankfurter (um 1445/50-15 | 1490 | UN, Epik | verse | - | 15710 |
| enhg_die_24_alten.txt | ripuarisch (-) | Die 24 Alten | Otto von Passau | 1483 | EB, Lebenslehre | prose | - | 22686 |
| enhg_die_chronik_erhards_von_appenwiler.txt | hochalemannisch (Schreibort wahrsch. Basel) | Die Chronik Erhards von Appenwiler 1439-1471, mit ihren Fortsetzungen 1472, 1474 | Erhard von Appenweiler | 1420/30 | CB (Chronikalische und Berichtstexte) | prose | Basler Chroniken. 4. Bd. Bearb. v. August Bernoulli, Leipzig 1890https://archive.org/stream/baslerchroniken00b | 12053 |
| enhg_die_cronica_van_der_hilliger.txt | ripuarisch (-) | Die Cronica van der hilliger $tat van Coellen | - | 1499 | CB | prose | - | 21764 |
| enhg_die_fuchsfalle_jos_von_pfullendorf.txt | schwäbisch (-) | Die Fuchsfalle | Jos von Pfullendorf | 1427 | KT (Kirchlich-Theologisches Schrifttum; theolog. l | prose | - | 13012 |
| enhg_die_geometria_deutsch.txt | nordbairisch (-) | Die Geometria. Deutsch | Mathäus Roritzer (Roriczer) | 1487/88 | RE (Handwerk, Architektur | prose | Ferdinand: Matthäus Roriczer: Das Büchlein von der Fialen Gerechtigkeit. Faks. der Originalausgabe Regensburg  | 1297 |
| enhg_die_landeschronik_von_thuringen_und.txt | hessisch (-) | Die Landeschronik von Thüringen und Hessen bis 1247 und von Hessen seit 1247 | Wiegand v. Gerstenberg | 1493-1499 | CB Chronik | prose | In: Die Chroniken des Wigand Gerstenberg von Frankenberg. Bearb. v. Hermann Diemar. Marburg 1909. S. 1 474 | 22384 |
| enhg_doctrinale_altum_seu_liber_parabolarum.txt | obersächsisch (-) | Doctrinale altum seu liber parabolarum | Alanus de Insulis | ca. 1487/95 | Un (Unterhaltende Literatur) | verse | - | 12001 |
| enhg_edlibach_chronik_gerold_edlibach.txt | hochalemannisch (Zürich, ohchal.) | Edlibach: Chronik | Gerold Edlibach | 1485-86 und Zusätze bis 1530 | CB Chronikalische und Berichts-Texte | prose | Usteri, Joh. Martin: Gerold Edlibach's Chronik mit Sorgfalt nach dem Original copirt und mit einer gleichzeiti | 19447 |
| enhg_eisenacher_chronik_johannes_rothe.txt | thüringisch (-) | Eisenacher Chronik | Johannes Rothe | 2. Vierte/Mitte 15. Jh. | CB (Chronikalische und Berichts-Texte: Chronik) | prose | Sylvia Weigelt (Hg.), Johannes Rothe, Thüringische Landeschronik und Eisenacher Chronik | 18578 |
| enhg_elisabethleben_johannes_rothe.txt | thüringisch (-) | Elisabethleben | Johannes Rothe | 1492 | 7. EB: Erbauliche Texte | verse | Martin J. Schubert und Annegret Haase (Hg.), Johannes Rothes Elisabethleben. Aufgrund des Nachlasses von Helmu | 20300 |
| enhg_erfurter_moralitat_spiel_von_frauen.txt | thüringisch (-) | Erfurter Moralität. Spiel von Frauen Ehre und Schande | unbekannt | 1450 | EB Erbauliche Texte | verse | Roloff, Hans-Gert (Hrsg.): Spiel von Frauen Ehre und Schande. Erfurter Moralität. Band 1: Text, Berlin 2013 (B | 25978 |
| enhg_erfurter_vertrage.txt | thüringisch (-) | Erfurter Verträge | - | nach 06.04.1497 | RG (Rechts- und Geschäftstexte: Verträge) | prose | - | 11975 |
| enhg_eunuchus_terentius_publius_neidhart_hans.txt | schwäbisch (-) | Eunuchus | Terentius, Publius / Neidhart, Hans | 1486 | Drama | prose | Der Eunuchus des Terenz. Uebersetzt von Hans Neidhart 1486. Hermann Fischer (Hrsg), Tübingen 1915 (BLV, Bd. 26 | 20047 |
| enhg_evangelienbuch_hans_immer.txt | hochalemannisch (-) | Evangelienbuch | Hans Immer | 1402 | Evangeliar | prose | keine | 16707 |
| enhg_facetien_augustin_tunger.txt | schwäbisch (Schreibort: Konstanz) | Facetien | Augustin Tünger | 1486 | UN (Unterhaltende Texte: Schwanksammlung) | prose | - | 16698 |
| enhg_feldbuch_der_wundarznei.txt | oberrheinisch (-) | Feldbuch der Wundarznei | Hans von Gersdorff | 1517 | RE (Medizin: Wundarznei/Chirurgie) | prose/other | - | 20365 |
| enhg_gebetbuch_johannes_von_neumarkt_dreifaltigkeitsgebete.txt | nordbairisch (-) | Gebetbuch Johannes von Neumarkt (Dreifaltigkeitsgebete des Petrus Damiani in der | Johann von neumarkt | ca. 1400 - 1450 | KT | prose | - | 2950 |
| enhg_gedichte_heinrich_der_teichner.txt | mittelbairisch (-) | Gedichte | Heinrich der Teichner | um 1360/70 (Roland S.13), 13 | Lyrik | verse | Niewöhner, Heinrich: Die Gedichte Heinrichs des Teichners. Bd. 1-3. Berlin, 1953-1956. | 26804 |
| enhg_goldene_bulle.txt | oberrheinisch (-) | Goldene Bulle | - | 1485 | RG (Rechts- und Geschäftstexte (Urkunde) | prose | - | 18629 |
| enhg_hedwigslegende_peter_freitag_schreiber.txt | schlesisch (-) | Hedwigslegende | Peter Freitag (Schreiber) | 1451 | EB (Erbauliche Literatur, Heiligenlegende) | prose | Ehlert, Trude/Mrozowicz, Wojciech/Lukosz, Jerzy (Hg.): Legenda o sw. Jadwidze. Legende der heiligen Hedwig. Br | 12257 |
| enhg_heiltum_bamberg_die_aussruffunge_des.txt | - (-) | Heiltum Bamberg: Die außruffunge des hochwirdig\n heiligthums des loblichenn sti | - | 1493 | RG (Rechts- und Geschäftstexte: Verzeichnis) | prose | - | 3330 |
| enhg_herzog_rudolf_der_stifter_und.txt | südbairisch (Schreiborte: Hall, Brixen, Meran, Innsbruck, Wien) | Herzog Rudolf der Stifter und die Tiroler Städte | - | 1363 - 1365 | RG Rechts- und Geschäftstexte (Urkunden) | prose | Edition: Huter, Franz (1971): Herzog Rudolf der Stifter und die tiroler Städte. Festgabe der Gewerblichen Wirt | 5288 |
| enhg_historie_graf_soffay.txt | thüringisch (-) | Historie Graf Soffay | - | 1499 | UN (Unterhaltende Literatur) | verse | - | 2452 |
| enhg_historij_des_beleegs_van_nuys.txt | ripuarisch (-) | Historij des beleegs van Nuys | Christian Wierstrait (Wierstraat) | 1476 | CB | verse | Reimchronik der Stadt Neuß aus der Zeit der Belagerung durch Herzog Karl den Kühnen von Burgund. Nach dem Orig | 17659 |
| enhg_hortus_sanitatis_johann_wonnecke_von_cube_kaub.txt | hessisch (-) | Hortus sanitatis | Johann Wonnecke von Cube (Kaub) | 1485 | RE | prose | - | 25888 |
| enhg_hystoria_troyana.txt | südbairisch (-) | Hystoria Troyana | - | ca. 1470 - 1480 | unterhaltende Literatur (Epik) | prose | Gerhard Peter Knapp, Berlin 1970; hat mehr folien erfasst als im Digitalisat vorhanden (1r-21r; 79vb-101va; 15 | 19224 |
| enhg_iatromathematisches_hausbuch_heinrich_stegmuller_von_wiesensteig.txt | schwäbisch (Buchau (bei Biberach)) | Iatromathematisches Hausbuch | Heinrich Stegmüller von Wiesensteig | 1443 | akademische Schriften | prose | keine Edition vorhanden | 23229 |
| enhg_johann_von_neumarkt_hieronymusbriefe.txt | - (-) | Johann von Neumarkt: Hieronymusbriefe | Johannes Torgau | Ende 14. Jh. | - | prose | Das Leben des heil. Hieronymus. In der Uebersetzung des Bischofs Johannes VIII. von Olmütz. Herausgegeben von  | 5952 |
| enhg_krauterbuch_rezeptsammlung.txt | ripuarisch (-) | Kräuterbuch/Rezeptsammlung | - | 1511 | RE | prose/other | nicht vorhanden | 20690 |
| enhg_laiendoktrinal_erhart_gross.txt | - ((Schreibort). Nürnberg) | Laiendoktrinal | Erhart Groß | 1443 | KT (Kirchlich-theologisches Schrifttum) | prose | Heike Riedel-Bierschwale (2009) | 16286 |
| enhg_landregister_sorau_unruh_nitze.txt | schlesisch (Sorau) | Landregister Sorau | Unruh, Nitze | 1381 | 1. RG Rechts- und Geschäftstexte; Grundbuch | prose | Hrsg. v. Johannes Schultze. Berlin 1936 (Brandenburgische Landbücher Bd. 1 = VHKB VIII, 1) XXXVI, 131 S. | 25055 |
| enhg_lanntzilet_ulrich_fuetrer.txt | mittelbairisch (-) | Lanntzilet | Ulrich Füetrer | Ende 15. Jh. (Petzet S. 1, N | 5. UN Unterhaltende Texte - 5.3. Epik (Versepos) | verse | Lenk (1989) Str. 1 - 1122; Voss (1996) Str. 1123 - 6009 | 15693 |
| enhg_leipziger_asop_eventuell_johannes_grundemann_mackert_2012.txt | obersächsisch (-) | Leipziger Äsop | eventuell Johannes Grundemann (Mack | 1. Hälfte 15. Jh. | UN (Unterhaltende Literatur, Epik, Fabel) | verse | - | 10369 |
| enhg_liegnitzer_stadtrechtsbuch_a.txt | schlesisch (-) | Liegnitzer Stadtrechtsbuch (A) | Nikolaus Wurm | 1400-1450 (1. Hf./ 2. Vt. 15 | Prosa (Sachtext, Rechtstext) | prose | - | 18641 |
| enhg_lobspruch_auf_nurnberg.txt | - (() | Lobspruch auf Nürnberg | Hans Rosenplüt | Mitte 15. Jh. | UN (Unterhaltende Literatur) | verse | singen | 2502 |
| enhg_marterbuch_klosterneuburg.txt | mittelbairisch (-) | Märterbuch Klosterneuburg | - | Anfang 15. Jh. | EB (Erbauliche Texte) | verse | Erich Gierlach (1928). Das Märterbuch. Die Klosterneuburger Handschrift 713. Berlin. | 23526 |
| enhg_meisterlieder_hans_folz.txt | - (-) | Meisterlieder | Hans Folz | 1485/1490 (Handschriftencens | UN (Unterhaltende Literatur, Lyrik) | verse | Mayer 1908 | 15267 |
| enhg_meisters_godefrit_hagen_derzeit_stadtschreibers.txt | ripuarisch (-) | Meisters Godefrit Hagen, derzeit Stadtschreibers Reimchronik der Stadt Cöln aus  | Hagen, Gottfried | 1. Drittel 15. Jh. | CB Stadtchronik/Reimchronik | verse | E. von Groote: Reimchronik der Stadt Cöln aus dem dreizehnten Jahrhundert. Mit Anmerkungen und Wörterbuch nach | 19865 |
| enhg_mondwahrsagetext_mondbuch.txt | südrheinfränkisch (-) | Mondwahrsagetext / Mondbuch | - | 1400 -1420 (Wegener); um 140 | RE Realientexte/ Wissenschaftstexte | verse | Robert Vian, Ein Mondwahrsagebuch, Diss. Heidelberg, Halle a.d. Saale 1910. | 8757 |
| enhg_naturlehre_mainau_mainauer_deutschherr.txt | hochalemannisch (-) | Naturlehre Mainau | Mainauer Deutschherr | Ende 14. Jhd. | RE | prose | Meinauer Naturlehre, hrsg. v. Wilhelm Wackernagel. Bibliothek des Literarischen Vereins, Bd. 22. Stuttgart 185 | 6202 |
| enhg_neues_buch_koln.txt | ripuarisch (Köln) | Neues Buch Köln | Gerlach von Hauwe | 1360-1396 | CB | prose | Filatkina, Natalia und Monika Hanauska: Dat Nuwe Boych. Universität Trier. 20. Juni 2012 &lt;www.neuesbuch.uni | 13319 |
| enhg_ohne_titel_berner_weltgerichtsspiel.txt | hochalemannisch (-) | ohne Titel, [Berner Weltgerichtsspiel] | unbekannt; nicht (!) Jacob am Grund | 1462 | UN - Unterhaltende Texte 5.1. Drama (geistl. Spiel | verse | Wolfgang Stammler (Hg.): Berner Weltgerichtsspiel. Aus der Handschrift des 15. Jahrhunderts (Texte des späten  | 6318 |
| enhg_oswald_von_wolkenstein_lieder.txt | südbairisch (-) | Oswald von Wolkenstein: Lieder | Oswald von Wolkenstein | um 1432 fertiggestellt, mit  | Unterhaltende Texte - Lyrik | verse | Die Lieder Oswalds von Wolkenstein. Hg. v. Karl Kurt Klein. Tübingen, 1987. | 15970 |
| enhg_passion_sterzing.txt | südbairisch (-) | Passion Sterzing | - | 1481/96 | erbauliche Texte (unteraltende Literatur: geistlic | verse | Wackernell: Altdt. Passionsspiele aus Tirol Graz 1897 | 6797 |
| enhg_passionstraktet_nikolaus_schulmeister.txt | hochalemannisch (Luzern (Schreibort)) | Passionstraktet | Nikolaus Schulmeister | 1396 | KT (Kirchl.-Theologisches Schrifttum) | prose | keine vorhanden | 20203 |
| enhg_pater_noster_in_wlgari_expositum.txt | moselfränkisch (-) | Pater Noster in wlgari expositum per cardinalem de Cusa | Nikolaus Cusanus | 1451; Entstehung des handsch | EB: Erbauliche Texte (Predigt) | prose | Cusanus Texte: I. Predigten. 6. Die Auslegung des Vaterunsers in vier Predigten. Hrsg. v. Josef Koch und Hans  | 3729 |
| enhg_pauli_johannes_predigten.txt | oberrheinisch (-) | Pauli, Johannes: Predigten | Johannes Pauli | 1490-94 (zu Paulis Lebenszei | EB (Predigt) | prose | Bögen zur Vokalmarkierung (im Transkript bisher \*) werden in E mit Akzentzeichen realisiert | 17064 |
| enhg_pickering_christi_leiden_in_einer.txt | moselfränkisch (-) | [Pickering] Christi Leiden in einer Vison geschaut (K) | - | um 1400 | EB | prose | An edition of Christi Leiden in einer Vision geschaut based on the text of MS 115 of the St. Nikolaus Hospital | 9485 |
| enhg_pilgerfahrt_des_traumenden_monchs_aus.txt | hessisch (-) | Pilgerfahrt des träumenden Mönchs. Aus der Berleburger Handschrift. | - | Anfang 15	Jh. | EB, Pilgerbuch | verse | Bömer, Aloys (Hg.): Die Pilgerfahrt des träumenden Mönchs. Aus der Berleburger Handschrift (DTM 25). Berlin 19 | 20950 |
| enhg_pontus_und_sidonia_in_der.txt | südrheinfränkisch (-) | Pontus und Sidonia in der Verdeutschung eines Ungenannten aus dem 15. Jahrhunder | - | 2. H., 15. Jhd. | UN, Epik | prose | Karin Schneider (Hg.), Pontus und Sidonia in der Verdeutschung eines Ungenannten aus dem 15. Jahrhundert (Text | 20421 |
| enhg_practica_des_algorismus_ratisbonensis.txt | nordbairisch (-) | Practica des Algorismus Ratisbonensis | Fridericus (Friedrich Gerhart?) (al | 1455-1461 | Rechenbuch | prose | 1. Vogel, Kurt: Die Practica des Algorismus Ratisbonensis. Ein Rechenbuch des Benediktinerklosters St. Emmeram | 16350 |
| enhg_practica_engel_johannes.txt | mittelbairisch (-) | Practica | Engel, Johannes | 1496 | RE Realientexte/Wissenschaftstexte (Astrologie/Ast | prose | keine | 4201 |
| enhg_psalmen_trebnitz_ein_schreiber.txt | schlesisch (Schlesien) | Psalmen Trebnitz | ein Schreiber | 14. Jahrhundert | Psalter | prose | - | 20915 |
| enhg_rationale_divinorum_officiorum.txt | mittelbairisch (Wien (Schreibort)) | Rationale divinorum officiorum | Guilelmus Durandus (Wilhelm Durandu | 6.4.1384 (100 Jahre nach Abf | 6. KT (liturgisches Handbuch, kirchliche Enzyklopä | prose | Buijssen 1966 | 33115 |
| enhg_reformatio_sigismundi.txt | ostschwäbisch (Schreibort: Augsburg (St. Ulrich und Afra)) | Reformatio Sigismundi | - | 1447 | RG (Rechts- und Geschäftstexte: Verordnung, Gesetz | prose | Koller, Heinrich (Hg.): Reformation Kaiser Siegmunds (Monumenta Germaniae Historica 500 - 1500. Staatsschrifte | 20338 |
| enhg_reimpaarspruche_folz_hans.txt | - (-) | Reimpaarsprüche | Folz, Hans | 1479, 1480 und 1482 | 5. UN Unterhaltende Texte | verse | Hans Folz, Die Reimpaarsprüche. Hrsg. v. Hanns Fischer. München 1961 (mit Bibliographie der Drucke). | 30531 |
| enhg_runtingerbuch_angehorige_kontor_der_familie_runtinger.txt | nordbairisch (-) | Runtingerbuch | Angehörige Kontor der Familie Runti | 1383-1407 | RG: Handelsbuch, Handel, Münzwesen | prose | Das Runtingerbuch (1383-1407) und verwandtes Material zum Regensburger-südostdeutschen Handel- und Münzwesen,  | 13571 |
| enhg_sammelhandschrift_munchen_staatsbibliothek_cgm_5235.txt | ripuarisch (-) | Sammelhandschrift München, Staatsbibliothek, Cgm 5235 [verschiedene Titel] | - | 4. Viertel, 14. Jhd. | - | prose | - | 20095 |
| enhg_sendbrief_von_wahrer_andacht.txt | nordbairisch (Nordbayern) | Sendbrief von wahrer Andacht | Eberhard Mardach | 1428 | EB: Erbauliche Texte | prose | nicht vorhanden | 3752 |
| enhg_sermon_und_historia.txt | obersächsisch (-) | Sermon und Historia | Johannes Tauler | 17.03.1498 | - | prose | - | 19720 |
| enhg_st_anselmi_fragen_an_maria.txt | - (-) | St. Anselmi Fragen an Maria | - | 1477/1479 | EB Erbauliche Texte | prose | - | 5939 |
| enhg_tafeln_christlicher_weisheit.txt | nordbairisch (-) | Tafeln christlicher Weisheit | unbekannt | ca. 1448 | KT (Kirchlich-Theologisches Schrifttum) Katechismu | prose | Weidenhiller, Egino (Hrsg.): Untersuchungen zur deutschsprachigen Literatur des späten MA, München 1965 (NTU 1 | 22670 |
| enhg_thuringer_spiele.txt | thüringisch (-) | Thüringer Spiele | - | 3. Viertel 14. Jh. | UN (Unterhaltende Literatur) | verse | Beckers, O. (Hrsg.): Das Spiel von den zehn Jungfrauen und das Katharinenspiel, in: Vogt, F. (Hrsg.): Germanis | 4470 |
| enhg_thuringische_chronik_konrad_stolle.txt | thüringisch (-) | Thüringische Chronik | Konrad Stolle | 15. Jh. | CB (Chronikalische und Berichts-Texte: Chronik) | prose | Thiele, Richard: Memoriale - thüringisch-erfurtische Chronik - von Konrad Stolle. Mit einem Titelbilde, Epitap | 20526 |
| enhg_ulmer_wundarznei_magnus_bengger_bl_179v.txt | schwäbisch (-) | Ulmer Wundarznei | Magnus Bengger (Bl. 179v) | 4. V. 15. Jh. | RE (Realientexte: Wundarznei) | prose | Jürgen Martin, Die Ulmer Wundarznei. Einleitung, Text, Glossar zu einem Denkmal deutscher Fachprosa des 15. Ja | 20406 |
| enhg_zwickauer_rechtsbuch_stadtschreiber_heinrich.txt | obersächsisch (-) | Zwickauer Rechtsbuch | Stadtschreiber Heinrich | 1348-1526 (1350-1400) | RG (Rechts- und Geschäftstexte: Rechtsbuch) | prose | Ullrich, Günther u. Hans Planitz (Hrsg.): Zwickauer Rechtsbuch. Weimar: Verlag Hermann Böhlaus Nachf. 1941 (=  | 8991 |

Subtotal ENHG: 98 files, 1579489 words.

## 2. Middle High German 1250-1350 (ReM) - `mhg_*.txt`

Source: Referenzkorpus Mittelhochdeutsch (ReM v2.1, Klein/Wegera/Dipper/Wich-Reif), CC BY-SA 4.0, https://zenodo.org/record/13982324 (TEI download; overview https://www.linguistics.rub.de/rem/). Only texts with date group 13,2 (1250-1300) or 14,1 (1300-1350); prose ('P'/'PV') texts plus 4 verse texts (Heinrich von Freiberg Tristan [Bohemian], Herbort von Fritzlar, Hugo von Trimberg Renner, Ulrich von Liechtenstein Frauendienst). Charters (Urkunden) excluded. Diplomatic transcription (ſ, abbreviations resolved as Unicode modifiers) with manuscript lines; word-splits (`join` attribute) re-glued; editorial `<supplied>` letters included. Older ReM texts (1050-1250) not delivered (out of period).

| file | dialect | work | period group | manuscript | words |
|---|---|---|---|---|---|
| mhg_admonter_benediktinerregel.txt | bair - 13,E | Admonter Benediktinerregel (M508, P) | 13_2 | Admont, Stiftsbibl Cod. 624 | 16735 |
| mhg_amtleutebuch_von_st_brigida.txt | ripuar. - 13,2 | Amtleutebuch von St. Brigida (M303, P) | 13_2 | Köln, Hist. Archiv der Stadt Best. 30 (Verf. u. Verw.) G 33 | 3144 |
| mhg_augsburger_stadtbuch.txt | ostschwäb. - 13,2 | Augsburger Stadtbuch (M411, P) | 13_2 | Augsburg, Stadtarchiv Reichsstadt - Augsburg Lit. 32 | 19678 |
| mhg_bartholomaus_m1.txt | bair. - 13,2 | Bartholomäus (M1) (M302, P) | 13_2 | München, Staatsbibl. Cgm 92 | 11405 |
| mhg_baumgarten_geistlicher_herzen_l.txt | bair.-ostalem. (ostschwäb.) - 13,2 | Baumgarten geistlicher Herzen (L) (M401, P) | 14_1 | München, Staatsbibl. Cgm 6247 | 12564 |
| mhg_berliner_evangelistar.txt | thür.-obersächs. - 14,1-14,2 | Berliner Evangelistar (M402, P) | 14_1 | Berlin, Staatsbibl. mgq 533 | 16177 |
| mhg_buch_der_konige_d1.txt | bair - 13,4V (80er Jahre) | Buch der Könige (D1) (M403, P) | 13_2 | Karlsruhe, Landesbibl. Cod. Donaueschingen 739 | 12274 |
| mhg_christine_ebner_engelthaler_schwesternbuch_von.txt | ofrk-nordbair - um 1350 | Christine Ebner: ‘Engelthaler Schwesternbuch’ (‘Von der genaden uberlast’) (N2) (M406, P) | 14_1 | Nürnberg, Germanisches Nationalmuseum Hs. 1338 | 12262 |
| mhg_das_buch_von_guter_speise.txt | ofrk - 1345-1354 | Das Buch von guter Speise (M539, PV) | 14_1 | München, Universitätsbibl. 2° Cod. ms. 731 | 7916 |
| mhg_david_von_augsburg_traktate.txt | westl. mittelbair. - 13,E/um1300 | David von Augsburg, Traktate (M405, P) | 13_2 | München, Staatsbibl. Cgm 183 | 12984 |
| mhg_deutschordensregeln_und_statuten.txt | mfrk - um/kurz nach 1300 | Deutschordensregeln und -statuten (M527, P) | 14_1 | Darmstadt, Universitäts- und Landesbibl. Hs. 468 | 8602 |
| mhg_die_lilie_prosateil.txt | ripuar. - 13,2 | Die Lilie (Prosateil) (M327, P) | 13_2 | Wiesbaden, Landesbibl. Hs. 68 | 3888 |
| mhg_evangelienbuch_des_matthias_von_beheim.txt | omd. - 14,1 | Evangelienbuch des Matthias von Beheim (M318, P) | 14_1 | Leipzig, Universitätsbibl. Ms. 34 | 16166 |
| mhg_franziskanerregel_augsburger_drittordensregel.txt | ostschwäb - 14,A | Franziskanerregel (Augsburger Drittordensregel) (M521, P) | 14_1 | Augsburg, Archiv des Bistums ohne Sign. | 2836 |
| mhg_gebetbuch_fur_nonnen.txt | bair - um 1310 | Gebetbuch für Nonnen (M518, PV) | 14_1 | München, Staatsbibl. Cgm 101 | 12231 |
| mhg_heinrich_von_freiberg_tristan_f.txt | omd. (böhmisch) - 14,1 | Heinrich von Freiberg: Tristan (F) (M311, V) | 14_1 | Florenz, Nationalbibl. Cod. B.R. 226 | 13611 |
| mhg_herbort_von_fritzlar_liet_von.txt | unterofrk-md - 1333 | Herbort von Fritzlar: Liet von Troye H (M541H, V) | 14_1 | Heidelberg, Universitätsbibl. Cpg 368 | 85546 |
| mhg_hermann_von_fritzlar_heiligenleben.txt | hess-thür - 1349? | Hermann von Fritzlar: Heiligenleben (M407, P) | 14_1 | Heidelberg, Universitätsbibl. Cpg 113 | 14511 |
| mhg_hugo_von_konstanz_predigten.txt | alem - 14,A | Hugo von Konstanz: Predigten (M523, P) | 14_1 | Karlsruhe, Landesbibl. Cod. St. Georgen 31 | 6865 |
| mhg_hugo_von_st_victor_expositio.txt | alem - 13,E oder um 1300 | Hugo von St. Victor: Expositio in regulam St. Augustini (M513, P) | 13_2 | Zürich, Zentralbibl. Cod. Rh. 99b | 16324 |
| mhg_hugo_von_trimberg_renner_e.txt | ofrk. (nürnbergisch) - 14,1 | Hugo von Trimberg: Renner (E) (M334, V) | 14_1 | Erlangen, Universitätsbibl. Ms. B 4 | 12731 |
| mhg_jenaer_martyrologium.txt | thür. - 13,2 | Jenaer Martyrologium (M408, P) | 13_2 | Jena, Universitäts- und Landesbibl. Ms. Bos. q. 3 | 13691 |
| mhg_johannes_tauler_predigten_w2.txt | ripuar. - 14,2 | Johannes Tauler: Predigten (W2) (M340, P) | 14_1 | Wien, Österr. Nationalbibl. Cod. 2744 | 16994 |
| mhg_klagschrift_der_gesellschaft_der_alten.txt | rhfrk-hess - 1322 | Klagschrift der Gesellschaft der alten Geschlechter zu Mainz (M533, P) | 14_1 | Hessisches Staatsarchiv Darmstadt, Urkun B 19 Nr. 270 | 3766 |
| mhg_kolner_eidbucher.txt | rip - 1321 | Kölner Eidbücher (M528, P) | 14_1 | Köln, Hist. Archiv der Stadt Best. 30 (Verf. u. Verw.) V 1 | 3980 |
| mhg_kolner_klosterpredigten.txt | rip - 14 | Kölner Klosterpredigten (M547, P) | 14_1 | Hamburg, Staats- und Universitätsbibl. Cod. theol. 2205 [verschollen] | 11580 |
| mhg_lancelot_msp.txt | südrheinfränkisch, alemannisch - 13,2 | Lancelot Msp (M548, P) | 13_2 | [a] Amorbach, Fürstl. Leiningensches Arc [a] ohne Signatur; [b] ohne Si | 5387 |
| mhg_leipziger_predigen_a.txt | omd (mit bair. Spuren) - 14,1 | Leipziger Predigen A (M536, P) | 14_1 | Leipzig, Universitätsbibl. Hs. 760 | 3630 |
| mhg_mettener_predigtsammlung_ii.txt | bair - 13,3V | Mettener Predigtsammlung II (M509, P) | 13_2 | München, Staatsbibl. Cgm 88 | 5495 |
| mhg_millstatter_kuppitschsche_predigtsammlung.txt | bair - 13,M | Millstätter [Kuppitsch’sche] Predigtsammlung (M161, P) | 13_2 | Karlsruhe, Landesbibl. Cod. Donaueschingen 290 | 3887 |
| mhg_mitteldeutsche_predigten_fr_g_h1.txt | rhfrk. - 13,2 | Mitteldeutsche Predigten (Fr/G/H1) (M328, P) | 13_2 | [a] Frankfurt a. M., Universitätsbibl.;  [a] Fragm. germ. II 2; [b] Hs. | 10125 |
| mhg_morgensegen_kolner.txt | mfrk - 13,3V | Morgensegen, Kölner (M148, P) | 13_2 | Hannover, Landesbibl. Ms. I 81 (Teil II) | 358 |
| mhg_muhlhauser_rechtsbuch_n.txt | nordthür. - 13,2 | Mühlhäuser Rechtsbuch (N) (M320, P) | 13_2 | Nordhausen, Stadtarchiv Ms. II, Na 6 | 12468 |
| mhg_nikolaus_von_strassburg_predigten_c.txt | alem. - 14,2 | Nikolaus von Straßburg: Predigten (C) (M322, P) | 14_1 | St. Florian, Stiftsbibl. Cod. XI 284 | 21265 |
| mhg_nurnberger_stadtbuch.txt | ofrk (nürnbergisch) - um 1320/23-1360/62 | Nürnberger Stadtbuch (M540, P) | 14_1 | Reichsstadt Nürnberg, Amt- und Standbüch Amt- und Standbücher Nr. 227 | 11679 |
| mhg_nurnberger_stadtbuch_satzungsbuch_i_a.txt | ofrk. - 14,1 | Nürnberger Stadtbuch (Satzungsbuch I/A) (M338, P) | 14_1 | Nürnberg, Staatsarchiv Reichsstadt Nürnberg, Amts- un | 4855 |
| mhg_oberaltaicher_evangelistar.txt | (ostmittel)bair. - 14,1 | Oberaltaicher Evangelistar (M323, P) | 14_1 | München, Staatsbibl. Cgm 66 | 12916 |
| mhg_osterreichischer_bibelubersetzer_klosterneuburger_evangelienwerk.txt | bair - um 1340 | Österreichischer Bibelübersetzer: Klosterneuburger Evangelienwerk (M520, P) | 14_1 | Schaffhausen, Stadtbibl. Cod. Gen. 8 | 13705 |
| mhg_oxforder_benediktinerregel.txt | nordrhfrk.-hess. - 14,1 | Oxforder Benediktinerregel (M324, P) | 14_1 | Oxford, Bodleian Libr. MS Laud Misc. 237 | 14797 |
| mhg_rede_von_den_15_graden.txt | mfrk. (ripuar.) - 14,1 | Rede von den 15 Graden (P) (M404, P) | 14_1 | Prag, Bibl. des Klosters Strahov Cod. DG IV 17 | 13821 |
| mhg_ruprecht_von_freising_freisinger_rechtsbuch.txt | mittelbair. - 14 | Ruprecht von Freising: Freisinger Rechtsbuch (M410, P) | 14_1 | München, Stadtarchiv Zimelie 1 (Codex urbis Monacen | 12671 |
| mhg_salomons_haus_von_den_zeichen.txt | rhfrk.-hess. - 13,2 | Salomons Haus (+ ‘Von den Zeichen der Messe’ S. 105-138, Vaterunserauslegung S.  (M337, P) | 13_2 | Gießen, Universitätsbibl. Hs. 876 | 14132 |
| mhg_schwabenspiegel.txt | alem. - 13,2 | Schwabenspiegel (M339, P) | 13_2 | Karlsruhe, Landesbibl. Cod. Donaueschingen 738 | 12544 |
| mhg_schwarzwalder_predigten_gr.txt | alem. - 13,2 | Schwarzwälder Predigten (Gr) (M332, P) | 13_2 | Freiburg i. Br., Universitätsbibl. Hs. 460 | 15912 |
| mhg_ulrich_von_liechtenstein_frauendienst_m.txt | bair. - 13,2 | Ulrich von Liechtenstein: Frauendienst (M) (M314, V) | 13_2 | München, Staatsbibl. Cgm 44 | 12559 |
| mhg_weingartner_reisesegen.txt | rhfrk - 13,2 | Weingartner Reisesegen (M201, PV) | 13_2 | Stuttgart, Landesbibl. Cod. HB II 25 | 82 |
| mhg_wurzburger_polizeisatze.txt | ofrk. - 14,1 | Würzburger Polizeisätze (M356, P) | 14_1 | München, Universitätsbibl. 2° Cod. ms. 731 | 8414 |

Subtotal MHG: 47 files, 579163 words.

## 3. Old Czech - `oldczech_*.txt`

Source: Vokabulář webový (Ústav pro jazyk český AV ČR), module Edice / Staročeská textová banka: transcribed electronic editions, https://vokabular.ujc.cas.cz/moduly/edicni/ (full-text pages fetched folio by folio, `bez-aparatu` view, TLS certificate of that host does not validate so `verify=False` was used). **Terms of use (https://vokabular.ujc.cas.cz/moduly/edicni/podminky-uziti): personal non-commercial use only; redistribution of the editions prohibited - do not publish/commit these files to a public repo.** Text is the editors' *transcription* (Old Czech phonemic transcription with diacritics, e.g. `ie`, `ú`, `ě`; corrected readings; editorial supplied text in [ ] kept without brackets; footnote apparatus removed) - NOT a graphemic diplomatic transcription. Crawler limit: max 70 folio pages per edition, so long works (Bible, Postila, Chronicle) are truncated at the first ~70 pages; short works are complete. Line = paragraph (prose) or verse line.

| file | work | author | date | genre | prose/verse | manuscript/print | words |
|---|---|---|---|---|---|---|---|
| oldczech_albrant_konske_lekarstvi.txt | [Horse medicine, KNM IV H 28] | Albrant, mistr: | 1444 | medicine | prose | Library of the National Museum (Prague, Czechia), shelfmark IV H 28, 319r–324v, 1444 | 1761 |
| oldczech_aseneth.txt | [Aseneth] |  | 1470 | - | prose | Library of the National Museum (Prague, Czechia), shelfmark III H 29, 58v–80r, 1470 | 3125 |
| oldczech_astrologie_stockholm.txt | [Astrology from the Stockholm manuscript of the Dream Book of Vavřinec z Březové] |  | 1471 | - | prose | Moravian Land Archive (Brno, Czechia), shelfmark G 10, no. 412, 14–35, 1471 | 4917 |
| oldczech_bechynka_sbornik_traktatu.txt | [Miscellany of treatises of Jan Bechyňka, Neuberg manuscript] | Bechyňka, Jan: | around 1500 | - | prose | Library of the National Museum in Prague (Prague, Czechia), shelfmark IV H 45, 1r–225v, around 1500 | 25842 |
| oldczech_belial.txt | [Belial] | Jacobus de Theramo: | mid-15th century | - | prose | Library of the National Museum (Prague, Czechia), shelfmark IV E 29, 154v–193v, mid-15th century | 27174 |
| oldczech_benes_z_horovic_twingerova_kronika.txt | Translation of Twinger's chronicle | Beneš z Hořovic: | around 1445 | chronicle | prose | Library of the National Museum (Prague, Czechia), shelfmark II C 10, 1r–27v, 86r–156v, around 1445 | 23245 |
| oldczech_bible_drazdanska_jan.txt | Dresden Bible, Gospel of John |  | 2nd half of the 1360s | biblical text | prose | Saxon State Library – State and University Library in Dresden (Die Sächsische Landesb | 15811 |
| oldczech_bible_drazdanska_lukas.txt | Dresden Bible, Gospel of Luke |  | 2nd half of the 1360s | biblical text | prose | Saxon State Library – State and University Library in Dresden (Die Sächsische Landesb | 20769 |
| oldczech_bible_kladrubska_pentateuch.txt | [Kladruby Bible, Pentateuch] |  | 1471 | biblical text | prose | National Library of the Czech Republic (Prague, Czechia), shelfmark XVII A 29, 4v–78r, 1471 | 54212 |
| oldczech_bible_mikulovska_marek.txt | [Mikulov Bible, Gospel of Mark] |  | 1440–1460 | biblical text | prose | Moravian Land Library (Brno, Czechia), shelfmark Mk 1, 469v–479r, 1440–1460 | 12114 |
| oldczech_bible_olomoucka_jan.txt | Olomouc Bible, Gospel of John |  | 1417 | biblical text | prose | Research Library in Olomouc (Olomouc, Czechia), shelfmark M III 1/II, ff. 213r–225v, 1417 | 16046 |
| oldczech_bible_olomoucka_lukas.txt | Olomouc Bible, Gospel of Luke |  | 1417 | biblical text | prose | Research Library in Olomouc (Olomouc, Czechia), shelfmark M III 1/II, ff. 196v–213r, 1417 | 21092 |
| oldczech_cerny_lekarstvi_uzitecne.txt | Useful and excellent medicine, management against infected air and against m | Černý, Jan: | 1518 | medicine | prose | Nuremberg or Plzeň: Höltzel, Hieronymus or Pekk, Jan, 1518. Library of the National Museum ( | 4788 |
| oldczech_cerny_spis_o_nemocech_mornich.txt | Treatise on plague diseases, how people should behave before and after that time | Černý, Jan: | 1506 | medicine | prose | Litomyšl: Olivetský z Olivetu, Pavel, 1506. Library of the National Museum (Prague, Czechia), shelfmark | 8020 |
| oldczech_chelcicky_devet_kusov.txt | Nine golden pieces of master Jan Hus | Chelčický, Petr: | 2nd half of the 15th century | - | prose | Bibliothèque nationale de France (Paris, France), shelfmark Fonds slave 29, 248r–251v, 2nd half of the 15th century | 1688 |
| oldczech_ctenie_nikodemovo.txt | [Reading of Nicodemus] |  | 1442 | - | prose | Royal Canonry of Premonstratensians at Strahov (Prague, Czechia), shelfmark DR III 32, 1r–94r, 1442 | 14134 |
| oldczech_flaska_sbirka_prislovi.txt | [Collection of proverbs attributed to Smil Flaška z Pardubic] | Flaška z Pardubic, Smil (?): | end of the 14th century | - | prose | State Regional Archive (Třeboň, Czechia), shelfmark A 4, 42r–46v, end of the 14th century | 1495 |
| oldczech_gesta_romanorum.txt | [Gesta Romanorum] |  | 1473 | - | prose | Library of the National Museum (Prague, Czechia), shelfmark III E 48, 148 f., 1473 | 26504 |
| oldczech_havel_ze_strahova_lecive_vody.txt | [Part of a treatise on healing waters] | Havel ze Strahova: | beginning of the 15th century | medicine | prose | Library of the National Museum in Prague (Prague, Czechia), shelfmark XI A 27, 1r, beginning of the 15th century | 315 |
| oldczech_herbar_se_zdravovedou.txt | [herbal with a health lore] |  | around 1410 | medicine | prose | Library of the National Museum in Prague (Prague, Czechia), shelfmark II F 2, 259r–285v, around 1410 | 16239 |
| oldczech_hus_dcerka.txt | [The Daughter, or On knowing the right way to salvation] | Hus, Jan: | 1414 | - | prose | Library of the National Museum (Prague, Czechia), shelfmark IV C 18, 213r–227v, 1414 | 8609 |
| oldczech_hus_devet_zlatych_kusu.txt | Nine golden pieces | Hus, Jan: | 1st half of the 15th century | - | prose | Research Library in Olomouc (Olomouc, Czechia), shelfmark M I 34, 57v–57v, 1st half of the 15th century | 288 |
| oldczech_hus_jadro_uceni.txt | [The core of Christian teaching] | Hus, Jan: | 1432/1433 | - | prose | Österreichische Nationalbibliothek (Vienna, Austria), shelfmark Cod. 4557, 225r–228r, 1432/143 | 1147 |
| oldczech_hus_o_sesti_bludiech.txt | On the six errors | Hus, Jan: | 1414 | treatise | prose | Library of the National Museum (Prague, Czechia), shelfmark shelfmark IV C 18, ff. 201r–212v, 1414 | 9145 |
| oldczech_hus_svatecni_postila.txt | Postil for feast days | Hus, Jan: | 2nd half of the 15th century | - | prose | Strahov Library (Prague, Czechia), shelfmark DE IV 23, 445v–568v, 2nd half of the 15th century | 21870 |
| oldczech_hus_vyklad_otcenase.txt | [Exposition of the Lord's Prayer] | Hus, Jan: | beginning of the 15th century | - | prose | National Library of the Czech Republic (Prague, Czechia), shelfmark V A 23, 195v−196r, beginning of the 15th century | 795 |
| oldczech_hus_zrcadlo_cloveka_hrisneho.txt | [Mirror of the sinful man, the so-called greater] | Hus, Jan: | mid-15th century | - | prose | National Library of the Czech Republic (Prague, Czechia), shelfmark XI C 3, 101r–110r, mid-15th century | 3777 |
| oldczech_hvezdarstvi_krale_jana.txt | [Astronomy of King John] |  | mid-15th century | - | prose | Library of the National Museum in Prague (Prague, Czechia), shelfmark II F 14, 95 f., mid-15th century | 22647 |
| oldczech_jadro_lekarske_1518.txt | [Medical core] |  | 1518 | medicine | prose | Library of the National Museum in Prague (Prague, Czechia), shelfmark I F 11, 369 pp., 1518 | 25809 |
| oldczech_jakoubek_knizky_o_veceri_pane.txt | [Little books on the Lord's Supper] | Jakoubek ze Stříbra (Jan Čapek?): | 1432/1433 | - | prose | Österreichische Nationalbibliothek (Vienna, Austria), shelfmark Cod. 4557, 76r–88v, 1432/1433 | 4513 |
| oldczech_kabatnik_cesta_z_cech_do_jeruzaleme.txt | [Journey from Bohemia to Jerusalem and Egypt in 1491–1492] | Kabátník, Martin: | 1493–1503 | travelogue | prose | Prague Castle Archive (Prague, Czechia), shelfmark O 35, 182v–219r, 1493–1503 | 17265 |
| oldczech_kazani_admontska.txt | [Admont sermons] |  | beginning of the 15th century | sermons | prose | National Library of the Czech Republic (Prague, Czechia), shelfmark XX B 3, 134r–137r, beginning of the 15th century | 2482 |
| oldczech_kazani_dzikovska.txt | [Dzików sermons for the de sanctis cycle] |  | 1420s | sermons | prose | Biblioteka Jagiellońska Uniwersytetu Jagiellońskiego (Kraków, Poland), shelfmark Przyb. 177/51 | 40830 |
| oldczech_kniha_vyborna_o_prirozeni.txt | [Excellent book on the nature and manner of the four seasons and twelve months |  | 1528 | medicine, astrology | prose | Plzeň: Pekk, Jan, 1528. Research Library in Olomouc (Olomouc, Czechia), shelfmark 28.738, A1r–B4 | 3714 |
| oldczech_knihy_lekarske_1502.txt | [Medical books] |  | 1502–1503 | medicine | prose | Moravian Land Library (Brno, Czechia), shelfmark Rkp 156, 168 f., 1502–1503 | 25123 |
| oldczech_kristan_z_prachatic_lekarstvie.txt | These are the medicines of master Křišťan |  | around 1440 | medicine | prose | Yale University (Cunnecticut, United States of America), shelfmark Mellon MS 9, 69r–76v, around 1440 | 4238 |
| oldczech_kristan_z_prachatic_pojednani_o_moru.txt | [treatise on the plague] | z Prachatic, Křišťan (?): | mid-15th century | medicine | prose | Land Archive in Opava, Olomouc branch (Olomouc, Czechia), shelfmark CO.300, 287v–288v, mid-15th century | 689 |
| oldczech_kronika_trojanska.txt | [Trojan chronicle] |  | 1469 | chronicle | prose | National Library of the Czech Republic (Prague, Czechia), shelfmark XVII B 6, 78r–172v, 1469 | 30674 |
| oldczech_lapidar_frantiskansky.txt | [lapidary from Franciscan medicine] |  | mid-15th century | lapidary | prose | National Library of the Czech Republic (Prague, Czechia), shelfmark XI C 2, 292r−295r, mid-15th century | 1579 |
| oldczech_lapidar_muzejni_sbornik.txt | [lapidary from the museum medical miscellany] |  | around 1500 | lapidary | prose | Library of the National Museum (Prague, Czechia), shelfmark II H 4, 564–589, around 1500 | 3319 |
| oldczech_lapidar_vodnansky.txt | [lapidary from the Vodňany manuscript] |  | around 1410 | lapidary | prose | Library of the National Museum (Prague, Czechia), shelfmark II F 2, 161r–166r, around 1410 | 3221 |
| oldczech_lekarsky_sbornik_knizni.txt | [medical miscellany from the library of the Czartoryski princes] |  | 2nd half of the 15th century | medicine | prose | Biblioteka Książąt Czartoryskich (Kraków, Poland), shelfmark B 1497, 19–272, 2nd half of the 15th century | 24198 |
| oldczech_lekarstvi_neznameho_frantiska_1498.txt | [Medicine of an unknown Franciscan, manuscript NK XVII D 10] |  | 1498–1503 | medicine | prose | National Library of the Czech Republic (Prague, Czechia), shelfmark XVII D 10, 53r–60r, 1498–1503 | 5076 |
| oldczech_lekarstvi_neznameho_frantiska_knm.txt | [Medicine of an unknown Franciscan, manuscript KNM IV H 28] |  | 1444 | medicine | prose | Library of the National Museum (Prague, Czechia), shelfmark IV H 28, 27r–92v, 1444 | 14086 |
| oldczech_lekarstvi_neznameho_frantiska_pol_15st.txt | [Medicine of an unknown Franciscan, manuscript NK XVII B 18] |  | mid-15th century | medicine | prose | National Library of the Czech Republic (Prague, Czechia), shelfmark XVII B 18, 1r–173v, mid-15th century | 18213 |
| oldczech_leky_proti_11_neduhum.txt | [Remedies against 11 ailments] |  | turn of the 14th and 15th centuries | medicine | prose | National Library of the Czech Republic (Prague, Czechia), shelfmark XI E 4, 61v–62r, turn of the 14th and 15th centuries | 335 |
| oldczech_lucidar.txt | Lucidar |  | 1498 | - | prose | Plzeň: Mikuláš Bakalář, 1498. Strahov Library (Prague, Czechia), shelfmark DR IV 37/f, 1r–30r | 7110 |
| oldczech_mandeville_cestopis.txt | [Travel book of the so-called Mandeville in the translation of Vavřinec z Březové] |  | mid-15th century | travelogue | prose | Royal Canonry of Premonstratensians at Strahov (Prague, Czechia), shelfmark DG III 7, 117r–168v, mid-15th century | 27719 |
| oldczech_mastickar_drkolensky.txt | [The Ointment Seller, Drkolná manuscript] |  | 2nd half of the 14th century | - | prose | (Drkolná, Austria), shelfmark , 2 fol.; 2r–3v, 2nd half of the 14th century | 1038 |
| oldczech_mastickar_muzejni.txt | [The Ointment Seller, museum manuscript] |  | mid-14th century | - | prose | Library of the National Museum (Prague, Czechia), shelfmark 1 Ac 55, 3 fol.; 1r–6v, mid-14th century | 2481 |
| oldczech_nauceni_ludvika_z_pernstejna.txt | [Instruction of Ludvík z Pernštejna to parents on their own upbringing] |  | turn of the 15th and 16th centuries | - | prose | Library of the National Museum in Prague (Prague, Czechia), shelfmark V H 30, 1r–108v, turn of the 15th and 16th centuries | 4364 |
| oldczech_neubersky_sbornik.txt | [Neuberg miscellany] | Hynek z Poděbrad: | end of the 15th century | - | prose | Library of the National Museum in Prague (Prague, Czechia), shelfmark V E 39, 1 A c 100, 1r–228v, IIv–IVv | 27028 |
| oldczech_o_pousteni_krve.txt | [On bloodletting] |  | end of the 15th century | medicine | prose | National Library of the Czech Republic (Prague, Czechia), shelfmark XVII D 10, 242r, end of the 15th century | 504 |
| oldczech_olomoucke_povidky.txt | [Olomouc tales] |  | 2nd half of the 15th century | - | prose | Research Library in Olomouc (Olomouc, Czechia), shelfmark M II 190, 249r–280r, 2nd half of the 15th century | 15373 |
| oldczech_pasional_klementinsky_mladsi.txt | [Passional of the Clementinum, the younger] |  | 1476 | - | prose | National Library of the Czech Republic (Prague, Czechia), shelfmark XVII D 8, 328 fol., 1476 | 18300 |
| oldczech_pasional_knihy_o_zivotech_svatych.txt | [Passional, Book on the lives of the saints] |  | 1476 (?) | - | prose | Plzeň (?): Printer of Arnošt's Statutes (?), 1476 (?). Library of the National Museum (Prague, Czechia | 22634 |
| oldczech_povidka_o_alexandru_velikem.txt | [prose tale about Alexander the Great] |  | around 1445 | - | prose | Library of the National Museum (Prague, Czechia), shelfmark II C 10, 28r–84v, around 1445 | 20190 |
| oldczech_povidka_o_bruncvikovi.txt | [tale of Bruncvík, manuscript U] |  | 1st half of the 15th century | - | prose | National Library of the Czech Republic (Prague, Czechia), shelfmark XI B 4, 203r–208v, 1st half of the 15th century | 5154 |
| oldczech_povidka_o_tobiasovi.txt | [Tale of Tobias, manuscript B] |  | 1471 | biblical text | prose | Moravian Land Archive in Brno (Brno, Czechia), shelfmark G 10, no. 461, 155r–162r, 1471 | 4726 |
| oldczech_povidka_o_veronice.txt | [Tale of Veronica] |  | 1442 | - | prose | Royal Canonry of Premonstratensians at Strahov (Prague, Czechia), shelfmark DR III 32, 100r–122v, 144 | 3832 |
| oldczech_proroci_rozmbersti.txt | [Rožmberk prophets] |  | turn of the 14th and 15th centuries | biblical text | prose | National Library of the Czech Republic (Prague, Czechia), shelfmark XVII D 33, 126 f., turn of the 14th and 15th centuries | 20448 |
| oldczech_pseudo_bernard_rec_bernarda.txt | Speech of Bernard the doctor to the venerable and brave knight Rejmund on proper h | Pseudo-Bernard z Clairvaux: | 1447 | - | prose | Moravian Land Library (Brno, Czechia), shelfmark Mk 69, 174r–176v, 1447 | 1642 |
| oldczech_pulkava_kronika_kralu_ceskych.txt | Chronicle of the Bohemian kings, Litoměřice manuscript | Pulkava z Radenína, Přibík: | around 1466 | chronicle | prose | Library of the Diocese of Litoměřice (Litoměřice, Czechia), shelfmark B I F 54, f. 1r–124v, around 1466 | 21297 |
| oldczech_pulkava_neubersky_rukopis.txt | Chronicle of the Bohemian kings, Neuberg manuscript | Pulkava z Radenína, Přibík: | turn of the 15th and 16th centuries | chronicle | prose | Library of the National Museum (Prague, Czechia), shelfmark V B 24, 1r–123r, turn of the 15th and 16th centuries | 20569 |
| oldczech_rhazes_ranne_lekarstvi.txt | [Wound medicine] | Rhazes: | 2nd half of the 15th century | medicine | prose | Library of the National Museum in Prague (Prague, Czechia), shelfmark IV D 56, 1–193, 2nd half of the 15th century | 22029 |
| oldczech_rosslin_zprava_zenam_tehotnym.txt | Report and instruction for pregnant women and for cord-cutting midwives, not only useful, al | Rösslin, Eucharius – Klaudyán, Miku | 1519 | medicine | prose | Mladá Boleslav: Klaudyán, Mikuláš, 1519. National Library of the Czech Republic (Prague, Czechia), | 8720 |
| oldczech_rostlinar_strahovsky.txt | [Strahov herbal] |  | 1st half of the 15th century | herbal | prose | Royal Canonry of Premonstratensians at Strahov (Prague, Czechia), shelfmark DC III 3, 79−85, 1st half of the 15th century | 1873 |
| oldczech_snar_neznameho_frantiska.txt | [Dream book of an unknown Franciscan] |  | 1498–1503 | dream book | prose | National Library of the Czech Republic (Prague, Czechia), shelfmark XVII D 10, 239r–241v, 1498–1503 | 2866 |
| oldczech_snar_sedm_planet_strahov.txt | [Dream book of seven planets, Strahov print] |  | 1516 | dream book | prose | Prague: Mikuláš Konáč z Hodíškova, 1516. Strahov Library (Prague, Czechia), shelfmark DR IV 37 | 472 |
| oldczech_snar_vavrince_mikulov.txt | [Dream book of Vavřinec z Březové, Mikulov manuscript] | Vavřinec z Březové: | around 1450 | dream book | prose | Moravian Land Library (Brno, Czechia), shelfmark Mk 14, 1r–181r, around 1450 | 20782 |
| oldczech_snar_vavrince_stockholm.txt | [Dream book of Vavřinec z Březové, Stockholm manuscript] | Vavřinec z Březové: | 1471 | dream book | prose | Moravian Land Archive (Brno, Czechia), shelfmark G 10, no. 412, pp. 41–256, 1471 | 16689 |
| oldczech_soud_astarotuv.txt | [Astaroth's judgment against the human race] |  | 1443 | - | prose | Library of the National Museum in Prague (Prague, Czechia), shelfmark III E 43, 138r–150r, 1443 | 5105 |
| oldczech_spis_o_moci_a_o_pulsu.txt | [Treatise on urine and on the pulse] |  | 1444 | medicine | prose | Library of the National Museum (Prague, Czechia), shelfmark IV H 28, 1r–26r, 1444 | 5697 |
| oldczech_stare_letopisy_ceske_a.txt | [Old Czech annals, text a] |  | mid-15th century | chronicle | prose | Library of the National Museum (Prague, Czechia), shelfmark IV E 29, 243r–252v, mid-15th century | 6087 |
| oldczech_stare_letopisy_ceske_v.txt | [Old Czech annals, text V] |  | mid-15th century | chronicle | prose | Cistercian Monastery (Vyšší Brod, Czechia), shelfmark no. 101, 188r–198r, mid-15th century | 7073 |
| oldczech_stitny_reci_nedelni_a.txt | [Sunday and feast-day speeches, manuscript A] | Štítný ze Štítného, Tomáš: | turn of the 14th and 15th centuries | - | prose | National Library of the Czech Republic (Prague, Czechia), shelfmark XVII C 15, 1r–254v except 196v–199v | 25601 |
| oldczech_stitny_stitensky_sbornik.txt | [Štítné miscellany of the Clementinum] | Štítný ze Štítného, Tomáš: | 1376 | - | prose | National Library of the Czech Republic (Prague, Czechia), shelfmark XVII A 6, 159 ff., 1376 | 23711 |
| oldczech_tkadlecek.txt | [Tkadleček] |  | 2nd half of the 15th century | - | prose | Royal Canonry of Premonstratensians at Strahov (Prague, Czech Republic), shelfmark DG IV 68, 1r–11 | 19402 |
| oldczech_umuceni_stockholmske.txt | [Stockholm Passion] |  | around 1400 | - | prose | Moravian Land Archive (Brno, Czechia), shelfmark fonds G 10, inv. no. 507, 74r–96v, around 1400 | 5214 |
| oldczech_zdravotni_sestero_a.txt | Six health precepts |  | 1st quarter of the 15th century | medicine | prose | Moravian Land Archive (Brno, Czechia), shelfmark G 10, no. 276, 16r–17r, 1st quarter of the 15th century | 663 |
| oldczech_zdravotni_sestero_b.txt | Six health precepts |  | 1st half of the 15th century | medicine | prose | Chapter Library (Prague, Czechia), shelfmark G 21, 191rv, 1st half of the 15th century | 750 |
| oldczech_zenske_lekarstvi_sbirka_pojednani.txt | [Collection of treatises on women's and children's medicine] |  | 2nd half of the 15th century | medicine | prose | Moravian Land Library (Brno, Czechia), shelfmark A 112, 122 f., 2nd half of the 15th century | 25250 |
| oldczech_zivot_adama_a_evy.txt | [Life of Adam and Eve] |  | 1st half of the 15th century | - | prose | Library of the National Museum (Prague, Czechia), shelfmark IV E 29, 198r–206v, 1st half of the 15th century | 4716 |
| oldczech_zivot_josefuv.txt | [Life of Joseph] |  | 1470 | - | prose | Library of the National Museum (Prague, Czechia), shelfmark III H 29, 1r–58v, 1470 | 8530 |
| oldczech_zivot_krista_pana_a.txt | [Life of Christ the Lord, manuscript A] |  | 1360/1380 | - | prose | National Library of the Czech Republic (Prague, Czechia), shelfmark XVII A 9, 113 f., 1360/1380 | 18885 |
| oldczech_zivot_svateho_vaclava.txt | [Life of Saint Wenceslas] |  | 1379 | - | prose | Library of the National Museum (Prague, Czechia), shelfmark III D 45, 141v–145r, 1379 | 1703 |
| oldczech_zivoty_svatych_otcu.txt | [Lives of the holy fathers (hermits)] |  | 1410s | - | prose | National Library of the Czech Republic (Prague, Czechia), shelfmark XVII D 36, 1r–208v, 1410s | 19983 |
| oldczech_zlomek_lekarske_knihy_knm.txt | [fragment of a medical book, manuscript KNM 1 A c 82/2] |  | 1st half of the 15th century | medicine | prose | Library of the National Museum (Prague, Czechia), shelfmark 1 A c 82/2, 1r–1v, 1st half of the 15th century | 401 |
| oldczech_zlomek_lekarske_knihy_nk.txt | [fragment of a medical book, manuscript NK VII G 14] |  | 2nd half of the 15th century | medicine | prose | National Library of the Czech Republic (Prague, Czechia), shelfmark VII G 14, back endpaper, 2nd half of the 15th century | 490 |
| oldczech_zrcadlo_clovecieho_spaseni.txt | [Books called Mirror of human salvation, manuscript A2] |  | around 1410 | - | prose | Library of the National Museum (Prague, Czechia), shelfmark 1 A c 75/6, 1, around 1410 | 439 |

Subtotal Old Czech: 90 files, 1070473 words.

## 4. Middle English - `me_*.txt`

Source: Corpus of Middle English Prose and Verse (Univ. of Michigan) as mirrored in https://github.com/cltk/middle_english_text_cmepv (xml/ directory, TEI-like SGML converted to XML, retrieved from raw.githubusercontent.com; the original quod.lib.umich.edu returns 403). Texts are transcriptions of EETS/Camden-type editions in original spelling (þ ȝ etc. kept). Extraction keeps only main text `<DIV1>` blocks (introductions, notes, glossaries, contents, front/back matter dropped, footnotes dropped); one paragraph or verse line per line. Latin passages inside ME works remain. Dropped as contaminated by editorial matter: Stonor Letters, Early English Wills, Wyclif English Works (Matthew), Prose Life of Alexander, Fifteenth-century Commonplace Book.

| file | work | date | genre | P/V | edition | words |
|---|---|---|---|---|---|---|
| me_alphabet_of_tales.txt | An Alphabet of Tales | c. 1450 | exempla/tales | prose | EETS OS 126-127 (Banks) | 170217 |
| me_arderne_fistula.txt | John Arderne, Treatises of fistula in ano, haemorrhoids and clysters | orig. 1376, ME transl. early 15c (Sloane 6) | medical/surgical | prose | EETS OS 139 (1910, ed. D'Arcy Power); contains Latin passages and editor-bracketed initials | 38107 |
| me_babees_book_courtesy_poems.txt | Babees Book: courtesy poems (Stans puer ad mensam etc.) | 15c | courtesy/conduct | verse | EETS OS 32 (Furnivall) | 32933 |
| me_biblical_version_14c.txt | A fourteenth century English Biblical version | 14c | biblical/religious | prose | Paues 1902 | 85528 |
| me_book_of_quinte_essence.txt | Book of Quinte Essence (Hermes) | c. 1460-70 | alchemy/medicine | prose | EETS OS 16 (Furnivall); only main text kept | 9846 |
| me_caxton_blanchardyn_eglantine.txt | Caxton, Blanchardyn and Eglantine | c. 1489 | romance | prose | EETS ES 58 (Kellner); Caxton print spelling | 68049 |
| me_caxton_four_sons_of_aymon.txt | Caxton, Four Sons of Aymon | c. 1489 | romance | prose | EETS ES 44-45 (Richardson) | 197904 |
| me_chaucer_astrolabe.txt | Geoffrey Chaucer, Treatise on the Astrolabe | c. 1391 | astronomy/instrument manual | prose | EETS ES 16 (Skeat) | 15953 |
| me_chaucer_boece.txt | Geoffrey Chaucer, Boece | c. 1380s | philosophy (transl.) | prose | Morris/Skeat; contains Latin-derived vocabulary | 53611 |
| me_chaucer_canterbury_tales_ellesmere.txt | Chaucer, Canterbury Tales (Ellesmere MS) | c. 1400 | literary | verse (some prose tales) | Furnivall Six-Text (Chaucer Society) | 208304 |
| me_english_chronicle_1377_1461.txt | An English Chronicle of the reigns of Richard II - Henry VI | before 1471 | chronicle | prose | Davies, Camden Society 1856 | 37288 |
| me_fierabras_prose.txt | Caxton, Charles the Grete / Fierabras | 1485 | romance | prose | EETS ES 36-37 (Herrtage) | 76197 |
| me_fortescue_governance_of_england.txt | John Fortescue, Governance of England | c. 1471-76 | political/legal | prose | Plummer 1885 | 13290 |
| me_gesta_romanorum.txt | Gesta Romanorum (ME version) | c. 1440 | exempla/tales | prose | EETS ES 33 (Herrtage) | 185824 |
| me_knight_of_la_tour_landry.txt | Book of the Knight of La Tour Landry (ME transl.) | orig. 1371, ME c. 1450 | conduct/moral | prose | EETS OS 33 (Wright) | 75765 |
| me_lanfrank_science_of_cirurgie.txt | Lanfrank's Science of Cirurgie (two ME versions) | c. 1380, MSS 15c | medical/surgical | prose | EETS OS 102 (1894, ed. von Fleischhacker) | 154266 |
| me_lanterne_of_lizt.txt | Lanterne of Lizt (Lollard treatise) | c. 1410 | religious/Lollard | prose | EETS OS 151 (Swinburn) | 46907 |
| me_lollard_apology.txt | An Apology for Lollard Doctrines | c. 1400 | religious/Lollard | prose | Todd, Camden Society 1842 | 47368 |
| me_love_mirror_of_the_blessed_life.txt | Nicholas Love, Mirror of the Blessed Life of Jesu Christ | c. 1410 | devotional | prose | Powell 1908; Caxton-style long-s | 107975 |
| me_lydgate_pilgrimage_of_life_of_man.txt | John Lydgate, Pilgrimage of the Life of Man | 1426 | allegory | verse | EETS ES 77/83/92; MS lacunae in [ ] | 152398 |
| me_malory_morte_darthur.txt | Thomas Malory, Morte Darthur (Caxton print) | 1469-70 (print 1485) | romance | prose | Caxton text | 367058 |
| me_mandeville_travels_egerton.txt | Mandeville's Travels, Egerton version | c. 1400 | travel | prose | Warner ed. (1889), northern dialect | 78100 |
| me_melusine.txt | Melusine (ME prose transl. of Jean d'Arras) | c. 1500 | romance | prose | EETS ES 68 (Donald) | 127069 |
| me_metham_works.txt | John Metham, Works (Amoryus and Cleopes; Physiognomy etc.) | 1448-49 | romance + physiognomy | verse + prose | EETS OS 132 (Craig) | 43688 |
| me_pecock_book_of_faith.txt | Reginald Pecock, Book of Faith | c. 1456 | theology | prose | Morison 1909 | 44575 |
| me_pecock_repressor.txt | Reginald Pecock, Repressor of Over Much Blaming of the Clergy | 1449 | theology/polemic | prose | Babington 1860 | 172203 |
| me_rolle_english_prose.txt | Richard Rolle, English prose treatises | c. 1340s, MSS 15c | devotional/mystic | prose | Horstmann 1895 | 103373 |
| me_secreta_secretorum.txt | Secreta Secretorum, three ME prose versions | 15c | regimen/advice incl. health, physiognomy | prose | EETS ES 74 (Steele, 1898) | 95632 |
| me_the_brut.txt | The Brut, or Chronicles of England | 15c | chronicle | prose | EETS OS 131/136 (Brie) | 213501 |
| me_three_kings_of_cologne.txt | John of Hildesheim, Three Kings of Cologne (ME transl.) | c. 1400 | religious legend | prose | EETS OS 85 (Horstmann); first MS version only, variant MSS dropped | 47715 |
| me_three_kings_sons.txt | The Three Kings' Sons | c. 1500 | romance | prose | EETS ES 67 (Furnivall) | 106417 |
| me_two_cookery_books.txt | Two fifteenth-century cookery books (Harl. 279, Harl. 4016) | c. 1430 / c. 1450 | recipes (cookery) | prose | EETS OS 91 (Austin, 1888); editorial preface and TOC stripped by line offset, later editorial extracts/notes may remain | 46920 |
| me_wyclif_select_english_works.txt | John Wyclif, Select English Works (sermons/tracts) | c. 1380s | sermons/theology | prose | Arnold 1869-71 | 155373 |

Subtotal Middle English: 33 files, 3379354 words.

## 5. Middle / Old French - `frm_*.txt`

Source: Project Gutenberg (Gallica-based proofread editions; catalog https://www.gutenberg.org/cache/epub/feeds/pg_catalog.csv, texts https://www.gutenberg.org/cache/epub/<id>/pg<id>.txt). 19th-century critical/diplomatic editions of 14th-15th c. texts; spelling of the manuscripts retained (PG transcription note: 'L'orthographe d'origine a été conservée'), but editors added modern apostrophes, accents and punctuation. Front matter, introductions, editorial footnotes/notes/glossary/index removed by line-offset; footnote markers `[n]` removed; paragraphs joined into one line, verse kept per line. No French medical/herbal text obtained (see 'tried').

| file | work | date | genre | P/V | source/edition | words |
|---|---|---|---|---|---|---|
| frm_cent_nouvelles_nouvelles_1.txt | Les Cent Nouvelles Nouvelles, nouvelles 1-50 | c. 1462 | tales | prose | Wright 1858 via PG 40763; editorial notes/glossary at end cut | 76151 |
| frm_cent_nouvelles_nouvelles_2.txt | Les Cent Nouvelles Nouvelles, nouvelles 51-100 | c. 1462 | tales | prose | Wright 1858 via PG 40768 | 59590 |
| frm_journal_dun_bourgeois_de_paris.txt | Journal d'un bourgeois de Paris 1405-1449 | 1405-1449 | chronicle/diary | prose | Tuetey 1881 via PG 54182; indented editor footnotes dropped; some [editor] insertions and paragraph numbers removed | 97506 |
| frm_menagier_de_paris.txt | Le Menagier de Paris (incl. Jean Bruyant, Chemin de povreté et de richesse; falconry, cookery, gardening, household) | 1393 | household/practical/recipes | prose + some verse | Pichon ed. 1846 (Bibliophiles françois) via PG 44070; original spelling kept per PG note, modern apostrophes/accents; vol. I+II body, editorial notice/notes/tables removed | 142364 |
| frm_quinze_joyes_de_mariage.txt | Les Quinze Joyes de mariage | c. 1400-1430 | satire/moral | prose | Jannet 1857 after Rouen MS via PG 65273; footnote numbers removed, notes/variants at end cut | 36487 |

Subtotal Middle French: 5 files, 412098 words.

| ofr_villehardouin_conqueste_constantinople.txt | Geoffroi de Villehardouin, De la conqueste de Constantinople | c. 1207-1213 | chronicle | prose | Petitot 1819 (Collection complète des mémoires, 1re série, t. 1) via fr.wikisource, original text only (translation pages left out); year marks and headings removed | 46017 |
| ofr_clari_estoires_constantinoble.txt | Robert de Clari, Li estoires de chiaus qui conquisent Coustantinoble | c. 1216 | chronicle | prose | Riant 1868 via fr.wikisource; footnote numbers removed; Picard dialect | 34380 |
| ofr_chretien_lancelot_charrete.txt | Chrétien de Troyes, Li romans de la charrete (Lancelot) | c. 1177-1181 | romance | verse (~7100 lines) | Jonckbloet / Foulet-Uitti mixed edition via fr.wikisource (ms. Cangé 73); verse numbers and folio marks removed | 42583 |

Subtotal Old French (ofr, added 12 Oct 2026 for the wheel breakers, RemoteFox: compare with Old French): 3 files, 122980 words.

## 6. Middle Dutch (+1 Middle Low German) - `mdu_*.txt`, `mnd_*.txt`

Source: DBNL (https://www.dbnl.org, Digitale Bibliotheek voor de Nederlandse Letteren), epub / PDF downloads of the 'Middeleeuwen' collection (https://www.dbnl.org/titels/index.php?c=15). Most are early prints (incunabula 1477-1531) transcribed in original spelling; epub editorial colophon page skipped; italic expansions of abbreviations kept as plain text. The four verse texts come from the INL CD-ROM Middelnederlands via PDF (`pdftotext`; page headers, verse numbers removed). DBNL: personal/scholarly use; check https://www.dbnl.org/overdbnl/copyright.php before redistribution.

| file | work | date | genre | P/V | notes | words |
|---|---|---|---|---|---|---|
| mdu_alexander_historie_1477.txt | Historie ... des grootsten coninc Alexanders | print 1477 | romance/history | prose | DBNL epub | 22254 |
| mdu_arent_bosman_mirakel_1433.txt | Van Arent Bosman: een mirakel (1433) | print c. 1487 | religious/miracle | prose | DBNL epub | 13317 |
| mdu_ars_moriendi_1488.txt | Ars moriendi (Dutch) | print 1488 | religious/death-preparation | prose | Middle Dutch (Holland), DBNL epub of incunable | 71992 |
| mdu_bartholomaeus_proprieteyten_der_dinghen_1485.txt | Bartholomaeus Anglicus, Van den proprieteyten der dinghen (encyclopedia incl. plants, animals, stones, medicine) | print 1485 (Haarlem) | encyclopedia/natural history/medicine | prose | DBNL epub (Versélewel de Witt Hamer ed.); line-end hyphenation and embedded folio numbers removed by regex | 495256 |
| mdu_chiromantie.txt | Cyromanchie van den Pape van den Hamme (chiromancy) | 14c | divination | verse | ed. N. de Pauw via DBNL PDF | 3121 |
| mdu_chronijcke_van_vlaenderen_1531.txt | Dits die Excellente Chronijcke van Vlaenderen | print 1531 | chronicle | prose | DBNL epub; editorial bracketed chapter headings ([...]) in text | 408247 |
| mdu_collectief_lunarium_2.txt | Collectief lunarium, part 2 (lunar prognostication) | 14c | astrology/lunary | verse | ed. N. de Pauw via DBNL PDF | 2462 |
| mdu_collectief_lunarium_3.txt | Collectief lunarium, part 3 | 14c | astrology/lunary | verse | ed. N. de Pauw via DBNL PDF | 2559 |
| mdu_historien_van_troyen_1479.txt | Guido de Columna, Historien van Troyen (Dutch) | print 1479 | history/romance | prose | DBNL epub | 134369 |
| mdu_ix_quaesten_1528.txt | Der IX quaesten (Q&A on biblical kings) | print 1528 | religious | prose | DBNL epub | 12879 |
| mdu_mannen_ende_vrouwen_heimelijcheit.txt | Der mannen ende vrouwen heimelijcheit (sexology/obstetrics) | 14c | medical (women/men secrets) | verse | ed. N. de Pauw, INL CD-ROM Middelnederlands 1998, via DBNL PDF; verse line numbers removed | 12559 |
| mdu_parijs_ende_vienna_1487.txt | Historie vanden vromen ridder Parijs ende Vienna | print 1487 | romance | prose | DBNL epub | 26213 |
| mdu_voghelen_vanghen_1509.txt | Dit boecxken leert hoemen mach voghelen vanghen (fowling/fishing recipes) | print 1509 | practical/recipes | prose | DBNL epub, short | 2590 |
| mnd_historia_seven_wise_masters.txt | Historia van den souen wysen meisteren (Seven Sages) | print c. 1478 | tales | prose | MIDDLE LOW GERMAN (Lübeck print), not Dutch; DBNL epub | 44757 |

Subtotal Middle Dutch/LG: 14 files, 1252575 words.

## 7. Middle Polish - `polish_*.txt`

| file | work | date | genre | P/V | source | words |
|---|---|---|---|---|---|---|
| polish_biblia_krolowej_zofii.txt | Biblia królowej Zofii (Szaroszpatak Bible, OT + Tobit/Judith etc.) | 1455 (transl. c. 1390s?) | biblical | prose | OCR (Google Books scan via archive.org `bibliakrolowejz00magoog`) of A. Małecki's 1871 edition; **OCR errors, some scattered editorial footnote fragments and stray footnote marks remain; sentences split heuristically at capitals**; text range from Genesis to before the glossary | 144264 |
| polish_kazania_swietokrzyskie.txt | Kazania świętokrzyskie (5 sermons) | c. 1400 | sermons | prose | pl.wikisource.org transliteration (Nehring-type edition); editorial [ ] restorations kept | 1867 |

Subtotal Polish: 2 files, 146131 words.

## 8. Hungarian - not delivered

Only OCR of Nyelvemléktár (Bécsi/Müncheni/Érdy codices, archive.org `nyelvemlktrrgima01unse` etc.) was reachable. OCR is unusable for character statistics (long-s read as f, h/b, ii/u confusions, running heads, line numbers) so nothing was written.

## Totals

| language | files | words |
|---|---|---|
| ENHG (ReF) | 98 | 1579489 |
| MHG (ReM) | 47 | 579163 |
| Old Czech | 90 | 1070473 |
| Middle English | 33 | 3379354 |
| Middle French | 5 | 412098 |
| Old French | 3 | 122980 |
| Middle Dutch | 14 | 1252575 |
| Middle Polish | 2 | 146131 |

## Tried / could not get

- Corpus of Middle English Prose and Verse at quod.lib.umich.edu/c/cme: HTTP 403 for scripted access; used the cltk GitHub mirror instead (127 texts; no ME herbals/lapidaries other than Arderne, Lanfrank, Quinte Essence, Secreta Secretorum, cookbooks).
- Middle English medical corpora not in the mirror (Middle English Medical Texts, Wellcome herbals): not found.
- Staročeská textová banka (vokabular.ujc.cas.cz/banka.aspx): search UI only; the Edice module (422 editions) was used instead. Bible, Postila and long chronicles are truncated at 70 folios. Not fetched: legal texts (Maiestas Carolina, Práva konšelská), Latin-Czech glossaries, most Bible manuscripts beyond the two gospel groups sampled, editions after 1520; Dalimil (already in project). Further editions of interest not downloaded (time): Snář Vavřince variants, Koňské lékařství variants, further Zdravotní šestero copies, Bible mikulovská/litoměřická/padeřovská/pražská/Bočkova gospels.
- cs.wikisource.org: reachable but not used (Hus/Štítný there are modernized 19th-c. editions).
- BFM (Base de français médiéval, txm.ish-lyon.cnrs.fr, bfm-corpus.org): unreachable. OpenMedFr/texts, GalloCa/medieval-fr-stylometry (verse/prose, 12th-13th c., Chrétien de Troyes et al.): reachable but older than 1250 -> not delivered. Froissart Chroniques (PG tomes 1-13, Luce ed.), Grandes chroniques de France (PG, P. Paris ed.), Roman de la Rose (PG, Michel ed.), Villon, Charles d'Orléans (PG): downloaded and inspected, not delivered (heavy interleaved editorial apparatus / verse; can be added on request).
- French medical/herbal (Livre des simples médecines, Aldebrandin de Sienne, Grant Herbier): archive.org OCR only, with heavy apparatus; not delivered.
- Hungarian: only poor OCR available (see section 8); Wikisource hu has no codices; tmk.nytud.hu corpus is private letters 1772- and search-only.
- Polish: pl.wikisource medieval texts are mostly index/transclusion stubs (Biblia Zofii chapters ~150 words each, Kazania gnieźnieńskie empty); KorBa covers 1601-1772 only; Psałterz floriański / Rozmyślanie przemyskie not found in usable form.
- Middle Dutch: DBNL titles without downloadable text (Der vrouwen heimelijcheid, Expositio in Antidotarium Nicolai, Een notabel boecxken van cokeryen) have only the bibliographic page; Leken spieghel (De Vries 1844) and De levens van Jezus have long editorial apparatus and were skipped.
- Bibliotheca Augustana hs-augsburg.de/~harsch path 404; not needed after ReF/ReM.
