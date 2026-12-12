import pytest
from tools.site import config
from tools.site.gallery import origin_of
from tools.site.gallery import count_images
from tools.site.gallery import describe_relation_to_scans


def test_first_matching_origin_counts(monkeypatch: pytest.MonkeyPatch) -> None:
    origins = [("data/scans/hires/*", "bigger", ["a.py"]), ("data/scans/*", "scan", ["b.py"])]
    monkeypatch.setattr(config, "IMAGE_ORIGINS", origins)

    assert origin_of("data/scans/hires/f1r.jpg") == ("bigger", ["a.py"])
    assert origin_of("data/scans/f1r.jpg") == ("scan", ["b.py"])
    assert origin_of("images/x.png") == ("", [])


def test_counts_and_relations() -> None:
    assert [count_images(n) for n in (1, 3, 5)] == ["1 image", "3 images", "5 images"]
    assert describe_relation_to_scans("images/f1r_crop.svg", 2) == "a drawing for the scans"
    assert describe_relation_to_scans("data/scans/hires/f1r.jpg", 1) == "another copy of the scan"
