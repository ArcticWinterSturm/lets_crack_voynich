import itertools
from pathlib import Path
import numpy as np
from vm2 import asm
from vm2 import core
from vm2 import lattices
from bruteforcers.short_programs import reading

def machine():
    compiled=asm.compile_program(asm.parse(Path(__file__).with_name('delta.vm2').read_text()))
    names=[str(i) for i in range(17)]
    universe=reading.Universe([(n,) for n in names],names,np.arange(18),np.arange(17))
    return core.Machine(compiled,universe.template())

def verify(positions,offsets):
    vm=machine()
    inputs=[]
    targets=[]
    indices=[]
    starts=[]
    for i,(row,offset) in enumerate(zip(positions,offsets,strict=True)):
        indices.extend([i]*(len(row)-1))
        starts.extend([True]+[False]*(len(row)-2))
        inputs.append((row[0],offset))
        targets.extend(int(x) for x in row[1:])
    text=core.Text(np.array(indices),np.array(starts),np.array(inputs))
    forms=[ [((str(x),),frozenset())] for x in targets]
    built=lattices.build(forms,vm.world,pieces='world',model=reading.flat_model(),one_piece=True,slip_cost=None)
    decoded=core.sections(vm,built.lattice,text,'best')
    letters=[x for (x,) in decoded.letters]
    written=core.forward(vm,text,letters,lengths=[1]*len(letters))
    assert written.words==[(x,) for x in targets]
    return np.array(letters)

if __name__=='__main__':
    cases=list(itertools.product(range(17),repeat=3))
    rows=[[p,(p+x-z)%17] for p,z,x in cases]
    got=verify(rows,[z for p,z,x in cases])
    assert np.array_equal(got,[x for p,z,x in cases])
    print(len(got),'single steps OK')
    rows=np.random.default_rng(16).integers(17,size=(64,18))
    assert np.array_equal(verify(rows,[4]*64),((np.diff(rows,axis=1)+4)%17).ravel())
    print('64 lines OK')
