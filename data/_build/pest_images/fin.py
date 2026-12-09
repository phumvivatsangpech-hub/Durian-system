import re,sys,pickle,collections,json,datetime
sys.path.insert(0,'.')
sys.stdout.reconfigure(encoding='utf-8')
from gen2 import *
out=pickle.load(open('C:/Users/PLE/AppData/Local/Temp/claude/s/476037176489/scratchpad/dl2/cands2.pkl','rb'))
MIXTH={'metalaxyl+mancozeb':['เมทาแลกซิล','แมนโคเซบ'],'thiamethoxam+lambda_cyhalothrin':['ไทอะมีทอกแซม','แลมบ์'],'tebuconazole+trifloxystrobin':['ทีบูโคนาโซล','ไตรฟลอกซีสโตรบิน']}
def suffix_mode(c):
    cnt=collections.Counter()
    for x in c:
        tk=x['p']['pre'].split()
        for n in (1,2,3):
            if len(tk)>=n: cnt[' '.join(tk[-n:])]+=1
    # choose most frequent n-gram, prefer longer when count similar
    best=None
    for g,v in cnt.most_common(40):
        if v>=0.3*len(c) and (best is None or (len(g.split())>len(best[0].split()) and v>=0.8*best[1])): best=(g,v)
    return best[0] if best else None
def trade(k,x,suf):
    pre=re.sub(r'\s+',' ',x['p']['pre']).strip()
    if k in MIXTH:
        idx=[pre.find(n) for n in MIXTH[k] if pre.find(n)>=0]
        return pre[:min(idx)].strip() if idx else None
    if suf and pre.endswith(suf): return pre[:-len(suf)].strip()
    return None
def iso(s):
    return s
FIELDS=['active_ingredient_id','trade_name','registration_number','registrant','concentration_formulation','registration_expiry','label_crops_include_durian','label_phi_days_durian','source_url','accessed_date','verification_status','notes']
URL='https://www.doa.go.th/ard/wp-content/uploads/2026/07/%E0%B8%90%E0%B8%B2%E0%B8%99%E0%B8%82%E0%B9%89%E0%B8%AD%E0%B8%A1%E0%B8%B9%E0%B8%A5-%E0%B8%97%E0%B8%B0%E0%B9%80%E0%B8%9A%E0%B8%B5%E0%B8%A2%E0%B8%99%E0%B8%A7%E0%B8%B1%E0%B8%95%E0%B8%96%E0%B8%B8%E0%B8%AD%E0%B8%B1%E0%B8%99%E0%B8%95%E0%B8%A3%E0%B8%B2%E0%B8%A2%E0%B8%97%E0%B8%B2%E0%B8%87%E0%B8%81%E0%B8%B2%E0%B8%A3%E0%B9%80%E0%B8%81%E0%B8%A9%E0%B8%95%E0%B8%A3-%E0%B8%A5%E0%B8%87%E0%B9%80%E0%B8%A7%E0%B9%87%E0%B8%9B-%E0%B8%81%E0%B8%84%E0%B8%A7.pdf'
if __name__=='__main__':
    rows=[]
    for k,c in out.items():
        suf=suffix_mode(c)
        sel=pick(c)
        for x in sel:
            r=x['r']
            tn=trade(k,x,suf)
            rows.append((k,suf,tn,x))
            print(k,'|',r['no'],r['yr'],'p%d'%r['page'],'| TN=',tn,'| pre=',re.sub(r'\s+',' ',x['p']['pre'])[:70],'|',x['p']['conc'],'|',x['reg'],'|',r['ds'][1],'|','REC' if x['recm'] else 'noREC')
    pickle.dump(rows,open('C:/Users/PLE/AppData/Local/Temp/claude/s/476037176489/scratchpad/dl2/rows.pkl','wb'))
