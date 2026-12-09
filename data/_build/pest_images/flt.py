import json,re,sys,datetime
sys.stdout.reconfigure(encoding='utf-8')
d='C:/Users/PLE/AppData/Local/Temp/claude/s/476037176489/scratchpad/dl2/'
R=json.load(open(d+'recs.json',encoding='utf-8'))
M={'ม.ค.':1,'ก.พ.':2,'มี.ค.':3,'เม.ย.':4,'พ.ค.':5,'มิ.ย.':6,'ก.ค.':7,'ส.ค.':8,'ก.ย.':9,'ต.ค.':10,'พ.ย.':11,'ธ.ค.':12}
dre=re.compile(r'(\d{1,2}) (ม\.ค\.|ก\.พ\.|มี\.ค\.|เม\.ย\.|พ\.ค\.|มิ\.ย\.|ก\.ค\.|ส\.ค\.|ก\.ย\.|ต\.ค\.|พ\.ย\.|ธ\.ค\.) (\d{2})\b')
TODAY=datetime.date(2026,12,9)
def todate(t):
    dd,m,y=t; return datetime.date(2500+int(y)-543,M[m],int(dd))
for r in R:
    ds=dre.findall(r['text'])
    # trailing dates: take the run of dates at the end
    tail=r['text']
    ends=[]
    # take last 3 matches
    ms=list(dre.finditer(tail))
    ds=[(m.group(1),m.group(2),m.group(3)) for m in ms[-3:]]
    # make sure they are at end: remaining text after last match
    r['after']=tail[ms[-1].end():].strip() if ms else None
    dt=[]
    for t in ds:
        try: dt.append(todate(t))
        except Exception: dt.append(None)
    r['dates']=[(x.isoformat() if x else None) for x in dt]
    r['ds']=[' '.join(t) for t in ds]
def status(r):
    ds=r['dates']
    if len(ds)<2 or r['after']: return 'parse?'
    # decide how many trailing dates: issue, expiry, cancel?
    return None
if __name__=='__main__':
    bad=[r for r in R if len(r['ds'])<2 or r['after']]
    print('unparsed',len(bad))
    for r in bad[:8]: print(r['no'],r['yr'],r['page'],r['text'][-200:])
