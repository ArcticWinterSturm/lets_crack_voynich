"""
The wheel of f57v cut into its rings, to be turned by hand in a browser (RemoteFox, 6 Oct 2026).

Cuts the scan into the centre and the four rings (one picture each, the rest transparent) and writes a page
that stacks them: every ring can be dragged round or stepped by one place of the row of seventeen (360/68
degrees) and by a quarter. A pointer shows one radius, and under the wheel stands what each ring has on that
radius, read from the table of the rings measured on the scan (data/f57v_prstence.tsv).

The rings are cut in the middle of the empty bands between them.

Run from data/: PYTHONPATH=../scripts uv run --project .. python ../scripts/f57v_turntable.py
"""

from __future__ import annotations

import csv
import json
from PIL import Image
from pathlib import Path
from PIL import ImageDraw

SCAN = Path("scans/f57v.jpg")
RINGS_TABLE = Path("f57v_prstence.tsv")
FOLDER = Path("../tools/f57v_kolo")
CENTRE = (1728, 1459)
CUTS = {"stred": (0, 505), "prstenec4": (505, 639), "prstenec3": (639, 827), "prstenec2": (827, 1020), "prstenec1": (1020, 1235)}
NAMES = {"prstenec1": "1. prstenec (vnější)", "prstenec2": "2. prstenec (řada sedmnácti)", "prstenec3": "3. prstenec", "prstenec4": "4. prstenec", "stred": "střed"}
OUTER = 1235
SIDE = 1240

PAGE = """<!doctype html>
<html lang="cs">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>f57v: kolo k otáčení</title>
<style>
  body { font-family: sans-serif; margin: 12px; background: #f4efe6; color: #222; }
  #wheel { position: relative; width: min(92vmin, 1240px); aspect-ratio: 1; margin: 0 auto; touch-action: none; user-select: none; }
  #wheel img { position: absolute; inset: 0; width: 100%; height: 100%; pointer-events: none; }
  #pointer { position: absolute; left: 50%; top: 0; width: 2px; height: 50%; background: rgba(200, 0, 0, 0.75); transform-origin: 50% 100%; pointer-events: none; }
  table { border-collapse: collapse; margin: 12px auto; }
  td, th { padding: 4px 8px; border-bottom: 1px solid #ccc; text-align: left; }
  button { margin: 0 2px; }
  .read { font-family: monospace; font-size: 1.1em; }
  p { max-width: 60em; margin: 8px auto; }
</style>
</head>
<body>
<p><b>f57v, kolo k otáčení.</b> Prstenec chyť myší a toč, nebo krokuj tlačítky: „místo“ je jedno místo řady sedmnácti (360/68&nbsp;°), „čtvrt“ je čtvrt kruhu. Červená čára je paprsek; tabulka říká, co na něm v kterém prstenci stojí. Úhly: nula nahoře, po směru hodin.</p>
<div id="wheel">__LAYERS__<div id="pointer"></div></div>
<table id="controls"></table>
<p><button id="reset">všechno zpět</button> paprsek: <input id="ray" type="range" min="0" max="360" step="0.5" value="305" style="width: 20em"> <span id="rayAngle"></span></p>
<script>
const names = __NAMES__;
const cuts = __CUTS__;
const items = __ITEMS__;
const step = 360 / 68;
const turn = Object.fromEntries(Object.keys(names).map(key => [key, 0]));
const wheel = document.getElementById("wheel");
const ray = document.getElementById("ray");
const controls = document.getElementById("controls");

controls.innerHTML = "<tr><th>prstenec</th><th>pootočení</th><th></th><th>na paprsku</th></tr>" + Object.keys(names).map(key =>
  `<tr><td>${names[key]}</td><td id="angle-${key}"></td><td>` +
  [["− čtvrt", -90], ["− místo", -step], ["+ místo", step], ["+ čtvrt", 90]].map(([label, by]) => `<button data-key="${key}" data-by="${by}">${label}</button>`).join("") +
  `</td><td class="read" id="read-${key}"></td></tr>`).join("");

function norm(angle) { return ((angle % 360) + 360) % 360; }

function standing(key, angle) {
  const ring = items[key];
  if (!ring) return "";
  const at = norm(angle - turn[key]);
  const hit = ring.filter(([text, from, to]) => norm(at - from) <= norm(to - from));
  if (hit.length) return hit.map(item => item[0]).join(" ");
  const next = ring.map(([text, from]) => [norm(from - at), text]).sort((a, b) => a[0] - b[0])[0];
  const last = ring.map(([text, from, to]) => [norm(at - to), text]).sort((a, b) => a[0] - b[0])[0];
  return `(mezi ${last[1]} a ${next[1]})`;
}

function draw() {
  for (const key of Object.keys(names)) {
    document.getElementById(key).style.transform = `rotate(${turn[key]}deg)`;
    const places = turn[key] / step;
    document.getElementById(`angle-${key}`).textContent = `${norm(turn[key]).toFixed(1)}° (${places.toFixed(1)} místa)`;
    document.getElementById(`read-${key}`).textContent = standing(key, Number(ray.value));
  }
  document.getElementById("pointer").style.transform = `rotate(${ray.value}deg)`;
  document.getElementById("rayAngle").textContent = `${Number(ray.value).toFixed(1)}°`;
}

function place(event) {
  const box = wheel.getBoundingClientRect();
  const x = event.clientX - box.left - box.width / 2;
  const y = event.clientY - box.top - box.height / 2;
  return [Math.hypot(x, y) / (box.width / 2) * __OUTER__, Math.atan2(x, -y) * 180 / Math.PI];
}

let held = null;
wheel.addEventListener("pointerdown", event => {
  const [radius, angle] = place(event);
  const key = Object.keys(cuts).find(name => radius >= cuts[name][0] && radius < cuts[name][1]);
  if (!key) return;
  held = [key, angle, turn[key]];
  wheel.setPointerCapture(event.pointerId);
});
wheel.addEventListener("pointermove", event => {
  if (!held) return;
  turn[held[0]] = held[2] + place(event)[1] - held[1];
  draw();
});
wheel.addEventListener("pointerup", () => { held = null; });
controls.addEventListener("click", event => {
  const button = event.target.closest("button");
  if (!button) return;
  turn[button.dataset.key] += Number(button.dataset.by);
  draw();
});
document.getElementById("reset").addEventListener("click", () => { for (const key in turn) turn[key] = 0; draw(); });
ray.addEventListener("input", draw);
draw();
</script>
</body>
</html>
"""


