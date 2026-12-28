import sys;sys.path.insert(0,'/home/claude/mk')
from srv import *
W=H=1500
g,u,er,b=page('/home/claude/z/sz/web',W,H)
g.goto(u+'index.html#still');g.wait_for_function('window.__ok',timeout=240000);g.evaluate("()=>{__v.spin(false);for(const q of['#ui','#ref','h1'])document.querySelector(q)?.style.setProperty('visibility','hidden')}")
o=Image.new('RGB',(2400,1600))
for r,(f,c) in enumerate((('cloth',1),('full',0))):
    if r:g.evaluate("document.querySelector('#cloth').click()")
    R=Image.open(f'ref/{f}.jpg').convert('RGB')
    for i,(d,cx) in enumerate((([0,.0,1],215),([-1,0,0],540),([0,0,-1],850))):
        o.paste(R.crop((cx-185,30,cx+185,715)).resize((400,740),3),(i*800,r*800));g.evaluate("([n,v])=>{__v.V[n]=[...v,'ref'];__v.view(n,1);__v.frame();__v.frame()}",['c%d%d'%(r,i),[d,[0,3.55,0],14]]);g.wait_for_timeout(50);m=Image.open(io.BytesIO(g.screenshot(timeout=120000))).convert('RGB');m.crop((345,0,1155,1500)).resize((400,740),3).save('/tmp/_c.png');o.paste(Image.open('/tmp/_c.png'),(i*800+400,r*800))
o.save('v/cmp.png');print(er)
