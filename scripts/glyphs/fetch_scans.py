import re
import json
import time
import urllib.request
from pathlib import Path

MANIFEST_URL = "https://collections.library.yale.edu/manifests/2002046"
USER_AGENT = "voynich-glyph-study/0.1 (hobby research; contact vcp97w6p7f@privaterelay.appleid.com)"
PAUSE_SECONDS = 4.0
SCAN_DIR = Path("scans")

PILOT_CANVASES = {
    "f1r": "1r",
    "f1v": "1v",
    "f3r": "3r",
    "f8r": "8r",
    "f17v": "17v",
    "f31r": "31r",
    "f75r": "75r",
    "f77r": "77r",
    "f103r": "103r",
    "f105r": "105r",
    "f108r": "108r",
    "f66r": "66r",
    "f41r": "41r",
    "f48r": "48r",
    "f67r": "67r",
    "f68r": "68r",
    "f70r": "69v and 70r",
    "f76r": "76r",
    "f88r": "88r",
    "f99r": "99r",
    "f104r": "104r",
    "f106r": "106r",
    "f107r": "107r",
    "f111r": "111r",
    "f112r": "112r",
    "f113r": "113r",
    "f114r": "114r",
    "f116r": "116r",
}


def main() -> None:
    SCAN_DIR.mkdir(exist_ok=True)
    services = read_image_services()
    for folio, label in PILOT_CANVASES.items():
        target = SCAN_DIR / f"{folio}.jpg"
        if target.exists():
            continue

        url = f"{services[label]}/full/full/0/default.jpg"
        print(folio, url)
        target.write_bytes(http_get(url))
        time.sleep(PAUSE_SECONDS)


def read_image_services() -> dict[str, str]:
    manifest = json.loads(http_get(MANIFEST_URL))
    services = {}
    for canvas in manifest["items"]:
        label = next(iter(canvas["label"].values()))[0]
        body = canvas["items"][0]["items"][0]["body"]
        services[label] = re.sub(r"/full/.*", "", body["id"])
    return services


def http_get(url: str) -> bytes:
    request = urllib.request.Request(url, headers={"User-Agent": USER_AGENT})
    with urllib.request.urlopen(request, timeout=120) as response:
        return response.read()


if __name__ == "__main__":
    main()
