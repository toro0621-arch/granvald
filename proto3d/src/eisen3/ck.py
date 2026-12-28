import sys;sys.path.insert(0,'/home/claude/mk')
from srv import *
import json
web,out,cols,Z=sys.argv[1],sys.argv[2],int(sys.argv[3]),json.loads(sys.argv[4]);W=H=640
g,u,er,b=page(web,W,H)
g.goto(u+'index.html#still');g.wait_for_function('window.__ok',timeout=240000);g.evaluate("()=>{__v.spin(false);for(const q of['#ui','#ref','h1'])document.querySelector(q)?.style.setProperty('visibility','hidden')}")
ims=[]
for i,(d,t,k) in enumerate(Z):
    g.evaluate("([n,v])=>{__v.V[n]=[...v,'ref'];__v.view(n,1);__v.frame();__v.frame()}",['z%d'%i,[d,t,k]]);g.wait_for_timeout(50);ims.append(Image.open(io.BytesIO(g.screenshot(timeout=120000))).convert('RGB'))
o=Image.new('RGB',(W*cols,H*((len(ims)+cols-1)//cols)))
for i,m in enumerate(ims):o.paste(m,(i%cols*W,i//cols*H))
o.save(out);print(er)
