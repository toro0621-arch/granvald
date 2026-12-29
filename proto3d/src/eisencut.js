// ---- アイゼンヴァハト（ディートリヒ）：老練の騎士団長。斧槍・マスケット砲・鉄壁の構え（武器は index.html の eisenwacht、セリフは本編と戦闘ボイス台本のもの）。2026-12-29 ----
const EI=(p,...L)=>L.map(i=>'i_'+p+(p=='u'||p=='b'?i:String(i).padStart(2,0))),ET=(p,n)=>[...Array(n)].map((_,i)=>'i_t'+p+String(i).padStart(2,0)),EC=[[.0,'150,170,200',.14],[.40,'215,228,245',.30],[.80,'255,253,245',.62]];
const eieye=(n,f,dx=0,z=1,dy=0,r=130)=>{if(f<=0)return;const[x,y]=pt(n,'head',dx,z);star(x,y+dy,r*.5*f+6,f*.7);glow(x,y+dy,r*1.25*f,'o',f*.85);};
// 宙に浮いた機体は、絵に入っている地面の影を消した絵を使う（1回作ったら使い回す）
const NOSH=[],nosh=n=>{const k=n+'~',q=M.at[n];if(IM[k]?.width)return k;if(!q||!IM[q[0]])return n;const c=document.createElement('canvas');c.width=q[3];c.height=q[4];const x=c.getContext('2d',{willReadFrequently:true});x.drawImage(IM[q[0]],q[1],q[2],q[3],q[4],0,0,q[3],q[4]);const d=x.getImageData(0,0,q[3],q[4]),p=d.data;for(let i=0;i<p.length;i+=4)if(p[i+3]<215&&Math.max(p[i],p[i+1],p[i+2])<46)p[i+3]=0;x.putImageData(d,0,0);IM[k]=c;M.at[k]=[k,0,0,q[3],q[4],q[5],q[6]];NOSH.push(k);if(NOSH.length>6){const o=NOSH.shift();IM[o].width=0;delete IM[o];}return k;};
// 敵の機体（右側の味方）を、傾けて描く
const EF=(d,n,ox,dy,t=0,s=.86)=>{if(dy<-90)n=nosh(n);const c=pt(d.idle,'chest',0,s),X=c[0]+ox,Y=c[1]+dy;g.save();g.translate(X,Y);g.rotate(t);g.translate(-X,-Y);fig(n,ox,dy,s);g.restore();};
const EV_=(d,z,h,t,k)=>(hor(d,z,h,t)-600)/k+600-HY;
async function halberd(a,d,B){const hf=!!B.hit,cy=d.cy||0;talk(a,a.ln.melee);S.servo();
 // CUT1 石突きで、どんと地面を打つ
 const HK=hor(11,3.6,14.6,7.4)-HY;await cut(1.0,e=>{const n=e<.16?'i_k0':e<.40?'i_k1':'i_k2',dx=wide?-60:-10,q=e<.40?0:1;wr(()=>bg(a.cx-19,0,0),['tilt',2,1.1],['big',1.5,HK]);fig(n,dx,wide?70:30);if(e>=.40&&e<.46)fig('i_k1',dx,wide?70:30,1,.3);
  on('g',.40,()=>{S.stomp();S.slam();S.ping();cur.h=cur.e;for(let j=0;j<16;j++)P('smoke',300+dx+rnd(-60,90),1000,rnd(.6,1.1),rnd(-700,700),-rnd(40,320),{r:rnd(50,110),dr:2.4,sq:.7,c:1,a:.8});P('ring',300+dx,990,.45,0,0,{r:560,sq:.22,c:'w'});});
  on('ey',.58,S.eye);if(e>.56)eieye(n,1-Math.abs(e-.74)/.18,dx,1,wide?70:30,110);fxdraw();},{cine:1,v:e=>[1.02+.07*slow(cl(e/.95)),420,400,cur.h!=null?16*Math.exp(-(e-cur.h)*9):0,cl((e-.93)/.07)*.5]});talk();
 // CUT2 盾を前に、重い足どりで突っこむ
 const ST=.35,T0=.42,HS=hor(13,2.4,16.8,6)-HY;await cut(ST*3.0,e=>{const t=T0+e/ST,k=(t%2)*10|0,z=(wide?.94:.98)+.05*(t-T0),w=WWG(t);cur.sx=cur.w!=null&&cur.dt?-(w-cur.w)*217/(cur.dt*30):0;cur.w=w;const dx=-40+pushin(e);wr(()=>bg(-3.4+(WWG(t)-WWG(T0))*2.4*z,0),['big',1.5,HS]);speed(.32,e*30|0);
  for(let j=1;j<=4;j++)on('s'+j,(j+.05-T0)*ST,()=>{S.stomp();S.step();cur.h=cur.e;dust(430+dx+(j&1?80:20),14);});shade([[420+dx,925,190*z,32]],.6);const n='i_s'+String(k).padStart(2,0);fig(n,dx,0,z);fxdraw();},{v:e=>[1.02,400,560,cur.h!=null?14*Math.exp(-(e-cur.h)*11):0]});
 // CUT3 両手で、右上から振りおろす。刃が当たった所で一瞬止める
 const XF=EI('f',1,1,1,2,3,4,5,6,7,8,9,10,11,12,13,13,13,13,13,13,13,13,13),TF=ET('F',25),V=EV_(13.5,2.4,19.2,6.6,1.16),HF=8,SP=hf?5:0,NP=wide?0:35,X0=616-NP,Y0=410+cy;S.servo();
 await cut((XF.length+SP-(hf?4:0))/24,e=>{let f=e*24;const stop=hf&&f>=HF&&f<HF+SP;if(f>=HF)f=Math.max(HF,f-SP);const i=Math.min(XF.length-1,f|0),n=XF[i],af=Math.max(0,f-HF),in_=slow(cl(f/6)),dx=-72-120*(1-in_)-NP+16*slow(cl(af/6));
  wr(()=>bg(4+in_*.8,f<HF?.6:0,4),['tilt',-5,1.16],['big',1.34,V]);if(f<HF)speed(.35,i);const q=slow(cl((f-3.5)/5)),en=hf?(f<HF?d.idle:d.Q+(af<7?'y01':af<11?'y02':'y03')):f<3.5?d.idle:d.Q+'ev';
  wtilt(5,()=>{const ox=-NP+(hf?212+(f>=HF?18+34*slow(cl(af/7)):0):212+240*q);shade([[415+ox,905,150,24]],.5);EF(d,en,ox+(stop?rnd(-7,7):0),-56,hf&&f>=HF&&!stop?.07*Math.exp(-af*.2):0);});if(!hf)on('ms',3.5/24,S.hop);
  on('sw',4.5/24,()=>{S.swing();noise(.35,280,1500,.6,'bandpass');});shade([[270+dx,912,170,30],[520+dx,925,150,28]]);if(f>5&&f<13&&!stop)fig(XF[Math.max(0,i-1)],dx,0,1,.26);fig(n,dx,stop?rnd(-2,2):0);
  if(f>=5&&f<17){const u=Math.min(23.9,(f-5)*4),fa=(1-cl((f-11)/5))**1.3;if(fa>0){g.save();g.translate(dx,0);trail(TF,u,Math.min(u,9),fa,EC);g.restore();}}
  if(hf)on('hit',HF/24,()=>{S.hit();S.slam();S.boom(.8);cur.h=cur.e;gash(X0,Y0,120,1.2,.7);P('ring',X0,Y0,.42,0,0,{r:480,c:'w'});P('glow',X0,Y0,.10,0,0,{r:300,c:'w'});D2.bits(X0,Y0,9);});on('gr',(HF+SP+2)/24,()=>{S.stomp();dust(520+dx,12);rocks(540+dx,930,7,.7);});
  fxr=stop?.12:1;if(stop){star(X0,Y0,e*24<HF+1.4?300:110,1,25);if(e*24<HF+1.4)gray(1);}fxdraw();if(!hf)big('MISS',(f-6)/24,190);},{v:e=>{const h=HF/24,t=e-h;return[1.0+(hf&&t>=0?.10*Math.exp(-t*3.6):.02),500,520,!hf||t<0?4:28*Math.exp(-Math.max(0,t-.16)*6),hf&&t>=0&&t<.034?.7:hf?cl((e*24-XF.length-SP+4+3)/3)**2*.9:0];}});
 if(hf)await stagger(d,B.dmg,1,1);else await evadeEnd(d);}
