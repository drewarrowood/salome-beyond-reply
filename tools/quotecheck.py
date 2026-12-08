#!/usr/bin/env python3
"""Check every quotation followed by a siglum in de/ and en/ against its source.
Writes quote-check.json and quote-check.md. Usage: quotecheck.py [files...]"""
import re, sys, json, glob, difflib, unicodedata, os
ROOT='/workspace/salome-beyond-reply'
C='/workspace/salome-likeness/corpus/'
LOU={'NaD':(C+'narzissmus-als-doppelrichtung-1921.pg35636.de.txt',False),
 'Erotik':(C+'die-erotik-1910.de.txt',False),
 'JdJ':(C+'jesus-der-jude-1896.ocr.de.txt',True),
 'TW':(C+'zum-typus-weib-1914.imago.ocr.de.txt',True),
 'Ibsen':(C+'henrik-ibsens-frauengestalten-1892-2aufl1906.ocr.de.txt',True),
 'Ketz':(C+'ketzereien-gegen-die-moderne-frau-1899.sophie.de.txt',False),
 'NiW':(C+'friedrich-nietzsche-in-seinen-werken-1894.pg50525.de.txt',False),
 'LR':(C+'lebensrueckblick-1951.de.txt',False),
 'MDF':(C+'mein-dank-an-freud-1931.ocr.de.txt',True),
 'KuG':(C+'im-kampf-um-gott-1885.ocr.de.txt',True),
 'Fen':(C+'fenitschka-eine-ausschweifung-1898.de.txt',False),
 'Rilke':(C+'rainer-maria-rilke-1928.ocr.de.txt',True)}
def norm(s):
    s=unicodedata.normalize('NFC',s).replace('ſ','s').replace('\u2e17','-').replace('⸗','-')
    s=re.sub(r'\s*\[[^\]]{1,20}\]','',s)          # editorial modernisations in source
    s=re.sub(r'(\w)[-¬]\s*\n\s*(\w)',r'\1\2',s)    # hyphenation at line end
    s=s.replace('_','').replace('> ','')
    for a,b in [('„','"'),('“','"'),('”','"'),('»','"'),('«','"'),('‚',"'"),('‘',"'"),('’',"'"),('–','-'),('—','-'),('…','...')]: s=s.replace(a,b)
    return re.sub(r'\s+',' ',s).strip()
def fz(s):
    s=norm(s).lower()
    for a,b in [('ä','a'),('ö','o'),('ü','u'),('ß','ss'),('th','t'),('5','s'),('0','o'),('j','s'),('f','s'),('c','')]: s=s.replace(a,b)
    return re.sub(r'[^a-z ]','',s)
def secs(lang):
    d={}
    for f in sorted(glob.glob(f'/workspace/beyond-alignment/{lang}/*.md')):
        cur=None
        for l in open(f,encoding='utf-8'):
            m=re.match(r'^###\s+(\d+)\.',l)
            if m: cur=str(int(m.group(1))); d[cur]=''; continue
            if l.startswith('#'):
                cur='0' if '00-' in f else ('999' if '10-' in f else cur)
                d.setdefault(cur,''); continue
            if cur: d[cur]+=l
    return d
SEC={'de':secs('de'),'en':secs('en')}
PAP={}
def papers():
    if PAP: return PAP
    src='/workspace/beyond-alignment/'
    vp=open(src+'verify_papers.py').read()
    m=re.search(r'FILES\s*=\s*(\{.*?\})',vp,re.S)
    files=eval(m.group(1))
    for k,v in files.items():
        PAP[k]=[norm(p) for p in open(f'{src}src/{v}.txt',encoding='utf-8',errors='replace').read().split('\f')]
    return PAP
