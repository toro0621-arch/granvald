"""完成ページの絵と設定画を同じ範囲・縮尺で並べる（武器と腕は消す）: cmppage.py 出力"""
s=open('pv.py').read();i=s.index("    for v in vs:");s=s[:i]+"""    from PIL import ImageDraw
    K=900;R=Image.open('/mnt/user-data/uploads/0967a049-image.jpg').convert('RGB');rows=[]
    g.evaluate("()=>{document.querySelectorAll('#ui,h1').forEach(e=>e.style.display='none')}")
    for box,mode,cx,gr in(((120,400,300,580),'f',271.3,692),((110,540,280,710),'f',271.3,692),((470,400,650,580),'s',535,693),((470,540,640,710),'s',535,693),((665,530,805,670),'b',796,692)):
        w=(box[2]-box[0])/100;x=((box[0]+box[2])/2-cx)/100*(-1 if mode=='b' else 1);z=(gr-(box[1]+box[3])/2)/100
        g.evaluate("([m,x,z,w,h])=>__v.ortho(m,x,z,w,h)",[mode,x,z,w,['rifle','mg','sword','shield','arm_L','arm_R']+(['thigh_L'] if mode=='s' else [])]);im=Image.open(io.BytesIO(g.screenshot(timeout=120000))).convert('RGB').resize((K,K),3)
        a=Image.new('RGB',(K*2,K));a.paste(R.crop(box).resize((K,K),3),(0,0));a.paste(im,(K,0));rows.append(a)
    o=Image.new('RGB',(K*4,K*3))
    for k,a in enumerate(rows):o.paste(a,((k%2)*K*2,(k//2)*K))
    o.save(out);b.close()
"""
import sys
o=sys.argv[1];sys.argv=['x',o,'900','900','x'];exec(s)
