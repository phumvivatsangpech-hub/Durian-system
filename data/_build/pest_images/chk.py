import pypdf,sys
sys.stdout.reconfigure(encoding='utf-8')
r=pypdf.PdfReader('C:/Users/PLE/AppData/Local/Temp/claude/s/476037176489/scratchpad/dl2/reg2.pdf')
for p,key in [(1519,'140 - 2563'),(3338,'265 - 2569'),(2767,'1750 - 2567')]:
    t=r.pages[p-1].extract_text()
    i=t.find(key); print('--- page',p); print(t[i:i+520])
