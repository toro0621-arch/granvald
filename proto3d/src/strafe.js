// ---- カラドリウスのマシンガン：銃を肩の高さへ上げて構える → 足を踏んばって、3回に分けて撃つ → 着弾（同じ3回の刻み） ----
const MGF=XS([0,9],[1,1],[2,1],[3,1],[4,1],[5,1],[6,1],[7,11]).map(k=>'c_p0'+k);
// 3回に分けて撃つ：ダダダダ、ダダダダ、ダダダダダダダダダ（秒）
const MGB=[...Array(4)].map((_,j)=>.10+j*.066).concat([...Array(4)].map((_,j)=>.52+j*.066),[...Array(10)].map((_,j)=>.94+j*.066)),MGE=[3,7,17];
// 弾の光：先のとがった細長い形
function spin(x,y,L,h,a,rot=0,c='y'){if(a<=0)return;g.save();g.translate(x,y);g.rotate(rot);add(()=>{spr(GL.o,0,0,L*.62,h*2.6,a*.8);spr(GL[c],0,0,L*.55,h*1.5,a);});g.globalAlpha=Math.min(1,a);for(const[q,w]of c=='w'?[['#fffbe8',.7]]:[['#ffd92e',.95],['#fff7c2',.42]]){g.fillStyle=q;g.beginPath();g.moveTo(-L*.5*(w>.9?1:.8),0);g.quadraticCurveTo(L*.05,-h*w,L*.5*(w>.9?1:.7),0);g.quadraticCurveTo(L*.05,h*w,-L*.5*(w>.9?1:.8),0);g.fill();}g.restore();g.globalAlpha=1;}
// 煙などを、機体の後ろと前に分けて描く（b＝後ろの分）
const fxpart=b=>{const all=fx.splice(0);fx.push(...all.filter(p=>!!p.bk===b));fxdraw();fx.length=0;fx.push(...all);};
const gray=a=>{if(a<=0)return;g.save();g.globalCompositeOperation='saturation';g.globalAlpha=Math.min(1,a);g.fillStyle='#808080';g.fillRect(XL-300,-300,XR-XL+600,1600);g.restore();g.globalAlpha=1;};
async function strafe(a,d,B){const E=d.D,hf=!!B.hit;talk(a,a.ln.mg||a.ln.shot);S.servo();
 // CUT A 腰の銃を、肩の高さへ振り上げて構える
 const HA=hor(9.5,4.6,10.4,7.6)-HY;await cut(MGF.length/30,e=>{const F=e*30,f=Math.min(MGF.length-1,F|0),n=MGF[f],dx=(wide?70:150)-10*slow(cl(e/.8)),z=wide?.98:.78;wr(()=>bg(a.cx+7-e*.8,0,3));for(const k of[1])if(f>10&&f<16)fig(MGF[f-2],dx,0,z,.18);fig(n,dx,0,z);
   on('sw',10/30,()=>S.swing());on('ck',15/30,()=>{S.cock();cur.h=cur.e;});if(f>=17){const q=1-Math.abs(F-20)/3.5,[x,y]=pt(n,'head',dx,z);if(q>0)star(x-14,y,64*q+6,q*.8,-10);}fxdraw();},
  {yw:95,v:e=>[1.02+.05*slow(cl(e/.85)),400,430,cur.h!=null?6*Math.exp(-(e-cur.h)*12):0,0]});
 // CUT B 足を踏んばって撃つ。1発ごとに銃が下がり、撃つたびに少しずつ押し戻される
 const HB=hor(15,2.4,14.6,5.6)-HY,TB=MGB[17]+.34;let shot=-1;talk();S.stomp();
 await cut(TB,e=>{let i=-1;while(i<17&&MGB[i+1]<=e)i++;const ph=i<0?9:(e-MGB[i])/.066,on_=ph<1.6,k=on_?Math.exp(-ph*2.4):0,n=i<0||ph>1.7?'c_g25':'c_g'+(20+(i*2+(ph>.5?1:0))%6),s=wide?1.0:.94,dx=(wide?105:165)+(i+1)*1.6+5*k;
   wr(()=>bg(a.cx-8-e*.25,0,2),['big',1.22,HB]);shade([[225+dx,930,130*s,22],[590+dx,905,120*s,20]],.6);
   const[tx,ty]=pt(n,'tip',dx,s),[bx,by]=pt(n,'base',dx,s),an=Math.atan2(ty-by,tx-bx),ax=Math.cos(an),ay=Math.sin(an);      // an＝絵の銃身の向き。弾・火花・光はこの延長線にそろえる
   fxpart(true);fig(n,dx,0,s);
   for(let j=shot+1;j<=i;j++){(MGE.includes(j)?S.mgend:S.mg)();for(let m=0;m<5;m++){const t=an+gs()*.20,v=rnd(700,1900);P('spark',tx,ty,rnd(.06,.18),Math.cos(t)*v,Math.sin(t)*v,{w:pick([2,3]),c:pick(['#ffe27a','#ffc24a','#fff6cf'])});}
     P('smoke',tx+ax*14,ty+ay*14,rnd(.35,.6),ax*rnd(40,200)+rnd(20,120),-rnd(30,120),{r:rnd(18,36),dr:2.4,a:.32});P('deb',bx+30,by-6,1.1,rnd(160,560),-rnd(330,680),{g:1900,r:rnd(7,10),a0:rnd(0,6),w0:rnd(14,28),c:'#e1aa3c',fl:rnd(915,960)});
     if(j%2==0)P('smoke',590+dx+rnd(-30,40),926,rnd(.4,.7),rnd(80,360),-rnd(20,90),{r:rnd(22,44),dr:2,sq:.6,c:1,a:.5,bk:1});}
   shot=i;
   // 弾は1発ずつ、短い光になって飛ぶ
   for(let j=Math.max(0,i-5);j<=i;j++){const u=e-MGB[j],r=sr(j*7+1),L=130+70*r(),D_=60+u*(4300+500*r())+L*.5,o=(r()-.5)*8;if(tx+ax*D_>XL-L)spin(tx+ax*D_-ay*o,ty+ay*D_+ax*o,L,5+2*r(),.95,an);}
   fxpart(false);
   if(k>.12){const R=sr(i*3+2);star(tx+ax*10,ty+ay*10,(62+46*R())*k+8,k,R()*80);{const q=70+40*k;spin(tx+ax*q,ty+ay*q,(150+70*R())*k+20,(19+8*R())*k+4,k,an);}for(const o of[-.6,.6])spin(tx+34*Math.cos(an+o),ty+34*Math.sin(an+o),(70+50*R())*k,8*k,k*.9,an+o);glow(tx+ax*20,ty+ay*20,150,'y',.55*k,90);}
   // 撃ち終わりの銃口から、細い煙
   if(ph>1.7&&i==17&&(cur.w=(cur.w||0)+cur.dt)>.04){cur.w=0;P('smoke',tx+rnd(0,8),ty-6,rnd(.5,.8),rnd(10,50),-rnd(70,150),{r:rnd(10,20),a:.4});}},
  {yw:118,v:e=>{let i=-1;while(i<17&&MGB[i+1]<=e)i++;const ph=i<0?9:(e-MGB[i])/.066;return[1.03+.05*slow(cl(e/1.6)),400,560,ph<1.6?4.5*Math.exp(-ph*2.4)+1:0,0];}});talk();
 if(!hf)return evade(d,2);
 // CUT C 敵側：同じ刻みで弾が届く。足もと → 盾にした腕 → 胴。火花が中心で、煙は小さく
 const h0=d.hp,sum=Math.round(B.dmg*.6),dxE=E<0?30:-30,cy=d.cy||0,TD=.12,HT=MGB.map(t=>t+TD-.10),HP_=HT.map((t,j)=>{const r=sr(j*13+5);return j<4?[330-j*4+r()*150,915,1]:j<8?[400+(r()-.5)*170,430+r()*130+cy*.7,0]:[400+(r()-.5)*160,410+r()*260+cy*.7,0];});let spent=0,hn=-1;
 await cut(HT[17]+.20,e=>{let i=-1;while(i<17&&HT[i+1]<=e)i++;const ph=i<0?9:(e-HT[i])/.066,k=ph<3?Math.exp(-ph*1.8):0,b=i<4?0:i<8?1:2,push=b?-(b==1?8:14+1.6*(i-8)):0,n=b==0?d.idle:d.Q+'y0'+(b==1?(ph<2?1:3):ph<2?[1,2,1,3][(i>>1)%4]:3),jx=b&&k>.1?rnd(-1,1)*(3+b):0;
   bg(d.cx-e*.15,0,E<0?undefined:3);shade([[400+dxE+push,925,190,28]],.5);
   fig(n,dxE+push+jx,0);
   for(let j=0;j<18;j++){const u=HT[j]-e;if(u>0&&u<.22){const[x,y]=HP_[j],r=sr(j+40),sl=(j<4?.10:-.02)+.03*r(),L=130+70*r(),X=x+dxE+u*4300+L*.5;if(X<XR+300)spin(X,y-(X-x)*sl,L,6+2*r(),.95,-sl);}}
   for(let j=hn+1;j<=i;j++){const[hx,y,gd]=HP_[j],x=hx+dxE+push,z=Math.max(0,j-3)/14;cur.p=[x,y,gd];S.ping();if(j%3==0)S.tat();d.hp=Math.max(1,h0-Math.round(sum*z));spent=h0-d.hp;hp();
     if(gd){for(let m=0;m<4;m++)P('smoke',x+rnd(-16,16),936,rnd(.4,.8),rnd(-120,60),-rnd(140,460),{r:rnd(20,44),dr:2.6,c:1,a:.75});rocks(x,932,2,.55);}
     else{P('boom',x,y,rnd(.24,.36),-20,-40,{r:rnd(20,34)});P('smoke',x,y,rnd(.4,.8),-rnd(20,140),-rnd(40,140),{r:rnd(18,38),dr:2,a:.45,c:2});for(let m=0;m<11;m++){const w=pick([Math.PI,-.5,-1.1])+gs()*.7,v=rnd(250,1100);P('spark',x,y,rnd(.12,.4),Math.cos(w)*v,Math.sin(w)*v-140,{g:1200,w:pick([2,3])});}if(j%3==0)P('deb',x,y,.9,rnd(-420,220),-rnd(180,520),{g:1500,r:rnd(4,9),a0:rnd(0,6),w0:rnd(-16,16),fl:rnd(910,955)});}}
   hn=i;fxdraw();if(cur.p&&!cur.p[2]&&k>.1)star(cur.p[0],cur.p[1],70*k+10,k,30);
   on('b2',HT[4],()=>S.hit());on('b3',HT[8],()=>{S.hit();S.step();});},
  {v:e=>{let i=-1;while(i<17&&HT[i+1]<=e)i++;const ph=i<0?9:(e-HT[i])/.066;return[1.02+.05*slow(cl(e/1.6)),400,520,i>=4&&ph<2?4*Math.exp(-ph*1.5):0,0];}});
 await stagger(d,Math.max(0,B.dmg-spent),2,0,B.dmg,0);}
