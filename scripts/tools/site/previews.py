"""
Previews of pictures: a small one of every picture for the gallery, a larger one of every heavy picture for the
pages that show it, and the sizes of pictures.
"""

from __future__ import annotations

from PIL import Image

from tools.site import config
from tools.site import workers
from tools.site.config import SITE_DIR
from tools.site.paths import suffix_of
from tools.site.paths import file_signature
from tools.site.config import THUMBNAIL_SIZE
from tools.site.config import ARTICLE_IMAGE_SIZE
from tools.site.config import ARTICLE_IMAGE_BYTES


class Previews:
    """
    The part of the site that makes previews of pictures and knows their sizes.
    """

    def make_thumbnails(self) -> None:
        """
        Make every preview the pages will ask for before any page is put together, in the workers: a small
        one of every picture for the gallery and a larger one of every heavy picture for the pages that show
        it. A preview newer than its picture is kept.
        """
        wanted = []
        for path in self.images:
            if suffix_of(path) == ".svg":
                continue

            wanted.append((path, THUMBNAIL_SIZE, f"{SITE_DIR}/t/{path}.jpg"))
            if (config.ROOT / path).stat().st_size > ARTICLE_IMAGE_BYTES:
                wanted.append((path, ARTICLE_IMAGE_SIZE, f"{SITE_DIR}/p/{path}.jpg"))

        stale = []
        for path, size, out in wanted:
            self.written.add(out)
            preview = config.ROOT / out
            if preview.exists() and preview.stat().st_mtime >= (config.ROOT / path).stat().st_mtime:
                self.thumbnails[out] = self.image_size(out)
            else:
                stale.append((path, size, out))

        for (_, _, out), dimensions in zip(stale, workers.map_in_workers(self, create_thumbnail, stale)):
            self.thumbnails[out] = dimensions
        self.thumbnails_created = len(stale)

    def preview_of(self, path: str) -> str:
        """
        What a page shows in place of a picture: a smaller copy of a heavy one, otherwise the picture itself.
        """
        if suffix_of(path) == ".svg" or (config.ROOT / path).stat().st_size <= ARTICLE_IMAGE_BYTES:
            return path

        return self.make_thumbnail(path, ARTICLE_IMAGE_SIZE, "p")[0]

    def image_size(self, path: str) -> tuple[int, int]:
        """
        Width and height of a picture, read from the file only when its size or mtime changed.
        """
        signature = file_signature(path)
        cached = self.cache.images.get(path)
        if cached is not None and cached[0] == signature:
            size = cached[1]
        else:
            with Image.open(config.ROOT / path) as image:
                size = image.size

        self.next_cache.images[path] = (signature, size)
        return size

    def make_thumbnail(
        self, path: str, size: tuple[int, int] = THUMBNAIL_SIZE, folder: str = "t"
    ) -> tuple[str, int, int]:
        """
        The JPEG preview of an image, made beforehand by `make_thumbnails`.

        Returns:
            Output path of the preview from the project root, its width and height.
        """
        if suffix_of(path) == ".svg":
            return path, size[0], size[1]

        out = f"{SITE_DIR}/{folder}/{path}.jpg"
        width, height = self.thumbnails[out]
        return out, width, height


def create_thumbnail(job: tuple[str, tuple[int, int], str]) -> tuple[int, int]:
    path, size, out = job
    thumbnail_file = config.ROOT / out
    thumbnail_file.parent.mkdir(parents=True, exist_ok=True)
    with Image.open(config.ROOT / path) as image:
        image.draft("RGB", size)
        preview = image.convert("RGB")
        preview.thumbnail(size)
        preview.save(thumbnail_file, "JPEG", quality=80, optimize=True)

    return preview.width, preview.height
