from pathlib import Path

import pytest
from PIL import Image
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


def test_data_are_not_pages_and_their_links_lead_to_github(project: Path) -> None:
    (project / "data" / "results").mkdir()
    (project / "data" / "results" / "README.md").write_text("# A result\n", encoding="utf-8")
    (project / "data" / "results" / "run.txt").write_text("numbers\n", encoding="utf-8")
    (project / "docs" / "c.md").write_text(
        "# Page C\n\n[result](../data/results/README.md#a) [folder](../data/results/) `data/results/run.txt`\n",
        encoding="utf-8",
    )

    site = cli.build(jobs=1)

    assert "data/results/README.md" not in {document.source for document in site.documents}
    assert not (project / "site" / "f" / "data").exists()
    page = (project / "site" / "d" / "docs" / "c.html").read_text(encoding="utf-8")
    github = "https://github.com/Bystroushaak/lets_crack_voynich"
    assert f'href="{github}/blob/main/data/results/README.md#a"' in page
    assert f'href="{github}/tree/main/data/results"' in page
    assert f'<a class="path" href="{github}/blob/main/data/results/run.txt"><code>' in page


def test_link_to_data_git_would_not_show_is_a_missing_target(project: Path) -> None:
    (project / ".gitignore").write_text("data/big.jsonl\n", encoding="utf-8")
    (project / "data" / "big.jsonl").write_text("{}\n", encoding="utf-8")
    (project / "docs" / "c.md").write_text("# Page C\n\n[big](../data/big.jsonl) [gone](../data/gone.txt)\n")

    site = cli.build(jobs=1)

    assert site.missing_references == [("docs/c.md", "../data/big.jsonl"), ("docs/c.md", "../data/gone.txt")]


def test_git_only_file_has_no_page_and_its_link_leads_to_github(project: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setattr(config, "GIT_ONLY_FILES", {"docs/notes/README.md"})
    (project / "docs" / "notes").mkdir()
    (project / "docs" / "notes" / "README.md").write_text("# Notes\n\n## Fields\n", encoding="utf-8")
    (project / "docs" / "c.md").write_text(
        "# Page C\n\n[notes](notes/README.md#fields) [docs](../docs/) `docs/notes/README.md`\n", encoding="utf-8"
    )

    site = cli.build(jobs=1)

    assert "docs/notes/README.md" not in {document.source for document in site.documents}
    assert not (project / "site" / "d" / "docs" / "notes").exists()
    page = (project / "site" / "d" / "docs" / "c.html").read_text(encoding="utf-8")
    github = "https://github.com/Bystroushaak/lets_crack_voynich"
    assert f'href="{github}/blob/main/docs/notes/README.md#fields"' in page
    assert f'<a class="path" href="{github}/blob/main/docs/notes/README.md"><code>' in page
    assert f"{github}/tree/main/docs" not in page


def test_git_only_dir_has_no_pages_and_its_links_lead_to_github(project: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setattr(config, "GIT_ONLY_DIRS", ("workbench",))
    (project / "workbench" / "agent").mkdir(parents=True)
    (project / "workbench" / "agent" / "notes.md").write_text("# Notes\n", encoding="utf-8")
    Image.new("RGB", (10, 10), "white").save(project / "workbench" / "agent" / "plot.png")
    (project / "docs" / "c.md").write_text(
        "# Page C\n\n[notes](../workbench/agent/notes.md) [folder](../workbench/agent/)\n", encoding="utf-8"
    )

    site = cli.build(jobs=1)

    assert not any(document.source.startswith("workbench/") for document in site.documents)
    assert not (project / "site" / "d" / "workbench").exists()
    assert not list((project / "site").rglob("plot.png*"))
    page = (project / "site" / "d" / "docs" / "c.html").read_text(encoding="utf-8")
    github = "https://github.com/Bystroushaak/lets_crack_voynich"
    assert f'href="{github}/blob/main/workbench/agent/notes.md"' in page
    assert f'href="{github}/tree/main/workbench/agent"' in page
    assert site.missing_references == []


def test_git_only_file_that_does_not_exist_fails(project: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setattr(config, "GIT_ONLY_FILES", {"docs/gone.md"})

    with pytest.raises(ValueError, match="docs/gone.md"):
        cli.build(jobs=1)
