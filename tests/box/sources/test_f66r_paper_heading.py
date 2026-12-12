import pytest

from box.sources import f66r


@pytest.mark.parametrize("heading", ["Přepis", "Transcription"])
def test_the_paper_block_is_found_under_either_heading(heading: str) -> None:
    block = f66r.PAPER_BLOCK.search(f"# T\n\n## {heading}\n\n```\nline one\nline two\n```\n")

    assert block is not None
    assert block.group(1) == "line one\nline two"
