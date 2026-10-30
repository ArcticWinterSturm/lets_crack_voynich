"""
The result box: what an analysis of the battery returns (Result) and the collector that writes a run of the battery
(README.md beside this file).

    from box import result
    def run(sources) -> result.Result:
        ...
        return result.Result(name, title, question, sentence, numbers, null, result.Check(passed, what), verdict, facts)
"""

from box.result.result import Check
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
from box.result.collector import folder_name
from box.result.result import row_value
from box.result.result import from_control
from box.result.result import control_passed
from box.result.collector import previous_run

__all__ = [
    "COSTS",
    "VERDICTS",
    "alphabet_aware",
    "differences",
    "Check",
    "Number",
    "Result",
    "czech",
    "folder_name",
    "from_control",
    "load",
    "previous_run",
    "row_value",
    "control_passed",
    "stamped",
    "write",
]
