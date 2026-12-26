// ---- カラドリウスのライフル（絵コンテ CUT05・06）：立って構える → 照準器 → 発砲 → 弾が飛ぶ → 敵の胸に命中 ----
const OX=XS(['o00',8],['o03',2],['o06',1],['o08',1],['o09',1],['o10',1],['o11',1],['o12',2],['o14',3],['o16',2],['o18',1],['o20',1],['o22',1],['o24',2],['o27',2],['o30',12]),O_L=15,O_C=23;
const JX=XS(['o30',2],['j0',5],['j1',1],['j2',2],['j3',2],['j4',2],['j5',30]),J_F=2,J_H=3,H5=()=>hor(15,2.9,14.8,5.75)-HY;
const EYO=100;
async function kneelshot(a,d,B){const hf=!!B.hit;talk(a,a.ln.shot);S.servo();
 // CUT A 右足を大きく踏み出す → 左肩を引きながら、銃を前へ突き出す
 await cut(OX.length/24,e=>{const F=e*24,f=Math.min(OX.length-1,F|0),n='c_'+OX[f],z=wide?.88:.84,dx=(62+WX*.10)+78*slow(cl((e*24-24)/10))-e*5,lt=e-O_L/24,dy=lt>0?5*Math.sin(cl(lt/.16)*Math.PI):0;
   wr(()=>bg(a.cx+5-e*.5),['tilt',-1.5,1.06],['big',1.22,H5()]);
   on('kn',O_L/24,()=>{S.step();S.stomp();cur.h=cur.e;for(let j=0;j<20;j++)P('smoke',290+dx+rnd(-70,70),936,rnd(.6,1.1),rnd(-420,520),-rnd(20,230),{r:rnd(40,95),dr:2.2,sq:.65,c:1,a:.7,bk:j%2});rocks(290+dx,936,7,.5);});on('ck',O_C/24,()=>S.cock());on('sv',19/24,()=>S.servo());on('th',27/24,()=>S.swing());
   shade([[300+dx,934,130*z,22],[500+dx,934,170*z,24]],.55);fxpart(true);fig(n,dx,dy,z);fxpart(false);},
  {yw:128,v:e=>{const f=e*24;return[1.02+.10*slow(cl((f-14)/22)),370,520,cur.h!=null?16*Math.exp(-(e-cur.h)*8):0,f<1?.4:0];}});talk();
 // CUT A2 顔のアップ：兜の奥の目が光り、カメラが目に吸いこまれる
 await cut(.96,e=>{const n='c_i'+(e<.16?0:e<.30?1:2),q=cl((e-.76)/.18)**2,z=Math.max(1.06,(VW/2+20)/790)+.07*slow(cl(e/.7))+2.6*q,[hx,hy]=pt(n,'head'),gl=e>.30?1-Math.abs(cl((e-.30)/.36)*2-1):0;wr(()=>bg(a.cx+14-e*5,0),['tilt',2,1.15],['big',1.9,210]);mul('#7f8cae');g.save();g.translate(hx,hy+EYO);g.scale(z,z);g.translate(-hx,-hy-EYO);fig(n);if(gl>0){star(hx-22,hy+EYO,150*gl+20,.95*gl,-8);spin(hx-22,hy+EYO,620*gl,9*gl+1,gl*.9,-.06);glow(hx,hy+EYO,150,'y',.55*gl);}g.restore();on('ey',.30,()=>S.charge());on('zm',.76,()=>S.swing());},
  {cine:1,yw:80,v:e=>[1,400,500,0,e<.05?.4:cl((e-.88)/.08)]});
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
// CUT C 発砲：引き金 → 炎 → 反動
 const z=.90,dx0=wide?WX*.30+40:178,j0=pt('c_j0','tip',0,z),b0=pt('c_j0','base',0,z),an=Math.atan2(j0[1]-b0[1],j0[0]-b0[0]),ax=Math.cos(an),ay=Math.sin(an);
 await cut(15/24,e=>{const F=e*24,f=F|0,n='c_'+JX[Math.min(JX.length-1,f)],dx=dx0,tx=j0[0]+dx,ty=j0[1],[bx,by]=[b0[0]+dx,b0[1]];
   wr(()=>bg(a.cx-4),['big',1.22,H5()]);shade([[300+dx,934,130*z,22],[500+dx,934,170*z,24]],.55);fxpart(true);fig(n,dx,0,z);
   on('fire',J_F/24,()=>{S.rifle();S.boom(.9);cur.h=cur.e;
     for(let m=0;m<34;m++){const t=an+gs()*.20,w=rnd(700,3000);P('spark',tx,ty,rnd(.12,.36),Math.cos(t)*w,Math.sin(t)*w,{w:pick([2,3,4,6]),c:pick(['#ffe27a','#ffc24a','#fff6cf'])});}
     for(const o of[-1,1])for(let m=0;m<7;m++)P('smoke',tx+26,ty,rnd(.5,1.0),rnd(-60,160),o*rnd(120,560),{r:rnd(26,60),dr:2.6,a:.6});
     for(let m=0;m<9;m++)P('smoke',tx+ax*rnd(0,120),ty+rnd(-14,14),rnd(.6,1.1),ax*rnd(60,420),-rnd(10,90),{r:rnd(30,66),dr:2.4,a:.55});
     P('ring',tx+ax*30,ty+ay*30,.26,0,0,{r:230,c:'w'});for(let m=0;m<16;m++)P('smoke',330+dx+rnd(-190,300),938,rnd(.6,1.1),rnd(-380,380),-rnd(20,150),{r:rnd(36,80),dr:2.4,sq:.6,c:1,a:.6,bk:m%2});});
   on('sh',(J_F+4)/24,()=>P('deb',bx+22,by-10,1.3,rnd(260,420),-rnd(620,760),{g:1900,r:12,a0:.4,w0:21,c:'#e1aa3c',fl:930}));
   if(F>=J_F){const D0=(F-J_F)*620,fa=Math.exp(-(F-J_F)*.3);g.save();g.translate(tx,ty);g.rotate(an);add(()=>spr(GL.o,650,0,650,13*fa,.7*fa));g.restore();if(D0<2600)spin(tx+ax*D0,ty+ay*D0,260,17,1,an);}
   if(F>=J_F&&F<J_F+5){const k=1-(F-J_F)/5;star(tx+ax*18,ty+ay*18,330*k+60,k,8);spin(tx+ax*190,ty+ay*190,420*k+60,46*k+5,k,an);for(const o of[-.62,.62])spin(tx+80*Math.cos(an+o),ty+80*Math.sin(an+o),200*k,18*k,k,an+o);glow(tx+ax*40,ty+ay*40,420*k,'y',.9*k,200*k);}
   fxpart(false);},
  {yw:128,v:e=>{const F=e*24,k=F>=J_F?Math.exp(-(F-J_F)*.34):0;return[1.03+.05*k,400,500,20*k*(k>.02),F>=J_F&&F<J_F+1?.8:F>14?.6:0];}});
 // CUT D 弾が飛ぶ：弾と並んで走るカメラ。回る弾、空気の壁、尾を引く渦。最後に弾が前へ抜ける
 const TD=.92;
 await cut(TD,e=>{const u=cl(e/TD),go=cl((e-.70)/.22)**2,zi=slow(cl(e/.16)),X=430+(wide?WX*.12:20)-26*u+150*(1-zi)-(1100+WX)*go,Y=486+4*Math.sin(e*31),f=e*24|0,L=wide?235:190,R=L*.215;
   wr(()=>bg(a.cx-8-e*46,2.2),['tilt',-2,1.12],['big',1.5,120]);mul('#a9b4cc');speed(.9,f);
   // 弾の後ろの渦と熱
   const T0=X+L*.95;add(()=>{spr(GL.o,T0+330,Y,420,64,.55);spr(GL.y,T0+140,Y,220,34,.75);});g.save();for(const[p0,c,w]of[[0,'255,255,255',9],[Math.PI,'214,226,244',7]]){for(let i=0;i<46;i++){const h=i/46,x=T0+i*(XR-T0+60)/46,x2=T0+(i+1)*(XR-T0+60)/46,A=q=>Math.sin(q*.030-e*52+p0)*(7+34*h),k=Math.cos(x*.030-e*52+p0);g.strokeStyle=`rgba(${c},${(.50+.32*k)*(1-h)**.7})`;g.lineWidth=w*(1-.4*h);g.beginPath();g.moveTo(x,Y+A(x));g.lineTo(x2,Y+A(x2));g.stroke();}}g.restore();
   // 空気の壁：弾の先から斜めに広がる線
   g.save();g.lineCap='round';for(const[o,l,al,w]of[[-L*.99,1,.75,5],[-L*.30,.72,.42,3.5],[L*.86,.62,.36,3]])for(const s of[-1,1]){const n_=wide?620:520,gr=g.createLinearGradient(X+o,0,X+o+n_*l,0);gr.addColorStop(0,`rgba(255,255,255,${al})`);gr.addColorStop(1,'rgba(255,255,255,0)');g.strokeStyle=gr;g.lineWidth=w;g.beginPath();g.moveTo(X+o,Y+s*(o<-L*.5?3:R));g.quadraticCurveTo(X+o+n_*l*.4,Y+s*(R+n_*l*.17),X+o+n_*l,Y+s*(R+n_*l*.50)+rnd(-3,3));g.stroke();}g.restore();
   // 弾：銅の被甲。ふちを暗く、上に光。らせんの溝が流れて、回って見える
   const body=()=>{g.beginPath();g.moveTo(X-L,Y);g.bezierCurveTo(X-L*.72,Y-R*.62,X-L*.34,Y-R,X-L*.02,Y-R);g.lineTo(X+L*.72,Y-R);g.lineTo(X+L*.94,Y-R*.80);g.lineTo(X+L*.94,Y+R*.80);g.lineTo(X+L*.72,Y+R);g.lineTo(X-L*.02,Y+R);g.bezierCurveTo(X-L*.34,Y+R,X-L*.72,Y+R*.62,X-L,Y);g.closePath();};
   const m=g.createLinearGradient(0,Y-R,0,Y+R);for(const[p,c]of[[0,'#5a2f17'],[.16,'#b8713a'],[.30,'#ffe3b0'],[.40,'#e0a05c'],[.66,'#97562a'],[1,'#30180c']])m.addColorStop(p,c);body();g.fillStyle=m;g.fill();
   g.save();body();g.clip();for(let i=-1;i<8;i++){const x=X-L*.02+((i*L*.155+e*L*5.5)%(L*1.1));g.strokeStyle='rgba(48,22,10,.62)';g.lineWidth=6;g.beginPath();g.moveTo(x+L*.10,Y-R);g.quadraticCurveTo(x+L*.075,Y,x-L*.05,Y+R);g.stroke();g.strokeStyle='rgba(255,226,176,.35)';g.lineWidth=2;g.beginPath();g.moveTo(x+L*.10+5,Y-R);g.quadraticCurveTo(x+L*.075+5,Y,x-L*.05+5,Y+R);g.stroke();}
   g.fillStyle='rgba(40,18,8,.55)';g.fillRect(X+L*.52,Y-R,L*.055,R*2);const h=g.createLinearGradient(X-L,0,X-L*.45,0);h.addColorStop(0,'rgba(255,214,140,.95)');h.addColorStop(1,'rgba(255,170,80,0)');g.fillStyle=h;g.fillRect(X-L,Y-R,L*.6,R*2);g.restore();
   body();g.strokeStyle='#1a0d07';g.lineWidth=4;g.stroke();glow(X-L,Y,95,'y',.65);star(X-L*.18,Y-R*.52,46+20*Math.sin(e*40),.75,f*13);
   on('w',0,()=>S.fly());on('g',.68,()=>S.swing());if((cur.a=(cur.a||0)+cur.dt)>.13&&!go){cur.a=0;P('ring',X+L*1.1,Y,.34,900,0,{r:150,c:'w'});}for(let j=0;j<2;j++)P('spark',X+L,Y+rnd(-R,R)*.6,rnd(.12,.3),rnd(900,2200),rnd(-120,120),{w:pick([2,3])});fxdraw();},
  {cine:1,v:e=>[1.0+.05*slow(cl(e/.6)),400,490,4+10*cl((e-.66)/.2),e<.05?.6*(1-e/.05):e>TD-.045?.7:0]});
 if(!hf)return evade(d,1);
 // CUT E 敵の胸に命中 → 止まる → 装甲が砕ける
 const HS=5,ex0=wide?-WX*.10:0,[cx_,cy_]=pt(d.idle,'chest',0,.94),X=cx_+34+ex0,Y=cy_;
 await cut(30/24,e=>{const F=e*24,stop=F>=J_H&&F<J_H+HS,af=Math.max(0,F-J_H-HS),push=stop?rnd(-5,5):-(af?12+44*(1-Math.exp(-af*.22)):0),edx=ex0+push,fa=F<J_H?1:Math.exp(-(F-J_H)*.24),u=cl(F/J_H),bx=XR+60+(X-XR-60)*u;
   wr(()=>bg(d.cx,0,3),['big',1.10,40]);shade([[415+edx,925,175,26]],.5);fig(F<J_H?d.idle:d.Q+'y'+String(stop?0:Math.min(3,af/3.2|0)).padStart(2,0),edx,0,.94);
   g.save();g.globalAlpha=1;add(()=>spr(GL.o,(bx+XR)/2,Y,(XR-bx)/2+1,16*fa,.75*fa));g.globalAlpha=.85*fa;g.fillStyle='#fff3c4';g.beginPath();g.moveTo(XR,Y-.6);g.lineTo(bx,Y-3.6*fa);g.lineTo(bx,Y+3.6*fa);g.lineTo(XR,Y+.6);g.fill();g.restore();g.globalAlpha=1;if(u<1)spin(bx,Y,260,17,1,Math.PI);
   on('hit',J_H/24,()=>{S.hit();S.hit();S.boom(1);});
   on('brk',(J_H+HS)/24,()=>{S.boom(1.1);S.tat();explode(X-20,Y,.72);const C=d.k=='golm'?['#8c3a34','#6e6d66','#3a2a28']:d.k=='hound'?['#c39a34','#6b5a34','#2b2620']:d.k=='graywolf'?['#6f7a88','#3f434b','#25272c']:['#96634a','#6e4636','#3a2a24'];
     for(let m=0;m<22;m++)P('deb',X+rnd(-30,30),Y+rnd(-40,40),rnd(.8,1.4),-rnd(-520,760),-rnd(120,900),{g:1700,r:pick([8,11,15,22,30]),a0:rnd(0,6),w0:rnd(-15,15),c:pick(C),fl:rnd(915,965)});
     for(let m=0;m<70;m++){const t=pick([Math.PI,0,0])+gs()*.6,w=rnd(300,2100);P('spark',X,Y,rnd(.2,.7),Math.cos(t)*w,Math.sin(t)*w-160,{g:1000,dr:1.2,w:pick([2,3,4,6])});}P('ring',X,Y,.42,0,0,{r:470,c:'w'});});
   if(af>0&&(cur.a=(cur.a||0)+cur.dt)>.04){cur.a=0;P('smoke',X+push,Y+rnd(-30,30),rnd(.7,1.1),rnd(-60,140),-rnd(90,230),{r:rnd(36,70),dr:1.4,a:.6,c:2});}
   fxr=stop?.12:1;fxpart(false);
   if(stop){const k=1-(F-J_H)/HS;star(X,Y,360,1,0);spin(X,Y,900*k+260,26*k+6,1,Math.PI);glow(X,Y,420,'y',.8,200);if(F<J_H+2)gray(1);}else if(af>0&&af<8)glow(X+push,Y,340*(1-af/8),'o',1-af/8,120);},
  {yw:120,v:e=>{const t=e*24-J_H,h=t>=0?Math.exp(-t*.20):0;return[1.03+.14*slow(cl(t/6))*(t>0),400-(wide?WX*.10:0),500,30*h,t>=0&&t<1?.9:0];}});
 await stagger(d,B.dmg,1,2);}
