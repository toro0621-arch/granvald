import sys;sys.path.insert(0,'/home/claude/mk')
from srv import *
W,H=760,860
g,u,er,b=page('/home/claude/z/ew/web',W,H)
g.goto(u+'index.html#still');g.wait_for_function('window.__ok',timeout=240000);g.evaluate("()=>{__v.spin(false);for(const q of['#ui','#ref'])document.querySelector(q)?.style.setProperty('visibility','hidden')}")
def sheet(out,L):
    ims=[]
    for v in L:g.evaluate("v=>{__v.view(v,1);__v.frame();__v.frame()}",v);g.wait_for_timeout(60);ims.append(Image.open(io.BytesIO(g.screenshot(timeout=120000))).convert('RGB'))
    c=5;o=Image.new('RGB',(W*c,H*((len(ims)+c-1)//c)))
    for i,m in enumerate(ims):o.paste(m,(i%c*W,i//c*H))
    o.save(out);print(out,L)
names=lambda:g.evaluate("[...document.querySelectorAll('#views button')].map(b=>b.textContent)")
sheet('v/look.png',names());g.evaluate("document.querySelector('#aim').click()");sheet('v/look2.png',names());print(er)
