"""Verify the archive, optionally re-extract figures in a disposable workspace."""
import csv,hashlib,math,shutil,subprocess,sys,tempfile
from pathlib import Path
import xml.etree.ElementTree as ET

root=Path(__file__).resolve().parent
def check(value,label):
    if not value: raise ValueError(label)

def verify():
    lines=(root/'SHA256SUMS').read_text().splitlines()
    for line in lines:
        digest,filename=line.split('  ',1)
        check(hashlib.sha256((root/filename).read_bytes()).hexdigest()==digest,filename)
    cases=list(csv.DictReader((root/'cases.csv').open()))
    for row in cases:
        text=(root/row['final_structure_scf']).read_text()
        check("calculation='scf'" in text and "='file'" not in text,row['case'])
        xml=ET.parse(root/row['case']/'scf.xml').find('output')
        atoms=xml.findall('atomic_structure/atomic_positions/atom')
        card=text.split('ATOMIC_POSITIONS',1)[1].split('K_POINTS',1)[0].strip().splitlines()
        check(len(card)==len(atoms)+1,row['case'])
        for site,line in zip(atoms,card[1:]):
            check(line.split()[0]==site.get('name'),row['case'])
            if row['source_run']=='relax':
                check(site.text.split()==line.split()[1:4],row['case'])
    print('Verified',len(lines),'files and',len(cases),'SCF inputs.',flush=True)

def compare(p,q):
    a,b=[list(csv.DictReader(f.open())) for f in [p,q]]
    check(len(a)==len(b)>0,p)
    for x,y in zip(a,b):
        check(x.keys()==y.keys(),p)
        for k,v in x.items():
            if v!=y[k]:check(math.isclose(float(v),float(y[k]),abs_tol=1e-7,rel_tol=1e-8),(p,k,v,y[k]))
    print(p.name,len(a),'rows OK')

def reproduce():
    if not __debug__:raise RuntimeError('Use Python without -O.')
    with tempfile.TemporaryDirectory() as tmp:
        tmp=Path(tmp)
        for folder in ['stage5','stage6','stage7','arxiv']:
            shutil.copytree(root/folder,tmp/folder)
        a=Path('arxiv/analysis')
        for script in ('stack_data','stack','mirror','check_pt','projections','surfaces','audit','plot'):
            subprocess.run([sys.executable,a/(script+'.py')],cwd=tmp,check=True)
        for file in ['stack.csv','mirror.csv','pt_check.csv','layers.csv','energies.csv','oxygen.csv']:
            compare(root/a/file,tmp/a/file)
        target=root/'build'
        target.mkdir(exist_ok=True)
        for file in ['stack.pdf','levels.pdf','surfaces.pdf','oxygen.pdf','Fig1.png','Fig2.png']:
            shutil.copyfile(tmp/'build'/file,target/file)
        shutil.copyfile(root/'arxiv/source/GdAlO3.tex',target/'GdAlO3.tex')
        print('Rebuilt all four figures in build/. Original data untouched.')

if __name__=='__main__':
    verify()
    if sys.argv[1:]==['--figures']:reproduce()
    elif sys.argv[1:]:raise SystemExit('Usage: python reproduce.py [--figures]')
