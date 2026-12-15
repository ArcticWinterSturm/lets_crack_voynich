"""Call JF10R's MIT-licensed G9 directly, without writing to that checkout."""

from collections import defaultdict
from pathlib import Path
import copy
import hashlib
import json
import os
import random
import subprocess
import sys

REV = "695b2a4eb6bd04c2026e54ae8028bcd301228eb8"
os.environ["CUDA_VISIBLE_DEVICES"] = ""
sys.dont_write_bytecode = True


def layout(pages):
    return [
        (
            p["page"],
            [(len(x["words"]), x["break_after"], x["is_para_start"], x["is_para_end"]) for x in p["lines"]],
        )
        for p in pages
    ]


def store(out, name, pages, ref):
    assert layout(pages) == ref
    words = [w for p in pages for line in p["lines"] for w in line["words"]]
    assert len(words) == 23076 and all(w and not any(c.isspace() for c in w) for w in words)
    data = json.dumps(pages, ensure_ascii=True, sort_keys=True, separators=(",", ":")).encode()
    (out / (name + ".json")).write_bytes(data)
    print(name, len(words), len(set(words)), hashlib.sha256(data).hexdigest(), flush=True)


def main(src, out):
    assert os.environ["PYTHONHASHSEED"] == "0"
    assert subprocess.check_output(["git", "-C", str(src), "rev-parse", "HEAD"], text=True).strip() == REV
    subprocess.run(
        ["git", "-C", str(src), "diff", "--quiet", "HEAD", "--", "src", "experiments", "LICENSE"], check=True
    )
    assert (src / "LICENSE").read_bytes() == Path(__file__).with_name("LICENSE-JF10R.txt").read_bytes()
    sys.path.insert(0, str(src))
    import numpy as np
    import torch

    torch.set_num_threads(1)
    import src.voynich_lib as lib
    from src.voynich_novel_algos import simulate_g9_pseudoling, train_g9_pseudoling_even, get_device
    from experiments.exp04_bimodal_scribe_benchmark import extract_subcorpus_layout

    assert get_device().type == "cpu"
    print("G9", REV, "CPU", sys.version.split()[0], np.__version__, torch.__version__)
    lib.ZL_PATH = Path("ZL3b-n.txt")
    lib.TOKENS_TSV_PATH = Path("corpus/tokens.tsv")
    for path in (lib.ZL_PATH, lib.TOKENS_TSV_PATH):
        print(path, hashlib.sha256(path.read_bytes()).hexdigest())
    even, odd = extract_subcorpus_layout(lib.load_ivtff(lib.ZL_PATH), "B")
    assert len(even) == 42 and len(odd) == 41
    pages = [p for pair in zip(even, odd) for p in pair] + even[-1:]
    ref = layout(pages)
    assert len({p["page"] for p in pages}) == 83 and sum(len(p["lines"]) for p in pages) == 2478
    fit = {p["page"] for p in even}
    stems = defaultdict(list)
    for r in lib.load_tokens_tsv("standing_stem"):
        if r["page"] in fit:
            stems[r["page"]].extend(r["layer"].split())
    print("stem training pages", len(stems), "tokens", sum(map(len, stems.values())))
    store(out, "real", pages, ref)
    random.seed(2026)
    np.random.seed(2026)
    torch.manual_seed(2026)
    model = train_g9_pseudoling_even(even, stems, seed=2026)
    blank = copy.deepcopy(pages)
    for p in blank:
        for ln in p["lines"]:
            ln["words"] = [""] * len(ln["words"])
    for beta in (0.0, 0.5):
        for seed in range(52901, 52909):

            def simulate(p):
                return simulate_g9_pseudoling(
                    p, model, random.Random(seed), reset_each_line=True, seam_beta=beta
                )

            result = simulate(blank)
            if seed == 52901:
                assert result == simulate(pages)
                print("blank layout matches unmasked at beta", beta)
            store(out, f"b{int(beta*10)}_{seed}", result, ref)


if __name__ == "__main__":
    main(*(Path(x).resolve() for x in sys.argv[1:]))
