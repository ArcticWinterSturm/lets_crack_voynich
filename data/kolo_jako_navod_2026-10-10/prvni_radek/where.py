"""
Where in the book a word stands (every locus), whole or inside a longer word.
Run from data/: PYTHONPATH=../scripts uv run --project .. python <this file> word [word ...]
"""

import sys
import label_pages

pages = label_pages.read()
for wanted in sys.argv[1:]:
    whole, inside = [], []
    for name, page in pages.items():
        for line in page.lines:
            for at, word in enumerate(line.words):
                text = "".join(word)
                if text == wanted:
                    whole.append(f"{line.locus}:{at + 1}/{len(line.words)}")
                elif wanted in text:
                    inside.append(f"{line.locus} {text}")
    print(f"{wanted}: whole {len(whole)}: {' '.join(whole[:14])}{' ...' if len(whole) > 14 else ''}")
    print(f"     inside {len(inside)}: {'; '.join(inside[:10])}{' ...' if len(inside) > 10 else ''}")
