"""
Split the journal of a workflow run into one file per agent: the returned value as JSON and as plain text
with a heading for every key, for reading.

Run: python split_journal.py <journal.jsonl> <target directory>
"""

from __future__ import annotations

import sys
import json
from pathlib import Path


def main() -> None:
    journal, target = Path(sys.argv[1]), Path(sys.argv[2])
    target.mkdir(parents=True, exist_ok=True)
    labels: dict[str, str] = {}
    for line in journal.read_text().splitlines():
        record = json.loads(line)
        if record["type"] == "started":
            labels[record["agentId"]] = record["label"]
        if record["type"] != "result":
            continue

        name = labels[record["agentId"]].replace(":", "_")
        (target / f"{name}.json").write_text(json.dumps(record["result"], ensure_ascii=False, indent=1))
        text = shown(record["result"], 1)
        (target / f"{name}.txt").write_text(text)
        print(f"{name}: {len(text)} characters")


def shown(value: object, depth: int) -> str:
    if isinstance(value, dict):
        return "\n".join(f"{'#' * depth} {key}\n{shown(item, depth + 1)}\n" for key, item in value.items())
    if isinstance(value, list):
        return "\n".join(f"{'#' * depth} [{place}]\n{shown(item, depth + 1)}\n" for place, item in enumerate(value))
    return str(value)


if __name__ == "__main__":
    main()
