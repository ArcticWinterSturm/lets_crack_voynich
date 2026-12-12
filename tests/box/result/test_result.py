import math

import pytest

from box import result


def a_result(**changes) -> result.Result:
    values = dict(
        name="seam_table_canon",
        title="Tabulka švu",
        question="?",
        sentence="Věta.",
        numbers=(result.Number("bits", 0.19, "bitu", "nad nulou"),),
        null="slova přeházená v řádku",
        check=result.Check(None, "žádná"),
        verdict="description",
        facts=("I145",),
    )
    values.update(changes)
    return result.Result(**values)


def test_a_verdict_outside_the_words_of_the_documents_is_refused():
    with pytest.raises(ValueError, match="verdict"):
        a_result(verdict="maybe")


def test_two_numbers_of_one_name_are_refused():
    with pytest.raises(ValueError, match="two numbers"):
        a_result(numbers=(result.Number("bits", 1.0), result.Number("bits", 2.0)))


def test_round_trip_through_a_dict_keeps_the_result():
    found = a_result(check=result.Check(True, "prošla", (result.Number("plant z", 4.2),)))
    assert result.Result.from_dict(found.as_dict()) == found


def test_a_check_without_passed_reads_back_as_no_control():
    data = a_result().as_dict()
    del data["check"]["passed"]
    assert result.Result.from_dict(data).check.passed is None


def test_number_by_name():
    assert a_result().number("bits").value == 0.19
    with pytest.raises(KeyError):
        a_result().number("missing")


def test_control_words_become_the_words_of_the_documents():
    assert result.from_control("holds") == "holds"
    assert result.from_control("control failed") == "check failed"


@pytest.mark.parametrize(
    ("value", "said"),
    [
        (0.1904, "0,190"),
        (7.534, "7,53"),
        (16.24, "16,2"),
        (28393, "28 393"),
        (-2.19, "−2,19"),
        (math.nan, "–"),
        (True, "ano"),
    ],
)
def test_czech_numbers(value, said):
    assert result.czech(value) == said


def test_stamped_carries_the_run():
    found = result.stamped(
        a_result(),
        "scripts/analysis/sev/seam_table_canon.py",
        "zl",
        {"name": "canon", "sha": "ab"},
        "2026-10-30 18:00:00 UTC",
        3.0,
        "x_run.txt",
    )
    assert (found.transcription, found.alphabet, found.alphabet_sha, found.seconds, found.log) == (
        "zl",
        "canon",
        "ab",
        3.0,
        "x_run.txt",
    )


def test_numpy_numbers_become_plain_ones():
    import numpy as np

    assert type(result.Number("x", np.float64(0.5)).value) is float
    assert type(result.Number("n", np.int64(3)).value) is int



def test_czech_verdicts_of_old_runs_read_back_as_english():
    found = a_result(verdict="check failed")
    data = found.as_dict()
    data["verdict"] = "kontrola neprošla"
    data["analysis_verdict"] = "platí"
    data["check"] = dict(data["check"], standing="s rezervou")

    again = result.Result.from_dict(data)

    assert (again.verdict, again.analysis_verdict, again.check.standing) == ("check failed", "holds", "with margin")
