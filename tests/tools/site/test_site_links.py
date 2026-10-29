from pathlib import Path

import pytest
from tools.site import cli
from tools.site import config


def test_broken_anchor_in_unchanged_page_is_still_found(project: Path) -> None:
    cli.build(jobs=2)

    (project / "docs" / "b.md").write_text("# Page B\n\n## Renamed section\n\nFirst text.\n", encoding="utf-8")
    site = cli.build(jobs=2)

    assert site.documents_rendered == 1
    assert site.broken == [("site/d/docs/a.html", "b.html#section")]


def test_main_raises_on_broken_link(project: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    (project / "docs" / "a.md").write_text("# Page A\n\nLink to [nowhere](b.md#missing).\n", encoding="utf-8")
    monkeypatch.setattr("sys.argv", ["build_site.py", "--jobs", "1"])

    with pytest.raises(ValueError, match="broken references"):
        cli.main()


def test_main_raises_on_link_to_missing_target(project: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    (project / "docs" / "a.md").write_text("# Page A\n\nLink to [nothing](nowhere.md).\n", encoding="utf-8")
    monkeypatch.setattr("sys.argv", ["build_site.py", "--jobs", "1"])

    with pytest.raises(ValueError, match="1 links in md to a missing target"):
        cli.main()


def test_moved_script_is_not_found_by_its_old_path(project: Path) -> None:
    (project / "scripts" / "archive").mkdir(parents=True)
    (project / "scripts" / "archive" / "old_measure.py").write_text('"""An old measurement."""\n', encoding="utf-8")
    (project / "docs" / "c.md").write_text("# Page C\n\nSee [it](../scripts/old_measure.py).\n", encoding="utf-8")

    site = cli.build(jobs=1)

    assert site.missing_references == [("docs/c.md", "../scripts/old_measure.py")]


def test_path_in_code_links_its_page(project: Path) -> None:
    (project / "scripts" / "tools" / "site").mkdir(parents=True)
    (project / "scripts" / "tools" / "site" / "cli.py").write_text('"""The command line."""\n', encoding="utf-8")
    (project / "docs" / "c.md").write_text("# Page C\n\nRun `scripts/tools/site/cli.py`.\n", encoding="utf-8")

    cli.build(jobs=1)

    page = (project / "site" / "d" / "docs" / "c.html").read_text(encoding="utf-8")
    assert '<a class="path" href="../../f/scripts/tools/site/cli.py.html">' in page


def test_image_origin_naming_missing_script_fails(project: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setattr(config, "IMAGE_ORIGINS", [("images/picture.png", "", ["scripts/old_figure.py"])])

    with pytest.raises(ValueError, match="scripts/old_figure.py"):
        cli.build(jobs=1)
