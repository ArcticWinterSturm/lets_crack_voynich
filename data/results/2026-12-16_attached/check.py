"""Audit the exported files against the frozen token table and rendered gallery anchors."""
import csv
import html
import re
import sys
from collections import Counter, defaultdict
from pathlib import Path
from urllib.parse import urlsplit

from lines import GLYPHS
from q_marker import tokenize
from tools.site.scans import Scans, read_transliteration, render_locus_line


def table(path):
    with path.open(encoding="utf-8", newline="") as stream:
        return list(csv.DictReader(stream, delimiter="," if path.suffix == ".csv" else "\t"))


def audit(root):
    starts = table(root/"starts.tsv")
    hits = table(root/"attached.csv")
    paras = table(root/"paragraphs.csv")
    assert len(starts) == 4174 and len({r["location"] for r in starts}) == len(starts)
    assert hits == [r for r in starts if r["a21"] == "1"]
    assert paras == [r for r in hits if r["scope"] == "paragraph"]
    assert len(hits) == 1125 and len(paras) == 324
    original = [t for t in table(Path("corpus/tokens.tsv")) if t["kind"] == "P"]
    keyed = {f'{t["page"]}.{t["locus"]}.{t["place"]}': t for t in original}
    assert [r["location"] for r in hits] == [k for k, t in keyed.items() if t["letter"] != "-"]
    assert [r["location"] for r in starts if r["place"] == "1"] == [k for k, t in keyed.items() if t["place"] == "1"]
    a_inside = Counter(t["written"] for t in original if t["place"] != "1" and t["noise"] == "-")
    clean = defaultdict(list)
    for k, t in keyed.items():
        if "?" not in t["written"]:
            clean[k.rsplit(".", 1)[0]].append(k)
    e_inside = Counter(keyed[k]["written"] for line in clean.values() for k in line[1:])
    assert [r["location"] for r in starts if r["e14_eligible"] == "1"] == [line[0] for line in clean.values()]
    gallery = Scans()
    links = {}
    for page, lines in read_transliteration().items():
        scan = gallery.scan_of(page)
        if scan:
            for line in lines:
                rendered = render_locus_line(line, set())
                for key, raw in re.findall(r'<span class="word" id="([^"]+)">([^<]+)</span>', rendered):
                    links[key] = ("/site/g/i/"+scan+".html", html.unescape(raw))

    def verify_link(url, key, written):
        parsed = urlsplit(url)
        path, raw = links[key]
        assert parsed.scheme == "https" and parsed.netloc == "voynich.rfox.eu"
        assert parsed.fragment == key and parsed.path == path and tokenize(raw) == [written]
        return raw

    for r in starts:
        t = keyed[r["location"]]
        assert (r["word"], r["a21_tag"], r["a21_stem"]) == (t["written"], t["letter"], t["stem"])
        assert r["before"] == t["before"] and r["after"] == t["after"]
        assert r["raw_word"] == verify_link(r["gallery"], r["location"], r["word"])
        word, rest = r["word"], r["rest"]
        assert r["first_glyph"]+rest == word
        assert int(r["a21_word_inside"]) == a_inside[word] and int(r["a21_rest_inside"]) == a_inside[rest]
        assert int(r["e14_word_inside"]) == e_inside[word] and int(r["e14_rest_inside"]) == e_inside[rest]
        e14 = (r["e14_eligible"] == "1" and len(GLYPHS.findall(word)) > 2
               and e_inside[rest] >= 3 and e_inside[rest] > e_inside[word])
        assert (r["e14"] == "1") == e14
        assert r["rule"] == "+".join(k.upper() for k in ("a21", "e14") if r[k] == "1")
        if r["rule"]:
            assert r["letter"] + r["base"] == word and r["base"] == rest
            k = r["base_example"]
            assert keyed[k]["written"] == rest and int(keyed[k]["place"]) > 1
            if r["base_example_pool"] == "A21":
                assert keyed[k]["noise"] == "-" and t["stem"] == rest
            else:
                assert k in clean[k.rsplit(".", 1)[0]][1:]
            verify_link(r["base_gallery"], k, rest)
        else:
            assert not any(r[k] for k in ("letter", "base", "base_example", "base_gallery"))
    print("All 4130 line starts and 44 shifted E14 positions verified.")
    print("A21 exact token identities and splits verified for all 1125, including 324 paragraph starts.")
    print("E14 decisions, gallery word anchors and standalone examples verified for every record.")


if __name__ == "__main__":
    audit(Path(sys.argv[1]))
