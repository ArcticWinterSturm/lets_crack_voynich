import sys
import pytest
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


CONTROLS = {"seamnone": {"bits": 1.0, "coverage": 1.0, "k0": 3, "passed": True, "power": 1.0, "null_bits": [2.0], "wrong_steps_bits": [2.0]}}
CONTROLS["seamfwdov60"] = CONTROLS["seamnone"] | {"passed": False}


def v2_cell(stands_out: bool) -> dict:
    return {"bits": 1.5, "coverage": 0.9, "null_bits": [2.0, 2.1], "null_coverage": [0.9, 0.9], "stands_out": stands_out}


def write_parts(folder: Path, shard: str, finished: bool = True) -> list[set]:
    """Two v2 parts of a shard: a standing-out cell, a weak one (failed control) and a ruled-out one."""
    import json

    configs = ({"3|asis_asis_seamnone_strip": v2_cell(True)}, {"4|asis_asis_seamfwdov60_keep": v2_cell(False), "5|asis_asis_seamnone_keep": v2_cell(False)})
    folder.mkdir(exist_ok=True)
    for i, cells in enumerate(configs, start=1):
        data = {"finished": finished or i == 1, "measure": "v2", "branches": {"vword_e0": {"controls": CONTROLS, "configs": cells}}}
        (folder / f"kostra_p2v2_{shard}_{i}of2.json").write_text(json.dumps(data))
    return [{("vword_e0", cell) for cell in cells} for cells in configs]


def test_joined_parts_leave_standing_what_stands_out_or_is_weak(tmp_path):
    expected = write_parts(tmp_path / "checkpoints", "dev_g2_B")
    joined = kostra_alphabet.p2v2.join_parts(tmp_path / "checkpoints", "kostra_p2v2", "dev_g2_B", expected)
    assert joined.standing() == {"vword_e0": {"3|asis_asis_seamnone_strip", "4|asis_asis_seamfwdov60_keep"}}


def test_an_unfinished_part_raises_part_not_finished(tmp_path):
    import pytest

    expected = write_parts(tmp_path / "checkpoints", "dev_g2_B", finished=False)
    with pytest.raises(kostra_alphabet.p2v2.PartNotFinished):
        kostra_alphabet.p2v2.join_parts(tmp_path / "checkpoints", "kostra_p2v2", "dev_g2_B", expected)


def floor2_setup(tmp_path, monkeypatch):
    import kostra

    monkeypatch.chdir(tmp_path)
    monkeypatch.setattr(kostra_alphabet.lamac, "pull_checkpoint", lambda path: None)
    base = kostra.Skeleton()
    return base, f"{base.device_name}_g{base.group}_{base.form}"


def test_floor2_v2_split_shard_is_joined(tmp_path, monkeypatch):
    base, shard = floor2_setup(tmp_path, monkeypatch)
    expected = write_parts(tmp_path / "checkpoints", shard)
    (tmp_path / "checkpoints" / f"kostra_p1_{shard}.json").write_text("{}")
    monkeypatch.setattr(kostra_alphabet.p2v2, "expected_parts", lambda base, row, checkpoints: expected if row.part == "1/2" and row.turns == ["vword"] else None)
    assert kostra_alphabet.floor2_standing(base, "kostra_p2v2", 2, ["vword"], ["no"]) == {"vword_e0": {"3|asis_asis_seamnone_strip", "4|asis_asis_seamfwdov60_keep"}}


def test_floor2_v2_unfinished_or_missing_is_not_yet(tmp_path, monkeypatch):
    import json
    import pytest

    base, shard = floor2_setup(tmp_path, monkeypatch)
    expected = write_parts(tmp_path / "checkpoints", shard, finished=False)
    (tmp_path / "checkpoints" / f"kostra_p1_{shard}.json").write_text("{}")
    monkeypatch.setattr(kostra_alphabet.p2v2, "expected_parts", lambda base, row, checkpoints: expected)
    for parts in (2, 3):
        with pytest.raises(SystemExit) as stop:
            kostra_alphabet.floor2_standing(base, "kostra_p2v2", parts, ["vword"], ["no"])
        assert stop.value.code == kostra_alphabet.lamac.NOT_YET
    whole = tmp_path / "checkpoints" / f"kostra_p2v2_{shard}.json"
    whole.write_text(json.dumps({"finished": False, "measure": "v2", "branches": {}}))
    with pytest.raises(SystemExit) as stop:
        kostra_alphabet.floor2_standing(base, "kostra_p2v2")
    assert stop.value.code == kostra_alphabet.lamac.NOT_YET


def test_floor2_v2_whole_shard(tmp_path, monkeypatch):
    import json

    base, shard = floor2_setup(tmp_path, monkeypatch)
    (tmp_path / "checkpoints").mkdir()
    configs = {"3|asis_asis_seamnone_strip": v2_cell(False), "4|asis_asis_seamfwdov60_keep": v2_cell(False), "5|asis_asis_seamnone_keep": v2_cell(True)}
    data = {"finished": True, "measure": "v2", "branches": {"vword_e0": {"controls": CONTROLS, "configs": configs}, "vword_e1": {"impossible": "0 usable items"}}}
    (tmp_path / "checkpoints" / f"kostra_p2v2_{shard}.json").write_text(json.dumps(data))
    assert kostra_alphabet.floor2_standing(base, "kostra_p2v2") == {"vword_e0": {"4|asis_asis_seamfwdov60_keep", "5|asis_asis_seamnone_keep"}}


