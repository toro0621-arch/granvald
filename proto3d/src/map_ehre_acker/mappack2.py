"""エーレとアッカーの絵をまとめる：mappack2.py e1mapフォルダ srcフォルダ [ehre|acker]。em/f と am/f0〜f3（操縦士ちがい）を読む"""
import sys,glob,json,os,math
P,S=map(os.path.abspath,sys.argv[1:3]);HERE=os.path.dirname(os.path.abspath(__file__));os.chdir(S)
s=open('gpack.py').read();exec(open('wpack.py').read().split("meta={}")[0]);exec(s[s.index('def cutp'):s.index("for n in('cal'")])
m=open('mini.py').read();exec(m[m.index('import json'):m.index("M=json")])
S_=640/23;U=json.load(open(P+'/units.json'))
for K,D,F in(('ehre','em','f'),('acker','am','f0')):
    if len(sys.argv)>3 and K not in sys.argv[3:]:continue
    D=f'{HERE}/{D}';C=U[K]={'org':[(320-4*S_)/S_,11.5+5.6*math.cos(math.radians(22))],'s':S_};nm=lambda p:os.path.basename(p)[len(K)+1:-4]
    gd=lambda k:[round(v/2,4) for v in json.load(open(f'{D}/sp/{k}/run.json'))['dist'][:48:4]]
    C['gd']={'w':gd('w'),'r':gd('r')};C['run']=U['graywolf']['run'];C['wc']=U['graywolf']['wc'];C['mini']={}
    for pat,out,W,key in(('i',K,2400,'at'),('[rw]',K+'_g',4000,'gt')):
        it=[(nm(p),*cutp(p)) for p in sorted(glob.glob(f'{D}/{F}/{K}_{pat}?_??.png'))];sh,at=shelf(it,W);sh.save(f'{P}/units/{out}.webp',quality=86,alpha_quality=90,method=4);C[key]=at;print(out,sh.size,len(at))
        C['mini'][key]=sheet(f'{P}/units/{out}.webp',at.items(),f'{P}/units/{K}_{"s" if key=="at" else "gs"}.webp',**({} if key=='at' else {'MW':3000}))
    if K=='acker':
        # 操縦士のちがう所だけを切りぬいて、上に重ねる絵にする
        it=[]
        for w in(1,2,3):
            for p in sorted(glob.glob(f'{D}/f{w}/acker_*.png')):
                a=np.asarray(Image.open(p).convert('RGBA')).astype(int);b=np.asarray(Image.open(p.replace(f'/f{w}/','/f0/')).convert('RGBA')).astype(int);d=np.abs(a-b).max(2)>5
                assert np.abs(a[...,3]-b[...,3]).max()<3
                if not d.any():continue
                from scipy.ndimage import binary_dilation,gaussian_filter
                q=binary_dilation(d,iterations=2);o=a.copy();o[...,3]=np.where(q,a[...,3],0);im=Image.fromarray(o.astype('uint8'));B=Image.fromarray((q*255).astype('uint8')).getbbox();it.append((f'{w}/{nm(p)}',im.crop(B),B[:2]))
        sh,at=shelf(it,2400);sh.save(P+'/units/acker_p.webp',quality=90,alpha_quality=95,method=4);mi=sheet(P+'/units/acker_p.webp',at.items(),P+'/units/acker_ps.webp',MW=2000)
        C['who']=[{'at':{k[2:]:v for k,v in at.items() if k[0]==str(w)},'mini':{k[2:]:v for k,v in mi.items() if k[0]==str(w)}} for w in(1,2,3)];print('操縦士',sh.size,len(at),[max(v[i] for v in at.values()) for i in(2,3)])
json.dump(U,open(P+'/units.json','w'),separators=(',',':'))
