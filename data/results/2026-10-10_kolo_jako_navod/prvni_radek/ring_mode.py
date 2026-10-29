"""
Do the two marks of a first line go together in rings of text? Circles of the book with 15 words and more
(f57v left out) split by their share of p and f among plain tall signs; in each group the share of sh among the
words that begin with a bench. Then the wheel f57v itself, ring by ring. Raw EVA.
Run from data/ with PYTHONPATH=../scripts.
"""

from __future__ import annotations

import json
import label_pages
from pathlib import Path
from collections import Counter

PACK = Path(__file__).resolve().parents[2] / "isolog" / "pack.json"


def main() -> None:
    pages = label_pages.read()
    groups = {"p+f share 0.19 and more": Counter(), "p+f share under 0.19": Counter()}
    for name, page in pages.items():
        if name == "f57v":
            continue
        for line in page.lines:
            if not line.kind.startswith("C") or len(line.words) < 15:
                continue
            c = Counter()
            for word in line.words:
                for g in word:
                    if g in "ptkf" and len(g) == 1:
                        c[g] += 1
                if word[0] in ("ch", "sh"):
                    c["start_" + word[0]] += 1
            share = (c["p"] + c["f"]) / max(1, c["p"] + c["f"] + c["t"] + c["k"])
            group = groups["p+f share 0.19 and more" if share >= 0.19 else "p+f share under 0.19"]
            group.update(c)
            group["rings"] += 1
    for label, c in groups.items():
        total = c["start_ch"] + c["start_sh"]
        print(f"{label}: {c['rings']} rings; words that begin with a bench {total}, with sh {c['start_sh']} ({c['start_sh'] / max(1, total):.2f}); p {c['p']} f {c['f']} t {c['t']} k {c['k']}")

    pack = json.loads(PACK.read_text())
    print("\nwheel f57v:")
    for ring in ("ring1", "ring3", "ring4"):
        words = [item["text"] for item in pack[ring] if item["kind"] == "word"]
        sh = [w for w in words if w.startswith("sh")]
        ch = [w for w in words if w.startswith("ch")]
        tall = Counter(g for w in words for g in w if g in "ptkf")
        print(f"   {ring}: begin with sh {sh}, with ch {ch}; p {tall['p']} f {tall['f']} t {tall['t']} k {tall['k']}")


if __name__ == "__main__":
    main()
