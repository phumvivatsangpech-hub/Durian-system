import re, csv, sys
lines = open(sys.argv[1], encoding="utf-8").read().splitlines()[1982:2664]
codes = re.compile(r"^(\d{1,2}[A-F]?|UN[A-Z]?)$")
entries=[]; buf=[]
for l in lines:
    s=l.strip()
    if not s or s.startswith("=====") or s in ("Active Ingredient","MOA","No.","Mode of Action Classification v11.5") or s.isdigit() and len(s)==2 and not buf:
        continue
    if codes.match(s):
        entries.append((" ".join(buf), s)); buf=[]
    else: buf.append(s)
print("appendix entries", len(entries))
idx = {}
for r in csv.DictReader(open(sys.argv[2], encoding="utf-8-sig")):
    if r["moa_system"]=="IRAC": idx[re.sub(r"\W","",r["name_en"].lower())]=(r["moa_subgroup"] or r["moa_group_code"])
norm=lambda x: re.sub(r"\W","",x.lower())
for n,c in entries:
    k=norm(n)
    if k not in idx: print("MISSING", n, c)
    elif idx[k]!=c: print("DIFF", n, c, idx[k])
apx={norm(n) for n,c in entries}
print("in index not in appendix:", [k for k in idx if k not in apx])
