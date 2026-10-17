import sys
from types import SimpleNamespace
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "scripts"))
import kostra_alphabet  # noqa: E402

BASE = kostra_alphabet.BASE


def test_letters_right_counts_only_the_written_letters():
    # item 1 (letter b) writes nothing at the only setting: the word "abc" is written as a and c, parsed as two letters
    table = [("x",) if i != 1 else None for i in range(17)]
    unwound = SimpleNamespace(lines=[[((0,), (2,))]])
    unwinder = SimpleNamespace(device=SimpleNamespace(tables=[table], n_settings=1), sk=SimpleNamespace(turn="vword", step=1), aligned_at=lambda offset, pages: unwound)
    bits = {(a, b): 1.0 for a in [None, *BASE] for b in BASE}
    truth = [[[(0, (0, 1, 2))]]]
    assert kostra_alphabet.letters_right(unwinder, truth, [0], 0, list(BASE), bits) == 1.0


def test_a_null_without_a_value_on_a_hand_does_not_veto():
    real = {"reading": ["x", "fwd"], "train": 3.0, "test": 3.0, "test_A": 3.0}
    assert kostra_alphabet.verdict(real, [{"train": 3.2, "test": 3.2, "test_A": None}, {"train": 3.3, "test": 3.3, "test_A": 3.3}])
    assert not kostra_alphabet.verdict(real, [{"train": 3.2, "test": 3.02, "test_A": None}])


def test_floor2_parts_are_joined(tmp_path, monkeypatch):
    import json
    import kostra

    monkeypatch.chdir(tmp_path)
    monkeypatch.setattr(kostra_alphabet.lamac, "pull_checkpoint", lambda path: None)
    base = kostra.Skeleton(empty=True)
    shard = f"kostra_p2e1_{base.device_name}_g{base.group}_{base.form}"
    (tmp_path / "checkpoints").mkdir()
    controls = {"seamnone": {"passed": True}, "seamfwdov60": {"passed": False}}
    for i, configs in enumerate(({"3|asis_asis_seamnone_strip": {"stands_out": True}}, {"4|asis_asis_seamfwdov60_keep": {"stands_out": False}, "5|asis_asis_seamnone_keep": {"stands_out": False}}), start=1):
        data = {"finished": True, "branches": {"vword_e1": {"controls": controls, "configs": configs}}}
        (tmp_path / "checkpoints" / f"{shard}_{i}of2.json").write_text(json.dumps(data))
    assert kostra_alphabet.floor2_standing(base, "kostra_p2e1", 2) == {"vword_e1": {"3|asis_asis_seamnone_strip", "4|asis_asis_seamfwdov60_keep"}}
