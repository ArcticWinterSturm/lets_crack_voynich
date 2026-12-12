"""
Write docs/distributed/korpusy/jazyky_skupiny.md: every language group of data/period with its size, script and source manifest.

Run from data/: PYTHONPATH=../scripts uv run --project .. python ../scripts/tools/corpus_table.py
"""

from __future__ import annotations

import re
import unicodedata
from pathlib import Path
from collections import Counter
from collections import defaultdict

SCAN_MINIMUM = 12_000
OUTPUT = Path("../docs/distributed/korpusy/jazyky_skupiny.md")
NAMES = {
    "albanian": ("Albanian", "Buzuku 1555, Bogdani 1685 — the oldest available, outside the period; TITUS licence: private analysis only"),
    "aljamiado": ("Aljamiado (Spanish written in Arabic script, here transcribed in Latin letters)", ""),
    "arabic": ("Arabic", "medicine, herbals, travel writing; OpenITI"),
    "aragonese": ("Aragonese", ""),
    "armenian": ("Armenian", "Heratsi 1184 (medicine) + older classics"),
    "basque": ("Basque", "Etxepare 1545, Leizarraga 1571, Axular 1643 — outside the period"),
    "berber": ("Berber (Kabyle, Tashelhit, Tuareg)", "MODERN SUBSTITUTE: translations of the Bible, 20th–21st c."),
    "castilian": ("Castilian", "largely medicine and herbals"),
    "catalan": ("Catalan", ""),
    "coptic": ("Coptic (Bohairic)", "New Testament; the old translation used in the period"),
    "croatian": ("Croatian (Chakavian, Dalmatia)", "1288–1556"),
    "cuman": ("Cuman (Codex Cumanicus)", "only 4 thousand words — below the scan threshold"),
    "enhg": ("Early New High German", ""),
    "francoitalian": ("Franco-Italian", "verse, OCR"),
    "friulian": ("Friulian", ""),
    "frm": ("Middle French", ""),
    "ofr": ("Old French", ""),
    "geez": ("Ge'ez (Ethiopic)", "Genesis, Exodus, Psalms"),
    "georgian": ("Georgian", "Rustaveli c. 1200, verse"),
    "greek": ("Greek (Byzantine, Dioscorides)", ""),
    "greekvern": ("Vernacular medieval Greek", "12th–15th c."),
    "hebrew": ("Hebrew", ""),
    "hungarian": ("Old Hungarian", "c. 1440–1508, original spelling"),
    "italian": ("Italian (Tuscan)", ""),
    "italianmed": ("Italian medical and herbal texts", ""),
    "judeoarabic": ("Judeo-Arabic (in Hebrew script)", ""),
    "judeocastilian": ("Judeo-Castilian", ""),
    "latin": ("Latin", "largely medicine and astrology"),
    "leonese": ("Leonese", ""),
    "ligurianapoc": ("Ligurian (Genoese texts with the final vowels dropped)", ""),
    "lombard": ("Lombard", ""),
    "lombardapoc": ("Old Lombard with the final vowels dropped", ""),
    "maltese": ("Maltese", "MODERN SUBSTITUTE: sentences in alphabetical order, not a continuous text"),
    "mdu": ("Middle Dutch", ""),
    "me": ("Middle English", ""),
    "mhg": ("Middle High German", ""),
    "mnd": ("Middle Low German", "one work"),
    "navarro": ("Navarrese", ""),
    "northitalian": ("North Italian texts (Genoese, Piedmontese, Paduan)", ""),
    "occitan": ("Occitan", "including herbals and recipe books"),
    "ocs": ("Old Church Slavonic", "11th c."),
    "oldczech": ("Old Czech", "Vokabulář webový, ÚJČ — PERSONAL USE ONLY, DO NOT DISTRIBUTE"),
    "persian": ("Persian", ""),
    "piedmontese": ("Piedmontese", ""),
    "polish": ("Polish", "OCR"),
    "portuguese": ("Portuguese", "partly modernized"),
    "romansh": ("Romansh", "16th c., OCR"),
    "sardinian": ("Sardinian", ""),
    "sicilian": ("Sicilian", "13th–15th c., OCR"),
    "syriac": ("Syriac", "Peshitta, without punctuation"),
    "turkish": ("Old Anatolian Turkish", "Latin transcription; Dede Korkut in two manuscripts = not independent samples"),
    "venetian": ("Venetian", ""),
    "chinese": ("Classical Chinese", "pinyin, 1 syllable = 1 word, tone as a Greek letter at the end; including herbal and medicine"),
    "vietnamese": ("Vietnamese", "Telex, tone as the last letter of the syllable; verse c. 1815–1850 + modern prose"),
    "sanskrit": ("Sanskrit (with sandhi)", "medicine (Vagbhata, Caraka) and the Pancatantra; transcription in letters only"),
    "welsh": ("Middle Welsh", "including the medical Meddygon Myddfai; mutations marked only partly, the modernized edition is more reliable; licence: private use only"),
    "irish": ("Irish (Middle and Early Modern)", "herbal 1415, Rosa Anglica, Táin in two versions (not independent); the conjunction ocus written & is missing"),
    "tibetan": ("Classical Tibetan", "Wylie by syllables; translations from Sanskrit, medical volumes"),
    "manchu": ("Manchu", "three short romanizations glued together, translations"),
    "mongolian": ("Middle Mongolian (Secret History)", "13th c.; suffixes after a hyphen are read as separate words"),
    "nahuatl": ("Nahuatl", "Cantares 16th–17th c. + MODERN SUBSTITUTE (Bible)"),
    "korean": ("Korean", "MODERN SUBSTITUTE, mechanical romanization"),
    "tamil": ("Tamil", "premodern verse; word division metrical, the weakest group"),
    "pali": ("Pali", "premodern prose"),
    "malay": ("Classical Malay", "OCR, clitics separated by a hyphen"),
    "swahili": ("Swahili", "MODERN SUBSTITUTE (Bible)"),
    "quechua": ("Quechua", "MODERN SUBSTITUTE (Bible)"),
    "zulu": ("Zulu", "MODERN SUBSTITUTE (Bible)"),
    "xhosa": ("Xhosa", "MODERN SUBSTITUTE (Bible)"),
    "tagalog": ("Tagalog", "MODERN SUBSTITUTE (Bible)"),
    "romani": ("Romani", "MODERN SUBSTITUTE (Bible)"),
    "yoruba": ("Yoruba", "MODERN SUBSTITUTE (Bible); tones as letters"),
    "hausa": ("Hausa", "MODERN SUBSTITUTE (Bible)"),
    "amharic": ("Amharic", "MODERN SUBSTITUTE (Bible)"),
    "telugu": ("Telugu", "MODERN SUBSTITUTE; random spaces inside words"),
    "kannada": ("Kannada", "MODERN SUBSTITUTE; random spaces inside words"),
    "cornish": ("Cornish", "c. 1400; only 10 thousand words — below the scan threshold"),
    "breton": ("Breton", "MODERN SUBSTITUTE (1906)"),
    "gaelic": ("Scottish Gaelic", "MODERN SUBSTITUTE, short"),
    "manx": ("Manx", "Bible 18th c."),
    "hawaiian": ("Hawaiian", "Bible 19th c.; vowel lengths not marked"),
    "maori": ("Maori", "Bible 19th c.; vowel lengths not marked"),
    "lithuanian": ("Lithuanian", "MODERN SUBSTITUTE (Bible)"),
    "finnish": ("Finnish", "MODERN SUBSTITUTE (Bible)"),
    "estonian": ("Estonian", "MODERN SUBSTITUTE (Bible)"),
    "oldnorse": ("Old Norse (Njál's saga)", "c. 1280 in modern Icelandic spelling"),
    "gothic": ("Gothic (Wulfila)", "4th c."),
    "oldenglish": ("Old English", "9th–11th c."),
}
SCRIPTS = (("ARABIC", "Arabic"), ("HEBREW", "Hebrew"), ("GREEK", "Greek"), ("CYRILLIC", "Cyrillic"), ("ARMENIAN", "Armenian"), ("GEORGIAN", "Georgian"), ("ETHIOPIC", "Ethiopic"), ("COPTIC", "Coptic"), ("SYRIAC", "Syriac"), ("LATIN", "Latin"))


