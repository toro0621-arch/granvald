import sys;sys.path.insert(0,'/home/claude/mk')
from srv import *
g,u,er,b=page('/home/claude/z/ew/web',700,1000)
g.goto(u+'index.html#still');g.wait_for_function('window.__ok',timeout=240000);R=Image.open('ref/full.jpg').convert('RGB');o=Image.new('RGB',(1050*4,750))
g.evaluate("()=>{__v.spin(false);for(const q of['#ui','#ref','h1'])document.querySelector(q)?.style.setProperty('visibility','hidden')}")
for i,(c,d,x) in enumerate(((217,[0,0,1],0),(560,[-1,0,0],0),(853,[0,0,-1],0),(1165,[1,0,0],0))):
    g.evaluate("([n,v])=>{__v.V[n]=[...v,'ref'];__v.view(n,1);__v.frame();__v.frame()}",['q%d'%i,[d,[0,3.6,.35 if i%2 else 0],20]]);g.wait_for_timeout(60)
    o.paste(R.crop((c-190,20,c+190,712)).resize((412,750),3),(i*1050+56,0));m=Image.open(io.BytesIO(g.screenshot(timeout=120000))).convert('RGB').resize((525,750),3);o.paste(m,(i*1050+525,0))
o.save('v/fin.png');print(er)
