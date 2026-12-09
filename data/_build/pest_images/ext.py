import pypdf,sys
sys.stdout.reconfigure(encoding='utf-8')
r=pypdf.PdfReader(sys.argv[1])
with open(sys.argv[2],'w',encoding='utf-8') as f:
    for i,p in enumerate(r.pages):
        f.write('\n<<<PAGE %d>>>\n'%(i+1))
        try: f.write(p.extract_text())
        except Exception as e: f.write('ERR %s'%e)
