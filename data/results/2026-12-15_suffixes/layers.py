"""Access the complete interval search and check its four-letter layer."""
import ctypes as c
from pathlib import Path
import sys
import numpy as np
from laws import devices
from matrix import N,table
from compare import SHORT


def wheel(work,r):
    lib = c.CDLL(str(work/"suffix.so"))
    terms = [v for v,_ in r[1]]+[v for k in (3,4) for pair in r[k] for v in pair]
    data = (c.c_char_p*len(terms))(*(x.encode() for x in terms))
    lib.build.restype = lib.layers.restype = lib.run.restype = None
    lib.build(data)
    lib.run.argtypes = [c.c_char_p,c.c_int,np.ctypeslib.ndpointer(np.int32,flags="C_CONTIGUOUS")]
    return lib


def suffix(lib,x):
    v = np.empty((4,len(x)),np.int32)
    lib.run(x.encode(),len(x),v)
    return v


if __name__=="__main__":
    work = Path(sys.argv[1])
    for name,r in zip(("drawn","deal"),devices()):
        lib = wheel(work,r)
        z = (c.c_int*10)()
        data = (c.c_uint8*N)()
        lib.layers(0,c.create_string_buffer(6),z,data)
        idx = np.arange(N)
        ok = np.logical_and.reduce([(idx//26**i)%26!=12 for i in range(4)])
        other = table(work,name)[:,SHORT]@np.array([1,2,4,8])
        assert np.array_equal(other[ok],np.ctypeslib.as_array(data)[ok])
        print(name,"length readable separating")
        for i in range(5):
            print(i+1,z[2*i],z[2*i+1])
