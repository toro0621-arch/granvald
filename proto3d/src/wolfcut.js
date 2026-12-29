// ---- グラウヴォルフ（ゲルト）：大鉈と狼牙断ち。絵は1コマ＝1/24秒 ----
const QXT=['w_q00','w_q01','w_q02','w_q03','w_q04'];
const W2=(p,...L)=>L.map(i=>'w_'+p+String(i).padStart(2,0));
const WWG=t=>{const k=Math.floor(t/2),u=(t-k*2)*20,n=Math.min(39,u|0);return k*2+M.WW[n]+(M.WW[n+1]-M.WW[n])*(u-n);};
const NTR=[[.02,'255,50,40',.28],[.40,'255,150,110',.42],[.80,'255,245,235',.75]];
// 敵を、傾けて・浮かせて描く
const tossed=(n,x,y,rot,z,cy)=>{g.save();g.translate(400+x,520+cy+y);g.rotate(rot);g.translate(-400,-520-cy);airfig(n,z);g.restore();};
// 空中の敵：絵に入っている地面の影を消して描く
const AIR={};function airfig(n,z){const q=M.at[n];let c=AIR[n];if(!c){c=AIR[n]=canv(q[3],q[4]);const x=c.getContext('2d',{willReadFrequently:true});x.drawImage(IM[q[0]],q[1],q[2],q[3],q[4],0,0,q[3],q[4]);try{const im=x.getImageData(0,0,q[3],q[4]),b=im.data;for(let i=0;i<b.length;i+=4)if(b[i+3]<175&&Math.max(b[i],b[i+1],b[i+2])<60)b[i+3]=0;x.putImageData(im,0,0);}catch(e){}}
 const s=z/.8,X=400*(1-z),Y=926*(1-z)+q[6]*s;if(flip(n)){g.save();g.translate(X+(640-q[5])*s,Y);g.scale(-1,1);g.drawImage(c,0,0,q[3]*s,q[4]*s);g.restore();}else g.drawImage(c,X+q[5]*s,Y,q[3]*s,q[4]*s);}
