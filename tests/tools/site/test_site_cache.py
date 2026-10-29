from pathlib import Path

from tools.site import cli
from tools.site import cache
from tools.site.config import CACHE_FILE


def output_times(root: Path) -> dict[str, int]:
    files = [root / "index.html", *(file for file in (root / "site").rglob("*") if file.is_file())]
    return {
        file.relative_to(root).as_posix(): file.stat().st_mtime_ns
        for file in files
        if file.relative_to(root).as_posix() != CACHE_FILE
    }


def changed_outputs(before: dict[str, int], after: dict[str, int]) -> set[str]:
    return {out for out in before.keys() | after.keys() if before.get(out) != after.get(out)}


def test_second_build_rewrites_nothing(project: Path) -> None:
    first = cli.build(jobs=2)
    assert first.broken == []
    assert first.documents_rendered == 3

    before = output_times(project)
    second = cli.build(jobs=2)

    assert changed_outputs(before, output_times(project)) == set()
    assert second.rewritten == 0
    assert second.documents_rendered == 0
    assert second.pages_parsed == 0
    assert second.thumbnails_created == 0


def test_changed_page_rebuilds_only_itself(project: Path) -> None:
    cli.build(jobs=1)
    before = output_times(project)

    (project / "docs" / "b.md").write_text("# Page B\n\n## Section\n\nSecond text.\n", encoding="utf-8")
    site = cli.build(jobs=1)

    assert site.documents_rendered == 1
    assert changed_outputs(before, output_times(project)) == {"site/d/docs/b.html", "site/a/search_index.js"}
    assert site.pages_parsed == 1


def test_changed_title_rebuilds_pages_that_show_it(project: Path) -> None:
    cli.build(jobs=1)
    before = output_times(project)

    (project / "docs" / "b.md").write_text("# Page B renamed\n\n## Section\n\nFirst text.\n", encoding="utf-8")
    site = cli.build(jobs=1)

    assert site.documents_rendered == 1
    assert {"index.html", "site/d/docs/a.html", "site/d/docs/b.html"} <= changed_outputs(before, output_times(project))


def test_full_ignores_cache(project: Path) -> None:
    cli.build(jobs=1)
    site = cli.build(jobs=1, full=True)

    assert site.documents_rendered == 3
    assert site.rewritten == 0


def test_cache_of_other_code_is_not_used(project: Path, monkeypatch) -> None:
    cli.build(jobs=1)
    monkeypatch.setattr(cache, "code_version", lambda: "other code")

    site = cli.build(jobs=1)

    assert site.documents_rendered == 3
