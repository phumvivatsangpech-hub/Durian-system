import sys, warnings; warnings.filterwarnings("ignore"); import fitz
doc=fitz.open(sys.argv[1]); pg=doc[int(sys.argv[2])-1]
x0,y0,x1,y1=map(float,sys.argv[3].split(","))
pg.get_pixmap(dpi=220, clip=fitz.Rect(x0,y0,x1,y1)).save(sys.argv[4])
