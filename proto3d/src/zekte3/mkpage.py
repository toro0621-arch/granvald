s=open('page_base.html').read()
s=s.replace('グラウヴォルフ 立体モデル','ゼクト・エーレ 立体モデル').replace('<h1>グラウヴォルフ<','<h1>ゼクト・エーレ<')
i=s.index('<meta name="claude:search"');j=s.index('\n',i)
s=s[:i]+'<meta name="claude:search" content="機甲戦線グランヴァルドのロボット「ゼクト・エーレ」の3Dモデルを、指やマウスで回して見るページ。赤い装甲に真ちゅうのふちどりの騎士型で、剣・城の紋章の盾・背中のライフルを持つ。剣や盾やライフルを外すボタン、目の光、向きのボタン、元の設定画との見くらべができる。">'+s[j:]
s=s.replace('<button id="gat" aria-pressed="false">銃身を回す</button><button data-part="sword" aria-pressed="true">大剣</button><button data-part="cl_F" aria-pressed="true">布</button>','<button data-part="sword" aria-pressed="true">剣</button><button data-part="shield" aria-pressed="true">盾</button><button data-part="rifle" aria-pressed="true">ライフル</button><button data-part="cl_L" aria-pressed="true">布</button>')
i=s.index('const VIEWS=');j=s.index('\n',i)
s=s[:i]+"""const VIEWS={'斜め':[[.62,.10,1],[.05,3.2,0],17.6,'ref'],'正面':[[0,.02,1],[.1,3.2,0],17.6,'ref'],'横':[[-1,.02,0],[0,3.2,-.1],17.6,'ref'],'背面':[[0,.02,-1],[.1,3.2,0],17.6,'ref'],'顔':[[.38,.03,1],[0,5.30,.1],3.3,'ref_body'],'上半身':[[-.42,.10,1],[0,4.6,.1],8.8,'ref_body'],'背中':[[-.35,.2,-1],[-.25,4.55,-.4],8.6,'ref_body'],'ライフル':[[-.22,.08,-1],[-.85,4.75,-.6],10.5,'ref_rifle'],'つなぎ目':[[-.42,.20,-1],[-.72,4.34,-.6],3.9,'ref_mount'],'剣':[[-1,.10,.55],[-1.2,2.4,.9],7.6,'ref_weapon'],'盾':[[1,.04,.40],[1.6,3.3,.1],9.2,'ref_weapon'],'盾の裏':[[-.75,.12,-1],[1.45,3.2,0],6.4,'ref_weapon'],'足もと':[[-.6,.25,1],[0,1.0,0],8,'ref_leg']};"""+s[j:]
i=s.index('// ガトリングの銃身');j=s.index('let got=0')
s=s[:i]+'let RD=null;\n'+s[j:]
s=s.replace("glass=new T.MeshStandardMaterial({color:'#5a0a06',emissive:'#ff2a14',emissiveIntensity:1.5,roughness:.3,metalness:0,fog:false}),glow=new T.MeshBasicMaterial({color:'#ff2614',toneMapped:false,fog:false})","glass=new T.MeshStandardMaterial({color:'#1c0403',emissive:'#8a1206',emissiveIntensity:.10,roughness:.62,metalness:0,fog:false,side:T.DoubleSide}),glow=new T.MeshBasicMaterial({color:'#ffc9b8',toneMapped:false,fog:false})")
s=s.replace('@media(max-width:560px){#views','@media(max-width:1000px){#views')
i=s.index(" // 目の光：芯は");j=s.index("  $('#eye').onclick")
s=s[:i]+""" // 目の光：今のゼクトと同じ色。窓とほおも赤く照らす
 {const head=m.getObjectByName('head'),hp=new T.Vector3();m.updateMatrixWorld(true);head.getWorldPosition(hp);
  const c=document.createElement('canvas');c.width=c.height=128;const g=c.getContext('2d'),q=g.createRadialGradient(64,64,0,64,64,64);q.addColorStop(0,'rgba(255,120,60,.55)');q.addColorStop(.22,'rgba(255,80,25,.45)');q.addColorStop(.55,'rgba(220,40,10,.16)');q.addColorStop(1,'rgba(200,20,0,0)');g.fillStyle=q;g.fillRect(0,0,128,128);const t=new T.CanvasTexture(c);t.colorSpace=T.SRGBColorSpace;
  const hm=new T.MeshBasicMaterial({map:t,blending:T.AdditiveBlending,transparent:true,depthWrite:false,toneMapped:false,fog:false}),Ls=[];
  for(const k of[-1,1]){const e=new T.Mesh(new T.PlaneGeometry(.30,.26),hm);e.position.set(k*.133,5.289,.440).sub(hp);e.rotation.y=k*.38;head.add(e);const l=new T.PointLight('#ff4a1c',0,.75,1.6);l.position.set(k*.128,5.262,.50).sub(hp);head.add(l);Ls.push(l)}
  const C0=new T.Color('#2a0a06'),C1=new T.Color('#ffc9b8');
  let onE=true,k=1;window.__eye=(dt,t)=>{k+=((onE?1:0)-k)*Math.min(1,dt*7);const p=spinOK?.94+.06*Math.sin(t*2.3):1;glow.color.lerpColors(C0,C1,k);hm.opacity=k*p;glass.emissiveIntensity=.10*k;for(const l of Ls)l.intensity=.16*k*p};__eye(1,0);
"""+s[j:]
s=s.replace("if(n==='cl_F')m.getObjectByName('cl_B').visible=v;","if(n==='cl_L')m.getObjectByName('cl_R').visible=v;")
i=s.index(" GT=m.getObjectByName('gat')");j=s.index('\n',i);s=s[:i]+" RD=m;"+s[j:]
s=s.replace("if(GT){gun(dt);__eye","if(RD){__eye").replace("window.__gat=()=>GT.quaternion.toArray();","")
assert 'gat' not in s.replace('navigat','') or print([s[m-30:m+30] for m in range(len(s)) if s[m:m+3]=='gat'])
open('page.html','w').write(s)
