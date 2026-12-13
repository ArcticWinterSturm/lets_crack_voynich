"""One base disc per input, reverse the decision in selected quarters."""

from delta_lines import ALL, TRAIN, Difference, Discs, blocks, cut, fragments, layout, merge, run


def main():
    rows = dict(fragments())
    for runs in [True, False]:
        rings = layout(Discs.drawn(), cut.UNIT, runs)
        for shift in range(68):
            r = Difference(rings, shift)
            # Ignore all disc rules when filtering impossible settings.
            if not all(
                r.repeat(w, 3 if w not in TRAIN[-2:] else 2)
                for w in ["ytaiin", "qokeey", "qokeedy", "okaiin", "chol", "qokedy", "sheol", "qokchy"]
            ):
                continue
            for flip in range(0, 16, 2):
                r = Difference(rings, shift, flip=flip)
                m = ALL
                out = []
                for l in ["f86v3.3", "f108v.40", "f75r.38", "f77r.42", "f77r.29"]:
                    if m:
                        m = run(r, blocks(rows[l]), dict.fromkeys(r.start, m))[0]
                    out.append(m.bit_count())
                for w in ["qokchy", "okaiin", "chol", "sheol", "qokedy"]:
                    if m:
                        m &= merge(r.repeat(w, 2 if w == "qokchy" else 3))
                    out.append(m.bit_count())
                print(int(runs), shift, flip, *out, flush=True)


if __name__ == "__main__":
    main()
