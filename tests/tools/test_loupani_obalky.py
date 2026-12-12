import tomllib
from pathlib import Path

import pytest
from PIL import Image
from tools import loupani_obalky as generator
from box.wheel import thread
from figures import thread_word_figure as figure

REPO = Path(__file__).resolve().parents[2]

I290 = 'slovo = "qokeeody"\nnatoceni = [-30]\n'
THEORIES = '''
[stranka]
nadpis = "Peeling the envelope"
uvod = "Introduction."
co_delame = "What we are doing."
kde_stojime = "Where we stand."
jak_cist = "How to read."

[[stranka.jeho]]
cas = "8 Nov 02:24:25"
kde = "chat"
text = "we want to find the top level"

[[teorie]]
id = "L01"
nazev = "The path of thread I290"
kdo = "Fable"
stav = {{ Opus = "holds locally", Fable = "failed" }}
tvrdi = "Four words from one thread."
kolo = """
```kolo
{block}```
"""
'''
TASKS = '''
[[ukol]]
id = "LU1"
co = "Try one line down"
teorie = ["L01"]
kdo = "Opus"
stav = "proposed"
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


def test_the_beak_on_a_place_puts_the_v_of_the_disc_on_it() -> None:
    by_beak = figure.Setting.parse(tomllib.loads('slovo = "qokeeody"\nzobacek = "170 q4"\n'))
    assert by_beak.turns == (thread.turn_of(63, 3),) and by_beak.turns[0] == pytest.approx(-15.425)
    [beak] = figure.beaks(by_beak)
    assert beak.ring == 3 and figure.pointed_text(beak.aims) == "170 q4"

    by_r4 = figure.Setting.parse(tomllib.loads('slovo = "qokeeody"\nzobacek = "r4 170 q4"\n'))
    assert by_r4.turns == (thread.turn_of(63, 4),) and [b.title() for b in figure.beaks(by_r4)] == ["zobáček v r4 na 170 q4"]

    two = figure.Setting.parse(tomllib.loads('slovo = "qokar"\nseskupeni = "12|3|4"\nzobacek = ["170 q4", "171 q4"]\n'))
    assert two.turns == (thread.turn_of(63, 3), thread.turn_of(64, 4))
    assert [b.title() for b in figure.beaks(two)] == ["zobáček v r3 na 170 q4", "zobáček v r4 na 171 q4"]


def test_the_stored_blocks_keep_their_turns() -> None:
    theories, tasks = (tomllib.loads((REPO / path).read_text(encoding="utf-8")) for path in (generator.THEORIES, generator.TASKS))
    blocks = generator.KOLO.findall(generator.render_page(theories, tasks))
    assert len(blocks) >= 20
    for body in blocks:
        block = tomllib.loads(body)
        setting = figure.Setting.parse(block)
        assert "zobacek" not in block
        if block.get("natoceni", [0.0]) != figure.AUTO:
            assert setting.turns == tuple(float(turn) for turn in block.get("natoceni", [0.0]))


def test_axor_is_said_by_beak_and_thread_not_degrees() -> None:
    solution = figure.solve(figure.Setting.parse(tomllib.loads('slovo = "axor"\nnatoceni = [-30]\n')))

    [beak] = figure.beaks(solution.setting)
    assert beak.legend().startswith("▲ r3, r4, střed: zobáček v r3 mezi 169v q4 „v“ a t q4, blíž 169v q4 „v“; v r4 na 170 q4, čtvrt místa k s q4, nad ním r1 „e“ (shkeal)")
    assert "zobáček v r3 mezi 169v q4 „v“ a t q4" in figure.title(solution.setting, solution)
    assert figure.thread_text(solution.setting, figure.arc_middle(solution.threads[0])).startswith("přes: řada x q3")


def test_a_turned_row_is_read_in_its_own_frame() -> None:
    setting = figure.Setting.parse(tomllib.loads('slovo = "qokar"\nseskupeni = "1|2|34"\nnatoceni = [-30, -30]\n'))
    row, inner = figure.beaks(setting)
    assert row.above is None and row.aims.ring == 1
    assert inner.ring == 3 and figure.pointed_text(inner.aims) == "e q4, čtvrt místa k y q4"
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
    assert "Opus: holds locally · Fable: failed" in page
    assert "> !! (RemoteFox, 8 Nov 02:24:25, chat) \"we want to find the top level\"" in page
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
    path.write_text(path.read_text(encoding="utf-8").replace('stav = { Opus = "holds locally", Fable = "failed" }', 'stav = "maybe"'), encoding="utf-8")

    with pytest.raises(ValueError, match="state"):
        generator.generate(tmp_path)


def write_registers(root: Path, block: str) -> None:
    (root / "remotefox").mkdir(exist_ok=True)
    (root / generator.THEORIES).write_text(THEORIES.format(block=block), encoding="utf-8")
    (root / generator.TASKS).write_text(TASKS, encoding="utf-8")
