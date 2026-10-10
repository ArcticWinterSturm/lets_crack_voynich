"""
Step 1 of the check of the reading 'dvoji': its table and steps applied mechanically, from my own code.

Asked     Does the same come out as the proposal claims
          (a) on the part it was built on (the first three words of ring 3, f66r.50, f86v5.7),
          (b) on the unseen parts it names (the rest of the three lines, f66r.51, rings 1, 3, 4, f86v6.36,
              f86v6.40), string by string against CLAIMED,
          (c) on the whole book: different written words and different rests per level, both forms, and the
              rows of three rests held in two lines per level.
Beside    The same counts with the place rule as the table states it (paragraph letters only) and with the
          two entries 'edy = ey' and 'every dy = y' reaching anywhere in the word: how much hangs on choices
          the table does not spell out.
Merged    Only what the level says (strip.py).

Run from data/: PYTHONPATH=../scripts:<this folder> uv run --project .. python <this file> > t1_apply_run.txt
"""

from __future__ import annotations

import strip

CLAIMED = {
    "f57v.R3": "N key pchey ches [o] [d] keod [l] [o] lkeol kedN [yf] Nos [s] [y] chedN [k] eky [x] eodal [vo] kchor [sh] kedN al [172] N N kal No [v]",
    "f57v.R1": "[v] aly oeos [vs] [ar] kes [o] [d] oepches [l] [m] os key epo [f] [o] rkedam [sh] pol N dal ky [s] [y] N key chy kals ky pchchy [a] [r] pN al kNoy [v] [r] key Nam kN kal kal [d] [o] [l] chkeal ydas [o] [k] cher N",
    "f66r.50": "N key pchey chap chepchy chdy pches cholpchd kedals",
    "f66r.51": "N chekey kedN kal key key kal key kchd",
    "f86v5.7": "N key pchey por kol kchy pchey chdN pchcphy",
    "f86v6.36": "Nal N kN chol kal ckhy key lkN lkN NN",
    "f86v6.40": "N N kal kchy kN chckhy kol chokal kN l kN alky",
}
CLAIMED_RING4_WORDS = "N N keodN kodal cheky keoy"
CLAIMED_COUNTS = {"clean": (7340, 5461, 4286, 3361), "bucket": (6072, 4290, 3376, 2717)}
CLAIMED_ROWS = {"S": 427, "strict": 1079, "loose": 1672}
BUILT_ON = ("f57v.R3", "f66r.50", "f86v5.7")


def main() -> None:
    lines = strip.book("clean", "computed")
    by_name = {line.where: line for line in lines}

    print("########## (a) the part it was built on: the first three words of the three writings")
    for name in BUILT_ON:
        words = [word for word in by_name[name].words if word is not None][:3]
        print(f"   {name:9} written {' '.join(word.written for word in words):24}" + "".join(f" | {level}: {' '.join(strip.rest(word.text, level) for word in words)}" for level in strip.LEVELS))
    same = {level: len({tuple(strip.rest(word.text, level) for word in by_name[name].words[:3]) for name in BUILT_ON}) == 1 for level in strip.LEVELS}
    print(f"   the three writings are one row at level: {same}")

    print("\n########## (b) the unseen parts it names, level loose, against the strings of the proposal")
    for name, claimed in CLAIMED.items():
        mine = shown(by_name[name], "loose")
        print(f"   {name:9} {'SAME' if mine == claimed else 'DIFFERS'}")
        print(f"             mine    {mine}")
        if mine != claimed:
            print(f"             claimed {claimed}")
    ring4 = " ".join(strip.rest(word.text, "loose") for word in by_name["f57v.R4"].words if not word.mark)
    print(f"   f57v.R4 words {'SAME' if ring4 == CLAIMED_RING4_WORDS else 'DIFFERS'}: mine {ring4} | claimed {CLAIMED_RING4_WORDS}")
    for name in ("f57v.R3", "f57v.R1", "f57v.R4", "f66r.50", "f66r.51", "f86v5.7", "f86v6.36", "f86v6.40"):
        print(f"   {name:9} strict  {shown(by_name[name], 'strict')}")

    print("\n########## (c) the whole book")
    for form in ("clean", "bucket"):
        for place in ("computed", "stated"):
            if form == "bucket" and place == "stated":
                continue

            lines = strip.book(form, place)
            words = [word.text for line in lines for word in line.words if word is not None and not word.mark]
            for scope in ("end", "any"):
                counts = tuple(len({strip.rest(word, level, scope) for word in words}) for level in strip.LEVELS)
                rows = {level: len(strip.held(strip.windows(strip.keyed(lines, level, scope)))) for level in strip.LEVELS}
                note = ""
                if place == "computed" and scope == "end":
                    note = f"   claimed {CLAIMED_COUNTS[form]}" + (f", rows {CLAIMED_ROWS}" if form == "clean" else "")
                print(f"   form {form:6} place {place:8} scope {scope:3}: {len(words)} words, different raw / S / strict / loose {counts}; rows of three held in two lines {rows}{note}")

    lines = strip.book("clean", "computed")
    words = [word for line in lines for word in line.words if word is not None and not word.mark]
    struck_line = sum(1 for line in lines for word in line.words if word is not None and not word.mark and word.text != word.written)
    print(f"\n   words whose first letter the place rule struck, as computed by the reader (column stem): {struck_line}")
    stated = strip.book("clean", "stated")
    print(f"   as the table states it (paragraph letters p t k f only): {sum(1 for line in stated for word in line.words if word is not None and not word.mark and word.text != word.written)}")


def shown(line: strip.Line, level: str) -> str:
    return " ".join("?" if word is None else f"[{word.text}]" if word.mark else strip.rest(word.text, level) for word in line.words)


if __name__ == "__main__":
    main()
