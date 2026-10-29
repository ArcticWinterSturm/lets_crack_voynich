from pathlib import Path

import pytest
from tools.site import cli
from tools.site import config


@pytest.fixture
def folders(project: Path, monkeypatch: pytest.MonkeyPatch) -> Path:
    """
    The project of the fixture `project` with a tree of folders: a root of the menu with a subfolder that has a
    README, and an ordinary folder after it.
    """
    monkeypatch.setattr(
        config,
        "FOLDER_TITLES",
        {".": "Top", "docs/distributed": "Distributed", "docs/distributed/families": "Families", "docs": "Docs"},
    )
    monkeypatch.setattr(config, "MENU_ROOTS", (".", "docs/distributed"))
    families = project / "docs" / "distributed" / "families"
    families.mkdir(parents=True)
    (project / "docs" / "distributed" / "system.md").write_text("# System\n", encoding="utf-8")
    (families / "README.md").write_text("# All families\n", encoding="utf-8")
    (families / "sieve.md").write_text("# Sieve\n", encoding="utf-8")
    return project


def navigation_of(project: Path, page: str) -> str:
    text = (project / page).read_text(encoding="utf-8")
    return text[text.index("<nav>") : text.index("</nav>")]


def test_menu_nests_folders_and_puts_roots_first(folders: Path) -> None:
    cli.build(jobs=1)

    navigation = navigation_of(folders, "site/d/docs/distributed/families/sieve.html")
    top, distributed, docs = (navigation.index(f"<summary>{title}") for title in ("Top", "Distributed", "Docs"))
    assert top < distributed < docs
    families = navigation.index('<summary><a href="README.html">Families</a></summary>')
    assert distributed < families < docs
    assert navigation.index("Families") < navigation.index(">sieve<") < docs


def test_folder_readme_is_the_folder_page_not_an_item(folders: Path) -> None:
    cli.build(jobs=1)

    navigation = navigation_of(folders, "site/d/docs/distributed/families/README.html")
    assert '<summary><a class=current href="README.html">Families</a></summary>' in navigation
    assert ">README<" not in navigation
    assert (folders / "site/d/docs/distributed/families/README.html").exists()


def test_folder_of_the_current_page_is_open_others_closed(folders: Path) -> None:
    cli.build(jobs=1)

    navigation = navigation_of(folders, "index.html")
    assert '<details><summary><a href="site/d/docs/distributed/families/README.html">Families</a>' in navigation
    navigation = navigation_of(folders, "site/d/docs/distributed/families/sieve.html")
    assert '<details open><summary><a href="README.html">Families</a>' in navigation
