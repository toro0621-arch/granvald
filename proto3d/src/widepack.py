"""戦闘の絵をまとめる：python3 widepack.py cal|wide|old|front …
cal＝新しいカラドリウス（cal3/btf）、wide＝横に広く撮り直した前のモデル（proto/bw）、old＝影が枠で切れている絵のはしをぼかす、front＝敵の締めのカット（proto/bf）"""
import sys,json,os,glob,numpy as np,cv2
from PIL import Image
O=os.path.join(os.path.dirname(os.path.abspath(__file__)),'../pages/e1map/battle2/');M=json.load(open(O+'meta.json'));PADW=320
def feather(a,n=70):
    """枠のはしで切れた影を、なめらかに消す（機体＝不透明な所はそのまま）"""
    h,w=a.shape[:2];x=np.arange(w);f=np.clip(np.minimum(x,w-1-x)/n,0,1).astype(np.float32);al=a[...,3].astype(np.float32);sh=(al<200)&(a[...,:3].max(2)<70);a[...,3]=np.where(sh,al*f*f*(3-2*f),al).astype(np.uint8);return a
def air(a):
    """高く飛ぶコマ：絵に入っている地面の影を消す（機体から離れた、下のほうの暗い半透明の部分だけ）"""
    al=(a[...,3]>8).astype(np.uint8);n,lb,st,_=cv2.connectedComponentsWithStats((a[...,3]>200).astype(np.uint8));big=lb==1+int(np.argmax(st[1:,4]));near=cv2.dilate(big.astype(np.uint8),np.ones((5,5),np.uint8))>0;a[...,3]=np.where(near,a[...,3],0);return a
def tint(a,k=.98):
    c=a[...,:3].astype(np.float32);red=(c[...,0]>c[...,1]*1.7)&(c[...,0]>90);t=np.clip(c*np.float32([.98,.66,.47])*k,0,255);a[...,:3]=np.where(red[...,None],c,t).astype(np.uint8);return a
