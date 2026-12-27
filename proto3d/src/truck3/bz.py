import sys,json,glob,os;from PIL import Image,ImageDraw
import bposes as BP
d,c,PAD=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]);F=json.load(open('truck.json'))['f'];L=[n for n in BP.F if os.path.exists(f'{d}/t_{n}.png')];im=[Image.open(f'{d}/t_{n}.png') for n in L];W,H=im[0].size;S=Image.new('RGB',(W*c,H*-(-len(L)//c)),(120,140,150));D=ImageDraw.Draw(S)
for i,(n,m) in enumerate(zip(L,im)):
    x,y=i%c*W,i//c*H;S.paste(m,(x,y),m);D.text((x+4,y+4),n,fill='yellow');D.line((x,y+H*.926,x+W,y+H*.926),fill=(60,90,90));D.rectangle((x+W/2-H*.4,y,x+W/2+H*.4,y+H-1),outline=(90,110,130))
    for k,col in(('tip','red'),('head','cyan'),('chest','lime'),('base','orange'),('fw','white'),('rw','white'),('ex','magenta')):
        q=F[n]['pt'][k];a,b=x+W/2+(q[0]-.5)*.8*H,y+q[1]*H;D.ellipse((a-2,b-2,a+2,b+2),fill=col)
S.save('/tmp/tz.png');print(S.size)
