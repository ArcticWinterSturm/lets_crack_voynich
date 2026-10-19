import sys
import gzip
import random
import hashlib
from collections import Counter

import pytest

import metrics
import lamac_sito as sito
import canon_alphabet as canon
from lines import GLYPHS
import lamac_queue as queue
import wheel_programs as wp
import lamac_kolo as kolo
from language_model import Language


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


def test_parse_program_is_the_inverse_of_str():
    for code in ("k2 below proj_below", "k4 · sign", "k2 below below half2 + below opposite whole", "k1 facing sign | · whole"):
        assert str(sito.parse_program(code)) == code


@pytest.mark.integration
def test_known_program_passes_the_gate_on_five_seeds():
    """The only program known to be right must never fall out as degenerate: its margin over the threshold is
    printed, and the gate must stay open on every seed and key (the side agent's warning of 15 Oct)."""
    wheel = wp.Wheel(kolo.load_rings())
    book = sito.manuscript_reference(3000).counts
    lang = Language("ofr", "medieval")
    prog = sito.parse_program("k2 below proj_below")
    worst = 9.0
    for seed in range(5):
        rng = random.Random(seed)
        plain = sito.plain_words(lang, 3000, rng)
        for key in sito.keys_for(wheel, prog, plain, 2, rng):
            counts = sito.count_kinds(sito.encipher(wheel, prog, sito.CUTS["23"], plain, key, rng))
            line = {"cover": counts["words"] / len(plain), "endings_ratio": counts["endings"] / book["endings"], "frames_ratio": counts["frames"] / book["frames"]}
            worst = min(worst, line["endings_ratio"], line["frames_ratio"])
            assert sito.gate(line, 2.0, 0.2) == "", (seed, line)
    print(f"known program: lowest kinds ratio over 5 seeds x 3 keys {worst:.3f} (gate at 0.20)")
    # 0.247 since v3: the manuscript in the alphabet of the wheel has 93 kinds of frames (92 in the transcription's)
    assert worst >= 0.24


def test_plant_verdict_ranks_by_book_words_over_the_null_first():
    plant = {"program": "k2 below proj_below", "inside": 27, "measures": 36, "null_inside": 23, "gain": 4, "known_share": 0.408, "null_known_share": 0.11}
    noise = [{"program": f"p{i}", "inside": 17, "measures": 36, "null_inside": 10, "gain": 7, "known_share": 0.0, "null_known_share": 0.0} for i in range(5)]
    assert sito.plant_verdict(noise + [plant], "k2 below proj_below").startswith("PLANT k2 below proj_below: FOUND, rank 1 of 6 judged (6 sieved)")
    assert sito.plant_verdict(noise, "k2 below proj_below") == "PLANT k2 below proj_below: not sieved"


def test_parse_program_reads_the_or_join():
    prog = sito.parse_program("k1 below above first2 | below above proj_below")
    assert prog.join == "or" and prog.path2 == ("below", "above") and prog.emit2 == "proj_below"


class ProgramsStore:
    def __init__(self, data: bytes, sha: str | None):
        self.packed = gzip.compress(data)
        self.sha = sha
        self.asked: list[str] = []

    def kv_get_bytes(self, key: str) -> bytes | None:
        self.asked.append(key)
        return self.packed if key == "voynich/programs/list_v9.jsonl.gz" else None

    def kv_get(self, key: str) -> object:
        self.asked.append(key)
        return {"sha256": self.sha} if self.sha and key == "voynich/programs/list_v9.meta" else None


