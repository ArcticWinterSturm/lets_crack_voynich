import metrics
import pytest

from box import sources
from box.sources.alphabet import named
from box.sources.alphabet import SH_BEFORE_26OCT


def test_named_is_the_inverse_of_the_profile_name():
    for alphabet in (
        sources.CANON,
        sources.RS_HOOK,
        sources.Alphabet(bench="mark", merge_pf=True),
        sources.BENCH_BEFORE_7NOV,
        sources.Alphabet(sh_bench=True, ch_bench=True, sh_letters=SH_BEFORE_26OCT, bench="split"),
    ):
        assert named(alphabet.profile()["name"]) == alphabet


def test_named_refuses_an_unknown_switch():
    with pytest.raises(ValueError, match="unknown switch"):
        named("rs_hok")


def test_an_unknown_transcription_is_refused():
    with pytest.raises(ValueError, match="transcription"):
        sources.using("eva")


def test_hooked_reads_r_and_s_as_either():
    assert sources.using("zl").hooked().alphabet == sources.RS_HOOK


def test_zl_is_the_plain_door():
    setting = sources.using("zl")
    assert [w.written for w in setting.words(only=frozenset({"f49v"}))] == [
        w.written for w in sources.words("zl", page="f49v")
    ]


def test_learned_layers_keep_his_word_division_on_his_pages():
    text = sources.using("remotefox").pages(hands="1", layers=metrics.LAYERS["bucket"])
    by_name = {page.name: page for page in text}
    assert by_name["f49v"].source.reading == "remotefox"
    assert [w.written for w in by_name["f49v"].words()] == [w.written for w in sources.page("f49v").words()]
    zl = {page.name: page for page in sources.using("zl").pages(hands="1", layers=metrics.LAYERS["bucket"])}
    assert [p.name for p in text] == list(zl)
    assert [w.written for w in by_name["f1r"].words()] == [w.written for w in zl["f1r"].words()]
