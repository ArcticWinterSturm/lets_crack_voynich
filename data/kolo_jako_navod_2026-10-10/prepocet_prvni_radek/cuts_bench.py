from cut import BANDS
from sheet import grid

grid("bench_words", [
    ("ring 3 shes 344.1-353.1", 343.0, 354.5, BANDS[3][0] - 15, BANDS[3][1] + 25, 3.5),
    ("ring 3 chedaiin 102.4-120.0", 101.0, 121.0, BANDS[3][0] - 15, BANDS[3][1] + 25, 3.5),
    ("ring 1 shkeal 258.7-268.1", 257.5, 269.5, BANDS[1][0] - 15, BANDS[1][1] + 25, 3.5),
    ("ring 1 sher 289.0-295.9", 287.5, 297.0, BANDS[1][0] - 15, BANDS[1][1] + 25, 3.5),
    ("ring 4 sheky 228.8-243.8", 227.5, 245.0, BANDS[4][0] - 15, BANDS[4][1] + 25, 3.5),
    ("ring 3 tchor 181.9-196.2 (t before a bench)", 180.5, 197.5, BANDS[3][0] - 15, BANDS[3][1] + 25, 3.5),
], columns=2)