def test_part_count_from_the_part_rows(tmp_path):
    rows = [f"kostra_p2: --job kostra_p2v2_dev_g2_B_{i}of3 --ring 2 --cut 23 --group 2 --form B --turns vword --empties no --measure v2 --part {i}/3" for i in (1, 2, 3)]
    jobs = tmp_path / "parts.txt"
    jobs.write_text("# parts\n" + "\n".join(rows) + "\n")
    assert kostra_alphabet.p2v2.part_count(jobs, "kostra_p2v2", "dev_g2_B") == 3
    assert kostra_alphabet.p2v2.part_count(jobs, "kostra_p2v2", "dev_g2") == 0
    assert kostra_alphabet.p2v2.part_count(jobs, "kostra_p2v2", "other_g2_B") == 0


def test_silent_option_and_checkpoint_tag(monkeypatch):
    import pytest
    from argparse import Namespace

    monkeypatch.setattr(sys, "argv", ["kostra_alphabet.py", "--silent", "top3"])
    assert kostra_alphabet.parse_args().silent == "top3"
    monkeypatch.setattr(sys, "argv", ["kostra_alphabet.py", "--silent", "vowel"])
    with pytest.raises(SystemExit):
        kostra_alphabet.parse_args()
    monkeypatch.setattr(sys, "argv", ["kostra_alphabet.py"])
    assert kostra_alphabet.parse_args().silent == "none"

    ok = Namespace(silent="vowels", control_silent=None, check=False, checkpoint=Path("checkpoints/kostra_p3_latin_x_sv.json"))
    kostra_alphabet.check_silent_args(ok)
    kostra_alphabet.check_silent_args(Namespace(silent="none", control_silent=None, check=False, checkpoint=Path("checkpoints/kostra_p3_latin_x.json")))
    with pytest.raises(ValueError):
        kostra_alphabet.check_silent_args(Namespace(silent="top3", control_silent=None, check=False, checkpoint=Path("checkpoints/kostra_p3_latin_x_sv.json")))
    with pytest.raises(ValueError):
        kostra_alphabet.check_silent_args(Namespace(silent="none", control_silent="vowels", check=False, checkpoint=None))
    kostra_alphabet.check_silent_args(Namespace(silent="none", control_silent="vowels", check=True, checkpoint=None))


@pytest.mark.integration
def test_write_jobs_tags_every_row(tmp_path, monkeypatch):
    monkeypatch.setattr(kostra_alphabet, "DATA", tmp_path)
    nearest = [row for row in kostra_alphabet.p1.job_lines() if " --ring 2 " in row and " --reach nearest" in row and " --read " not in row]
    stateless_shard = nearest[1].split(" --job kostra_p1_")[1].split()[0]
    split_shard = nearest[0].split(" --job kostra_p1_")[1].split()[0]
    monkeypatch.setattr(kostra_alphabet, "is_stateless", lambda branch: f"{branch.device_name}_g{branch.group}_{branch.form}" == stateless_shard)
    (tmp_path / "kostra_p2v2_parts.txt").write_text(
        f"kostra_p2: --job kostra_p2v2_{split_shard}_1of2 --measure v2 --part 1/2\nkostra_p2: --job kostra_p2v2_{split_shard}_2of2 --measure v2 --part 2/2\n"
    )
    monkeypatch.setattr(kostra_alphabet.p2v2, "parse_row", lambda line: SimpleNamespace(part=line.split("--part ")[1].strip(), job=None))
    kostra_alphabet.write_jobs("none")
    kostra_alphabet.write_jobs("top3")
    plain = (tmp_path / "kostra_p3v2_jobs.txt").read_text().splitlines()[1:]
    tagged = (tmp_path / "kostra_p3v2_st3_jobs.txt").read_text().splitlines()[1:]

    assert plain[0].startswith("kostra_p3: --job kostra_p3v2_check_nearest ") and plain[0].endswith(" --check")
    assert len(plain) == 1 + len(kostra_alphabet.LANGS) * (len(nearest) - 1)
    assert not any(stateless_shard in row for row in plain)
    assert all(row.startswith("kostra_p3: --job kostra_p3v2_") and " --reach nearest" in row for row in plain)
    assert all(" --after 2 --floor2 kostra_p2v2" in row for row in plain[1:])
    split_rows = [row for row in plain if f"_{split_shard} " in row]
    assert len(split_rows) == len(kostra_alphabet.LANGS) and all(" --floor2-parts 2 " in row for row in split_rows)
    assert sum(" --floor2-parts " in row for row in plain) == len(kostra_alphabet.LANGS)
    assert len(plain) == len(tagged)
    assert not any("--silent" in row or "_st3" in row for row in plain)
    for a, b in zip(plain, tagged):
        name = a.split(" --job ")[1].split()[0]
        assert f"--job {name}_st3 " in b and b.endswith(" --silent top3")
        assert b.replace(f"{name}_st3", name).removesuffix(" --silent top3") == a


@pytest.mark.integration
def test_silent_bigrams_floor_the_silent_letters():
    start, pair = kostra_alphabet.bigram_arrays("latin", BASE, "vowels")
    full_start, _ = kostra_alphabet.bigram_arrays("latin", BASE)
    for vowel in "aeiov":
        assert start[BASE.index(vowel)] > 12 and full_start[BASE.index(vowel)] < 8
