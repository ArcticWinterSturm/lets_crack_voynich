"""
Box 6: the control with a planted text (README.md beside this file: how to make a control). The family brings its
measure (data -> numbers) and, for a plant, its generator (plain text -> cipher text); the box brings the rest:

    from box import control
    hands = control.hands()                                   # the manuscript through box.sources, MDL reading per type
    spec = control.PlantSpec()
    run = control.Control("my_family", RULE, measure, seed=1, spec=spec, script=__file__)
    print(run.header(sources.banner(*hands.values())))        # the rule with its sha256, before anything is measured
    book = control.Book.of(hands, run.rng)
    control.standard(run, spec, generate, hands, book)        # plants, negatives in the plant's frame, nulls, manuscript
    print(run.report())                                       # table, checks, power, verdict in one word

Local only, like box.sources: the pool's code bundle does not carry scripts/box/ yet.
"""

from box.control.run import Row
from box.control.rule import Rule
from box.control.plant import Book
from box.control.rule import Check
from box.control.rule import Power
from box.control.text import hands
from box.control.plant import Place
from box.control.plant import Plant
from box.control.plant import write
from box.control.run import Control
from box.control.run import Verdict
from box.control.plant import Cipher
from box.control.plant import plants
from box.control.run import VERDICTS
from box.control.run import standard
from box.control.text import Written
from box.control.text import lay_out
from box.control.rule import Condition
from box.control.plant import PlantSpec
from box.control.plant import plain_words
from box.control.negatives import negative
from box.control.rule import verify_header
from box.control.negatives import NEGATIVES
from box.control.negatives import null_text
from box.control.run import standard_checks
from box.control.negatives import NULL_KINDS
from box.control.negatives import STANDARD_NEGATIVES

__all__ = ["NEGATIVES", "NULL_KINDS", "STANDARD_NEGATIVES", "VERDICTS", "Book", "Check", "Cipher", "Condition", "Control", "Place", "Plant", "PlantSpec", "Power", "Row", "Rule", "Verdict", "Written", "hands", "lay_out", "negative", "null_text", "plain_words", "plants", "standard", "standard_checks", "verify_header", "write"]
