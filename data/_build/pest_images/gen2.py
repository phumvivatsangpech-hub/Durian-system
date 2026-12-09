import re,sys,pickle,collections
sys.path.insert(0,'.')
sys.stdout.reconfigure(encoding='utf-8')
from summ import *
from cand import REC
SUF=r'(?:บจก\.|หจก\.|บมจ\.|จก\.)'
CONC=r'([\d.,]+\s?%?\s?(?:[+/x×]\s?[\d.,]+\s?%?\s?)*(?:W/V|W/W|w/v|w/w)?\s?(?:\(?[A-Z]{1,3}\)?\b))'
MIX={'metalaxyl+mancozeb':('metalaxyl','mancozeb',r'65'),'thiamethoxam+lambda_cyhalothrin':('thiamethoxam','lambda_cyhalothrin',r'14\.1'),'tebuconazole+trifloxystrobin':('tebuconazole','trifloxystrobin',r'.')}
def registrant(tail):
    t=tail.strip()
    if not t: return None,'empty'
    if re.match(r'[\u0E00-\u0E7F]',t):
        m=re.match(r'(.*?'+SUF+r')\s*(\((?:[^()]*?)\))?\s*(.*)',t)
        if m and m.group(2) and 'เข้า' in m.group(2):
            rest=m.group(3)
        else:
            return None,'thai-src-ambig'
    else:
        m=re.search(r'[\u0E00-\u0E7F]',t)
        if not m: return None,'no-thai'
        rest=t[m.start():]
        # if foreign source has trailing parenthetical thai? ignore
    m2=re.match(r'(.*?'+SUF+r')',rest)
    if not m2: return None,'nosuffix'
    name=re.sub(r'\s+',' ',m2.group(1)).strip()
    # repeated segment => ambiguous
    head=name[:8]
    if name.count(head)>1: return None,'repeat'
    if len(name)>70: return None,'long'
    return name,'ok'
def parse(r,pat_last):
    t=re.sub(r'\s+',' ',r['text'])
    best=None
    for m in re.finditer(r'\(([^()]*)\)',t):
        if m.start()>260: break
        if re.search(pat_last,m.group(1),re.I): best=m
    if not best: return None
    rest=t[best.end():].lstrip()
    c=re.match(CONC,rest)
    if not c: return dict(conc=None,pre=t[:best.start()],tail=rest)
    conc=c.group(1).strip()
    tail=re.sub(r'(\d{1,2} \S+ \d{2}\s*)+(-\s*)?$','',rest[c.end():]).strip()
    return dict(conc=conc,tail=tail,pre=t[:best.start()])
def build():
    out={}
    ids=[k for k in ING if k not in('carbosulfan','pyrazophos','chlorpyrifos','trichoderma_spp','bacillus_subtilis')]
    for k in ids+list(MIX):
        if k in MIX:
            a,b,cpat=MIX[k]
            rows=[r for r in R if act(r) and re.search(ING[a],r['text'][:260],re.I) and re.search(ING[b],r['text'][:260],re.I)]
            pl='('+ING[a]+')|('+ING[b]+')'; recpat=cpat
        else:
            rows=[r for r in R if act(r) and re.search(ING[k],r['text'][:200],re.I)]
            if k=='sulfur': rows=[r for r in rows if re.search(r'\((sulphur|sulfur)\)|กำมะถัน|ซัลเฟอร์',r['text'][:200],re.I)]
            rows=[r for r in rows if '+' not in r['text'][:140]]
            pl=ING[k]; recpat=REC[k]
        cs=[]
        for r in rows:
            p=parse(r,pl)
            if not p or not p['conc']: continue
            reg,how=registrant(p['tail'])
            cs.append(dict(r=r,p=p,reg=reg,how=how,recm=bool(re.search(recpat,re.sub(r'\s+',' ',r['text'])[:240]))))
        out[k]=cs
    return out
def pick(c,n=3):
    c=[x for x in c if x['reg']]
    c.sort(key=lambda x:(x['recm'],x['r']['dates'][1],x['r']['dates'][0]),reverse=True)
    sel=[];seen=set()
    for x in c:
        key=re.sub(r'\s+','',x['reg'])
        if key in seen: continue
        seen.add(key); sel.append(x)
        if len(sel)==n: break
    return sel
if __name__=='__main__':
    out=build()
    pickle.dump(out,open('C:/Users/PLE/AppData/Local/Temp/claude/s/476037176489/scratchpad/dl2/cands2.pkl','wb'))
    for k,c in out.items():
        print(k,len(c),'rec',sum(x['recm'] for x in c),'reg',sum(1 for x in c if x['reg']),'->',len(pick(c)), [sum(1 for x in pick(c) if x['recm'])])
