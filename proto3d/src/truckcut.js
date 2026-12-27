// ==== 整備車両（マティアス）：走りこみ → 急停車 → 銃塔がこちらへ回る → 二連の機銃を連射 ====
// エンジン・タイヤの音は、マップの走り（pages/e1map/drive.js）と同じ作り
function engine(v0=.6){if(!snd||!AC)return{set(){},stop(){}};const t=AC.currentTime,o=AC.createOscillator(),o2=AC.createOscillator(),f=AC.createBiquadFilter(),a=AC.createGain(),n=AC.sampleRate*2|0,b=AC.createBuffer(1,n,AC.sampleRate),c=b.getChannelData(0),s=AC.createBufferSource(),nf=AC.createBiquadFilter(),na=AC.createGain();(window.__se??={}).engine=(window.__se.engine||0)+1;
 for(let i=0;i<n;i++)c[i]=(Math.random()*2-1)*(.6+.4*Math.sin(i*.0021)*Math.sin(i*.00037));o.type='sawtooth';o2.type='square';o.frequency.value=46+52*v0;o2.frequency.value=23+26*v0;f.type='lowpass';f.frequency.value=280+430*v0;a.gain.setValueAtTime(.0001,t);a.gain.linearRampToValueAtTime(.17,t+.12);o.connect(f);o2.connect(f);f.connect(a).connect(out());
 s.buffer=b;s.loop=true;nf.type='bandpass';nf.frequency.value=420;nf.Q.value=.6;na.gain.value=.0001;s.connect(nf).connect(na).connect(out());na.gain.setTargetAtTime(.2*v0,t,.08);for(const q of[o,o2,s])q.start(t);let E=0;
 return{set(v,up){if(E)return;const t=AC.currentTime;o.frequency.setTargetAtTime(46+52*v+(up?16:0),t,.07);o2.frequency.setTargetAtTime(23+26*v+(up?8:0),t,.07);f.frequency.setTargetAtTime(280+430*v+(up?240:0),t,.07);na.gain.setTargetAtTime(.2*v,t,.06);},stop(d=.12){if(E)return;E=1;const t=AC.currentTime;a.gain.cancelScheduledValues(t);a.gain.setTargetAtTime(.0001,t,d);na.gain.setTargetAtTime(.0001,t,.04);for(const q of[o,o2,s])q.stop(t+d*7);}};}
