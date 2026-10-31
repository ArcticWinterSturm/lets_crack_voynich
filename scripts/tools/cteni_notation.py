"""
The notation of RemoteFox's reading files shown in EVA and back, and the files as lines that can be edited.

The files write the bench forms of the wheel's alphabet ({ee} for ZL ch, {e[s|r|d]e} for sh, {kee|eke|eek} for
ckh and alike for t, p, f). The editor shows them as EVA in braces ({ch}, {sh}, {ckh}, {cth}, {cph}, {cfh}) and
writes them back as they were; everything else (benches written out, ee without braces, other alternatives, ?,
notes) stays as written. A bare EVA digraph typed in the editor (ch, sh, ckh ...) is written as its bench form,
since a bare c or h is no letter of the notation. The two directions are inverse on every file body without a
bare c or h and without a brace EVA form; to_display refuses any other body, so a round trip never changes a file.

The loader (page_readings) stays as it is: a file written here is what he would have written by hand.
"""

from __future__ import annotations

import re
import hashlib
from dataclasses import dataclass

BENCH_FORMS = {
    "ee": "ch",
    "e[s|r|d]e": "sh",
    "kee|eke|eek": "ckh",
    "tee|ete|eet": "cth",
    "pee|epe|eep": "cph",
    "fee|efe|eef": "cfh",
}
EVA_FORMS = {eva: bench for bench, eva in BENCH_FORMS.items()}
INNERMOST_BRACE = re.compile(r"\{([^{}]*)\}")
BRACED_EVA = re.compile(r"\{(" + "|".join(sorted(EVA_FORMS, key=len, reverse=True)) + r")\}")
BARE_EVA = re.compile("|".join(sorted(EVA_FORMS, key=len, reverse=True)))


def to_display(body: str) -> str:
    """
    A line of the file in the editor's EVA: every brace that holds exactly a bench form becomes its EVA in braces.

    Raises:
        ValueError: When the body already holds a c, an h or a brace EVA form; it could not be written back.
    """
    if "c" in body or "h" in body:
        raise ValueError(f"a bare c or h in {body!r}: not of the notation, the editor would write it back changed")

    return INNERMOST_BRACE.sub(lambda m: "{" + BENCH_FORMS[m[1]] + "}" if m[1] in BENCH_FORMS else m[0], body)


def to_file(display: str) -> str:
    """A line as typed in the editor in the notation of the file: {ch} and a bare ch alike become {ee}, and so on."""
    braced = BRACED_EVA.sub(lambda m: "{" + EVA_FORMS[m[1]] + "}", display)
    return BARE_EVA.sub(lambda m: "{" + EVA_FORMS[m[0]] + "}", braced)


def sha256(text: str) -> str:
    return hashlib.sha256(text.encode("utf-8")).hexdigest()


@dataclass
class ReadingLine:
    """One locus of a file: the text in the notation of the file and the note after #, as found and as edited."""

    locus: str
    body: str
    note: str
    raw: str
    ending: str
    found_body: str = ""
    found_note: str = ""

    def __post_init__(self) -> None:
        self.found_body = self.body
        self.found_note = self.note

    def render(self) -> str:
        if self.body == self.found_body and self.note == self.found_note:
            return self.raw + self.ending

        note = f"\t# {self.note}" if self.note else ""
        return f"{self.locus}\t{self.body}{note}{self.ending}"


@dataclass
class ReadingFile:
    """
    A reading file as lines: the header, the comments and the blank lines (bounds of paragraphs) kept as found,
    and a ReadingLine per locus; render() gives the file back byte for byte as long as nothing was edited.
    """

    parts: list[str | ReadingLine]

    @classmethod
    def parse(cls, text: str) -> ReadingFile:
        parts: list[str | ReadingLine] = []
        for number, line in enumerate(text.splitlines(keepends=True), 1):
            content = line.rstrip("\r\n")
            ending = line[len(content) :]
            if not content.strip() or content.startswith("#"):
                parts.append(line)
                continue

            if "\t" not in content:
                raise ValueError(f"line {number}: no tab between the locus and the text: {content!r}")

            locus, rest = content.split("\t", 1)
            body, _, note = rest.partition("#")
            parts.append(ReadingLine(locus, body.strip(), note.strip(), content, ending))

        return cls(parts)

    @property
    def lines(self) -> list[ReadingLine]:
        return [part for part in self.parts if isinstance(part, ReadingLine)]

    def line(self, locus: str) -> ReadingLine:
        for line in self.lines:
            if line.locus == locus:
                return line

        raise KeyError(locus)

    def render(self) -> str:
        return "".join(part if isinstance(part, str) else part.render() for part in self.parts)

    def text_box(self) -> tuple[str, str]:
        """
        The file as the editor's plain text view shows it: the header (everything above the first locus) as found,
        and the body as one text, a line per line of the file, locus<TAB>EVA[<TAB># note], blank lines in place.
        """
        start = self.body_start()
        header = "".join(self.parts[:start])
        body = "\n".join(line_in_text_box(part) for part in self.parts[start:])
        return header, body

    def edited_from_text_box(self, text: str) -> dict[str, dict[str, str]]:
        """
        The text and the note of every locus as typed in the plain text view, in the form the editor saves.

        Raises:
            ValueError: When a locus is missing, moved or renamed, or a blank or comment line is not in its place;
                the message names the line of the text view.
        """
        expected = self.parts[self.body_start() :]
        typed = text.replace("\r\n", "\n").split("\n")
        while len(typed) > len(expected) and not typed[-1].strip():
            typed.pop()

        edited = {}
        for number, (part, line) in enumerate(zip(expected, typed), 1):
            if isinstance(part, str):
                if line.strip() != part.strip():
                    kind = "a blank line (paragraph bound)" if not part.strip() else f"the comment {part.strip()!r}"
                    raise ValueError(f"line {number}: expected {kind}, found {line.strip()!r}")
                continue

            locus, rest = (line.split(maxsplit=1) + ["", ""])[:2]
            if locus != part.locus:
                raise ValueError(f"line {number}: expected the locus {part.locus}, found {locus!r}")

            body, _, note = rest.partition("#")
            edited[part.locus] = {"text": body.strip(), "note": note.strip()}

        if len(typed) != len(expected):
            number = min(len(typed), len(expected)) + 1
            raise ValueError(f"line {number}: the text has {len(typed)} lines, the file {len(expected)}")

        return edited

    def body_start(self) -> int:
        return next(index for index, part in enumerate(self.parts) if isinstance(part, ReadingLine))


def line_in_text_box(part: str | ReadingLine) -> str:
    if isinstance(part, str):
        return part.rstrip("\r\n")

    note = f"\t# {part.note}" if part.note else ""
    return f"{part.locus}\t{to_display(part.body)}{note}"