const wtilt=(deg,f)=>{g.save();g.translate(400,600);g.rotate(deg*Math.PI/180);g.translate(-400,-600);f();g.restore();};
const redeye=(n,f,dx=0,z=1,dy=0,r=130)=>{if(f<=0)return;const[x,y]=pt(n,'head',dx,z);star(x,y+dy,r*.55*f+6,f*.7);glow(x,y+dy,r*1.3*f,'r',f*.75);};
const crater=(x,y,f,s=1)=>{if(f<=0)return;g.save();g.translate(x,y);g.scale(s,.26*s);g.strokeStyle='#1c140ccc';g.lineJoin='round';const r=sr(77);for(let j=0;j<13;j++){let w=j/13*6.28+r()*.4,a=0,b=0;g.lineWidth=9;g.beginPath();g.moveTo(0,0);for(let m=0;m<4;m++){w+=r()*.7-.35;a+=Math.cos(w)*78*f;b+=Math.sin(w)*78*f;g.lineTo(a,b);}g.stroke();}g.restore();};
const FXC=[...W2('f',2,2,2,3,4,5,6,7,8,9,10,11,12,13),...Array(10).fill('w_f14')],FXT=W2('f',4,5,6,7,8,9,10,11,12,13);
async function cleaver(a,d,B){const hf=!!B.hit,ST=.37,T0=.42,HS=hor(13,2.4,16.8,6)-HY,cy=d.cy||0;talk(a,a.ln.melee);
 // 踏みならして走りこむ。地面は、踏んでいる足に合わせて流す
 await cut(ST*3.95,e=>{const t=T0+e/ST,k=(t%2)*10|0,z=(wide?.80:.84)+.035*(t-T0),w=WWG(t);cur.sx=cur.w!=null&&cur.dt?-(w-cur.w)*215/(cur.dt*30):0;cur.w=w;wr(()=>bg(-3.4+(WWG(t)-WWG(T0))*2.65*z,0),['big',1.5,HS]);speed(.22,e*30|0);
  for(let j=1;j<=4;j++)on('s'+j,(j+.05-T0)*ST,()=>{S.stomp();cur.h=cur.e;const x=430+(j&1?100:20);dust(x,13);rocks(x,935,6,.5);P('ring',x,930,.4,0,0,{r:300,sq:.22,c:'w'});});
  shade([[420,925,200*z,34]],.6);fig('w_s'+String(k).padStart(2,0),0,0,z);fxdraw();},{v:e=>[1.02,400,560,cur.h!=null?17*Math.exp(-(e-cur.h)*12):0]});
 talk();S.servo();
 // 大鉈を振りかぶる
 await cut(.72,e=>{const i=e*30|0,w=e<.08?0:e<.16?1:e<.26?2:3,h=cl((e-.24)/.45),n='w_w'+w;wr(()=>bg(a.cx-18,0,0),['tilt',7,1.25],['big',1.6,300]);mul('#8a5f58');speed(.5,i);glow(430,400,560,'r',.28);if(w&&e<.34)fig('w_w'+(w-1),0,0,1,.3);fig(n,rnd(-2,2)*h,rnd(-2,2)*h);
  const b=pt(n,'base'),t=pt(n);on('sh',.18,S.shing);if(e>.18){const u=cl((e-.18)/.24),x=b[0]+(t[0]-b[0])*u,y=b[1]+(t[1]-b[1])*u;const s_=e<.42?1:1-cl((e-.42)/.12);if(s_>0)star(x,y,(60+60*h)*s_,.95,30);}
  on('ey',.20,S.eye);if(e>.20&&e<.50)redeye(n,1-Math.abs(e-.35)/.15);},{cine:1,v:e=>{const h=cl((e-.24)/.45);return[1.03+.09*h*h,430,330,2+4*h,e>.67?.4:0];}});
 // 頭の上から、斜めに叩き斬る
 const V=(hor(13,2.2,19,7)-600)/1.16+600-HY,H_=9,SP=hf?4:0,NP=wide?0:50,X0=655-NP,Y0=470+cy*.8;
 await cut((FXC.length+SP-(hf?6:0))/24,e=>{let f=e*24;const stop=hf&&f>=H_&&f<H_+SP;if(f>=H_)f=Math.max(H_,f-SP);const i=Math.min(FXC.length-1,f|0),af=Math.max(0,f-H_),in_=slow(cl(f/6)),dx=-90*(1-in_)-NP*1.2;
  wr(()=>bg(4+in_*.8,f<H_?.6:0,4),['tilt',-6,1.16],['big',1.34,V]);mul('#8a7a76');
  const q=slow(cl((f-4.5)/5)),en=hf?(f<H_?d.idle:d.Q+'y01'):f<4.5?d.idle:d.Q+'ev';wtilt(6,()=>{const ox=-NP+(hf?205+(f>=H_?18+af*3:0):205+240*q);shade([[415+ox,905,150,24]],.5);fig(en,ox+(stop?rnd(-7,7):0),-56,.86);});if(!hf)on('ms',4/24,S.hop);
  on('sw',5/24,()=>{S.swing();noise(.35,300,1700,.5,'bandpass');});
  shade([[270+dx,912,170,32],[520+dx,925,150,28]]);if(f>5&&f<13&&!stop)fig(FXC[Math.max(0,i-1)],dx,0,1,.26);fig(FXC[i],dx);
  if(f>=5&&f<17){const u=Math.min(8.9,f-4),fa=(1-cl((f-11)/5))**1.3;if(fa>0){g.save();g.translate(dx,0);trail(FXT,u,Math.min(u,2.4),fa,NTR);g.restore();}}
  if(f>=4&&f<9)redeye(FXC[i],.5,dx,1,0,80);
  if(hf)on('hit',H_/24,()=>{S.hit();S.boom(.6);cur.h=cur.e;gash(X0,Y0,110,.6,.8);P('ring',X0,Y0,.45,0,0,{r:450});P('glow',X0,Y0,.4,0,0,{r:480,c:'w'});for(let j=0;j<9;j++)P('deb',X0+rnd(-90,90),Y0+rnd(-110,110),rnd(.7,1.2),rnd(-200,700),-rnd(160,800),{g:1700,r:rnd(8,20),a0:rnd(0,6),w0:rnd(-15,15),fl:rnd(915,960)});});
  on('gd',(11+SP)/24,()=>{S.stomp();dust(430,16);rocks(460,935,8,.6);});
  fxr=stop?.12:1;if(stop)star(X0,Y0,340,1,25);fxdraw();if(!hf)big('MISS',(f-7)/24,190);},{v:e=>{const h=H_/24,t=e-h;return[1.0+(hf&&t>=0?.09*Math.exp(-t*3.6):.02),500,520,!hf||t<0?4:27*Math.exp(-Math.max(0,t-.16)*6),hf&&t>=0&&t<.042?.85:hf?cl((e*24-FXC.length-SP+6+3)/3)**2*.9:0];}});
 if(hf)await stagger(d,B.dmg,1,1);else await evadeEnd(d);}
