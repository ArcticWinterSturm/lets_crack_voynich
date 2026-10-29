"""
Does the held-out score need the settings, the wheel, or this leaf?

1. more draws for the protocol nulls, and null (a) dealt per line against per pair;
2. no settings: all lines of a block at one common turn; random turns per line; the same ring3 word in a column;
3. the texts replaced: lines of f66r from other blocks, and neighbouring lines of other pages, under the real settings.
"""

from __future__ import annotations

import re
import sys
import copy
import random
import core
import nulls
from pathlib import Path

ZL = Path("/home/bystrousak/media/syncthing/syncthing/public/tmp/voynich/data/ZL3b-n.txt")
PAGE = re.compile(r"^<(f\w+)>\s+<!(.*)>")
LOCUS = re.compile(r"^<(f\w+)\.(\d+),(.)(.)(.)>\s*(.*)$")
VAR = re.compile(r"\$(\w)=(\w)")


def flush(*parts) -> None:
    print(*parts)
    sys.stdout.flush()


def share_of(real: dict, draws: list[dict]) -> str:
    return nulls.share(real, draws)


def per_pair_columns(wheel: core.Wheel, blocks: list[dict], draws: int, seed: int) -> float:
    """
    Null (a) as the cracker ran it: the later line of every pair dealt on its own, pairs of one block independent.
    """
    real = core.score_blocks(wheel, blocks)
    rng = random.Random(seed)
    high = 0
    for _ in range(draws):
        total = 0.0
        for pair in real["detail"]:
            one, other = pair["read"]
            dealt = list(other)
            rng.shuffle(dealt)
            agree, expected, _ = core.pair_counts(one, dealt)
            total += agree - expected
        high += total >= real["excess"] - 1e-9
    return high / draws


def precise(blocks: list[dict], draws: int) -> None:
    wheel = core.Wheel()
    real = core.score_blocks(wheel, blocks)
    flush(f"== protocol nulls with {draws} draws; real: agree {real['agree']}, excess {real['excess']:.3f}")
    rng = random.Random(101)
    flush("  (a) columns, every line dealt once (pairs of a block stay tied):", share_of(real, [core.score_blocks(wheel, nulls.columns_dealt(blocks, rng)) for _ in range(draws)]))
    flush(f"  (a) columns, every pair dealt on its own (as the cracker): excess>= {per_pair_columns(wheel, blocks, draws, 102):.4f}")
    rng = random.Random(103)
    flush("  (b) signs dealt among the lines of the held-out set:", share_of(real, [core.score_blocks(wheel, nulls.signs_dealt(blocks, rng)) for _ in range(draws)]))
    rng = random.Random(104)
    pool = [line["sign"] for line in core.project_lines()]
    found = []
    for _ in range(draws):
        rng.shuffle(pool)
        dealt = copy.deepcopy(blocks)
        at = 0
        for block in dealt:
            for line in block["lines"]:
                line["sign"] = pool[at]
                at += 1
        found.append(core.score_blocks(wheel, dealt))
    flush("  (b) signs of the whole leaf dealt, held-out lines take the first of them:", share_of(real, found))
    rng = random.Random(105)
    flush("  (c) ring3 dealt:", share_of(real, [core.score_blocks(core.Wheel(ring3=nulls.ring_dealt(core.PACK["ring3"], rng)), blocks) for _ in range(draws)]))
    rng = random.Random(106)
    flush("  (c) ring3, ring4 and the 17 row signs dealt:", share_of(real, [core.score_blocks(core.Wheel(ring3=nulls.ring_dealt(core.PACK["ring3"], rng), ring4=nulls.ring_dealt(core.PACK["ring4"], rng), row=row_dealt(rng)), blocks) for _ in range(draws)]))


def row_dealt(rng: random.Random) -> list[dict]:
    signs = [cell["sign"] for cell in core.PACK["row"][:17]]
    order = list(range(17))
    rng.shuffle(order)
    return [{**cell, "sign": signs[order[cell["place"]]]} for cell in core.PACK["row"]]


def real_turns(wheel: core.Wheel, blocks: list[dict]) -> dict:
    return {number: core.turns_of(wheel, [line["sign"] for line in block["lines"]]) for number, block in enumerate(blocks)}