// マスケット砲：斧槍を地面に立て、背中の銃を取る
async function musket(a,d,B){talk(a,a.ln.shot);S.servo();const HP_=hor(15,3,16.2,5.9)-HY;
 await cut(1.0,e=>{const f=e*24,n='i_'+(f<5?'p0':f<14?'p1':'talkg'),dx=wide?20:40;wr(()=>bg(a.cx-19,0,0),['big',1.5,HP_]);shade([[330+dx,925,170,32]],.6);fig(n,dx);if(f>=5&&f<7)fig('i_p0',dx,0,1,.3);
  on('t',5/24,()=>{S.stomp();S.ping();cur.h=cur.e;const[x]=pt('i_talkg','head',dx);dust(x-190,12);rocks(x-190,930,8,.6);P('ring',x-190,925,.35,0,0,{r:240,sq:.24,c:'w'});});on('u',14/24,()=>S.cock());fxdraw();},{v:e=>[1.05+.03*e,380,520,cur.h!=null?14*Math.exp(-(e-cur.h)*11):0]});
 await gun(a,d,B);}
// ---- 鉄壁の構え：盾を立てて踏んばる → 盾ごとぶつかる → 下から斬り上げて浮かせる → 上段 → 落ちてくる所を地面までたたき割る ----
async function ironguard(a,d,B){const hf=!!B.hit,cy=d.cy||0,drain=D2.drainer(d,B),yn=i=>d.Q+'y'+String(i).padStart(2,0);
 await cutin(a,'鉄壁の構え');talk(a,a.ln.cross);S.servo();
 // CUT1 盾を立て、足をどんと開く。地面が沈む
 const HH=hor(11.5,2.6,13.6,5.7)-HY;await cut(1.15,e=>{const n='i_h'+(e<.20?0:e<.30?1:2),dx=wide?-70:-20,dy=wide?60:20;wr(()=>bg(a.cx-20,0,0),['tilt',-3,1.12],['big',1.5,HH]);shade([[330+dx,925+dy,230,36]],.6);if(e>=.2&&e<.36)fig('i_h'+(e<.30?0:1),dx,dy,1,.28);fig(n,dx,dy);
  on('g',.30,()=>{S.stomp();S.slam();S.boom(.9);cur.h=cur.e;for(const s of[-1,1])for(let j=0;j<16;j++)P('smoke',400+dx+s*rnd(40,160),935+dy,rnd(.7,1.4),s*rnd(200,1300),-rnd(20,360),{r:rnd(56,130),dr:2.4,sq:.7,c:1,a:.85});rocks(400+dx,935+dy,22,1);P('ring',400+dx,930+dy,.5,0,0,{r:880,sq:.2,c:'w'});});
  on('sh',.62,S.shing);if(e>.60&&e<.95){const[x,y]=pt(n,'sh',dx),u=(e-.60)/.35;star(x-60+110*u,y+dy-90+170*u,40+110*Math.sin(u*3.14),.95,20);}fxdraw();},{cine:1,v:e=>[1.02+.08*slow(cl(e/1.1)),430,430,cur.h!=null?26*Math.exp(-(e-cur.h)*7):0,e>1.1?.5:0]});talk();
 // CUT2 顔の寄り
 S.charge();await cut(.62,e=>{const z=(wide?.92:1)+.08*e,dx=wide?-60:-40,dy=wide?90:40;wr(()=>bg(a.cx-19+e,0,0),['tilt',-5,1.2],['big',1.8,250]);mul('#8a6a52');speed(.4,e*30|0);fig('i_m0',dx+rnd(-1,1)*2*cl(e/.5),dy,z);on('ey',.14,()=>S.eye());if(e>.14)eieye('i_m0',Math.min(1,(e-.14)/.08)*(1-cl((e-.45)/.2)*.4),dx,z,dy,190);},{cine:1,v:e=>[1.02+.12*slow(cl(e/.6)),430,400,4*cl(e/.6),e>.58?.7:0]});
 // CUT3 盾ごと突っこんで、はねとばす
 const NP=wide?0:35,BX=['i_b0','i_b0','i_b0','i_b1','i_b2','i_b3','i_b4','i_b5','i_b6','i_b7','i_b8','i_b8','i_b8','i_b8'],HB=5,SB=hf?5:0,VB=EV_(14,2.4,18.4,6.4,1.14),X1=628-NP,Y1=470+cy*.8;S.fly();S.boost();
 await cut((BX.length+SB-(hf?0:-3))/24,e=>{let f=e*24;const stop=hf&&f>=HB&&f<HB+SB;if(f>=HB)f=Math.max(HB,f-SB);const i=Math.min(BX.length-1,f|0),n=BX[i],af=Math.max(0,f-HB),in_=slow(cl(f/5)),dx=14-NP*1.2-(430+WX)*(1-in_)+(hf?7*Math.min(af,7):0);
  wr(()=>bg(4+in_*1.4,f<HB?1.5:0,4),['tilt',-4,1.14],['big',1.34,VB]);if(f<HB+1)speed(.8,i);const q=slow(cl((f-2)/5)),kb=slow(cl(af/8)),en=hf?(f<HB?d.idle:yn(af<3?1:af<6?2:3)):f<2?d.idle:d.Q+'ev';
  wtilt(4,()=>{const ox=-NP+(hf?222+(stop?rnd(-8,8):0)+(150+WX*.1)*kb:222+240*q);shade([[415+ox,905,150,24]],.5);EF(d,en,ox,-56,hf&&f>=HB&&!stop?.12*Math.exp(-af*.18):0);});if(!hf)on('ms',2/24,S.hop);
  shade([[270+dx,912,170,30],[520+dx,925,150,28]]);if(f<HB)for(const k of[2,1])fig(n,dx-46*k,0,1,.15);fig(n,dx,stop?rnd(-2,2):0);if(f<HB+1&&(cur.z=(cur.z||0)+cur.dt)>.02){cur.z=0;P('smoke',260+dx+rnd(-60,60),930,rnd(.5,.9),-rnd(300,1100),-rnd(20,220),{r:rnd(40,90),dr:2,sq:.7,c:1,a:.7});}
  if(hf)on('hit',HB/24,()=>{S.hit();S.slam();S.stomp();S.boom(1);cur.h=cur.e;P('ring',X1,Y1,.4,0,0,{r:560,c:'w'});P('ring',X1,Y1,.55,0,0,{r:340,c:'o'});P('glow',X1,Y1,.10,0,0,{r:320,c:'w'});D2.spray(X1,Y1,70,0,1.1,1);D2.bits(X1,Y1,8);dust(600,14);drain(.20);});
  fxr=stop?.12:1;fxdraw();if(stop){star(X1,Y1,e*24<HB+1.4?320:120,1,10);if(e*24<HB+1.4)gray(1);}if(!hf)big('MISS',(f-5)/24,190);},{v:e=>{const h=HB/24,t=e-h;return[1.0+(hf&&t>=0?.09*Math.exp(-t*3.6):.02),520,500,!hf||t<0?7:30*Math.exp(-Math.max(0,t-.18)*6),hf&&t>=0&&t<.034?.7:hf&&e*24>BX.length+SB-1.6?.5:0];}});
 if(!hf)return evadeEnd(d);
 // CUT4 すくい上げるように斬り上げて、敵を宙へ
 const UX=EI('u',2,2,2,3,4,5,6,7,8,9,9,9,9,9,9,9,9),UT=ET('U',25),HU=5,SU=5,VU=EV_(13.5,2.4,19.2,6.6,1.12),X2=634-NP,Y2=440+cy*.7;S.servo();
 await cut((UX.length+SU)/24,e=>{let f=e*24;const stop=f>=HU&&f<HU+SU;if(f>=HU)f=Math.max(HU,f-SU);const i=Math.min(UX.length-1,f|0),n=UX[i],af=Math.max(0,f-HU),in_=slow(cl(f/4)),dx=-70-NP-70*(1-in_),up=af>0?430*(1-(1-cl(af/11))**2):0;
  wr(()=>bg(5+.5*in_,f<HU?.6:0,4),['tilt',3,1.12],['big',1.34,VU]);if(f<HU+2)speed(.5,i);wtilt(-3,()=>{const ox=-NP+216+(stop?rnd(-9,9):0)+3*Math.min(af,8);shade([[415+ox,905,150*(1-up/900),24]],.5*(1-up/700));EF(d,f<HU?yn(3):stop?yn(1):yn(2),ox,-50-up,af>0?.40*slow(cl(af/11)):0);});
  on('sw',2.6/24,()=>{S.swing();noise(.35,300,1900,.6,'bandpass');S.grind();});on('gr',3/24,()=>{rocks(470+dx,930,14,1);dust(470+dx,12);});shade([[270+dx,912,170,30],[520+dx,925,150,28]]);if(f>3&&f<10&&!stop)fig(UX[Math.max(0,i-1)],dx,0,1,.26);fig(n,dx,stop?rnd(-2,2):0);
  if(f>=3&&f<14){const u=Math.min(23.9,(f-2)*4),fa=(1-cl((f-8)/5))**1.3;if(fa>0){g.save();g.translate(dx,0);trail(UT,u,Math.min(u,8),fa,EC);g.restore();}}
  on('hit',HU/24,()=>{S.hit();S.slam();S.boom(.9);cur.h=cur.e;P('ring',X2,Y2,.42,0,0,{r:520,c:'w'});P('glow',X2,Y2,.10,0,0,{r:300,c:'w'});gash(X2,Y2,110,-1.3,.6);D2.bits(X2,Y2,8);drain(.42);});
  on('up',(HU+SU+1)/24,()=>{S.boom(.7);for(let j=0;j<14;j++)P('smoke',X2+rnd(-80,80),930,rnd(.6,1.1),rnd(-240,240),-rnd(200,900),{r:rnd(40,90),dr:2.3,c:1,a:.8});});
  fxr=stop?.12:1;fxdraw();if(stop){star(X2,Y2,e*24<HU+1.4?310:110,1,40);if(e*24<HU+1.4)gray(1);}},{v:e=>{const t=e-HU/24,b=slow(cl((e*24-HU-SU)/10));return[1.02+(t>=0?.08*Math.exp(-t*3.6):0),520,520-130*b,t<0?5:30*Math.exp(-Math.max(0,t-.18)*6),t>=0&&t<.034?.7:e*24>UX.length+SU-1.6?.5:0];}});
 // CUT5 寄り：振りかぶる。刃が光る
 talk(a,'一歩も、通さん！');S.servo();
 await cut(.85,e=>{const n='i_w'+(e<.10?0:e<.22?1:2),h=cl((e-.24)/.45),z=(wide?.86:.94)+.10*e,dx=(wide?-30:0)+rnd(-1,1)*(1+3*h),dy=(wide?120:50)+rnd(-1,1)*3*h;wr(()=>bg(a.cx-18+e*8,.6,0),['tilt',6,1.22],['big',1.7,300]);mul('#8a6a52');speed(.8,e*30|0);if(e>.1&&e<.3)fig('i_w'+(e<.22?0:1),dx,dy,z,.28);fig(n,dx,dy,z);
  on('g',.22,()=>{S.stomp();S.cock();cur.h=cur.e;});on('ey',.28,()=>S.eye());on('sh',.34,()=>{S.shing();S.charge();});if(e>.28)eieye(n,Math.min(1,(e-.28)/.08)*(1-cl((e-.65)/.2)*.4),dx,z,dy,180);if(h>0){const[x,y]=pt(n,'bl',dx,z);star(x,y+dy,60+95*h,1,20*h);glow(x,y+dy,110*h,'o',.6);}},{cine:1,v:e=>{const h=cl((e-.24)/.55);return[1.02+.16*h*h,430,360,2+7*h+(cur.h!=null?14*Math.exp(-(e-cur.h)*11):0),e>.81?.6:0];}});
 // CUT6 落ちてくる敵を、地面までたたき割る
 const JX=[...EI('j',2,2,2,3,4,5,6,7,8,9),...Array(22).fill('i_j11')],JT=ET('J',21),HJ=6,SJ=6,GJ=8,VJ=EV_(13.5,2.4,19.2,6.6,1.12),X3=646-NP,Y3=505+cy*.6;S.swing();
 await cut((JX.length+SJ)/24,e=>{let f=e*24;const stop=f>=HJ&&f<HJ+SJ;if(f>=HJ)f=Math.max(HJ,f-SJ);const i=Math.min(JX.length-1,f|0),n=JX[i],af=Math.max(0,f-HJ),gt=Math.max(0,f-GJ),dx=-104-NP-60*(1-slow(cl(f/5))),fall=f<HJ?430*(1-cl(f/HJ))**1.3+10:0,dn=slow(cl(af/2));
  wr(()=>bg(5.6,0,4),['tilt',3,1.12],['big',1.34,VJ]);const dk=f<GJ?.8:.8*(1-cl(gt/10));if(dk>.02)mul(`rgb(${255-90*dk|0},${255-105*dk|0},${255-118*dk|0})`);if(f<GJ)speed(.6,i);
  const en=f<HJ?yn(2):stop?yn(1):yn(gt<5?7:8);g.save();if(af>0){g.beginPath();g.rect(XL-400,-900,XR-XL+800,900+936);g.clip();}wtilt(-3,()=>{const ox=-NP+226+(stop?rnd(-10,10):gt&&gt<14?rnd(-3,3):0)+(af>0?16*dn:0);shade([[415+ox,905,150+70*dn,24+10*dn]],.55);EF(d,en,ox,-50-fall+(af>0?96*dn:0),f<HJ?.40*(1-cl(f/HJ)*.8):.06);});g.restore();
  shade([[270+dx,912,170,30],[520+dx,925,150,28]]);if(f>2.5&&f<9&&!stop)fig(JX[Math.max(0,i-1)],dx,0,1,.28);fig(n,dx,stop?rnd(-3,3):0);
  if(f>=3&&f<14){const u=Math.min(19.9,(f-3)*4),fa=(1-cl((f-8)/5))**1.2;if(fa>0){g.save();g.translate(dx,0);trail(JT,u,Math.min(u,9),fa,EC);g.restore();}}
  on('hit',HJ/24,()=>{talk();S.hit();S.hit();S.slam();S.boom(1.2);cur.h=cur.fl=cur.e;P('ring',X3,Y3,.4,0,0,{r:640,c:'w'});P('glow',X3,Y3,.10,0,0,{r:360,c:'w'});gash(X3,Y3,150,1.3,.8);D2.bits(X3,Y3,12);drain(.62);});
  on('bot',(GJ+SJ)/24,()=>{cur.h=cur.fl=cur.e;cur.b0=1;S.stomp();S.slam();S.boom(1.4);S.boom(1);S.zipp();drain(.76);rocks(X3,930,34,1.35);D2.bits(X3,700,14);for(const s of[-1,1])for(let j=0;j<20;j++)P('smoke',X3+s*rnd(0,120),938,rnd(.8,1.6),s*rnd(200,1700),-rnd(20,420),{r:rnd(60,150),dr:2.4,sq:.7,c:1,a:.85});for(let j=0;j<12;j++)P('smoke',X3+rnd(-120,120),930,rnd(.8,1.5),rnd(-160,160),-rnd(400,1300),{r:rnd(50,110),dr:2.2,c:1,a:.8});P('ring',X3,930,.55,0,0,{r:1000,sq:.2,c:'w'});P('ring',X3,930,.75,0,0,{r:700,sq:.2,c:'o'});});
  for(const[j,T_,y]of[[1,.36,640],[2,.52,500],[3,.70,760]])on('q'+j,(GJ+SJ)/24+T_,()=>{S.boom(.8);S.tat();cur.h=cur.e-.12;explode(X3+20+rnd(-60,60),y+cy*.5,.75);drain(.76+.04*j);});
  fxr=stop?.15:1;fxdraw();if(stop){star(X3,Y3,e*24<HJ+1.5?420:130,1,30);if(e*24<HJ+2)gray(1);}},
  {v:e=>{const F=e*24,q=slow(cl((F-HJ+2)/3)),b=cl((F-HJ-SJ)/5),h=cur.h!=null?Math.exp(-(e-cur.h)*(cur.b0?5:8)):0;return[1.02+.18*q*(1-b)+.05*h*b,560,460+90*b,(cur.b0?40:28)*h,cur.fl!=null&&e-cur.fl<.034?.7:F>JX.length+SJ-2?.5:0];}});
 await stagger(d,drain.left(),3,0,B.dmg,3);}
