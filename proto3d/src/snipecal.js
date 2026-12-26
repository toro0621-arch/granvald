// ---- カラドリウスのライフル（絵コンテ CUT05・06）：ひざ立ちで構える → 照準器 → 発砲、弾を追って敵の胸に命中 ----
const OX=XS(['o00',8],['o03',2],['o06',1],['o08',1],['o09',1],['o10',1],['o11',1],['o12',2],['o14',3],['o16',2],['o18',1],['o20',1],['o22',1],['o24',2],['o27',2],['o30',12]),O_L=15,O_C=23,O_E=33;
const JX=XS(['o30',2],['j0',5],['j1',1],['j2',2],['j3',2],['j4',2],['j5',30]),J_F=2,J_P=6,J_H=11,H5=()=>hor(15,2.7,13.2,4.9)-HY;
async function kneelshot(a,d,B){const hf=!!B.hit;talk(a,a.ln.shot);S.servo();
 // CUT A 踏み出して片ひざを着く → 銃を肩に当てて、ほおを寄せる
 await cut(OX.length/24,e=>{const F=e*24,f=Math.min(OX.length-1,F|0),n='c_'+OX[f],z=wide?.88:.84,dx=62+WX*.10-e*5,lt=e-O_L/24,dy=lt>0?5*Math.sin(cl(lt/.16)*Math.PI):0;
   wr(()=>bg(a.cx+5-e*.5),['tilt',-1.5,1.06],['big',1.22,H5()]);
   on('st',10/24,()=>{S.step();dust(330+dx,8);});on('kn',O_L/24,()=>{S.stomp();cur.h=cur.e;for(let j=0;j<20;j++)P('smoke',440+dx+rnd(-90,90),936,rnd(.6,1.1),rnd(-420,520),-rnd(20,230),{r:rnd(40,95),dr:2.2,sq:.65,c:1,a:.7,bk:j%2});rocks(440+dx,936,9,.55);});on('ck',O_C/24,()=>S.cock());on('sv',19/24,()=>S.servo());
   shade([[330+dx,934,150*z,24],[490+dx,934,190*z,26]],.55);fxpart(true);fig(n,dx,dy,z);fxpart(false);
   if(f>=O_E){const q=1-Math.abs(F-O_E-4)/4,[x,y]=pt(n,'head',dx,z);if(q>0)star(x-6,y+dy,80*q+8,q*.9,-10);}},
  {yw:128,v:e=>{const f=e*24;return[1.02+.10*slow(cl((f-14)/22)),370,520,cur.h!=null?16*Math.exp(-(e-cur.h)*8):0,f<1?.4:0];}});talk();
 // CUT B 照準器の中：ゆれる照準が、息を止めた瞬間に胸で止まる
 const LK=.86,RD=330,CY=503,[ex,ey]=pt(d.idle,'chest');
 await cut(1.28,e=>{const w=1-slow(cl((e-.18)/(LK-.22))),L=cl((e-LK)/.07),z=1.02+.14*slow(cl(e/.7))+.34*(L*(2-L)),sx=(46*Math.sin(e*4.1+.6)+13*Math.sin(e*9.3))*w,sy=(34*Math.cos(e*3.3)+10*Math.sin(e*7.7))*w;
   g.save();g.translate(400+sx,CY+sy);g.scale(z,z);g.translate(-ex,-ey);bg(d.cx,0,3);shade([[430,925,190,30]],.5);fig(d.idle);g.restore();mul('#c9d6cf');
   // 筒の中の暗がり
   g.save();const m=g.createRadialGradient(400,CY,RD*.72,400,CY,RD);m.addColorStop(0,'rgba(4,8,10,0)');m.addColorStop(.8,'rgba(4,8,10,.55)');m.addColorStop(1,'#04080a');g.fillStyle=m;g.fillRect(400-RD-2,CY-RD-2,RD*2+4,RD*2+4);g.fillStyle='#04080a';g.beginPath();g.rect(XL-300,-400,XR-XL+600,1900);g.moveTo(400+RD-1,CY);g.arc(400,CY,RD-1,0,Math.PI*2,true);g.fill();
   g.strokeStyle='#2c3840';g.lineWidth=7;g.beginPath();g.arc(400,CY,RD+3,0,7);g.stroke();g.strokeStyle='#8fa4ae';g.globalAlpha=.35;g.lineWidth=3;g.beginPath();g.arc(400,CY,RD+9,3.6,4.9);g.stroke();g.globalAlpha=1;
   // 十字線と目盛り
   const c=L>0?'#ff5a3c':'#d9f2e0';g.strokeStyle=c;g.fillStyle=c;g.lineCap='butt';const ln=(x0,y0,x1,y1,b)=>{g.lineWidth=b;g.beginPath();g.moveTo(400+x0,CY+y0);g.lineTo(400+x1,CY+y1);g.stroke();};
   for(const[x,y]of[[1,0],[-1,0],[0,1],[0,-1]]){ln(x*26,y*26,x*(RD-14),y*(RD-14),2);ln(x*190,y*190,x*(RD-14),y*(RD-14),7);for(let i=1;i<5;i++){const r=30+i*32,h=i%2?7:12;ln(x*r-y*h,y*r-x*h,x*r+y*h,y*r+x*h,2);}}
   g.beginPath();g.arc(400,CY,4,0,7);g.fill();
   // 四すみのかぎ：せばまって止まる
   const b=78+150*(1-slow(cl((e-.12)/(LK-.12))))-16*L+(L<1&&L>0?0:0),k=34;g.lineWidth=5;for(const[x,y]of[[1,1],[1,-1],[-1,1],[-1,-1]]){g.beginPath();g.moveTo(400+x*(b-k),CY+y*b);g.lineTo(400+x*b,CY+y*b);g.lineTo(400+x*b,CY+y*(b-k));g.stroke();}
   if(L>0&&e<LK+.2){const q=(e-LK)/.2;g.globalAlpha=1-q;g.lineWidth=4;g.beginPath();g.arc(400,CY,40+150*q,0,7);g.stroke();}g.restore();g.globalAlpha=1;
   on('t1',.30,()=>S.ping());on('t2',.58,()=>S.ping());on('lk',LK,()=>{S.ping();S.cock();});},
  {cine:1,v:e=>[1,400,500,0,e<.05?.5*(1-e/.05):e>1.24?.9:0]});
 // CUT C 発砲 → 弾といっしょにカメラが走る → 胸の装甲が砕ける
 const z=.90,dx0=wide?WX*.62+30:118,SEP=wide?Math.max(1060,WX+760):1000,PAN=SEP-dx0-WX*.12,j0=pt('c_j0','tip',0,z),b0=pt('c_j0','base',0,z),an=Math.atan2(j0[1]-b0[1],j0[0]-b0[0]),sl=Math.tan(an),
  hx0=pt(d.idle,'chest',0,.94)[0]+38,hy0=pt(d.idle,'chest',0,.94)[1],EY=j0[1]+(hx0-SEP-j0[0])*sl-hy0;      // 敵の胸が、銃身の延長線の上にくる高さ
 const HS=5,NF=hf?33:J_P+2;
 await cut(NF/24,e=>{const F=e*24,f=F|0,q=cl((F-J_P)/5),p=hf?slow(q):0,cx=PAN*p,stop=F>=J_H&&F<J_H+HS,af=Math.max(0,F-J_H-HS),kf=F>=J_F?Math.exp(-(F-J_F)*.30):0,n='c_'+JX[Math.min(JX.length-1,f)],dx=dx0+cx,v=q>0&&q<1?1.5:0;
   wr(()=>bg(a.cx-4-cx/PX,v),['big',1.22,H5()]);if(v)speed(.8,f);
   // 敵
   const push=stop?rnd(-5,5):-(af?12+44*(1-Math.exp(-af*.22)):0),edx=dx-SEP+push,X=hx0+dx-SEP,Y=hy0+EY;
   if(hf){shade([[415+edx,925+EY,175,26]],.5);fig(F<J_H?d.idle:d.Q+'y'+String(stop?0:Math.min(3,af/3.2|0)).padStart(2,0),edx,EY,.94);}
   // 味方：引き金 → 反動
   if(dx<1000+WX){shade([[330+dx,934,150*z,24],[490+dx,934,190*z,26]],.55);fxpart(true);if(v)for(const k of[2,1])fig(n,dx-60*k,0,z,.16);fig(n,dx,0,z);}else fxpart(true);
   const tx=j0[0]+dx,ty=j0[1],[bx,by]=[b0[0]+dx,b0[1]],ax=Math.cos(an),ay=Math.sin(an);
   on('fire',J_F/24,()=>{S.rifle();S.boom(.9);cur.h=cur.e;
     for(let m=0;m<34;m++){const t=an+gs()*.20,w=rnd(700,3000);P('spark',tx,ty,rnd(.12,.36),Math.cos(t)*w,Math.sin(t)*w,{w:pick([2,3,4,6]),c:pick(['#ffe27a','#ffc24a','#fff6cf'])});}
     for(const o of[-1,1])for(let m=0;m<7;m++)P('smoke',tx+26,ty,rnd(.5,1.0),rnd(-60,160),o*rnd(120,560),{r:rnd(26,60),dr:2.6,a:.6});
     for(let m=0;m<9;m++)P('smoke',tx+ax*rnd(0,120),ty+rnd(-14,14),rnd(.6,1.1),ax*rnd(60,420),-rnd(10,90),{r:rnd(30,66),dr:2.4,a:.55});
     P('ring',tx+ax*30,ty+ay*30,.26,0,0,{r:230,c:'w'});for(let m=0;m<16;m++)P('smoke',330+dx+rnd(-190,300),938,rnd(.6,1.1),rnd(-380,380),-rnd(20,150),{r:rnd(36,80),dr:2.4,sq:.6,c:1,a:.6,bk:m%2});});
   on('sh',(J_F+4)/24,()=>P('deb',bx+22,by-10,1.3,rnd(260,420),-rnd(620,760),{g:1900,r:12,a0:.4,w0:21,c:'#e1aa3c',fl:930}));
   if(F>=J_F&&F<J_F+5){const k=1-(F-J_F)/5;star(tx+ax*18,ty+ay*18,330*k+60,k,8);spin(tx+ax*190,ty+ay*190,420*k+60,46*k+5,k,an);for(const o of[-.62,.62])spin(tx+80*Math.cos(an+o),ty+80*Math.sin(an+o),200*k,18*k,k,an+o);glow(tx+ax*40,ty+ay*40,420*k,'y',.9*k,200*k);}
   // 弾：銃身の延長線の上だけを走る。通ったあとに細い光が残る
   if(F>=J_F){const D0=Math.hypot(X-tx,Y-ty),far=hf?D0:D0+1600,u=hf?cl((F-J_F)/(J_H-J_F))**1.5:cl((F-J_F)/4),L=u*far,fa=F<J_H?1:Math.exp(-(F-J_H)*.24);if(F<J_H||hf){g.save();g.translate(tx,ty);g.rotate(an);add(()=>spr(GL.o,L*.5,0,L*.5+1,15*fa,.75*fa));g.globalAlpha=.85*fa;g.fillStyle='#fff3c4';g.beginPath();g.moveTo(0,-.6);g.lineTo(L,-3.6*fa);g.lineTo(L,3.6*fa);g.lineTo(0,.6);g.fill();g.restore();g.globalAlpha=1;}
     if(u<1)spin(tx+ax*L,ty+ay*L,210,15,1,an);}
   if(hf)on('hit',J_H/24,()=>{S.hit();S.hit();S.boom(1);cur.k=cur.e;});
   if(hf)on('brk',(J_H+HS)/24,()=>{S.boom(1.1);S.tat();explode(X-20,Y,.72);const C=d.k=='golm'?['#6d6a4a','#4d4b35','#2b2a22']:d.k=='hound'?['#7a6a4c','#54483a','#2b2620']:d.k=='graywolf'?['#5d626b','#3f434b','#25272c']:['#96634a','#6e4636','#3a2a24'];
     for(let m=0;m<22;m++)P('deb',X+rnd(-30,30),Y+rnd(-40,40),rnd(.8,1.4),-rnd(-520,760),-rnd(120,900),{g:1700,r:pick([8,11,15,22,30]),a0:rnd(0,6),w0:rnd(-15,15),c:pick(C),fl:rnd(915,965)});
     for(let m=0;m<70;m++){const t=pick([Math.PI,0,0])+gs()*.6,w=rnd(300,2100);P('spark',X,Y,rnd(.2,.7),Math.cos(t)*w,Math.sin(t)*w-160,{g:1000,dr:1.2,w:pick([2,3,4,6])});}P('ring',X,Y,.42,0,0,{r:470,c:'w'});});
   if(af>0&&(cur.a=(cur.a||0)+cur.dt)>.04){cur.a=0;P('smoke',X+push,Y+rnd(-30,30),rnd(.7,1.1),rnd(-60,140),-rnd(90,230),{r:rnd(36,70),dr:1.4,a:.6,c:2});}
   fxr=stop?.12:1;fxpart(false);
   if(stop){const k=1-(F-J_H)/HS;star(X,Y,360,1,an*57.3);spin(X,Y,900*k+260,26*k+6,1,an);glow(X,Y,420,'y',.8,200);if(F<J_H+2)gray(1);}else if(af>0&&af<8)glow(X+push,Y,340*(1-af/8),'o',1-af/8,120);},
  {yw:120,v:e=>{const F=e*24,k=F>=J_F?Math.exp(-(F-J_F)*.34):0,t=F-J_H,h=hf&&t>=0?Math.exp(-t*.20):0,p=hf?slow(cl((F-J_P)/5)):0;return[1.03+.05*k+(hf?.14*slow(cl(t/6))*(t>0):0),400-(wide?WX*.12*p:0),500,20*k*(k>.02)+30*h,F>=J_F&&F<J_F+1?.8:hf&&t>=0&&t<1?.9:0];}});
 if(hf)await stagger(d,B.dmg,1,2);else await evade(d,1);}
