import sys,json,glob;from PIL import Image
bg=(120,135,100,255);m=json.load(open('/home/claude/toro0621-arch/granvald/proto3d/pages/e1map/units.json'))['graywolf'];S=['o:i1_00']+['t:'+n for n in sys.argv[3].split(',')]
a={k:Image.open(f'/home/claude/toro0621-arch/granvald/proto3d/pages/e1map/units/graywolf{s}.webp').convert('RGBA') for k,s in(('at',''),('gt','_g'))}
o=Image.new('RGB',(560*6,560*((len(S)+5)//6)))
for i,q in enumerate(S):
    d,n=q.split(':');c=Image.new('RGBA',(640,640),bg)
    if d=='o':
        k='at' if n in m['at'] else 'gt';x,y,w,h,ox,oy=m[k][n];im=a[k].crop((x,y,x+w,y+h));z=32/27.4286;im=im.resize((int(w*z),int(h*z)));c.alpha_composite(im,(max(0,int(204.8+(ox-10.5*27.4286)*z)),max(0,int(486+(oy-14.765*27.4286)*z))))
    else:c.alpha_composite(Image.open(f'{sys.argv[1]}/graywolf_{n}.png'))
    o.paste(c.convert('RGB').crop((40,40,600,600)),(i%6*560,i//6*560))
o.save(sys.argv[2])
