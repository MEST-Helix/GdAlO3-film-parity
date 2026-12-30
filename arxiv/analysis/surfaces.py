"""Rebuild the vector graphics from the supplied, frozen data. Requires numpy and matplotlib."""
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle
from pathlib import Path
plt.rcParams.update({'font.size':8,'axes.spines.top':False,'axes.spines.right':False,'axes.linewidth':.6,
  'xtick.major.width':.6,'ytick.major.width':.6,'xtick.major.size':2.5,'ytick.major.size':2.5,
  'font.family':'DejaVu Sans','mathtext.fontset':'dejavusans','pdf.fonttype':42})
blue='#165b96';red='#bc4318';grey='#40536b';ink='#172c40'
def load(k):return np.genfromtxt('arxiv/analysis/'+k+'.csv',delimiter=',',names=True,dtype=None,encoding='utf8')
def save(f,n):
    Path('build').mkdir(exist_ok=True)
    f.savefig('build/'+n+'.pdf')
    if Path('tmp/pdfs').exists(): f.savefig('tmp/pdfs/'+n+'.png',dpi=165)
    plt.close(f)
z=load('layers')
f,axs=plt.subplots(2,1,figsize=(3.4,3.06))
f.subplots_adjust(left=.19,right=.965,bottom=.15,top=.88,hspace=.63)
for i,ax in enumerate(axs):
    a=z[z['film']==['Al5','Gd5'][i]]
    ax.axhline(0,color='#b1b6be',lw=.55)
    ax.axvline(0,color='#b1b6be',lw=.55,ls=':')
    for j,l in enumerate([5,1]):
        p=a[a['plane']==l]
        ax.plot(p['E_eV'],p['difference'],color=[blue,red][j],lw=[1.65,1.1][j],
                ls=['-',(0,(3,2))][j],label=['Top','Bottom'][j])
    ax.set(xlim=(-.5,.5),xticks=[-.5,-.25,0,.25,.5])
    ax.set_title([r'(a)  AlO$_2$: opposite',r'(b)  GdO: equal'][i],loc='left',size=8,weight='bold')
    ax.set_ylabel(r'$D_\ell$ (eV$^{-1}$)',labelpad=2)
    ax.margins(y=.15)
axs[0].legend(loc='lower right',bbox_to_anchor=(1.04,1.0),frameon=False,ncol=2,borderaxespad=0,
              fontsize=7,columnspacing=.65,handlelength=1.35,handletextpad=.35)
axs[1].set_xlabel(r'$E-E_F$ (eV)',labelpad=1.5)
save(f,'surfaces')
