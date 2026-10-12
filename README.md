# Let's crack Voynich

Hobby výzkum Voynichova rukopisu. Neluštíme ho: vyškrtáváme, co to být nemůže, a měříme, co text dělá. Dokumenty jsou česky, skripty anglicky.

*A hobby study of the Voynich manuscript. The documents are in Czech.*

**Číst tady: http://kitakitsune.org/sync/tmp/voynich/**

## Kde začít

- [`KARTA.md`](KARTA.md): stav na jedné stránce
- [`ZMENY.md`](ZMENY.md): co je nového
- [`remotefox_teorie.md`](remotefox_teorie.md): pracovní teorie, co ji podporuje a co ne
- [`remotefox_analyza_kola_pokusy.md`](remotefox_analyza_kola_pokusy.md): kolo na f57v a sloupce značek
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
