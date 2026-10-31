"""
An editor of RemoteFox's readings in the browser: the scan of the page with the text of every line over the line,
written in EVA, edited in place and saved back into his reading file in the notation of the file.

Run from the root of the repo with any Python 3 (standard library only, no venv needed):

    python3 scripts/tools/cteni_editor.py [page]

It listens on 127.0.0.1 and opens the browser. The files are the ones of page_readings.READINGS_DIR; the text is
shown and taken back through tools.cteni_notation (the bench forms as EVA in braces), every line is checked by
page_readings.parse_line and the page by page_readings.parse_page before anything is written, and a file is
written (atomically) only when its text changes. The lines stand where scripts/line_boxes.py found them on the
scan (data/line_boxes), as in the gallery; a locus without a place on the scan is edited in the list beside it.
The "text" view instead keeps the scan bare and edits the whole body of the file in one text box beside it; the
server takes the text back only with the same loci in the same order and the blank lines in place
(ReadingFile.edited_from_text_box).
"""

from __future__ import annotations

import os
import sys
import json
import argparse
import threading
import webbrowser
from pathlib import Path
from http.server import HTTPServer
from urllib.parse import unquote
from urllib.parse import urlparse
from http.server import BaseHTTPRequestHandler

ROOT = Path(__file__).resolve().parents[2]
SCRIPTS = ROOT / "scripts"
# Run as a file, Python puts scripts/tools on the path, not scripts/ where page_readings and tools live.
if str(SCRIPTS) not in sys.path:
    sys.path.insert(0, str(SCRIPTS))

import page_readings
from tools.cteni_notation import sha256
from tools.cteni_notation import to_file
from tools.cteni_notation import to_display
from tools.cteni_notation import ReadingFile

PAGE_HTML = Path(__file__).with_name("cteni_editor.html")
DATA = ROOT / "data"
SCANS = DATA / "scans"
LINE_BOXES = DATA / "line_boxes"
READ_ONLY = {
    "f66r": (
        "f66r is read only: the truth is the transcript of your paper (box.sources.f66r reads the paper); this file "
        "is only a machine conversion of the paper into the ZL layout, an edit here would not reach any measurement."
    ),
}


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__.strip().splitlines()[0])
    parser.add_argument("page", nargs="?", default="f49v", help="the page to open first (default f49v)")
    parser.add_argument("--port", type=int, default=8749)
    parser.add_argument("--no-browser", action="store_true", help="do not open the browser")
    args = parser.parse_args()

    # page_readings resolves its files from data/, as every script of the repo runs.
    os.chdir(DATA)
    editor = Editor(readings_dir(), LINE_BOXES, SCANS)
    if args.page not in editor.pages():
        raise ValueError(f"no reading file for {args.page}; there are: {', '.join(editor.pages())}")

    server = HTTPServer(("127.0.0.1", args.port), make_handler(editor))
    url = f"http://127.0.0.1:{args.port}/?page={args.page}"
    print(f"cteni editor: {url} (Ctrl+C ends it)", flush=True)
    if not args.no_browser:
        threading.Timer(0.5, webbrowser.open, (url,)).start()

    try:
        server.serve_forever()
    except KeyboardInterrupt:
        print("bye")


def readings_dir() -> Path:
    return (DATA / page_readings.READINGS_DIR).resolve()


class Editor:
    """The pages that have a reading file, their lines with the ZL rendering and the places on the scan, and saving."""

    def __init__(self, readings: Path, line_boxes: Path, scans: Path) -> None:
        self.readings = readings
        self.scans = scans
        self.places = find_places_on_scans(line_boxes)
        self.lock = threading.Lock()

    def pages(self) -> list[str]:
        return sorted(path.stem for path in self.readings.glob("*.txt"))

    def path(self, page: str) -> Path:
        if page not in self.pages():
            raise KeyError(page)

        return self.readings / f"{page}.txt"

    def load(self, page: str) -> dict:
        text = self.path(page).read_text(encoding="utf-8")
        reading = ReadingFile.parse(text)
        zl = {line.locus: line for line in ReadingFile.parse(page_readings.zl_template(page)).lines}
        kinds = page_readings.zl_kinds(page)
        place = self.places.get(page)
        polygons = place["polygons"] if place else {}
        header, body = reading.text_box()

        lines = []
        after_blank = False
        for part in reading.parts:
            if isinstance(part, str):
                after_blank = after_blank or not part.strip()
                continue

            lines.append(
                {
                    "locus": part.locus,
                    "kind": kinds.get(part.locus, "?"),
                    "text": to_display(part.body),
                    "note": part.note,
                    "zl": to_display(zl[part.locus].body) if part.locus in zl else "",
                    "polygons": polygons.get(part.locus, []),
                    "paragraph": after_blank,
                }
            )
            after_blank = False

        scan = None
        if place is not None:
            scan = {"url": f"/scan/{place['scan']}", "width": place["width"], "height": place["height"]}
        return {
            "page": page,
            "pages": self.pages(),
            "file": page_readings.READINGS_DIR.as_posix().removeprefix("../") + f"/{page}.txt",
            "read_only": READ_ONLY.get(page, ""),
            "hash": sha256(text),
            "header": header,
            "body": body,
            "scan": scan,
            "lines": lines,
        }

    def save(
        self, page: str, base_hash: str, edited: dict[str, dict[str, str]] | None, text_box: str | None = None
    ) -> tuple[int, dict]:
        """
        Write the edited lines (or the whole body as typed in the plain text view) into the file of the page; nothing
        is written when a line does not parse, when the text view lost or moved a locus or a blank line, when the
        file changed on disk since it was loaded, or when the text stays the same.
        """
        if page in READ_ONLY:
            return 403, {"error": READ_ONLY[page]}

        with self.lock:
            path = self.path(page)
            current = path.read_text(encoding="utf-8")
            if sha256(current) != base_hash:
                return 409, {
                    "error": "the file changed on disk meanwhile (Syncthing, another window?); nothing written, reload the page"
                }

            reading = ReadingFile.parse(current)
            if text_box is not None:
                edited = reading.edited_from_text_box(text_box)
            errors = {}
            for locus, fields in edited.items():
                line = reading.line(locus)
                body = to_file(fields["text"].strip())
                note = fields["note"].strip()
                try:
                    page_readings.parse_line(body)
                except ValueError as error:
                    errors[locus] = str(error)
                    continue

                line.body, line.note = body, note

            if errors:
                return 400, {"error": f"{len(errors)} lines out of the notation, nothing written", "loci": errors}

            text = reading.render()
            if text == current:
                return 200, {"hash": base_hash, "written": False}

            page_readings.parse_page(page, text, page_readings.zl_kinds(page))
            write_atomically(path, text)
            return 200, {"hash": sha256(text), "written": True}

    def scan_file(self, name: str) -> Path:
        if name not in {place["scan"] for place in self.places.values()}:
            raise KeyError(name)

        return self.scans / name


