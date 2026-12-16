"""The live A21 annotation agrees with the published ZL occurrence index."""

import csv
import typing
from pathlib import Path

import pytest
from box import sources
from box.language import attached


def test_every_split_matches_the_export() -> None:
    with (Path(__file__).resolve().parents[2] / "data/results/2026-12-16_attached/attached.csv").open(
        encoding="utf-8", newline=""
    ) as stream:
        expected = [(r["location"], r["scope"], r["word"], r["letter"], r["base"]) for r in csv.DictReader(stream)]

    hits = attached.candidates()
    assert "tokens.tsv" in sources.banner(hits)
    assert len(hits) == 1125
    assert [(h.location, h.scope, h.word.written, h.letter, h.base) for h in hits] == expected
    assert sum(h.scope == "paragraph" for h in hits) == 324
    assert all(h.source.reading == "zl" and h.word.written == h.letter + h.base for h in hits)


def test_daiin_and_the_other_reading(monkeypatch: pytest.MonkeyPatch, tmp_path: Path) -> None:
    monkeypatch.chdir(tmp_path)
    rows = attached.evidence()
    assert len(rows) == 4130 + 44
    assert sum(row["place"] == "1" for row in rows.values()) == 4130
    assert sum(row["e14"] == "1" for row in rows.values()) == 2243
    assert sum(row["a21"] == "1" for row in rows.values()) == 1125

    paragraph = attached.candidates(page="f66r", scope="paragraph", letter="p", base="daiin")
    assert [h.location for h in paragraph] == ["f66r.50.1"]
    row = rows[paragraph[0].location]
    assert row["gallery"].endswith("#f66r.50.1")
    assert row["base_gallery"].endswith("#f66r.61.5")

    lines = {h.location: h for h in attached.candidates(page="f66r", scope="line")}
    assert "f66r.50.1" not in lines
    assert lines["f66r.74.1"].base == "daiin"
    assert lines["f66r.71.1"].word.written == "saiir"
    assert rows["f66r.71.1"]["remotefox_line"].startswith("{r|s}aiir")


def test_live_candidates_need_no_results_directory(monkeypatch: pytest.MonkeyPatch) -> None:
    original = Path.open

    def open_without_results(path: Path, *args: typing.Any, **kwargs: typing.Any) -> typing.IO:
        if "results" in path.parts:
            pytest.fail(f"Live candidates depend on {path.name}")

        return original(path, *args, **kwargs)

    monkeypatch.setattr(Path, "open", open_without_results)
    assert attached.candidates(page="f66r", letter="p")
    with pytest.raises(ValueError, match="scope"):
        attached.candidates(scope="typo")
