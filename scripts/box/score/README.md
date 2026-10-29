# Skóre hledání: `box.score`

Co jedno hledání přes stroje rodiny našlo, jak se to zapíše a s jakou tolerancí. Fáze 1b refaktoringu sem přenesla jména, která živý kód bere z `geo_readback.py`, `wheel_e_inverse.py` a `lamac_view.py`; fáze 2 sem dá floory vln (`geo_readback*_floor`, tři v jeden, test parity na hotových checkpointech).

## Jak to zavolat

```python
from box.score import search_result

search_result.save(Path(args.checkpoint), record, push=True)   # na disk přes .tmp, při běhu v poolu i do store (box.job)
print(search_result.fmt(0.1234))                               # 0.123; celé číslo a text beze změny
```

## Moduly

| modul | co | odkud |
|---|---|---|
| `search_result` | `SearchResult`, `TOL` (tolerance čtení, stupně), `save`, `fmt` | `geo_readback.py`, doslova |
