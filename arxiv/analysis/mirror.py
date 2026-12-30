"""Read the four relaxed fixed-potential spectra from QE; create Fig. 2."""
from pathlib import Path
OUTPUT=Path(__file__).resolve().parents[2]/'build'
OUTPUT.mkdir(exist_ok=True)
import csv
from xml.etree import ElementTree as ET
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import Patch
from matplotlib.legend_handler import HandlerTuple

D=Path(__file__).resolve().parent
root=D.parents[1]/'stage5'
cases=[r for r in csv.DictReader((D/'stack.csv').open()) if r['method']=='Probe']
assert len(cases)==4
rows=[]
def extract(r):
    d=(root/r['xml']).parents[1]
    kmap={}
    end=int(r['rank'])
    checks={(float(a['kx']),float(a['ky'])):a for a in csv.DictReader((d/'spectra.csv').open())}
    for group in ('star','axes','general'):
        sub=d/(group+'-david')
        if group=='general' and d.name!='Al7-G-relax':continue
        log=(sub/'bands.out').read_text()
        assert 'JOB DONE' in log and 'not converged' not in log
        b=ET.parse(sub/'accepted.xml').find('output/band_structure')
        assert float(b.findtext('nelec'))==2*end
        for k in b.findall('ks_energies'):
            xy=np.fromstring(k.findtext('k_point'),sep=' ')[:2]*[1.,5.301/5.251]
            u,v=xy.round(6)
            assert np.max(abs(xy-[u,v]))<1e-7 and (u,v) not in kmap
            e=np.fromstring(k.findtext('eigenvalues'),sep=' ').reshape(2,-1)*27211.386246
            assert np.isfinite(e).all() and np.diff(e).min()>-1e-4
            delta=(e[0]-e[1])[end-8:end]
            kmap[u,v]=delta
            s=np.linalg.norm(delta)/np.sqrt(8)
            assert abs(float(checks[u,v]['rms8_meV'])-s)<1e-7
            assert abs(float(checks[u,v]['d_n_meV'])-delta[-1])<1e-7
            for j,z in enumerate(delta):
                rows.append(dict(L=r['L'],face=r['face'],N=r['N'],kx=u,ky=v,rank=end-7+j,delta_meV=z,S8_meV=s))
    assert len(kmap)==len(checks)
    print(d.name,'max axial',max(abs(dv).max() for (u,v),dv in kmap.items() if u*v==0),
          'mirror sum',max(abs(dv+kmap[-u,v]).max() for (u,v),dv in kmap.items() if u*v))
    pair=np.array([kmap[.25,.25],kmap[-.25,.25]])
    print('q0 pair',pair)
    return pair

pairs=[extract(r) for r in cases]
with (D/'mirror.csv').open('w',newline='') as fh:
    writer=csv.DictWriter(fh,fieldnames=rows[0])
    writer.writeheader()
    writer.writerows(rows)

plt.rcParams.update({'font.family':'DejaVu Sans','pdf.fonttype':42,'font.size':7,
                     'axes.linewidth':.5,'xtick.major.size':2,'ytick.major.size':1.5,
                     'xtick.major.pad':2,'ytick.major.pad':2,'axes.labelpad':1})
fig,axes=plt.subplots(2,2,figsize=(3.4,3.90))
fig.subplots_adjust(left=.107,right=.98,top=.832,bottom=.09,hspace=.83,wspace=.43)
gray=('#434343','#adadad')
color=('#165b96','#bc4318')
assert [(r['face'],r['L'],r['N']) for r in cases]==[('Al','5','2'),('Gd','5','3'),('Al','7','3'),('Gd','7','4')]
for i,(ax,r,pair) in enumerate(zip(axes.flat,cases,pairs)):
    even=int(r['N'])%2==0
    scale=[8,35,2,8][i]
    vals=pair*(1000 if even else 1)
    assert abs(vals).max()<scale
    rank=int(r['rank'])
    y=np.arange(rank-7,rank+1)
    ax.axvline(0,color='#4e6172',lw=.6)
    for j,col in enumerate(gray if even else color):
        ax.barh(y+.20-j*.4,vals[j],.36,fc=col,label=[r'$\mathbf{q}_0$',r'$m_x\mathbf{q}_0$'][j])
    ax.set(xlim=(-1.05*scale,1.05*scale),ylim=(y[0]-.6,y[-1]+.6),yticks=y,xticks=[-scale,0,scale])
    ax.spines[['top','right']].set_visible(False)
    ax.set_xlabel(r'$\Delta_n$ ('+(r'$\mu$eV' if even else 'meV')+')')
    face=r'AlO$_2$' if r['face']=='Al' else 'GdO'
    ink='#454545' if even else '#132c44'
    ax.set_title(f"({chr(97+i)})  {face},  $L={r['L']}$",loc='left',weight='bold',size=8,pad=14,color=ink)
    ax.text(0,1.025,r'$\mathcal{PT}$-protected: residuals' if even else r'$d_{xy}$ sign reversal',
            transform=ax.transAxes,ha='left',va='bottom',size=7.1,color=ink)
keys=[(Patch(fc=gray[j]),Patch(fc=color[j])) for j in range(2)]
fig.legend(keys,[r'$\mathbf{q}_0$',r'$m_x\mathbf{q}_0$'],handler_map={tuple:HandlerTuple(ndivide=None,pad=.13)},
           ncol=2,loc='upper center',frameon=False,handlelength=2.1,handletextpad=.5,borderaxespad=.2,fontsize=8)
fig.savefig(OUTPUT/'levels.pdf')
fig.savefig(OUTPUT/'Fig2.png',dpi=400)