def main() -> None:
    folder = Path("period")
    manifests = {path.name: path.read_text() for path in sorted(folder.glob("MANIFEST*.md"))}
    groups = defaultdict(list)
    for path in sorted(folder.glob("*.txt")):
        groups[path.name.split("_", 1)[0]].append(path)

    rows = []
    for group, paths in groups.items():
        words = [len(re.findall(r"\w+", path.read_text(encoding="utf-8"))) for path in paths]
        sources = sorted(name for name, text in manifests.items() if any(path.name in text for path in paths))
        name, note = NAMES.get(group, (group, ""))
        rows.append((sum(words), group, name, len(paths), sum(1 for w in words if w >= SCAN_MINIMUM), script_of(paths[0]), ", ".join(s.removeprefix("MANIFEST_").removesuffix(".md") for s in sources), note))
    rows.sort(reverse=True)

    lines = [
        "# LANGUAGES — comparison texts",
        "",
        "Generated by the script `scripts/tools/corpus_table.py` from the folder `data/period/` (from `data/`: `PYTHONPATH=../scripts uv run --project .. python ../scripts/tools/corpus_table.py`). Do not edit by hand.",
        "",
        f"{len(rows)} language groups in total, {sum(r[3] for r in rows)} texts, {sum(r[0] for r in rows) / 1e6:.1f} million words. Group = everything before the first underscore in the file name.",
        "",
        f"- **Scans of individual texts** (`lm_scan.py`, `burst_scan.py`) take every text with at least {SCAN_MINIMUM:,} words; the column \"in scans\".",
        "- **Samples by group** (`period_battery.load_period_samples`: `ending_typology.py`, `parts_hmm.py`, `bruteforce.py`) take 30,000 words per group, the same share of each work, in pieces of 2,000 words.",
        "- The sources, editions and cleanliness of individual texts are in the manifests `data/period/MANIFEST_<name>.md` (the column \"manifest\").",
        "- Older individual texts outside this set (the first evening): `data/italian_boccaccio.txt`, `latin_caesar.txt`, `spanish_lucanor.txt`, `czech_dalimil.txt`, `czech_babicka.txt`, `german_ackermann.html.txt`, `hungarian.txt`, `finnish.txt`, `basque_gero.txt`, `occitan.txt`, `catalan.txt`, `hebrew.txt`, `arabic.txt`; human gibberish `data/gibberish/`.",
        "",
        "| group | language | texts | words | in scans | script | manifest | note |",
        "|---|---|---|---|---|---|---|---|",
    ]
    for words, group, name, files, scanned, script, sources, note in rows:
        lines.append(f"| `{group}` | {name} | {files} | {words:,} | {scanned} | {script} | {sources} | {note} |")
    lines += [
        "",
        "## What to watch out for",
        "",
        "- Modern substitutes (Maltese, Berber) and texts outside the period (Albanian, Basque) serve only to widen the typology, not as a candidate of the period.",
        "- Bible translations (Berber, Coptic, Syriac, Ge'ez, part of Hungarian, Old Church Slavonic and Basque) share their content → they are not independent in content.",
        "- A group sample glued from several works varies more than a single text (another spelling, another topic every 2,000 words) — for measures of evenness use single texts.",
        "- Missing: Neapolitan, Andalusian colloquial Arabic, Sahidic Coptic, Old Georgian prose, Japanese (no segmented text found), Chagatai, Greenlandic.",
        "- The exotic groups (`MANIFEST_exotic.md`) are here for the typology, not for historical probability; transcriptions in letters only (tones, lengths and dots under a letter as added letters) are described in the manifest.",
    ]
    OUTPUT.write_text("\n".join(lines) + "\n")
    print(f"{len(rows)} groups written to {OUTPUT}")


def script_of(path: Path) -> str:
    letters = [c for c in path.read_text(encoding="utf-8")[:20_000] if c.isalpha()]
    counts = Counter(next((label for key, label in SCRIPTS if key in unicodedata.name(c, "")), "other") for c in letters)
    return counts.most_common(1)[0][0]


if __name__ == "__main__":
    main()
