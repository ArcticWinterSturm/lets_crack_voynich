# Naibbe: a known cipher that writes Voynich-like text

Michael A. Greshko (2025), *The Naibbe cipher: a substitution cipher that encrypts Latin and Italian as Voynich Manuscript-like ciphertext*, Cryptologia, https://doi.org/10.1080/01611194.2025.2566408. MIT licence with the citation clause (`LICENSE_GRESHKO`); the generator's own header carries it as well.

A text with a known message written by a known procedure without a wheel. A property of the manuscript that Naibbe also has does not speak for the wheel; a judge that cannot read Naibbe's plaintext back has no power on this kind of cipher.

| file | what | sha256 |
|---|---|---|
| `naibbe_ciphertext.txt` | ciphertext, 1,063 lines, 34,809 words, one line per plaintext line | `0a513353…` |
| `normalized_plaintext.txt` | the Latin plaintext of the same lines (Pliny, *Naturalis historia* XVI, letters only) | `ef16528b…` |
| `naibbe_cv_vc_reuse.py` | the generator that wrote them (CV respacing, short- and long-range reuse, 3 % of spaces dropped) | `542fbd28…` |
| `LICENSE_GRESHKO` | the licence | `07858c1f…` |

Taken unchanged from [alxbouchard/voynich-research](https://github.com/alxbouchard/voynich-research), `voynich_20261028/controls/` (the run of 28 Oct 2026, its own generator and input), 16 Dec 2026.
