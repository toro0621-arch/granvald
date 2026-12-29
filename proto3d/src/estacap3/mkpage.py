import json,re
s=open('../ew/page.html').read()
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:80]);s=s.replace(a,b)
r('アイゼンヴァハト 立体モデル','エスタ隊長機 立体モデル');r('<h1>アイゼンヴァハト<','<h1>エスタ 隊長機<')
i=s.index('<meta name="claude:search"');j=s.index('\n',i)
s=s[:i]+'<meta name="claude:search" content="機甲戦線グランヴァルドのロボット「エスタ（暁の同盟仕様・隊長機）」の3Dモデルを、指やマウスで回して見るページ。濃い灰色の装甲に昇る太陽の紋、緑の3つ目、背中のアンテナ2本とだいだい色の布が目印。銃を構える姿勢と刀を抜く姿勢への切りかえ、武器を外すボタン、目の光、元の設定画との見くらべができる。">'+s[j:]
i=s.index('<button id="aim"');j=s.index('<button id="eye"')
s=s[:i]+'<button id="aim" aria-pressed="false">構える</button><button id="draw" aria-pressed="false">抜刀</button><button data-part="gun" aria-pressed="true">銃</button><button data-part="sword" aria-pressed="true">刀</button><button data-part="shield" aria-pressed="true">盾</button>'+s[j:]
i=s.index('const VIEWS=');j=s.index("let CUR=VIEWS;")
f=lambda L:'{'+','.join("'%s':[%s,%s,%s,'%s'%s]"%(n,json.dumps(d),json.dumps(t),k,q,',%d'%solo if solo else '') for n,d,t,k,q,solo in L)+'}'
W=[('斜め',[.62,.10,1],[.05,3.85,0],20.8,'ref',0),('正面',[0,.02,1],[0,3.85,0],20.8,'ref',0),('横',[-1,.02,0],[0,3.85,0],20.8,'ref',0),('背面',[0,.02,-1],[0,3.85,0],20.8,'ref',0),('左の横',[1,.02,0],[0,3.85,0],20.8,'ref',0)]
V=W+[('顔',[.42,.03,1],[0,6.42,.1],3.1,'ref_head',0),('上半身',[-.42,.12,1],[0,5.55,.1],7.6,'ref_body',0),('背中',[-.40,.18,-1],[0,5.65,-.4],7.4,'ref_body',0),('ひじ',[-.7,.08,.8],[-1.08,4.78,.05],3.4,'ref_arm',0),('肩',[-1,.12,.45],[-.95,5.6,0],3.9,'ref_arm',0),('銃',[-1,.08,.35],[-1.2,3.35,.45],8.6,'ref_weapon',0),('腰と刀',[.62,.15,1],[.55,4.25,0],6.0,'ref_weapon',0),('鞘',[1,.12,.55],[.95,3.75,0],3.2,'ref_weapon',2),('盾',[1,.05,.35],[1.3,4.5,.1],5.2,'ref_hand',0),('盾の裏',[-.15,.10,-1],[1.2,4.45,0],5.0,'ref_hand',0),('足',[-.6,.10,1],[0,1.85,0],11.5,'ref_leg',0),('足の後ろ',[.5,.10,-1],[0,1.85,0],11.5,'ref_leg',0)]
A=[(n,[-.72,.12,1] if n=='斜め' else d,[t[0],3.85,.5],21.5,q,0) for n,d,t,k,q,_ in W]+[('右手',[-1,.05,.30],[-.88,5.02,.95],4.0,'ref_weapon',0),('左手',[-.75,-.15,1],[-.68,5.25,1.85],3.8,'ref_weapon',0),('握り・左',[1,.06,.1],[-.83,5.08,.95],2.5,'ref_weapon',1),('握り・右',[-1,.06,.1],[-.83,5.08,.95],2.5,'ref_weapon',1),('銃の右',[-1,.05,.18],[-.68,5.30,1.35],7.6,'ref_weapon',1),('銃の左',[1,.05,.18],[-.68,5.30,1.35],7.6,'ref_weapon',1),('上から',[-.25,1,.45],[-.45,5.2,.9],8.4,'ref_weapon',0)]
DW=[(n,d,[t[0],4.15,.6],22.5,q,0) for n,d,t,k,q,_ in W]+[('刀',[-1,.05,.45],[-.9,6.3,2.4],7.2,'ref_weapon',0),('右手',[-.7,.0,1],[-1.25,5.6,1.8],3.6,'ref_weapon',0),('盾',[.75,.05,1],[.65,5.0,1.1],6.4,'ref_hand',0),('空のさや',[1,.1,.45],[1.1,3.3,-.45],6.2,'ref_weapon',0)]
s=s[:i]+'const VIEWS='+f(V)+';\nconst AIM='+f(A)+';\nconst DRAW='+f(DW)+';'+s[j:]
# 目：緑の3つのレンズ
i=s.index(' // 目の光：細いすき間の');j=s.index("  $('#eye').onclick")
s=s[:i]+""" // 目の光：緑の3つのレンズ
 {const head=m.getObjectByName('head'),hp=new T.Vector3(0,6.0463,.0525),Ls=[];
  let gi;
  m.traverse(o=>{if(o.material!==glow)return;const p=o.geometry.attributes.position,n=p.count,v=new Float32Array(n*2),B=[0,1,2].map(()=>[1e9,-1e9,1e9,-1e9]);let mx=0;for(let i=0;i<n;i++)mx=Math.max(mx,Math.abs(p.getX(i)));gi=x=>x<-.42*mx?0:x>.42*mx?2:1;
   for(let i=0;i<n;i++){const b=B[gi(p.getX(i))],x=p.getX(i),y=p.getY(i);b[0]=Math.min(b[0],x);b[1]=Math.max(b[1],x);b[2]=Math.min(b[2],y);b[3]=Math.max(b[3],y)}
   for(let i=0;i<n;i++){const b=B[gi(p.getX(i))];v[i*2]=.5+((p.getX(i)-(b[0]+b[1])/2)/(b[1]-b[0]))*.96;v[i*2+1]=.5+((p.getY(i)-(b[2]+b[3])/2)/(b[3]-b[2]))*.96}o.geometry.setAttribute('uv',new T.BufferAttribute(v,2))});
  {const c=document.createElement('canvas');c.width=c.height=128;const g=c.getContext('2d'),q=g.createRadialGradient(64,64,0,64,64,64);q.addColorStop(0,'#f2ffe9');q.addColorStop(.30,'#d6ffc8');q.addColorStop(.52,'#6cf074');q.addColorStop(.72,'#23a83c');q.addColorStop(.90,'#0d5a22');q.addColorStop(1,'#062c12');g.fillStyle=q;g.fillRect(0,0,128,128);const t=new T.CanvasTexture(c);t.colorSpace=T.SRGBColorSpace;glow.map=t}glow.needsUpdate=true;
  // 目の光が、まわりの部品を照らす
  for(const[x,y,z]of[[0,6.40,.70],[-.21,6.42,.62],[.21,6.42,.62]]){const l=new T.PointLight('#4dff66',0,.42,1.5);l.position.set(x,y,z).sub(hp);head.add(l);Ls.push(l)}
  const C0=new T.Color('#12301a'),C1=new T.Color('#ffffff');
  let onE=true,k=1;window.__eye=(dt,t)=>{k+=((onE?1:0)-k)*Math.min(1,dt*7);const p=spinOK?.94+.06*Math.sin(t*2.3):1;glow.color.lerpColors(C0,C1,k);glass.emissiveIntensity=.30*k;for(const l of Ls)l.intensity=.12*k*p;};__eye(1,0);
"""+s[j:]
r("glass=new T.MeshStandardMaterial({color:'#2a1004',emissive:'#ff7a1c'","glass=new T.MeshStandardMaterial({color:'#06200c',emissive:'#1fae3a'");r("glow=new T.MeshBasicMaterial({color:'#ffae45'","glow=new T.MeshBasicMaterial({color:'#8dffa0'")
i=s.index(' // 銃を構える：関節を');j=s.index(' RD=m;')
s=s[:i]+""" // 姿勢の切りかえ：立つ・銃を構える・刀を抜く
 const PO=__POSE__,HD={rest:['hand_R2','hand_L2'],aim:['hand_R2','hand_L'],draw:['hand_R','hand_L2','gun']},N={},has={gun:1,sword:1,shield:1};let st='rest';for(const n in PO.rest)N[n]=m.getObjectByName(n);
 const own=(n,v)=>N[n].children.forEach(c=>{if(!(c.name in N)&&!c.isLight)c.traverse(q=>{if(q.isMesh)q.visible=v})});
 function vis(){for(const n of['hand_R','hand_L','hand_R2','hand_L2'])own(n,!HD[st].includes(n));own('gun',!!has.gun&&st!=='draw');own('sword',!!has.sword);own('saya',!!has.sword);own('shield',!!has.shield)}
 window.__solo=s=>{const k=new Set(['gun','hand_R','hand_L2']);for(const n in N)N[n].children.forEach(c=>{if(!(c.name in N)&&!c.isLight)c.traverse(q=>q.layers.set((s===2?['fore_L','hand_L','shield'].includes(n):s&&!k.has(n))?5:0))})};
 const pb=n=>document.querySelector('[data-part='+n+']');
 function put(n){st=n;const q=PO[st];for(const n in q){const a=q[n];N[n].position.set(a[0],a[1],a[2]);N[n].quaternion.set(a[3],a[4],a[5],a[6])}$('#aim').setAttribute('aria-pressed',st==='aim');$('#draw').setAttribute('aria-pressed',st==='draw');vis()}put('rest');
 function go2(n){n=st===n?'rest':n;const w=n==='aim'?'gun':n==='draw'?'sword':0;if(w){has[w]=1;pb(w).setAttribute('aria-pressed',true)}put(n);__solo(false);CUR={rest:VIEWS,aim:AIM,draw:DRAW}[n];tabs();size();view('斜め')}
 $('#aim').onclick=()=>go2('aim');$('#draw').onclick=()=>go2('draw');
 for(const b of document.querySelectorAll('[data-part]'))b.onclick=()=>{const n=b.dataset.part;has[n]=has[n]?0:1;b.setAttribute('aria-pressed',!!has[n]);if(!has[n]&&(st==='aim'&&n==='gun'||st==='draw'&&n==='sword'))return go2(st);if(st==='draw'&&n==='gun'&&has.gun)return go2('draw');vis()};
"""+s[j:]
s=s.replace('__POSE__',json.dumps(json.load(open('outf/pose.json')),separators=(',',':')))
r('@media(max-width:1000px){#views{flex-wrap:wrap;justify-content:center}}','@media(max-width:1000px){.row{flex-wrap:wrap;justify-content:center;align-content:end}}')
r('<button id="eye" aria-pressed="true">目の光<','<button id="eye" aria-pressed="true" aria-label="目の光">目<')
r('@media(max-width:440px){button{padding:0 6.5px;','@media(max-width:440px){#ui{padding-left:6px;padding-right:6px}button{padding:0 6px;')
r('__solo(!!CUR[n][4])','__solo(CUR[n][4]||0)')
open('page.html','w').write(s)
