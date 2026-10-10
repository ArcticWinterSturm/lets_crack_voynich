"""
Straightened piece of the f57v wheel, enlarged evenly: python zoom.py <out> <angle from> <angle to> <r inner> <r outer> <zoom>
"""
import sys
import subprocess
from PIL import Image

out, start, end, inner, outer, zoom = sys.argv[1], sys.argv[2], sys.argv[3], sys.argv[4], sys.argv[5], float(sys.argv[6])
subprocess.run([sys.executable, __file__.replace("zoom.py", "unroll.py"), out, start, end, inner, outer], check=True)
strip = Image.open(out)
strip.resize((int(strip.width * zoom), int(strip.height * zoom)), Image.LANCZOS).save(out, quality=92)
print(out, Image.open(out).size)