const skid=(d,v=.3)=>{noise(d,1500,700,v,'bandpass');tone(d*.8,820,560,v*.16,'sawtooth');},airbrake=()=>noise(.42,3800,2600,.26,'highpass',.05);
const TKH={C1:[14,1.5,-.2596],C3:[14,1.7,-.1935],C4:[13,1.25,-.2213]},tkh=k=>{const[d,z,q]=TKH[k],h={C1:12.4,C3:10.6,C4:9.9}[k];return 500+1000*d/h*-q;};
const TV=19,tks=()=>wide?1:.74;      // 走る速さ・縦画面では車の全体が入るように小さく
function wheeldust(n,dx,z,p){const[fx_,fy]=pt(n,'fw',dx,z),[rx,ry]=pt(n,'rw',dx,z);for(const[x,y]of[[fx_,fy],[rx,ry]])if(Math.random()<p)P('smoke',x+rnd(10,60),y-6,rnd(.45,.8),rnd(300,1000),-rnd(20,130),{r:rnd(34,74)*z,sq:.6,c:1,a:.6});}
const tkstart=a=>{const z=tks();wr(()=>bg(a.cx+TV*1.02+3.9),['big',1.4,tkh('C1')-HY]);};
async function truckgun(a,d,B){const z=tks(),HC=tkh('C1')-HY,E=engine(.75);talk(a,a.ln.shot);
 // CUT1 右の外から走りこむ
 await cut(1.02,e=>{const n='t_r'+((e*30|0)%8),dx=(760+WX)*(1-slow(cl(e/.42)))**1.5+(wide?90:40)-10*Math.sin(e*3);wr(()=>bg(a.cx+3.9+TV*(1.02-e),.7),['big',1.4,HC]);speed(.28,e*30|0);const s=[[pt(n,'fw',dx,z)[0]+30,932,190*z,26],[pt(n,'rw',dx,z)[0]-40,926,190*z,24]];shade(s,.55);
  if((cur.a=(cur.a||0)+cur.dt)>.028){cur.a=0;wheeldust(n,dx,z,.95);if(Math.random()<.5)rocks(pt(n,'rw',dx,z)[0]+40,930,1,.4);}
  fig(n,dx,Math.sin(e*41)*2.2,z);fxdraw();on('u',.1,()=>E.set(1,1));},{v:e=>[1.02,400,560,2.5]});
 talk();E.set(.15);skid(.42);
 // CUT2 急停車。前が沈み、土けむりが前へ流れる
 const BT=[0,.05,.13,.24,.36,.44,.52,.60];await cut(.78,e=>{let i=0;while(i<7&&BT[i+1]<=e)i++;const n='t_b'+i,q=cl(e/.40),v=TV*(1-q),dx=(wide?90:40)*(1-.6*slow(q));wr(()=>bg(a.cx+3.9-TV*.40*(q-q*q/2),v*.04),['big',1.4,HC]);
  shade([[pt(n,'fw',dx,z)[0]+30,932,190*z,26],[pt(n,'rw',dx,z)[0]-40,926,190*z,24]],.55);cur.sx=v/30*42*1.4;if(e<.42&&(cur.a=(cur.a||0)+cur.dt)>.018){cur.a=0;for(const k of['fw','rw']){const[x,y]=pt(n,k,dx,z);P('smoke',x+rnd(-20,50),y-4,rnd(.6,1.1),-rnd(60,420),-rnd(10,100),{r:rnd(40,90)*z,sq:.6,c:1,a:.7});}if(Math.random()<.6)rocks(pt(n,'fw',dx,z)[0]-30,930,1,.5);}
  fig(n,dx,0,z);fxdraw();on('h',.40,()=>{airbrake();E.stop(.25);});on('sv',.52,S.servo);},{v:e=>[1.02+.02*cl(e/.4),400,560,e<.42?5*(1-e/.42)+1:0]});
 // CUT3 屋根の銃塔がこちらへ回り、撃ちはじめる
 S.cock();const TT_=[0,.08,.16,.23,.30,.37,.45,.52],MG=14,F0=.66,jog=k=>k%2?1:-1,PX_=wide?0:105;
 await cut(1.42,e=>{let i=0;while(i<7&&TT_[i+1]<=e)i++;const f=e-F0,j=f<0?-1:f*MG|0,q=f<0?1:f*MG-j,k=f<0?0:Math.exp(-q*4.5),n=f<0?'t_tu'+i:k>.35?'t_frontr':'t_front';wr(()=>bg(a.cx-2.3),['tilt',4,1.12],['big',1.5,150]);mul('#a8b6cc');fig(n,PX_+rnd(-2,2)*k,k*5);const[x0,y0]=pt('t_front','tip',PX_),[b0,b1]=pt('t_front','base',PX_),o=21+jog(j)*21,x=x0+o,y=y0-o*.38,r=sr(j+5);
  on('lk',.50,()=>S.load());if(f<0&&e>.50){const g_=1-Math.abs(e-.58)/.08;star(b0-90,b1+48,40*g_+8,g_*.7);}
  for(let m=0;m<11;m++)on('m'+m,F0+m/MG,()=>{const p=21+jog(m)*21,X=x0+p,Y=y0-p*.38;S.mg();for(let n=0;n<7;n++){const t=rnd(0,6.28),v=rnd(500,1500);P('spark',X,Y,rnd(.1,.25),Math.cos(t)*v,Math.sin(t)*v,{w:pick([3,4,6])});}P('smoke',X,Y,.5,-rnd(60,360),rnd(-160,30),{r:rnd(60,110),a:.35});P('deb',b0+40,b1-20,.8,rnd(120,380),-rnd(250,520),{g:1700,r:rnd(7,10),a0:rnd(0,6),w0:20,c:'#e1aa3c'});});
  if(f>=0&&q<.7){const Z=x-60-q/MG*7600;glow(Z+170,y-(x-Z)*.13,240,'o',1,14);glow(Z+100,y-(x-Z)*.13,150,'y',1.3,8);}fxdraw();if(k>.05){glow(x,y,300*(.7+r()*.5),'y',k);add(()=>spr(CORE,x,y,70*k+22,66*k+22,k));if(k>.3)star(x,y,(200+160*r())*(.5+.5*k),k,r()*90);}},{cine:1,v:e=>{const f=e-F0,k=f<0?0:Math.exp(-(f*MG%1)*4);return[(wide?1.0:1.03)+.05*e+(f>0?.05*slow(cl(f/.2)):0),wide?330:290,360,8*k,.10*k];},yw:wide?60:0});
 // CUT4 横から連射。車体が反動でゆれる
 const n=B.hit?14:11,H3=tkh('C3')-HY,z3=wide?.98:.72;
 await cut(n/MG+.2,e=>{wr(()=>bg(a.cx-1.6,0,1.6),['big',1.5,H3]);const i=Math.min(n-1,e*MG|0),q=e*MG-i,k=Math.exp(-q*4.5),nm=k>.45?'t_rec':k>.12?'t_rec2':'t_aim',[x1,y1]=pt('t_aim','tip',0,z3),y=y1+jog(i)*5*z3,x=x1,r=sr(i+31),[bx,by]=pt('t_aim','base',0,z3);
  shade([[pt(nm,'fw',0,z3)[0]+20,948,220*z3,30],[pt(nm,'rw',0,z3)[0]-60,925,220*z3,26]],.55);
  for(let j=0;j<n;j++)on('m'+j,j/MG,()=>{(j==n-1?S.mgend:S.mg)();for(let m=0;m<6;m++){const t=gs()*.35,v=rnd(600,1700);P('spark',x,y,rnd(.08,.22),-Math.cos(t)*v,Math.sin(t)*v,{w:pick([2,3,4])});}P('smoke',x,y,rnd(.5,.9),-rnd(80,420),-rnd(20,160),{r:rnd(34,72),dr:3,a:.45});P('deb',bx+34,by+8,1.1,rnd(60,330),-rnd(200,460),{g:1900,r:rnd(6,8.5),a0:rnd(0,6),w0:rnd(14,26),c:'#e1aa3c',fl:rnd(920,960)});if(j%3==0)P('smoke',pt(nm,j%2?'fw':'rw',0,z3)[0],930,.7,rnd(-160,160),-rnd(10,50),{r:rnd(34,60),dr:3,sq:.5,c:1,a:.45});});
  for(let j=Math.max(0,i-1);j<=i;j++){const t=(e*MG-j)/MG,Z=x-60-t*6200,Y=y1+jog(j)*5*z3;if(Z>-500-WX&&e<n/MG+.1){glow(Z+170,Y,230,'o',1,15);glow(Z+100,Y,150,'y',1.3,8);}}
  fig(nm,3*k,rnd(-1,1)*1.4*k,z3);fxdraw();if(q<1&&k>.05){star(x-14,y,(110+100*r())*(.5+.6*k),k,r()*70);glow(x-70*k,y,180,'y',k,56);}},{v:e=>{const k=Math.exp(-(e*MG%1)*4);return[1.03+.04*e,wide?330:300,520,e<n/MG?6*k:0];}});}
