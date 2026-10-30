# Zdroj souborů v `data/naibbe/`

Soubory jsou výběr z repozitáře autora šifry Naibbe:

- repozitář: <https://github.com/greshko/naibbe-cipher>
- commit: `f2675ec5dd275268bc64dd48ea64fc0e0e9827a2` (29. 5. 2026)
- staženo: 3. 10. 2026 (`git clone --depth 1`), bez adresáře `.git`

Licence je upravená MIT (text v `README.md` a v hlavičce `naibbe.py`) s povinností citovat původní článek:

> Greshko, Michael A. (2025). The Naibbe cipher: a substitution cipher that encrypts Latin and Italian as Voynich Manuscript-like ciphertext. Cryptologia. <https://doi.org/10.1080/01611194.2025.2566408>

## Co tu je

| soubor | co to je |
|---|---|
| `references/naibbe_tables.csv` | tabulky šifry: 414 položek (šest tabulek × 23 písmen × celé slovo, přední kus, zadní kus) |
| `naibbe.py` | autorův šifrovací skript (balíček 52 karet, dělení 17/36); potřebuje `pandas` |
| `naibbe_v2.py` | novější verze (balíček 78 karet, hlídá i shodu dvou složených slov); v testech projektu nepoužitá |
| `decrypt_naibbe.py` | autorův dešifrovací skript |
| `input/examples/nathist_book16.txt` | vstup: Plinius, Naturalis historia, kniha 16 |
| `input/examples/divina_commedia.txt` | vstup: Božská komedie |
| `encrypted/nathist_output_ciphertext.txt` | autorův hotový šifrový text Plinia (34 764 slov) |
| `encrypted/nathist_output_ciphertext_respaced.txt` | totéž s náhodně vypuštěnými mezerami (3 %) |
| `respaced_plaintext/nathist_pre_encryption_respaced_plaintext.txt` | otevřený text Plinia rozdělený na kusy po jednom a dvou písmenech, řádek po řádku zarovnaný se šifrovým textem |
| `encrypted/examples/`, `respaced_plaintext/gallic_…` | krátké ukázky |
| `LICENSE`, `README.md` | licence a popis repozitáře |

## Co staženo není

`figure_utils/` (106 MB, podklady k obrázkům článku včetně cizích korpusů), `decrypted/`, `references/voynichesque_*` (ladění jiné šifry téhož autora), šifrový a rozdělený text Božské komedie (jde znovu vyrobit z `naibbe.py`), sešity `.ipynb`.

Soubory jsou data. Používá je `scripts/archive/analysis/naibbe_tests.py`.
