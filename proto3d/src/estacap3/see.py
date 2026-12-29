"""できたページを、姿勢と向きごとに見る: see.py 出力 幅 高さ 列 '[["rest","斜め"],…]'"""
import sys,json;sys.path.insert(0,'/home/claude/mk')
from srv import *
out,w,h,c,L=sys.argv[1],*map(int,sys.argv[2:5]),json.loads(sys.argv[5])
g,u,er,b=page('web',w,h);g.goto(u+'index.html#still');g.wait_for_function('window.__ok',timeout=240000);cur='rest';o=Image.new('RGB',(w*c,h*((len(L)+c-1)//c)))
for i,(st,n) in enumerate(L):
    if st!=cur:g.evaluate("([a,b])=>document.querySelector('#'+(a==='rest'?b:a)).click()",[st,cur]);cur=st
    r=g.evaluate("n=>{const b=[...document.querySelectorAll('#views button')].find(b=>b.textContent===n);if(!b)return n;b.click();__v.view(n,1);__v.frame();__v.frame()}",n)
    if r:print('NG',st,r)
    g.wait_for_timeout(60);o.paste(Image.open(io.BytesIO(g.screenshot(timeout=120000))).convert('RGB'),(i%c*w,i//c*h))
o.save(out);print(er)
