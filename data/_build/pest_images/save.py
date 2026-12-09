# usage: save.py src dst [x0 y0 x1 y1 fractions]
import sys, os
from PIL import Image
src, dst = sys.argv[1], sys.argv[2]
im = Image.open(src); im.load()
if im.mode not in ('RGB',): im = im.convert('RGB')
if len(sys.argv) > 3:
    x0,y0,x1,y1 = map(float, sys.argv[3:7]); W,H = im.size
    im = im.crop((int(x0*W), int(y0*H), int(x1*W), int(y1*H)))
m = 1600
if max(im.size) > m:
    r = m/max(im.size); im = im.resize((int(im.width*r), int(im.height*r)), Image.LANCZOS)
os.makedirs(os.path.dirname(dst), exist_ok=True)
q = 85
while True:
    im.save(dst, 'JPEG', quality=q, optimize=True)
    if os.path.getsize(dst) < 1_000_000 or q <= 50: break
    q -= 10
print(dst, im.size, os.path.getsize(dst))
