s=open('page_base.html').read()
s=s.replace('グラウヴォルフ 立体モデル','ゼクト・ランス 立体モデル').replace('<h1>グラウヴォルフ<','<h1>ゼクト・ランス<')
i=s.index('<meta name="claude:search"');j=s.index('\n',i)
s=s[:i]+'<meta name="claude:search" content="機甲戦線グランヴァルドのロボット「ゼクト・ランス」の3Dモデルを、指やマウスで回して見るページ。紺の装甲の量産機で、らせんの溝がある長い槍と八角の盾を持つ。槍や盾を外すボタン、目の光、向きのボタン、元の設定画との見くらべができる。">'+s[j:]
s=s.replace('<button id="gat" aria-pressed="false">銃身を回す</button><button data-part="sword" aria-pressed="true">大剣</button><button data-part="cl_F" aria-pressed="true">布</button>','<button data-part="sword" aria-pressed="true">槍</button><button data-part="shield" aria-pressed="true">盾</button>')
i=s.index('const VIEWS=');j=s.index('\n',i)
s=s[:i]+"""const VIEWS={'斜め':[[.62,.10,1],[.05,3.1,0],16.6,'ref'],'正面':[[0,.02,1],[.1,3.1,0],16.6,'ref'],'横':[[-1,.02,0],[0,3.1,.3],16.6,'ref'],'背面':[[0,.02,-1],[.1,3.1,0],16.6,'ref'],'顔':[[.38,.03,1],[0,5.37,.07],3.5,'ref'],'上半身':[[-.42,.10,1],[0,4.6,.1],8.4,'ref_body'],'背中':[[-.35,.2,-1],[.1,4.6,-.4],8.0,'ref_body'],'槍':[[-1,.06,.35],[-1.25,2.35,1.0],10.6,'ref_lance'],'槍の先':[[-.55,.12,1],[-1.38,1.75,1.45],5.2,'ref_lance'],'手':[[-1,.05,.45],[-1.2,3.0,.05],2.9,'ref_hand'],'盾':[[1,.04,.62],[1.55,3.3,.1],7.6,'ref_shield'],'盾の裏':[[-.62,.10,-1],[1.35,3.3,0],6.6,'ref_shield'],'腕':[[-1,.05,.25],[-1.2,4.2,0],6.4,'ref_arm'],'足もと':[[-.6,.25,1],[0,1.2,0],8.4,'ref_leg']};"""+s[j:]
i=s.index('// ガトリングの銃身');j=s.index('let got=0')
s=s[:i]+'let RD=null;\n'+s[j:]
s=s.replace("glass=new T.MeshStandardMaterial({color:'#5a0a06',emissive:'#ff2a14',emissiveIntensity:1.5,roughness:.3,metalness:0,fog:false}),glow=new T.MeshBasicMaterial({color:'#ff2614',toneMapped:false,fog:false})","glass=new T.MeshStandardMaterial({color:'#1c0403',emissive:'#8a1206',emissiveIntensity:.10,roughness:.62,metalness:0,fog:false,side:T.DoubleSide}),glow=new T.MeshBasicMaterial({color:'#ffc9b8',toneMapped:false,fog:false})")
s=s.replace('@media(max-width:560px){#views','@media(max-width:1000px){#views')
i=s.index(" // 目の光：芯は");j=s.index("  $('#eye').onclick")
s=s[:i]+""" // 目の光：今のゼクトと同じ色。窓とほおも赤く照らす
 {const head=m.getObjectByName('head'),hp=new T.Vector3();m.updateMatrixWorld(true);head.getWorldPosition(hp);
  const c=document.createElement('canvas');c.width=c.height=128;const g=c.getContext('2d'),q=g.createRadialGradient(64,64,0,64,64,64);q.addColorStop(0,'rgba(255,120,60,.55)');q.addColorStop(.22,'rgba(255,80,25,.45)');q.addColorStop(.55,'rgba(220,40,10,.16)');q.addColorStop(1,'rgba(200,20,0,0)');g.fillStyle=q;g.fillRect(0,0,128,128);const t=new T.CanvasTexture(c);t.colorSpace=T.SRGBColorSpace;
  const hm=new T.MeshBasicMaterial({map:t,blending:T.AdditiveBlending,transparent:true,depthWrite:false,toneMapped:false,fog:false}),Ls=[];
  for(const k of[-1,1]){const e=new T.Mesh(new T.PlaneGeometry(.26,.23),hm);e.position.set(k*.107,5.384,.475).sub(hp);e.rotation.y=k*.38;head.add(e);const l=new T.PointLight('#ff4a1c',0,.75,1.6);l.position.set(k*.107,5.355,.535).sub(hp);head.add(l);Ls.push(l)}
  const C0=new T.Color('#2a0a06'),C1=new T.Color('#ffc9b8');
  let onE=true,k=1;window.__eye=(dt,t)=>{k+=((onE?1:0)-k)*Math.min(1,dt*7);const p=spinOK?.94+.06*Math.sin(t*2.3):1;glow.color.lerpColors(C0,C1,k);hm.opacity=k*p;glass.emissiveIntensity=.10*k;for(const l of Ls)l.intensity=.16*k*p};__eye(1,0);
"""+s[j:]
s=s.replace("if(n==='cl_F')m.getObjectByName('cl_B').visible=v;","")
i=s.index(" GT=m.getObjectByName('gat')");j=s.index('\n',i);s=s[:i]+" RD=m;"+s[j:]
s=s.replace("if(GT){gun(dt);__eye","if(RD){__eye").replace("window.__gat=()=>GT.quaternion.toArray();","")
assert 'gat' not in s.replace('navigat','') or print([s[m-30:m+30] for m in range(len(s)) if s[m:m+3]=='gat'])
open('page.html','w').write(s)
