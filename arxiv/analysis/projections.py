import csv, re, numpy as np
from pathlib import Path
from xml.etree import ElementTree as ET
HA=27.211386246
base=Path('arxiv/analysis')
all_rows=[]
for name,ref in [('Al5',Path('stage5/continuation/recovery/Al5-G-relax')),
                 ('Gd5',Path('stage5/continuation/Gd5-G-relax'))]:
    atoms=list(csv.DictReader((ref/'layers.csv').open()))
    d=Path('stage6')/('proj-'+name)
    row={'nbnd':int(ET.parse(ref/'scf.xml').findtext('output/band_structure/nbnd_up'))}
    log=(d/'proj.out').read_text()
    assert 'JOB DONE' in log
    labels=re.findall(r'state #\s*(\d+):\s*atom\s*(\d+).*?\(l=\s*(\d+)',log)
    t=ET.parse(d/'atomic_proj.xml')
    h=t.find('HEADER')
    nw=int(h.get('NUMBER_OF_ATOMIC_WFC'))
    assert [int(l[0]) for l in labels]==list(range(1,nw+1))
    z=np.array([int(atoms[int(j)-1]['plane']) for i,j,l in labels])
    masks=np.array([z==p for p in range(1,6)])
    assert masks.sum()==nw
    b=ET.parse(ref/'scf.xml').find('output/band_structure')
    ef=float(b.findtext('fermi_energy'))*HA
    ks=b.findall('ks_energies')
    nb=row['nbnd'];nk=len(ks)
    blocks=t.findall('.//PROJS')
    assert len(blocks)==2*nk
    grid=np.arange(-1000,1001,5)/1000
    states=[];spectra=[];stats=[]
    for i,k in enumerate(ks):
        q=np.fromstring(k.findtext('k_point'),sep=' ')
        xy=dict(kx=round(q[0],6),ky=round(q[1]*5.301/5.251,6))
        e=np.fromstring(k.findtext('eigenvalues'),sep=' ').reshape(2,nb)*HA
        w=[]
        for spin in range(2):
            j=spin*nk+i
            assert np.allclose(np.fromstring(t.findall('.//K-POINT')[j].text,sep=' '),q,atol=1e-7)
            assert np.max(abs(np.fromstring(t.findall('.//E')[j].text,sep=' ')*HA/2-e[spin]))<1e-6
            vec=[]
            for a,v in enumerate(blocks[j]):
                assert int(v.get('spin'))==spin+1 and int(v.get('index'))==a+1
                vec.append((np.fromstring(v.text,sep=' ').reshape(nb,2)**2).sum(1))
            weight=masks@np.stack(vec)
            assert weight.shape==(5,nb) and weight.sum(0).max()<1.001 and np.isfinite(weight).all()
            w.append(weight)
            for l in range(nb):
                states.append(dict(**xy,spin=['up','down'][spin],rank=l+1,E_eV=e[spin,l]-ef,
                            **{f'P{p+1}':a for p,a in enumerate(weight[:,l])},total=weight[:,l].sum()))
        for sigma in (.02,.05,.1):
            g=np.exp(-.5*((grid-e[:,:,None]+ef)/sigma)**2)/(sigma*np.sqrt(2*np.pi))
            up,dn=np.stack(w)@g
            diff=up-dn
            for j,y in enumerate(grid):
                for p in range(5):
                    spectra.append(dict(**xy,sigma_eV=sigma,E_eV=y,plane=p+1,up=up[p,j],down=dn[p,j],difference=diff[p,j]))
            win=abs(grid)<=.5
            den=(up+dn)[:,win].sum(1)
            outer=den[0]+den[-1]
            assert outer>1e-6
            center=''
            if name=='Al5':
                avg=e.mean(0)
                g0=np.exp(-.5*((grid-avg[:,None]+ef)/sigma)**2)/(sigma*np.sqrt(2*np.pi))
                u0,d0=np.stack(w)@g0
                center=abs((u0[-1]-d0[-1])[win]).sum()/(u0[-1]+d0[-1])[win].sum()
            stats.append(dict(**xy,sigma_eV=sigma,
                PT_centered_top_contrast=center,
                surface_fraction=outer/den.sum(),
                top_contrast=abs(diff[-1,win]).sum()/den[-1],
                bottom_contrast=abs(diff[0,win]).sum()/den[0],
                surface_sum=abs((diff[-1]+diff[0])[win]).sum()/outer,
                surface_difference=abs((diff[-1]-diff[0])[win]).sum()/outer,
                all_contrast=abs(diff.sum(0)[win]).sum()/den.sum()))

    all_rows.extend(dict(film=name,**s) for s in spectra if s['kx']==.25 and s['sigma_eV']==.05 and abs(s['E_eV'])<=.5)
    expected=list(csv.DictReader((d/'contrast.csv').open()))
    assert len(stats)==len(expected)
    for s,t in zip(stats,expected):
        for k,v in s.items():
            if v!='':assert abs(v-float(t[k]))<1.e-8
with (base/'layers.csv').open('w',newline='') as fh:
    writer=csv.DictWriter(fh,fieldnames=all_rows[0])
    writer.writeheader();writer.writerows(all_rows)
