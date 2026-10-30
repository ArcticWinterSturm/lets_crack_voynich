# Nativní kód lamače: `box.native`

Jeden vzor, jak z C zdroje postavit sdílené objekty, které jdou do poolu se skripty, a jak je načíst přes ctypes. Dřív ho měl každý nativní modul vlastní kopií (`lamac_native`, `native_sieve`, `inverse_native`, `wheel_vm`); první tři jsou od fáze 1a v archivu (`scripts/archive/`, nespouštějí se) a zůstaly, jak byly; `wheel_vm` je zamčený do VM2 a má svou kopii dál. Nový nativní kód (i VM2) bere tenhle.

## Jak to zavolat

```python
from box import native

library = native.Library(SCRIPTS / "muj_lamac.c", frozenset({"ml_abi", "ml_score"}))
native.build(library)            # jednou na stroji s kompilátory: píše muj_lamac_lib.py vedle zdroje (jde do gitu a do poolu)
lib = native.load(library)       # na stroji: varianta podle CPU, přes memfd
lib.ml_score.restype = ctypes.c_double   # funkce a ABI si deklaruje volající
```

## Co a proč

| jméno | co |
|---|---|
| `Library(source, exports, cflags, variants)` | zdroj a modul `<jméno>_lib.py` vedle něj; `exports` = symboly, které objekt musí exportovat, a žádné jiné |
| `build(library)` | každá varianta: hostitelský gcc pro x86_64 s FMA (`-mfma -mavx2`) a bez, křížový gcc pro aarch64; freestanding (bez libc a libm, žádný nedefinovaný symbol), `-ffp-contract=off`; objekty base64 se sha256 a sha256 zdroje do modulu |
| `variant()` | `aarch64`, `x86_64_fma` (FMA v příznacích CPU) nebo `x86_64` |
| `load(library, name=None)` | objekt pro tenhle stroj přes memfd; chybí build, zdroj se od buildu změnil (kde zdroj je: do poolu jde jen modul, `.c` ne), varianta chybí nebo nesedí sha256 = `NativeError` |

Proč modul s base64 a ne `.so`: balík kódu pro pool nese jen `.py` a `.json` (a `box/`), takže objekty jedou v modulu; sha256 zdroje hlídá, že se nepouští starý build.

## Testy

`tests/box/native/test_native.py`: hračka v C se postaví a načte, starý build a chybějící varianta padnou nahlas, jiné exporty se odmítnou; integration: `wheel_vm.c` (kopie) se postaví bajt po bajtu na objekty v `wheel_vm_lib.py` (30. 10.: x86_64_fma 5774f966, x86_64 2cec6bb4, aarch64 b4eb0be2, všechny shodné).
