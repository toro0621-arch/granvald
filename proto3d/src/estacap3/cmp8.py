"""できたページの絵を、全身の8面図とならべる"""
import sys;sys.path.insert(0,'/home/claude/mk')
from srv import *
g,u,er,b=page('web',500,900);g.goto(u+'index.html#still');g.wait_for_function('window.__ok',timeout=240000);g.evaluate("()=>{for(const q of['#ui','#ref','h1'])document.querySelector(q)?.style.setProperty('visibility','hidden')}")
R=Image.open('ref/full.jpg').convert('RGB');cx=[145,315,455,597,767,936,1073,1213];r=.7071;V=[(0,1),(-r,r),(-1,0),(-r,-r),(0,-1),(r,-r),(1,0),(r,r)];o=Image.new('RGB',(300*8,1120))
for i in range(8):
    g.evaluate("([x,z])=>{__v.V.zz=[[x,.02,z],[0,3.97,0],19.6,'ref'];__v.view('zz',1);__v.frame();__v.frame()}",list(V[i]));g.wait_for_timeout(60)
    m=Image.open(io.BytesIO(g.screenshot(timeout=120000))).convert('RGB');o.paste(m.crop((40,140,460,900-140)).resize((300,443)),(i*300,600));o.paste(R.crop((cx[i]-95,175,cx[i]+95,650)).resize((224,560),3),(i*300+38,20))
o.save(sys.argv[1]);print(er)
