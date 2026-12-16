"""Export the archived ZL A21 and E14 line openings. Run from data/."""
import csv
import sys
from collections import Counter, defaultdict
from pathlib import Path

import corpus
import extra_letter
import page_readings
from lines import GLYPHS
from q_marker import tokenize
from tools.site.scans import TRANSLITERATION_LOCUS, WORD_BREAK, Scans, read_transliteration

GALLERY = "https://voynich.rfox.eu/site/g/i/"
A21 = {"P:p": 182, "P:t": 94, "P:k": 34, "P:f": 14, "L:y": 237, "L:d": 214, "L:t": 157, "L:s": 156, "L:p": 37}
# Pairs of eligible lines and matches in the original extra_letter.read order.
E14 = {"A": [(234, 129), (234, 133), (1089, 585)], "B": [(479, 270), (479, 257), (1520, 821)],
       "-": [(27, 11), (27, 16), (41, 21)]}


def save(path, rows):
    with path.open("w", encoding="utf-8", newline="") as out:
        writer = csv.DictWriter(out, fieldnames=rows[0], delimiter="," if path.suffix == ".csv" else "\t",
                                lineterminator="\n")
        writer.writeheader()
        writer.writerows(rows)


def ref(t):
    return f"{t.page}.{t.locus}"


def location(t):
    return f"{ref(t)}.{t.place}"


def gallery():
    """Use the generator's scan mapping, raw transcription and word boundaries."""
    scans = Scans()
    links, texts, raw_words = {}, {}, {}
    for page, lines in read_transliteration().items():
        name = scans.scan_of(page)
        if name is None:
            continue
        for line in lines:
            key, _, text = TRANSLITERATION_LOCUS.match(line).groups()
            pieces = [s for s in WORD_BREAK.split(text) if s and not WORD_BREAK.fullmatch(s)]
            links[key] = GALLERY+name+".html#"+key
            texts[key] = text
            raw_words[key] = pieces
    return links, texts, raw_words


def comparison_lines():
    """Separate evidence only. Keep the written alternatives and original punctuation."""
    other = {}
    for path in sorted(Path("../remotefox/cteni").glob("f*.txt")):
        status = "registered" if path.stem in page_readings.READ_BY_REMOTEFOX else "file_only"
        for line in path.read_text().splitlines():
            if line.startswith(path.stem+"."):
                key, raw = line.split("\t", 1)
                assert key not in other
                other[key] = (status, raw.partition("#")[0].strip())
    return other


def check_a21(tokens):
    sample = [t for t in tokens if t.noise == "-" and t.length > 1]
    inside = Counter(t.written for t in sample if t.place > 1)
    firsts = Counter(corpus.first_glyph(t.written) for t in sample if t.place > 1)
    for opening, size in [(1, 712), (0, 3319)]:
        group = [t for t in sample if t.place == 1 and t.opens == opening]
        assert len(group) == size
        enriched = corpus.enriched([t.written for t in group], firsts)
        for t in group:
            letter = corpus.letter_of(t.written, enriched, inside)
            assert t.letter == (("P:" if opening else "L:")+letter if letter else "-")
            assert t.stem == t.written[len(letter or ""):]
    assert Counter(t.letter for t in tokens if t.letter != "-") == A21
    return inside


def e14(lines):
    """E14 drops unknown words before numbering the first surviving word."""
    paragraphs = extra_letter.read()
    inside = Counter(w for _, p in paragraphs for line in p for w in line[1:])
    stream = iter(lines)
    decisions, slots = {}, Counter()
    for lang, para in paragraphs:
        for i, original in enumerate(para):
            while True:
                ts = next(stream)
                clean = [t for t in ts if "?" not in t.written and GLYPHS.findall(t.written)]
                if clean:
                    break
            assert [tuple(GLYPHS.findall(t.written)) for t in clean] == original
            w = original[0]
            hit = len(w) > 2 and inside[w[1:]] >= extra_letter.MIN_BASE and inside[w[1:]] > inside[w]
            decisions[ref(clean[0])] = (clean[0].place, i+1, lang or "-", hit)
            slots[lang or "-", min(i, 2), hit] += 1
    assert next(stream, None) is None
    for lang, expected in E14.items():
        for i, (n, hits) in enumerate(expected):
            assert (slots[lang, i, False], slots[lang, i, True]) == (n-hits, hits)
    return decisions, inside


