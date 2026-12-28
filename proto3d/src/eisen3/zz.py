import sys;sys.path.insert(0,'/home/claude/mk')
from srv import *
W=H=900;out=sys.argv[1]
g,u,er,b=page('/home/claude/z/ew/web',W,H)
g.goto(u+'index.html#still');g.wait_for_function('window.__ok',timeout=240000);g.evaluate("()=>{__v.spin(false);for(const q of['#ui','#ref','h1'])document.querySelector(q)?.style.setProperty('visibility','hidden')}")
Z=[[[0,.02,1],[0,5.95,.3],1.75],[[.8,.08,1],[0,5.95,.3],1.75],[[1,.03,.1],[0,6.0,.1],1.9],[[.85,.15,-.6],[0,6.0,.0],2.0],[[0,.0,1],[0,5.97,.3],.85],[[-.7,.02,1],[0,5.97,.3],.85],[[0,-.35,1],[0,5.9,.3],1.5],[[-.35,.5,1],[0,5.95,.3],1.7]]
ims=[]
for i,(d,t,k) in enumerate(Z):
    g.evaluate("([n,v])=>{__v.V[n]=[...v,'ref'];__v.view(n,1);__v.frame();__v.frame()}",['z%d'%i,[d,t,k]]);g.wait_for_timeout(50);ims.append(Image.open(io.BytesIO(g.screenshot(timeout=120000))).convert('RGB'))
o=Image.new('RGB',(W*4,H*2))
for i,m in enumerate(ims):o.paste(m,(i%4*W,i//4*H))
o.save(out)
