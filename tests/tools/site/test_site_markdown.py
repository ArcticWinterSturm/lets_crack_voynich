from tools.site.paths import slugify
from tools.site.markdown import folded
from tools.site.markdown import MARKDOWN
from tools.site.paths import unique_slug


def test_slug_drops_accents_and_counts_repeats() -> None:
    used: set[str] = set()

    assert slugify("Šev mezi slovy") == "sev-mezi-slovy"
    assert [unique_slug("Výsledek", used) for _ in range(3)] == ["vysledek", "vysledek-2", "vysledek-3"]


def test_toggle_folds_until_the_next_heading_of_its_level() -> None:
    tokens = MARKDOWN.parse("## A\n\n[toggle] More\n\nHidden.\n\n### B\n\nStill hidden.\n\n## C\n\nShown.\n")

    body = MARKDOWN.renderer.render(folded(tokens), MARKDOWN.options, {})

    assert '<details class="fold"><summary>More</summary>' in body
    assert body.index("</details>") > body.index("Still hidden.")
    assert body.index("</details>") < body.index("<h2>C</h2>")
