import re,sys,json
sys.stdout.reconfigure(encoding='utf-8')
d='C:/Users/PLE/AppData/Local/Temp/claude/s/476037176489/scratchpad/dl2/'
txt=''
for k in range(4):
    txt+=open(d+'part%d.txt'%k,encoding='utf-8').read()
# strip headers/footers, keep page markers
lines=[]
page=0
for ln in txt.split('\n'):
    m=re.match(r'<<<PAGE (\d+)>>>',ln)
    if m: page=int(m.group(1)); continue
    if ln.startswith('เลขทะเบียน') or ln.startswith('ตามฉลาก ชื่อการค้า') or ln.startswith('ฐานข้อมูลการขึ้นทะเบียน') or ln.startswith('กลุ่มควบคุมวัตถุอันตราย') or ln.startswith('กองควบคุมพืชและวัสดุการเกษตร') or re.match(r'^\d+/3501$',ln.strip()): continue
    lines.append((page,ln))
recs=[];cur=None
for pg,ln in lines:
    m=re.match(r'^\s*(\d+) - (\d{4}) (.*)',ln)
    if m:
        if cur: recs.append(cur)
        cur={'no':m.group(1),'yr':m.group(2),'page':pg,'text':m.group(3)}
    elif cur is not None:
        cur['text']+=' '+ln.strip()
if cur: recs.append(cur)
print(len(recs),file=sys.stderr)
json.dump(recs,open(d+'recs.json','w',encoding='utf-8'),ensure_ascii=False)
