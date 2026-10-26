"""
The boxes of the project: modules the scripts import instead of writing their own (RemoteFox, 26 Oct 2026: "a box
on the UML diagram, a module of the program the others only import"). Box 1 is box.sources, the one door to the
data; scripts/box/sources/README.md says where every piece of data is taken from.

The package lives in scripts/ and the scripts import flat (import corpus), so scripts/ must be on sys.path:
PYTHONPATH=scripts from the root of the repo, PYTHONPATH=../scripts from data/, nothing from scripts/ itself.
"""

VERSION = "0.1"
