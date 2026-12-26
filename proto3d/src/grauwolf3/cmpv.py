import sys
from PIL import Image
a=Image.open(sys.argv[1]);r=Image.open('ref/full.jpg').convert('RGB');n=a.width//a.height;h=a.height;k=float(sys.argv[3]) if len(sys.argv)>3 else 1.62
o=Image.new('RGB',(h*n*1,h*2));o.paste(a,(0,h))
for i,(cx,by) in enumerate(((250,540),(815,532),(1160,549),(1488,551))):
    w=int(h/k);c=r.crop((cx-w//2,by-int(w*.955),cx+w//2,by+int(w*.045))).resize((h,h));o.paste(c,(i*h,0))
o.save(sys.argv[2])