def find_places_on_scans(line_boxes: Path) -> dict[str, dict]:
    """Every page found in data/line_boxes: its scan, the size of the scan and the polygons of its lines by locus."""
    places = {}
    for file in sorted(line_boxes.glob("*.json")):
        found = json.loads(file.read_text(encoding="utf-8"))
        for page in found["pages"]:
            places[page["page"]] = {
                "scan": found["scan"],
                "width": found["width"],
                "height": found["height"],
                "polygons": {line["locus"]: line["polygons"] for line in page.get("lines", [])},
            }

    return places


def write_atomically(path: Path, text: str) -> None:
    temporary = path.with_name(f".{path.name}.editor.tmp")
    with temporary.open("w", encoding="utf-8", newline="") as stream:
        stream.write(text)
        stream.flush()
        os.fsync(stream.fileno())
    os.replace(temporary, path)


def make_handler(editor: Editor) -> type[BaseHTTPRequestHandler]:
    class Handler(BaseHTTPRequestHandler):
        def do_GET(self) -> None:
            url = urlparse(self.path)
            if url.path == "/":
                self.send_bytes(200, PAGE_HTML.read_bytes(), "text/html; charset=utf-8")
            elif url.path.startswith("/api/page/"):
                page = unquote(url.path.removeprefix("/api/page/"))
                if page not in editor.pages():
                    self.send_json(404, {"error": f"no reading file for {page}"})
                    return

                try:
                    self.send_json(200, editor.load(page))
                except ValueError as error:
                    self.send_json(500, {"error": f"{page}: {error}"})
            elif url.path.startswith("/scan/"):
                try:
                    path = editor.scan_file(unquote(url.path.removeprefix("/scan/")))
                except KeyError:
                    self.send_json(404, {"error": "unknown scan"})
                    return

                self.send_bytes(200, path.read_bytes(), "image/jpeg", cache=True)
            else:
                self.send_json(404, {"error": "not found"})

        def do_POST(self) -> None:
            url = urlparse(self.path)
            page = unquote(url.path.removeprefix("/api/page/"))
            if not url.path.startswith("/api/page/") or page not in editor.pages():
                self.send_json(404, {"error": "not found"})
                return

            request = json.loads(self.rfile.read(int(self.headers["Content-Length"])))
            try:
                status, answer = editor.save(page, request["hash"], request.get("lines"), request.get("body"))
            except (ValueError, KeyError) as error:
                status, answer = 400, {"error": f"nothing written: {error}"}
            self.send_json(status, answer)

        def send_json(self, status: int, data: dict) -> None:
            self.send_bytes(status, json.dumps(data, ensure_ascii=False).encode("utf-8"), "application/json")

        def send_bytes(self, status: int, body: bytes, kind: str, cache: bool = False) -> None:
            self.send_response(status)
            self.send_header("Content-Type", kind)
            self.send_header("Content-Length", str(len(body)))
            self.send_header("Cache-Control", "max-age=3600" if cache else "no-store")
            self.end_headers()
            self.wfile.write(body)

        def log_message(self, format: str, *args) -> None:
            if not str(args[1]).startswith("2"):
                super().log_message(format, *args)

    return Handler


if __name__ == "__main__":
    try:
        main()
    except ValueError as error:
        print(f"error: {error}", file=sys.stderr)
        sys.exit(1)