// ---- 狼牙断ち：獣のように伏せ、大鉈を引きずって突進し、斬り上げて打ち上げ、上から叩き落とす ----
const UX_=[...W2('u',2,2,3,4,5,6,7,8,9,10,11,12),...Array(8).fill('w_u13')],UXT=W2('u',3,4,5,6,7,8,9,10,11),VX_=[...W2('v',2,2,2,4,5,6,7,8,9,10,11,12),...Array(14).fill('w_v13')],VXT=W2('v',2,4,5,6,7);
async function fangcut(a,d,B){const hf=!!B.hit,cy=d.cy||0,h0=d.hp;let spent=0;const drain=p=>{const v=Math.min(h0-1,Math.round(B.dmg*p));if(v>spent){d.hp=h0-v;spent=v;hp();}};
 const cL=()=>pt(d.idle,'chest',0,1)[0]-400;
 await cutin(a,'狼牙断ち');talk(a,a.ln.cross);tone(1.0,58,92,.3,'sawtooth');noise(1.0,180,420,.35,'bandpass');
 // CUT1 低く伏せる。赤い目が光る
 await cut(1.0,e=>{const i=e*30|0,q=cl(e/.9),r=sr(i),n='w_low'+(e<.55?0:1);wr(()=>bg(a.cx-20,0,0),['big',1.7,240]);mul('#7a4a4a');glow(400,520,620,'r',.20+.16*q);shade([[330,915,260,40]],.6);const ox=-20+rnd(-2,2)*q;fig(n,ox,6*q);const[hx,hy]=pt(n,'head',ox);
   if((cur.a=(cur.a||0)+cur.dt)>.07){cur.a=0;P('smoke',rnd(100,700),930,.9,rnd(-60,60),-rnd(60,200),{r:rnd(50,90),sq:.6,c:1,a:.5});}fxdraw();for(let j=0;j<10;j++){const w=r()*6.28,l=(1-(e*2+r())%1)*260+20;glow(hx+Math.cos(w)*l,hy+Math.sin(w)*l,9,'r',q);}
   on('ey',.36,()=>{S.eye();S.shing();});if(e>.34&&e<.80)redeye(n,1-Math.abs(e-.57)/.23,ox,1,6*q,190);},{cine:1,v:e=>[1.04+.20*slow(cl(e/1.0)),500,340,1+4*cl(e/.9),e>.95?.5:0]});
 talk();S.stomp();S.boost();
 // CUT1b 正面：大鉈で地面を削りながら、のしかかるように走ってくる
 await frush(a,{N:[...Array(8)].map((_,i)=>'w_c0'+i),T:.86,fps:14,st:.285,s0:.3,heavy:1,H:hor(9.5,1.7,15.6,6.3)-HY,bx:a.cx-16,z0:.80,z1:1.95,tilt:-4,mul:'#a87c76',post:(e,n)=>{redeye(n,.75+.15*Math.sin(e*40),0,1,0,80);const[x,y]=pt(n,'tip');glow(x,y,120*(1+.2*Math.random()),'o',.9);glow(x,y,50,'w',.8);if((cur.q=(cur.q||0)+cur.dt)>.03){cur.q=0;S.grind();}},top:(e,n,q,W_)=>{const[X,Y]=W_(...pt(n,'tip'));for(let m=0;m<4;m++)P('spark',X,Y,rnd(.15,.4),rnd(100,1100),-rnd(100,900),{g:900,w:pick([2,3,5]),c:pick(['#ffcd78','#fff2cf','#ff7a4a'])});}});
 S.boost();
 // CUT2 大鉈を地面に引きずって突進
 const HD_=hor(15,2.5,18,6.55)-HY,SD=.285,TD=.30,DN=3.75;
 await cut(SD*DN,e=>{const t=TD+e/SD,k=(t%2)*8|0,z=(wide?.84:.90)+.06*e,w=WWG(t),n='w_d'+String(k).padStart(2,0);cur.sx=cur.w!=null&&cur.dt?-(w-cur.w)*245/(cur.dt*30):0;cur.w=w;const dx=-60+95*slow(cl(e/.9))-(300+WX)*(1-slow(cl(e/.16)));wr(()=>bg(-6+(WWG(t)-WWG(TD))*3.19*z,1.4),['big',1.5,HD_]);mul('#c49a92');speed(.6,e*30|0);
  for(let j=1;j<=4;j++)on('s'+j,(j+.05-TD)*SD,()=>{S.stomp();cur.h=cur.e;const x=440+(j&1?90:10);dust(x,13);rocks(x,935,5,.5);});
  shade([[430+dx,925,190*z,32]],.6);const[tx,ty0]=pt(n,'tip',dx,z),ty=Math.min(900,ty0+20);
  if((cur.z=(cur.z||0)+cur.dt)>.02){cur.z=0;for(let m=0;m<8;m++){const w=Math.PI+.35+gs()*.4,v=rnd(400,1500);P('spark',tx,ty,rnd(.18,.5),Math.cos(w)*v,Math.sin(w)*v*.8,{g:900,w:pick([2,3,4]),c:pick(['#ffcd78','#fff2cf','#ff7a4a'])});}P('smoke',tx,ty,.6,-rnd(200,700),-rnd(20,160),{r:rnd(30,70),sq:.7,c:1,a:.6});if(Math.random()<.3)rocks(tx,ty,1,.4);}
  for(let j=0;j<3;j++)on('g'+j,j*.33,S.grind);for(const q of[2,1])fig(n,dx-34*q,0,z,.14);fig(n,dx,0,z);glow(tx,ty,130*(1+.2*Math.random()),'o',.9);glow(tx,ty,60,'w',.8);redeye(n,.42+.1*Math.sin(e*40),dx,z,0,80);fxdraw();},{v:e=>[1.02+.05*e,430,560,5+(cur.h!=null?14*Math.exp(-(e-cur.h)*12):0),e>SD*DN-.05?.5:0]});
 // CUT3 引きずった勢いのまま斬り上げ。敵を空へ打ち上げる
 const V=(hor(15,2.5,20,7.35)-600)/1.14+600-HY,H_=6,SP=hf?4:0,NP=wide?0:50,X0=690-NP,Y0=520+cy*.7,EX=235-NP;
 await cut((UX_.length+SP-(hf?5:0))/24,e=>{let f=e*24;const stop=hf&&f>=H_&&f<H_+SP;if(f>=H_)f=Math.max(H_,f-SP);const i=Math.min(UX_.length-1,f|0),n=UX_[i],af=Math.max(0,f-H_),in_=slow(cl(f/5)),dx=-20-(420+WX)*(1-in_)-NP*1.3;
  wr(()=>bg(3+in_*1.4,f<H_?1:0,4),['tilt',-5,1.14],['big',1.34,V]);mul('#7a5a5c');if(f<H_+1)speed(.6,i);
  const q=slow(cl((f-2.5)/5)),up=hf?slow(cl(af/11))*1:0;if(hf){if(up<.9)shade([[415+EX,900,150*(1-up*.5),24*(1-up*.5)]],.5*(1-up));const en=f<H_?d.idle:d.Q+(af<3?'y01':'y02');tossed(en,EX+(stop?rnd(-7,7):0)+40*up,-56-760*up,.34*up,.86,0);}
  else wtilt(5,()=>{shade([[415+EX+230*q,905,150,24]],.5);fig(f<2.5?d.idle:d.Q+'ev',EX+230*q,-56,.86);});if(!hf)on('ms',2/24,S.hop);
  on('sw',2/24,()=>{S.swing();noise(.35,300,1700,.5,'bandpass');});if(hf&&f>=H_&&af<9)fang(X0,Y0,230,1-cl((af-4)/5),cl(af/2),0);
  shade([[270+dx,912,170,32],[520+dx,925,150,28]]);if(f>2&&f<10&&!stop)fig(UX_[Math.max(0,i-1)],dx-10,0,1,.26);fig(n,dx);
  if(f>=2&&f<14){const u=Math.min(7.9,f-1),fa=(1-cl((f-8.5)/5))**1.3;if(fa>0){g.save();g.translate(dx,0);trail(UXT,u,Math.min(u,2.4),fa,NTR);g.restore();}}redeye(n,.4,dx,1,0,80);
  if(hf)on('hit',H_/24,()=>{S.hit();S.boom(.8);cur.h=cur.e;gash(X0,Y0,110,-.9,.7);P('ring',X0,Y0,.45,0,0,{r:460});P('glow',X0,Y0,.4,0,0,{r:480,c:'r'});rocks(560,930,14,.9);dust(560,14);for(let j=0;j<9;j++)P('deb',X0+rnd(-90,90),Y0+rnd(-110,110),rnd(.7,1.2),rnd(-200,600),-rnd(300,1000),{g:1700,r:rnd(8,20),a0:rnd(0,6),w0:rnd(-15,15),fl:rnd(915,960)});drain(.3);});
  fxr=stop?.12:1;if(stop)star(X0,Y0,350,1,-30);fxdraw();if(!hf)big('MISS',(f-5)/24,190);},{v:e=>{const h=H_/24,t=e-h;return[1.0+(hf&&t>=0?.08*Math.exp(-t*3.6):.02),520,520,!hf||t<0?6:27*Math.exp(-Math.max(0,t-.16)*6),hf&&t>=0&&t<.042?.85:hf&&e*24>UX_.length+SP-6.5?.5:0];}});
 if(!hf)return evadeEnd(d);
 // CUT4 地面をけって、敵より高く跳ぶ
 S.boost();await cut(13/24,e=>{const f=e*24,q=cl(f/12),n='w_j'+(f<1.5?0:f<3.5?1:2),z=.86,dy=-150*slow(q)+(f<1.5?0:40),dx=-90+70*q;wr(()=>bg(8,.2,4),['tilt',-5,1.3],['big',1.35,170+110*slow(q)]);mul('#94696a');
  for(let j=0;j<26*VW/800;j++){const r=sr(j+(f|0)*31),x=XL+r()*(XR-XL),y=r()*1000,l=120+260*r();g.globalAlpha=.10+.35*r();g.fillStyle='#fff';g.fillRect(x,y,1+r()*3,l);}g.globalAlpha=1;
  tossed(d.Q+'y02',275+15*q,-215+20*q-40*Math.sin(q*3),.45+.3*q,.54,0);
  on('j',0,()=>{S.stomp();S.boom(.5);dust(300,22);rocks(320,935,18,1);P('ring',320,930,.4,0,0,{r:420,sq:.22,c:'w'});});if(f>1.5)for(const k of[2,1])fig(n,dx-14*k,dy+70*k,z,.18);fig(n,dx,dy,z);const[x,y]=pt(n,'tip',dx,z);if(f>5)star(x,y+dy,110*(1-Math.abs(f-9)/4.5),.95,20);redeye(n,.6,dx,z,dy,90);fxdraw();},{cine:1,v:e=>[1.02+.06*cl(e/.5),430,420,9*Math.exp(-e*8)+2,e>.5?.6:0]});
 // CUT5 上から叩きつけ、敵ごと地面へ
 const VV=(hor(15,2.5,20,7.35)-600)/1.14+600-HY,HV=6,SV=4,EV=225-NP,Xs=650-NP,Ys=560+cy*.6,GD=HV+2;S.fly();
 await cut((VX_.length+SV-2)/24,e=>{let f=e*24;const stop=f>=HV&&f<HV+SV;if(f>=HV)f=Math.max(HV,f-SV);const i=Math.min(VX_.length-1,f|0),n=VX_[i],af=Math.max(0,f-HV),fall=cl(f/7),gd=cl(af/2),dy=-50*(1-fall**2),dx=-40+20*fall-NP*1.3;
  wr(()=>bg(4,0,4),['tilt',-5,1.14],['big',1.34,VV-190*(1-cl(f/8))**2]);mul(f>=GD?'#b0988f':'#7a5a5c');if(f<HV+1)for(let j=0;j<30*VW/800;j++){const r=sr(j+i*31),x=XL+r()*(XR-XL),y=r()*1000,l=160+300*r();g.globalAlpha=.10+.35*r();g.fillStyle='#fff';g.fillRect(x,y,1+r()*3,l);}g.globalAlpha=1;
  crater(610-NP,905,cl((f-GD)/2),1.25);
  const ey=af<=0?-190+40*fall:-150*(1-gd)+18*gd,er=.5-.22*gd-.10*slow(cl((af-8)/6)),en=d.Q+(af<2?'y02':'y05');shade([[415+EV,900,160*(.5+.5*gd),26]],.5*(.4+.6*gd));tossed(en,EV+22*gd+(stop?rnd(-7,7):0)+(f>GD&&f<GD+9?rnd(-3,3):0),ey,er,.86,0);
  on('sw',3/24,()=>{S.swing();noise(.35,300,1700,.5,'bandpass');});if(af>0)fang(Xs+20,Ys-10,240,1-cl((af-5)/6),1,cl(af/2));
  if(f>HV-1)shade([[270+dx,912,170,32],[520+dx,925,150,28]],.6*cl(f-HV+1));if(f>2&&f<9&&!stop)fig(VX_[Math.max(0,i-1)],dx-8,dy-40*(1-fall),1,.26);fig(n,dx,dy);
  if(f>=3&&f<13){const u=Math.min(3.95,f-2.2),fa=(1-cl((f-8)/5))**1.3;if(fa>0){g.save();g.translate(dx,dy);trail(VXT,u,Math.min(u,2),fa,NTR);g.restore();}}redeye(n,.4,dx,1,dy,80);
  on('hit',HV/24,()=>{S.hit();cur.h=cur.e;gash(Xs,Ys-120,110,1.2,.7);P('ring',Xs,Ys-120,.45,0,0,{r:460});P('glow',Xs,Ys-120,.4,0,0,{r:520,c:'r'});drain(.55);});
  on('gd',(GD+SV)/24,()=>{S.slam();S.stomp();S.boom(.9);cur.g=cur.e;const x=610-NP,y=905;rocks(x,y,34);for(let j=0;j<28;j++)P('smoke',x+rnd(-60,60),y+rnd(-10,20),rnd(.8,1.5),rnd(-1000,1000),-rnd(10,340),{r:rnd(60,140),dr:2.6,sq:.7,c:1,a:.8});P('ring',x,y,.55,0,0,{r:680,sq:.24,c:'w'});P('ring',x,y,.4,0,0,{r:420,sq:.24,c:'o'});P('glow',x,y,.3,0,0,{r:400,c:'w'});});
  fxr=stop?.12:1;if(stop)star(Xs,Ys-120,350,1,40);fxdraw();},{v:e=>{const h=HV/24,t=e-h,G_=cur.g!=null?40*Math.exp(-(e-cur.g)*6):0;return[1.0+(t>=0?.09*Math.exp(-t*2.6):.02),540,560,(t<0?6:t<.17?24:3)+G_,t>=0&&t<.042?.85:cur.g!=null&&e-cur.g<.042?.7:0];}});
 // CUT6 残心。敵に残った牙の跡が燃え上がり、遅れて爆発
 const HZ=hor(19,1.7,17.2,6)-HY,ex=645+WX*.42-NP*.8,ey=470+cy*.8;
 await cut(1.3,e=>{const w=cl((e-.98)/.3);wr(()=>bg(d.cx+2,0,1),['big',1.15,HZ]);mul('#a07c78');shade([[ex,900,120,20]],.5);fig(d.Q+'y05',245-NP*.8+WX*.42+(e>.8?rnd(-2,2)*(1+w*2):0),-26,.76);const pu=.6+.12*Math.sin(e*26);fang(ex,ey,175+70*w,pu+w*.6);if(w)glow(ex,ey,440*w,'r',w*1.2);
  for(const[t,k]of[[.66,0],[.81,1],[.93,2]])on('s'+k,t,()=>{S.ping();gash(ex,ey,14,rnd(0,6),2);});on('r',.90,()=>tone(.4,220,1200,.13,'sawtooth',0,1));
  // 敵に背を向けて、大鉈をひと振りして払い、そのまま止まる
  const f=Math.max(0,(e-.14)*24),k=Math.min(8,f<3?f|0:f+1|0),n='w_q0'+k,z=wide?1.08:.84,dx=(wide?-160-WX*.30:-75)-10*slow(cl(e/1.2));shade([[400+dx-20,930,210*z,32]],.6);on('sw',.18,()=>{S.swing();noise(.3,300,1700,.35,'bandpass');});if(f>0&&f<4)fig('w_q0'+Math.max(0,k-1),dx,0,z,.25);fig(n,dx,0,z);
  if(f>=1&&f<9){const u=f<3?f|0:3.95,fa=(1-cl((f-4)/5))**1.3;g.save();g.translate(dx+400*(1-z),926*(1-z));g.scale(z,z);trail(QXT,u,Math.min(u,2.2),fa,NTR);g.restore();}
  on('du',.30,()=>{S.step();dust(420+dx,9);});if(e>.50&&e<.78)redeye(n,(1-Math.abs(e-.64)/.14)*.7,dx,z,0,80);fxdraw();},{cine:1,v:e=>[1.02+.05*e,480,500,e>.30&&e<.45?8*(1-(e-.30)/.15):e>.95?6*(e-.95)/.35:0,cl((e-1.18)/.12)]});
 await stagger(d,Math.max(0,B.dmg-spent),2,0,B.dmg,2);}
