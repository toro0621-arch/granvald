import sys;sys.path.insert(0,'/home/claude/mk')
from srv import *
W=H=900
g,u,er,b=page('/home/claude/z/ew/web',W,H)
g.goto(u+'index.html#still');g.wait_for_function('window.__ok',timeout=240000);g.evaluate("()=>{__v.spin(false);for(const q of['#ui','#ref','h1'])document.querySelector(q)?.style.setProperty('visibility','hidden')}")
Z=[[[-.8,.1,.8],[-1.1,4.5,.1],3.4],[[.7,.1,1],[1.0,4.5,.1],3.4],[[1,.05,.2],[0,5.5,0],3.2],[[0,.02,1],[0,4.6,.3],4.2],[[.3,.1,1],[.1,1.9,.3],5.0],[[-.9,.1,-.5],[-.7,1.3,0],5.5],[[-.6,-.1,-1],[1.3,3.1,.3],3.4],[[0,.1,-1],[0,3.4,-.4],4.6]]
ims=[]
for i,(d,t,k) in enumerate(Z):
    g.evaluate("([n,v])=>{__v.V[n]=[...v,'ref'];__v.view(n,1);__v.frame();__v.frame()}",['z%d'%i,[d,t,k]]);g.wait_for_timeout(50);ims.append(Image.open(io.BytesIO(g.screenshot(timeout=120000))).convert('RGB'))
o=Image.new('RGB',(W*4,H*2))
for i,m in enumerate(ims):o.paste(m,(i%4*W,i//4*H))
o.save('v/zoom.png')