def test_programs_file_order_given_path_beside_env_data_then_store(tmp_path, monkeypatch):
    data, tables = tmp_path / "data", tmp_path / "tables"
    data.mkdir()
    tables.mkdir()
    monkeypatch.setattr(sito, "DATA", data)
    monkeypatch.setenv("VOYNICH_PROGRAMS", str(tables / "wheel_programs_list.jsonl"))
    plain = b'{"program": "k2 below proj_below", "start": 2, "path1": ["below"], "emit1": "proj_below", "path2": null, "emit2": null, "join": "cat"}\n'
    store = ProgramsStore(plain, hashlib.sha256(plain).hexdigest())
    monkeypatch.setattr(sito.lamac, "remote_store", lambda: store)

    assert sito.programs_file("list_v9.jsonl") == data / "list_v9.jsonl"
    assert (data / "list_v9.jsonl").read_bytes() == plain and not list(data.glob("*.tmp"))
    assert store.asked == ["voynich/programs/list_v9.jsonl.gz", "voynich/programs/list_v9.meta"]

    (tables / "list_v9.jsonl").write_bytes(plain)
    assert sito.programs_file("list_v9.jsonl") == tables / "list_v9.jsonl"
    assert sito.programs_file("/elsewhere/list_v9.jsonl") == tables / "list_v9.jsonl", "a path missing here falls back by its name"
    given = tmp_path / "list_v9.jsonl"
    given.write_bytes(plain)
    assert sito.programs_file(str(given)) == given
    assert len(store.asked) == 2, "the store is asked only when nothing is here"

    (tables / "wheel_programs_list.jsonl").write_bytes(plain)
    assert sito.programs_file(None) == tables / "wheel_programs_list.jsonl"
    monkeypatch.delenv("VOYNICH_PROGRAMS")
    (data / "wheel_programs_list.jsonl").write_bytes(plain)
    assert sito.programs_file(None) == data / "wheel_programs_list.jsonl"
    assert [str(p) for p in sito.read_programs(sito.programs_file("list_v9.jsonl"), 0, 1)] == ["k2 below proj_below"]


def test_programs_from_the_store_are_checked_and_missing_ones_fail_loud(tmp_path, monkeypatch):
    monkeypatch.setattr(sito, "DATA", tmp_path)
    monkeypatch.delenv("VOYNICH_PROGRAMS", raising=False)
    monkeypatch.setattr(sito.lamac, "remote_store", lambda: ProgramsStore(b"x\n", "0" * 64))
    with pytest.raises(ValueError, match="sha256"):
        sito.programs_file("list_v9.jsonl")
    assert not list(tmp_path.iterdir()), "a list that fails its check leaves nothing behind"
    with pytest.raises(FileNotFoundError, match="nor in the store"):
        sito.programs_file("list_v8.jsonl")
    monkeypatch.setattr(sito.lamac, "remote_store", lambda: None)
    with pytest.raises(FileNotFoundError, match="no store"):
        sito.programs_file("list_v9.jsonl")


@pytest.fixture(scope="module")
def wheel_and_plain():
    rng = random.Random(7)
    return wp.Wheel(kolo.load_rings()), sito.plain_words(Language("ofr", "medieval"), 3000, rng), rng


@pytest.mark.parametrize("homophones", [2, 3])
def test_homophone_slots_are_deterministic_cover_every_letter_and_share_one_text(wheel_and_plain, homophones):
    wheel, plain, _ = wheel_and_plain
    prog = sito.parse_program("k4 · whole")
    letters = {c for w in plain for c in w}
    first = sito.keys_for(wheel, prog, plain, 2, random.Random(1), homophones)
    again = sito.keys_for(wheel, prog, plain, 2, random.Random(1), homophones)
    assert first == again
    for key in first:
        assert set(key) == letters
        items = [i for slot in key.values() for i in slot]
        assert len(items) == len(set(items)), "an item is in one slot only"
        assert all(1 <= len(slot) <= homophones and len({wheel.rings[4][i][0] for i in slot}) == 1 for slot in key.values())
        wide = [len(key[l]) > 1 for l, _ in Counter(c for w in plain for c in w).most_common()]
        assert wide == sorted(wide, reverse=True), "a rarer letter never has a wide slot while a commoner one has a single"
    by_use = [len(first[-1][l]) for l, _ in Counter(c for w in plain for c in w).most_common()]
    assert by_use == sorted(by_use, reverse=True) and by_use[0] == homophones


def test_cycle_alternates_over_the_text():
    seen = Counter()
    picks = [sito.choose_item((5, 9), "cycle", "ee", k, seen) for k in range(2)] + [sito.choose_item((5, 9), "cycle", "e", 0, seen)]
    assert picks == [5, 9, 5]
    assert sito.choose_item((4,), "cycle", "e", 0, seen) == 4