def pieces(q): return [p.strip(' .,;:') for p in re.split(r'\.\.\.|…|\[…\]|\[\.\.\.\]',q) if len(p.strip(' .,;:'))>2]
def check(q,cit,lang):
    cit=cit.strip(); r={'quote':q,'cite':cit}
    m=re.match(r'(JhH|BHH)\s+(§\s*\d+|Vorrede|Preface|Nachgesang|Epode)',cit)
    if m:
        k=m.group(2).replace('§','').strip()
        k={'Vorrede':'0','Preface':'0','Nachgesang':'999','Epode':'999'}.get(k,k)
        L='de' if m.group(1)=='JhH' else 'en'
        t=norm(SEC[L].get(k,''))
        ok=all(norm(p) in t for p in pieces(q))
        r.update(source=f'Nietzsche-Hauslikeness {L} §{k}',ok=ok,method='exact'); return r
    m=re.match(r'([A-Z][A-Za-z]+(?: et al\.)?)\s+(\d{4}[ab]?),\s*(?:S\.|p\.)\s*(\d+)',cit)
    if m:
        key=f'{m.group(1)} {m.group(2)}'; pg=int(m.group(3)); P=papers()
        if key not in P: r.update(ok=False,method='no paper'); return r
        found=[i+1 for i,p in enumerate(P[key]) if all(norm(x) in p for x in pieces(q))]
        r.update(source=key,ok=pg in found,found_pages=found,method='exact page'); return r
    m=re.match(r'(\w+)\s+(?:§[^,]*,\s*)?(\d+)(?:[–-](\d+))?',cit)
    if m and m.group(1) in LOU:
        f,ocr=LOU[m.group(1)]; a=int(m.group(2)); b=int(m.group(3) or a)
        lines=open(f,encoding='utf-8').read().split('\n')
        win='\n'.join(lines[max(0,a-4):b+3])
        if not ocr:
            ok=all(norm(p) in norm(win) for p in pieces(q))
            r.update(source=os.path.basename(f),lines=f'{a}-{b}',ok=ok,method='exact (±3 lines)')
            if not ok:  # locate
                full=norm('\n'.join(lines)); r['elsewhere']=all(norm(p) in full for p in pieces(q))
        else:
            W=fz(win); best=1.0
            for p in pieces(q):
                P_=fz(p); n=len(P_)
                sc=max((difflib.SequenceMatcher(None,P_,W[i:i+n]).ratio() for i in range(0,max(1,len(W)-n+1),3)),default=0)
                best=min(best,sc)
            r.update(source=os.path.basename(f),lines=f'{a}-{b}',ok=best>=0.85,score=round(best,3),method='OCR fuzzy (normalised) >=0.85')
        return r
    r.update(ok=None,method='unrecognised siglum'); return r
QRE=re.compile(r'(?:»([^»«]{4,}?)«|"([^"]{4,}?)"|“([^“”]{4,}?)”)\s*\(([^()]*(?:\([^()]*\))?[^()]*)\)')
def run(files):
    out=[]
    for f in files:
        lang='de' if '/de/' in f else 'en'
        txt=open(f,encoding='utf-8').read()
        for m in QRE.finditer(txt):
            q=m.group(1) or m.group(2) or m.group(3); cit=m.group(4)
            if not re.match(r'(JhH|BHH|[A-Z][a-z]+ (et al\. )?\d{4}|NaD|Erotik|JdJ|TW|Ibsen|Ketz|NiW|LR|MDF|KuG|Fen|Rilke)',cit): continue
            r=check(q,cit,lang); r['file']=os.path.relpath(f,ROOT); r['line']=txt[:m.start()].count('\n')+1; out.append(r)
    return out
if __name__=='__main__':
    files=sys.argv[1:] or sorted(glob.glob(ROOT+'/de/*.md'))+sorted(glob.glob(ROOT+'/en/*.md'))
    res=run(files)
    bad=[r for r in res if not r['ok']]
    for r in bad: print('FAIL',r['file'],r['line'],r['cite'],r.get('score',''),r.get('elsewhere',''),'|',r['quote'][:90])
    print(f'{len(res)} quotes, {len(bad)} not ok')
    if not sys.argv[1:]:
        json.dump(res,open(ROOT+'/quote-check.json','w'),ensure_ascii=False,indent=1)
