"""
The wheel of f57v as discs that turn by angles (README.md beside this file): the base the hypotheses about the wheel
are tried on.

    from box import wheel
    state = wheel.Wheel(discs="12|34", stacked=False)     # rings 1 2 one disc, 3 4 and the centre another
    state = state.rotate(1, 5.3)                          # the inner disc turned 5.3 degrees clockwise
    print(state.ruler(202.3).describe())                  # what a ruler at 202.3 and 22.3 crosses on every ring
    state.thread(202.3)                                   # a thread from the centre out: only 202.3
    found = wheel.placements(word.readings(), wheel.pieces(state))   # where one line spells a word of two pieces

The data are box.sources.wheel.glyphs (the measured arc of every unit); local only, like box.sources.
"""

from box.wheel.disc import BACK
from box.wheel.disc import Cut
from box.wheel.disc import FRONT
from box.wheel.disc import Ruler
from box.wheel.disc import Wheel
from box.wheel.disc import LAYOUTS
from box.wheel.compose import Piece
from box.wheel.compose import pieces
from box.wheel.compose import Placement
from box.wheel.disc import DEFAULT_LAYOUT
from box.wheel.compose import placements
from box.wheel.compose import step_between

__all__ = ["BACK", "DEFAULT_LAYOUT", "FRONT", "LAYOUTS", "Cut", "Piece", "Placement", "Ruler", "Wheel", "pieces", "placements", "step_between"]
