import pypdf,sys
sys.stdout.reconfigure(encoding='utf-8')
a,b=int(sys.argv[2]),int(sys.argv[3])
r=pypdf.PdfReader(sys.argv[1])
with open(sys.argv[4],'w',encoding='utf-8') as f:
    for i in range(a,min(b,len(r.pages))):
        f.write('\n<<<PAGE %d>>>\n'%(i+1))
        try: f.write(r.pages[i].extract_text())
        except Exception as e: f.write('ERR %s'%e)
        f.flush()
