import sys, os
from PIL import Image, ImageDraw
out = sys.argv[1]; cols=int(sys.argv[2]); w=int(sys.argv[3]); files = sys.argv[4:]
ims=[]
for f in files:
    im=Image.open(f).convert('RGB'); r=w/im.width; im=im.resize((w,int(im.height*r))); ims.append((os.path.basename(f),im))
h=max(i.height for _,i in ims)+18
rows=(len(ims)+cols-1)//cols
sheet=Image.new('RGB',(cols*w,rows*h),'white'); d=ImageDraw.Draw(sheet)
for k,(n,im) in enumerate(ims):
    x=(k%cols)*w; y=(k//cols)*h
    sheet.paste(im,(x,y+18)); d.text((x+3,y+3),n,fill='red')
sheet.save(out, quality=85)
