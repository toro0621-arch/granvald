import sys,glob
from PIL import Image
f=sorted(glob.glob(f'tst/{sys.argv[1]}/*.jpg')); a,b=(int(x) for x in sys.argv[2].split('-')) if len(sys.argv)>2 else (0,999); f=f[a:b]; w=int(sys.argv[3]) if len(sys.argv)>3 else 8; W=250; H=370
s=Image.new('RGB',(W*w,H*-(-len(f)//w)))
for i,q in enumerate(f): s.paste(Image.open(q).resize((W,H)),(i%w*W,i//w*H))
s.save('z1.png'); print(len(f))
