import sys,re,glob
# usage: align.py de/FILE.md -> for each JhH quote, show parallel English sentence(s) from his BHH
def load(lang):
    files=sorted(glob.glob(f'/workspace/beyond-alignment/{lang}/*.md')); secs={}
    for f in files:
        cur=None
        for l in open(f,encoding='utf-8'):
            m=re.match(r'^###\s+(\d+)\.',l)
            if m: cur=int(m.group(1)); secs[cur]=[]; continue
            if l.startswith('## ') or l.startswith('# '):
                if '00-' in f: cur=0; secs.setdefault(0,[])
                elif '10-' in f: cur=999; secs.setdefault(999,[])
                else: cur=None
                continue
            if cur is not None and l.strip(): secs[cur].append(l.rstrip())
    return secs
de,en=load('de'),load('en')
norm=lambda s:re.sub(r'\W+','',s).lower()
txt=open(sys.argv[1],encoding='utf-8').read()
for m in re.finditer(r'»([^«]+)«[^(»]{0,40}\(JhH ([^)]+)\)',txt):
    q,c=m.group(1),m.group(2)
    n=0 if 'Vorrede' in c else 999 if 'Nachgesang' in c else int(re.sub(r'\D','',c) or -1)
    D,E=de.get(n,[]),en.get(n,[])
    nq=norm(q)[:60]; hit=None
    for i,p in enumerate(D):
        np_=norm(p)
        k=np_.find(nq)
        if k>=0: hit=(i,k/ max(1,len(np_))); break
    print(f'--- {c}: {q[:90]}')
    if hit and hit[0]<len(E):
        p=E[hit[0]]; pos=int(hit[1]*len(p)); print('   EN:', p[max(0,pos-150):pos+len(q)+250])
    else: print('   EN: (no align)')
