"""Public pool summaries count collected names and exclude notes and private fields."""

import csv
import json

import pytest
from tools.machine_pool import snapshot


def test_receipts_by_family(tmp_path, capsys):
    log = tmp_path / "input.jsonl"
    output = tmp_path / "summary.tsv"
    entries = [
        {"name": "bench_sieve_0001", "collected": "2026-11-18T02:00:00", "host": "hidden_one"},
        {"name": "dial_sweep_0000", "collected": "2026-11-13T04:30:00", "status": "hidden_status"},
        {"name": "bench_sieve_0001", "collected": "2026-11-17T22:00:00", "host": "hidden_two"},
        {"name": "bench_sieve_0002", "receipt": "hidden_receipt", "note": "hidden_note"},
    ]
    log.write_text("".join(json.dumps(row) + "\n" for row in entries))
    snapshot(log, output)
    assert "receipts 3 names 2 notes excluded 1" in capsys.readouterr().out
    with output.open() as stream:
        rows = list(csv.DictReader(stream, delimiter="\t"))
    active = {
        row["family"]: (row["receipts"], row["distinct_names"], row["first_collected"], row["last_collected"])
        for row in rows
        if int(row["receipts"])
    }
    assert active == {
        "bench_sieve": ("2", "1", "2026-11-17", "2026-11-18"),
        "dial_sweep": ("1", "1", "2026-11-13", "2026-11-13"),
    }
    text = output.read_text()
    assert "hidden_" not in text
    assert all(row["name"] not in text for row in entries)


def test_unknown_name_leaves_output_intact(tmp_path):
    log = tmp_path / "input.jsonl"
    output = tmp_path / "summary.tsv"
    output.write_text("previous summary")
    log.write_text(json.dumps({"name": "unknown-example-for-test", "collected": "2026-12-01"}))
    with pytest.raises(ValueError, match="registry coverage"):
        snapshot(log, output)
    assert output.read_text() == "previous summary"
