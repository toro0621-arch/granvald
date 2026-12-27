import sys;sys.path.insert(0,'/home/claude/mk')
from srv import *
g,u,er,b=page('/home/claude/z/ln/web',700,800)
g.goto(u+'index.html#still');g.wait_for_function('window.__ok',timeout=180000);L=g.evaluate("Object.keys(__v.V)");ims=[]
g.evaluate("()=>{__v.spin(false);for(const q of['#ui','#ref'])document.querySelector(q)?.style.setProperty('display','none')}")
for v in L:g.evaluate("v=>{__v.view(v,1);__v.frame();__v.frame()}",v);g.wait_for_timeout(60);ims.append(Image.open(io.BytesIO(g.screenshot())).convert('RGB'))
o=Image.new('RGB',(700*5,800*((len(ims)+4)//5)))
for i,m in enumerate(ims):o.paste(m,(i%5*700,i//5*800))
o.save('v/look.png');print(L,er,o.size)
