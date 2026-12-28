import sys;sys.path.insert(0,'/home/claude/mk')
from srv import *
W=H=2200;out=sys.argv[1]
g,u,er,b=page('/home/claude/z/ew/web',W,H)
g.goto(u+'index.html#still');g.wait_for_function('window.__ok',timeout=240000);g.evaluate("()=>{__v.spin(false);for(const q of['#ui','#ref','h1'])document.querySelector(q)?.style.setProperty('visibility','hidden');for(const n of['gun','sword'])document.querySelector(`[data-part=${n}]`).click()}")
R=Image.open('ref/head2.jpg').convert('RGB');s=700;o=Image.new('RGB',(s*4,s))
C=[((186,320),[0,.0,1]),((508,320),[-1,0,0])]
import numpy as np
for i,((cx,cy),d) in enumerate(C):
    r=190;o.paste(R.crop((cx-r,cy-r,cx+r,cy+r)).resize((s,s),3),(i*2*s,0))
    g.evaluate("([n,v])=>{__v.V[n]=[...v,'ref'];__v.view(n,1);__v.frame();__v.frame()}",['q%d'%i,[d,[0,6.02,.0],9]]);g.wait_for_timeout(50);m=Image.open(io.BytesIO(g.screenshot(timeout=120000))).convert('RGB');k=int(sys.argv[2]);m.crop((W//2-k,H//2-k,W//2+k,H//2+k)).resize((s,s),3).save('/tmp/_q.png');o.paste(Image.open('/tmp/_q.png'),(i*2*s+s,0))
o.save(out)
