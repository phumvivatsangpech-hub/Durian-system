import sys, csv, re, warnings; warnings.filterwarnings("ignore"); import fitz
doc = fitz.open(sys.argv[1])
ix = [r for r in csv.DictReader(open(sys.argv[2], encoding="utf-8-sig")) if r["moa_system"]=="FRAC"]
gr = [r for r in csv.DictReader(open(sys.argv[3], encoding="utf-8-sig")) if r["moa_system"]=="FRAC"]
print("FRAC groups", len(gr), "index rows", len(ix))
alltext = " ".join(doc[i].get_text() for i in range(3,18))
toks = set(re.findall(r"[A-Za-z0-9#\-]+", alltext.replace("\u2010","-")))
for r in ix:
    for t in re.findall(r"[A-Za-z0-9#\-]+", r["name_en"]):
        if t not in toks and t not in ("Trichoderma","Clonostachys","Coniothyrium","Hanseniaspora","Talaromyces","Saccharomyces","Bacillus","Gluconobacter","Pseudomonas","Rhizobium","Streptomyces","Willaertia"):
            print("token not in pdf:", t, "|", r["name_en"])
# common-name column words
names = set()
for i in range(3,18):
    pg = doc[i]; W = pg.get_text("words")
    hdr = [w for w in W if w[4]=="COMMON"]
    if not hdr: continue
    h = hdr[0]; x0, x1 = h[0]-22, h[2]+22
    for w in W:
        cx=(w[0]+w[2])/2
        if x0<cx<x1 and w[1]>h[3]+5 and w[1]<740: names.add(w[4].lower())
mine = set(t.lower() for r in ix for t in re.findall(r"[A-Za-z0-9#\-\.]+", r["name_en"]))
print("words in COMMON NAME column not in index:", sorted(n for n in names if n.strip("(),.\"“”") not in mine))
