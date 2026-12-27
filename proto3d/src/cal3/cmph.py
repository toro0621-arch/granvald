"""完成ページの頭と設定画を同じ縮尺で並べる：cmph.py 出力 [光を消す=off]"""
import sys
OFF='off' in sys.argv
s=open('pv.py').read();i=s.index("    for v in vs:");s=s[:i]+"""
    g.evaluate("()=>{document.querySelectorAll('#ui,h1,#msg').forEach(e=>e.style.display='none')}")
    if OFF:g.evaluate("()=>document.querySelector('#eye').click()")
    R_=Image.open('ref/head.jpg').convert('RGB');S_=.0028;K=1000/240;row=[]
    for d,cx,cd,box in(((0,0,1),0,None,(73,265,313,505)),((1,0,0),None,455,(335,265,575,505)),((.44,.10,.89),None,None,(1000,265,1240,505))):
        z=5.375-(385-383)*S_;x=0;zz=0
        if cd:zz=-(-.145+(cd-525)*S_)
        if box[0]==1000:x,zz=OX,OZ
        g.evaluate("([d,x,y,z,w,h])=>__v.ortho(d,x,y,z,w,h,{})",[d,x,z,zz,240*S_,['rifle','mg','sword','shield','arm_L','arm_R','shoulder_L','shoulder_R']])
        a=Image.open(io.BytesIO(g.screenshot(timeout=120000))).convert('RGB');row.append((R_.crop(box).resize((1000,1000),3),a))
    o=Image.new('RGB',(3000,2000));[o.paste(q,(k*1000,j*1000)) for k,p_ in enumerate(row) for j,q in enumerate(p_)];o.save(out);b.close()
"""
OX,OZ=.03,.12
o=sys.argv[1];sys.argv=['x',o,'1000','1000','x'];exec(s)
