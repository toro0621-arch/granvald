import re,json
s=open('../ln/page.html').read()
s=s.replace('ゼクト・ランス 立体モデル','アイゼンヴァハト 立体モデル').replace('<h1>ゼクト・ランス<','<h1>アイゼンヴァハト<')
i=s.index('<meta name="claude:search"');j=s.index('\n',i)
s=s[:i]+'<meta name="claude:search" content="機甲戦線グランヴァルドのロボット「アイゼンヴァハト」（騎士団長ディートリヒの機体）の3Dモデルを、指やマウスで回して見るページ。鉄の甲冑に真ちゅうのふちどりの騎士型で、斧槍・丸盾・背中の長銃を持つ。銃を両手で構える姿勢への切りかえ、武器を外すボタン、目の光、元の設定画との見くらべができる。">'+s[j:]
s=s.replace('<button data-part="sword" aria-pressed="true">槍</button><button data-part="shield" aria-pressed="true">盾</button>','<button id="aim" aria-pressed="false">構える</button><button data-part="sword" aria-pressed="true">斧槍</button><button data-part="shield" aria-pressed="true">盾</button><button data-part="gun" aria-pressed="true">銃</button>')
i=s.index('const VIEWS=');j=s.index('\n',i)
s=s[:i]+"""const VIEWS={'斜め':[[.62,.10,1],[.05,3.62,.1],19.41,'ref'],'正面':[[0,.02,1],[.0,3.62,0],19.41,'ref'],'横':[[-1,.02,0],[0,3.62,.3],19.41,'ref'],'背面':[[0,.02,-1],[.0,3.62,0],19.41,'ref'],'顔':[[.42,.03,1],[0,6.05,.1],3.6,'ref_head2'],'上半身':[[-.42,.10,1],[0,5.03,.1],8.6,'ref_body'],'背中':[[-.35,.2,-1],[-.05,4.93,-.5],8.4,'ref_body'],'肩':[[-1,.15,.55],[-1.0,5.18,.1],4.6,'ref_parts'],'手':[[-.35,.05,1],[-1.55,4.28,1.1],3.0,'ref_hand'],'斧':[[-1,.10,.75],[-1.6,6.23,1.1],6.4,'ref_parts'],'盾':[[1,.08,.62],[1.6,3.73,.4],7.2,'ref_shield'],'盾の裏':[[-.22,.10,-1],[1.55,3.63,.3],5.4,'ref_shield'],'銃':[[-.12,.08,-1],[-.05,4.83,-1.0],11.5,'ref_gun'],'足もと':[[-.6,.25,1],[0,1.2,0],8.4,'ref_leg']};
const AIM={'斜め':[[.72,.12,1],[-.2,3.62,.9],21.63,'ref'],'正面':[[0,.02,1],[-.2,3.62,0],20.04,'ref'],'横':[[-1,.02,0],[0,3.62,1.0],21.63,'ref'],'背面':[[0,.02,-1],[-.2,3.62,0],20.04,'ref'],'握り・左':[[1,.06,.10],[-1.15,4.35,.57],3.0,'ref_gun',1],'握り・右':[[-1,.10,.12],[-1.15,4.35,.57],3.0,'ref_gun',1],'握り・下':[[.35,-1,.30],[-1.15,4.37,.57],3.0,'ref_gun',1],'左手':[[-.85,.05,.75],[-1.12,4.43,1.58],3.0,'ref_gun',1],'銃と手':[[-1,.10,.45],[-1.12,4.43,1.1],14.0,'ref_gun',1],'右手側':[[-1,.25,.85],[-1.0,4.63,1.1],7.6,'ref_gun'],'左手側':[[1,.20,.9],[-.4,4.73,1.2],7.6,'ref_gun'],'上から':[[-.25,1,.55],[-.7,4.73,1.4],8.6,'ref_gun']};let CUR=VIEWS;"""+s[j:]
s=s.replace("const[d,t,k]=VIEWS[n]","const[d,t,k]=CUR[n]").replace("q=VIEWS[n][3]+'.jpg'","q=CUR[n][3]+'.jpg'")
i=s.index("$('#views').innerHTML=");j=s.index('\n',i);s=s[:i]+"function tabs(){$('#views').innerHTML=Object.keys(CUR).map(n=>`<button aria-pressed=\"false\">${n}</button>`).join('')}tabs();"+s[j:]
s=s.replace("glass=new T.MeshStandardMaterial({color:'#1c0403',emissive:'#8a1206'","glass=new T.MeshStandardMaterial({color:'#2a1004',emissive:'#ff7a1c'").replace("color:'#ffc9b8'","color:'#ffae45'")
i=s.index(" // 目の光：今のゼクトと同じ色");j=s.index("  $('#eye').onclick")
s=s[:i]+""" // 目の光：細いすき間の、オレンジの光
 {const head=m.getObjectByName('head');const hp=new T.Vector3(...HP);
  const c=document.createElement('canvas');c.width=256;c.height=64;const g=c.getContext('2d');g.scale(4,1);const q=g.createRadialGradient(32,32,0,32,32,32);q.addColorStop(0,'rgba(255,170,70,.55)');q.addColorStop(.35,'rgba(255,120,30,.28)');q.addColorStop(1,'rgba(255,80,0,0)');g.fillStyle=q;g.fillRect(0,0,64,64);const t=new T.CanvasTexture(c);t.colorSpace=T.SRGBColorSpace;
  const hm=new T.MeshBasicMaterial({map:t,blending:T.AdditiveBlending,transparent:true,depthWrite:false,toneMapped:false,fog:false,side:T.DoubleSide}),Ls=[];
  // 2つの丸い目：まん中が明るい黄色、ふちへ向かって濃いオレンジ
  m.traverse(o=>{if(o.material!==glow)return;const p=o.geometry.attributes.position,n=p.count,v=new Float32Array(n*2),B=[[1e9,-1e9,1e9,-1e9],[1e9,-1e9,1e9,-1e9]];
   for(let i=0;i<n;i++){const b=B[p.getX(i)>0?1:0],x=p.getX(i),y=p.getY(i);b[0]=Math.min(b[0],x);b[1]=Math.max(b[1],x);b[2]=Math.min(b[2],y);b[3]=Math.max(b[3],y)}
   for(let i=0;i<n;i++){const b=B[p.getX(i)>0?1:0];v[i*2]=.5+((p.getX(i)-(b[0]+b[1])/2)/(b[1]-b[0]))*.96;v[i*2+1]=.5+((p.getY(i)-(b[2]+b[3])/2)/(b[3]-b[2]))*.96}o.geometry.setAttribute('uv',new T.BufferAttribute(v,2))});
  {const c=document.createElement('canvas');c.width=c.height=128;const g=c.getContext('2d'),q=g.createRadialGradient(64,64,0,64,64,64);q.addColorStop(0,'#fffbe6');q.addColorStop(.30,'#ffe08a');q.addColorStop(.55,'#ff9a2a');q.addColorStop(.78,'#e2560a');q.addColorStop(1,'#8e2a04');g.fillStyle=q;g.fillRect(0,0,128,128);const t=new T.CanvasTexture(c);t.colorSpace=T.SRGBColorSpace;glow.map=t}glow.needsUpdate=true;
  // 目の光が、まわりの部品を照らす
  for(const k of[-1,1]){const l=new T.PointLight('#ff7a22',0,.185,1.4);l.position.set(k*.1325,5.998,.515).sub(hp);head.add(l);Ls.push(l)}
  const C0=new T.Color('#2a1206'),C1=new T.Color('#ffffff');
  let onE=true,k=1;window.__eye=(dt,t)=>{k+=((onE?1:0)-k)*Math.min(1,dt*7);const p=spinOK?.94+.06*Math.sin(t*2.3):1;glow.color.lerpColors(C0,C1,k);glass.emissiveIntensity=.20*k;for(const l of Ls)l.intensity=.07*k*p;};__eye(1,0);
"""+s[j:]
s=s.replace(" for(const b of document.querySelectorAll('[data-part]'))b.onclick=()=>{const n=b.dataset.part,o=m.getObjectByName(n),v=!o.visible;o.visible=v;b.setAttribute('aria-pressed',v)};",""" // 銃を構える：関節をまとめて動かす
 const PO=__POSE__,N={},has={sword:1,shield:1,gun:1};let aimed=false;for(const n in PO.rest)N[n]=m.getObjectByName(n);
 function vis(){for(const n of['hand_R2','hand_L2'])N[n].visible=aimed;for(const n of['hand_R','hand_L'])N[n].children.forEach(c=>{if(c.isMesh)c.visible=!aimed});N.shgrip.visible=!aimed&&has.shield;for(const n in has)N[n].visible=!!has[n];if(aimed)N.gun.visible=true}
 window.__solo=s=>{const k=new Set(['gun','hand_R2','hand_L2']);for(const n in N)N[n].children.forEach(c=>{if(!(c.name in N)&&!c.isLight)c.traverse(q=>{if(!(q.name in N))q.layers.set(s&&!k.has(n)?5:0)})})};
 function put(){const q=PO[aimed?'aim':'rest'];for(const n in q){const a=q[n];N[n].position.set(a[0],a[1],a[2]);N[n].quaternion.set(a[3],a[4],a[5],a[6])}vis()}put();
 $('#aim').onclick=e=>{aimed=!aimed;e.currentTarget.setAttribute('aria-pressed',aimed);if(aimed&&!has.gun){has.gun=1;document.querySelector('[data-part=gun]').setAttribute('aria-pressed',true)}put();__solo(false);CUR=aimed?AIM:VIEWS;tabs();size();view('斜め')};
 for(const b of document.querySelectorAll('[data-part]'))b.onclick=()=>{const n=b.dataset.part;if(aimed&&n==='gun')return $('#aim').click(),has.gun=0,b.setAttribute('aria-pressed',false),vis();has[n]=has[n]?0:1;b.setAttribute('aria-pressed',!!has[n]);vis()};""")
assert '__POSE__' in s
p=json.load(open('outf/pose.json'));piv=json.load(open('outf/hp.json'))
s=s.replace('__POSE__',json.dumps(p,separators=(',',':'))).replace('...HP',','.join(map(str,piv)))
a='const[d,t,k]=CUR[n]';assert s.count(a)==1;s=s.replace(a,'window.__solo&&__solo(!!CUR[n][4]);'+a)
open('page.html','w').write(s)
