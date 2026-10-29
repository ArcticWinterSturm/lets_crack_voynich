"""
What the site is made of: where it is written, the folders of the menu and which documents lead it and the home page,
which documents carry the codes of the project, and who writes which pictures. Tests change `ROOT`, `IMAGE_ORIGINS`,
`FOLDER_TITLES` and `MENU_ROOTS`, so the rest of the package reads them through `config`.
"""

from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]


SITE_DIR = "site"
SITE_NAME = "Voynich"
HOME_SOURCE = "KARTA.md"


CACHE_FILE = f"{SITE_DIR}/.cache/site.pickle"
DEFAULT_JOBS = 2


SKIPPED_DIRS = {
    ".claude",
    ".venv",
    ".pytest_cache",
    ".ruff_cache",
    "__pycache__",
    ".git",
}
SKIPPED_FILES = {"index.html", "uv.lock", ".gitignore", "RELACE.md", "README.md"}
IMAGE_SUFFIXES = {".png", ".jpg", ".jpeg", ".gif", ".webp", ".svg"}
TEXT_SUFFIXES = {".py", ".txt", ".tsv", ".csv", ".log", ".xml", ".toml", ".json"}
TABLE_SUFFIXES = {".tsv": "\t", ".csv": ","}
MAX_VIEWABLE_BYTES = 200_000
THUMBNAIL_SIZE = (360, 360)
ARTICLE_IMAGE_SIZE = (1600, 2400)
ARTICLE_IMAGE_BYTES = 500_000
TOC_MAX_LEVEL = 3


# Data are not on the site: a link to a file or folder under DATA_DIR leads to it on GitHub, and only to what git
# would show there (tracked, or new and not ignored). Pictures under DATA_DIR stay in the gallery.
DATA_DIR = "data"
GITHUB_FILE = "https://github.com/Bystroushaak/lets_crack_voynich/blob/main/"
GITHUB_FOLDER = "https://github.com/Bystroushaak/lets_crack_voynich/tree/main/"


# The menu is a tree of the folders that hold documents, each folder inside the nearest folder above it that is in
# the menu. MENU_ROOTS lead the menu in this order and never sit inside another folder ("." holds the documents of the
# project root). Siblings follow the order of FOLDER_TITLES, folders without a title (shown by their path) after them,
# LAST_FOLDERS last. The README.md of a folder is its page: the title of the folder links it.
FOLDER_PAGE = "README.md"
MENU_ROOTS = (".", "docs/distributed", "remotefox")
FOLDER_TITLES = {
    ".": "Čtení",
    "docs/distributed": "Distributed analysis",
    "docs/distributed/rodiny": "Rodiny",
    "docs/distributed/korpusy": "Korpusy a míry",
    "docs/distributed/vm": "VM",
    "docs/distributed/refaktor": "Refactoring",
    "remotefox": "RemoteFox analýza",
    "docs": "Podklady",
    "docs/pozorovani": "Pozorování",
    "docs/gramatika": "Gramatika",
    "docs/hypotezy_agenti": "Hypotézy agentů",
    "docs/reserse": "Rešerše",
    "docs/popisky": "Popisky",
    "docs/clanky": "Náměty na články",
    "tools": "Nástroje",
    "scripts": "Scripty",
}
LAST_FOLDERS = ("docs/clanky",)
PINNED_DOCUMENTS = [
    "KARTA.md",
    "RUKOPIS.md",
    "DIVNE.md",
    "ZMENY.md",
    "remotefox/INDEX.md",
    "remotefox/remotefox_teorie.md",
    "remotefox/remotefox_analyza_kola.md",
    "remotefox/remotefox_analyza_kola_pokusy.md",
    "remotefox/remotefox_analyza_spojeni_dokumentu.md",
    "remotefox/remotefox_abeceda.md",
    "remotefox/remotefox_f66r_alt_prepis.md",
    "docs/distributed/system.md",
    "VLASTNOSTI.md",
    "docs/HYPOTEZY.md",
    "PISARI.md",
    "TODO.md",
    "docs/EXPERIMENTY.md",
    "docs/FAKTA.md",
    "docs/log.md",
    "docs/pozorovani/SOUHRN.md",
    "docs/pozorovani/poradi_slov.md",
    "docs/pozorovani/hranice_slov.md",
    "docs/reserse/LITERATURA.md",
    "docs/popisky/PREHLED.md",
    "docs/popisky/SLOVA.md",
    "docs/gramatika/SYNTEZA.md",
    "docs/gramatika/KATALOG.md",
    "docs/gramatika/PARALELY.md",
    "docs/gramatika/navod_pisare.md",
    "scripts/INDEX.md",
]
HOME_CARDS = [
    ("RUKOPIS.md", "Rukopis", "historie, znaky, přepis"),
    ("DIVNE.md", "Co je na rukopisu divné", "vypadá to jako jazyk, šifra i nesmysl, a není to nic z toho"),
    ("ZMENY.md", "Co je nového", "výsledky podle data, nejnovější nahoře"),
    ("VLASTNOSTI.md", "Vlastnosti", "co text dělá a nedělá"),
    ("docs/HYPOTEZY.md", "Hypotézy", "co to není, co to může být a proč"),
    ("PISARI.md", "Písaři", "pět rukou a čím se liší"),
    ("remotefox/remotefox_teorie.md", "RemoteFoxova teorie", "krátce: co si myslí, co to podporuje a co ne"),
    (
        "remotefox/remotefox_analyza_kola.md",
        "Analýza kola",
        "kolo na f57v znak po znaku: naše čtení, řada značek, střed, list naproti a co je změřeno",
    ),
    (
        "remotefox/remotefox_analyza_kola_pokusy.md",
        "Analýza kola: pokusy",
        "zápisy všech pokusů o kole, sloupcích značek a teorii kola",
    ),
    (
        "remotefox/remotefox_analyza_spojeni_dokumentu.md",
        "Spojení kola a listu f66r",
        "jak k sobě kolo a list naproti patří: hra s písmenky, teorie a co z nich zbylo",
    ),
    (
        "remotefox/remotefox_abeceda.md",
        "Abeceda",
        "co víme o každém znaku EVA: kde je na kole, kde chybí, kde přepis čte jinak",
    ),
    (
        "remotefox/remotefox_f66r_alt_prepis.md",
        "f66r: přepis z papíru",
        "list f66r, jak ho RemoteFox přečetl sám, a čím se liší od přepisu ZL",
    ),
    (
        "tools/reverse_index/index.html",
        "Slova po stránkách",
        "kde které slovo stojí: na stránce, v odstavci, v popisku, v kruhu, na okraji řádku",
    ),
    (
        "tools/f57v_pohyb/index.html",
        "Kolo f57v v pohybu",
        "kolo nakreslené inkoustem, vnitřní prstence se otáčejí a index skládá řádek (obrázek, ne měření)",
    ),
    ("docs/distributed/system.md", "Systém", "jak měříme a jak běží pool: čtení, gramatika strojů, rodiny, kontrola"),
    ("TODO.md", "Co dál", "otevřené otázky a plány"),
    ("docs/EXPERIMENTY.md", "Experimenty", "všechny pokusy a jak dopadly"),
    ("docs/FAKTA.md", "Tabulky měření", "čísla ke každému tvrzení"),
    ("docs/log.md", "Log", "vyprávění po nocích a záznamy měření"),
    ("docs/pozorovani/SOUHRN.md", "Pozorování", "čtení rukopisu po částech"),
]


