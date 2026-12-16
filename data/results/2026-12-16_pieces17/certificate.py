"""Export the two original B dual vectors using the frozen LP path. No new fit choices."""
from pathlib import Path
import sys
import bounds as m

root = Path(sys.argv[1])
original = m.linprog


def capture(*args, **kw):
    global dual
    res = original(*args, **kw)
    dual = [max(0, round(-float(v) * m.SCALE)) for v in res.ineqlin.marginals]
    return res


m.linprog = capture
name, inv, panels, _ = next(m.b.inputs(root, "target"))
assert name == "real"
code = m.pieces(inv)
groups = m.problem(code, m.Counter(panels[0]))[0]
original_row = m.b.read(root / "target_scores.tsv")[0]
assert original_row["name"] == name
for k in ("any", "rev"):
    budget, _, sha = m.relaxation(code, groups, k == "rev")
    assert str(budget) == original_row[k+"_scaled"] and sha == original_row[k+"_sha"]
    m.b.write(root / ("dual_"+k+".tsv"),
              [dict(row=i, weight=v) for i, v in enumerate(dual) if v])
