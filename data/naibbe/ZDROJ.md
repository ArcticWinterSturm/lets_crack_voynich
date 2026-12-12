# Source of the files in `data/naibbe/`

The files are a selection from the repository of the author of the Naibbe cipher:

- repository: <https://github.com/greshko/naibbe-cipher>
- commit: `f2675ec5dd275268bc64dd48ea64fc0e0e9827a2` (29 May 2026)
- downloaded: 3 Oct 2026 (`git clone --depth 1`), without the `.git` directory

The licence is a modified MIT (text in `README.md` and in the header of `naibbe.py`) with an obligation to cite the original paper:

> Greshko, Michael A. (2025). The Naibbe cipher: a substitution cipher that encrypts Latin and Italian as Voynich Manuscript-like ciphertext. Cryptologia. <https://doi.org/10.1080/01611194.2025.2566408>

## What is here

| file | what it is |
|---|---|
| `references/naibbe_tables.csv` | the cipher's tables: 414 items (six tables × 23 letters × whole word, front piece, back piece) |
| `naibbe.py` | the author's encryption script (deck of 52 cards, 17/36 split); needs `pandas` |
| `naibbe_v2.py` | a newer version (deck of 78 cards, also guards against two compound words matching); not used in the project's tests |
| `decrypt_naibbe.py` | the author's decryption script |
| `input/examples/nathist_book16.txt` | input: Pliny, Naturalis historia, book 16 |
| `input/examples/divina_commedia.txt` | input: the Divine Comedy |
| `encrypted/nathist_output_ciphertext.txt` | the author's finished ciphertext of Pliny (34,764 words) |
| `encrypted/nathist_output_ciphertext_respaced.txt` | the same with randomly dropped spaces (3%) |
| `respaced_plaintext/nathist_pre_encryption_respaced_plaintext.txt` | the plaintext of Pliny split into pieces of one and two letters, aligned line by line with the ciphertext |
| `encrypted/examples/`, `respaced_plaintext/gallic_…` | short samples |
| `LICENSE`, `README.md` | the licence and a description of the repository |

## What was not downloaded

`figure_utils/` (106 MB, source material for the paper's figures including foreign corpora), `decrypted/`, `references/voynichesque_*` (tuning of another cipher by the same author), the ciphertext and split text of the Divine Comedy (it can be produced again from `naibbe.py`), `.ipynb` notebooks.

The files are data. They are used by `scripts/archive/analysis/naibbe_tests.py`.
