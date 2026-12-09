import pypdf,sys
sys.stdout.reconfigure(encoding='utf-8')
r=pypdf.PdfReader(sys.argv[1])
for i in [0,1,1000]:
    print('=== page',i+1)
    print(r.pages[i].extract_text()[:1800])