def main() -> None:
    FOLDER.mkdir(parents=True, exist_ok=True)
    scan = Image.open(SCAN).convert("RGBA")
    box = (CENTRE[0] - OUTER, CENTRE[1] - OUTER, CENTRE[0] + OUTER, CENTRE[1] + OUTER)
    square = scan.crop(box)
    for name, (inner, outer) in CUTS.items():
        mask = Image.new("L", square.size, 0)
        pen = ImageDraw.Draw(mask)
        pen.ellipse((OUTER - outer, OUTER - outer, OUTER + outer, OUTER + outer), fill=255)
        pen.ellipse((OUTER - inner, OUTER - inner, OUTER + inner, OUTER + inner), fill=0)
        layer = square.copy()
        layer.putalpha(mask)
        layer.resize((SIDE, SIDE), Image.LANCZOS).save(FOLDER / f"{name}.webp", quality=82)

    with RINGS_TABLE.open() as table:
        rows = list(csv.DictReader(table, delimiter="\t"))
    items = {f"prstenec{ring}": [(row["text"], float(row["uhel_zacatku"]), float(row["uhel_konce"])) for row in rows if row["prstenec"] == str(ring)] for ring in (1, 2, 3, 4)}
    layers = "".join(f'<img id="{name}" src="{name}.webp" alt="">' for name in CUTS)
    page = PAGE.replace("__LAYERS__", layers).replace("__NAMES__", json.dumps(NAMES, ensure_ascii=False)).replace("__CUTS__", json.dumps(CUTS)).replace("__ITEMS__", json.dumps(items, ensure_ascii=False)).replace("__OUTER__", str(OUTER))
    (FOLDER / "index.html").write_text(page)
    print(f"written: {FOLDER / 'index.html'} and {len(CUTS)} pictures")


if __name__ == "__main__":
    main()
