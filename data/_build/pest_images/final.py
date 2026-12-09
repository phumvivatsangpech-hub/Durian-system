import re,sys,pickle,csv,datetime
sys.path.insert(0,'.')
sys.stdout.reconfigure(encoding='utf-8')
from fin import *
M2={'ม.ค.':1,'ก.พ.':2,'มี.ค.':3,'เม.ย.':4,'พ.ค.':5,'มิ.ย.':6,'ก.ค.':7,'ส.ค.':8,'ก.ย.':9,'ต.ค.':10,'พ.ย.':11,'ธ.ค.':12}
ART=re.compile(r'[ิึ็๊่๋]\s[ก-ฮเแโใไ]')
def cl(s): return re.sub(r'\s+',' ',s).strip()
def pickf(k,c):
    suf=suffix_mode(c)
    cs=[x for x in c if x['reg'] and x['recm']]
    for x in cs: x['tn']=trade(k,x,suf)
    def okp(x): return bool(x['tn']) and x['tn']!='-' and not ART.search(x['tn']) and not ART.search(x['reg'])
    cs.sort(key=lambda x:(okp(x),x['r']['dates'][1],x['r']['dates'][0]),reverse=True)
    sel=[];seen=set()
    for x in cs:
        if not x['tn']: continue
        key=re.sub(r'\s+','',x['reg'])
        if key in seen: continue
        seen.add(key); sel.append(x)
        if len(sel)==3: break
    return sel
def iso(ds):
    d,m,y=ds.split(); return datetime.date(2500+int(y)-543,M2[m],int(d)).isoformat()
rows=[]
for k,c in out.items():
    if k=='petroleum_oil': continue
    for x in pickf(k,c):
        r=x['r']
        tn=x['tn']
        trade_name=tn if tn!='-' else '(ไม่มีชื่อการค้าในทะเบียน)'
        rows.append(dict(active_ingredient_id=k,trade_name=trade_name,registration_number='%s-%s'%(r['no'],r['yr']),registrant=x['reg'],concentration_formulation=cl(x['p']['conc']),registration_expiry=iso(r['ds'][1]),
          label_crops_include_durian='ตรวจไม่ได้',label_phi_days_durian='',source_url=URL+'#page=%d'%r['page'],accessed_date='2026-12-09',
          verification_status='ทะเบียนยืนยันจากฐานข้อมูลกรมวิชาการเกษตร (ไฟล์สร้าง 16 ก.ค. 2569); ฉลากไม่ได้ตรวจ',
          notes='PDF หน้า %d; วันที่ออก %s วันหมดอายุ %s (พ.ศ. ตามไฟล์); สูตรตรงกับที่ durian-expert ใช้ในคำแนะนำ; ไม่มีวันยกเลิกในไฟล์; ชื่อไทยคัดจากข้อความ PDF'%(r['page'],r['ds'][0],r['ds'][1])))
# manual rows
def man(k,tn,no,yr,page,reg,conc,issue,exp,extra):
    return dict(active_ingredient_id=k,trade_name=tn,registration_number='%s-%s'%(no,yr),registrant=reg,concentration_formulation=conc,registration_expiry=iso(exp),
      label_crops_include_durian='ตรวจไม่ได้',label_phi_days_durian='',source_url=URL+'#page=%d'%page,accessed_date='2026-12-09',
      verification_status='ทะเบียนยืนยันจากฐานข้อมูลกรมวิชาการเกษตร (ไฟล์สร้าง 16 ก.ค. 2569); ฉลากไม่ได้ตรวจ',
      notes='PDF หน้า %d; วันที่ออก %s วันหมดอายุ %s (พ.ศ. ตามไฟล์); ไม่มีวันยกเลิกในไฟล์; ชื่อไทยคัดจากข้อความ PDF; %s'%(page,issue,exp,extra))