FACTS_SOURCE = "docs/FAKTA.md"
FACTS_REGISTER = "docs/fakta/fakta.toml"
MACHINES_SOURCE = "docs/hypotezy_agenti/mechanismus.md"
UNLINKED_SOURCES = (
    "docs/log.md",
    "docs/hypotezy_agenti/kralyk_naibbe_c.md",
    "docs/hypotezy_agenti/kralyk_pevny_odstup.md",
)
# Documents where A1, M11 or T5 are the codes of the project. Elsewhere (surveys, grammars by hand, proposals
# of the agents, manifests) the same shapes are numbers of their own and only "FAKTA D1" is linked.
CODED_SOURCES = (
    "KARTA.md",
    "DIVNE.md",
    "remotefox/remotefox_teorie.md",
    "remotefox/remotefox_analyza_kola.md",
    "remotefox/remotefox_analyza_kola_pokusy.md",
    "remotefox/remotefox_analyza_spojeni_dokumentu.md",
    "remotefox/remotefox_abeceda.md",
    "remotefox/remotefox_f66r_alt_prepis.md",
    "ZMENY.md",
    "VLASTNOSTI.md",
    "docs/HYPOTEZY.md",
    "remotefox/remotefox_sifra_zjisteni.md",
    "PISARI.md",
    "TODO.md",
    "docs/EXPERIMENTY.md",
    "RUKOPIS.md",
    "docs/FAKTA.md",
    "docs/hypotezy_agenti/mechanismus.md",
    "docs/hypotezy_agenti/kralyk.md",
    "docs/gramatika/SYNTEZA.md",
    "docs/clanky/NAMETY.md",
    "docs/pozorovani/dluzne_testy.md",
    "docs/pozorovani/periody_kol.md",
    "docs/pozorovani/f57v_nakres_kotoucu.md",
    "docs/pozorovani/f57v_kotouc.md",
    "docs/pozorovani/krouzky.md",
    "docs/pozorovani/znacky_nastaveni.md",
    "docs/pozorovani/cisla.md",
    "docs/pozorovani/rada_znacek.md",
    "docs/pozorovani/popisky_zodiak_astro.md",
    "docs/pozorovani/hranice_slov.md",
    "docs/pozorovani/poradi_slov.md",
    "docs/pozorovani/strom_slovnik.md",
    "docs/pozorovani/opravy.md",
    "docs/pozorovani/okraje_skenu.md",
)
EXPERIMENTS_SOURCE = "docs/EXPERIMENTY.md"