def test_prev_and_pos_follow_their_state():
    seen = Counter()
    assert sito.choose_item((5, 9), "prev", "ae", 1, seen) == 5
    assert sito.choose_item((5, 9), "prev", "be", 1, seen) == 9
    assert sito.choose_item((5, 9), "prev", "ea", 0, seen) == 5
    assert [sito.choose_item((1, 2, 3), "pos", "eee", k, seen) for k in range(3)] == [1, 2, 3]
    assert [sito.choose_item((1, 2), "pos", "eeee", k, seen) for k in range(4)] == [1, 2, 2, 1]
    assert not seen


class TranscriptionPieces(sito.Pieces):
    """The pieces cut as the sieve cut them up to v2: the glyphs of the transcription, nothing converted."""

    def glyphs(self, item: int, turn) -> tuple[str, ...] | None:
        piece = self.wheel.run(self.prog, item, turn)
        return tuple(GLYPHS.findall(piece)) if piece else None


@pytest.mark.integration
def test_one_homophone_is_the_plain_sieve_and_v3_only_converts_it(wheel_and_plain):
    """
    The enciphered text of k2 below proj_below (seed 7, key by use) cut as before v3 still has the hash it had
    before homophones (713da538...), and the text of v3 is exactly that text in the alphabet of the wheel: the
    hash of v3 changed (bbaa24d0...) by the conversion and nothing else. The words are joined before converting
    because v2 cut a numbered sign (@171;) into five glyphs, and v3 keeps it as one.
    """
    wheel, _, _ = wheel_and_plain
    texts = []
    for pieces in (TranscriptionPieces, sito.Pieces):
        rng = random.Random(7)
        plain = sito.plain_words(Language("ofr", "medieval"), 3000, rng)
        prog = sito.parse_program("k2 below proj_below")
        key = sito.keys_for(wheel, prog, plain, 2, rng)[-1]
        texts.append(sito.encipher(wheel, prog, sito.CUTS["23"], plain, key, rng, pieces=pieces(wheel, prog)))
    before, now = texts
    assert hashlib.sha256(repr(before).encode()).hexdigest() == "713da53858cd8de73a3fda7ca099fa0ad7e34a5e8cb6ab545cf8b158ad982bdc"
    assert now == [[[canon.wheel_glyphs("".join(w)) for w in line] for line in paragraph] for paragraph in before]
    assert hashlib.sha256(repr(now).encode()).hexdigest() == "bbaa24d0070d72409ecbdff85fdf22f4b675278f249b5985a957523c53c2fc68"


def test_homophones_need_a_tag(monkeypatch):
    monkeypatch.setattr(sys, "argv", ["lamac_sito.py", "--homophones", "2"])
    with pytest.raises(SystemExit):
        sito.parse_args()
    monkeypatch.setattr(sys, "argv", ["lamac_sito.py", "--homophones", "2", "--choose", "prev", "--tag", "h2prev"])
    assert (sito.parse_args().homophones, sito.parse_args().choose) == (2, "prev")


TRANSCRIPTION_ONLY = {"ch", "t", "f", "ckh", "cth", "cph", "cfh", "ii", "iii", "iiii", "g", "c", "h"}


@pytest.mark.integration
def test_manuscript_and_cipher_are_in_one_alphabet(wheel_and_plain):
    """Before v3 the book was in the alphabet of the transcription (ch, merged sh -> ch) and the cipher in the wheel's (e e, sh, t)."""
    wheel, plain, _ = wheel_and_plain
    ref = sito.manuscript_reference(3000)
    book_glyphs = {g for paragraph in ref.text for line in paragraph for w in line for g in w}
    assert not book_glyphs & TRANSCRIPTION_ONLY
    assert {"e", "sh", "k", "p", "i"} <= book_glyphs
    assert all(not set(w) & TRANSCRIPTION_ONLY for w in ref.known)
    prog = sito.parse_program("k1 below sign + facing facing whole")
    for key in sito.keys_for(wheel, prog, plain, 1, random.Random(3)):
        text = sito.encipher(wheel, prog, sito.CUTS["23+12"], plain, key, random.Random(3))
        assert not {g for paragraph in text for line in paragraph for w in line for g in w} & TRANSCRIPTION_ONLY
    assert len(metrics.inside(metrics.measured(ref.text, ref.known), ref.bounds)) == len(ref.bounds), "B falls inside its own ranges remade in the new alphabet"


