import tomllib
from pathlib import Path

import pytest
from PIL import Image
from tools import loupani_obalky as generator
from figures import thread_word_figure as figure

I290 = 'slovo = "qokeeody"\nnatoceni = [-30]\n'
THEORIES = '''
[stranka]
nadpis = "Loupání obálky"
uvod = "Úvod."
co_delame = "Co děláme."
kde_stojime = "Kde stojíme."
jak_cist = "Jak číst."

[[stranka.jeho]]
cas = "8. 11. 02:24:25"
kde = "chat"
text = "chceme najit vrchni level"

[[teorie]]
id = "L01"
nazev = "Cesta niti I290"
kdo = "Fable"
stav = {{ Opus = "drží místně", Fable = "padla" }}
tvrdi = "Čtyři slova z jedné niti."
kolo = """
```kolo
{block}```
"""
'''
TASKS = '''
[[ukol]]
id = "LU1"
co = "Zkusit o řádek níž"
teorie = ["L01"]
kdo = "Opus"
stav = "navržený"
'''


def test_i290_is_one_thread_from_qokar_and_oteeody() -> None:
    solution = figure.solve(figure.Setting.parse(tomllib.loads(I290)))

    assert len(solution.threads) == 1
    assert [(p.letters, p.spot.label()) for p in solution.pieces] == [("qok", "r1 qokar left"), ("eeody", "r4 oteeody right")]
    lo, hi = solution.threads[0]
    assert 224.6 <= lo and hi <= 229.2


def test_auto_turns_put_every_disc_under_one_thread() -> None:
    block = 'slovo = "ltsholy"\nseskupeni = "1|2|3|4"\nnatoceni = "auto"\nkusy = ["l = r1 dal right", "t = r2 t whole", "sh = r3 sh whole", "o = r4 o whole", "ly = rc otardaly right"]\n'
    solution = figure.solve(figure.Setting.parse(tomllib.loads(block)))

    assert len(solution.threads) == 1
    assert len(solution.setting.turns) == 3
    assert [p.letters for p in solution.pieces] == ["l", "t", "sh", "o", "ly"]


def test_the_beak_on_a_place_turns_the_disc_as_its_degrees() -> None:
    by_beak = figure.Setting.parse(tomllib.loads('slovo = "qokeeody"\nzobacek = "170 q4"\n'))
    by_degrees = figure.Setting.parse(tomllib.loads(I290))
    assert by_beak.turns == by_degrees.turns == (-30.0,)

    two = figure.Setting.parse(tomllib.loads('slovo = "qokar"\nseskupeni = "12|3|4"\nzobacek = ["170 q4", "171 q4"]\n'))
    assert two.turns == (-30.0, -24.0)


def test_axor_is_said_by_beak_and_thread_not_degrees() -> None:
    solution = figure.solve(figure.Setting.parse(tomllib.loads('slovo = "axor"\nnatoceni = [-30]\n')))

    [beak] = figure.beaks(solution.setting)
    assert beak.legend().startswith("▲ r3, r4, střed: zobáček na 170 q4, nad ním r1 „s“ (dydas)")
    assert "zobáček: r3, r4, střed na 170 q4" in figure.title(solution.setting, solution)
    assert figure.thread_text(solution.setting, figure.arc_middle(solution.threads[0])).startswith("přes: řada x q3")


def test_a_turned_row_is_read_in_its_own_frame() -> None:
    setting = figure.Setting.parse(tomllib.loads('slovo = "qokar"\nseskupeni = "1|2|34"\nnatoceni = [-30, -30]\n'))
    row, inner = figure.beaks(setting)
    assert row.above is None and row.aims.ring == 1
    assert figure.pointed_text(inner.aims) == "o q1"
    assert figure.thread_text(setting, 159.45 - 30).startswith("přes: řada x q3")


@pytest.mark.parametrize("block", [
    'slovo = "qokar"\nbarva = "modrá"\n',
    'slovo = "qokar"\nnatoceni = [-30, 10]\n',
    'slovo = "qokar"\nrezy = "lr"\n',
    'natoceni = [-30]\n',
    'slovo = "qokar"\nnatoceni = [-30]\nzobacek = "170 q4"\n',
    'slovo = "qokar"\nzobacek = "170 q5"\n',
    'slovo = "qokar"\nseskupeni = "1|2|34"\nzobacek = ["170 q4", "171 q4"]\n',
])
def test_a_wrong_block_fails_loud(block: str) -> None:
    with pytest.raises(ValueError):
        figure.Setting.parse(tomllib.loads(block))


def test_page_and_pictures_follow_the_registers(tmp_path: Path) -> None:
    write_registers(tmp_path, I290)
    first = generator.generate(tmp_path)
    page = (tmp_path / generator.PAGE).read_text(encoding="utf-8")

    assert first.written and first.drawn == 1
    assert "```kolo" not in page
    assert f"](../{first.pictures[0].as_posix()})" in page
    assert "Opus: drží místně · Fable: padla" in page
    assert "> !! (RemoteFox, 8. 11. 02:24:25, chat) „chceme najit vrchni level“" in page
    assert Image.open(tmp_path / first.pictures[0]).size[0] > 800

    again = generator.generate(tmp_path)
    assert not again.written and again.drawn == 0 and again.removed == []

    write_registers(tmp_path, 'slovo = "qokeody"\nnatoceni = [-30]\n')
    changed = generator.generate(tmp_path)
    assert changed.drawn == 1 and changed.removed == first.pictures
    assert not (tmp_path / first.pictures[0]).exists()


def test_a_state_outside_the_list_fails_loud(tmp_path: Path) -> None:
    write_registers(tmp_path, I290)
    path = tmp_path / generator.THEORIES
    path.write_text(path.read_text(encoding="utf-8").replace('stav = { Opus = "drží místně", Fable = "padla" }', 'stav = "asi"'), encoding="utf-8")

    with pytest.raises(ValueError, match="state"):
        generator.generate(tmp_path)


def write_registers(root: Path, block: str) -> None:
    (root / "remotefox").mkdir(exist_ok=True)
    (root / generator.THEORIES).write_text(THEORIES.format(block=block), encoding="utf-8")
    (root / generator.TASKS).write_text(TASKS, encoding="utf-8")
