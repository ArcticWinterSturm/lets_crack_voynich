"""
Build the static, offline HTML presentation of the project: `index.html` in the project root, the rest in `site/`.

The code is the package `scripts/tools/site/` (README there); this file stays as the entry point that skills and
people call. Run from the project root: `python3 scripts/build_site.py [--jobs N] [--full]`.
"""

import sys
import logging

from tools.site.cli import main

if __name__ == "__main__":
    try:
        main()
    except ValueError as error:
        logging.getLogger("build_site").error("%s", error)
        sys.exit(1)
