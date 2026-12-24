import sys,glob
from PIL import Image,ImageDraw
d,n=sys.argv[1],sys.argv[2].split(','); w=int(sys.argv[3]) if len(sys.argv)>3 else 320; c=int(sys.argv[4]) if len(sys.argv)>4 else 2; V=int(sys.argv[5]) if len(sys.argv)>5 else 3
h=w*5//4; r=-(-len(n)//c); s=Image.new('RGB',(c*V*w,r*h),(150,165,180)); q=ImageDraw.Draw(s)
for i,k in enumerate(n):
    for v in range(V):
        im=Image.open(f'{d}/{k}_{v}.png').convert('RGBA').resize((w,h),1); x,y=(i%c*V+v)*w,i//c*h; s.paste(im,(x,y),im)
    q.text((i%c*V*w+4,i//c*h+4),k,fill=0)
s.save('z1.png')
