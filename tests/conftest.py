import os
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts"))
os.environ["VOYNICH_OFFLINE"] = "1"
os.chdir(ROOT / "data")
