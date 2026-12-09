import sys,re
from pypdf import PdfReader
out=sys.stdout.buffer
r=PdfReader(sys.argv[1]); n=int(sys.argv[2]); pats=sys.argv[3:]
out.write(("pages %d\n"%len(r.pages)).encode())
for i,p in enumerate(r.pages):
    t=p.extract_text() or ""
    if i<n: out.write(("P%d: %s\n"%(i+1,t[:1500])).encode("utf-8"))
    for ln in t.splitlines():
        if any(re.search(x,ln,re.I) for x in pats): out.write(("p%d: %s\n"%(i+1,ln[:300])).encode("utf-8"))
