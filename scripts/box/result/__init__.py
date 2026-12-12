"""
The result box: what an analysis of the battery returns (Result) and the collector that writes a run of the battery
(README.md beside this file).

    from box import result
    def run(sources) -> result.Result:
        ...
        return result.Result(name, title, question, sentence, numbers, null, result.Check(passed, what), verdict, facts)
"""

from box.result.result import Check
from box.result.margin import Bound
from box.result.margin import bound
from box.result.margin import MARGIN
from box.result.margin import share_sigma
from box.result.margin import median_sigma
from box.result.result import REPEATS
from box.result.result import COSTS
from box.result.result import czech
from box.result.result import Number
from box.result.result import Result
from box.result.collector import load
from box.result.collector import write
from box.result.result import alphabet_aware
from box.result.collector import differences
from box.result.result import stamped
from box.result.result import VERDICTS
from box.result.result import HOLDS
from box.result.result import NO
from box.result.result import WEAK
from box.result.result import PARTLY
from box.result.result import UNDECIDED
from box.result.result import DESCRIPTION
from box.result.result import CHECK_FAILED
from box.result.result import BORDERLINE
from box.result.result import UNREPEATED
from box.result.result import CRASHED
from box.result.collector import folder_name
from box.result.result import row_value
from box.result.result import from_control
from box.result.result import control_passed
from box.result.collector import previous_run
from box.result.result import borderline
from box.result.margin import control_bounds

__all__ = [
    "MARGIN",
    "REPEATS",
    "COSTS",
    "VERDICTS",
    "HOLDS",
    "NO",
    "WEAK",
    "PARTLY",
    "UNDECIDED",
    "DESCRIPTION",
    "CHECK_FAILED",
    "BORDERLINE",
    "UNREPEATED",
    "CRASHED",
    "alphabet_aware",
    "differences",
    "borderline",
    "bound",
    "Bound",
    "Check",
    "Number",
    "Result",
    "czech",
    "folder_name",
    "from_control",
    "load",
    "previous_run",
    "median_sigma",
    "row_value",
    "share_sigma",
    "control_bounds",
    "control_passed",
    "stamped",
    "write",
]