def atlas(g,L,WW=2400,q=84):
    """L＝[(名前, 絵, 左のずれ)]。絵は高さ800"""
    P=[];X=Y=R=0
    for n,a,ox in L:
        m=a[...,3]>8;ys=np.where(m.any(1))[0];xs=np.where(m.any(0))[0];x0,x1,y0,y1=int(xs[0]),int(xs[-1])+1,int(ys[0]),int(ys[-1])+1;c=a[y0:y1,x0:x1];h,w=c.shape[:2]
        if X+w>WW:X=0;Y+=R+2;R=0
        P.append((c,X,Y));M['at'][n]=[g,X,Y,w,h,x0-ox,y0];X+=w+2;R=max(R,h)
    A=np.zeros((Y+R,WW,4),np.uint8)
    for c,x,y in P:A[y:y+c.shape[0],x:x+c.shape[1]]=c
    Image.fromarray(A).save(O+g+'.webp','WEBP',quality=q,method=5,alpha_quality=88);print(g,A.shape,os.path.getsize(O+g+'.webp')//1024,'KB')
def rd(p,t=0):
    im=Image.open(p).convert('RGBA');a=np.asarray(im).copy()
    if t:a=tint(a,t)
    if a.shape[0]!=800:
        k=800/a.shape[0];f=a[...,3:].astype(np.float32)/255;b=np.dstack([a[...,:3]*f,a[...,3:]]).astype(np.float32);b=cv2.resize(b,(round(a.shape[1]*k),800),interpolation=cv2.INTER_AREA);f=np.maximum(b[...,3:]/255,1/255);b[...,:3]/=f;a=np.clip(b,0,255).astype(np.uint8)
    return feather(a)
def lit(a):
    """鉄の機体（アイゼンヴァハト）：暗い所を少し持ち上げる"""
    c=a[...,:3].astype(np.float32)/255;a[...,:3]=(np.clip(c**.86*1.08,0,1)*255).astype(np.uint8);return a
Y=[f'{i:02d}' for i in range(12)]
if 'cal' in sys.argv:
    S=os.environ.get('CAL','/home/claude/cal3d/btf');B=json.load(open(os.environ.get('BT','/home/claude/cal3d/bt.json')))
    G=dict(c_n=['ntalk','nev']+['ny'+i for i in Y],c_draw=[f'd{i}' for i in range(5)],c_base=['talk','ev']+['y'+i for i in Y],c_sword=['dash']+[f'w{i}' for i in range(5)]+[f'f{i}' for i in range(10)],c_cross=[f'g{i}' for i in range(9)]+['zan'],c_gun=['talkg','aim','rec','front'],c_gunb=[n for n in B['f'] if n[0] in 'oji' and n[1:].isdigit() and n[:2]!='o6'],c_fr=[f'zf{i}' for i in range(4)],c_as1=[n for n in B['f'] if n[0] in 'zc' and n[1:].isdigit()],c_as2=[n for n in B['f'] if n[0]=='x' and n[1:].isdigit()],c_as3=[n for n in B['f'] if n[0]=='t' and n[1:].isdigit()],c_as5=[n for n in B['f'] if n[0] in 'ab' and n[1:].isdigit()],c_as4=[n for n in B['f'] if n[0] in 'smB' and n[1:].isdigit() or n[:2]=='o6' and len(n)==3],c_baseg=['gev']+['gy'+i for i in Y],c_mg=['mtalk']+[f'p{i:02d}' for i in range(10)],c_mgb=[f'g{i}' for i in range(20,26)]+[f'r{i}' for i in range(4)],c_basem=['mev']+['my'+i for i in Y],c_sla=[n for n in B['f'] if n[0] in 'kl' and n[1:].isdigit()],c_slb=[n for n in B['f'] if n[0]=='q'],c_fin=[f'{k}{i}' for k in('wn','kn') for i in range(7)])
    if 'mg' in sys.argv:G={k:v for k,v in G.items() if k in('c_mg','c_mgb','c_basem')}      # マシンガンだけまとめ直す
    if 'fr' in sys.argv:G={k:v for k,v in G.items() if k=='c_fr'}      # 正面の突っこみだけ
    if 'as' in sys.argv:G={k:v for k,v in G.items() if k in('c_as1','c_as2','c_as3','c_as4','c_as5','c_fr')}      # 必殺技だけ
    if 'new' in sys.argv:G={k:v for k,v in G.items() if k in('c_mg','c_mgb','c_as1','c_as2','c_gunb','c_sla','c_slb')}      # 剣・マシンガン・ライフルの動き
    for k in[k for k in M['at'] if k[:3] in('c_u','c_v','c_t') and k[3:].isdigit()]:del M['at'][k]      # 前のマシンガンのコマ
    for g,L in G.items():atlas(g,[('c_'+n,air(rd(f'{S}/c_{n}.png')) if n in('h10','h11','h12','h13') else rd(f'{S}/c_{n}.png'),PADW) for n in L],WW=3000 if g in('c_as3','c_as4','c_as5','c_mg','c_mgb','c_as1','c_as2','c_gunb','c_sla','c_slb','c_sword','c_cross','c_fin','c_draw') else 2400)
    M['pt'].update({'c_'+n:f['pt'] for n,f in B['f'].items()})
if 'zekt' in sys.argv:       # 新しいゼクト（zekt3/map/zbattle.py → zbshot.py）。z＝盗賊の色、b＝味方の色
    S='/home/claude/z/zm/ztf';B=json.load(open('/home/claude/z/zm/zt.json'))
    for k in[k for k in M['at'] if k[:2] in('z_','b_') and k[2:4]!='gd']:del M['at'][k];M['pt'].pop(k,None)
    G=dict(base=['idle','ev']+['y'+i for i in Y],gun=['talkg','aim','rec','front'],axe=['dash']+[f'x{i}' for i in range(4)]+[f'w{i}' for i in range(5)]+[f'f{i}' for i in range(8)],basea=['aidle','aev']+['ay'+i for i in Y])
    for c,t in(('z',.98),('b',0)):
        # 味方（b）は画面で左右を裏返して出すので、銃の絵は「左向きに撮った絵（L+名前）」を先に裏返して入れておく（裏返すと左手持ちに見えるため）
        im=lambda n,g:rd(f'{S}/z_{n}.png',t) if c=='z' else rd(f"{S}/z_{n if n=='front' else 'L'+n}.png",t)[:,::-1].copy()
        for g,L in G.items():atlas(f'{c}_{g}',[(f'{c}_{n}',im(n,g),PADW) for n in L],WW=3000 if g=='axe' else 2400)
        M['pt'].update({f'{c}_'+n:f['pt'] for n,f in B['f'].items() if n[0] not in 'zLB'})
        if c=='b':
            for n in sum(G.values(),[]):M['pt']['b_'+n]={k:[round(1-v[0],4),v[1]] for k,v in B['f'][n if n=='front' else 'L'+n]['pt'].items()}
    for k in[k for k in M['at'] if k[:2]=='q_']:del M['at'][k];M['pt'].pop(k,None)
    for g,ps in(('q_b','kv'),('q_c','rs'),('q_o','jnhcw')):L=[n for n in B['f'] if n[0]=='B' and n[1] in ps and n not in('Bk00','Bk01','Bk02','Bk03','Bk13','Bs06','Bs07')];atlas(g,[('q_'+n[1:],rd(f'{S}/z_{n}.png',0),PADW) for n in L],WW=2800);M['pt'].update({'q_'+n[1:]:B['f'][n]['pt'] for n in L})      # ブルーノの必殺技
    for k in('za','zr'):
        atlas('f_'+k,[(f'F_{k}{i}',rd(f'{S}/z_{k}{i}.png',1.05),PADW) for i in range(5)],WW=2700)
        for i in range(5):M['pt'][f'F_{k}{i}']=B['f'][f'{k}{i}']['pt']
if 'ub' in sys.argv:       # 新しいハウンド・ゴルム改・ゼクト・キャノン（newbattle/ub.py → ubshot.py）
    U_='/home/claude/z/ub/';N_=lambda B,p:[n for n in B if n.rstrip('0123456789')==p]
    for w,p,gs in(('hound','h',dict(base=['idle','ev','y'],gun=['talkg','aim','rec'],wide=['front','w'],drill=['dash','f','gr'])),('golm','g',dict(base=['idle','ev','win','y'],cannon=['talkg','k','aim','rec'],wide=['front'],walk=['s'],hammer=['w','f'])),('cannon','k',dict(base=['idle','ev','y'],gun=['talkg','k','aim','rec','front'],basem=['mtalk','mev','my'],mg=['maim','mrec','mfront'],stern=['s'])),('wolf','w',dict(base=['idle','ev','win','y'],wide=['front'],gun=['talkg','aim','rec'],run=['s','w'],cleave=['f'],fang=['low','d'],fangc=['c'],fangb=['u','j','v','q'])),('eisen','i',dict(base=['idle','ev','win','y'],run=['k','s'],cleave=['f'],gun=['talkg','aim','rec','front'],draw=['r'],guard=['h','m','b','v'],march=['a'],bash=['q','e','c'],spin=['w','u','j'])),('ehre','e',dict(base=['idle','ev','win','y'],cleave=['k','s','f'],gun=['aim','rec','front','talkg'],draw=['r'],fang=['h','d','b'],fangc=['c'],fangb=['n','z'])),('schutze','n',dict(base=['idle','ev','win','y','gd'],gun=['aim','rec','front','talkg'],draw=['r'],sp=['sa','sr','z'],pist=['p','pa','pr','ps','pf'])),('acker','a',dict(base=['idle','ev','win','y'],gun=['talkg','aim','rec'],wide=['front','cp'])),('lance','l',dict(base=['idle','ev','win','y'],run=['k','s'],stab=['f'],chg=['h','g','front','p'],cut6=['z'],throw=['u','w','v'],spear=['j'],pull=['x','xl','q'],carry=['o']))):
        if os.environ.get('U1') and w not in os.environ['U1'].split(','):continue
        B=json.load(open(U_+w+'.json'))['f'];used=set()
        for k in[k for k in M['at'] if k[:2]==p+'_' and M['at'][k][0]!='x_guard']:del M['at'][k];M['pt'].pop(k,None)
        for g,ps in gs.items():L=[n for q in ps for n in N_(B,q)];used|=set(L);atlas(f'{p}_{g}',[(f'{p}_{n}',(air if w=='wolf' and n in('j1','j2','v00','v01','v02','v03','v04') else lambda q:q)(lit(rd(f'{U_}o_{w}/{p}_{n}.png')) if w=='eisen' else rd(f'{U_}o_{w}/{p}_{n}.png')),PADW) for n in L],WW=2800)
        M['pt'].update({f'{p}_'+n:f['pt'] for n,f in B.items() if n[:2] not in('ha','hr')})
        for k in('ha','hr') if w=='hound' else():
            atlas('f_'+k,[(f'F_{k}{i}',rd(f'{U_}o_{w}/h_{k}{i}.png'),PADW) for i in range(5)],WW=2700)
            for i in range(5):M['pt'][f'F_{k}{i}']=B[f'{k}{i}']['pt'];used.add(f'{k}{i}')
        if w=='wolf':M['WW']=json.load(open(U_+'ww.json'))
        print(w,'入れていない',set(B)-used)
if 'guard' in sys.argv:      # 防御の絵（味方4機種ぶんを1枚に。ニーナは n_base の中）
    U_='/home/claude/z/gd/';L=[];[M['at'].pop(k) for k in[k for k in M['at'] if M['at'][k][0]=='x_guard']]
    for w,p,q in(('cal','c','c'),('zekt','b','z'),('cannon','k','k'),('lance','l','l')):
        B=json.load(open(U_+w+'.json'))['f'];l='L' if w=='zekt' else ''
        for i in range(3):
            a=rd(f'{U_}{w}/{q}_{l}gd{i}.png');L.append((f'{p}_gd{i}',a[:,::-1].copy() if l else a,PADW));t=B[f'{l}gd{i}']['pt'];M['pt'][f'{p}_gd{i}']={k:[round(1-v[0],4),v[1]] for k,v in t.items()} if l else t
    atlas('x_guard',L,WW=2400)
if 'truck' in sys.argv:       # 整備車両（truck3/bmk.py → bshot.py）
    U_='/home/claude/z/tk/';B=json.load(open(U_+'truck.json'))['f']
    for k in[k for k in M['at'] if k[:2]=='t_']:del M['at'][k];M['pt'].pop(k,None)
    G=dict(base=['talkg']+['y'+i for i in Y],ev=['ev','ev2']+[f'{k}{i}' for k in('rv','fw') for i in range(4)],drive=[f'r{i}' for i in range(8)]+[f'b{i}' for i in range(8)],gun=[f'tu{i}' for i in range(8)]+['front','frontr','aim','rec','rec2'],win=['win']+[f'win{i}' for i in range(1,7)])
    for g,L in G.items():atlas('t_'+g,[('t_'+n,rd(f'{U_}bt/t_{n}.png'),PADW) for n in L],WW=3000)
    M['pt'].update({'t_'+n:f['pt'] for n,f in B.items()})
if 'wide' in sys.argv:
    fs={}
    for p in sorted(glob.glob('/home/claude/proto/bw/*_*.png')):
        n=os.path.basename(p)[:-4];fs.setdefault(n[0],[]).append((n,p))
    for k,L in fs.items():atlas(k+'_wide',[(n,rd(p,.98*(k=='z')),PADW) for n,p in L],WW=3000)
    if 'z' in fs:atlas('b_wide',[('b'+n[1:],rd(p),PADW) for n,p in fs['z']],WW=3000)
if 'front' in sys.argv:
    for k in('za','zr','ha','hr'):atlas('f_'+k,[(f'F_{k}{i}',rd(f'/home/claude/proto/bf/{k}_{i:02d}.png',1.12*(k[0]=='z')),PADW) for i in range(5)],WW=2700)
if 'old' in sys.argv:
    by={}
    for n,v in M['at'].items():
        if v[0][0]!='c' and not v[0].endswith('_wide') and v[0][:2]!='f_':by.setdefault(v[0],{})[tuple(v[1:])]=n
    for g,R in by.items():
        A=np.asarray(Image.open(O+g+'.webp').convert('RGBA')).copy();ch=0
        for(x,y,w,h,x0,y0)in R:
            f=np.zeros((h,640,4),np.uint8);f[:,x0:x0+w]=A[y:y+h,x:x+w];b=f[...,3].astype(int).sum();f=feather(f);ch+=b-f[...,3].astype(int).sum();A[y:y+h,x:x+w]=f[:,x0:x0+w]
        Image.fromarray(A).save(O+g+'.webp','WEBP',quality=88,method=5,alpha_quality=90);print(g,ch,os.path.getsize(O+g+'.webp')//1024,'KB')
json.dump(M,open(O+'meta.json','w'),separators=(',',':'))
