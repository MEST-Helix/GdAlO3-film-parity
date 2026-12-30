"""Independent fixed-potential threshold check. Does not replace the Fig. 2 series."""
from pathlib import Path
import csv
import re
from xml.etree import ElementTree as ET
import numpy as np

D = Path(__file__).resolve().parent
film = D.parents[1]/'stage5/seven/resume/Gd7-G-relax'
results = []
ref = ET.parse(film/'scf.xml').find('output')
sites = lambda x: np.array([a.text.split() for a in x.findall('atomic_structure/atomic_positions/atom')],float)
for folder,tol in [('star-david',1e-8),('pair-10',1e-10)]:
    d = film/folder
    log = (d/'bands.out').read_text()
    assert 'JOB DONE' in log and not re.search('not converged|Error in routine|NaN',log)
    assert float(re.search(r'ethr\s*=\s*(\S+),',log)[1])==tol
    x=ET.parse(d/'accepted.xml').find('output')
    assert np.allclose(sites(x),sites(ref),rtol=0,atol=1e-7)
    b=x.find('band_structure')
    assert float(b.findtext('nelec'))==282 and int(b.findtext('nbnd_up'))==int(b.findtext('nbnd_dw'))==165
    for k in b.findall('ks_energies'):
        u,v,w=np.fromstring(k.findtext('k_point'),sep=' ')*[1,5.301/5.251,1]
        if v<0:continue
        assert np.allclose([abs(u),v,w],[.25,.25,0],rtol=0,atol=1e-8)
        e=np.fromstring(k.findtext('eigenvalues'),sep=' ').reshape(2,165)
        assert np.isfinite(e).all() and np.diff(e).min()>-1e-7
        diff=(e[0]-e[1])[133:141]*27211386.246
        results.append(dict(ethr_Ry=tol,kx=u,ky=round(v,6),S8_ueV=np.linalg.norm(diff)/np.sqrt(8),
                            **{f'D{j}_ueV':val for j,val in enumerate(diff,134)}))
        print(folder,u,'D141, S8 (micro-eV)',diff[-1],results[-1]['S8_ueV'])
assert len(results)==4 and len({(r['ethr_Ry'],r['kx']) for r in results})==4
with (D/'pt_check.csv').open('w',newline='') as f:
    writer=csv.DictWriter(f,fieldnames=results[0])
    writer.writeheader()
    writer.writerows(results)
