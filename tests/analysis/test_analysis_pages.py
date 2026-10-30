import re
import tomllib
from pathlib import Path

from analysis import run_all
from tools.site.paths import slugify

ROOT = Path(__file__).resolve().parents[2]
PAGES = ROOT / "docs/distributed/analysis_pages.toml"


def test_every_page_of_the_list_exists_with_its_anchor_kind_and_analyses():
    names = {module.__name__.rsplit(".", 1)[1] for module in run_all.analyses(None, fast=False)}
    for page in tomllib.loads(PAGES.read_text(encoding="utf-8"))["stranka"]:
        path = ROOT / page["soubor"]
        assert path.exists(), page["soubor"]
        assert page["druh"] in ("wiki", "log"), page["soubor"]
        assert set(page["vysledky"]) <= names, page["soubor"]
        if page["kotva"]:
            heads = {slugify(re.sub(r"^#+\s*", "", line).strip()) for line in path.read_text(encoding="utf-8").splitlines() if line.startswith("#")}
            assert page["kotva"] in heads, (page["soubor"], page["kotva"])
