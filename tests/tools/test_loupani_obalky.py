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


@pytest.mark.parametrize("block", [
    'slovo = "qokar"\nbarva = "modrá"\n',
    'slovo = "qokar"\nnatoceni = [-30, 10]\n',
    'slovo = "qokar"\nrezy = "lr"\n',
    'natoceni = [-30]\n',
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
