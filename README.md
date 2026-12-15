# Let's crack Voynich

A hobby study of the Voynich manuscript. We take the wheel on f57v as an enciphering aid and look for how it is used to encipher: wheel machines read the manuscript in the wheel alphabet, and brute force on the machines of the pool searches for the one that reads it as a language. What the text does, we measure as a narrowing of the search. The documents and scripts are in English; the archive in `docs/archiv/` stays in Czech.

*A hobby study of the Voynich manuscript.*

**Read here: http://kitakitsune.org/sync/tmp/voynich/**

**Discuss on Reddit: https://www.reddit.com/r/LetsCrackVoynich/**

## Where to start

- [`docs/archiv/KARTA_2026-10-29.md`](docs/archiv/KARTA_2026-10-29.md): the state on one page
- [`ZMENY.md`](ZMENY.md): what is new
- [`docs/distributed/system.md`](docs/distributed/system.md): how we measure and crack
- [`remotefox/remotefox_abeceda.md`](remotefox/remotefox_abeceda.md): the wheel alphabet, how the manuscript is read
- [`remotefox/remotefox_teorie.md`](remotefox/remotefox_teorie.md): the working theory, what supports it and what does not
- [`remotefox/remotefox_analyza_kola.md`](remotefox/remotefox_analyza_kola.md): the wheel on f57v and folio f66r
- [`docs/FAKTA.md`](docs/FAKTA.md): tables of measurements

## How to run it

You need [uv](https://docs.astral.sh/uv/).

```
cd data && PYTHONPATH=../scripts uv run --project .. python ../scripts/<skript>.py
uv run python scripts/build_site.py
uv run pytest tests
```

## Data

- Transcription: ZL3b (René Zandbergen, Gabriel Landini), [voynich.nu](https://www.voynich.nu/)
- Scans: Beinecke MS 408, Yale University Library