// 避ける：ハンドルを切りながら下がり、また前へ出る
async function truckevade(d,shot){const E=engine(.9);skid(.3,.24);await cut(1.35,e=>{const q=slow(cl(e/.36)),b=cl((e-.70)/.48),bk=b*b*(3-2*b),dx=190*q-150*bk,n=e<.36?'t_rv'+Math.min(3,e*30%4|0):e<.44?'t_ev2':e<.70?'t_talkg':b<1?'t_fw'+(e*24%4|0):'t_talkg';bg(d.cx,0,3);on('s',.36,()=>{E.set(.1);airbrake();});on('f',.70,()=>E.set(.5,1));on('e',1.18,()=>E.stop(.15));
  if(shot==3&&e<.3)for(let j=0;j<7;j++){const x=-200+e*5200-j%3*120,y=430+j*70;glow(x-120,y,260,'o',1,26);glow(x,y,110,'y',1.2,18);add(()=>spr(CORE,x,y,30,12,1));}else if(shot==2&&e<.55)for(let j=0;j<3;j++){const u=(e*3.4+j*.33)%1,y=560+((e*24|0)*61+j*80)%230;glow(400-900+u*1900,y,240,'o',1,13);glow(400-830+u*1900,y,150,'y',1.3,7);}else if(shot==1&&e<.16){const x=200+e*7000;glow(x-200,600,420,'o',1,30);glow(x,600,260,'y',1.2,12);}
  if((e<.38||b>0&&b<.8)&&(cur.a=(cur.a||0)+cur.dt)>.024){cur.a=0;for(const k of['fw','rw']){const[x,y]=pt(n,k,dx);P('smoke',x,y,.6,(e<.4?-1:1)*rnd(40,320),-rnd(10,90),{r:rnd(34,66),dr:2,sq:.55,a:.6,c:1});}}
  shade([[pt(n,'fw',dx)[0]+10,930,170,24],[pt(n,'rw',dx)[0]-30,925,170,22]],.5);if(e<.30)for(const k of[2,1])fig(n,dx-46*k*(1-q*.5),0,1,.16);fig(n,dx);fxdraw();big('MISS',e-.08);},{v:e=>[1,400,500,shot?6*Math.exp(-e*6):0]});}
