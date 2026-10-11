from cut import BANDS
from sheet import grid

grid("pchchy_zoom", [
    ("ring 1 oty pchchy 143-157, zoom 7", 143.0, 157.0, BANDS[1][0] - 10, BANDS[1][1] + 30, 7.0),
    ("ring 1 opaiin 165.5-175.5, zoom 7", 165.5, 175.5, BANDS[1][0] - 10, BANDS[1][1] + 30, 7.0),
], columns=1)
