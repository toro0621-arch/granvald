import sys;sys.path.insert(0,'/home/claude/mk')
from srv import *
W,H=390,780
g,u,er,b=page('/home/claude/z/sz/web',W,H)
g.goto(u+'index.html#still');g.wait_for_function('window.__ok',timeout=240000);ims=[]
def sh(n=20):
    for _ in range(n):g.evaluate("__v.frame()");g.wait_for_timeout(40)
    ims.append(Image.open(io.BytesIO(g.screenshot(timeout=120000))).convert('RGB'))
C="t=>[...document.querySelectorAll('button')].find(b=>b.textContent===t).click()"
for t in('斜め','顔','手'):g.evaluate(C,t);sh()
g.evaluate(C,'斜め')
for t in('設定画','布','銃','目の光','暗く'):g.evaluate(C,t);sh()
print(er,g.evaluate("[document.documentElement.scrollWidth>innerWidth,[...document.querySelectorAll('.row')].map(r=>[r.scrollWidth,r.clientWidth]),[...document.querySelectorAll('#ui button')].map(b=>b.textContent).join(' ')]"))
o=Image.new('RGB',(W*8,H))
for i,m in enumerate(ims):o.paste(m,(i*W,0))
o.save('v/btn.png')
