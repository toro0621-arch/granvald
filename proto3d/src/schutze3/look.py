import sys;sys.path.insert(0,'/home/claude/mk')
from srv import *
W,H=700,900
g,u,er,b=page('/home/claude/z/sz/web',W,H)
g.goto(u+'index.html#still');g.wait_for_function('window.__ok',timeout=240000);g.evaluate("()=>{__v.spin(false);for(const q of['#ui','#ref','h1'])document.querySelector(q)?.style.setProperty('visibility','hidden')}")
names=g.evaluate("[...document.querySelectorAll('#views button')].map(b=>b.textContent)")
def sheet(out,L):
    ims=[]
    for v in L:g.evaluate("v=>{__v.view(v,1);__v.frame();__v.frame()}",v);g.wait_for_timeout(60);ims.append(Image.open(io.BytesIO(g.screenshot(timeout=120000))).convert('RGB'))
    c=5;o=Image.new('RGB',(W*c,H*((len(ims)+c-1)//c)))
    for i,m in enumerate(ims):o.paste(m,(i%c*W,i//c*H))
    o.resize((o.width*2//3,o.height*2//3),3).save(out)
sheet('v/look.png',names);g.evaluate("document.querySelector('#cloth').click()");sheet('v/look2.png',names[:8]+names[8:10]);print(er,names)
