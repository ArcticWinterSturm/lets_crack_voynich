"""Fixed outer wheel, allowing initial k to be read as t in both spellings."""

from motion import Discs, measured, vocabulary
from paired import match
from slots import Slots


def main():
    words = vocabulary()
    pairs = sorted(x for x in words if "qo" + x in words and x.startswith("t"))
    substitutions = ["k" + x[1:] for x in pairs]
    found = match(Slots(measured(Discs.drawn())), substitutions)
    print("matched t bases", len(found), sorted("t" + x[1:] for x in found))
    print("also attested with k", sum(x in words and "qo" + x in words for x in found))


if __name__ == "__main__":
    main()