def export(root):
    assert corpus.READING == "zl"
    tokens = [t for t in corpus.tokens() if t.kind == "P"]
    lines = defaultdict(list)
    evidence = defaultdict(list)
    for t in tokens:
        lines[ref(t)].append(t)
        if t.place > 1 and t.noise == "-":
            evidence[t.written].append(t)
    a_counts = check_a21(tokens)
    e_decisions, e_counts = e14(lines.values())
    e_evidence = defaultdict(list)
    for key, ts in lines.items():
        for t in ts[e_decisions[key][0]:]:
            if "?" not in t.written:
                e_evidence[t.written].append(t)
    links, texts, raw_words = gallery()
    rf = comparison_lines()
    for key, ts in lines.items():
        assert [tokenize(piece) for piece in raw_words[key]] == [[t.written] for t in ts], key
    rows = []
    for key, ts in lines.items():
        e_place, para_line, lang, hit = e_decisions[key]
        for j in sorted({1, e_place}):
            t = ts[j-1]
            is_first = j == 1
            is_e = j == e_place
            a = t.letter != "-"
            e = is_e and hit
            glyphs = tuple(GLYPHS.findall(t.written))
            first, rest = glyphs[0], "".join(glyphs[1:])
            if a:
                assert first == t.letter[2:] and rest == t.stem and rest in evidence
            status, alt = rf.get(key, ("", ""))
            pool = evidence if a else e_evidence
            example = None
            if a or e:
                sample = pool[rest]
                assert len(sample) == (a_counts[rest] if a else e_counts[glyphs[1:]])
                example = min(sample, key=lambda x: (x.page != t.page, x.hand != t.hand, x.language != t.language))
            rule = "A21+E14" if a and e else "A21" if a else "E14" if e else ""
            scope = ("paragraph" if t.opens else "line") if is_first else "shifted"
            rows.append({
                "location": location(t), "scope": scope, "word": t.written,
                "letter": first if rule else "", "base": rest if rule else "", "rule": rule,
                "gallery": links[key]+"."+str(j),
                "base_example": location(example) if example else "",
                "base_gallery": links[ref(example)]+"."+str(example.place) if example else "",
                "base_example_pool": "A21" if a else "E14" if e else "",
                "page": t.page, "locus": key, "locus_no": t.locus, "place": j, "reading": "ZL3b-n",
                "hand": t.hand, "language": t.language, "uncertain_after": int(t.after == ","),
                "before": t.before, "after": t.after, "noise": t.noise, "line_words": len(ts),
                "a21_eligible": int(is_first and t.noise == "-" and t.length > 1),
                "a21": int(a), "a21_tag": t.letter, "a21_stem": t.stem,
                "a21_word_inside": a_counts[t.written], "a21_rest_inside": a_counts[rest],
                "e14_eligible": int(is_e), "e14": int(e), "e14_language": lang,
                "e14_para_line": para_line if is_e else "",
                "e14_word_inside": e_counts[glyphs], "e14_rest_inside": e_counts[glyphs[1:]],
                "first_glyph": first, "rest": rest, "raw_word": raw_words[key][j-1],
                "remotefox_status": status, "remotefox_line": alt, "zl_line": texts[key],
            })
    assert len(lines) == len(e_decisions) == 4130
    assert len({r["location"] for r in rows}) == len(rows)
    attached = [r for r in rows if r["a21"]]
    paras = [r for r in attached if r["scope"] == "paragraph"]
    assert len(attached) == 1125 and len(paras) == 324
    for name, group in (("attached.csv", attached), ("paragraphs.csv", paras), ("starts.tsv", rows)):
        save(root/name, group)
        print(name, len(group), "A21", sum(r["a21"] for r in group), "E14", sum(r["e14"] for r in group))
    print("A21", dict(sorted(Counter(r["a21_tag"] for r in attached).items())))
    print("E14 shifted", sum(r["scope"] == "shifted" for r in rows))
    print("E14 by language and position", E14)


if __name__ == "__main__":
    target = Path(sys.argv[1])
    target.mkdir(exist_ok=True, parents=True)
    export(target)
