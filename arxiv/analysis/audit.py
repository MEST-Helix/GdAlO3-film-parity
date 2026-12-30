"""Audit the new data from QE XML, independently of tabulated energy and spectral metrics."""
from pathlib import Path
import xml.etree.ElementTree as ET
import numpy as np
import csv
here=Path(__file__).resolve().parent
s5=here.parents[1]/'stage5'
s6=here.parents[1]/'stage6'
s7=here.parents[1]/'stage7'
ref=[s5/'continuation/recovery/Al5-G-relax',s5/'continuation/Gd5-G-relax']
def table(n,items):
    with (here/n).open('w',newline='') as f:
        w=csv.DictWriter(f,fieldnames=items[0])
        w.writeheader();w.writerows(items)
def read(d):
    assert 'JOB DONE' in (d/'pw.out').read_text()
    x=ET.parse(d/'scf.xml').find('output')
    assert x.findtext('convergence_info/scf_conv/convergence_achieved').strip()=='true'
    return x
def coords(x):
    return np.array([np.fromstring(a.text,sep=' ') for a in x.findall('atomic_structure/atomic_positions/atom')])*.529177210903
def energy(x):
    return np.array([float(x.findtext('total_energy/'+k)) for k in ['etot','demet']])*27211.386246
rows=[]
for case,n,g in [('Al5',4,ref[0]),('Gd5',6,ref[1]),
                 ('Al7',6,s5/'seven/resume/Al7-G-relax'),('Gd7',8,s5/'seven/resume/Gd7-G-relax')]:
    fixed=s5/(case+'-G')
    initial=read(fixed)
    final=read(g)
    def cell(x):
        return np.array([a.text.split() for a in x.find('atomic_structure/cell')],float)
    assert np.allclose(cell(initial),cell(final),rtol=0,atol=1e-7)
    assert [a.get('name') for a in initial.findall('atomic_structure/atomic_positions/atom')]==[
        a.get('name') for a in final.findall('atomic_structure/atomic_positions/atom')]
    assert sum(a.get('name').startswith('Gd') for a in final.findall('atomic_structure/atomic_positions/atom'))==n
    gain=(energy(initial)[0]-energy(final)[0])/n
    ions=final.findall('atomic_structure/atomic_positions/atom')
    cations=[i for i,a in enumerate(ions) if a.get('name').startswith(('Al','Gd'))]
    z=np.sort(coords(final)[cations,2])
    assert len(z)==2*int(case[-1]) and max(z[1]-z[0],z[-1]-z[-2])<1e-4
    span_nm=(z[-2:].mean()-z[:2].mean())/10
    for relax in [False,True]:
        d1=g if relax else fixed
        if case.endswith('5'):
            d2=s6/(case+'-parallel-relax') if relax else s5/(case+'-parallel')
        else:
            d2=s5/'Al7-check/parallel' if case=='Al7' and not relax else s7/(case+'-parallel'+('-relax' if relax else ''))
        a=final if relax else initial
        b=read(d2)
        states=[(d1,a),(d2,b)]
        assert np.allclose(cell(b),cell(a),rtol=0,atol=1e-7)
        if not relax:assert np.allclose(coords(a),coords(b),atol=1e-7,rtol=0)
        if relax:
            for d,x in states:
                assert 'bfgs converged' in (d/'pw.out').read_text().lower()
                assert x.findtext('convergence_info/opt_conv/convergence_achieved').strip()=='true'
                assert abs(np.fromstring(x.findtext('forces'),sep=' ')).max()*2<.000501
        for _,x in states:
            for key in ['band_structure/nelec','band_structure/nbnd_up','basis_set/ecutwfc','basis_set/ecutrho']:
                assert float(initial.findtext(key))==float(x.findtext(key))
            assert x.find('.//monkhorst_pack').attrib==dict(nk1='2',nk2='2',nk3='1',k1='1',k2='1',k3='0')
            assert abs(2*float(x.find('band_structure/smearing').get('degauss'))-.01)<1e-7
        delta,smear=(energy(b)-energy(a))/n
        row=dict(case=case,relaxed=relax,nGd=n,F_G_eV=energy(a)[0]/1000,F_P_eV=energy(b)[0]/1000,
                 dF_meV_Gd=delta,half_meV_Gd=delta-smear/2,net_P_muB=float(b.findtext('magnetization/total')),
                 R_G_meV_Gd=gain if relax else '',G_cation_span_nm=span_nm if relax else '')
        rows.append(row)
table('energies.csv',rows)
rows=[]
for case,d in [('reference',ref[0]),('top',s6/'tight/Al5-top'),('both',s6/'Al5-both')]:
    x=read(d)
    delta=coords(x)-coords(read(ref[0]))
    wanted=np.zeros_like(delta)
    for j,a in enumerate(csv.DictReader((d/'layers.csv').open())):
        if a['element']=='O' and case!='reference':
            if a['plane']=='5':wanted[j,2]=-.05
            if a['plane']=='1' and case=='both':wanted[j,2]=.05
    assert np.allclose(delta,wanted,atol=1e-6)
    print(case,'O displaced',np.count_nonzero(wanted),'moment',float(x.findtext('magnetization/total')))
    E={}
    for group in ['star','axes']:
        sub=d/(group+'-david')
        assert 'JOB DONE' in (sub/'bands.out').read_text()
        for k in ET.parse(sub/'accepted.xml').findall('output/band_structure/ks_energies'):
            v=np.fromstring(k.findtext('k_point'),sep=' ')
            xy=round(v[0],6),round(v[1]*5.301/5.251,6)
            e=np.fromstring(k.findtext('eigenvalues'),sep=' ').reshape(2,-1)[:,85:93]*27211.386246
            E[xy]=e
            ds=e[0]-e[1]
            rows.append(dict(case=case,kx=xy[0],ky=xy[1],rms8_meV=np.mean(ds**2)**.5,
                             **{f'D{i+86}':z for i,z in enumerate(ds)}))
    assert len(E)==7
    mir=max(abs(e-E[-u,v][::-1]).max() for (u,v),e in E.items() if u*v)
    ax=max(abs(e[0]-e[1]).max() for (u,v),e in E.items() if not u*v)
    print('mirror and axes',mir,ax)
table('oxygen.csv',rows)
