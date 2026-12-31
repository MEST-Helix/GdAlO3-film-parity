"""Render the revised vector Fig. 1 from stack.csv. No QE installation required."""
import csv
from pathlib import Path
OUTPUT=Path(__file__).resolve().parents[2]/'build'
OUTPUT.mkdir(exist_ok=True)
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle, Circle

D=Path(__file__).resolve().parent
plt.rcParams.update({'font.family':'DejaVu Sans','mathtext.fontset':'dejavusans','pdf.fonttype':42,'svg.fonttype':'path'})
rows=[r for r in csv.DictReader((D/'stack.csv').open()) if r['method']=='SCF']
assert len(rows)==8
f=plt.figure(figsize=(3.40,356.4/72))
ax=f.add_axes([0,0,1,1])
ax.set(xlim=(0,244.8),ylim=(3.6,360))
ax.axis('off')
ink='#132c44';grey='#39536b';blue='#165b96';red='#b53c17';line='#aabac6'
def txt(x,y,t,sz=8,c=ink,weight='normal',ha='center'):
    ax.text(x,y,t,fontsize=sz,ha=ha,va='center',color=c,weight=weight)
def box(x,y,w,h,c):
    ax.add_patch(Rectangle((x,y),w,h,facecolor=c,edgecolor='none'))
def rule(x,x2,y,lw=.45,c=line):
    ax.plot([x,x2],[y,y],color=c,lw=lw)
from crystal import draw
draw(ax,txt,ink,grey,blue,red)
rule(5,240,222,.65,grey)
for col,(label,n,sym,sg) in enumerate([(r'(c)  AlO$_2$ termination',2,r'\mathcal{PT}','-'),
                                       ('(d)  GdO termination',3,r'm_z','+')]):
    x=61+122.4*col
    txt(x,212,label,8.3,ink,'bold')
    for i in range(5):
        gd=(i+col)%2==1
        y=198-i*12.1
        box(x-54,y-5.4,108,10.8,'#dcebf6' if gd else '#f1f3f5')
        txt(x-23,y,'GdO' if gd else r'AlO$_2$',7.4,grey)
        if not gd:continue
        for j in [0,1]:
            sign=(-1)**(j+i//2)
            u=x+12+j*22
            ax.add_patch(Circle((u,y),4.45,fc=blue if sign>0 else red,ec='none'))
            rule(u-2.4,u+2.4,y,1,'white')
            if sign>0:ax.plot([u,u],[y-2.4,y+2.4],color='white',lw=1)
    txt(x,135.0,rf'$N={n}\quad {sym}\quad D_t={sg}D_b$',8.2)
rule(5,240,125.5,.65,grey)
txt(6,116,r'(e)  $G$-type order, SCF:  $S_8(\mathbf{q}_0)$  (meV)',8.6,ink,'bold','left')
txt(122,101,r'AlO$_2$ faces',8,ink,'bold')
txt(201,101,'GdO faces',8,ink,'bold')
for x in [85,164]:rule(x,x+75,94.5)
for x,t in zip([15,54,98,135,177,214],[r'$L$','Geometry',r'$N$',r'$S_8$',r'$N$',r'$S_8$']):
    txt(x,87,t,7.4,grey,'bold')
rule(5,240,80,.7,grey)
for i in range(4):
    a,b=rows[2*i:2*i+2]
    assert a['face']=='Al' and b['face']=='Gd'
    y=70.5-18*i
    for x,key in zip([15,54],['L','geometry']):
        assert a[key]==b[key]
        txt(x,y,a[key],7.5)
    for j,v in enumerate((a,b)):
        n=int(v['N']);s=float(v['S8_meV'])
        assert n==(int(v['L'])+2*j-1)//2
        txt(98+79*j,y,str(n),8,grey)
        box(111+79*j,y-7.8,48,15.6,'#fff0de' if n%2 else '#e5eff8')
        fmt='.2f' if s>=1 else ('.3f' if n%2 else '.5f')
        txt(135+79*j,y,format(s,fmt),8.1,red if n%2 else blue,'bold')
    rule(5,240,y-9,.3 if i!=1 else .75,line if i!=1 else grey)
dest=OUTPUT
if not dest.is_dir():dest=D
f.savefig(dest/'stack.pdf')
f.savefig(OUTPUT/'Fig1.png',dpi=400)
