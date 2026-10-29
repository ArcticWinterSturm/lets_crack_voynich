import pytest
import build_site
from PIL import Image
from pathlib import Path

TRANSLITERATION = """<f1r>      <! $Q=A $P=A $F=a $B=1 $I=T $L=A $H=1 $C=1 $X=V>
<f1r.1,@P0>       <%>fachys.ykal.ar.ataiin.shol.shory
"""


@pytest.fixture
def project(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> Path:
    monkeypatch.setattr(build_site, "ROOT", tmp_path)
    (tmp_path / "data").mkdir()
    (tmp_path / "data" / "ZL3b-n.txt").write_text(TRANSLITERATION, encoding="latin-1")
    (tmp_path / "images").mkdir()
    Image.new("RGB", (40, 30), "white").save(tmp_path / "images" / "picture.png")
    (tmp_path / "KARTA.md").write_text("# Home\n\nSee [the other page](docs/b.md).\n", encoding="utf-8")
    (tmp_path / "docs").mkdir()
    (tmp_path / "docs" / "a.md").write_text(
        "# Page A\n\nLink to [a section](b.md#section).\n\n![a picture](../images/picture.png)\n",
        encoding="utf-8",
    )
    (tmp_path / "docs" / "b.md").write_text("# Page B\n\n## Section\n\nFirst text.\n", encoding="utf-8")
    return tmp_path


def output_times(root: Path) -> dict[str, int]:
    files = [root / "index.html", *(file for file in (root / "site").rglob("*") if file.is_file())]
    return {
        file.relative_to(root).as_posix(): file.stat().st_mtime_ns
        for file in files
        if file.relative_to(root).as_posix() != build_site.CACHE_FILE
    }


def changed_outputs(before: dict[str, int], after: dict[str, int]) -> set[str]:
    return {out for out in before.keys() | after.keys() if before.get(out) != after.get(out)}


def test_second_build_rewrites_nothing(project: Path) -> None:
    first = build_site.build(jobs=2)
    assert first.broken == []
    assert first.documents_rendered == 3

    before = output_times(project)
    second = build_site.build(jobs=2)

    assert changed_outputs(before, output_times(project)) == set()
    assert second.rewritten == 0
    assert second.documents_rendered == 0
    assert second.pages_parsed == 0
    assert second.thumbnails_created == 0


def test_changed_page_rebuilds_only_itself(project: Path) -> None:
    build_site.build(jobs=1)
    before = output_times(project)

    (project / "docs" / "b.md").write_text("# Page B\n\n## Section\n\nSecond text.\n", encoding="utf-8")
    site = build_site.build(jobs=1)

    assert site.documents_rendered == 1
    assert changed_outputs(before, output_times(project)) == {"site/d/docs/b.html", "site/a/search_index.js"}
    assert site.pages_parsed == 1


def test_changed_title_rebuilds_pages_that_show_it(project: Path) -> None:
    build_site.build(jobs=1)
    before = output_times(project)

    (project / "docs" / "b.md").write_text("# Page B renamed\n\n## Section\n\nFirst text.\n", encoding="utf-8")
    site = build_site.build(jobs=1)

    assert site.documents_rendered == 1
    assert {"index.html", "site/d/docs/a.html", "site/d/docs/b.html"} <= changed_outputs(before, output_times(project))


def test_broken_anchor_in_unchanged_page_is_still_found(project: Path) -> None:
    build_site.build(jobs=2)

    (project / "docs" / "b.md").write_text("# Page B\n\n## Renamed section\n\nFirst text.\n", encoding="utf-8")
    site = build_site.build(jobs=2)

    assert site.documents_rendered == 1
    assert site.broken == [("site/d/docs/a.html", "b.html#section")]


def test_main_raises_on_broken_link(project: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    (project / "docs" / "a.md").write_text("# Page A\n\nLink to [nowhere](b.md#missing).\n", encoding="utf-8")
    monkeypatch.setattr("sys.argv", ["build_site.py", "--jobs", "1"])

    with pytest.raises(ValueError, match="broken references"):
        build_site.main()


def test_full_ignores_cache(project: Path) -> None:
    build_site.build(jobs=1)
    site = build_site.build(jobs=1, full=True)

    assert site.documents_rendered == 3
    assert site.rewritten == 0


def test_script_names_under_scripts_are_unique() -> None:
    scripts = build_site.ROOT / "scripts"
    paths = [
        path.relative_to(build_site.ROOT).as_posix()
        for path in scripts.rglob("*")
        if path.is_file() and "__pycache__" not in path.parts
    ]
    repeated = {
        name: found
        for name, found in build_site.scripts_by_name(paths).items()
        if len(found) > 1 and name not in {"__init__.py", "__main__.py", "README.md"}
    }

    assert repeated == {}


def test_moved_script_is_found_by_its_top_level_path(project: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    (project / "scripts" / "archive").mkdir(parents=True)
    (project / "scripts" / "archive" / "old_measure.py").write_text('"""An old measurement."""\n', encoding="utf-8")
    (project / "scripts" / "archive" / "old_figure.py").write_text('"""Draws the picture."""\n', encoding="utf-8")
    (project / "docs" / "c.md").write_text(
        "# Page C\n\nMeasured by `scripts/old_measure.py`, see [it](../scripts/old_measure.py).\n", encoding="utf-8"
    )
    monkeypatch.setattr(build_site, "IMAGE_ORIGINS", [("images/picture.png", "", ["scripts/old_figure.py"])])

    site = build_site.build(jobs=1)

    assert site.broken == []
    assert site.missing_references == []
    page = (project / "site" / "d" / "docs" / "c.html").read_text(encoding="utf-8")
    assert page.count("scripts/archive/old_measure.py") == 2
    pages = [path.read_text(encoding="utf-8") for path in (project / "site").rglob("*.html")]
    assert any("scripts/archive/old_figure.py" in text for text in pages)
