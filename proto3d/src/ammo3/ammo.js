// ライフルの弾のモデル（ユーザーの資料の寸法）。単位：薬莢の太さの半分＝1。先端が -x
import * as T from 'three';
const S=108.5,CX=890,P=a=>a.map(([x,r])=>[(x-CX)/S,r/S]);
export const BUL=P([[160,0],[160.6,5],[163,8.5],[168,11.5],[180,16.5],[210,26.5],[240,35],[270,42.6],[300,49.4],[330,55],[360,60],[390,64.3],[420,68],[450,70.8],[480,72.7],[510,73.9],[540,74.5],[590,74.6],[634,74.6],[636,72.2],[646,72.2],[648,74.6],[700,74.6],[758,74.6],[762,73.6],[800,66],[832,59.5],[836,57],[838,52],[838,0]]);
const CASE_OUT=[[606,75.4],[606,79],[607.5,80.6],[622,80.6],[623.5,79],[626,79],[627.5,81.4],[629,82.2],[690,82.2],[748,82.3],[754,83.6],[832,106.6],[840,108.4],[848,108.6],[1200,109],[1538,109.6],[1545,109],[1549,106],[1556,98.4],[1559,97.2],[1570,97.2],[1572,98],[1575,107],[1577,109],[1580,109.8],[1597,109.8],[1601,108.6],[1604,105.5],[1606,101]];
const BASE=[[1606,60],[1605.2,57],[1602,53.6],[1597,52],[1588,51.5]];
const rnd=s=>()=>((s=Math.imul(s^s>>>15,2246822519)+0x9e3779b9|0)>>>0)/4294967296;
// 細かい擦れと、つや消しのむら
function wear(seed,n=1024){const mk=()=>{const c=document.createElement('canvas');c.width=n;c.height=n;return c;},r=rnd(seed),b=mk(),g=b.getContext('2d');g.fillStyle='#808080';g.fillRect(0,0,n,n);
 for(let i=0;i<5200;i++){const x=r()*n,y=r()*n,l=3+r()**3*46,a=(r()-.5)*1.1+(r()<.5?0:1.57);g.strokeStyle=r()<.55?`rgba(40,40,40,${.05+.20*r()})`:`rgba(225,225,225,${.05+.16*r()})`;g.lineWidth=.6+r()*1.3;g.beginPath();g.moveTo(x,y);g.quadraticCurveTo(x+Math.cos(a)*l*.5+(r()-.5)*8,y+Math.sin(a)*l*.5+(r()-.5)*8,x+Math.cos(a)*l,y+Math.sin(a)*l);g.stroke();}
 for(let i=0;i<9000;i++){g.fillStyle=`rgba(${r()<.5?'30,30,30':'220,220,220'},${.05+.12*r()})`;const q=1+r()*2.6;g.fillRect(r()*n,r()*n,q,q);}
 const t=new T.CanvasTexture(b);t.wrapS=t.wrapT=T.RepeatWrapping;t.anisotropy=8;return t;}
