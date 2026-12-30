"""Figure 4: only the seven computed momenta of the tight one-face calculation."""
from pathlib import Path
OUTPUT=Path(__file__).resolve().parents[2]/'build'
OUTPUT.mkdir(exist_ok=True)
import csv
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
d=Path(__file__).resolve().parent
a={(float(r['kx']),float(r['ky'])):r for r in csv.DictReader((d/'oxygen.csv').open()) if r['case']=='top'}
assert len(a)==7
blue='#165b96';red='#bc4318';grey='#40536b'
plt.rcParams.update({'font.size':7.5,'axes.linewidth':.55,'xtick.major.size':2,'ytick.major.size':2,
                     'xtick.major.width':.5,'ytick.major.width':.5,'pdf.fonttype':42,'font.family':'DejaVu Sans'})
f,(l,r)=plt.subplots(1,2,figsize=(3.4,1.98))
f.subplots_adjust(left=.123,right=.98,bottom=.235,top=.815,wspace=.55)
l.set_title(r'(a)  $\Delta_{93}$ (meV)',loc='left',size=8,weight='bold',pad=7)
l.set(xlim=(-.38,.38),ylim=(-.4,.4))
l.axhline(0,lw=.5,c='#b4bcca')
l.axvline(0,lw=.5,c='#b4bcca')
ticks=[-.25,0,.25]
l.set_xticks(ticks,['−¼','0','¼']);l.set_yticks(ticks,['−¼','0','¼'])
l.set_xlabel(r'$q_x$',labelpad=1)
l.set_ylabel(r'$q_y$',labelpad=-1)
for (x,y),item in a.items():
    delta=float(item['D93'])
    if x*y:
        c=blue if delta<0 else red
        l.scatter(x,y,s=37,c=c,marker='o' if delta<0 else 's',zorder=4)
        l.text(np.sign(x)*.193,y-np.sign(y)*.105,format(delta,'+.3f').replace('-','−'),ha='center',va='center',color=c,fontsize=6.9)
    else:
        l.scatter(x,y,marker='o',s=24,fc='white',ec=grey,lw=1,zorder=3)
r.set_title('(b)  Mirror pair',loc='left',size=8,weight='bold',pad=7)
r.axvline(0,lw=.6,color=grey)
for i,x in enumerate([.25,-.25]):
    vals=[float(a[x,.25]['D'+str(j)]) for j in range(86,94)]
    r.barh(np.arange(86,94)+(.2 if i==0 else -.2),vals,.36,color=[blue,red][i],
           label=[r'$\mathbf{q}_0$',r'$m_x\mathbf{q}_0$'][i])
r.set(xlim=(-19,19),ylim=(85.5,93.5),yticks=np.arange(86,94),xticks=[-15,0,15])
r.set_ylabel('Rank $n$',labelpad=0)
r.set_xlabel(r'$\Delta_n$ (meV)',labelpad=1)
r.legend(loc='upper right',frameon=False,handlelength=.9,handletextpad=.3,fontsize=7,borderaxespad=.13,labelspacing=.3)
r.spines[['right','top']].set_visible(False)
f.savefig(OUTPUT/'oxygen.pdf')
