import re,sys,json,datetime
sys.path.insert(0,'.')
sys.stdout.reconfigure(encoding='utf-8')
from summ import *
from cand import REC
MIX={'metalaxyl+mancozeb':('metalaxyl','mancozeb',r'65'),'thiamethoxam+lambda_cyhalothrin':('thiamethoxam','lambda_cyhalothrin',r'14\.1'),'tebuconazole+trifloxystrobin':('tebuconazole','trifloxystrobin',r'.')}
CONC=r'([\d.,]+\s?%?\s?(?:[+/x]\s?[\d.,]+\s?%?\s?)*(?:W/V|W/W|w/v|w/w)?\s?(?:[A-Z]{1,3}\b))'
def parse(r,idname,pat_last):
    t=re.sub(r'\s+',' ',r['text'])
    # find last generic paren matching pat_last
    best=None
    for m in re.finditer(r'\(([^()]*)\)',t):
        if re.search(pat_last,m.group(1),re.I): best=m; 
        if best and m.start()>best.start()+200: break
    if not best: return None
    rest=t[best.end():].lstrip()
    c=re.match(CONC,rest)
    conc=c.group(1).strip() if c else None
    tail=rest[c.end():].strip() if c else rest
    # remove trailing dates
    ds=r['ds']
    tail_nodate=re.sub(r'(\d{1,2} \S+ \d{2}\s*)+$','',tail).strip()
    trade=t[:t.find(best.group(0))]
    # trade name = text before generic thai name: approximate by removing the generic thai name preceding paren
    return dict(conc=conc,tail=tail_nodate,pre=t[:best.start()])
def firstco(tail):
    # registrant: first company after source
    t=tail
    if t and re.match(r'[\u0E00-\u0E7F]',t[0]):
        m=re.match(r'(.*?(?:บจก\.|หจก\.|บมจ\.|จก\.))\s*(\(.*?\))?\s*(.*)',t)
        if m:
            if m.group(2) and 'เข้า' in m.group(2):
                m2=re.match(r'(.*?(?:บจก\.|หจก\.|บมจ\.|จก\.))',m.group(3)); 
                return (m2.group(1) if m2 else None),'thai-src-paren'
            return None,'thai-src-ambig'
        return None,'thai-nomatch'
    m=re.search(r'(?:PRC|Japan|India|USA|Taiwan R\.O\.C\.?|Germany|France|Spain|Korea|Indonesia|Thailand|Vietnam|Denmark|Switzerland|China|Brazil|Israel|Italy|Netherlands|Belgium|UK|Singapore|Hungary|Australia|Malaysia|Canada|Mexico|Panama|Pakistan|Bangladesh|Turkey|Argentina|Colombia|Poland|Taiwan|Korea|Austria|Greece|Germany\.?)\s*[;.,]?\s*(?=[\u0E00-\u0E7F])',t)
    if m:
        rest=t[m.end():]
        m2=re.match(r'(.*?(?:บจก\.|หจก\.|บมจ\.|จก\.))',rest)
        if m2: return m2.group(1),'foreign-src'
    return None,'foreign-nomatch'
if __name__=='__main__':
    out={}
    ids=[k for k in ING if k not in('carbosulfan','pyrazophos','chlorpyrifos')]
    for k in ids+list(MIX):
        if k in MIX:
            a,b,cpat=MIX[k]
            rows=[r for r in R if act(r) and re.search(ING[a],r['text'][:220],re.I) and re.search(ING[b],r['text'][:220],re.I)]
            pl=ING[b]; recpat=cpat
        else:
            rows=[r for r in R if act(r) and re.search(ING[k],r['text'][:200],re.I)]
            if k=='sulfur': rows=[r for r in rows if re.search(r'\((sulphur|sulfur)\)|กำมะถัน|ซัลเฟอร์',r['text'][:200],re.I)]
            else: rows=[r for r in rows if '+' not in r['text'][:140]]
            pl=ING[k]; recpat=REC[k]
        cands=[]
        for r in rows:
            p=parse(r,k,pl)
            if not p or not p['conc']: continue
            reg,how=firstco(p['tail'])
            pre=p['pre']
            cands.append(dict(r=r,p=p,reg=reg,how=how,recm=bool(re.search(recpat,r['text'][:220]))))
        out[k]=cands
    import pickle
    pickle.dump(out,open(d_ if False else 'C:/Users/PLE/AppData/Local/Temp/claude/s/476037176489/scratchpad/dl2/cands.pkl','wb'))
    for k,c in out.items(): print(k,len(c),sum(1 for x in c if x['recm']),sum(1 for x in c if x['reg']))
