"""旗をはためかせる。map.json の fg（mappack.py が作る）を使う。使い方: python3 addflag.py <マップのhtml> …（addlight.py のあと）"""
import sys
for p in sys.argv[1:]:
    s=open(p).read()
    if '/*flag*/' in s: print('済み',p); continue
    def r(a,b):
        global s; assert s.count(a)==1,(s.count(a),a[:80]); s=s.replace(a,b)
    r("function smoke(s){","""/*flag*/// 旗：布を細い帯に分けて、根もとから先へ波を送る。風の強さはゆっくり変わり、弱いと少したれる。k='b' は上のふちで吊った幕
function flag(f){const[ax,ay]=f.a;if(Math.abs(ax-cam.x)>W/2/cam.z+60||Math.abs(ay-cam.y)>H/2/cam.z+60)return;const t=CALM?0:T,ph=ax*.013,w=.5+.32*Math.sin(t*.55+ph)+.18*Math.sin(t*1.3+ph*2),ban=f.k=='b',n=ban?9:15,P=[],[r0,g0,b0]=f.c;
 const at=(a,b,c)=>[ax+f.x[0]*a+f.v[0]*b+f.z[0]*c,ay+f.x[1]*a+f.v[1]*b+f.z[1]*c];
 for(let i=0;i<=n;i++){const u=i/n;if(ban){const q=u*2.4-t*(1.5+w*.4)+ph,b=(.10+.24*w)*u*(1+.6*Math.sin(q)),d=-f.h*u;P.push([at(0,b,d),at(f.l,b*.85+.05*u*Math.sin(q+1.4),d),Math.cos(q)*u]);}
  else{const q=u*7.2-t*(5.2+w*1.6)+ph,am=(.10+.26*w)*Math.pow(u,.75),b=am*Math.sin(q),sag=-(.62-.50*w)*u*u-.10*u*Math.sin(q+.9)*(.5+w),a=f.l*u*(.90+.07*w)-.05*am*Math.cos(2*q),h=f.h*(1-.30*u);P.push([at(a,b,sag),at(a-.05*u,b*.92,sag-h),Math.cos(q)*Math.min(1,u*2.2)]);}}
 for(let i=0;i<n;i++){const[a,b,s0]=P[i],[c,d,s1]=P[i+1],k=1+.34*(s0+s1)/2;g.fillStyle=`rgb(${r0*k*1.12|0},${g0*k|0},${b0*k|0})`;g.beginPath();const e=i<n-1?.5:0;if(ban){g.moveTo(a[0],a[1]);g.lineTo(b[0],b[1]);g.lineTo(d[0],d[1]+e);g.lineTo(c[0],c[1]+e);}else{g.moveTo(a[0],a[1]);g.lineTo(c[0]+e,c[1]);g.lineTo(d[0]+e,d[1]);g.lineTo(b[0],b[1]);}g.fill();}
 g.strokeStyle=`rgba(${r0*.35|0},${g0*.35|0},${b0*.35|0},.75)`;g.lineWidth=.9;g.lineJoin='round';g.beginPath();P.forEach((q,i)=>i?g.lineTo(...q[0]):g.moveTo(...q[0]));for(let i=n;i>=0;i--)g.lineTo(...P[i][1]);g.closePath();g.stroke();}
function smoke(s){""")
    r("for(const s of M.chim||[])L.push([s[1]-1.2,()=>chimney(s)]);","for(const s of M.chim||[])L.push([s[1]-1.2,()=>chimney(s)]);for(const f of M.fg||[])L.push([f.y-(f.k=='b'?4.6:.05),()=>flag(f)]);")
    r("keep={occ:M.occ,","keep={fg:M.fg,occ:M.occ,"); r("Object.assign(M,{occ:m.occ,","Object.assign(M,{fg:m.fg||null,occ:m.occ,")
    open(p,'w').write(s); print('OK',p)
