import pickle,sys,re
sys.path.insert(0,'.')
sys.stdout.reconfigure(encoding='utf-8')
from gen import *
out=pickle.load(open('C:/Users/PLE/AppData/Local/Temp/claude/s/476037176489/scratchpad/dl2/cands.pkl','rb'))
def pick(k,c,n=3):
    c=[x for x in c if x['reg']]
    pool=[x for x in c if x['recm']] or c
    pool.sort(key=lambda x:(x['r']['dates'][1], x['r']['dates'][0]),reverse=True)
    sel=[];seen=set()
    for x in pool:
        key=re.sub(r'\s+','',x['reg'])
        if key in seen: continue
        seen.add(key); sel.append(x)
        if len(sel)==n: break
    return sel
if __name__=='__main__':
    only=sys.argv[1:]
    for k,c in out.items():
        if only and k not in only: continue
        print('##',k)
        for x in pick(k,c):
            r=x['r']
            print(' ',r['no'],r['yr'],'p%d'%r['page'],'|',x['p']['pre'][:110],'|',x['p']['conc'],'|',x['reg'],'|',r['ds'],'| recm' if x['recm'] else '| NOREC')
