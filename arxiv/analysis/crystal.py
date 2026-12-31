"""Bulk GdAlO3: read QE's actual G-type cell and check the periodic neighbor shells."""
from pathlib import Path
from itertools import product
import numpy as np
from scipy.spatial import ConvexHull
from matplotlib.patches import Circle, Polygon, FancyArrowPatch

deck = Path(__file__).with_name('bulk-G.in').read_text()
cell = np.loadtxt(deck.split('CELL_PARAMETERS angstrom')[1].splitlines()[1:4])
sites = [s.split() for s in deck.split('ATOMIC_POSITIONS crystal')[1].splitlines()[1:21]]
frac = np.array([s[1:] for s in sites],float)
signs = np.array([{'Gd1':1,'Gd2':-1,'Al':0,'O':0}[s[0]] for s in sites])
assert [s[0] for s in sites[4:]] == ['Al']*4+['O']*12
offsets = np.array(list(product(range(-1,2), repeat=3)))
xyz = (frac[None,:,:]+offsets[:,None,:]) @ cell
gd = xyz[:,:4,:].reshape(-1,3)
spin = np.tile(signs[:4],len(offsets))
oxygen = xyz[:,8:,:].reshape(-1,3)
for i,site in enumerate(frac[:4] @ cell):
    delta = gd-site
    r = np.linalg.norm(delta,axis=1)
    nn = (r>0.001)&(r<4.15)
    assert np.all(spin[nn]==-signs[i])
    assert sorted(np.round(delta[nn,2],4))==[-3.722,0,0,0,0,3.722]
    print('Gd',i+1,'spin',signs[i], 'opposite neighbors (A)',np.round(np.sort(r[nn]),3))

def draw(ax,txt,ink,grey,blue,red):
    teal='#107972'
    O='#cb6276'
    def dot(p,r,col,edge='white',lw=.45):
        ax.add_patch(Circle(p,r,fc=col,ec=edge,lw=lw,zorder=2))
    def line(p,q,col,lw=.55):
        ax.plot(*np.stack((p,q)).T,color=col,lw=lw,zorder=2)
    def arrow(p,q,col,w=1.2):
        ax.add_patch(FancyArrowPatch(p,q,arrowstyle='-|>',lw=w,mutation_scale=7.8 if w>1 else 5.5,
                                     shrinkA=0,shrinkB=0,color=col,zorder=3))
    def project(az,el):
        a,e=np.deg2rad([az,el])
        c,s=np.cos(a),np.sin(a)
        return np.array([[c,s,0],[-s*np.sin(e),c*np.sin(e),np.cos(e)],
                         [s*np.cos(e),-c*np.cos(e),np.sin(e)]]).T
    txt(61,352,r'(a)  GdAlO$_3$  ($Pbnm$)',8.4,ink,'bold')
    txt(185,352,r'(b)  $G$-type AFM',8.4,ink,'bold')
    # Complete tilted octahedra for the two Al layers bracketing a GdO plane.
    basis=project(33,22)
    center=np.array([.5,.5,.25])@cell
    def P(x):
        return 9.25*((x-center)@basis)[...,:2]+[62,293]
    als=xyz[:,4:8].reshape(-1,3)
    als=als[np.all(np.abs((als-center)/np.diag(cell))<=[.51,.51,.26],axis=1)]
    assert len(als)==8
    os=set()
    for al in sorted(als,key=lambda x:(x@basis)[2]):
        vert=oxygen[np.linalg.norm(oxygen-al,axis=1)<2.25]
        assert len(vert)==6
        os.update(map(tuple,vert))
        for tri in ConvexHull(vert).simplices:
            face=vert[tri]
            ax.add_patch(Polygon(P(face),fc='#c7e8e7',ec='#498b92',
                                 alpha=.52,lw=.38,zorder=2))
        dot(P(al),2.25,teal)
    for o in sorted(os):
        dot(P(np.asarray(o)),1.48,O,lw=.32)
    # A sites around the shared apical oxygen layer, plus those above and below.
    for p in gd:
        if np.all(np.abs((p-center)/np.diag(cell))<=[.54,.54,.51]):
            dot(P(p),3.7,'#414884')
    org=np.array([7.5,249.5])
    for direction,name,off in zip(basis,'abc',[(3,0),(2,2.7),(0,4)]):
        end=org+direction[:2]*15
        arrow(org,end,ink,.78)
        txt(*(end+off),'$'+name+'$',7.5)
    for u,c,label in [(28,'#414884','Gd'),(60,teal,'Al'),(90,O,'O')]:
        dot((u-9,232),2.9,c)
        txt(u+1,232,label,7.7)
    # Eight actual Gd positions surrounding the same Al site, not a unit-cell count.
    # Each face is a compensated four-site patch of one (001) GdO plane.
    al0 = np.array([.5,0,.5]) @ cell
    idx = np.argsort(np.linalg.norm(gd-al0,axis=1))[:8]
    block, labels = gd[idx]-al0, spin[idx]
    assert sorted(labels)==[-1]*4+[1]*4
    dist = np.linalg.norm(block[:,None]-block[None,:],axis=-1)
    links = (dist>0.001) & (dist<4.15)
    assert np.all(links.sum(axis=1)==3)
    assert np.all((labels[:,None]*labels[None,:])[links]==-1)
    inter = links & (block[:,2,None]!=block[None,:,2])
    assert np.all(inter.sum(axis=1)==1)
    basis=project(23,30)
    pts=np.array([185,292])+15*(block@basis)[:,:2]
    for layer in np.unique(block[:,2]):
        sel=np.flatnonzero(block[:,2]==layer)
        assert len(sel)==4 and labels[sel].sum()==0
        ring=sel[np.argsort(np.arctan2(block[sel,1],block[sel,0]))]
        ring=np.roll(ring,-np.argmin(block[ring,0]))  # start at negative a on both planes
        assert np.all(links[ring,np.roll(ring,1)])
        ax.add_patch(Polygon(pts[ring],fc='#eaf3f8',ec='#7896aa',lw=.8,zorder=1))
        print('GdO level (A relative to Al):',layer,'cyclic spin signs:',labels[ring])
    for i,j in zip(*np.where(np.triu(inter))):
        ax.plot(*pts[[i,j]].T,color='#6b869a',lw=.85,ls=(0,(3,1.9)),zorder=1.5)
    for p,s in zip(pts,labels):
        c=blue if s>0 else red
        d=basis[0,:2]*s
        d/=np.linalg.norm(d)
        dot(p,4,c)
        arrow(p-d*10,p+d*11,c,1.55)
        line(p-d*3,p+d*3,'white',1)
    txt(185,232,r'$M_{\mathrm{net}}=0$',9,ink,'bold')
