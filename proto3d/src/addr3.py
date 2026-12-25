"""戦闘画面の直し（背景の動き・効果音）：bt_v7.html → e2page/battle2/index.html"""
import json,re
s=open('/home/claude/proto/bt_v7.html').read()
def r(a,b,n=1):
    global s; assert a in s,a[:90]; s=s.replace(a,b,n)
# ---- 背景：層は「同じ距離の物」だけ。地面 → 遠い順に物を重ねる ----
r("DZ={d:130,c:85,b:56,a:37}","DZ={f:1400,e:155,d:100,c:68,b:48,a:36}")
i=s.index("function bg0(cx,v=0,gx=cx)"); j=s.index("const hor=(d,z,h,t)=>")
s=s[:i]+"""function bg0(cx,v=0){v=Math.abs(v);const t=(k)=>tile(LV[k][lvl(v*FP/DZ[k])],...M.bg[k],1600+cx*FP/DZ[k]);g.drawImage(IM.sky,-350-cx*.05,-20,1500,820);t('f');g.fillStyle='#7f9a63';g.fillRect(-200,HY+2,1200,460);
 // 地面：1段ごとに、その距離に合った速さで流す
 const[y0,y1]=M.bg.ground,L=LV.ground,q=L[0].height/(y1-y0);
 for(let y=Math.max(y0,HY+4);y<1000;){const st=y<HY+40?2:4,o=y-HY,off=1600+cx*o/2.6,im=L[lvl(v*o/2.6)],s=im.width/4000,h=Math.min(st+1,1000-y),hh=y>=1000-st?90:h;for(let n=Math.floor((off-200)/4000);n*4000<off+1000;n++){const a=Math.max(0,off-200-n*4000),b=Math.min(4000,off+1000-n*4000);if(b<=a)continue;if(n&1){g.save();g.translate((n+1)*4000-off,0);g.scale(-1,1);g.drawImage(im,(4000-b)*s,(y-y0)*q,(b-a)*s,h*q,4000-b,y,b-a,hh);g.restore();}else g.drawImage(im,a*s,(y-y0)*q,(b-a)*s,h*q,n*4000-off+a,y,b-a,hh);}y+=st;}
 for(const k of['e','d','c','b','a'])t(k);}
"""+s[j:]
r("bg0(25-cx,v,gx===undefined?undefined:-gx);","bg0(25-cx,v);"); r("return bg0(cx,v,gx);","return bg0(cx,v);")
r("['ground','a','b','c','d'].map(k=>load('bg_'+k,","['ground','a','b','c','d','e','f'].map(k=>load('bg_'+k,"); r("`bg_${k}.webp`)","`bg2_${k}.webp`)"); s=s.replace("IM['bg_'","IM['bg_'")
# 立ち止まっている場面は、背景も止める（足が地面をすべらないように）
r("bg(a.cx+(8-e*1.1)*(D<0?1:0)-(D>0?1-e:0),0,D<0?undefined:3);","bg(a.cx+(D<0?7:-.5));"); r("bg(a.cx+D*(1+e*.8),0,1)","bg(a.cx+D*1.4)")
s=s.replace("bg(a.cx-2-e*.6,0,-2-e*.6)","bg(a.cx-2.3)"); r("bg(a.cx-D*(8-e*1.1)*(C||CN?1:.2),0,GX);","bg(a.cx-D*7*(C||CN?1:.2));"); r("bg(a.cx-1+e,0,3);","bg(a.cx-.5);"); r("bg(a.cx+e*.8,0,1)","bg(a.cx+.4)"); r("bg(a.cx+8-e*1.1);","bg(a.cx+7);"); r("bg(a.cx-e*.7,0,1)","bg(a.cx-.4)"); r("bg(4+e*1.5,0,4)","bg(4)"); r("bg(26.5+e*3,0)","bg(27)")
# ---- 効果音：作りこんだ音の束（se.mp3）から鳴らす ----
i=s.index("const S={step(){"); j=s.index("// ---- 絵 ----")
s=s[:i]+"""const SJ="""+open('/home/claude/proto/e2page/battle2/se.json').read()+""";let SB=null,SR_=null,BUS=null;const lastV={};
fetch('se.mp3?v='+SEV).then(r=>r.arrayBuffer()).then(b=>{SR_=b;decSE();}).catch(()=>{});
function decSE(){if(!AC||!SR_||SB)return;const b=SR_;SR_=null;AC.decodeAudioData(b,q=>{SB=q;},()=>{});}
// 全部の音をここに集めて、つぶれないように圧縮してから出す
function out(){if(!BUS){const c=AC.createDynamicsCompressor(),a=AC.createGain();c.threshold.value=-15;c.knee.value=8;c.ratio.value=5;c.attack.value=.004;c.release.value=.16;a.gain.value=1.25;c.connect(a);a.connect(AC.destination);BUS=c;}return BUS;}
function play(n,v=1,o={}){if(!snd||!AC)return;decSE();if(!SB)return;(window.__se??={})[n]=(window.__se[n]||0)+1;const L=SJ[n];let k=Math.random()*L.length|0;if(L.length>1&&k==lastV[n])k=(k+1)%L.length;lastV[n]=k;const[p,d]=L[k],s=AC.createBufferSource(),a=AC.createGain(),t=AC.currentTime+(o.at||0),q=(o.r||1)*rnd(.96,1.04);s.buffer=SB;s.playbackRate.setValueAtTime(q,t);if(o.r1)s.playbackRate.linearRampToValueAtTime(o.r1,t+o.d);a.gain.setValueAtTime(v,t);const D=o.d?Math.min(o.d*1.1,d/Math.min(q,o.r1||q)):d/q;if(o.d){a.gain.setValueAtTime(v,t+Math.max(0,D-.08));a.gain.linearRampToValueAtTime(0,t+D);}s.connect(a).connect(out());s.start(t,p,d);}
const S={step:()=>play('step',.62),servo:()=>play('ready',.6),load:()=>play('load',.62),charge:()=>play('charge',.5),gun:()=>play('gun',1),mg:()=>play('mg2',.85),mgend:()=>play('mgend',.9),rifle:()=>play('rifle',1.05),burst:()=>play('rifle',.85,{r:1.12}),cock:()=>play('cock',.62),zipp:()=>play('zipp',.6),ping:()=>play('ping',.24),stomp:()=>play('stomp',.95),slam:()=>play('slam',1.1),drill:(d,a,b,v)=>play('drill',Math.min(.75,.32+v*2.4),{r:cl((a/110)**.6,.55,2.2),r1:cl((b/110)**.6,.55,2.2),d:Math.min(d,1.25)}),grind:()=>play('grind',.6),tat:()=>play('tat',.75),fly:()=>play('fly',.6),boost:()=>play('boost',.72),shing(){},swing:()=>play('swing',.85),hit:()=>play('hit',1),boom:(s=1)=>play(s>=1?'boomL':'boom',Math.min(1.15,.45+.6*s),{r:s<.6?1.22:1}),eye(){},hop:()=>play('hop',.62)};
"""+s[j:]
s=s.replace("connect(a).connect(AC.destination)","connect(a).connect(out())")     # 残りの合成音は、下じきとして小さめに
r("a.gain.setValueAtTime(v,t);a.gain.exponentialRampToValueAtTime(.001,t+d);s.connect(f)","v*=.55;a.gain.setValueAtTime(v,t);a.gain.exponentialRampToValueAtTime(.001,t+d);s.connect(f)"); r("o.type=type;o.frequency.setValueAtTime(f0,t);","v*=.55;o.type=type;o.frequency.setValueAtTime(f0,t);")
# 銃（ライフル・マシンガン）の場面だけ、銃の音に。砲弾の場面はそのまま
i=s.index("async function gun(a,d,B)"); j=s.index("async function mgun(a,d,B)"); k=s.index("async function drill(a,d,B)"); G=s[i:j]; H=s[j:k]
for a,b in(("S.load()","S.cock()"),("S.charge();",""),("n>1?S.tat():S.gun()","n>1?S.burst():S.rifle()"),("S.fly()","S.zipp()")): assert a in G,a; G=G.replace(a,b)
m_="on('m'+j,j/MGR,()=>{S.mg();"; assert m_ in H; H=H.replace(m_,"on('m'+j,j/MGR,()=>{(j==n-1?S.mgend:S.mg)();");assert "S.load()" in H; H=H.replace("S.load()","S.cock()"); s=s[:i]+G+H+s[k:]
import hashlib; s=s.replace("'se.mp3?v='+SEV","'se.mp3?v="+hashlib.md5(open('/home/claude/proto/e2page/battle2/se.mp3','rb').read()).hexdigest()[:6]+"'")
open('/home/claude/proto/e2page/battle2/index.html','w').write(s); print('battle ok',len(s))
