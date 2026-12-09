import sys, warnings; warnings.filterwarnings("ignore"); import fitz as pymupdf
pdf, out, prefix, pages = sys.argv[1], sys.argv[2], sys.argv[3], sys.argv[4]
doc = pymupdf.open(pdf)
for p in pages.split(","):
    pg = doc[int(p)-1]
    pix = pg.get_pixmap(dpi=int(sys.argv[5]) if len(sys.argv)>5 else 110)
    pix.save(f"{out}/{prefix}_{p}.png")
    print(p, pg.rect)
