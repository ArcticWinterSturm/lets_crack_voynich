"""
One search of the geometric read-back over its machines: the result (SearchResult), the tolerance of a reading
(TOL, degrees), the checkpoint it writes and pushes (save) and the number format of its tables (fmt).

Taken verbatim from geo_readback.py (wave 1) in phase 1b of the refactor.
"""

from __future__ import annotations

import json
import numpy as np
from pathlib import Path
from dataclasses import field
from dataclasses import dataclass

TOL = 1.0


def save(path: Path, record: dict, push: bool) -> None:
    """The finished record onto the disk, and into the store when it runs as a pool job (as solver_kolo.save)."""
    data = json.dumps(record).encode()
    path.parent.mkdir(parents=True, exist_ok=True)
    tmp = path.with_suffix(".tmp")
    tmp.write_bytes(data)
    tmp.replace(path)
    if push:
        from box.job import push_checkpoint_bytes

        push_checkpoint_bytes(path.stem, data, force=True)


@dataclass
class SearchResult:
    wheel: str
    scores: np.ndarray
    read: np.ndarray
    seconds: float
    languages: list = field(default_factory=list)


def fmt(value) -> str:
    return f"{value:.3f}" if isinstance(value, float) else str(value)
