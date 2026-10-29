# Let's crack Voynich

Hobby výzkum Voynichova rukopisu. Kolo na f57v bereme jako šifrovací pomůcku a hledáme, jak se jím šifruje: stroje kola čtou rukopis v abecedě kola a hrubá síla na strojích poolu hledá ten, který ho přečte jako jazyk. Co text dělá, měříme jako zúžení hledání. Dokumenty jsou česky, skripty anglicky.

*A hobby study of the Voynich manuscript. The documents are in Czech.*

**Číst tady: http://kitakitsune.org/sync/tmp/voynich/**

## Kde začít

- [`docs/archiv/KARTA_2026-10-29.md`](docs/archiv/KARTA_2026-10-29.md): stav na jedné stránce
- [`ZMENY.md`](ZMENY.md): co je nového
- [`docs/distributed/system.md`](docs/distributed/system.md): jak měříme a luštíme
- [`remotefox/remotefox_abeceda.md`](remotefox/remotefox_abeceda.md): abeceda kola, jak se rukopis čte
- [`remotefox/remotefox_teorie.md`](remotefox/remotefox_teorie.md): pracovní teorie, co ji podporuje a co ne
- [`remotefox/remotefox_analyza_kola.md`](remotefox/remotefox_analyza_kola.md): kolo na f57v a list f66r
- [`docs/FAKTA.md`](docs/FAKTA.md): tabulky měření

## Jak to pustit

Potřebuješ [uv](https://docs.astral.sh/uv/).

```
cd data && PYTHONPATH=../scripts uv run --project .. python ../scripts/<skript>.py
uv run python scripts/build_site.py
uv run pytest tests
```

## Data

- Přepis: ZL3b (René Zandbergen, Gabriel Landini), [voynich.nu](https://www.voynich.nu/)
- Skeny: Beinecke MS 408, Yale University Library
