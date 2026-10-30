"""
The small data box.sources needs and the pool's data bundle does not carry travel in the code bundle, under
scripts/box/sources/data/ (paths.BUNDLED). papir_prepis.txt stays in the root of the repo as his truth; its copy
there must be the same bytes. When this fails after he has changed papir_prepis.txt, renew the copy:

    PYTHONPATH=scripts ~/voynich_venv/bin/python3 -m box.sources f66r copy
"""

import json
import hashlib

from box.sources import f66r
from box.sources import paths
from pool import lamac_bootstrap


def test_the_paper_copy_is_the_original_byte_for_byte():
    raw = paths.PAPER.read_bytes()
    copy = json.loads(paths.PAPER_COPY.read_text(encoding="utf-8"))
    renew = "papir_prepis.txt and its copy parted; renew it: PYTHONPATH=scripts ~/voynich_venv/bin/python3 -m box.sources f66r copy"
    assert copy["sha256"] == hashlib.sha256(raw).hexdigest(), renew
    assert copy["text"].encode("utf-8") == raw, renew
    assert copy["source"] == paths.relative(paths.PAPER)


def test_f66r_reads_the_copy_where_the_original_is_not(monkeypatch, tmp_path):
    here = f66r.blocks()
    _, original = f66r.paper_text()

    monkeypatch.setattr(paths, "PAPER", tmp_path / "papir_prepis.txt")
    _, copy = f66r.paper_text()
    assert f66r.blocks() == here
    assert [[w.variants for w in line] for line in f66r.lines("paper")] == [[w.variants for w in line] for line in f66r.paper_lines()]
    assert original.name == "papir_prepis.txt"
    assert copy.name == "scripts/box/sources/data/papir_prepis.json"
    assert copy.sha256 == original.sha256
    assert "exact copy of papir_prepis.txt" in copy.note


def test_the_glyph_angles_live_only_in_the_code_bundle():
    assert paths.GLYPH_ANGLES.is_relative_to(paths.BUNDLED)
    assert not (paths.DATA / paths.GLYPH_ANGLES.name).exists()


def test_every_bundled_file_is_one_the_runner_unpacks():
    found = [path.relative_to(paths.SCRIPTS).as_posix() for path in sorted(paths.BUNDLED.rglob("*")) if path.is_file()]
    assert set(found) >= {"box/sources/data/papir_prepis.json", "box/sources/data/f57v_glyph_angles.tsv"}
    assert [name for name in found if not lamac_bootstrap.is_bundle_path(name)] == []
    assert set(found) <= {lamac_bootstrap.bundle_name(path, paths.SCRIPTS) for path in lamac_bootstrap.code_files(paths.SCRIPTS)}
