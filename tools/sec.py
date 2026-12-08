import sys,re,glob
# usage: sec.py de|en N [N...]  -> prints section text (Preface: 0, Epode: 999)
lang=sys.argv[1]
files=sorted(glob.glob(f'/workspace/beyond-alignment/{lang}/*.md'))
secs={}
for f in files:
    cur=None
    for i,l in enumerate(open(f,encoding='utf-8'),1):
        m=re.match(r'^###\s+(\d+)\.',l)
        if m: cur=int(m.group(1)); secs[cur]=[]; continue
        if l.startswith('## ') or l.startswith('# '):
            if '00-' in f: cur=0; secs.setdefault(0,[])
            elif '10-' in f: cur=999; secs.setdefault(999,[])
            else: cur=None
            continue
        if cur is not None and l.strip(): secs[cur].append(l.rstrip())
for n in sys.argv[2:]:
    print(f'=== {lang} §{n}'); print('\n'.join(secs.get(int(n),['(none)'])))
