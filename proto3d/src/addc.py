"""雲の影・煙突の煙・川岸の式の直し（addw2.py → addm.py のあとに実行）"""
p='/home/claude/proto/e2page_tpl.html'; s=open(p).read()
def r(a,b):
    global s; assert s.count(a)>=1,a[:80]; s=s.replace(a,b,1)
r("((x<0.||x>=24.)?.6*sin(x*.21):0.)",".6*sin(x*.21)*clamp(max(-x,x-24.)/7.,0.,1.)")
r("function smoke(s){","""// 雲の影：つなぎ目のない大きなむらを、ゆっくり流す（昼と夕方だけ）
const CLD=(()=>{const Z=256,c=document.createElement('canvas');c.width=c.height=Z;const x=c.getContext('2d'),D=x.createImageData(Z,Z),h=(a,b,s)=>{const v=Math.sin(a*127.1+b*311.7+s*74.7)*43758.5453;return v-Math.floor(v);},vn=(X,Y,f,s)=>{const i=Math.floor(X*f),j=Math.floor(Y*f),u=X*f-i,w=Y*f-j,su=u*u*(3-2*u),sw=w*w*(3-2*w),q=(a,b)=>h((a+f)%f,(b+f)%f,s);return(q(i,j)*(1-su)+q(i+1,j)*su)*(1-sw)+(q(i,j+1)*(1-su)+q(i+1,j+1)*su)*sw;};for(let y=0;y<Z;y++)for(let X=0;X<Z;X++){const a=X/Z,b=y/Z,v=.50*vn(a,b,3,1)+.27*vn(a,b,6,2)+.15*vn(a,b,12,3)+.08*vn(a,b,24,4),q=Math.max(0,Math.min(1,(v-.50)/.20)),k=(y*Z+X)*4;D.data[k]=16;D.data[k+1]=26;D.data[k+2]=52;D.data[k+3]=255*q*q*(3-2*q);}x.putImageData(D,0,0);return c;})();
let CLP=null;function clouds(){if(M.t=='night')return;const w=1500,h=800,vw=W/cam.z,vh=H/cam.z,x0=cam.x-vw/2,y0=cam.y-vh/2,t=CALM?0:T,ox=(t*17)%w,oy=(t*5)%h;g.save();g.globalAlpha=M.t=='evening'?.17:.20;CLP??=g.createPattern(CLD,'repeat');CLP.setTransform(new DOMMatrix([w/256,0,0,h/256,ox,oy]));g.fillStyle=CLP;g.fillRect(x0,y0,vw,vh);g.restore();}
// 煙突から上がる、うすい煙
const PUF=(()=>{const c=document.createElement('canvas');c.width=c.height=64;const x=c.getContext('2d'),r=x.createRadialGradient(32,32,0,32,32,32);r.addColorStop(0,'rgba(236,238,242,.85)');r.addColorStop(.5,'rgba(226,230,236,.42)');r.addColorStop(1,'rgba(220,226,234,0)');x.fillStyle=r;x.fillRect(0,0,64,64);return c;})();
function chimney(s){const[x,y]=scr(s[0],s[1],s[2]);if(Math.abs(x-cam.x)>W/2/cam.z+60||y<cam.y-H/2/cam.z-10||y>cam.y+H/2/cam.z+90)return;const n=M.t=='night'?.50:.95;for(let i=0;i<14;i++){const f=PF[(i*3+(s[0]*7|0)%5+5)%30],q0=T*f.v*.62+f.p+i*.071,q=q0-Math.floor(q0),r=4+17*q*f.s,o=Math.min(1,q*6)*(1-q)**1.4*n;if(o<.01)continue;g.globalAlpha=o;g.drawImage(PUF,x+q*q*34+Math.sin(q*5+f.a+T*.6)*(1+4*q)-r,y+1-q*78-r*.5,r*2,r*2);}g.globalAlpha=1;}
function smoke(s){""")
r("for(const s of M.smoke)L.push([s[1]-1.2,()=>smoke(s)]);L.sort((a,b)=>b[0]-a[0]);for(const l of L)l[1]();","for(const s of M.smoke)L.push([s[1]-1.2,()=>smoke(s)]);for(const s of M.chim||[])L.push([s[1]-1.2,()=>chimney(s)]);L.sort((a,b)=>b[0]-a[0]);for(const l of L)l[1]();clouds();")
r("smoke:M.smoke,","smoke:M.smoke,chim:M.chim,"); r("smoke:m.smoke,","smoke:m.smoke,chim:m.chim||[],"); r("smoke:j.smoke,","smoke:j.smoke,chim:j.chim||[],")
open(p,'w').write(s); print('clouds ok')
s=open(p).read(); r("r=(8*(1-q)+2)*(1+.3*Math.sin(T*11+i*2)),xx=Math.sin(i*2.4)*15+Math.sin(T*6+i)*1.6,yy=4-q*26+Math.cos(i*1.7)*5;","r=(8*(1-q)+1.6)*(.7+.5*((i*37%10)/10))*(1+.25*Math.sin(T*11+i*2)),xx=((i*.618)%1-.5)*46*(1-.4*q)+Math.sin(T*6+i)*1.8,yy=5-q*40+Math.cos(i*1.7)*4;"); r("for(let i=0;i<9;i++){const q=(T*(1.25","for(let i=0;i<16;i++){const q=(T*(1.25"); open(p,'w').write(s)