MAX_ANALYSES = 3
OPEN_GROUP_SIZE = 24
# Pictures put together from several scans whose file name does not say so; the pages come from the captions
# of the pictures in docs/pozorovani/cisla.md.
DERIVED_FROM = {
    "images/cisla/sloupec_kruh_srovnani.jpg": ["f49v", "f57v"],
    "images/cisla/sloupec_kruh_e_obloucek.jpg": ["f49v", "f57v", "f66r"],
}
# Who writes which pictures: the pattern of the path (`*` runs across folders too, the first pattern that fits
# counts), what the picture is when no script of ours drew it, and the scripts. Only patterns whose writing
# code was found in the script are here; a picture that fits none has no origin written down in the project.
IMAGE_ORIGINS = [
    ("data/scans/hires/*", "sken stažený ve větším rozlišení", ["scripts/plants/hires.py"]),
    ("data/scans/gothic/*", "stažený sken jiného rukopisu (Lipsko, UB, Ms 758)", ["scripts/glyphs/gothic.py"]),
    (
        "data/scans/*",
        "stažený sken rukopisu",
        [
            "scripts/glyphs/fetch_all.py",
            "scripts/glyphs/fetch_scans.py",
            "scripts/glyphs/fetch_more.py",
            "scripts/plants/fetch.py",
        ],
    ),
    ("data/plants/herbal/*", "", ["scripts/plants/crops.py"]),
    ("data/plants/pharma/*", "", ["scripts/plants/crops.py"]),
    ("data/plants/overlay_*", "", ["scripts/plants/crops.py"]),
    ("data/plants/montage_*", "", ["scripts/plants/report.py"]),
    ("data/plants/rating/sheet_*", "", ["scripts/plants/rating_sheets.py"]),
    ("docs/distributed/korpusy/system.svg", "", ["scripts/system_diagram.py"]),
    ("images/lamac/*", "", ["scripts/lamac_system_figures.py"]),
    ("images/popisky/*", "", ["scripts/label_images.py"]),
    ("images/popisky_opakovane/*", "", ["scripts/label_crops.py"]),
    ("images/cisla/f57v_pasy.jpg", "", ["scripts/ring_strips.py"]),
    ("images/cisla/f57v_prepis.svg", "", ["scripts/f57v_drawing.py"]),
    ("images/mechanismus/m7b_hranol.svg", "", ["scripts/machine_prism.py"]),
    ("images/mechanismus/m[1-7]_*", "", ["scripts/mechanism_figures.py"]),
    ("images/mechanismus/m[89]_*", "", ["scripts/mark_figures.py"]),
    ("images/mechanismus/m1[01]_*", "", ["scripts/mark_figures.py"]),
    ("images/stroje/dily_ukazka.svg", "", ["scripts/figure_parts.py"]),
    ("images/stroje/f57v_0*", "", ["scripts/f57v_device.py"]),
    ("images/stroje/mrizka_*", "", ["scripts/grille_figures.py"]),
    ("images/stroje/okraje_*", "", ["scripts/machines_edges.py"]),
    ("images/stroje/periody_*", "", ["scripts/wheel_periods.py"]),
    ("images/stroje/popisky_*", "", ["scripts/machines_labels.py"]),
    ("images/stroje/slova_*", "", ["scripts/machines_words.py"]),
    ("images/stroje/synteza_*", "", ["scripts/synthesis_figures.py"]),
    ("images/glyphs/audit_clean_s*", "", ["scripts/glyphs/audit.py"]),
    ("images/glyphs/audit_strict_s*", "", ["scripts/glyphs/audit.py"]),
    ("images/glyphs/audit_loose_s*", "", ["scripts/glyphs/audit.py"]),
    ("images/glyphs/cluster_k*", "", ["scripts/glyphs/analysis.py"]),
    ("images/glyphs/eva_*", "", ["scripts/glyphs/montage.py"]),
    ("images/glyphs/hands_*", "", ["scripts/glyphs/hand.py"]),
    ("images/glyphs/probe_*", "", ["scripts/glyphs/hidden_probe.py"]),
    ("images/glyphs/split_*", "", ["scripts/glyphs/hidden_run.py"]),
    ("images/glyphs/segview_m1.png", "", ["scripts/glyphs/segview.py"]),
]