def no_settings(blocks: list[dict], draws: int) -> None:
    wheel = core.Wheel()
    real = core.score_blocks(wheel, blocks)
    turns = real_turns(wheel, blocks)
    readable = {number: [turn is not None and bool(line["columns"]) for turn, line in zip(turns[number], block["lines"])] for number, block in enumerate(blocks)}
    flush(f"== settings taken away (the same six pairs of lines); real: agree {real['agree']}, excess {real['excess']:.3f}")

    found = []
    for step in range(720):
        common = step / 2
        found.append(core.score_blocks(wheel, blocks, {number: [common if ok else None for ok in readable[number]] for number in readable}))
    flush(f"  one common turn for every line, all 720 half-degree turns: mean agree {sum(one['agree'] for one in found) / 720:.2f}, mean excess {sum(one['excess'] for one in found) / 720:.2f}; agree>= {real['agree']} at {sum(one['agree'] >= real['agree'] for one in found) / 720:.3f} of the turns, excess>= real at {sum(one['excess'] >= real['excess'] - 1e-9 for one in found) / 720:.3f}")

    rng = random.Random(201)
    found = [core.score_blocks(wheel, blocks, {number: [rng.uniform(0, 360) if ok else None for ok in readable[number]] for number in readable}) for _ in range(draws)]
    flush("  a random turn for every line:", share_of(real, found))

    rng = random.Random(202)
    found = []
    for _ in range(draws):
        dealt = {}
        for number in readable:
            common = rng.uniform(0, 360)
            dealt[number] = [common if ok else None for ok in readable[number]]
        found.append(core.score_blocks(wheel, blocks, dealt))
    flush("  a random turn for every block, the same for its lines:", share_of(real, found))

    rng = random.Random(203)
    found = []
    for _ in range(draws):
        dealt = {}
        for number in readable:
            shift = rng.uniform(0, 360)
            dealt[number] = [(turn + shift) % 360 if ok else None for ok, turn in zip(readable[number], turns[number])]
        found.append(core.score_blocks(wheel, blocks, dealt))
    flush("  real differences between the turns of a block kept, the block as a whole turned at random:", share_of(real, found))

    same, expected, columns = 0, 0.0, 0
    for number, block in enumerate(blocks):
        lines = [line for line, ok in zip(block["lines"], readable[number]) if ok]
        named = [[(wheel.best_word(column) or {}).get("text") for column in line["columns"]] for line in lines]
        for first in range(len(named)):
            for second in range(first + 1, len(named)):
                agree, mean, width = core.pair_counts(named[first], named[second])
                same, expected, columns = same + agree, expected + mean, columns + width
    flush(f"  no wheel at all, both words of a column taken for the same ring3 word: {same} of {columns} columns, expected {expected:.2f}, excess {same - expected:.2f}")


def other_blocks(blocks: list[dict], draws: int) -> None:
    """
    The real settings stay with their places; the texts are lines of f66r dealt among the places.
    """
    wheel = core.Wheel()
    real = core.score_blocks(wheel, blocks)
    turns = real_turns(wheel, blocks)
    flush(f"== texts replaced under the real settings; real: agree {real['agree']}, excess {real['excess']:.3f}")
    for name, pool in (("the nine lines that are read, dealt among their nine places", None), ("lines of the whole leaf (project reading)", [line["columns"] for line in core.project_lines() if line["columns"]])):
        rng = random.Random(301)
        found = []
        for _ in range(draws):
            dealt = copy.deepcopy(blocks)
            places = [line for number, block in enumerate(dealt) for line, turn in zip(block["lines"], turns[number]) if turn is not None and line["columns"] and sum(other is not None and bool(mate["columns"]) for other, mate in zip(turns[number], block["lines"])) > 1]
            texts = [line["columns"] for line in places] if pool is None else rng.sample(pool, len(places))
            rng.shuffle(texts)
            for line, text in zip(places, texts):
                line["columns"] = list(text)
            found.append(core.score_blocks(wheel, dealt, turns))
        flush(f"  {name}:", share_of(real, found))