rows+= [
 man('petroleum_oil','วอยซ์ (VOICE)',2367,2567,2835,'เคโมฟายล์ บจก.','67% W/V EC','26 ส.ค. 67','25 ส.ค. 73','สามัญในทะเบียน: ไวต์ออยล์ (white oil) ตรงกับคำแนะนำ white oil; ไม่ระบุความเข้มข้นในคำแนะนำ'),
 man('petroleum_oil','เชอร์ออยล์',265,2569,3338,'เชอร์วู้ด คอร์ปอเรชั่น (ประเทศไทย) บมจ.','67% W/V EC','3 ก.พ. 69','2 ก.พ. 75','สามัญในทะเบียน: ไวต์ออยล์ (white oil) ตรงกับคำแนะนำ white oil; ไม่ระบุความเข้มข้นในคำแนะนำ; พบ white oil ที่ยังไม่หมดอายุเพียง 2 ผู้ขอขึ้นทะเบียนที่ต่างกันใน 11 รายการ petroleum/white oil'),
 man('trichoderma_spp','ไตรโคกรีน',1750,2567,2767,'กรีน อินโน ไทย บจก.','1 x 108 cfu/g WP','25 มิ.ย. 67','24 มิ.ย. 73','เชื้อ Trichoderma harzianum strain DOA-TH 50; คำแนะนำของกรมฯ ไม่ระบุสายพันธุ์'),
 man('trichoderma_spp','ไตรม่า',2632,2567,2865,'โซตัส อินเตอร์เนชั่นแนล บจก.','1x109 cfu/g WP','23 ก.ย. 67','22 ก.ย. 73','เชื้อ Trichoderma asperellum strain TST-032 (ไม่ใช่ harzianum); คำแนะนำของกรมฯ ไม่ระบุสายพันธุ์'),
 man('trichoderma_spp','ไตรโค',1919,2565,2307,'อะโกรไบโอเมท บจก.','2×108 cfu/g WP','13 ก.ย. 65','12 ก.ย. 71','เชื้อ Trichoderma asperellum (ไม่ใช่ harzianum); คำแนะนำของกรมฯ ไม่ระบุสายพันธุ์'),
 man('bacillus_subtilis','บาลิส',307,2569,3343,'โซตัส อินเตอร์เนชั่นแนล บจก.','1x108 cfu/g WP','10 ก.พ. 69','9 ก.พ. 75','Bacillus subtilis strain BST-024; คำแนะนำของกรมฯ ไม่ระบุสายพันธุ์'),
 man('bacillus_subtilis','บาซิโก (Basiko)',394,2569,3352,'เรนโบว์ อโกรไซเอนเซส บจก.','1x109 cfu/g WP (10% WP)','17 ก.พ. 69','16 ก.พ. 75','Bacillus subtilis (ไม่ระบุสายพันธุ์ในทะเบียน)'),
 man('bacillus_subtilis','กรีน-แท๊บ (GREEN-TAB)',2743,2568,3269,'ทีเอบี อินโนเวชั่น บจก.','1 x 109 cfu/ml SC','21 พ.ย. 68','20 พ.ย. 74','Bacillus subtilis strain Y1336; สูตร SC ชนิดน้ำ ต่างจากคำแนะนำของกรมฯ ที่ระบุชนิดผง'),
]
NOREC={'sulfur':'คำแนะนำของ durian-expert ระบุ "ผงละลายน้ำ (wettable sulfur)" ไม่ระบุความเข้มข้น ทะเบียนที่พบเป็น 80% WG ชนิดสูตรอาจต่างกัน ต้องตรวจฉลาก',
 'flutriafol':'คำแนะนำของ durian-expert ไม่ระบุความเข้มข้นและชนิดสูตร จึงไม่มีเกณฑ์เทียบ',
 'trifloxystrobin':'คำแนะนำของ durian-expert ไม่ระบุความเข้มข้นและชนิดสูตร จึงไม่มีเกณฑ์เทียบ',
 'pyraclostrobin':'คำแนะนำของ durian-expert ไม่ระบุความเข้มข้นและชนิดสูตร (และยังไม่พบคำแนะนำทางการให้ใช้กับทุเรียน มีเฉพาะผลทดสอบในห้องปฏิบัติการ ตามตารางสาร)',
 'penthiopyrad':'คำแนะนำของ durian-expert ไม่ระบุความเข้มข้นและชนิดสูตร จึงไม่มีเกณฑ์เทียบ',
 'tebuconazole+trifloxystrobin':'คำแนะนำของ durian-expert ไม่ระบุความเข้มข้นและชนิดสูตร จึงไม่มีเกณฑ์เทียบ',
 'metalaxyl+mancozeb':'สูตรไม่ตรงกับคำแนะนำ: คำแนะนำของ durian-expert ระบุ 65% WP แต่ทะเบียนพิมพ์ 8% + 64% WP ต้องตรวจฉลาก'}
for r in rows:
    k=r['active_ingredient_id']
    if k in NOREC:
        r['notes']=r['notes'].replace('สูตรตรงกับที่ durian-expert ใช้ในคำแนะนำ',NOREC[k])
pickle.dump(rows,open('C:/Users/PLE/AppData/Local/Temp/claude/s/476037176489/scratchpad/dl2/final_rows.pkl','wb'))
import collections
print(len(rows)); print(collections.Counter(r['active_ingredient_id'] for r in rows))
for r in rows: print(r['active_ingredient_id'],'|',r['trade_name'],'|',r['registration_number'],'|',r['registrant'],'|',r['concentration_formulation'],'|',r['registration_expiry'])

FIELDS2=['active_ingredient_id','trade_name','registration_number','registrant','concentration_formulation','registration_expiry','label_crops_include_durian','label_phi_days_durian','source_url','accessed_date','verification_status','notes']
order=[l.split(',')[0] for l in open('c:/Users/PLE/OneDrive/Desktop/Durian/data/recommendations.csv',encoding='utf-8-sig').read().split('\n')[1:] if l]
seen=[]
for l in open('c:/Users/PLE/OneDrive/Desktop/Durian/data/active_ingredients.csv',encoding='utf-8-sig').read().split('\n')[1:]:
    if l: seen.append(l.split(',')[0])
mix=['metalaxyl+mancozeb','thiamethoxam+lambda_cyhalothrin','tebuconazole+trifloxystrobin']
idx={k:i for i,k in enumerate(seen+mix)}
rows.sort(key=lambda r:(idx.get(r['active_ingredient_id'],999),r['registration_number']))
with open('c:/Users/PLE/OneDrive/Desktop/Durian/data/registered_products.csv','w',encoding='utf-8-sig',newline='') as f:
    w=csv.DictWriter(f,fieldnames=FIELDS2); w.writeheader(); w.writerows(rows)
print('written',len(rows))
