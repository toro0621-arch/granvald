"""できたページを設定画と同じ向き・大きさで並べる"""
import sys;sys.path.insert(0,'/home/claude/mk')
from srv import *
g,u,er,b=page('/home/claude/z/ln/web',900,1000)
g.goto(u+'index.html#still');g.wait_for_function('window.__ok',timeout=180000);R=Image.open('ref/full.jpg').convert('RGB');o=Image.new('RGB',(3600,1000))
g.evaluate("()=>{__v.spin(false);for(const q of['#ui','#ref','h1'])document.querySelector(q)?.style.setProperty('display','none');__v.V['q0']=[[0,.0,1],[.1,3.1,0],16.6,'ref'];__v.V['q1']=[[-1,.0,0],[0,3.1,.3],16.6,'ref']}")
for i,(v,c) in enumerate((('q0',222),('q1',560))):
    g.evaluate("v=>{__v.view(v,1);__v.frame();__v.frame()}",v);g.wait_for_timeout(60);o.paste(R.crop((c-190,80,c+190,712)).resize((600,998),3),(i*1500,0));o.paste(Image.open(io.BytesIO(g.screenshot())).convert('RGB'),(i*1500+600,0))
o=o.crop((0,0,3000,1000));o.save('v/cf.png')