def pages() -> list[dict]:
    """
    Paragraph text of every page of the transliteration: [{page, language, paragraphs: [[words of a line]]}].
    """
    found: list[dict] = []
    open_paragraph = False
    for raw in ZL.read_text(encoding="latin-1").splitlines():
        header = PAGE.match(raw)
        if header:
            found.append({"page": header.group(1), "language": dict(VAR.findall(header.group(2))).get("L"), "paragraphs": []})
            open_paragraph = False
            continue

        locus = LOCUS.match(raw)
        if not locus or locus.group(4) != "P" or not found:
            continue

        text = locus.group(6)
        words = words_of(text)
        if "<%>" in text or locus.group(3) in "@*" or not open_paragraph:
            found[-1]["paragraphs"].append([])
            open_paragraph = True
        if words:
            found[-1]["paragraphs"][-1].append(words)
        if "<$>" in text:
            open_paragraph = False
    return found


def words_of(text: str) -> list[str]:
    """
    Words as the pack reads f66r: cut at '.', an uncertain space ',' joined, the first of two readings taken.
    """
    text = re.sub(r"<![^>]*>", "", text)
    text = text.replace("<->", ".").replace("<~>", ".")
    text = re.sub(r"<[^>]*>", "", text)
    text = re.sub(r"\[([^:\]]*)(?::[^\]]*)*\]", r"\1", text)
    text = re.sub(r"@\d+;", "?", text)
    text = text.replace("{", "").replace("}", "").replace("'", "").replace(",", "")
    return [word for word in text.split(".") if word and "?" not in word]


def other_pages(blocks: list[dict], draws: int) -> None:
    """
    The real settings and line lengths; the texts are neighbouring lines of one paragraph of other pages.
    """
    wheel = core.Wheel()
    real = core.score_blocks(wheel, blocks)
    turns = real_turns(wheel, blocks)
    shape = []
    for number, block in enumerate(blocks):
        kept = [(len(line["columns"]), turn) for line, turn in zip(block["lines"], turns[number]) if turn is not None and line["columns"]]
        if len(kept) > 1:
            shape.append(kept)
    flush("== neighbouring lines of other pages under the real settings; shape of the readable blocks (words, turn):", [[(count, round(turn, 1)) for count, turn in one] for one in shape])
    everything = [page for page in pages() if page["page"] != "f66r"]
    check = [page for page in pages() if page["page"] == "f66r"][0]
    flush("  check of my reading of f66r against the pack:", sum(len(paragraph) for paragraph in check["paragraphs"]), "lines in", len(check["paragraphs"]), "paragraphs; line f66r.64 =", check["paragraphs"][2][1])
    for name, chosen in (("language B, all pages but f66r", [page for page in everything if page["language"] == "B"]), ("language A", [page for page in everything if page["language"] == "A"])):
        runs = {2: [], 3: []}
        for page in chosen:
            for paragraph in page["paragraphs"]:
                for size in (2, 3):
                    runs[size] += [paragraph[at : at + size] for at in range(len(paragraph) - size + 1)]
        fitting = [[run for run in runs[len(one)] if all(len(line) >= count for line, (count, _) in zip(run, one))] for one in shape]
        rng = random.Random(401)
        found = []
        for _ in range(draws):
            made = []
            for one, pool in zip(shape, fitting):
                run = rng.choice(pool)
                made.append({"name": "x", "lines": [{"sign": "", "columns": line[:count], "locus": ""} for line, (count, _) in zip(run, one)]})
            found.append(core.score_blocks(wheel, made, {number: [turn for _, turn in one] for number, one in enumerate(shape)}))
        flush(f"  {name} ({len(chosen)} pages, {len(runs[2])} pairs and {len(runs[3])} triples of neighbouring lines, long enough for the four blocks: {[len(pool) for pool in fitting]}):", share_of(real, found))


if __name__ == "__main__":
    held = core.project_only_blocks()
    draws = int(sys.argv[1]) if len(sys.argv) > 1 else 10000
    precise(held, draws)
    no_settings(held, draws)
    other_blocks(held, draws)
    other_pages(held, draws)
