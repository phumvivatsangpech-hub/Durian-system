import pypdf,sys
sys.stdout.reconfigure(encoding='utf-8')
r=pypdf.PdfReader(sys.argv[1])
for i in (3499,3500):
    print('=== page',i+1); print(r.pages[i].extract_text()[-2500:])
print(r.metadata.get('/CreationDate'), r.metadata.get('/ModDate'))
