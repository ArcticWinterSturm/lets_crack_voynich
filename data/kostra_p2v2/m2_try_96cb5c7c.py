
import sys, time, types, random
from dataclasses import replace
import kostra, kostra_unwind as ku, kostra_alphabet as ka

DEV = {
    "c3whole": dict(ring=2, cut="23", family="copy", out=3, emit="whole", reach="nearest"),
    "c3first1": dict(ring=2, cut="23", family="copy", out=3, emit="first1", reach="nearest"),
    "c4above": dict(ring=2, cut="23", family="copy", out=4, emit="proj_above", reach="nearest"),
    "signs": dict(ring=4, cut="34", family="signs", out=2, emit="sign", reach="nearest"),
    "c4wholenear": dict(ring=2, cut="23", family="copy", out=4, emit="whole", reach="nearest"),
    "c3wholenexto4": dict(ring=2, cut="23", family="copy", out=3, emit="whole", reach="next", read="over4"),
}
BR = [("vword", "none", "overwrite", 1.0), ("vword", "fwd", "overwrite", 1.0), ("vword", "rev", "prepend", 0.8), ("char", "none", "overwrite", 1.0), ("line", "none", "overwrite", 1.0), ("line", "fwd", "prepend", 0.6), ("char", "rev", "overwrite", 0.6), ("line", "rev", "overwrite", 1.0)]
mode, dev, e = sys.argv[1], sys.argv[2], sys.argv[3]
t = time.time()
if mode == "ctl":
    turn, seam, sm, prob = BR[int(sys.argv[4])]
    sk = kostra.Skeleton(**DEV[dev], turn=turn, seam=seam, seam_mode=sm, seam_prob=prob, empty=e == "e1", group="2-4", form="B")
    try:
        c = ku.control_v2(sk)
        print(f"CTL {dev} {e} {turn:<5} {sk.seam_name:<16} k0 {c['k0']:2} {ku.shown(c)} {'PASSED' if c['passed'] else 'FAILED'} power {c['power']:.0%} wrong {c['wrong_steps_bits']} {time.time() - t:.0f}s")
    except ValueError as ex:
        print(f"CTL {dev} {e} {turn} {sk.seam_name}: impossible {ex}")
elif mode == "ms":
    k = int(sys.argv[4])
    sk = kostra.Skeleton(**DEV[dev], turn="vword", step=k, empty=e == "e1", group="2-4", form="B")
    pages = ku.pages_of(sk, ku.MANUSCRIPT_PAGES)
    r = ku.judge_v2(sk, pages)
    print("MS", dev, e, k, repr(r), f"{time.time() - t:.0f}s")
elif mode == "p3":
    sv = kostra.seam_variants()[int(sys.argv[4])]
    branch = kostra.Skeleton(**DEV[dev], turn="vword", seam=sv[0], seam_mode=sv[1], seam_prob=sv[2], empty=e == "e1", group="2-4", form="B")
    c = ka.control(branch, "latin", "coverage")
    print(f"P3 {dev} {e} {branch.seam_name:<16} k0 {c['k0']}: bits even/odd/hands {ka.show(c['real'])} (nulls {' | '.join(ka.show(x) for x in c['nulls'])}), letters right {c['right']:.0%}: {'passed' if c['passed'] else 'FAILED'} {time.time() - t:.0f}s")