// ロボの絵と同じ「塗り」の質感：つやを消し、明暗を3段くらいに分け、筆のむら・すれを付ける。黒い線は撮ったあとに引く（paint.py）
const hx=h=>new T.Vector3(...[1,3,5].map(i=>parseInt(h.slice(i,i+2),16)/255));
const VS=`varying vec3 n,o,w;varying float z;void main(){o=position;n=normalize(mat3(modelMatrix)*normal);vec4 p=modelMatrix*vec4(position,1.);w=p.xyz;p=viewMatrix*p;z=-p.z;gl_Position=projectionMatrix*p;}`;
const FS=`uniform vec3 c,sh,fg;uniform float ax,gl,f0,f1,flat_,pass,soot;varying vec3 n,o,w;varying float z;
float h(vec3 p){p=fract(p*.3183099+.1);p*=17.;return fract(p.x*p.y*p.z*(p.x+p.y+p.z));}
float N(vec3 x){vec3 i=floor(x),f=fract(x);f=f*f*(3.-2.*f);return mix(mix(mix(h(i),h(i+vec3(1,0,0)),f.x),mix(h(i+vec3(0,1,0)),h(i+vec3(1,1,0)),f.x),f.y),mix(mix(h(i+vec3(0,0,1)),h(i+vec3(1,0,1)),f.x),mix(h(i+vec3(0,1,1)),h(i+vec3(1,1,1)),f.x),f.y),f.z);}
void main(){vec3 m=normalize(n);if(!gl_FrontFacing)m=-m;if(pass>.5){gl_FragColor=pass<1.5?vec4(m*.5+.5,1.):vec4(floor(z*.02*255.)/255.,fract(z*.02*255.),0.,1.);return;}
 vec3 q=o*vec3(ax,1.,1.);float b=N(q*1.3)*.6+N(q*3.1+4.)*.4,s=N(o*vec3(.9,9.,9.)),t=N(o*vec3(3.,22.,22.)+7.);
 float d=dot(m,normalize(vec3(-.30,.86,.46)))*.5+.5+(b-.5)*.055+(s-.5)*.045;
 vec3 lo=c*sh,mi=c*.74,hi=c*1.10;vec3 k=mix(lo,mi,smoothstep(.40,.66,d));k=mix(k,hi,smoothstep(.72,.93,d));
 k=mix(k,mix(c,vec3(1.,.96,.84),.62),gl*smoothstep(.925,.965,d+(t-.5)*.05)*.75);k+=c*.13*smoothstep(-.55,-.98,m.y);
 k*=.93+.14*b;k=mix(k,k*1.28+.02,smoothstep(.86,.90,N(o*vec3(5.,30.,30.)+3.))*.30);k=mix(k,k*.72,smoothstep(.45,.95,N(q*1.7+11.))*.30);k=mix(k,k*.55,smoothstep(.90,.93,N(o*vec3(6.,17.,17.)+21.))*.5);
 k=mix(k,vec3(.10,.085,.075),soot*smoothstep(-1.1,-2.75,o.x+(b-.5)*1.4));k=mix(k,c,flat_);if(f1>0.)k=mix(k,fg,smoothstep(f0,f1,z));gl_FragColor=vec4(k,1.);}`;
