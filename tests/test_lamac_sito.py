import lamac_sito as sito


def test_gate_keeps_out_too_many_too_few_and_too_little_cover():
    assert sito.gate({"endings_ratio": 2.5, "frames_ratio": 1.0, "cover": 0.9}, 2.0, 0.2) == "kinds"
    assert sito.gate({"endings_ratio": 0.5, "frames_ratio": 0.5, "cover": 0.2}, 2.0, 0.2) == "cover"
    assert sito.gate({"endings_ratio": 0.05, "frames_ratio": 0.5, "cover": 0.9}, 2.0, 0.2) == "degenerate"
    assert sito.gate({"endings_ratio": 0.5, "frames_ratio": 0.5, "cover": 0.9}, 2.0, 0.2) == ""


def test_only_current_records_are_kept():
    old = {"program": "a", "inside": 3}
    new = {"program": "b", "v": sito.RECORD_VERSION}
    assert sito.current_records([old, new]) == [new]


def test_describe_names_the_null_failure():
    line = {"inside": 9, "measures": 36, "known_share": 0.4, "null_failed": "cover", "null_cover": 0.2, "null_endings_ratio": 0.3, "null_frames_ratio": 0.1}
    assert sito.describe(line).startswith("measures in range 9/36, book words 40.0% | NULL FAILED (cover: cover 0.20")
    assert sito.describe({"out": "degenerate"}) == "out: too few kinds (no content)"
