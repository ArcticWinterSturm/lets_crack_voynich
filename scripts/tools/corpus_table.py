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
    "albanian": ("albánština", "Buzuku 1555, Bogdani 1685 — nejstarší dostupné, mimo období; licence TITUS: jen soukromá analýza"),
    "aljamiado": ("aljamiado (španělština psaná arabským písmem, zde přepis latinkou)", ""),
    "arabic": ("arabština", "lékařství, herbáře, cestopisy; OpenITI"),
    "aragonese": ("aragonština", ""),
    "armenian": ("arménština", "Heratsi 1184 (lékařství) + starší klasika"),
    "basque": ("baskičtina", "Etxepare 1545, Leizarraga 1571, Axular 1643 — mimo období"),
    "berber": ("berberština (kabylština, tašelhit, tuaregština)", "MODERNÍ NÁHRADA: překlady Bible 20.–21. st."),
    "castilian": ("kastilština", "z velké části lékařství a herbáře"),
    "catalan": ("katalánština", ""),
    "coptic": ("koptština (bohairská)", "Nový zákon; starý překlad užívaný v období"),
    "croatian": ("chorvatština (čakavština, Dalmácie)", "1288–1556"),
    "cuman": ("kumánština (Codex Cumanicus)", "jen 4 tisíce slov — pod hranicí skenů"),
    "enhg": ("raně nová horní němčina", ""),
    "francoitalian": ("franko-italština", "verš, OCR"),
    "friulian": ("furlanština", ""),
    "frm": ("střední francouzština", ""),
    "ofr": ("stará francouzština", ""),
    "geez": ("ge'ez (etiopština)", "Genesis, Exodus, Žalmy"),
    "georgian": ("gruzínština", "Rustaveli c. 1200, verš"),
    "greek": ("řečtina (byzantská, Dioskoridés)", ""),
    "greekvern": ("lidová středověká řečtina", "12.–15. st."),
    "hebrew": ("hebrejština", ""),
    "hungarian": ("stará maďarština", "c. 1440–1508, původní pravopis"),
    "italian": ("italština (toskánština)", ""),
    "italianmed": ("italské lékařské a herbářové texty", ""),
    "judeoarabic": ("židovská arabština (hebrejským písmem)", ""),
    "judeocastilian": ("židovská kastilština", ""),
    "latin": ("latina", "z velké části lékařství a astrologie"),
    "leonese": ("leonština", ""),
    "ligurianapoc": ("ligurština (janovské texty s odpadlými koncovými samohláskami)", ""),
    "lombard": ("lombardština", ""),
    "lombardapoc": ("starolombardština s odpadlými koncovými samohláskami", ""),
    "maltese": ("maltština", "MODERNÍ NÁHRADA: abecedně seřazené věty, ne souvislý text"),
    "mdu": ("střední nizozemština", ""),
    "me": ("střední angličtina", ""),
    "mhg": ("střední horní němčina", ""),
    "mnd": ("střední dolní němčina", "jedno dílo"),
    "navarro": ("navarrština", ""),
    "northitalian": ("severoitalské texty (janovština, piemontština, padovština)", ""),
    "occitan": ("okcitánština", "včetně herbářů a receptářů"),
    "ocs": ("staroslověnština", "11. st."),
    "oldczech": ("stará čeština", "Vokabulář webový ÚJČ — JEN OSOBNÍ UŽITÍ, NEŠÍŘIT"),
    "persian": ("perština", ""),
    "piedmontese": ("piemontština", ""),
    "polish": ("polština", "OCR"),
    "portuguese": ("portugalština", "část modernizovaná"),
    "romansh": ("rétorománština", "16. st., OCR"),
    "sardinian": ("sardinština", ""),
    "sicilian": ("sicilština", "13.–15. st., OCR"),
    "syriac": ("syrština", "Pešitta, bez interpunkce"),
    "turkish": ("stará anatolská turečtina", "přepis latinkou; Dede Korkut ve dvou rukopisech = ne nezávislé vzorky"),
    "venetian": ("benátština", ""),
    "chinese": ("klasická čínština", "pinyin, 1 slabika = 1 slovo, tón jako řecké písmeno na konci; včetně herbáře a lékařství"),
    "vietnamese": ("vietnamština", "Telex, tón jako poslední písmeno slabiky; verš c. 1815–1850 + moderní próza"),
    "sanskrit": ("sanskrt (se sandhi)", "lékařství (Vágbhata, Čaraka) a Paňčatantra; přepis jen písmeny"),
    "welsh": ("střední velština", "včetně lékařského Meddygon Myddfai; mutace značené jen zčásti, spolehlivější je modernizovaná edice; licence: jen soukromě"),
    "irish": ("irština (střední a raně nová)", "herbář 1415, Rosa Anglica, Táin ve dvou verzích (ne nezávislé); spojka ocus psaná & chybí"),
    "tibetan": ("klasická tibetština", "Wylie po slabikách; překlady ze sanskrtu, lékařské svazky"),
    "manchu": ("mandžuština", "tři krátké romanizace slepené, překlady"),
    "mongolian": ("střední mongolština (Tajná kronika)", "13. st.; přípony za pomlčkou se čtou jako samostatná slova"),
    "nahuatl": ("nahuatl", "Cantares 16.–17. st. + MODERNÍ NÁHRADA (bible)"),
    "korean": ("korejština", "MODERNÍ NÁHRADA, mechanická romanizace"),
    "tamil": ("tamilština", "premoderní verš; dělení slov metrické, nejslabší skupina"),
    "pali": ("páli", "premoderní próza"),
    "malay": ("klasická malajština", "OCR, klitiky s pomlčkou oddělené"),
    "swahili": ("svahilština", "MODERNÍ NÁHRADA (bible)"),
    "quechua": ("kečuánština", "MODERNÍ NÁHRADA (bible)"),
    "zulu": ("zulština", "MODERNÍ NÁHRADA (bible)"),
    "xhosa": ("xhoština", "MODERNÍ NÁHRADA (bible)"),
    "tagalog": ("tagalog", "MODERNÍ NÁHRADA (bible)"),
    "romani": ("romština", "MODERNÍ NÁHRADA (bible)"),
    "yoruba": ("jorubština", "MODERNÍ NÁHRADA (bible); tóny jako písmena"),
    "hausa": ("hauština", "MODERNÍ NÁHRADA (bible)"),
    "amharic": ("amharština", "MODERNÍ NÁHRADA (bible)"),
    "telugu": ("telugština", "MODERNÍ NÁHRADA; náhodné mezery uvnitř slov"),
    "kannada": ("kannadština", "MODERNÍ NÁHRADA; náhodné mezery uvnitř slov"),
    "cornish": ("kornština", "c. 1400; jen 10 tisíc slov — pod hranicí skenů"),
    "breton": ("bretonština", "MODERNÍ NÁHRADA (1906)"),
    "gaelic": ("skotská gaelština", "MODERNÍ NÁHRADA, krátké"),
    "manx": ("manština", "bible 18. st."),
    "hawaiian": ("havajština", "bible 19. st.; délky samohlásek neznačeny"),
    "maori": ("maorština", "bible 19. st.; délky samohlásek neznačeny"),
    "lithuanian": ("litevština", "MODERNÍ NÁHRADA (bible)"),
    "finnish": ("finština", "MODERNÍ NÁHRADA (bible)"),
    "estonian": ("estonština", "MODERNÍ NÁHRADA (bible)"),
    "oldnorse": ("stará severština (Njálova sága)", "c. 1280 v moderním islandském pravopise"),
    "gothic": ("gótština (Wulfila)", "4. st."),
    "oldenglish": ("stará angličtina", "9.–11. st."),
}
SCRIPTS = (("ARABIC", "arabské"), ("HEBREW", "hebrejské"), ("GREEK", "řecké"), ("CYRILLIC", "cyrilice"), ("ARMENIAN", "arménské"), ("GEORGIAN", "gruzínské"), ("ETHIOPIC", "etiopské"), ("COPTIC", "koptské"), ("SYRIAC", "syrské"), ("LATIN", "latinka"))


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
        "# JAZYKY — srovnávací texty",
        "",
        "Generováno skriptem `scripts/tools/corpus_table.py` ze složky `data/period/` (z `data/`: `PYTHONPATH=../scripts uv run --project .. python ../scripts/tools/corpus_table.py`). Ručně needitovat.",
        "",
        f"Celkem {len(rows)} jazykových skupin, {sum(r[3] for r in rows)} textů, {sum(r[0] for r in rows) / 1e6:.1f} milionu slov. Skupina = všechno před prvním podtržítkem v názvu souboru.",
        "",
        f"- **Skeny po jednotlivých textech** (`lm_scan.py`, `burst_scan.py`) berou každý text s aspoň {SCAN_MINIMUM} slovy; sloupec „do skenů“.",
        "- **Vzorky po skupinách** (`period_battery.load_period_samples`: `ending_typology.py`, `parts_hmm.py`, `bruteforce.py`) berou 30 000 slov na skupinu, stejný díl z každého díla, v kusech po 2 000 slovech.",
        "- Zdroje, edice a čistota jednotlivých textů jsou v manifestech `data/period/MANIFEST_<název>.md` (sloupec „manifest“).",
        "- Starší jednotlivé texty mimo tuhle sadu (první večer): `data/italian_boccaccio.txt`, `latin_caesar.txt`, `spanish_lucanor.txt`, `czech_dalimil.txt`, `czech_babicka.txt`, `german_ackermann.html.txt`, `hungarian.txt`, `finnish.txt`, `basque_gero.txt`, `occitan.txt`, `catalan.txt`, `hebrew.txt`, `arabic.txt`; lidský gibberish `data/gibberish/`.",
        "",
        "| skupina | jazyk | textů | slov | do skenů | písmo | manifest | poznámka |",
        "|---|---|---|---|---|---|---|---|",
    ]
    for words, group, name, files, scanned, script, sources, note in rows:
        lines.append(f"| `{group}` | {name} | {files} | {f'{words:,}'.replace(',', ' ')} | {scanned} | {script} | {sources} | {note} |")
    lines += [
        "",
        "## Na co si dát pozor",
        "",
        "- Moderní náhrady (maltština, berberština) a texty mimo období (albánština, baskičtina) slouží jen k rozšíření typologie, ne jako dobový kandidát.",
        "- Biblické překlady (berberština, koptština, syrština, ge'ez, část maďarštiny, staroslověnštiny a baskičtiny) mají společný obsah → nejsou obsahově nezávislé.",
        "- Vzorek skupiny slepený z více děl kolísá víc než jednotlivý text (jiný pravopis, jiné téma každých 2 000 slov) — u měr rovnoměrnosti používat jednotlivé texty.",
        "- Chybí: neapolština, andaluská hovorová arabština, sahidská koptština, stará gruzínská próza, japonština (nenalezen segmentovaný text), čagatajština, grónština.",
        "- Exotické skupiny (`MANIFEST_exotic.md`) jsou tu kvůli typologii, ne kvůli historické pravděpodobnosti; přepisy jen písmeny (tóny, délky a tečky pod písmenem jako přidaná písmena) jsou popsané v manifestu.",
    ]
    OUTPUT.write_text("\n".join(lines) + "\n")
    print(f"{len(rows)} groups written to {OUTPUT}")


def script_of(path: Path) -> str:
    letters = [c for c in path.read_text(encoding="utf-8")[:20_000] if c.isalpha()]
    counts = Counter(next((label for key, label in SCRIPTS if key in unicodedata.name(c, "")), "jiné") for c in letters)
    return counts.most_common(1)[0][0]


if __name__ == "__main__":
    main()