export const paint=(c,o={})=>new T.ShaderMaterial({vertexShader:VS,fragmentShader:FS,side:o.side||T.FrontSide,uniforms:{c:{value:hx(c)},sh:{value:hx(o.sh||'#4a4452')},fg:{value:hx('#10110d')},ax:{value:o.ax||.45},gl:{value:o.gl??.8},f0:{value:o.f0||0},f1:{value:o.f1||0},flat_:{value:0},pass:{value:0},soot:{value:o.soot||0}}});
export function mats(){const f={f0:25,f1:62};return{cu:paint('#a05f42',{gl:.95}),br:paint('#b48a44',{gl:.8}),brs:paint('#b48a44',{gl:.8,soot:.8}),brd:paint('#a67c3a',{gl:.3}),ni:paint('#a9a79c',{gl:.6}),in:paint('#2c2418',{gl:0,side:T.BackSide}),st:paint('#6b6e6a',{gl:.45,...f}),sd:paint('#33362f',{gl:.10,...f}),dk:paint('#1c1d18',{gl:0,side:T.DoubleSide,...f})};}
// 回転体。lines＝角を立てたい点の角度（度）
function lathe(pr,seg=160,mod){const pos=[],nor=[],uv=[],ix=[],n=pr.length;let ln=0;const add=(a,b)=>{const N=mod?Math.max(1,Math.ceil(Math.abs(b[0]-a[0])/.05)):1;for(let k=0;k<N;k++){const p=[0,1].map(q=>a[q]+(b[q]-a[q])*k/N),q=[0,1].map(q=>a[q]+(b[q]-a[q])*(k+1)/N),base=pos.length/3;
   for(const v of[p,q]){ln=v[0];for(let i=0;i<=seg;i++){const t=i/seg*Math.PI*2,r=v[1]*(mod?mod(v[0],t):1);pos.push(v[0],r*Math.cos(t),r*Math.sin(t));uv.push(i/seg,v[0]*.25+v[1]*.25);}}
   for(let i=0;i<seg;i++){const A=base+i,B=A+seg+1;ix.push(A,A+1,B,B,A+1,B+1);}}};
 for(let i=0;i<n-1;i++)add(pr[i],pr[i+1]);const g=new T.BufferGeometry();g.setAttribute('position',new T.Float32BufferAttribute(pos,3));g.setAttribute('uv',new T.Float32BufferAttribute(uv,2));g.setIndex(ix);g.computeVertexNormals();
 // となりの面と角度が小さいところだけ、法線をならす
 const N=g.attributes.normal,p=g.attributes.position,m=new Map(),key=i=>`${Math.round(p.getX(i)*4e3)},${Math.round(p.getY(i)*4e3)},${Math.round(p.getZ(i)*4e3)}`;for(let i=0;i<p.count;i++){const k=key(i);(m.get(k)||m.set(k,[]).get(k)).push(i);}
 const o=new Float32Array(N.count*3),v=new T.Vector3(),w=new T.Vector3(),s=new T.Vector3();for(const L of m.values())for(const i of L){v.fromBufferAttribute(N,i);s.set(0,0,0);for(const j of L){w.fromBufferAttribute(N,j);if(w.dot(v)>.80)s.add(w);}s.normalize();o.set([s.x,s.y,s.z],i*3);}
 g.setAttribute('normal',new T.BufferAttribute(o,3));return g;}
const ss=(a,b,x)=>{x=Math.max(0,Math.min(1,(x-a)/(b-a)));return x*x*(3-2*x);};
// 弾頭。fired＝銃身の溝のあと（6本のななめの筋）が付く
export function bullet(M,fired){const g=new T.Group(),mod=fired?(x,t)=>{const k=ss(-3.45,-3.10,x)*(1-ss(-1.32,-1.18,x)),c=(((t+x*.34)/(Math.PI*2)*6)%1+1)%1,q=ss(.0,.07,c)*(1-ss(.36,.43,c));return 1-.040*q*k;}:null;const m=new T.Mesh(lathe(BUL,fired?288:160,mod),M.cu);g.add(m);return g;}
// 薬莢。fired＝雷管のへこみと、口のすす
export function shell(M,fired){const g=new T.Group();g.add(new T.Mesh(lathe(P(CASE_OUT)),fired?M.brs:M.br));g.add(new T.Mesh(lathe(P([[1606,101],[1606,63],...BASE])),M.brd));
 const i=lathe(P([[606,75.4],[740,75.4],[760,78],[830,99],[1540,99],[1540,0]]));g.add(new T.Mesh(i,M.in));
 const pr=fired?[[1588,51.5],[1590,49.6],[1598,49.2],[1602,47.6],[1604.2,44],[1604.6,39],[1604.4,24],[1603.4,19],[1600,15.4],[1595.5,13],[1593.6,9],[1593.2,0]]:[[1588,51.5],[1590,49.6],[1598,49.2],[1602,47.6],[1604.2,44],[1604.6,39],[1604.8,0]];g.add(new T.Mesh(lathe(P(pr)),M.ni));return g;}
