"""完成ページの絵と、脚部詳細設計を同じ縮尺で並べる：cmppage.py 出力"""
s=open('pv.py').read();i=s.index("    for v in vs:");s=s[:i]+"""    import json
    A_=__import__('os').environ.get('ANIME');K=1500;k=K/600;R=Image.open('/mnt/user-data/uploads/4841730d-image.jpg').convert('RGB');fx=json.load(open('legq.json'));S_=.0066
    g.evaluate("()=>{document.querySelectorAll('#ui,h1').forEach(e=>e.style.display='none')}")
    if A_:g.evaluate("()=>document.querySelector('#cel').click()")
    H=['rifle','mg','sword','shield','arm_L','arm_R','thigh_L','fskirt_R','fskirt_L','sskirt_R','sskirt_L','rskirt_R','rskirt_L','cskirt']
    zc=3.40+.0066*(151-401);ims=[]
    for box,d,off,yy in(((165,101,335,701),(0,0,1),5,0),((435,101,595,701),(0,0,-1),-4,0),((705,101,950,701),(-1,0,0),0,21.5),((1010,101,1220,701),(-.8,.12,1),0,15)):
        z=.08+yy*S_;g.evaluate("([d,x,y,z,w,h,f])=>__v.ortho(d,x,y,z,w,h,f)",[d,-.40,zc,z,600*S_,H,fx]);im=Image.open(io.BytesIO(g.screenshot(timeout=120000))).convert('RGB').resize((K,K),3)
        w=int((box[2]-box[0])*k);c=K//2+int(off*k);a=Image.new('RGB',(w*2,K));a.paste(R.crop(box).resize((w,K),3),(0,0));a.paste(im.crop((c-w//2,0,c-w//2+w,K)),(w,0));ims.append(a)
    o=Image.new('RGB',(sum(a.width for a in ims),K));x=0
    for a in ims:o.paste(a,(x,0));x+=a.width
    o.save(out);b.close()
"""
import sys
o=sys.argv[1];sys.argv=['x',o,'1000','1000','x'];exec(s)
