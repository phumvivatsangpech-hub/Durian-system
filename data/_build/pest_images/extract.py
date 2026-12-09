import sys, os, warnings
warnings.filterwarnings("ignore")
import fitz as pymupdf
pdf, outdir, p0, p1 = sys.argv[1], sys.argv[2], int(sys.argv[3]), int(sys.argv[4])
os.makedirs(outdir, exist_ok=True)
doc = pymupdf.open(pdf)
for pno in range(p0-1, p1):
    page = doc[pno]
    # page render
    pix = page.get_pixmap(dpi=60)
    pix.save(os.path.join(outdir, f"page{pno+1:03d}.png"))
    for i, info in enumerate(page.get_images(full=True)):
        xref = info[0]
        try:
            d = doc.extract_image(xref)
        except Exception as e:
            print('err', pno+1, e); continue
        w, h = d['width'], d['height']
        if w < 200 or h < 150: continue
        rects = page.get_image_rects(xref)
        fn = os.path.join(outdir, f"p{pno+1:03d}_{i}_{w}x{h}.{d['ext']}")
        open(fn, 'wb').write(d['image'])
        print(pno+1, i, w, h, d['ext'], len(d['image']), [tuple(round(v) for v in r) for r in rects][:2])