export function round(M){const g=new T.Group();g.add(bullet(M,false),shell(M,false));return g;}
// 薬室（銃の中）：左に銃身の入口、右から押すボルト
export function breech(M){const g=new T.Group(),X=-2.05,ring=lathe([[X-26,2.52],[X-.18,2.52],[X,2.35],[X,1.40],[X-.10,1.24],[X-.32,1.14],[X-26,1.14]],160);g.add(new T.Mesh(ring,M.st));g.add(new T.Mesh(lathe([[X-.02,1.13],[X-2.2,1.12],[X-3,.80],[X-26,.78]],120),M.dk));
 for(let i=0;i<8;i++){const a=(i+.5)/8*Math.PI*2,b=new T.Mesh(new T.BoxGeometry(.75,.50,.62),M.st);b.position.set(X+.36,2.12*Math.cos(a),2.12*Math.sin(a));b.rotation.x=a;if(Math.cos(a)>-.2||1)g.add(b);}
 const bx=(w,h,d,x,y,z,m=M.sd)=>{const b=new T.Mesh(new T.BoxGeometry(w,h,d),m);b.position.set(x,y,z);g.add(b);return b;};bx(60,30,.5,2,8,-3.5);bx(60,.6,40,2,-3.15,16);bx(60,.5,.8,2,3.4,-3.1,M.st);bx(22,.28,.5,2,1.9,-3.1,M.st);bx(22,.28,.5,2,-.9,-3.1,M.st);bx(10,.42,.7,3.4,-1.75,1.25,M.st);bx(10,.42,.7,3.4,-1.75,-1.25,M.st);
 for(let i=0;i<9;i++)bx(.5,1.5,.14,-1+i*1.25,.5,-3.2,M.dk);for(let i=0;i<7;i++){const b=new T.Mesh(new T.CylinderGeometry(.19,.21,.14,6),M.st);b.rotation.x=Math.PI/2;b.position.set(-7+i*3.1,2.62,-3.2);g.add(b);}for(const x of[-9,-3.4,8.4])bx(.09,30,.06,x,8,-3.24,M.dk);for(const z of[3.2,6.2])bx(60,.05,.09,2,-2.84,z,M.dk);for(let i=0;i<4;i++)bx(.09,.05,3,-6+i*5.2,-2.84,4.7,M.dk);
 const bolt=new T.Group();bolt.add(new T.Mesh(lathe([[0,0],[0,1.05],[-.26,1.06],[-.30,1.12],[-.30,1.30],[-.22,1.38],[.5,1.38],[.58,1.30],[.60,1.16],[30,1.16],[30,0]],120),M.st));for(let i=0;i<6;i++){const a=i/6*Math.PI*2,b=new T.Mesh(new T.BoxGeometry(.62,.44,.50),M.st);b.position.set(.14,1.58*Math.cos(a),1.58*Math.sin(a));b.rotation.x=a;bolt.add(b);}
 const ex=new T.Mesh(new T.BoxGeometry(1.5,.16,.42),M.sd);ex.position.set(.35,1.34,.30);bolt.add(ex);for(const x of[1.6,2.0,2.4]){const r=new T.Mesh(new T.TorusGeometry(1.17,.05,10,90),M.dk);r.rotation.y=Math.PI/2;r.position.x=x;bolt.add(r);}g.add(bolt);g.userData.bolt=bolt;return g;}

// クラーラの砲弾（正面から飛んでくる絵用）。黒い弾体・銅の帯・鉄の信管。先端が -x
export function cannonshell(){const g=new T.Group(),st=paint('#474d59',{gl:.5}),cu=paint('#a86a35',{gl:.7}),fu=paint('#8d8c86',{gl:.7}),A=(a,m)=>g.add(new T.Mesh(lathe(a),m));
 A([[-3.0,0],[-2.98,.16],[-2.75,.22],[-2.72,.30],[-2.35,.38],[-2.33,.46]],fu);A([[-2.33,.46],[-1.9,.66],[-1.4,.83],[-.8,.95],[-.2,1.0],[1.25,1.0]],st);A([[1.25,1.0],[1.26,1.06],[1.40,1.06],[1.41,1.01],[1.50,1.01],[1.51,1.06],[1.68,1.06],[1.69,.98]],cu);A([[1.69,.98],[2.2,.86],[2.22,.0]],st);return g;}
