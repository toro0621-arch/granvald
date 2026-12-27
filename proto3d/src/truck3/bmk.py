"""戦闘用の撮影ページ bweb/index.html を作る。塗り・輪かく線はロボの撮影ページ（newbattle/acker.html）から、そのまま写す"""
import re,os,shutil
R='/home/claude/granvald/proto3d/';s=open(R+'src/newbattle/acker.html').read()
def pick(a,b):i=s.index(a);return s[i:s.index(b,i)]
noise=pick('const NOISE=','const real=');envf=pick('function env()','S.environment=');plain=pick('function plain(','// 走りとポーズ')
W=re.findall(r'^WHEELS (.*)',open('b3.log').read(),re.M)[-1]
for f in('truck.glb','color.jpg','orm.jpg'):shutil.copy(R+'pages/truck/'+f,'bweb/'+f)
open('bweb/index.html','w').write('''<!DOCTYPE html><meta charset="utf-8"><body><script type="importmap">{"imports":{"three":"https://cdn.jsdelivr.net/npm/three@0.170.0/build/three.module.js","three/addons/":"https://cdn.jsdelivr.net/npm/three@0.170.0/examples/jsm/"}}</script>
<script type="module">
import * as T from 'three';import {GLTFLoader} from 'three/addons/loaders/GLTFLoader.js';
const R=new T.WebGLRenderer({antialias:true,alpha:true,preserveDrawingBuffer:true});document.body.append(R.domElement);R.setPixelRatio(1);R.shadowMap.enabled=true;R.shadowMap.type=T.PCFShadowMap;R.toneMapping=T.ACESFilmicToneMapping;R.toneMappingExposure=1.12;R.setClearColor(0,0);
const S=new T.Scene();S.add(new T.HemisphereLight('#dfe8f6','#8b8782',.25));
'''+envf+'''S.environment=env();S.environmentIntensity=.80;
const key=new T.DirectionalLight('#fff6ea',3.3);key.position.set(-.457,.669,.585).multiplyScalar(40);key.castShadow=true;key.shadow.mapSize.set(4096,4096);Object.assign(key.shadow.camera,{left:-16,right:16,top:16,bottom:-16,near:1,far:90});key.shadow.radius=3;key.shadow.bias=-.0004;key.shadow.normalBias=.03;S.add(key,key.target);
const rim=new T.DirectionalLight('#dbe7ff',1.7);rim.position.set(6,6,-8);S.add(rim);
const fl=new T.Mesh(new T.CircleGeometry(60,64),new T.ShadowMaterial({opacity:.62,color:'#0a0d08'}));fl.rotation.x=-Math.PI/2;fl.receiveShadow=true;S.add(fl);
'''+noise+plain+'''
const K=__K__,tex=async(u,c)=>{const t=new T.Texture(await createImageBitmap(await(await fetch(u)).blob(),{colorSpaceConversion:'none',imageOrientation:'none'}));t.flipY=false;t.colorSpace=c?T.SRGBColorSpace:T.NoColorSpace;t.anisotropy=8;t.wrapS=t.wrapT=T.RepeatWrapping;t.needsUpdate=true;return t};
const[g,col,orm]=await Promise.all([new GLTFLoader().loadAsync('truck.glb'),tex('color.jpg',1),tex('orm.jpg',0)]);
const mat=new T.MeshStandardMaterial({map:col,aoMap:orm,roughnessMap:orm,metalnessMap:orm,roughness:1,metalness:.75,color:new T.Color().setRGB(__G__,T.LinearSRGBColorSpace)});mat.onBeforeCompile=s=>{worn(s,'.86');paint(s)};
const ink=new T.ShaderMaterial({side:T.BackSide,vertexShader:`attribute vec3 sn;attribute float th;void main(){vec4 v=modelViewMatrix*vec4(position,1.);float w=th*clamp(-v.z*.00125,.0045,.021)*${(.8*K).toFixed(3)}*1.25;v.xyz+=normalize(normalMatrix*sn)*w;gl_Position=projectionMatrix*v;}`,fragmentShader:'void main(){gl_FragColor=vec4(.035,.042,.062,1.);}'});
const m=g.scene,L=[];m.updateMatrixWorld(true);m.traverse(o=>{if(o.isMesh)L.push(o)});
for(const o of L){plain(o);smooth(o.geometry,false,1);o.material=mat;o.castShadow=o.receiveShadow=true;const q=new T.Mesh(o.geometry,ink);q.name='ink';o.parent.add(q)}
const all=new T.Group(),bodyG=new T.Group(),WL=[];S.add(all);all.add(bodyG);const w0=m.getObjectByName('wheel');w0.removeFromParent();bodyG.add(m);
for(const[x,y,z]of __W__){const w=new T.Group();w.position.set(x,y,z);const f=new T.Group();f.rotation.y=x<0?Math.PI:0;const s=new T.Group();s.add(...w0.clone().children.slice());f.add(s);w.add(f);all.add(w);WL.push([s,x<0?-1:1,WL.length*.7,w,z])}
const tu=m.getObjectByName('turret'),gu=m.getObjectByName('gun'),cr=m.getObjectByName('crane'),g0=gu.position.clone();
const P=(o,x,y,z)=>{const q=new T.Object3D();q.position.set(x,y,z);o.add(q);return q};
const PT={tip:P(gu,0,.03,1.30),base:P(gu,-.12,.05,.05),head:P(m,0,2.55,4.3),chest:P(m,0,1.9,1.2),fw:P(all,1.29,0,2.725),rw:P(all,1.29,0,-3.31),ex:P(m,-1.1,2.6,.1)};
let c=new T.PerspectiveCamera(),W_=1,H_=1,PAD=0;
window.__bt={init(w,h,pad){W_=w;H_=h;PAD=pad;R.setSize(w,h,false)},
 shot(f,a,mode){const p={up:0,pitch:0,roll:0,ty:0,gp:0,rc:0,st:0,yaw:0,ap:0,az:0,cy:0,...f};all.scale.setScalar(K);all.rotation.set(0,p.yaw*Math.PI/180,0);all.position.set(0,0,0);
  if(p.ap){const z=p.ap<0?-3.31:2.725,q=new T.Vector3(0,.0,z);all.rotation.order='YXZ';all.rotation.x=p.ap;const v=q.clone().multiplyScalar(K),b=v.clone().applyAxisAngle(new T.Vector3(0,1,0),all.rotation.y);all.updateMatrix();const e=v.clone().applyEuler(all.rotation);all.position.copy(b.sub(e))}
  for(const[s,k,o,w,z]of WL){s.rotation.x=k*a+o;w.rotation.y=z>0?p.st*(z>2?1:.6):0}
  bodyG.position.y=p.up;bodyG.rotation.set(p.pitch,0,p.roll);tu.rotation.y=p.ty*Math.PI/180;gu.rotation.x=-p.gp*Math.PI/180;gu.position.copy(g0).add(new T.Vector3(0,0,-p.rc).applyQuaternion(gu.quaternion));
  S.updateMatrixWorld(true);
  const k=p.cam,n=.05,hh=k.vh/2*n,sy=k.sh*k.vh*n,hw=hh*(800+2*PAD)/1000;c.position.fromArray(k.eye);c.up.set(Math.sin(k.roll||0),Math.cos(k.roll||0),0);c.lookAt(...k.to);c.updateMatrixWorld();c.projectionMatrix.makePerspective(-hw,hw,hh+sy,-hh+sy,n,300);c.projectionMatrixInverse.copy(c.projectionMatrix).invert();
  R.shadowMap.needsUpdate=true;
  if(mode=='p'){const o={};for(const q in PT){const v=PT[q].getWorldPosition(new T.Vector3()).project(c);o[q]=[.5+v.x/2*(800+2*PAD)/800,.5-v.y/2].map(x=>+x.toFixed(4))}return o}
  if(mode=='c'){fl.visible=false;R.render(S,c);return R.domElement.toDataURL('image/png')}
  fl.visible=true;const v=new T.MeshBasicMaterial({colorWrite:false,depthWrite:false,side:2}),B=[];all.traverse(o=>{if(o.isMesh){B.push([o,o.material]);if(o.name=='ink')o.visible=false;else o.material=v}});R.render(S,c);const u=R.domElement.toDataURL('image/png');for(const[o,q]of B){o.material=q;o.visible=true}return u}};
window.__ok=1;
</script>'''.replace('__W__',W).replace('__K__','1.30').replace('__G__',os.environ.get('GN','1.10,1.13,1.18')))
