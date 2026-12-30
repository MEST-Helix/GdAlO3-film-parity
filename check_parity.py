import csv, numpy as np
from pathlib import Path
base=Path('stage5')
from ase.io import read
import spglib

def check(face):
    d=base/(face+'7-G')
    a=read(d/'slab.extxyz')
    p=np.array([int(r['plane']) for r in csv.DictReader((d/'layers.csv').open())])
    s=a.copy()
    ids=p.copy()
    for j in range(1,7):
        b=a[p>=4]
        b.translate([0,0,7.444*j])
        s+=b
        ids=np.r_[ids,p[p>=4]+4*j]
    for L in range(3,32,2):
        v=s[ids<=L]
        v.center(vacuum=9,axis=2)
        z=v.numbers
        N=(L+(1 if face=='Gd' else -1))//2
        spin=np.sign(v.get_initial_magnetic_moments())
        assert np.count_nonzero(spin)==(z==64).sum()==2*N
        f=v.get_scaled_positions()
        mat=v.cell.array
        ops=spglib.get_symmetry((mat,f,z),symprec=1e-5)
        got={}
        for R,t in zip(ops['rotations'],ops['translations']):
            assert (R==np.diag(np.diag(R))).all()
            label=''.join('+' if x==1 else '-' for x in R.diagonal())
            diff=(f@R.T+t)[:,None]-f[None]
            dist=np.linalg.norm((diff-np.rint(diff))@mat,axis=2)
            valid=(dist<1e-5)&(z[:,None]==z[None])
            assert (valid.sum(1)==1).all() and (valid.sum(0)==1).all()
            j=valid.argmax(1)
            u=ids[ids<=L]
            assert np.array_equal(u[j],u if R[2,2]>0 else L+1-u)
            sign=1 if np.array_equal(spin[j],spin) else -1
            assert np.array_equal(spin[j],sign*spin) and label not in got
            offset=.5 if label in ('-++','-+-','+--') else 0
            err=t-[offset,offset,0]
            assert abs(err-np.rint(err)).max()<1e-6
            got[label]=sign
        expected={'+++':1,'-++':-1}
        expected.update({'++-':1,'-+-':-1} if N%2 else {'---':-1,'+--':1})
        assert got==expected,(face,L,got)
        group=lambda sign:' '.join(sorted(k for k,v in got.items() if v==sign))
        yield dict(face=face,L=L,N_Gd=N,preserve=group(1),exchange=group(-1),
                   PT='---' in got,allowed='---' not in got)
if __name__=='__main__':
    rows=[r for f in ('Al','Gd') for r in check(f)]
    with open('stage6/parity.csv') as file:
        assert list(csv.DictReader(file))==[{k:str(v) for k,v in row.items()} for row in rows]
    print('verified',len(rows),'slabs')