def test_the_mark_of_the_measures_is_on_the_job_and_the_checkpoint(monkeypatch):
    assert queue.SIEVE_MEASURE_MARK == sito.MEASURE_MARK == f"_m{sito.RECORD_VERSION}"
    assert queue.job_name(["sito:", "--shard", "2", "--shards", "600", "--lang", "ofr", "--cuts", "23", "--tag", "v2"]).endswith("_v2" + sito.MEASURE_MARK)
    monkeypatch.setattr(sys, "argv", ["lamac_sito.py", "--checkpoint", "checkpoints/sito_0of600_ofr_c23_v2.json"])
    with pytest.raises(SystemExit):
        sito.parse_args()
    monkeypatch.setattr(sys, "argv", ["lamac_sito.py", "--checkpoint", f"checkpoints/sito_0of600_ofr_c23_v2{sito.MEASURE_MARK}.json"])
    assert sito.parse_args().bench == "tee"


def test_a_reading_of_sh_needs_a_tag_naming_it(monkeypatch):
    for tag in (None, "shs", "tee", "shr_tee"):
        monkeypatch.setattr(sys, "argv", ["lamac_sito.py", "--sh", "s"] + (["--tag", tag] if tag else []))
        with pytest.raises(SystemExit):
            sito.parse_args()
    monkeypatch.setattr(sys, "argv", ["lamac_sito.py", "--sh", "s", "--bench", "ete", "--tag", "shs_ete"])
    assert sito.sh_reading(sito.parse_args()) == "s"
    monkeypatch.setattr(sys, "argv", ["lamac_sito.py"])
    assert sito.sh_reading(sito.parse_args()) is None
    base = ["sito:", "--shard", "0", "--shards", "20", "--lang", "latin", "--cuts", "23", "--sh", "s", "--bench", "ete", "--tag", "shs_ete"]
    assert queue.job_name(base) == f"sito_0of20_latin_c23_shs_ete{sito.MEASURE_MARK}"


def test_the_wheel_side_reads_sh_as_the_manuscript_does(wheel_and_plain):
    wheel, _, _ = wheel_and_plain
    prog = sito.parse_program("k2 below proj_below")
    assert sito.Pieces(wheel, prog, order="ete", sh="r").cut("shol") == ("e", "r", "e", "o", "l")
    assert sito.Pieces(wheel, prog).cut("shol") == ("sh", "o", "l")


@pytest.mark.integration
def test_the_book_in_a_reading_of_sh_has_no_sh_left():
    ref = sito.manuscript_reference(3000, "tee", "s")
    glyphs = {g for paragraph in ref.text for line in paragraph for w in line for g in w}
    assert "sh" not in glyphs and "sh" in {g for paragraph in sito.manuscript_reference(3000).text for line in paragraph for w in line for g in w}


@pytest.mark.integration
def test_the_plant_is_found_first_with_sh_read_as_a_bench(tmp_path, monkeypatch, capsys):
    lines = sito.DATA.joinpath("wheel_programs_list_v1_nad_nulou.jsonl").read_text().splitlines()[:5]
    programs = tmp_path / "five.jsonl"
    programs.write_text("\n".join(lines) + "\n")
    monkeypatch.setattr(sys, "argv", ["lamac_sito.py", "--plant", "k2 below proj_below", "--programs", str(programs), "--lang", "latin", "--words", "1500", "--keys", "1", "--sh", "s", "--bench", "tee", "--tag", "shs_tee"])
    sito.main()
    out = capsys.readouterr().out
    assert "sh s" in out
    assert out.strip().splitlines()[-1].startswith("PLANT k2 below proj_below: FOUND, rank 1 of ")
