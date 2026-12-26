import sys,json;from PIL import Image
G='/home/claude/toro0621-arch/granvald/proto3d/pages/e1map/';m=json.load(open(G+'meta.json'));bg=(120,135,100,255)
def old(u,n):
    k='at' if n in m[u]['at'] else 'gt';x,y,w,h,ox,oy=m[u][k][n];c=Image.new('RGBA',(640,640),bg);c.alpha_composite(Image.open(G+u+('.webp' if k=='at' else '_g.webp')).convert('RGBA').crop((x,y,x+w,y+h)),(ox,oy));return c
def new(d,n):c=Image.new('RGBA',(640,640),bg);c.alpha_composite(Image.open(f'{d}/cannon_{n}.png'));return c
L=[x.split(':') for x in sys.argv[2:]];ims=[new(a,b) if a not in('cal','zekt','hound','golm') else old(a,b) for a,b in L];cw,ch=400,429;c=6
o=Image.new('RGB',(cw*c,ch*((len(ims)+c-1)//c)))
for i,q in enumerate(ims):o.paste(q.convert('RGB').crop((40,0,600,600)).resize((400,429)),(i%c*cw,i//c*ch))
o.save(sys.argv[1])
