# Native code of the cracker: `box.native`

One pattern for building shared objects from C source that go to the pool with the scripts, and for loading them through ctypes. Earlier every native module had its own copy (`lamac_native`, `native_sieve`, `inverse_native`, `wheel_vm`); the first three have been in the archive since phase 1a (`scripts/archive/`, not run) and stayed as they were; `wheel_vm` is locked into VM2 and keeps its own copy. New native code (including VM2) takes this one.

## How to call it

```python
from box import native

library = native.Library(SCRIPTS / "muj_lamac.c", frozenset({"ml_abi", "ml_score"}))
native.build(library)            # once on a machine with compilers: writes muj_lamac_lib.py next to the source (goes to git and to the pool)
lib = native.load(library)       # on the machine: a CPU-dependent variant, through memfd
lib.ml_score.restype = ctypes.c_double   # the caller declares functions and ABI
```

## What and why

| name | what |
|---|---|
| `Library(source, exports, cflags, variants)` | source and the module `<name>_lib.py` next to it; `exports` = the symbols the object must export, and no others |
| `build(library)` | every variant: host gcc for x86_64 with FMA (`-mfma -mavx2`) and without, cross gcc for aarch64; freestanding (no libc and libm, no undefined symbol), `-ffp-contract=off`; objects in base64 with sha256 and the sha256 of the source go into the module |
| `variant()` | `aarch64`, `x86_64_fma` (FMA in the CPU flags) or `x86_64` |
| `load(library, name=None)` | the object for this machine through memfd; missing build, source changed since the build (where the source is: only the module goes to the pool, not the `.c`), missing variant or a sha256 mismatch = `NativeError` |

Why a module with base64 and not a `.so`: the code bundle for the pool carries only `.py` and `.json` (and `box/`), so the objects travel in a module; the sha256 of the source guards against running an old build.

## Tests

`tests/box/native/test_native.py`: a toy in C is built and loaded, an old build and a missing variant fail loudly, other exports are rejected; integration: `wheel_vm.c` (a copy) is built byte for byte onto the objects in `wheel_vm_lib.py` (30 Oct: x86_64_fma 5774f966, x86_64 2cec6bb4, aarch64 b4eb0be2, all identical).
