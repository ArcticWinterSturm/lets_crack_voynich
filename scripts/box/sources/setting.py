"""
box.sources set to one transcription and one alphabet profile: what an analysis of the battery reads
(scripts/analysis/run_all.py; an analysis is run(sources) -> box.result.Result).

    from box import sources
    src = sources.using("remotefox", sources.alphabet.named("canon"))
    src.pages(hands="2", layers=("noise",))     # every filter of sources.pages, the transcription and alphabet set
    src.hooked()                                 # the same with a bare r or s read as either (canon point 6)

Transcription  "remotefox": his reading where he has read the page (f49v, f66r), ZL elsewhere; "zl": ZL everywhere.
Layers         Under "remotefox" a layer of corpus.py that is learned on the text (letters, careful, bucket ...)
               applies to the ZL pages only; his pages keep his own word division and lose only what the layers
               that leave a word out (unreadable, noise) drop. His reading is the word division from the scan, so the
               layers that repair ZL's word division have nothing to repair on it. sources.pages refuses the mixture
               (it would drop his alternatives); here it is chosen and the Text says so (describe()).
"""

from __future__ import annotations

import dataclasses
from dataclasses import dataclass

from box.sources import manuscript
from box.sources.alphabet import CANON
from box.sources.alphabet import named
from box.sources.alphabet import Alphabet
from box.sources.manuscript import Text
from box.sources.manuscript import Word
from box.sources.manuscript import Reading
from box.sources.manuscript import DROPPING
from box.sources.manuscript import READINGS

TRANSCRIPTIONS = READINGS


@dataclass(frozen=True, slots=True)
class Sources:
    transcription: Reading = "remotefox"
    alphabet: Alphabet = CANON

    def __post_init__(self) -> None:
        if self.transcription not in TRANSCRIPTIONS:
            raise ValueError(f"unknown transcription {self.transcription!r}: one of {', '.join(TRANSCRIPTIONS)}")

    @property
    def profile(self) -> dict[str, str]:
        return self.alphabet.profile()

    def hooked(self) -> Sources:
        """The same transcription with a bare r or s read as either (rs_hook)."""
        return dataclasses.replace(self, alphabet=dataclasses.replace(self.alphabet, rs_hook=True))

    def describe(self) -> str:
        profile = self.profile
        return f"transcription {self.transcription}, alphabet {profile['name']} (sha256 {profile['sha'][:12]})"

    def pages(self, *, layers: tuple[str, ...] = (), **filters) -> Text:
        """sources.pages under the transcription and the alphabet; learned layers on his pages as the module says."""
        learned = set(layers) - DROPPING
        if self.transcription == "zl" or not learned:
            return manuscript.pages(self.transcription, alphabet=self.alphabet, layers=layers, **filters)

        zl = manuscript.pages("zl", alphabet=self.alphabet, layers=layers, **filters)
        his_pages = frozenset(manuscript.read_pages()) & frozenset(page.name for page in zl)
        if not his_pages:
            return Text(zl, "remotefox", self.alphabet, tuple(layers))

        only = filters.pop("only", None)
        his = manuscript.pages(
            "remotefox",
            alphabet=self.alphabet,
            layers=tuple(DROPPING & set(layers)),
            only=his_pages if only is None else his_pages & only,
            **filters,
        )
        by_name = {page.name: page for page in his}
        return Text([by_name.get(page.name, page) for page in zl], "remotefox", self.alphabet, tuple(layers))

    def page(self, name: str, **filters) -> Text:
        """
        One page (see pages).

        Raises:
            ValueError: When the page has no locus of the kind.
        """
        text = self.pages(only=frozenset({name}), **filters)
        if not text:
            raise ValueError(f"page {name} has no locus of kind {filters.get('kind', 'P')}")
        return text

    def lines(self, **filters) -> list[list[Word]]:
        return self.pages(**filters).lines()

    def words(self, **filters) -> list[Word]:
        return self.pages(**filters).words()


def using(transcription: Reading = "remotefox", alphabet: Alphabet | str = CANON) -> Sources:
    """The sources set to a transcription and an alphabet (an Alphabet or a profile name, alphabet.named)."""
    return Sources(transcription, named(alphabet) if isinstance(alphabet, str) else alphabet)
