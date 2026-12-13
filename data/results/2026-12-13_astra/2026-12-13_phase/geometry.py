"""Audit the index calibration and sensitivity of the one-disc cycle."""

from loops import Discs, cut, layout, outcomes, pieces


def main():
    d = Discs.drawn()
    for k in (3, 4):
        angle = d.dial_angle(f"v{k}")
        idx = int(abs((d.place_angles - angle + 180) % 360 - 180).argmin())
        print(k, angle, idx, d.place_angles[idx])
    print("outer zero", d.place_angles[0], "qo", d.place_angles[53])
    for offset in (-1, -0.5, -0.25, -0.1, -0.05, 0, 0.05, 0.1, 0.25, 0.5, 1):
        wheel = Discs.drawn()
        wheel.place_angles = (d.place_angles + offset) % 360
        rings = layout(wheel, cut.UNIT, True)
        text = []
        for delta in [16, 0, 8, 11, 11, 66, 58]:
            h = rings[1][(delta - 32) % 68][0]
            text.append(h + rings[4][delta][int(bool(h))] or "-")
        cycles = [
            (k, p) for k in (3, 4) for p in range(68) if outcomes(pieces(rings, k, p), "qokeedy") & {0, 17, 34, 51}
        ]
        print(offset, " ".join(text), cycles)


if __name__ == "__main__":
    main()
