"""Extract Fig. 1 from accepted QE output. Requires the original project tree."""
from pathlib import Path
from xml.etree import ElementTree as ET
import csv, numpy as np
D=Path(__file__).resolve().parent
root=D.parents[1]/'stage5'
out=[]
for L,geometry,method in [(l,g,m) for l in (5,7) for g,m in [('Fixed','SCF'),('Relaxed','SCF'),('Relaxed','Probe')]]:
    for face in ['Al','Gd']:
        case=f'{face}{L}-G'
        d=root/case
        if geometry=='Relaxed':
            folder=root/'continuation'/('recovery' if face=='Al' else '.') if L==5 else root/'seven/resume'
            d=folder/(case+'-relax')
            assert 'bfgs converged' in (d/'pw.out').read_text()
        assert 'JOB DONE' in (d/'pw.out').read_text()
        xml=d/'scf.xml'
        x=ET.parse(xml).find('output')
        assert x.findtext('convergence_info/scf_conv/convergence_achieved').strip()=='true'
        assert x.find('.//monkhorst_pack').attrib==dict(nk1='2',nk2='2',nk3='1',k1='1',k2='1',k3='0')
        if geometry=='Relaxed':
            assert x.findtext('convergence_info/opt_conv/convergence_achieved').strip()=='true'
            force=abs(np.fromstring(x.findtext('forces'),sep=' ')).max()*2
            assert force<5e-4
            print(case,'force Ry/bohr',force,'eV/A',force*13.605693123/.529177210903,'moment',x.findtext('magnetization/total'))
        cell=x.find('atomic_structure/cell')
        ratio=float(cell.findtext('a2').split()[1])/float(cell.findtext('a1').split()[0])
        ions=x.findall('atomic_structure/atomic_positions/atom')
        n=sum(a.get('name').startswith('Gd') for a in ions)//2
        assert n==(L+(1 if face=='Gd' else -1))//2
        if method=='Probe':
            xml=d/'star-david/accepted.xml'
            assert 'JOB DONE' in (xml.parent/'bands.out').read_text()
        b=ET.parse(xml).find('output/band_structure')
        r=int(float(b.findtext('nelec'))/2)
        k,=[v for v in b.findall('ks_energies') if np.allclose(np.fromstring(v.findtext('k_point'),sep=' '),
            [.25,.25/ratio,0.],atol=1e-7,rtol=0)]
        e=np.fromstring(k.findtext('eigenvalues'),sep=' ').reshape(2,-1)*27211.386246
        z=(e[0]-e[1])[r-8:r]
        s=np.sqrt((z*z).mean())
        assert np.isfinite(s) and len(z)==8
        if L==7 and geometry=='Relaxed' and method=='SCF':
            saved,=[a for a in csv.DictReader((d/'scf_comparison.csv').open()) if a['case']==d.name and float(a['kx'])==.25]
            assert abs(s-float(saved['rms8_meV']))<1e-7
        if method=='Probe' or geometry=='Fixed':
            filt=d/'spectra.csv' if method=='Probe' else root/'spectra.csv'
            saved,=[a for a in csv.DictReader(filt.open()) if float(a['kx'])==.25 and float(a['ky'])==.25
                    and (method=='Probe' or (a['case']==case and a['source']=='scf'))]
            assert abs(s-float(saved['rms8_meV']))<1e-7
        out.append(dict(L=L,geometry=geometry,method=method,face=face,N=n,rank=r,S8_meV=s,
            **{f'D_r_minus_{7-i}_meV':v for i,v in enumerate(z)},xml=str(xml.relative_to(root))))
        print(case,geometry,method,n,r,round(s,7))
with (D/'stack.csv').open('w',newline='') as f:
    w=csv.DictWriter(f,fieldnames=out[0]); w.writeheader(); w.writerows(out)
