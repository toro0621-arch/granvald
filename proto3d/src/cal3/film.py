"""走りを画面で1まわり連続で撮って、部位の位置が飛んでいないか調べる"""
s=open('pv.py').read();i=s.index("    for v in vs:");s=s[:i]+"""    r=g.evaluate('''()=>{__v.spin(false);__v.view('斜め',1);__v.mode('run');const o=[],N=240;const L=__v.links();for(let i=0;i<=N;i++){__v.set(i/N*2,1);__v.frame(.00001);o.push(__v.links())}return o}''')
    m={}
    for a,b_ in zip(r,r[1:]):
        for k in a:
            d=sum((x-y)**2 for x,y in zip(a[k],b_[k]))**.5;m[k]=max(m.get(k,0),d)
    print('1こまの最大のずれ',{k:round(v,3) for k,v in m.items()});ims=[]
    for t in [x/12 for x in range(12)]:
        g.evaluate('t=>{__v.set(t,1);__v.frame(.00001)}',t);ims.append(Image.open(io.BytesIO(g.screenshot(timeout=120000))).convert('RGB'))
    im=Image.new('RGB',(W*6,HH*2))
    for k,q in enumerate(ims):im.paste(q,(k%6*W,k//6*HH))
    im.save(out);b.close()
"""
import sys;sys.argv=['x','/tmp/film.png','420','640','x'];exec(s)
