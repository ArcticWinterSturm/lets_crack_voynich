import ctypes
import shutil

import pytest

from box import native

SOURCE = """
#define EXPORT __attribute__((visibility("default")))
EXPORT int add_abi(void) { return 7; }
EXPORT int add(int a, int b) { return a + b; }
"""


@pytest.fixture
def library(tmp_path):
    name = native.variant()
    cc, nm, _ = native.VARIANTS[name]
    if not shutil.which(cc) or not shutil.which(nm):
        pytest.skip(f"no {cc} here")
    source = tmp_path / "toy_native.c"
    source.write_text(SOURCE)
    return native.Library(source, frozenset({"add", "add_abi"}), variants={name: native.VARIANTS[name]})


def test_a_built_library_loads_through_ctypes_on_this_machine(library):
    shas = native.build(library)
    assert set(shas) == {native.variant()} and library.module.exists()
    lib = native.load(library)
    lib.add.restype = ctypes.c_int
    lib.add.argtypes = [ctypes.c_int, ctypes.c_int]
    assert lib.add_abi() == 7 and lib.add(40, 2) == 42


def test_a_stale_build_or_a_missing_variant_fails_loud(library):
    with pytest.raises(native.NativeError, match="missing"):
        native.load(library)
    native.build(library)
    with pytest.raises(native.NativeError, match="no build for"):
        native.load(library, "riscv64")
    library.source.write_text(SOURCE + "\n")
    with pytest.raises(native.NativeError, match="changed since the build"):
        native.load(library)


def test_exports_other_than_declared_are_refused(library, tmp_path):
    wrong = native.Library(library.source, frozenset({"add"}), variants=library.variants)
    with pytest.raises(native.NativeError, match="exports"):
        native.build(wrong)


@pytest.mark.integration
def test_wheel_vm_c_builds_to_the_bytes_build_wheel_vm_shipped(tmp_path):
    """The pattern is build_wheel_vm.py's: wheel_vm.c (copied, wheel_vm itself untouched) builds bit for bit to wheel_vm_lib.py's objects with this machine's compilers."""
    import build_wheel_vm
    import wheel_vm_lib

    if not all(shutil.which(cc) and shutil.which(nm) for cc, nm, _ in native.VARIANTS.values()):
        pytest.skip("no cross compiler here")
    source = tmp_path / "wheel_vm.c"
    source.write_bytes(build_wheel_vm.SOURCE.read_bytes())
    shas = native.build(native.Library(source, frozenset(build_wheel_vm.EXPORTS)))
    assert shas == {name: entry["sha256"] for name, entry in wheel_vm_lib.LIBRARIES.items()}
