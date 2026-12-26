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
let W1,W2;const met=(c,ro,o={})=>new T.MeshPhysicalMaterial({color:c,metalness:1,roughness:ro,envMapIntensity:1.25,...o});
export function mats(){W1=W1||wear(7);W2=W2||wear(31);const t=(m,a,b)=>{const u=m.clone();u.needsUpdate=true;u.repeat.set(a,b);return u;};
 return{cu:met('#d9b09c',.40,{bumpMap:t(W1,3,2),bumpScale:3.2,roughnessMap:t(W2,2,2)}),br:met('#cbbf9a',.44,{bumpMap:t(W2,3,2),bumpScale:3.6,roughnessMap:t(W1,3,3)}),brd:met('#b3a27c',.52,{bumpMap:t(W2,2,2),bumpScale:4.5}),ni:met('#cfccc4',.34,{bumpMap:t(W1,1,1),bumpScale:3}),in:met('#2a2218',.8),st:met('#85868a',.46,{bumpMap:t(W1,2,2),bumpScale:3}),sd:met('#54524f',.58,{bumpMap:t(W2,2,2),bumpScale:4}),dk:met('#15171a',.7)};}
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
export function shell(M,fired){const g=new T.Group();g.add(new T.Mesh(lathe(P(CASE_OUT)),M.br));g.add(new T.Mesh(lathe(P([[1606,101],[1606,63],...BASE])),M.brd));
 const i=lathe(P([[606,75.4],[740,75.4],[760,78],[830,99],[1540,99],[1540,0]]));g.add(new T.Mesh(i,Object.assign(M.in.clone(),{side:T.BackSide})));
 const pr=fired?[[1588,51.5],[1590,49.6],[1598,49.2],[1602,47.6],[1604.2,44],[1604.6,39],[1604.4,24],[1603.4,19],[1600,15.4],[1595.5,13],[1593.6,9],[1593.2,0]]:[[1588,51.5],[1590,49.6],[1598,49.2],[1602,47.6],[1604.2,44],[1604.6,39],[1604.8,0]];g.add(new T.Mesh(lathe(P(pr)),M.ni));return g;}
export function round(M){const g=new T.Group();g.add(bullet(M,false),shell(M,false));return g;}
// 薬室（銃の中）：左に銃身の入口、右から押すボルト
export function breech(M){const g=new T.Group(),X=-2.05,ring=lathe([[X-26,2.52],[X-.18,2.52],[X,2.35],[X,1.40],[X-.10,1.24],[X-.32,1.14],[X-26,1.14]],160);g.add(new T.Mesh(ring,M.st));g.add(new T.Mesh(lathe([[X-.02,1.13],[X-2.2,1.12],[X-3,.80],[X-26,.78]],120),Object.assign(M.dk.clone(),{side:T.DoubleSide})));
 for(let i=0;i<8;i++){const a=(i+.5)/8*Math.PI*2,b=new T.Mesh(new T.BoxGeometry(.75,.50,.62),M.st);b.position.set(X+.36,2.12*Math.cos(a),2.12*Math.sin(a));b.rotation.x=a;if(Math.cos(a)>-.2||1)g.add(b);}
 const bx=(w,h,d,x,y,z,m=M.sd)=>{const b=new T.Mesh(new T.BoxGeometry(w,h,d),m);b.position.set(x,y,z);g.add(b);return b;};bx(60,30,.5,2,8,-3.5);bx(60,.6,40,2,-3.15,16);bx(60,.5,.8,2,3.4,-3.1,M.st);bx(22,.28,.5,2,1.9,-3.1,M.st);bx(22,.28,.5,2,-.9,-3.1,M.st);bx(10,.42,.7,3.4,-1.75,1.25,M.st);bx(10,.42,.7,3.4,-1.75,-1.25,M.st);
 for(let i=0;i<9;i++)bx(.5,1.5,.14,-1+i*1.25,.5,-3.2,M.dk);
 const bolt=new T.Group();bolt.add(new T.Mesh(lathe([[0,0],[0,1.05],[-.26,1.06],[-.30,1.12],[-.30,1.30],[-.22,1.38],[.5,1.38],[.58,1.30],[.60,1.16],[30,1.16],[30,0]],120),M.st));for(let i=0;i<6;i++){const a=i/6*Math.PI*2,b=new T.Mesh(new T.BoxGeometry(.62,.44,.50),M.st);b.position.set(.14,1.58*Math.cos(a),1.58*Math.sin(a));b.rotation.x=a;bolt.add(b);}
 const ex=new T.Mesh(new T.BoxGeometry(1.5,.16,.42),M.sd);ex.position.set(.35,1.34,.30);bolt.add(ex);for(const x of[1.6,2.0,2.4]){const r=new T.Mesh(new T.TorusGeometry(1.17,.05,10,90),M.dk);r.rotation.y=Math.PI/2;r.position.x=x;bolt.add(r);}g.add(bolt);g.userData.bolt=bolt;return g;}
// 映りこみ用の撮影スタジオ：上に大きな面の光、下に弱い照り返し
export function studio(R){const s=new T.Scene();s.background=new T.Color('#3a3b3e');const q=(w,h,x,y,z,c,i)=>{const m=new T.Mesh(new T.PlaneGeometry(w,h),new T.MeshBasicMaterial({color:new T.Color(c).multiplyScalar(i),side:T.DoubleSide}));m.position.set(x,y,z);m.lookAt(0,0,0);s.add(m);};q(16,3.6,0,6.5,5.5,'#fff8ee',11);q(16,2,0,2.2,8.5,'#e0dedb',1.5);q(18,5,0,-7,3,'#e6dccb',1.7);q(4,7,-9,3,2,'#e8f0ff',5);q(4,7,9,2,3,'#ffe3bd',4);q(16,3,0,6,-7,'#dfe4ee',4);const p=new T.PMREMGenerator(R),t=p.fromScene(s,.015).texture;return t;}
