// ---- カラドリウスのマシンガン（絵コンテ CUT03・04）：点火 → 飛び出す → 滑りながら銃を振り下ろす → 一拍 → 連射 → 着弾 ----
const UX=XS(['u00',7],['u03',2],['u05',2],['u07',2],['u09',2],['u11',2],['u13',7],['u14',1],['u15',1],['u16',1],['u18',9]),U_I=20,U_G=24;
const VX=XS(['v00',3],['v03',3],['v06',3],['v08',1],['v09',1],['v10',1],['v11',1],['v12',1],['v13',1],['v14',1],['v16',2],['v18',2],['v21',2],['v24',9]),V_F=VX.length,V_N=50,V_L=11,MR=16;
// 弾の光：先のとがった細長い形
function spin(x,y,L,h,a,rot=0,c='y'){if(a<=0)return;g.save();g.translate(x,y);g.rotate(rot);add(()=>{spr(GL.o,0,0,L*.62,h*2.6,a*.8);spr(GL[c],0,0,L*.55,h*1.5,a);});g.globalAlpha=Math.min(1,a);for(const[q,w]of c=='w'?[['#fffbe8',.7]]:[['#ffd92e',.95],['#fff7c2',.42]]){g.fillStyle=q;g.beginPath();g.moveTo(-L*.5*(w>.9?1:.8),0);g.quadraticCurveTo(L*.05,-h*w,L*.5*(w>.9?1:.7),0);g.quadraticCurveTo(L*.05,h*w,-L*.5*(w>.9?1:.8),0);g.fill();}g.restore();g.globalAlpha=1;}
// 煙などを、機体の後ろと前に分けて描く（b＝後ろの分）
const fxpart=b=>{const all=fx.splice(0);fx.push(...all.filter(p=>!!p.bk===b));fxdraw();fx.length=0;fx.push(...all);};
const gray=a=>{if(a<=0)return;g.save();g.globalCompositeOperation='saturation';g.globalAlpha=Math.min(1,a);g.fillStyle='#808080';g.fillRect(XL-300,-300,XR-XL+600,1600);g.restore();g.globalAlpha=1;};
async function strafe(a,d,B){const E=d.D,hf=!!B.hit;talk(a,a.ln.mg||a.ln.shot);S.servo();
 // CUT A 沈んで溜める → 背中で一気に点火 → カメラを置いて飛び出す
 await cut(UX.length/24,e=>{const f=Math.min(UX.length-1,e*24|0),n='c_'+UX[f],c=cl((e*24-9)/11),ig=cl((e*24-U_I)/4),t=Math.max(0,e-U_G/24),z=wide?.84:.96,q=cl(t/.32),dx=16*c*(1-ig)-(760+WX*1.5)*q**1.7,dy=-34*q;
   wr(()=>bg(a.cx+7-t*2,t>0?.5:0),['tilt',-3,1.12],['big',1.35,HD]);
   on('l',7/24,()=>S.cock());on('c',10/24,()=>S.charge());
   on('ig',U_I/24,()=>{S.boost();S.boom(.8);cur.h=cur.e;for(let j=0;j<34;j++)P('smoke',500+rnd(-40,80),930,rnd(.7,1.4),rnd(100,1500),-rnd(10,320),{r:rnd(70,160),dr:2.6,sq:.65,c:1,a:.8});rocks(470,935,14,.7);P('ring',480,930,.45,0,0,{r:460,sq:.2,c:'w'});});
   on('go',U_G/24,()=>{S.boom(.5);S.swing();});
   if(q<1)shade([[420+dx,925,220*(1-.4*q),34]],.45*(1-q*.6));
   if(c>0&&!ig&&(cur.a=(cur.a||0)+cur.dt)>.05){cur.a=0;P('smoke',490+rnd(-60,90),930,.7,rnd(80,420),-rnd(20,120),{r:rnd(40,80),sq:.6,c:1,a:.5*c});}
   // 背中からふくらむ白い光。機体が抜けたあとも、尾を引いて残る
   const[jx,jy]=pt(n,'jet',dx,z);if(ig>0){const w=ig*(1-cl((t-.10)/.30)),L=(260+620*ig)*(1+.10*Math.random());add(()=>{spr(GL.w,jx+L*.55,jy+30,L,(120+190*ig)*w+4,w);spr(GL.w,jx+L*.25,jy+20,L*.6,(150+170*ig)*w+4,w);spr(GL.o,jx+L*.7,jy+40,L*1.3,(170+240*ig)*w+4,w*.7);});
    if(t>0)for(let j=0;j<7;j++){const r=sr(j+3),y=jy-70+r()*300,x0=jx+60,ln=(400+900*r())*q;spin(x0+ln*.5+rnd(0,20),y,ln,7+9*r(),(1-cl((t-.16)/.26))*.8,.03*(j-3),'w');}}
   flame(n,dx,dy,z,ig?2.4:c*.6*(.7+.3*Math.sin(e*50)),-.12,60*z,18*z);if(q>0&&q<1)for(const k of[3,2,1])fig(n,dx+90*k*q,dy,z,.16);if(q<1)fig(n,dx,dy,z);
   if(f>=12&&f<19){const k=1-Math.abs(f-15.5)/3.5,[x,y]=pt(n,'head',dx,z);star(x-6,y,80*k+8,k*.9,-10);}fxdraw();},
  {v:e=>{const f=e*24;return[1.03+.08*slow(cl((f-9)/10))-.08*cl((f-U_I)/3),420,520,cur.h!=null?26*Math.exp(-(e-cur.h)*6):cl((f-9)/11)*2.5,f>=U_I&&f<U_I+1?.55:cl((f-UX.length+3)/3)*.8];}});talk();
 // CUT B 追いついたカメラの前を滑る → 銃を振り下ろす → 一拍おいて連射、そのまま画面の外へ流れる
 const T0=V_F/24,TN=V_N/24;let shot=-1;
 await cut(T0+TN,e=>{const f=e*24|0,F=f>=V_F,fe=e-T0,i=F?Math.min(fe*MR|0,Math.ceil(V_N/24*MR)-1):-1,ph=F?fe*MR-i:1,k=F?Math.exp(-ph*3.2):0,n='c_'+(F?'t'+(i*2+(ph>.5?1:0))%6:VX[Math.min(V_F-1,f)]),in_=slow(cl(e/.62)),out=F?cl((fe-.95)/(TN-.95))**1.5:0,ld=cl((e*24-7)/(V_L-7)),lt=e-V_L/24;
   const s=(wide?.86:.80)+.06*in_+.08*out,dx=-(330+WX*.9)*(1-in_)+((wide?75:140)+(F?34*cl(fe/.95):0))*in_+7*k+(620+WX*1.25)*out,dy=(30+7*Math.sin(e*7))*(1-ld**2)+(ld>=1?rnd(-1.6,1.6):0)+(lt>0?-7*Math.sin(cl(lt/.16)*Math.PI):0),sc=14-10*slow(cl(e/.8));
   wr(()=>bg(a.cx-8-e*sc*1.15-(F?fe*1.5:0),.30*(1-in_)+.06,2),['tilt',-2+1.5*in_,1.06],['big',1.18,hor(15,2.5,14.4,5.6)-HY]);if(e<.42)speed(.8*(1-e/.42),f);
   shade([[400-205*s+dx,936,170*s,24],[400+345*s+dx,875,130*s,18]],.55);
   // 地面すれすれの噴射でまきあがる土ぼこり
   on('land',V_L/24,()=>{S.stomp();S.boom(.45);for(let j=0;j<26;j++)P('smoke',rnd(230,600)+dx,936,rnd(.6,1.2),rnd(-500,1100),-rnd(20,360),{r:rnd(50,120),dr:2.4,sq:.7,c:1,a:.8,bk:j%2});rocks(330+dx,936,14,.7);P('ring',420+dx,934,.42,0,0,{r:430,sq:.2,c:'w'});});
   if((cur.b=(cur.b||0)+cur.dt)>.030){cur.b=0;if(ld<1)P('smoke',450+dx+rnd(-90,90),940,rnd(.5,.9),rnd(420,1100),-rnd(20,130),{r:rnd(38,84),sq:.55,c:1,a:.6});else for(const[hx,v,hy]of[[400-205*s,1,936],[400+345*s,.8,872]]){P('smoke',hx+dx+rnd(-20,30),hy,rnd(.55,1.0),rnd(260,900)*v,-rnd(60,330)*v,{r:rnd(36,88),dr:1.6,sq:.75,c:1,a:.72,bk:Math.random()<.65});for(let j=0;j<2;j++)P('spark',hx+dx,hy,rnd(.15,.4),rnd(200,1100),-rnd(60,520),{g:1300,w:pick([2,3])});if(Math.random()<.35)P('deb',hx+dx,hy-4,.7,rnd(100,620),-rnd(200,560),{g:1700,r:rnd(5,11),a0:rnd(0,6),w0:rnd(-16,16)});}}
   flame(n,dx,dy,s,(1.75-.35*in_)*(1-.12*ld)*(.88+.12*Math.sin(e*60)),-.10+.16*ld,38*s,(4-12*ld)*s);if(e<.3)for(const j of[2,1])fig(n,dx-60*j*(1-in_)*2,dy,s,.16);
   const[tx,ty0]=pt(n,'tip',dx,s),ty=ty0+dy,[bx,by0]=pt(n,'base',dx,s),by=by0+dy,an=Math.atan2(ty-by,tx-bx),ax=Math.cos(an),ay=Math.sin(an);      // an＝絵の銃身の向き。弾・火花・光はこの延長線にそろえる
   on('sw',10/24,()=>S.swing());on('ck',16/24,()=>S.cock());
   fxpart(true);fig(n,dx,dy,s);const vx=cur.px==null||!cur.dt?0:cl((dx-cur.px)/cur.dt,0,1500);cur.px=dx;
   if(f>=17&&f<V_F-2){const q=1-Math.abs(f-21)/4;if(q>0){const[hx,hy]=pt(n,'head',dx,s);star(hx-4,hy+dy,70*q+8,q*.85,-10);}}
   if(F){for(let j=shot+1;j<=i;j++){(j*2>=V_N/24*MR*2-2?S.mgend:S.mg)();for(let m=0;m<7;m++){const t=an+gs()*.22,v=rnd(700,2100);P('spark',tx,ty,rnd(.08,.24),Math.cos(t)*v,Math.sin(t)*v,{w:pick([2,3,4]),c:pick(['#ffe27a','#ffc24a','#fff6cf'])});}
for(let m=0;m<3;m++)P('smoke',tx+rnd(20,330),ty+rnd(-150,-60),rnd(.6,1.15),vx+rnd(160,520),-rnd(90,300),{r:rnd(46,104),dr:.9,a:.5,c:2,bk:1});if(j%3==0)P('smoke',tx+rnd(10,60),ty,rnd(.35,.6),vx+rnd(120,300),-rnd(60,180),{r:rnd(26,48),dr:1,a:.38,c:2});P('smoke',tx+ax*20,ty+ay*20,.45,ax*rnd(40,260),ay*150-rnd(0,60),{r:rnd(34,66),dr:3,a:.45});
      P('deb',bx+30,by-6,1.1,rnd(160,620),-rnd(330,720),{g:1900,r:rnd(7,11),a0:rnd(0,6),w0:rnd(14,28),c:'#e1aa3c',fl:rnd(915,960)});}
    shot=i;
    // 黄色い弾の流れ。長さと高さをばらして、すき間なく左へ
    for(let j=Math.max(0,i-3);j<=i;j++){const u=(fe*MR-j)/MR,r=sr(j*7+1);for(let m=0;m<3;m++){const L=260+620*r(),D_=70+u*(5200+1500*r())+L*.5,o=(r()-.5)*(9+26*u*4);if(tx+ax*D_>XL-L)spin(tx+ax*D_-ay*o,ty+ay*D_+ax*o,L,6+7*r(),.95,an);}}
    const r=Math.random;fxpart(false);star(tx+ax*12,ty+ay*12,(130+130*r())*(.45+.55*k),.35+.65*k,r()*70);{const q=125+95*k;spin(tx+ax*q,ty+ay*q,250+190*k,30*k+12,.5+.5*k,an);}for(const o of[-.55,.55])spin(tx+62*Math.cos(an+o),ty+62*Math.sin(an+o),(120+90*r())*k,13*k,k,an+o);glow(tx+ax*30,ty+ay*30,230,'y',.45+.5*k,120);}
   else fxpart(false);},
  {yw:118,v:e=>{const fe=e-T0,k=fe>0?Math.exp(-(fe*MR%1)*4):0;return[1.03+.05*slow(cl((e-.6)/.5))-.02*cl(fe/1.2),400,560,(fe>0?8*k+2:0)+(e>V_L/24?20*Math.exp(-(e-V_L/24)*8):5*Math.exp(-e*5)),e<.07?.7*(1-e/.07):0];}});
 if(!hf)return evade(d,2);
 // CUT C 敵側：静けさ → 弾が届く → 小さな火花から、だんだん大きな爆発へ
 const h0=d.hp,sum=Math.round(B.dmg*.6),TQ=.50,TL=1.95,N=Math.round(TL*MR),dxE=E<0?30:-30,cy=d.cy||0;let spent=0,hn=-1;
 const TRC=[...Array(26)].map((_,j)=>{const r=sr(j*13+5);return{t:TQ-.10+r()*(TL+.1),y:r()<.62?700+260*r():250+330*r(),L:150+430*r(),h:7+16*r(),v:2300+2600*r(),a:(r()-.5)*.05};});
 await cut(TQ+TL,e=>{const t=e-TQ,on_=t>=0,p=cl(t/TL),i=on_?t*MR|0:-1,ph=on_?t*MR-i:1,k=Math.exp(-ph*3),bt=on_?(t%.52)/.52:1,bl=on_?Math.exp(-bt*5):0;
   bg(d.cx+(on_?-E*t*1.2:0),.02+bl*.55,E<0?undefined:3);if(bl>.35)speed((bl-.35)*.5,i);
   const jx=on_?rnd(-1,1)*(3+7*p):0,push=on_?-(10+34*p):0,n=!on_?d.idle:d.Q+'y0'+[1,2,1,3][(i>>1)%4];shade([[400+dxE+push,925,190,28]],.5);
   for(const c of TRC)if(c.y>=700){const u=e-c.t;if(u>0){const x=XR+300-u*c.v;if(x>XL-500)spin(x,c.y,c.L,c.h,.85,c.a);}}
   fig(n,dxE+push+jx,rnd(-1,1)*2*p);
   for(let j=hn+1;j<=i&&j<N;j++){const z=j/N,s_=Math.round(sum*(j+1)/N),x=400+dxE+push+rnd(-105,105),y=rnd(330,700)+(cy?rnd(120,200):0);cur.p=[x,y];d.hp=Math.max(1,h0-s_);spent=h0-d.hp;hp();S.ping();if(j%3==0)S.tat();if(j%8==7)S.boom(.35+.35*z);
     P('boom',x,y,rnd(.34,.55)+.3*z,rnd(-60,20),-50,{r:rnd(34,56)+z*rnd(20,74)});if(z>.35&&j%2)P('boom',x+rnd(-90,90),y+rnd(-80,80),rnd(.6,.95),-30,-70,{r:rnd(60,110)*(.6+.6*z)});P('smoke',x,y,rnd(.6,1.1),rnd(-160,40),-rnd(40,200),{r:rnd(38,70)*(1+z),dr:2,a:.6,c:2});
     for(let m=0;m<10;m++){const w=Math.PI+gs()*1.1,v=rnd(250,1300);P('spark',x,y,rnd(.15,.5),Math.cos(w)*v,Math.sin(w)*v-140,{g:1100,w:pick([2,3,4])});}if(j%2==0)P('deb',x,y,.9,rnd(-520,120),-rnd(180,620),{g:1500,r:rnd(5,12),a0:rnd(0,6),w0:rnd(-16,16),fl:rnd(910,955)});
     if(j%3==1)P('smoke',rnd(150,700),945,.7,rnd(-200,60),-rnd(60,240),{r:rnd(40,80),dr:2.6,sq:.8,c:1,a:.7});}
   hn=Math.max(hn,i);
   for(const c of TRC)if(c.y<700){const u=e-c.t;if(u>0){const x=XR+300-u*c.v;if(x>XL-500)spin(x,c.y,c.L,c.h*.8,.9,c.a);}}
   fxdraw();if(cur.p)star(cur.p[0],cur.p[1],(90+60*p)*k,k,30);
   on('f',TQ,()=>{S.hit();P('ring',400+dxE,480+cy,.45,0,0,{r:520,c:'w'});});if(on_&&t<.26)gray(1-t/.26);},
  {v:e=>{const t=e-TQ,p=cl(t/TL),bt=t>=0?(t%.52):1;return[t<0?1.0+.03*e:1.06+.10*p+.06*Math.exp(-bt*9),400,520,t<0?0:6+9*p+12*Math.exp(-t*7),t>=0&&t<.05?.8:t>=0&&bt<.034?.22:p>.96?.6*(p-.96)/.04:0];}});
 await stagger(d,Math.max(0,B.dmg-spent),2,0,B.dmg,3);}
